---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/cursor
source: "https://www.vengenceui.com/components/wave-grid-background"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Wave Grid

Interactive 3D grid of cubes rippling with cursor-driven waves

- Category: **Backgrounds**
- Documentation: [live page](https://www.vengenceui.com/components/wave-grid-background)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/wave-grid-background`
- Documented dependencies: `npm install three clsx tailwind-merge`
- External imports in source: `react`, `three`, `three/addons/postprocessing/EffectComposer.js`, `three/addons/postprocessing/OutputPass.js`, `three/addons/postprocessing/RenderPass.js`, `three/addons/postprocessing/ShaderPass.js`
- Detected implementation primitives: canvas, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `children` | `React.ReactNode` | `-` | Content rendered on top of the animated background. |
| `gridSize` | `number` | `40` | Grid resolution (N×N cubes). |
| `colorBase` | `string` | `'#ffffff'` | Base cube color and scene tint. |
| `colorHigh` | `string` | `'#0055ff'` | Color of the wave peaks. |
| `waveAmplitude` | `number` | `0.4` | Peak displacement multiplier. |
| `waveSpeed` | `number` | `6.0` | Wavefront expansion speed (world units/sec). |
| `waveFrequency` | `number` | `1.2` | Spatial oscillation frequency. |
| `waveWidth` | `number` | `3.0` | Gaussian half-width of the wave ring. |
| `waveMaxHeight` | `number` | `0.4` | Hard clamp on displacement height. |
| `waveJitter` | `number` | `0.2` | Per-cube positional jitter. |
| `autoAnimate` | `boolean` | `true` | Emit gentle random ripples while the cursor is idle. |
| `vignette` | `boolean` | `true` | Apply the vignette + RGB-shift post-processing pass. |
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
