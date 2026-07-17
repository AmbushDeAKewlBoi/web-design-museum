---
tags:
  - web-design/notebooklm
  - presentation/workflow
source: "https://github.com/serenakeyitan/awesome-notebookLM-prompts"
retrieved: 2026-07-16
---
# Source-Grounded Slide Workflow

## 1. Prepare the notebook

- Use authoritative, relevant sources and remove duplicates or stale editions.
- Name sources clearly enough to cite and distinguish them.
- Decide whether the deck is source-only or may use verified outside research.
- Write the intended audience, decision, and takeaway before selecting a visual style.

## 2. Build the content spine

- Extract the key claims, evidence, definitions, and caveats.
- Group them into a narrative: context → tension → evidence → implication → action.
- Assign one primary message to each slide.
- Mark claims that require exact numbers, quotations, dates, or source attribution.

## 3. Choose one visual system

Use the [[Web Design Brain/NotebookLM Slide Design/NotebookLM Slide Design Index|style index]]. Match the style to audience and content, not personal novelty. Copy the relevant constraints into the prompt and remove conflicting treatments.

## 4. Generate and inspect

Review the deck for:

- narrative continuity and one-message-per-slide discipline
- hierarchy, alignment, contrast, and readable body copy
- consistent palette, typography, image treatment, and icon language
- accidental Markdown characters, language switching, clipped content, or fabricated labels
- chart scales, legends, units, time ranges, and visual distortion

## 5. Verify before shipping

Run [[Web Design Brain/NotebookLM Slide Design/Citation Verification Gate|Citation Verification Gate]]. Fix or regenerate any unsupported, misleading, fabricated, or numerically inaccurate claim. Re-run the check after edits.

## 6. Export QA

- Inspect the actual PDF/PPT export, not only the editor preview.
- Check every page at presentation size and zoomed-in text size.
- Confirm links, citations, footnotes, page numbers, images, and font rendering.
- Keep the source set and verification report with the final deck for auditability.
