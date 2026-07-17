---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/webgl
source: "https://www.vengenceui.com/components/scroll-dissolve-reveal"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Scroll Dissolve Reveal

A beautiful image dissolve effect driven by scrolling using React Three Fiber and Shaders.

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/scroll-dissolve-reveal)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/scroll-dissolve-reveal`
- Documented dependencies: `npm install @react-three/fiber @react-three/drei three framer-motion clsx tailwind-merge`
- External imports in source: `@react-three/drei`, `@react-three/fiber`, `framer-motion`, `react`, `three`
- Detected implementation primitives: canvas, Framer Motion, React Three Fiber, scroll observer

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `imageFront` | `string` | `-` | The image to display initially and dissolve away. |
| `imageBack` | `string` | `-` | The image to reveal underneath the dissolve effect. |
| `className` | `string` | `-` | Additional CSS classes for the sticky container. |
| `containerClassName` | `string` | `-` | Additional CSS classes for the outer scroll container. |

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
