from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from collections import Counter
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


def extract_style_registry(html: str) -> dict:
    block_match = re.search(
        r"const STYLE_SPECIMEN_REGISTRY=Object\.freeze\(\{(?P<body>.*?)^\s{4}\}\);",
        html,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not block_match:
        return {"entries": {}, "renderers": set(), "sourceFields": [], "metadataFields": [], "error": "registry block missing"}
    entry_pattern = re.compile(
        r'^\s+"(?P<key>style-\d{3})":styleEntry\(\{(?P<body>.+)\}\),?$',
        flags=re.MULTILINE,
    )
    fields = ("sourceNo", "sourceName", "renderer", "composition", "signature", "marker")
    entries = {}
    for match in entry_pattern.finditer(block_match.group("body")):
        body = match.group("body")
        parsed = {}
        for field in fields:
            value_match = re.search(rf'{field}:"([^"]+)"', body)
            parsed[field] = value_match.group(1) if value_match else ""
        contract_match = re.search(r"contract:\{(?P<body>[^{}]+)\}", body)
        contract = {}
        if contract_match:
            contract = dict(re.findall(r'([a-zA-Z]+):"([^"]+)"', contract_match.group("body")))
        parsed["contract"] = contract
        entries[match.group("key")] = parsed

    renderer_block = re.search(
        r"const STYLE_SPECIMEN_RENDERERS=Object\.freeze\(\{(?P<body>.*?)^\s{4}\}\);",
        html,
        flags=re.MULTILINE | re.DOTALL,
    )
    renderers = set(
        re.findall(r'^\s+"([^"]+)":spec=>', renderer_block.group("body"), flags=re.MULTILINE)
    ) if renderer_block else set()
    source_fields_match = re.search(
        r"const STYLE_SOURCE_FIELDS=Object\.freeze\((\[.*?\])\);",
        html,
    )
    try:
        source_fields = json.loads(source_fields_match.group(1)) if source_fields_match else []
    except json.JSONDecodeError:
        source_fields = []
    metadata_fields = []
    for fields_match in re.finditer(r"fields:Object\.freeze\((\[.*?\])\)", html):
        try:
            metadata_fields.extend(json.loads(fields_match.group(1)))
        except json.JSONDecodeError:
            continue
    error = ""
    if not renderer_block:
        error = "renderer block missing"
    elif not entries:
        error = "registry entries missing"
    return {
        "entries": entries,
        "renderers": renderers,
        "sourceFields": source_fields,
        "metadataFields": metadata_fields,
        "error": error,
    }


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
    style_rows = payload["datasets"].get("styles.csv", [])
    style_data_by_id = {
        f'style-{int(row["No"]):03d}': row
        for row in style_rows
    }
    style_registry_parse = extract_style_registry(html)
    style_registry_entries = style_registry_parse["entries"]
    style_registry_keys = set(style_registry_entries)
    style_data_keys = set(style_data_by_id)
    missing_style_entries = sorted(style_data_keys - style_registry_keys)
    orphaned_style_entries = sorted(style_registry_keys - style_data_keys)
    style_name_mismatches = sorted((
        {
            "id": key,
            "dataName": style_data_by_id[key]["Style Category"],
            "registryName": style_registry_entries[key]["sourceName"],
        }
        for key in style_data_keys & style_registry_keys
        if style_data_by_id[key]["Style Category"] != style_registry_entries[key]["sourceName"]
        or style_data_by_id[key]["No"] != style_registry_entries[key]["sourceNo"]
    ), key=lambda item: item["id"])
    style_renderer_names = [entry["renderer"] for entry in style_registry_entries.values()]
    style_compositions = [entry["composition"] for entry in style_registry_entries.values()]
    style_signatures = [entry["signature"] for entry in style_registry_entries.values()]
    style_markers = [entry["marker"] for entry in style_registry_entries.values()]

    def duplicates(values: list[str]) -> list[str]:
        return sorted(value for value, count in Counter(values).items() if not value or count > 1)

    expected_contract_fields = {
        "layout", "hierarchy", "shape", "type", "material",
        "imagery", "rhythm", "contrast", "motion", "density",
    }
    invalid_style_entries = sorted(
        key
        for key, entry in style_registry_entries.items()
        if any(not entry[field] for field in ("sourceNo", "sourceName", "renderer", "composition", "signature", "marker"))
        or set(entry["contract"]) != expected_contract_fields
        or any(not value for value in entry["contract"].values())
    )
    duplicate_style_signatures = duplicates(style_signatures)
    duplicate_style_compositions = duplicates(style_compositions)
    duplicate_style_renderers = duplicates(style_renderer_names)
    duplicate_style_markers = duplicates(style_markers)
    duplicate_style_structures = []
    structural_owners = {}
    for key, entry in style_registry_entries.items():
        structural_variant = tuple(entry["contract"].get(field, "") for field in sorted(expected_contract_fields))
        if structural_variant in structural_owners:
            duplicate_style_structures.append(
                {"keys": [structural_owners[structural_variant], key], "contract": dict(entry["contract"])}
            )
        else:
            structural_owners[structural_variant] = key
    suspicious_style_pairs = []
    style_entry_items = list(style_registry_entries.items())
    for index, (left_key, left_entry) in enumerate(style_entry_items):
        for right_key, right_entry in style_entry_items[index + 1:]:
            shared = [
                field for field in expected_contract_fields
                if left_entry["contract"].get(field) == right_entry["contract"].get(field)
            ]
            if len(shared) >= 8:
                suspicious_style_pairs.append(
                    {
                        "keys": [left_key, right_key],
                        "sharedDimensions": sorted(shared),
                        "differenceCount": len(expected_contract_fields) - len(shared),
                    }
                )
    source_style_fields = list(style_rows[0]) if style_rows else []
    metadata_field_counts = Counter(style_registry_parse["metadataFields"])
    missing_metadata_fields = sorted(set(source_style_fields) - set(metadata_field_counts))
    orphaned_metadata_fields = sorted(set(metadata_field_counts) - set(source_style_fields))
    duplicate_metadata_fields = sorted(field for field, count in metadata_field_counts.items() if count > 1)
    incomplete_source_style_rows = sorted(
        f'style-{int(row["No"]):03d}'
        for row in style_rows
        if set(row) != set(source_style_fields) or any(not str(row[field]).strip() for field in source_style_fields)
    )
    interactive_style_renderer = all(
        marker in html
        for marker in (
            "const STYLE_SPECIMEN_REGISTRY=Object.freeze",
            "const STYLE_SPECIMEN_RENDERERS=Object.freeze",
            "function styleEntry(config)",
            "function styleRegistryAudit()",
            "function styleSpecForRow(source)",
            "function styleVisual(source,mode)",
            "function openStyleSpecimen(spec,trigger)",
            "function styleMetadataHTML(spec)",
            "function styleContractHTML(spec)",
            "async function runStyleSalonSmoke()",
            "window.runStyleSalonSmoke=runStyleSalonSmoke",
            "data-style-marker=",
            "data-style-fingerprint=",
            "data-style-source-id=",
            "data-style-field=",
        )
    )
    no_style_fallback = all(
        marker not in html
        for marker in (
            "function styleScene(s)",
            "function styleVars(s)",
            "function styleSceneMarkup(scene,s)",
        )
    ) and all(
        marker in html
        for marker in (
            "throw new Error('Unregistered Style Salon record: '+id)",
            "throw new Error('Missing Style Salon renderer: '+spec.renderer)",
        )
    )
    style_smoke_report_path = OUTPUT_REPORT.with_name("style-smoke-report.json")
    try:
        style_smoke_report = json.loads(style_smoke_report_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        style_smoke_report = {}
    style_smoke_registry = style_smoke_report.get("registry", {})
    style_smoke_entries = style_smoke_report.get("entries", [])
    current_style_smoke = (
        style_smoke_report.get("passed") is True
        and style_smoke_report.get("total") == len(style_rows) == 84
        and style_smoke_report.get("passes") == len(style_rows)
        and style_smoke_report.get("failures") == []
        and style_smoke_report.get("duplicateDomFingerprints") == []
        and style_smoke_report.get("htmlSha256") == html_sha256
        and style_smoke_registry.get("dataCount") == 84
        and style_smoke_registry.get("registryCount") == 84
        and style_smoke_registry.get("rendererCount") == 84
        and len(style_smoke_entries) == 84
        and len({entry.get("domFingerprint") for entry in style_smoke_entries}) == 84
    )
    product_rows = payload["datasets"].get("products.csv", [])
    source_product_fields = list(product_rows[0]) if product_rows else []
    product_data_keys = {f'product-{int(row["No"]):03d}' for row in product_rows}
    product_static_renderer = all(
        marker in html
        for marker in (
            "const PRODUCT_SOURCE_FIELDS=Object.freeze",
            "const PRODUCT_SPECIMEN_LIST=Object.freeze(products.map(productEntry))",
            "const PRODUCT_SPECIMEN_REGISTRY=Object.freeze",
            "const PRODUCT_SPECIMEN_RENDERERS=Object.freeze",
            "function productEntry(source)",
            "function productRegistryAudit()",
            "function productSpecForRow(source)",
            "function productVisual(source,mode)",
            "function productInspectorHTML(spec)",
            "function openProductSpecimen(spec,trigger)",
            "async function runProductDirectionsSmoke()",
            "window.runProductDirectionsSmoke=runProductDirectionsSmoke",
            "data-product-source-no=",
            "data-product-renderer=",
            "data-product-composition=",
            "data-product-marker=",
            "data-product-fingerprint=",
            "data-product-field=",
        )
    )
    no_product_fallback = all(
        marker not in html
        for marker in (
            "function productArchetype(p)",
            "function productMarkup(a,p)",
        )
    ) and all(
        marker in html
        for marker in (
            "throw new Error('Unregistered Product Directions record: '+id)",
            "throw new Error('Missing Product Directions renderer: '+spec.renderer)",
        )
    )
    declared_product_fields_match = (
        f"const PRODUCT_SOURCE_FIELDS=Object.freeze({json.dumps(source_product_fields, separators=(',', ':'))})" in html
    )
    incomplete_source_product_rows = sorted(
        f'product-{int(row["No"]):03d}'
        for row in product_rows
        if set(row) != set(source_product_fields) or any(not str(row[field]).strip() for field in source_product_fields)
    )
    product_smoke_report_path = OUTPUT_REPORT.with_name("product-smoke-report.json")
    try:
        product_smoke_report = json.loads(product_smoke_report_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        product_smoke_report = {}
    product_smoke_registry = product_smoke_report.get("registry", {})
    product_smoke_entries = product_smoke_report.get("entries", [])
    product_smoke_ids = {entry.get("id") for entry in product_smoke_entries}
    current_product_smoke = (
        product_smoke_report.get("passed") is True
        and product_smoke_report.get("total") == len(product_rows) == 192
        and product_smoke_report.get("passes") == len(product_rows)
        and product_smoke_report.get("failures") == []
        and product_smoke_report.get("duplicateDomFingerprints") == []
        and product_smoke_report.get("htmlSha256") == html_sha256
        and product_smoke_registry.get("dataCount") == 192
        and product_smoke_registry.get("registryCount") == 192
        and product_smoke_registry.get("rendererCount") == 192
        and len(product_smoke_entries) == 192
        and product_smoke_ids == product_data_keys
        and len({entry.get("renderer") for entry in product_smoke_entries}) == 192
        and len({entry.get("composition") for entry in product_smoke_entries}) == 192
        and len({entry.get("signature") for entry in product_smoke_entries}) == 192
        and len({entry.get("domFingerprint") for entry in product_smoke_entries}) == 192
    )
    chart_rows = payload["datasets"].get("charts.csv", [])
    icon_rows = payload["datasets"].get("icons.csv", [])
    stack_dataset_names = sorted(name for name in payload["datasets"] if name.startswith("stacks/"))
    dedicated_dataset_names = {"styles.csv", "colors.csv", "typography.csv", "products.csv", "landing.csv", "charts.csv", "icons.csv", "motion.csv", "google-fonts.csv"}
    knowledge_tile_count = sum(len(rows) for name, rows in payload["datasets"].items() if name not in dedicated_dataset_names)
    source_chart_fields = list(chart_rows[0]) if chart_rows else []
    source_icon_fields = list(icon_rows[0]) if icon_rows else []
    visual_lab_static_renderer = all(
        marker in html
        for marker in (
            "const VDL_SOURCE_PATHS=Object.freeze",
            "const VDL_CHART_SOURCE_FIELDS=Object.freeze",
            "const VDL_ICON_SOURCE_FIELDS=Object.freeze",
            "const VDL_CHART_RENDERERS=Object.freeze",
            "const ICON_PATHS=Object.freeze",
            "function openChartSpecimen",
            "function openIconSpecimen",
            "function runVisualDecisionLabSmoke",
            "window.runVisualDecisionLabSmoke=runVisualDecisionLabSmoke",
            "data-vdl-chart-specimen",
            "data-vdl-icon-specimen",
            "data-source-path=",
            "Complete source metadata",
            "Practical usage guidance",
            "UI UX Pro Max/Chart Selection.md",
            "UI UX Pro Max/Icon Catalog.md",
            "UI UX Pro Max/UX Guidelines.md",
            "UI UX Pro Max/Application Interface Guidelines.md",
            "UI UX Pro Max/Stack Guidance Index.md",
            "Foundations/Accessible Motion.md",
            "throw new Error('Unregistered Visual Decision Lab chart: '+i)",
            "throw new Error('Unregistered Visual Decision Lab icon: '+name)",
        )
    )
    declared_chart_fields_match = (
        f"const VDL_CHART_SOURCE_FIELDS=Object.freeze({json.dumps(source_chart_fields, separators=(',', ':'))})" in html
    )
    declared_icon_fields_match = (
        f"const VDL_ICON_SOURCE_FIELDS=Object.freeze({json.dumps(source_icon_fields, separators=(',', ':'))})" in html
    )
    icon_registry_entries = set(re.findall(r'^\s+"([^"]+)":\'<', html, flags=re.MULTILINE))
    icon_source_names = {row.get("Icon Name", "") for row in icon_rows}
    missing_icon_registry_entries = sorted(icon_source_names - icon_registry_entries)
    orphaned_icon_registry_entries = sorted(icon_registry_entries - icon_source_names)
    incomplete_chart_rows = sorted(
        f"chart-{index + 1:03d}"
        for index, row in enumerate(chart_rows)
        if set(row) != set(source_chart_fields) or any(not str(row[field]).strip() for field in source_chart_fields)
    )
    incomplete_icon_rows = sorted(
        f"icon-{index + 1:03d}"
        for index, row in enumerate(icon_rows)
        if set(row) != set(source_icon_fields) or any(not str(row[field]).strip() for field in source_icon_fields)
    )
    visual_smoke_report_path = OUTPUT_REPORT.with_name("visual-lab-smoke-report.json")
    try:
        visual_smoke_report = json.loads(visual_smoke_report_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        visual_smoke_report = {}
    current_visual_smoke = (
        visual_smoke_report.get("passed") is True
        and visual_smoke_report.get("charts") == len(chart_rows) == 25
        and visual_smoke_report.get("icons") == len(icon_rows) == 105
        and visual_smoke_report.get("knowledge") == knowledge_tile_count
        and visual_smoke_report.get("stacks") == len(stack_dataset_names) == 22
        and visual_smoke_report.get("failures") == []
        and visual_smoke_report.get("htmlSha256") == html_sha256
    )
    visual_catalogs = {
        "AnimMaster family stages": (len(payload["families"]), "motionGrid", "DATA.families.map"),
        "UI motion recipe stages": (len(payload["datasets"].get("motion.csv", [])), "recipeGrid", "recipes.map"),
        "AnimMaster public preview reels": (len(payload["animationPreviews"]), "reelGrid", "items.map"),
        "Component live miniatures": (len(payload["components"]), "componentGrid", "componentVisual(c)"),
        "Rendered style compositions": (len(style_rows), "styleList", "STYLE_SPECIMEN_REGISTRY"),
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
            "Style Salon has exactly 84 explicit source-bound registry entries and renderers",
            len(style_rows) == 84
            and len(style_data_keys) == 84
            and len(style_registry_entries) == 84
            and len(style_registry_parse["renderers"]) == 84
            and interactive_style_renderer,
            {
                "dataRecords": len(style_rows),
                "registryEntries": len(style_registry_entries),
                "rendererEntries": len(style_registry_parse["renderers"]),
                "parseError": style_registry_parse["error"],
                "rendererPresent": interactive_style_renderer,
            },
        ),
        check(
            "Every Style Salon source row resolves one-to-one with no missing or orphaned entry",
            not missing_style_entries
            and not orphaned_style_entries
            and not style_name_mismatches,
            {
                "missing": missing_style_entries,
                "orphans": orphaned_style_entries,
                "sourceMismatches": style_name_mismatches,
            },
        ),
        check(
            "Every Style Salon entry declares a complete renderer, composition, signature, marker, and ten-part visual contract",
            not invalid_style_entries
            and set(style_renderer_names) == style_registry_parse["renderers"]
            and no_style_fallback,
            {
                "invalidEntries": invalid_style_entries,
                "missingRendererDefinitions": sorted(set(style_renderer_names) - style_registry_parse["renderers"]),
                "orphanRendererDefinitions": sorted(style_registry_parse["renderers"] - set(style_renderer_names)),
                "legacyFallbackPresent": any(
                    marker in html
                    for marker in ("function styleScene(s)", "function styleVars(s)", "function styleSceneMarkup(scene,s)")
                ),
            },
        ),
        check(
            "Style Salon signatures and structural variants are unique with no suspicious superficial near-duplicates",
            not duplicate_style_signatures
            and not duplicate_style_compositions
            and not duplicate_style_renderers
            and not duplicate_style_markers
            and not duplicate_style_structures
            and not suspicious_style_pairs,
            {
                "duplicateSignatures": duplicate_style_signatures,
                "duplicateCompositions": duplicate_style_compositions,
                "duplicateRenderers": duplicate_style_renderers,
                "duplicateMarkers": duplicate_style_markers,
                "duplicateStructuralVariants": duplicate_style_structures,
                "suspiciousNearDuplicates": suspicious_style_pairs,
            },
        ),
        check(
            "Every authored styles.csv field is complete and exposed by every style detail",
            style_registry_parse["sourceFields"] == source_style_fields
            and not missing_metadata_fields
            and not orphaned_metadata_fields
            and not duplicate_metadata_fields
            and not incomplete_source_style_rows
            and "spec.metadata[field]" in html,
            {
                "sourceFieldCount": len(source_style_fields),
                "declaredFieldCount": len(style_registry_parse["sourceFields"]),
                "detailFieldCount": len(metadata_field_counts),
                "missingDetailFields": missing_metadata_fields,
                "orphanDetailFields": orphaned_metadata_fields,
                "duplicateDetailFields": duplicate_metadata_fields,
                "incompleteSourceRows": incomplete_source_style_rows,
            },
        ),
        check(
            "Every Style Salon card and detail carries its source id, marker, and rendered fingerprint",
            all(
                marker in html
                for marker in (
                    'data-style-id="',
                    'data-style-source-no="',
                    'data-style-source-id="',
                    'data-style-marker="',
                    'data-style-fingerprint="',
                    "openStyleSpecimen(STYLE_SPECIMEN_REGISTRY[button.dataset.styleId],button)",
                )
            ),
            {
                "cardBinding": "button.dataset.styleId" in html,
                "detailBinding": 'data-style-source-id="' in html,
                "fingerprintBinding": 'data-style-fingerprint="' in html,
            },
        ),
        check(
            "Product Directions has exactly 192 source-bound registry specimens and renderers",
            len(product_rows) == 192
            and len(product_data_keys) == 192
            and product_static_renderer
            and no_product_fallback,
            {
                "dataRecords": len(product_rows),
                "registryMarkersPresent": product_static_renderer,
                "legacyFallbackPresent": any(
                    marker in html
                    for marker in ("function productArchetype(p)", "function productMarkup(a,p)")
                ),
            },
        ),
        check(
            "Every authored products.csv field is complete and exposed by every product detail",
            declared_product_fields_match
            and not incomplete_source_product_rows
            and "spec.metadata[field]" in html
            and all(field in html for field in source_product_fields),
            {
                "sourceFieldCount": len(source_product_fields),
                "declaredFieldsMatch": declared_product_fields_match,
                "incompleteSourceRows": incomplete_source_product_rows,
            },
        ),
        check(
            "Every Product Directions card and detail carries source id, renderer, composition, marker, and fingerprint",
            all(
                marker in html
                for marker in (
                    'data-product-id="',
                    'data-product-source-no="',
                    'data-product-source-id="',
                    'data-product-renderer="',
                    'data-product-composition="',
                    'data-product-marker="',
                    'data-product-fingerprint="',
                    "openProductSpecimen(PRODUCT_SPECIMEN_REGISTRY[button.dataset.productId],button)",
                )
            ),
            {
                "cardBinding": "button.dataset.productId" in html,
                "detailBinding": 'data-product-source-id="' in html,
                "fingerprintBinding": 'data-product-fingerprint="' in html,
            },
        ),
        check(
            "Visual Decision Lab preserves 25 chart choices, 105 icons, knowledge tiles, and 22 stack surfaces",
            len(chart_rows) == 25
            and len(icon_rows) == 105
            and knowledge_tile_count > 0
            and len(stack_dataset_names) == 22
            and visual_lab_static_renderer,
            {
                "charts": len(chart_rows),
                "icons": len(icon_rows),
                "knowledgeTiles": knowledge_tile_count,
                "stacks": len(stack_dataset_names),
                "rendererPresent": visual_lab_static_renderer,
            },
        ),
        check(
            "Every Visual Decision Lab chart and icon exposes complete source metadata fields",
            declared_chart_fields_match
            and declared_icon_fields_match
            and not incomplete_chart_rows
            and not incomplete_icon_rows
            and "VDL_CHART_SOURCE_FIELDS" in html
            and "VDL_ICON_SOURCE_FIELDS" in html,
            {
                "chartFieldCount": len(source_chart_fields),
                "iconFieldCount": len(source_icon_fields),
                "declaredChartFieldsMatch": declared_chart_fields_match,
                "declaredIconFieldsMatch": declared_icon_fields_match,
                "incompleteCharts": incomplete_chart_rows,
                "incompleteIcons": incomplete_icon_rows,
            },
        ),
        check(
            "Every Visual Decision Lab icon row resolves to an explicit stroke specimen with no generic fallback",
            not missing_icon_registry_entries
            and not orphaned_icon_registry_entries
            and "let body='<path d=\"M6 12h12M12 6v12\"/>'" not in html
            and "function iconSVG(name){const body=ICON_PATHS[name];if(!body)throw" in html,
            {
                "missing": missing_icon_registry_entries,
                "orphans": orphaned_icon_registry_entries,
                "legacyPlusFallbackPresent": "let body='<path d=\"M6 12h12M12 6v12\"/>'" in html,
            },
        ),
        check(
            "Current generated HTML has a passing Visual Decision Lab browser smoke report",
            current_visual_smoke,
            {
                "report": visual_smoke_report_path.relative_to(WORKSPACE).as_posix(),
                "expectedHtmlSha256": html_sha256,
                "reportedHtmlSha256": visual_smoke_report.get("htmlSha256"),
                "charts": visual_smoke_report.get("charts"),
                "icons": visual_smoke_report.get("icons"),
                "knowledge": visual_smoke_report.get("knowledge"),
                "stacks": visual_smoke_report.get("stacks"),
                "failures": visual_smoke_report.get("failures"),
            },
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
        check(
            "Current generated HTML has a passing all-84 Style Salon browser smoke report",
            current_style_smoke,
            {
                "report": style_smoke_report_path.relative_to(WORKSPACE).as_posix(),
                "expectedHtmlSha256": html_sha256,
                "reportedHtmlSha256": style_smoke_report.get("htmlSha256"),
                "total": style_smoke_report.get("total"),
                "passes": style_smoke_report.get("passes"),
                "failures": style_smoke_report.get("failures"),
                "duplicateDomFingerprints": style_smoke_report.get("duplicateDomFingerprints"),
            },
        ),
        check(
            "Current generated HTML has a passing all-192 Product Directions browser smoke report",
            current_product_smoke,
            {
                "report": product_smoke_report_path.relative_to(WORKSPACE).as_posix(),
                "expectedHtmlSha256": html_sha256,
                "reportedHtmlSha256": product_smoke_report.get("htmlSha256"),
                "total": product_smoke_report.get("total"),
                "passes": product_smoke_report.get("passes"),
                "failures": product_smoke_report.get("failures"),
                "duplicateDomFingerprints": product_smoke_report.get("duplicateDomFingerprints"),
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
