---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/webgl
source: "https://www.vengenceui.com/components/liquid-metal"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Liquid Metal

Metallic fluid shader effect

- Category: **Buttons**
- Documentation: [live page](https://www.vengenceui.com/components/liquid-metal)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/liquid-metal`
- Documented dependencies: `npm install @paper-design/shaders-react clsx tailwind-merge`
- External imports in source: `@paper-design/shaders-react`, `react`

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `children` | `React.ReactNode` | `-` | The button text/content. |
| `icon` | `React.ReactNode` | `-` | Optional icon displayed on the left side of the button. |
| `size` | `'sm' \| 'md' \| 'lg'` | `'md'` | Size variant of the button. |
| `borderWidth` | `number` | `4` | Width of the liquid metal border in pixels. |
| `metalConfig` | `LiquidMetalProps` | `-` | Configuration object for the liquid metal shader effect. |
| `className` | `string` | `-` | Additional CSS classes for the button container. |
| `disabled` | `boolean` | `false` | Whether the button is disabled. |
| `colorBack` | `string` | `'#888888'` | Base background color of the liquid metal effect. |
| `colorTint` | `string` | `'#ffffff'` | Tint/highlight color for the chrome reflections. |
| `speed` | `number` | `0.4` | Animation speed of the fluid movement (0.1 - 2.0 recommended). |
| `repetition` | `number` | `4` | Pattern complexity (1 - 10). |
| `distortion` | `number` | `0.15` | Wave distortion amount (0 - 1). |
| `scale` | `number` | `1` | Scale of the effect texture. |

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
