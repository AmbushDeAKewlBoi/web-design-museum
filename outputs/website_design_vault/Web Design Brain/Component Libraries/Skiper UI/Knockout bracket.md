---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/layout
source: "https://skiper-ui.com/v1/skiper107"
access: "paid"
retrieved: 2026-07-16
---
# Knockout bracket

A Google-style tournament knockout bracket that pages one round at a time. The leftmost round stacks compactly while later rounds center between their feeder matches, with cards, elbow connectors and headers animating to every new layout. View live demo, source code, and implementation details for this paid React component.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper107`
- Preview: [open component page](https://skiper-ui.com/v1/skiper107)
- Access at capture: **paid**
- Collection: **Out of the box**
- Publicly listed dependencies: `framer-motion`, `lucide-react`
- Public interaction classification: Click the right chevron to page forward a round · Watch the bracket re-flow and collapse its height · Click the left chevron to reveal earlier rounds · Winners carry a marker, shootouts show FT (P)
- Registry command: `npx shadcn add @skiper-ui/skiper107` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| rounds | Ordered rounds of the tournament. Every round must have half as many matches as the one before it, ending with a single final |
| initialRound | Index of the round shown as the leftmost column on mount. Defaults to 1 so the earliest round stays behind the left chevron. Clamped to the valid range |
| className | Classes applied to the bracket's outer container |
| Round | A column of the bracket, e.g. "Quarter-finals" |
| Match | One tie. status is "finished" \| "upcoming"; winner is "home" \| "away" and controls the marker and dimming |
| MatchSide | One side of a match. team: null renders a TBD shield; penalties renders shootout scores and the FT (P) badge |
| Team | code is the ISO 3166-1 alpha-2 country code used to load the flag from flagcdn.com |

## Production analysis

### Interaction and implementation anatomy

Define content hierarchy first, then grid tracks, spanning rules, breakpoints, and expansion behavior. Ensure the DOM order remains meaningful when the visual layout rearranges.

### Accessibility and input

Keep source order aligned with reading and focus order. Expanded panels need explicit controls and state; hidden content should not remain focusable.

### Performance and responsive behavior

Prefer CSS Grid for composition and animate inner wrappers rather than grid dimensions. Reserve media aspect ratios and avoid measuring every tile every frame.

### Good fit

Useful for feature summaries, dashboards, editorial groupings, and portfolio compositions with varied content weight.

### Avoid or simplify when

Avoid arbitrary bento layouts that give equal visual weight to unrelated content or collapse poorly on narrow screens.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
