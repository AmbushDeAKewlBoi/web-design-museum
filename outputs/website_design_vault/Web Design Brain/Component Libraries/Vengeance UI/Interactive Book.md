---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/webgl
source: "https://www.vengenceui.com/components/interactive-book"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Interactive Book

3D page-flip style book

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/interactive-book)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/interactive-book`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `lucide-react`, `react`
- Detected implementation primitives: Framer Motion, CSS 3D transforms

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `pages` | `Page[]` | `-` | Array of page objects with title and content. |
| `className` | `string` | `-` | Additional CSS classes. |
| `width` | `number` | `400` | Width of the book in pixels. |
| `height` | `number` | `500` | Height of the book in pixels. |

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
