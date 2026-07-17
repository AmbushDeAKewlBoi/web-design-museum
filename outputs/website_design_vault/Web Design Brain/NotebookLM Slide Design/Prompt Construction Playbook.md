---
tags:
  - web-design/notebooklm
  - presentation/prompting
source: "https://github.com/serenakeyitan/awesome-notebookLM-prompts"
retrieved: 2026-07-16
---
# Prompt Construction Playbook

## The reusable prompt anatomy

Build a slide-generation prompt in this order:

1. **Role and outcome** — name the intended artifact and audience, not just an aesthetic persona.
2. **Source boundary** — identify which uploaded sources may supply factual content and whether outside knowledge is prohibited.
3. **Narrative rule** — define the deck arc and enforce one primary message per slide.
4. **Canvas and background** — aspect ratio, background treatment, texture, grid, or negative-space policy.
5. **Color system** — base, text, accent, supporting colors, chart colors, and contrast constraints.
6. **Typography system** — headline/body roles, weight, scale jump, alignment, and language handling.
7. **Layout grammar** — grids, splits, cards, diagonals, collage, overflow, margins, and recurring navigation.
8. **Image language** — photography, cutouts, illustration, mockups, icons, or abstract geometry.
9. **Content patterns** — cover, comparison, process, timeline, data, quote, architecture, and ending-slide recipes.
10. **Exclusions** — explicitly ban visual defaults that would weaken the direction.
11. **Consistency clause** — require a single visual system across the deck, not unrelated poster-like slides.
12. **Output hygiene** — require clean slide text without Markdown artifacts and preserve the requested language.

## Quality rules learned from the collection

- Use a strong type-size jump; timid hierarchy creates generic slides.
- Prefer asymmetry, grids, deliberate negative space, or a defined modular rhythm over automatic centered layouts.
- Treat large numbers and short phrases as visual anchors.
- Keep imagery stylistically consistent: do not mix cutout collage, realistic mockups, pixel art, and thin-line icons without a deliberate bridge.
- Define how charts inherit the palette and visual language.
- Give the model layout variations so every slide is related without being identical.
- Pair every requested effect with an exclusion list; exclusions suppress common generator defaults.
- Replace vague adjectives such as “modern” with observable constraints.

## Adaptable prompt scaffold

```text
Create a cohesive [deck type] for [audience] using only [source boundary].

Narrative: [arc]; one primary message per slide.
Canvas: [ratio, background, margin/space rules].
Palette: [base, text, accents, contrast rule].
Typography: [headline/body roles and scale hierarchy].
Layout grammar: [grid/split/cards/collage rules].
Imagery: [medium, crop/cutout/icon style].
Required slide patterns: [cover, evidence, comparison, process, conclusion].
Avoid: [generic or conflicting treatments].
Keep all slides inside one visual system. Use [requested language]. Do not expose Markdown syntax in slide text.
```

## Accessibility and production additions

The source collection prioritizes art direction; production prompts should additionally require readable body text, sufficient color contrast, non-color status cues, honest chart axes, captions/alt descriptions where supported, and layouts that survive export without clipped text.
