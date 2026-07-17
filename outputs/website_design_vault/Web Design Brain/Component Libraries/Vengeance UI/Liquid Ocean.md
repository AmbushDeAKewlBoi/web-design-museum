---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/webgl
source: "https://www.vengenceui.com/components/liquid-ocean"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Liquid Ocean

Animated ocean wave field

- Category: **Backgrounds**
- Documentation: [live page](https://www.vengenceui.com/components/liquid-ocean)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/liquid-ocean`
- Documented dependencies: `npm install @paper-design/shaders-react clsx tailwind-merge`
- External imports in source: `@react-three/fiber`, `react`, `three`, `three/examples/jsm/lights/RectAreaLightUniformsLib.js`
- Detected implementation primitives: canvas, React Three Fiber, scroll observer

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `className` | `string` | `-` | Additional CSS classes. |
| `speed` | `number` | `0.5` | Speed of the ocean wave animation. |
| `color1` | `string` | `'#0066ff'` | Primary ocean color. |
| `color2` | `string` | `'#00ccff'` | Secondary ocean color. |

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
