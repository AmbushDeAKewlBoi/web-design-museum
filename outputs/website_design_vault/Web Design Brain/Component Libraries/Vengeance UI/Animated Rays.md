---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/background
source: "https://www.vengenceui.com/components/animated-rays"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Animated Rays

Hero with animated heading

- Category: **Backgrounds**
- Documentation: [live page](https://www.vengenceui.com/components/animated-rays)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/animated-rays`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `react`

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `headline` | `string` | `-` | The main heading text for the hero section. |
| `subtext` | `string` | `-` | Secondary text displayed below the headline. |
| `className` | `string` | `-` | Additional CSS classes for the container. |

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
