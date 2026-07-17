---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/carousel
source: "https://www.vengenceui.com/components/cylinder-carousel"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Cylinder Carousel

Infinite CSS 3D cylinder image carousel

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/cylinder-carousel)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/cylinder-carousel`
- Documented dependencies: `npm install clsx tailwind-merge`
- External imports in source: `react`
- Detected implementation primitives: CSS 3D transforms

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `images` | `CarouselImage[]` | `-` | Array of images to display in the 3D cylinder. |
| `className` | `string` | `-` | Additional classes for the outer wrapper. |
| `containerClassName` | `string` | `-` | Additional classes for the rotating container. |
| `cardClassName` | `string` | `-` | Additional classes for the individual image cards. |
| `animationDuration` | `number` | `32` | Duration of a full rotation in seconds. |
| `cardWidth` | `number` | `250` | Width of each card in pixels. Affects cylinder radius calculation. |
| `src` | `string` | `-` | Image URL. |
| `alt` | `string` | `-` | Optional alt text. |

## Production analysis

### Interaction and implementation anatomy

Separate the slide model, viewport, navigation controls, pagination, and transition layer. Keep the current index as the source of truth and define wrap, drag, keyboard, and autoplay behavior independently.

### Accessibility and input

Provide previous/next controls, keyboard operation, meaningful slide labels, and a pause control for autoplay. Stop auto-rotation on focus and hover; do not expose off-screen slide content as if it were visible.

### Performance and responsive behavior

Reserve media dimensions, preload only neighboring slides, and lazy-load the rest. Use transform for movement and cap concurrent animated layers on mobile.

### Good fit

Useful for optional visual exploration, portfolios, product imagery, and compact media galleries.

### Avoid or simplify when

Avoid hiding essential copy or primary navigation inside rotating content. A static grid is often more discoverable.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
