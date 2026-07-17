---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/carousel
source: "https://www.vengenceui.com/components/ripple-displacement-slider"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Ripple Displacement Slider

Interactive full-screen WebGL slider with fluid ripple displacement transitions

- Category: **Interactive**
- Documentation: [live page](https://www.vengenceui.com/components/ripple-displacement-slider)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/ripple-displacement-slider`
- Documented dependencies: `npm install three @types/three gsap clsx tailwind-merge`
- External imports in source: `gsap`, `react`, `three`
- Detected implementation primitives: canvas, GSAP

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `slides` | `RippleSlide[]` | `DEFAULT_SLIDES` | Array of slides containing titles, descriptions, and background images. |
| `className` | `string` | `-` | Additional CSS classes applied to the container. |
| `title` | `string` | `-` | Main heading text for the slide. |
| `description` | `string` | `-` | Secondary descriptive text. |
| `image` | `string` | `-` | URL to the image used as the background texture. |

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
