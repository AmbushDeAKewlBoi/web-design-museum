---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/interactive
source: "https://www.vengenceui.com/components/animated-tooltip"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Animated Tooltip

Bouncy SVG-shaped tooltips with spring animations

- Category: **Collections**
- Documentation: [live page](https://www.vengenceui.com/components/animated-tooltip)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/animated-tooltip`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: SVG, Framer Motion

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `children` | `React.ReactNode` | `-` | The trigger label shown inline (usually a word or short phrase). |
| `content` | `React.ReactNode` | `-` | The tooltip body revealed on hover or focus. |
| `accentColor` | `string` | `'#6fbb95'` | Trigger text color while the tooltip is open. |
| `shapeColor` | `string` | `'var(--foreground)'` | Fill color of the tooltip bubble. |
| `textColor` | `string` | `'var(--background)'` | Color of the tooltip text. |
| `className` | `string` | `-` | Additional CSS classes for the inline wrapper. |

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
