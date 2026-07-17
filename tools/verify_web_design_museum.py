from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from build_web_design_museum import OUTPUT_HTML, OUTPUT_REPORT, VAULT, WORKSPACE, read_file


def extract_payload(html: str) -> dict:
    marker = '<script id="museum-data" type="application/json">'
    start = html.index(marker) + len(marker)
    end = html.index("</script>", start)
    return json.loads(html[start:end])


def check(name: str, condition: bool, details: object = None) -> dict:
    return {"name": name, "passed": bool(condition), "details": details}


def extract_component_registry(html: str) -> dict:
    block_match = re.search(
        r"const COMPONENT_SPECIMEN_REGISTRY=Object\.freeze\(\{(?P<body>.*?)^\s{4}\}\);",
        html,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not block_match:
        return {"entries": {}, "error": "registry block missing"}
    entry_pattern = re.compile(
        r'^\s+"(?P<key>(?:Skiper|Vengeance) UI:[^"]+)":atlasEntry\(\{(?P<body>[^\n]+)\}\),?$',
        flags=re.MULTILINE,
    )
    fields = ("family", "mode", "variant", "action", "signature", "control")
    entries = {}
    for match in entry_pattern.finditer(block_match.group("body")):
        body = match.group("body")
        parsed = {}
        for field in fields:
            value_match = re.search(rf'{field}:"([^"]+)"', body)
            parsed[field] = value_match.group(1) if value_match else ""
        entries[match.group("key")] = parsed
    return {"entries": entries, "error": ""}


def check_generated_javascript(html: str) -> dict:
    scripts = re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>", html, flags=re.DOTALL | re.IGNORECASE)
    executable = [script for script in scripts if "const COMPONENT_SPECIMEN_REGISTRY" in script]
    if len(executable) != 1:
        return {"passed": False, "details": f"expected one executable museum script, found {len(executable)}"}
    node = shutil.which("node")
    if not node:
        return {"passed": False, "details": "Node.js runtime unavailable"}
    with tempfile.TemporaryDirectory(prefix="museum-js-") as directory:
        script_path = Path(directory) / "museum.js"
        script_path.write_text(executable[0], encoding="utf-8")
        result = subprocess.run(
            [node, "--check", str(script_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    return {
        "passed": result.returncode == 0,
        "details": (result.stderr or result.stdout).strip(),
    }


def main() -> None:
    html = OUTPUT_HTML.read_text(encoding="utf-8")
    html_sha256 = hashlib.sha256(OUTPUT_HTML.read_bytes()).hexdigest()
    payload = extract_payload(html)
    embedded = {item["path"]: item for item in payload["files"]}
    source_paths = sorted(path for path in VAULT.rglob("*") if path.is_file())
    source_rel = {path.relative_to(VAULT).as_posix() for path in source_paths}

    path_mismatches = sorted(source_rel.symmetric_difference(embedded))
    hash_mismatches = []
    content_mismatches = []
    for path in source_paths:
        rel = path.relative_to(VAULT).as_posix()
        if rel not in embedded:
            continue
        raw, decoded = read_file(path)
        if embedded[rel]["sha256"] != hashlib.sha256(raw).hexdigest():
            hash_mismatches.append(rel)
        if embedded[rel]["content"] != decoded:
            content_mismatches.append(rel)

    data_root = VAULT / "Sources" / "_data"
    csv_root = data_root / "ui-ux-pro-max"
    dataset_mismatches = []
    for path in sorted(csv_root.rglob("*.csv")):
        rel = path.relative_to(csv_root).as_posix()
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            expected = len(list(csv.DictReader(handle)))
        actual = len(payload["datasets"].get(rel, []))
        if expected != actual:
            dataset_mismatches.append({"path": rel, "expected": expected, "actual": actual})

    required_sections = ["map", "motion", "components", "styles", "pages", "lab", "slides", "resources", "archive"]
    missing_sections = [section for section in required_sections if f'id="{section}"' not in html]
    head = html[: html.index('<script id="museum-data"')]
    external_dependencies = re.findall(r'<(?:script|img|link)\b[^>]*(?:src|href)=["\']https?://', head, flags=re.I)

    c = payload["coverage"]
    family_preview_counts = {
        family["title"]: sum(
            1 for preview in payload["animationPreviews"] if preview.get("category") == family["title"]
        )
        for family in payload["families"]
    }
    family_count_mismatches = [
        {
            "family": family["title"],
            "declared": family["count"],
            "actual": family_preview_counts[family["title"]],
        }
        for family in payload["families"]
        if family["count"] != family_preview_counts[family["title"]]
    ]
    family_collection_renderer = all(
        marker in html
        for marker in (
            "function openFamilyCollection",
            "DATA.animationPreviews.filter(p=>p.category===f.title)",
            'class="family-preview-grid"',
            "openMotionPreview(p,familyIndex)",
            "data-family=",
        )
    )
    recipe_rows = payload["datasets"].get("motion.csv", [])
    recipe_categories = sorted({row.get("Category", "") for row in recipe_rows})
    interactive_recipe_renderer = all(
        marker in html
        for marker in (
            "function recipeKind",
            "function recipePlaygroundHTML",
            "function bindRecipePlayground",
            "function openRecipeCard",
            "data-recipe-run",
            "data-recipe-scrub",
            ".rp-hover-target",
            ".rp-scroll-shell",
            ".rp-stagger-field",
            ".rp-route-window",
            ".rp-parallax-scene",
            ".rp-loading-shell",
        )
    )
    interactive_component_renderer = all(
        marker in html
        for marker in (
            "const COMPONENT_SPECIMEN_REGISTRY=Object.freeze",
            "const ATLAS_STAGE_RENDERERS=Object.freeze",
            "function componentRegistryAudit",
            "function componentVisual",
            "function componentInstruction",
            "function componentPlaygroundHTML",
            "function bindComponentPlayground",
            "function openComponentCard",
            "async function runComponentAtlasSmoke",
            "window.runComponentAtlasSmoke=runComponentAtlasSmoke",
            'aria-label="Open interactive ${esc(c.title)} specimen"',
            "data-atlas-revision",
            "data-atlas-primary",
            "entry.test(mounted.stage)",
            ".atlas-specimen",
        )
    )
    registry_parse = extract_component_registry(html)
    registry_entries = registry_parse["entries"]
    data_component_keys = {f'{component["library"]}:{component["slug"]}' for component in payload["components"]}
    note_titles = {re.sub(r"\s+", " ", note["title"].strip().lower()) for note in payload["notes"]}
    missing_component_notes = sorted(
        f'{component["library"]}:{component["slug"]} ({component["title"]})'
        for component in payload["components"]
        if re.sub(r"\s+", " ", component["title"].strip().lower()) not in note_titles
    )
    registry_keys = set(registry_entries)
    missing_registry_entries = sorted(data_component_keys - registry_keys)
    orphaned_registry_entries = sorted(registry_keys - data_component_keys)
    signature_owners = {}
    duplicate_signatures = []
    for key, entry in registry_entries.items():
        signature = entry["signature"]
        if signature in signature_owners:
            duplicate_signatures.append({"signature": signature, "keys": [signature_owners[signature], key]})
        else:
            signature_owners[signature] = key
    invalid_registry_entries = sorted(
        key
        for key, entry in registry_entries.items()
        if any(not entry[field] for field in ("family", "mode", "variant", "action", "signature", "control"))
    )
    duplicate_variants = sorted(
        variant
        for variant in {entry["variant"] for entry in registry_entries.values()}
        if sum(1 for entry in registry_entries.values() if entry["variant"] == variant) > 1
    )
    factory_declares_contract = all(
        marker in html
        for marker in (
            "renderer:component=>renderAtlasSpecimen(config,component)",
            "binder:(stage,component)=>bindAtlasSpecimen(config,stage,component)",
            "test:stage=>testAtlasSpecimen(config,stage)",
        )
    )
    no_component_fallback = all(
        marker not in html
        for marker in (
            "function componentKind(c)",
            "return'disclosure'",
            "interactionSystems: 13",
        )
    ) and "throw new Error(`Unregistered Component Atlas record:" in html
    state_change_contract = all(
        marker in html
        for marker in (
            "root.dataset.atlasRevision=String(+root.dataset.atlasRevision+1)",
            "after<=before||state==='idle'",
            "status.startsWith('Ready')",
            "failures.push({key,error:",
        )
    )
    javascript_parse = check_generated_javascript(html)
    smoke_report_path = OUTPUT_REPORT.with_name("component-smoke-report.json")
    try:
        component_smoke_report = json.loads(smoke_report_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        component_smoke_report = {}
    current_component_smoke = (
        component_smoke_report.get("passed") is True
        and component_smoke_report.get("total") == 166
        and component_smoke_report.get("passes") == 166
        and component_smoke_report.get("failures") == []
        and component_smoke_report.get("htmlSha256") == html_sha256
    )
    dedicated_dataset_names = {"styles.csv", "colors.csv", "typography.csv", "products.csv", "landing.csv", "charts.csv", "icons.csv", "motion.csv", "google-fonts.csv"}
    knowledge_tile_count = sum(len(rows) for name, rows in payload["datasets"].items() if name not in dedicated_dataset_names)
    visual_catalogs = {
        "AnimMaster family stages": (len(payload["families"]), "motionGrid", "DATA.families.map"),
        "UI motion recipe stages": (len(payload["datasets"].get("motion.csv", [])), "recipeGrid", "recipes.map"),
        "AnimMaster public preview reels": (len(payload["animationPreviews"]), "reelGrid", "items.map"),
        "Component live miniatures": (len(payload["components"]), "componentGrid", "componentVisual(c)"),
        "Rendered style compositions": (len(payload["datasets"].get("styles.csv", [])), "styleList", "styleVisual(s)"),
        "Color-system surfaces": (len(payload["datasets"].get("colors.csv", [])), "paletteGrid", "palettes.map"),
        "Typography-pairing specimens": (len(payload["datasets"].get("typography.csv", [])), "typeWall", "types.map"),
        "Google-font specimens": (len(payload["datasets"].get("google-fonts.csv", [])), "fontGrid", "fonts.map"),
        "Product-interface miniatures": (len(payload["datasets"].get("products.csv", [])), "productGrid", "products.map"),
        "Landing-page miniatures": (len(payload["datasets"].get("landing.csv", [])), "wireframes", "pages.slice"),
        "Chart drawings": (len(payload["datasets"].get("charts.csv", [])), "chartGallery", "charts.map"),
        "Icon drawings": (len(payload["datasets"].get("icons.csv", [])), "iconGallery", "icons.map"),
        "UX and stack knowledge tiles": (knowledge_tile_count, "knowledgeWall", "knowledge.map"),
        "Developer-service tiles": (len(payload["freeResources"]), "resourceList", "items.slice(0,resourceLimit).map"),
    }
    visual_failures = []
    for name, (expected, target, renderer) in visual_catalogs.items():
        if expected <= 0 or f'id="{target}"' not in html or renderer not in html:
            visual_failures.append({"catalog": name, "expected": expected, "target": target, "renderer": renderer})
    checks = [
        check("Every vault path is embedded", not path_mismatches, path_mismatches),
        check("Every embedded source hash matches", not hash_mismatches, hash_mismatches),
        check("Every decoded source body matches", not content_mismatches, content_mismatches),
        check("Every UI/UX CSV row is represented", not dataset_mismatches, dataset_mismatches),
        check("All authored notes are embedded", c["notes"] == len(list(VAULT.rglob("*.md"))), c["notes"]),
        check("Skiper catalog is complete", c["skiper"] == 106, c["skiper"]),
        check("Vengeance catalog is complete", c["vengeance"] == 60, c["vengeance"]),
        check("AnimMaster public previews are complete", c["animationPreviews"] == 281, c["animationPreviews"]),
        check("All animation technique families are exhibited", c["animationFamilies"] == 14, c["animationFamilies"]),
        check(
            "Every motion family opens its complete captured preview collection",
            not family_count_mismatches
            and sum(family_preview_counts.values()) == c["animationPreviews"]
            and family_collection_renderer,
            {
                "familyCounts": family_preview_counts,
                "mismatches": family_count_mismatches,
                "rendererPresent": family_collection_renderer,
            },
        ),
        check(
            "All interface motion recipes open interactive playgrounds",
            len(recipe_rows) == 16
            and len(recipe_categories) == 6
            and interactive_recipe_renderer,
            {
                "recipes": len(recipe_rows),
                "categories": recipe_categories,
                "rendererPresent": interactive_recipe_renderer,
            },
        ),
        check(
            "Component Atlas has exactly 166 explicit registry entries",
            c["components"] == 166
            and len(payload["components"]) == 166
            and len(registry_entries) == 166
            and len(registry_keys) == 166
            and interactive_component_renderer,
            {
                "dataRecords": len(payload["components"]),
                "registryEntries": len(registry_entries),
                "parseError": registry_parse["error"],
                "rendererPresent": interactive_component_renderer,
            },
        ),
        check(
            "Every Component Atlas record resolves one-to-one with no orphans",
            not missing_registry_entries and not orphaned_registry_entries,
            {"missing": missing_registry_entries, "orphans": orphaned_registry_entries},
        ),
        check(
            "Every Component Atlas record resolves to its Markdown note",
            not missing_component_notes,
            missing_component_notes,
        ),
        check(
            "Every Component Atlas entry declares renderer, binder, smoke test, and state contract",
            factory_declares_contract and not invalid_registry_entries and state_change_contract,
            {
                "factoryContract": factory_declares_contract,
                "invalidEntries": invalid_registry_entries,
                "stateChangeContract": state_change_contract,
            },
        ),
        check(
            "Component Atlas has no generic fallback renderer",
            no_component_fallback,
            {"legacyComponentKindPresent": "function componentKind(c)" in html},
        ),
        check(
            "Component Atlas interaction signatures and visual variants are unique",
            not duplicate_signatures and not duplicate_variants,
            {"duplicateSignatures": duplicate_signatures, "duplicateVariants": duplicate_variants},
        ),
        check(
            "Generated museum JavaScript parses",
            javascript_parse["passed"],
            javascript_parse["details"],
        ),
        check(
            "Current generated HTML has a passing 166-entry browser smoke report",
            current_component_smoke,
            {
                "report": smoke_report_path.relative_to(WORKSPACE).as_posix(),
                "expectedHtmlSha256": html_sha256,
                "reportedHtmlSha256": component_smoke_report.get("htmlSha256"),
                "total": component_smoke_report.get("total"),
                "passes": component_smoke_report.get("passes"),
                "failures": component_smoke_report.get("failures"),
            },
        ),
        check("Free-for-dev offering snapshot is complete", c["freeResources"] == 1257 and c["freeCategories"] == 57, {"resources": c["freeResources"], "categories": c["freeCategories"]}),
        check("All museum rooms exist", not missing_sections, missing_sections),
        check("Every visual catalog has a one-to-one renderer", not visual_failures, {"catalogs": {name: value[0] for name, value in visual_catalogs.items()}, "failures": visual_failures}),
        check("Artifact has no external runtime dependencies", not external_dependencies, external_dependencies),
        check("Universal search is present", 'id="commandInput"' in html and "searchItems" in html),
        check("Reduced-motion support is present", "prefers-reduced-motion:reduce" in html and 'id="motionToggle"' in html),
        check("Keyboard skip navigation is present", 'class="skip" href="#main"' in html),
        check("Source rights boundaries are displayed", "Rights & freshness boundaries" in html),
    ]
    passed = all(item["passed"] for item in checks)
    result = {
        "passed": passed,
        "museum": OUTPUT_HTML.relative_to(WORKSPACE).as_posix(),
        "museumBytes": OUTPUT_HTML.stat().st_size,
        "museumSha256": html_sha256,
        "vaultFiles": len(source_paths),
        "embeddedFiles": len(embedded),
        "checks": checks,
    }
    verification_path = OUTPUT_REPORT.with_name("verification-report.json")
    verification_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
