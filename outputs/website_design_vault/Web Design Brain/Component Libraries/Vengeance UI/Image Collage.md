---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/layout
source: "https://www.vengenceui.com/components/image-collage"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Image Collage

Interactive scattered image collage toggle

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/image-collage)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/image-collage`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: Framer Motion

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `images` | `CollageImage[]` | `-` | Array of images with specific coordinates and rotation. |
| `className` | `string` | `-` | Additional classes for the outer wrapper. |
| `containerClassName` | `string` | `-` | Additional classes for the image container. |
| `imageClassName` | `string` | `-` | Additional classes for the individual images. |
| `src` | `string` | `-` | Image URL. |
| `x` | `number` | `-` | X offset in scattered state. |
| `y` | `number` | `-` | Y offset in scattered state. |
| `rotate` | `number` | `-` | Rotation in degrees. |
| `alt` | `string` | `-` | Optional alt text. |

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
