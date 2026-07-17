---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/carousel
source: "https://skiper-ui.com/v1/skiper76"
access: "paid"
retrieved: 2026-07-16
---
# Apple Feature Block

Interactive iPhone feature showcase with expandable details, color picker, and carousel navigation. Features smooth transitions and responsive design for both mobile and desktop.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper76`
- Preview: [open component page](https://skiper-ui.com/v1/skiper76)
- Access at capture: **paid**
- Collection: **Out of the box**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Click features to expand details · Hover over feature cards · Swipe through features on mobile · Watch image transitions
- Registry command: `npx shadcn add @skiper-ui/skiper76` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| No props required | This component is self-contained and doesn't accept any props |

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
