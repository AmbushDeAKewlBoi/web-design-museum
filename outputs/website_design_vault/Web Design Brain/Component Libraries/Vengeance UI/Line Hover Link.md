---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/interactive
source: "https://www.vengenceui.com/components/line-hover-link"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Line Hover Link

Animated hover underline styles

- Category: **Collections**
- Documentation: [live page](https://www.vengenceui.com/components/line-hover-link)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/line-hover-link`
- Documented dependencies: `No extra dependencies required`
- External imports in source: `react`
- Detected implementation primitives: SVG

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `children` | `React.ReactNode` | `-` | The link text content. |
| `href` | `string` | `-` | The link URL. |
| `className` | `string` | `-` | Additional CSS classes. |
| `variant` | `'slide' \| 'double' \| 'grow' \| 'strike' \| 'fade' \| 'pulse' \| 'swap' \| 'sweep' \| 'bounce' \| 'arc' \| 'scribble'` | `'slide'` | The underline, stroke, or sweep animation style. |

## Production analysis

### Interaction and implementation anatomy

Define a plain, usable base state before adding transforms, springs, drag, or reveal behavior. Keep interaction state separate from visual interpolation.

### Accessibility and input

Every drag or gesture needs a click/tap and keyboard alternative. Expose names, roles, states, and instructions without relying on animation alone.

### Performance and responsive behavior

Use motion values or requestAnimationFrame for continuous input, clean up listeners, and reduce complexity on coarse pointers or low-power devices.

### Good fit

Use when manipulation helps users understand content or provides meaningful direct feedback.

### Avoid or simplify when

Avoid interaction that exists only to delay access, hides core controls, or competes with scrolling.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
