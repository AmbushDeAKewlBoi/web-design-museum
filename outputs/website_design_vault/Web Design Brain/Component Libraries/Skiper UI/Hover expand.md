---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/interactive
source: "https://skiper-ui.com/v1/skiper35"
access: "paid"
retrieved: 2026-07-16
---
# Hover expand

An interactive project showcase gallery with expandable panels that reveal project images on hover or click. Features smooth spring animations, responsive design for mobile and desktop, and a curated collection of creative projects. Perfect for portfolio displays and project presentations with engaging user interactions.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper35`
- Preview: [open component page](https://skiper-ui.com/v1/skiper35)
- Access at capture: **paid**
- Collection: **Crazy Hover**
- Publicly listed dependencies: `gsap`, `framer-motion`
- Public interaction classification: Hover to expand project panels (desktop) · Click to expand project panels (mobile) · Smooth spring animations for panel expansion
- Registry command: `npx shadcn add @skiper-ui/skiper35` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| none | This component is self-contained and doesn't accept any props |

## Production analysis

### Interaction and implementation anatomy

Define a plain, usable base state before adding transforms, springs, drag, or reveal behavior. Keep interaction state separate from visual interpolation.

### Accessibility and input

Every drag or gesture needs a click/tap and keyboard alternative. Expose names, roles, states, and instructions without relying on animation alone.

### Performance and responsive behavior

Use motion values or requestAnimationFrame for continuous input, clean up listeners, and reduce complexity on coarse pointers or low-power devices.

### Good fit

Use when manipulation helps users understand content or provides meaningful direct feedback.

### Avoid or simplify when

Avoid interaction that exists only to delay access, hides core controls, or competes with scrolling.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
