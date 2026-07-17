# Web Design Museum - quick start

## Windows

1. Extract the ZIP to a normal folder.
2. Open PowerShell in the extracted `Web-Design-Museum` folder.
3. Run:

```powershell
powershell -ExecutionPolicy Bypass -File .\START_WEB_DESIGN_MUSEUM.ps1
```

The launcher starts a local server and opens:

```text
http://127.0.0.1:8765/#components
```

Keep the PowerShell window open while using the museum. Press `Ctrl+C` in that window to stop the server. If port 8765 is already serving the museum, the launcher simply opens the existing site.

## macOS

1. Extract the ZIP to a normal folder.
2. Open Terminal and type `cd `, including the trailing space.
3. Drag the extracted `Web-Design-Museum` folder onto the Terminal window and press Return.
4. Run:

```bash
bash ./START_WEB_DESIGN_MUSEUM.command
```

The launcher uses `python3`, starts the local server, and opens the museum in your default browser. Keep Terminal open while using it and press `Control+C` to stop.

To enable double-click launching later, run this once:

```bash
chmod +x ./START_WEB_DESIGN_MUSEUM.command
```

You can then double-click `START_WEB_DESIGN_MUSEUM.command` in Finder. If macOS blocks it on first launch, Control-click the file, choose **Open**, and confirm.

## Manual start

From the extracted package root on Windows:

```powershell
cd .\outputs\web-design-museum
python -m http.server 8765 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8765/#components`.

On macOS, use:

```bash
cd ./outputs/web-design-museum
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open the same address in your browser.

The package includes the generated single-file museum, verification and browser-smoke reports, generator/verifier tools, Component Atlas source, and the Web Design Brain data used by the build.
