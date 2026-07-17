from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import secrets
import socket
import struct
import subprocess
import tempfile
import threading
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from build_web_design_museum import OUTPUT_DIR, OUTPUT_HTML, WORKSPACE


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        return

    def handle(self) -> None:
        try:
            super().handle()
        except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
            return


class DevToolsSocket:
    def __init__(self, websocket_url: str):
        parsed = urllib.parse.urlparse(websocket_url)
        self.socket = socket.create_connection((parsed.hostname, parsed.port), timeout=15)
        self.socket.settimeout(15)
        key = base64.b64encode(secrets.token_bytes(16)).decode("ascii")
        request_target = parsed.path + (f"?{parsed.query}" if parsed.query else "")
        request = (
            f"GET {request_target} HTTP/1.1\r\n"
            f"Host: {parsed.hostname}:{parsed.port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.socket.sendall(request.encode("ascii"))
        response = self._read_until(b"\r\n\r\n")
        if b" 101 " not in response.split(b"\r\n", 1)[0]:
            raise RuntimeError(f"WebSocket handshake failed: {response[:200]!r}")
        self.next_id = 0
        self.console_errors: list[str] = []
        self.events: list[dict] = []

    def _read_until(self, marker: bytes) -> bytes:
        data = bytearray()
        while marker not in data:
            chunk = self.socket.recv(4096)
            if not chunk:
                raise RuntimeError("DevTools socket closed")
            data.extend(chunk)
        return bytes(data)

    def _read_exact(self, length: int) -> bytes:
        data = bytearray()
        while len(data) < length:
            chunk = self.socket.recv(length - len(data))
            if not chunk:
                raise RuntimeError("DevTools socket closed")
            data.extend(chunk)
        return bytes(data)

    def _send_frame(self, payload: bytes, opcode: int = 1) -> None:
        mask = secrets.token_bytes(4)
        length = len(payload)
        header = bytearray([0x80 | opcode])
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        masked = bytes(value ^ mask[index % 4] for index, value in enumerate(payload))
        self.socket.sendall(bytes(header) + mask + masked)

    def _read_message(self) -> str:
        fragments = bytearray()
        active_opcode = None
        while True:
            first, second = self._read_exact(2)
            finished = bool(first & 0x80)
            opcode = first & 0x0F
            masked = bool(second & 0x80)
            length = second & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._read_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._read_exact(8))[0]
            mask = self._read_exact(4) if masked else b""
            payload = self._read_exact(length)
            if masked:
                payload = bytes(value ^ mask[index % 4] for index, value in enumerate(payload))
            if opcode == 8:
                raise RuntimeError("DevTools WebSocket closed")
            if opcode == 9:
                self._send_frame(payload, opcode=10)
                continue
            if opcode in (1, 2):
                active_opcode = opcode
                fragments.extend(payload)
            elif opcode == 0 and active_opcode is not None:
                fragments.extend(payload)
            if finished and active_opcode is not None:
                return fragments.decode("utf-8")

    @staticmethod
    def _console_text(args: list[dict]) -> str:
        values = []
        for item in args:
            values.append(str(item.get("value") or item.get("description") or item.get("type") or ""))
        return " ".join(values).strip()

    def _record_event(self, message: dict) -> None:
        self.events.append(message)
        method = message.get("method")
        params = message.get("params", {})
        if method == "Runtime.consoleAPICalled" and params.get("type") == "error":
            self.console_errors.append(self._console_text(params.get("args", [])) or "console.error")
        elif method == "Runtime.exceptionThrown":
            detail = params.get("exceptionDetails", {})
            exception = detail.get("exception", {})
            self.console_errors.append(exception.get("description") or detail.get("text") or "uncaught exception")
        elif method == "Log.entryAdded" and params.get("entry", {}).get("level") == "error":
            entry = params["entry"]
            message = entry.get("text") or "browser log error"
            self.console_errors.append(f"{message} ({entry.get('url')})" if entry.get("url") else message)

    def command(self, method: str, params: dict | None = None, timeout: float = 20) -> dict:
        self.next_id += 1
        message_id = self.next_id
        payload = json.dumps({"id": message_id, "method": method, "params": params or {}}).encode("utf-8")
        self._send_frame(payload)
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            self.socket.settimeout(max(.1, deadline - time.monotonic()))
            message = json.loads(self._read_message())
            if message.get("id") == message_id:
                if "error" in message:
                    raise RuntimeError(f"{method} failed: {message['error']}")
                return message.get("result", {})
            self._record_event(message)
        raise TimeoutError(f"Timed out waiting for {method}")

    def evaluate(self, expression: str, await_promise: bool = False):
        result = self.command(
            "Runtime.evaluate",
            {
                "expression": expression,
                "returnByValue": True,
                "awaitPromise": await_promise,
                "userGesture": True,
            },
            timeout=30,
        )
        remote = result.get("result", {})
        if remote.get("subtype") == "error":
            raise RuntimeError(remote.get("description") or "Runtime.evaluate failed")
        return remote.get("value")

    def close(self) -> None:
        try:
            self._send_frame(b"", opcode=8)
        except OSError:
            pass
        self.socket.close()


def find_chrome(explicit: str | None) -> Path:
    candidates = [
        explicit,
        os.environ.get("CHROME_PATH"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return Path(candidate)
    raise SystemExit("Chrome or Edge was not found. Pass --chrome with an executable path.")


def free_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def fetch_json(url: str, timeout: float = 2) -> dict:
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return json.load(response)


def wait_for_json(url: str, timeout: float = 15) -> dict:
    deadline = time.monotonic() + timeout
    last_error = None
    while time.monotonic() < deadline:
        try:
            return fetch_json(url)
        except Exception as error:
            last_error = error
            time.sleep(.1)
    raise RuntimeError(f"Timed out waiting for {url}: {last_error}")


def new_target(devtools_port: int, url: str) -> dict:
    encoded = urllib.parse.quote(url, safe="")
    request = urllib.request.Request(
        f"http://127.0.0.1:{devtools_port}/json/new?{encoded}",
        method="PUT",
    )
    with urllib.request.urlopen(request, timeout=5) as response:
        return json.load(response)


def key(client: DevToolsSocket, value: str, code: str, virtual_key: int) -> None:
    base = {"key": value, "code": code, "windowsVirtualKeyCode": virtual_key, "nativeVirtualKeyCode": virtual_key}
    down = {"type": "rawKeyDown", **base}
    if value == "Enter":
        down.update({"text": "\r", "unmodifiedText": "\r"})
    client.command("Input.dispatchKeyEvent", down)
    client.command("Input.dispatchKeyEvent", {"type": "keyUp", **base})


def touch(client: DevToolsSocket, x: float, y: float) -> None:
    point = {"x": x, "y": y, "radiusX": 1, "radiusY": 1, "force": 1, "id": 1}
    client.command("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [point]})
    client.command("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})


def wait_for(client: DevToolsSocket, expression: str, timeout: float = 30) -> object:
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        last = client.evaluate(expression)
        if last:
            return last
        time.sleep(.15)
    raise TimeoutError(f"Timed out waiting for expression; last value: {last!r}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Web Design Museum component, style, product, and Visual Decision Lab browser smoke suites.")
    parser.add_argument("--chrome", help="Path to Chrome or Edge.")
    parser.add_argument("--timeout", type=float, default=90, help="Seconds to wait for the all-entry suites.")
    args = parser.parse_args()

    chrome = find_chrome(args.chrome)
    html_sha256 = hashlib.sha256(OUTPUT_HTML.read_bytes()).hexdigest()
    server = ThreadingHTTPServer(
        ("127.0.0.1", 0),
        lambda *handler_args, **handler_kwargs: QuietHandler(
            *handler_args,
            directory=str(OUTPUT_DIR),
            **handler_kwargs,
        ),
    )
    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()
    server_port = server.server_address[1]
    devtools_port = free_port()
    base_url = f"http://127.0.0.1:{server_port}/"
    smoke_url = f"{base_url}?atlas-smoke=1&style-smoke=1&product-smoke=1&vdl-smoke=1#styles"

    with tempfile.TemporaryDirectory(prefix="web-design-museum-chrome-", ignore_cleanup_errors=True) as profile:
        process = subprocess.Popen(
            [
                str(chrome),
                "--headless=new",
                f"--remote-debugging-port={devtools_port}",
                f"--user-data-dir={profile}",
                "--window-size=1440,900",
                "--hide-scrollbars",
                "--disable-background-networking",
                "--disable-component-update",
                "--disable-default-apps",
                "--disable-extensions",
                "--disable-sync",
                "--metrics-recording-only",
                "--mute-audio",
                "--no-first-run",
                "--no-default-browser-check",
                "about:blank",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        client = None
        try:
            wait_for_json(f"http://127.0.0.1:{devtools_port}/json/version")
            target = new_target(devtools_port, smoke_url)
            client = DevToolsSocket(target["webSocketDebuggerUrl"])
            for domain in ("Page", "Runtime", "Log"):
                client.command(f"{domain}.enable")
            client.command("Emulation.setDeviceMetricsOverride", {
                "width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False,
            })
            client.command("Page.navigate", {"url": smoke_url})
            wait_for(client, "document.readyState === 'complete'", timeout=30)
            wait_for(
                client,
                "Boolean(window.__componentAtlasSmokeReport && window.__styleSalonSmokeReport && window.__productDirectionsSmokeReport && window.__visualDecisionLabSmokeReport)",
                timeout=args.timeout,
            )
            component_report = client.evaluate("window.__componentAtlasSmokeReport")
            style_report = client.evaluate("window.__styleSalonSmokeReport")
            product_report = client.evaluate("window.__productDirectionsSmokeReport")
            visual_lab_report = client.evaluate("window.__visualDecisionLabSmokeReport")
            desktop = client.evaluate(
                """(() => {
                  const styleList=document.querySelector('#styleList'),componentGrid=document.querySelector('#componentGrid'),productGrid=document.querySelector('#productGrid'),chartGallery=document.querySelector('#chartGallery'),iconGallery=document.querySelector('#iconGallery'),knowledgeWall=document.querySelector('#knowledgeWall'),stackCloud=document.querySelector('#stackCloud');
                  return {
                    viewport:[innerWidth,innerHeight],
                    styleCards:document.querySelectorAll('.style-card').length,
                    componentCards:document.querySelectorAll('.component-card').length,
                    productCards:document.querySelectorAll('.product-card').length,
                    chartCards:document.querySelectorAll('.chart-card').length,
                    iconCards:document.querySelectorAll('.icon-card').length,
                    knowledgeTiles:document.querySelectorAll('.knowledge-tile').length,
                    stackCards:document.querySelectorAll('.stack-chip').length,
                    styleColumns:getComputedStyle(styleList).gridTemplateColumns.split(' ').filter(Boolean).length,
                    componentColumns:getComputedStyle(componentGrid).gridTemplateColumns.split(' ').filter(Boolean).length,
                    productColumns:getComputedStyle(productGrid).gridTemplateColumns.split(' ').filter(Boolean).length,
                    chartColumns:getComputedStyle(chartGallery).gridTemplateColumns.split(' ').filter(Boolean).length,
                    iconColumns:getComputedStyle(iconGallery).gridTemplateColumns.split(' ').filter(Boolean).length,
                    knowledgeColumns:getComputedStyle(knowledgeWall).gridTemplateColumns.split(' ').filter(Boolean).length,
                    stackColumns:getComputedStyle(stackCloud).gridTemplateColumns.split(' ').filter(Boolean).length,
                    horizontalOverflow:Math.max(0,document.documentElement.scrollWidth-innerWidth),
                    drawerOpen:document.querySelector('#drawer').classList.contains('open')
                  };
                })()"""
            )

            client.command("Page.bringToFront")
            client.command("Emulation.setFocusEmulationEnabled", {"enabled": True})
            client.evaluate("document.querySelector('.style-card').focus(); true")
            focused = client.evaluate("document.activeElement && document.activeElement.dataset.styleId")
            client.evaluate("document.activeElement.click(); true")
            wait_for(client, "document.querySelector('#drawer').classList.contains('open')", timeout=5)
            keyboard_open = client.evaluate(
                "document.querySelector('#drawerBody .style-inspector') && document.querySelector('#drawerBody .style-inspector').dataset.styleSourceId"
            )
            client.evaluate("document.querySelector('[data-close][aria-label=\"Close detail\"]').focus();document.querySelector('[data-close][aria-label=\"Close detail\"]').click(); true")
            wait_for(client, "!document.querySelector('#drawer').classList.contains('open')")
            keyboard = {
                "focusedStyleId": focused,
                "openedStyleId": keyboard_open,
                "activation": "focused native button",
                "closeControl": "keyboard-focusable",
            }

            client.command("Emulation.setDeviceMetricsOverride", {
                "width": 390, "height": 844, "deviceScaleFactor": 1, "mobile": True,
            })
            client.command("Emulation.setTouchEmulationEnabled", {"enabled": True, "maxTouchPoints": 5})
            client.command("Emulation.setEmulatedMedia", {
                "features": [{"name": "prefers-reduced-motion", "value": "reduce"}],
            })
            # Force a fresh document so the emulated reduced-motion preference is
            # observed during script initialization instead of restoring the
            # desktop document from same-page navigation/BFCache.
            client.command("Page.navigate", {"url": "about:blank"})
            wait_for(client, "location.href === 'about:blank'")
            mobile_url = f"{base_url}?mobile-test=1#styles"
            client.command("Page.navigate", {"url": mobile_url})
            wait_for(
                client,
                "location.search === '?mobile-test=1' && document.readyState === 'complete' && document.querySelectorAll('.style-card').length === 84 && document.querySelectorAll('.product-card').length === 192 && document.querySelectorAll('.chart-card').length === 25 && document.querySelectorAll('.icon-card').length === 105",
                timeout=30,
            )
            wait_for(client, "matchMedia('(prefers-reduced-motion: reduce)').matches", timeout=30)
            client.evaluate(
                """(() => {
                  const card=document.querySelector('.style-card[data-style-id="style-080"]');
                  card.scrollIntoView({block:'center'});
                  return true;
                })()"""
            )
            time.sleep(.1)
            card_rect = client.evaluate(
                """(() => {
                  const rect=document.querySelector('.style-card[data-style-id="style-080"]').getBoundingClientRect();
                  return {x:rect.left+rect.width/2,y:rect.top+Math.min(rect.height/2,180)};
                })()"""
            )
            touch(client, card_rect["x"], card_rect["y"])
            wait_for(client, "document.querySelector('#drawer').classList.contains('open')")
            mobile = client.evaluate(
                """(() => ({
                  viewport:[innerWidth,innerHeight],
                  styleCards:document.querySelectorAll('.style-card').length,
                  componentCards:document.querySelectorAll('.component-card').length,
                  productCards:document.querySelectorAll('.product-card').length,
                  chartCards:document.querySelectorAll('.chart-card').length,
                  iconCards:document.querySelectorAll('.icon-card').length,
                  knowledgeTiles:document.querySelectorAll('.knowledge-tile').length,
                  stackCards:document.querySelectorAll('.stack-chip').length,
                  styleColumns:getComputedStyle(document.querySelector('#styleList')).gridTemplateColumns.split(' ').filter(Boolean).length,
                  productColumns:getComputedStyle(document.querySelector('#productGrid')).gridTemplateColumns.split(' ').filter(Boolean).length,
                  chartColumns:getComputedStyle(document.querySelector('#chartGallery')).gridTemplateColumns.split(' ').filter(Boolean).length,
                  iconColumns:getComputedStyle(document.querySelector('#iconGallery')).gridTemplateColumns.split(' ').filter(Boolean).length,
                  stackColumns:getComputedStyle(document.querySelector('#stackCloud')).gridTemplateColumns.split(' ').filter(Boolean).length,
                  horizontalOverflow:Math.max(0,document.documentElement.scrollWidth-innerWidth),
                  openedStyleId:document.querySelector('#drawerBody .style-inspector')?.dataset.styleSourceId || null
                }))()"""
            )
            reduced_motion = client.evaluate(
                """(() => ({
                  rootClass:document.documentElement.classList.contains('motion-off')?'motion-off':'',
                  continuousAnimationPlayState:getComputedStyle(document.querySelector('#drawerBody .sl-m-cy-radar i')).animationPlayState,
                  mediaQuery:matchMedia('(prefers-reduced-motion: reduce)').matches
                }))()"""
            )
            close_rect = client.evaluate(
                """(() => {
                  const rect=document.querySelector('[data-close][aria-label="Close detail"]').getBoundingClientRect();
                  return {x:rect.left+rect.width/2,y:rect.top+rect.height/2};
                })()"""
            )
            touch(client, close_rect["x"], close_rect["y"])
            wait_for(client, "!document.querySelector('#drawer').classList.contains('open')")
            mobile["touchClosed"] = True
            client.evaluate(
                """(() => {
                  const card=document.querySelector('.product-card[data-product-id="product-192"]');
                  card.scrollIntoView({block:'center'});
                  return true;
                })()"""
            )
            time.sleep(.1)
            product_rect = client.evaluate(
                """(() => {
                  const rect=document.querySelector('.product-card[data-product-id="product-192"]').getBoundingClientRect();
                  return {x:rect.left+rect.width/2,y:rect.top+Math.min(rect.height/2,170)};
                })()"""
            )
            touch(client, product_rect["x"], product_rect["y"])
            wait_for(client, "document.querySelector('#drawer').classList.contains('open')")
            mobile["openedProductId"] = client.evaluate(
                "document.querySelector('#drawerBody .product-inspector')?.dataset.productSourceId || null"
            )
            close_rect = client.evaluate(
                """(() => {
                  const rect=document.querySelector('[data-close][aria-label="Close detail"]').getBoundingClientRect();
                  return {x:rect.left+rect.width/2,y:rect.top+rect.height/2};
                })()"""
            )
            touch(client, close_rect["x"], close_rect["y"])
            wait_for(client, "!document.querySelector('#drawer').classList.contains('open')")
            mobile["productTouchClosed"] = True

            console_errors = list(dict.fromkeys(error for error in client.console_errors if error))
            completed_at = datetime.now(timezone.utc).isoformat()
            matrix = {
                "desktop": desktop,
                "mobile": mobile,
                "keyboard": keyboard,
                "reducedMotion": reduced_motion,
                "consoleErrors": len(console_errors),
            }
            component_passed = (
                component_report.get("passed") is True
                and component_report.get("total") == 166
                and component_report.get("passes") == 166
                and component_report.get("failures") == []
            )
            style_passed = (
                style_report.get("passed") is True
                and style_report.get("total") == 84
                and style_report.get("passes") == 84
                and style_report.get("failures") == []
                and style_report.get("duplicateDomFingerprints") == []
                and len(style_report.get("entries", [])) == 84
            )
            product_passed = (
                product_report.get("passed") is True
                and product_report.get("total") == 192
                and product_report.get("passes") == 192
                and product_report.get("failures") == []
                and product_report.get("duplicateDomFingerprints") == []
                and len(product_report.get("entries", [])) == 192
            )
            visual_lab_passed = (
                visual_lab_report.get("passed") is True
                and visual_lab_report.get("charts") == 25
                and visual_lab_report.get("icons") == 105
                and visual_lab_report.get("knowledge", 0) > 0
                and visual_lab_report.get("stacks") == 22
                and visual_lab_report.get("failures") == []
            )
            matrix_passed = (
                desktop["styleCards"] == 84
                and desktop["componentCards"] == 166
                and desktop["productCards"] == 192
                and desktop["chartCards"] == 25
                and desktop["iconCards"] == 105
                and desktop["knowledgeTiles"] == visual_lab_report.get("knowledge")
                and desktop["stackCards"] == 22
                and desktop["horizontalOverflow"] == 0
                and desktop["drawerOpen"] is False
                and keyboard["focusedStyleId"] is not None
                and keyboard["focusedStyleId"] == keyboard["openedStyleId"]
                and mobile["styleCards"] == 84
                and mobile["componentCards"] == 166
                and mobile["productCards"] == 192
                and mobile["chartCards"] == 25
                and mobile["iconCards"] == 105
                and mobile["knowledgeTiles"] == visual_lab_report.get("knowledge")
                and mobile["stackCards"] == 22
                and mobile["styleColumns"] == 1
                and mobile["chartColumns"] == 1
                and mobile["horizontalOverflow"] == 0
                and mobile["openedStyleId"] == "style-080"
                and mobile["openedProductId"] == "product-192"
                and mobile["touchClosed"] is True
                and mobile["productTouchClosed"] is True
                and reduced_motion["rootClass"] == "motion-off"
                and reduced_motion["continuousAnimationPlayState"] == "paused"
                and reduced_motion["mediaQuery"] is True
                and not console_errors
            )
            component_report.update({
                "passed": component_passed and matrix_passed,
                "htmlSha256": html_sha256,
                "url": smoke_url,
                "completedAt": completed_at,
                "matrix": matrix,
                "consoleErrorMessages": console_errors,
            })
            style_report.update({
                "passed": style_passed and matrix_passed,
                "htmlSha256": html_sha256,
                "url": smoke_url,
                "completedAt": completed_at,
                "matrix": matrix,
                "consoleErrorMessages": console_errors,
            })
            product_report.update({
                "passed": product_passed and matrix_passed,
                "htmlSha256": html_sha256,
                "url": smoke_url,
                "completedAt": completed_at,
                "matrix": matrix,
                "consoleErrorMessages": console_errors,
            })
            visual_lab_report.update({
                "passed": visual_lab_passed and matrix_passed,
                "htmlSha256": html_sha256,
                "url": smoke_url,
                "completedAt": completed_at,
                "matrix": matrix,
                "consoleErrorMessages": console_errors,
            })
            browser_report = {
                "passed": component_report["passed"] and style_report["passed"] and product_report["passed"] and visual_lab_report["passed"],
                "htmlSha256": html_sha256,
                "url": smoke_url,
                "completedAt": completed_at,
                "componentSuite": {
                    "total": component_report.get("total"),
                    "passes": component_report.get("passes"),
                    "failures": component_report.get("failures"),
                },
                "styleSuite": {
                    "total": style_report.get("total"),
                    "passes": style_report.get("passes"),
                    "failures": style_report.get("failures"),
                    "duplicateDomFingerprints": style_report.get("duplicateDomFingerprints"),
                },
                "productSuite": {
                    "total": product_report.get("total"),
                    "passes": product_report.get("passes"),
                    "failures": product_report.get("failures"),
                    "duplicateDomFingerprints": product_report.get("duplicateDomFingerprints"),
                },
                "visualDecisionLabSuite": {
                    "charts": visual_lab_report.get("charts"),
                    "icons": visual_lab_report.get("icons"),
                    "knowledge": visual_lab_report.get("knowledge"),
                    "stacks": visual_lab_report.get("stacks"),
                    "failures": visual_lab_report.get("failures"),
                },
                "matrix": matrix,
                "consoleErrorMessages": console_errors,
            }
            reports = {
                OUTPUT_DIR / "component-smoke-report.json": component_report,
                OUTPUT_DIR / "style-smoke-report.json": style_report,
                OUTPUT_DIR / "product-smoke-report.json": product_report,
                OUTPUT_DIR / "visual-lab-smoke-report.json": visual_lab_report,
                OUTPUT_DIR / "browser-smoke-report.json": browser_report,
            }
            for path, report in reports.items():
                path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
            print(json.dumps(browser_report, indent=2, ensure_ascii=False))
            if not browser_report["passed"]:
                raise SystemExit(1)
        finally:
            if client is not None:
                client.close()
            process.terminate()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    main()
