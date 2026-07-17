# Web Design Museum

An interactive design reference containing the completed Motion Theatre, a Component Atlas with 166 component-specific specimens, Style Salon's 84 source-bound compositions, and 192 source-bound Product Directions.

## Live site

[Open the Web Design Museum](https://ambushdeakewlboi.github.io/web-design-museum/#components)

## Run locally

### Windows

Open PowerShell in this repository and run:

```powershell
powershell -ExecutionPolicy Bypass -File .\START_WEB_DESIGN_MUSEUM.ps1
```

### macOS

Open Terminal in this repository and run:

```bash
bash ./START_WEB_DESIGN_MUSEUM.command
```

The launcher opens `http://127.0.0.1:8765/#components`. Keep the terminal open while browsing and press `Control+C` to stop the server.

## Project layout

- `outputs/web-design-museum/index.html` is the generated single-file museum deployed by GitHub Pages.
- `tools/build_web_design_museum.py` rebuilds the museum.
- `tools/verify_web_design_museum.py` verifies registry coverage and browser-smoke results.
- `tools/web_design_museum_component_atlas.js` contains the exhaustive Component Atlas registry and specimen implementations.
- `tools/web_design_museum_component_atlas.css` contains the Component Atlas presentation layer.
- `tools/web_design_museum_product_directions.js` contains the Product Directions registry, product contracts, and browser smoke suite.
- `tools/web_design_museum_product_directions.css` contains the Product Directions presentation and detail-inspector layer.
- `outputs/website_design_vault/Web Design Brain` contains the notes and inventories used by the build.
- `outputs/web-design-museum/*-report.json` contains coverage, verification, and component/style/product smoke-test evidence.

## Rebuild and verify

From the repository root:

```powershell
python .\tools\build_web_design_museum.py
python .\tools\verify_web_design_museum.py
```

The museum contains independent recreations based on public metadata and design analysis. Source-rights context is included within the site.
