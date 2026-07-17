---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/background
source: "https://www.vengenceui.com/components/fluid-morph-bg"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Fluid Morph Background

Organic fluid shape morphing animation

- Category: **Backgrounds**
- Documentation: [live page](https://www.vengenceui.com/components/fluid-morph-bg)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/fluid-morph-bg`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: SVG, Framer Motion

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `className` | `string` | `-` | Additional CSS classes for the container. |
| `duration` | `number` | `4` | The duration of the morphing animation in seconds. |
| `colors` | `string[]` | `['#4f4fea', '#0c27cf', ...]` | The base color palette to use for the morphing shapes. |
| `backgroundColor` | `string` | `'#282886'` | Background color for the scene container. |

## Production analysis

### Interaction and implementation anatomy

Keep the background independent from content and pointer interaction. Define contrast overlays, containment, cropping, theme variants, and a static fallback.

### Accessibility and input

Decorative layers should be hidden from assistive technology and must not reduce text contrast. Disable strong parallax, zoom, or continuous movement for reduced motion.

### Performance and responsive behavior

Constrain paint area, avoid huge blurred layers, pause off-screen animation, and use CSS or SVG before WebGL when visual quality is equivalent.

### Good fit

Use one focal background to establish atmosphere or hierarchy in a hero or campaign section.

### Avoid or simplify when

Avoid stacking several continuous backgrounds, placing them behind dense reading, or spending the critical rendering budget on decoration.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
