---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/scroll
source: "https://www.vengenceui.com/components/image-scatter"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Image Scatter

Smooth scroll-triggered scattered photo gallery

- Category: **Layout & Cards**
- Documentation: [live page](https://www.vengenceui.com/components/image-scatter)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/image-scatter`
- Documented dependencies: `npm install gsap`
- External imports in source: `gsap`, `gsap/ScrollTrigger`, `react`
- Detected implementation primitives: GSAP

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `data` | `ScatterSet[]` | `-` | Array of sections containing a heading and an array of image URLs. |
| `cardWidth` | `number` | `250` | Width of each scattered image card in pixels. |
| `cardHeight` | `number` | `300` | Height of each scattered image card in pixels. |
| `animationDuration` | `number` | `0.75` | Duration of the scattering animation. |
| `animationOverlap` | `number` | `0.5` | Overlap timing for entering animations. |
| `headingFadeDuration` | `number` | `0.5` | Duration for the heading crossfade. |

## Production analysis

### Interaction and implementation anatomy

Separate scroll measurement from visual interpolation. Use IntersectionObserver for discrete enter/leave states and a scroll-progress value for continuous effects; define the static state before wiring motion.

### Accessibility and input

Content must remain available without scrolling choreography. Respect reduced motion, avoid hijacking native scrolling, and provide non-drag controls for any scroll-position handle.

### Performance and responsive behavior

Do not set React state on every scroll event. Use passive listeners, requestAnimationFrame, motion values, or native scroll timelines; animate transform/opacity and stop observers when no longer needed.

### Good fit

Good for progress indicators, staged storytelling, and gentle section reveals when scroll position genuinely adds context.

### Avoid or simplify when

Avoid pinning long reading sections, moving foreground and background at conflicting speeds, or making users scrub precisely to access content.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
