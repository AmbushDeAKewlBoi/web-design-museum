---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/carousel
source: "https://skiper-ui.com/v1/skiper47"
access: "free"
retrieved: 2026-07-16
---
# Perspective carousel

A beautiful 3D coverflow carousel with smooth animations and customizable navigation. Features a stunning 3D effect that creates depth and visual interest with centered slides and customizable options.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper47`
- Preview: [open component page](https://skiper-ui.com/v1/skiper47)
- Access at capture: **free**
- Collection: **Carousals**
- Publicly listed dependencies: `swiper`, `framer-motion`
- Public interaction classification: Try swiping or dragging images · Try clicking on the pagination dots · Observe 3D coverflow effect with depth and rotation · Optional autoplay with customizable timing
- Registry command: `npx shadcn add @skiper-ui/skiper47` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| images | Array of image objects with src and alt properties |
| className | Additional CSS classes for styling |
| showPagination | Show pagination dots at the bottom |
| showNavigation | Show navigation arrows |
| loop | Enable infinite loop |
| autoplay | Enable automatic slideshow |
| spaceBetween | Space between slides in pixels |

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
