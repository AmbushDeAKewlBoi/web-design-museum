---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/webgl
source: "https://www.vengenceui.com/components/solar-system"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Solar System

Interactive 3D technology ecosystem orbit animation

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/solar-system)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/solar-system`
- Documented dependencies: `npm install framer-motion lucide-react clsx tailwind-merge`
- External imports in source: `lucide-react`, `react`
- Detected implementation primitives: SVG, CSS 3D transforms

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `centerLogo` | `string \| React.ReactNode` | `OrbitIcon` | Logo element rendered in the center core. If not provided, renders a spinning Orbit icon. |
| `orbits` | `OrbitConfig[]` | `DEFAULT_ORBITS` | Array of orbit configurations mapping items, radius classes, and speeds. |
| `className` | `string` | `-` | Additional CSS classes to override the outer container. |
| `id` | `string` | `-` | Unique identifier for the orbit ring (e.g. 'inner', 'mid'). |
| `name` | `string` | `-` | Display name for the ring in filter options. |
| `radiusClass` | `string` | `-` | CSS variable representing orbit size (e.g. 'var(--radius-inner)'). |
| `radiusPx` | `number` | `-` | Absolute radius in pixels for positioning calculations. |
| `speed` | `number` | `-` | Standard rotation duration in seconds for one full loop. |
| `items` | `SolarSystemItem[]` | `-` | Collection of technology node items orbiting on this ring. |
| `id` | `string` | `-` | Unique identifier for the technology node. |
| `label` | `string` | `-` | Display label for the node. |
| `type` | `string` | `-` | Classification category label (e.g. 'Frontend Library'). |
| `badge` | `string` | `-` | Highlight badge text (e.g. 'Official SDK'). |
| `desc` | `string` | `-` | Detailed summary description of the technology. |
| `color` | `string` | `-` | Hex value of theme highlight color (e.g. '#61DAFB' for React). |
| `svg` | `React.ReactNode` | `-` | Inline SVG element/icon to render inside the node. |
| `code` | `string` | `-` | Sample code snippet to display in the editor sidebar. |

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
