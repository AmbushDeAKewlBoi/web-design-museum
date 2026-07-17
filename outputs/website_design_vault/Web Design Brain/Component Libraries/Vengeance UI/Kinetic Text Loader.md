---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/loader
source: "https://www.vengenceui.com/components/kinetic-text-loader"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Kinetic Text Loader

Typography-based animated loader

- Category: **Loaders**
- Documentation: [live page](https://www.vengenceui.com/components/kinetic-text-loader)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/kinetic-text-loader`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `text` | `string` | `'Loading'` | The text to display. Note: internal animations are optimized for the word 'Loading'. |
| `className` | `string` | `-` | Additional CSS classes for the loader container. |

## Production analysis

### Interaction and implementation anatomy

Choose between indeterminate feedback, determinate progress, skeleton structure, and transition masking based on what the system actually knows. Keep completion and cancellation lifecycle explicit.

### Accessibility and input

Expose a concise status with `role=status` or an appropriate progress element, avoid repeated announcements, respect reduced motion, and never trap users behind a decorative intro.

### Performance and responsive behavior

A loader should be cheaper than the work it represents. Prefer CSS, stop loops immediately on completion, and do not delay already-ready content to finish choreography.

### Good fit

Use after a perceptible wait begins, or as a brief branded transition when it does not lengthen the task.

### Avoid or simplify when

Avoid elaborate loaders for sub-300ms work, fake progress, unskippable page intros, and GPU-heavy effects during resource contention.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
