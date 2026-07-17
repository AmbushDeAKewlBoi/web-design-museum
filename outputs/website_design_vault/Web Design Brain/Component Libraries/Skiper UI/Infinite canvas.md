---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/navigation
source: "https://skiper-ui.com/v1/skiper73"
access: "paid"
retrieved: 2026-07-16
---
# Infinite canvas

An infinite canvas component that creates a seamless scrolling grid of images with smooth GSAP animations. Supports mouse wheel, touch, and pointer interactions for intuitive navigation.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper73`
- Preview: [open component page](https://skiper-ui.com/v1/skiper73)
- Access at capture: **paid**
- Collection: **Out of the box**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Scroll to navigate the infinite canvas · Drag to move around the canvas · Move mouse to explore the grid · Infinite scroll + drag
- Registry command: `npx shadcn add @skiper-ui/skiper73` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| imageSize | Size of each image in the grid |
| numberOfImages | Total number of images to display |
| imageRootPath | Base path for image files |
| gap | Spacing between grid items |
| className | Additional CSS classes |

## Production analysis

### Interaction and implementation anatomy

Build on semantic nav, links, and buttons. Separate information architecture from the decorative shell, and make open/closed, active, focus, mobile, and overflow states deterministic.

### Accessibility and input

Support logical tab order, Escape to close overlays, focus return, clear current-page indication, and touch-sized targets. Hover-only discovery is insufficient.

### Performance and responsive behavior

Keep cursor spotlights and blur layers decorative. Prefer CSS state transitions; throttle pointer calculations and disable costly effects on coarse pointers.

### Good fit

Use when the visual treatment clarifies location or elevates a marketing shell without obscuring destinations.

### Avoid or simplify when

Avoid experimental navigation in task-heavy products where speed and predictability matter more than novelty.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
