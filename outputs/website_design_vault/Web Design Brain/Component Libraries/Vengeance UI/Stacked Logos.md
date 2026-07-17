---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/layout
source: "https://www.vengenceui.com/components/stacked-logos"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Stacked Logos

Overlapping brand logos

- Category: **Tooltip & Marquee**
- Documentation: [live page](https://www.vengenceui.com/components/stacked-logos)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/stacked-logos`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`
- Detected implementation primitives: SVG, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `logos` | `Logo[]` | `-` | Array of logo objects. |
| `className` | `string` | `-` | Additional CSS classes. |
| `duration` | `number` | `30` | Duration of the animation cycle in seconds. |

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
