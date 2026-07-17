---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/interactive
source: "https://www.vengenceui.com/components/image-reveal-list"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Image Reveal List

Hover-based image reveal tooltip list

- Category: **Tooltip & Marquee**
- Documentation: [live page](https://www.vengenceui.com/components/image-reveal-list)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/image-reveal-list`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `items` | `ImageRevealListItem[]` | `-` | List rows to render with their hover preview image. |
| `className` | `string` | `-` | Additional CSS classes for the wrapper. |
| `id` | `string` | `-` | Stable key for the item. |
| `title` | `string` | `-` | Primary label shown in the row and used as the preview image alt text. |
| `subtitle` | `string` | `-` | Optional secondary label aligned to the end of the row. |
| `image` | `string` | `-` | Image URL shown when the row is hovered. |
| `number` | `string` | `-` | Small leading index or label shown before the title. |
| `href` | `string` | `'#'` | Optional link target for the row. |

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
