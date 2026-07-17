---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/cursor
source: "https://www.vengenceui.com/components/interactive-particles"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Interactive Particles

Image-sampled particles that scatter around the cursor

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/interactive-particles)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/interactive-particles`
- Documented dependencies: `npm install three gsap clsx tailwind-merge`
- External imports in source: `gsap`, `react`, `three`
- Detected implementation primitives: canvas, SVG, GSAP, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `src` | `string` | `-` | Initial image URL to sample particles from. Optional when uploads are allowed. |
| `allowUpload` | `boolean` | `true` | Show an 'Upload image' control so users can supply their own image. |
| `uploadLabel` | `string` | `'Upload image'` | Label for the upload control. |
| `onUpload` | `(file: File) => void` | `-` | Fired with the uploaded File whenever the user picks an image. |
| `maxDimension` | `number` | `480` | Longest edge the source is downscaled to before sampling (caps particle count). |
| `background` | `string` | `'#000000'` | Wrapper background color. |
| `color` | `string` | `'#ffffff'` | Particle tint. Keeps the image's greyscale tones by default. |
| `size` | `number` | `1.2` | Steady-state particle size multiplier. |
| `randomness` | `number` | `1.8` | Steady-state random spread of the particles. |
| `depth` | `number` | `3` | Steady-state depth (z displacement). |
| `touchRadius` | `number` | `0.15` | Cursor touch radius (0–1). |
| `threshold` | `number` | `34` | Brightness cutoff (0–255) below which pixels are discarded. |
| `className` | `string` | `-` | Additional classes for the wrapper element. |

## Production analysis

### Interaction and implementation anatomy

Treat the pointer effect as progressive enhancement. Maintain a non-pointer base experience, interpolate toward pointer coordinates, and define boundaries and cleanup.

### Accessibility and input

Do not require pointer precision or hover to access content. Disable or simplify on coarse pointers and under reduced-motion preferences.

### Performance and responsive behavior

Use requestAnimationFrame or motion values, avoid React state on every pointer event, cap spawned trail elements, and stop work when off-screen or hidden.

### Good fit

Suitable for expressive portfolios and campaign moments with generous performance budgets.

### Avoid or simplify when

Avoid in productivity apps, touch-first flows, dense interfaces, and pages already using several motion systems.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
