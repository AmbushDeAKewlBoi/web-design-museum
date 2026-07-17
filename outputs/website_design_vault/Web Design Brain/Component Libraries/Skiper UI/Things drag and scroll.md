---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/webgl
source: "https://skiper-ui.com/v1/skiper5"
access: "paid"
retrieved: 2026-07-16
---
# Things drag and scroll

In terms of 3D icons, Things is the best out there, so does their infinite grid and the scroll, so I've attempted to recreate and capture that legendary smoothness and feel.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper5`
- Preview: [open component page](https://skiper-ui.com/v1/skiper5)
- Access at capture: **paid**
- Collection: **Out of the box**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Drag to move the grid around · Scroll to navigate the grid · Infinite scroll + drag · While in view items appear
- Registry command: `npx shadcn add @skiper-ui/skiper5` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| imagePathRoot | Root path for the images folder |
| itemCount | Total number of items to display in the grid |
| itemGap | Gap between grid items in pixels |
| columns | Number of columns in the grid |
| itemWidth | Width of each grid item in pixels |
| itemHeight | Height of each grid item in pixels |
| className | Additional CSS classes for styling |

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
