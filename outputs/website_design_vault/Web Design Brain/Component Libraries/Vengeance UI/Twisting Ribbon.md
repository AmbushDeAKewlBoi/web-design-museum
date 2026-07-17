---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/webgl
source: "https://www.vengenceui.com/components/twisting-ribbon"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Twisting Ribbon

3D waving neon ribbon animation

- Category: **Backgrounds**
- Documentation: [live page](https://www.vengenceui.com/components/twisting-ribbon)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/twisting-ribbon`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`
- Detected implementation primitives: canvas

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `className` | `string` | `-` | Additional CSS classes for the container. |
| `segments` | `number` | `400` | Number of geometric segments along the ribbon. |
| `waveSpeed` | `number` | `0.018` | Speed of the ribbon motion. |
| `waveAmplitude` | `number` | `1` | Scale multiplier for the wave height. |
| `twistCycles` | `number` | `6` | Number of full twists across the ribbon length. |
| `lightColors` | `RibbonColors` | `-` | Object containing hex colors (face, foldA, foldB, foldC) for light mode. |
| `darkColors` | `RibbonColors` | `-` | Object containing hex colors (face, foldA, foldB, foldC) for dark mode. |

## Production analysis

### Interaction and implementation anatomy

Separate renderer setup, scene data, interaction mapping, resize handling, asset lifecycle, and a static fallback. Keep shader uniforms and render-loop ownership explicit.

### Accessibility and input

Canvas content needs equivalent text or controls in the DOM. Provide a still fallback for reduced motion, unsupported WebGL, save-data contexts, and assistive technology.

### Performance and responsive behavior

Clamp device pixel ratio, pause when hidden, dispose geometries/materials/textures, limit overdraw, and profile mid-tier mobile GPUs. Lazy-load the entire effect below the critical path.

### Good fit

Reserve for hero moments, visual storytelling, or demonstrations where depth materially supports the message.

### Avoid or simplify when

Avoid as a background behind long text, on low-power target devices, or when a CSS/SVG effect communicates the same idea.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
