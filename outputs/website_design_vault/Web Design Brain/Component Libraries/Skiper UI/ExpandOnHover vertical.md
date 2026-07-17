---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/interactive
source: "https://skiper-ui.com/v1/skiper53"
access: "free"
retrieved: 2026-07-16
---
# ExpandOnHover vertical

A beautiful vertical hover expand gallery with smooth animations and interactive effects. Features a stunning vertical expand effect that creates depth and visual interest with hover interactions and customizable options.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper53`
- Preview: [open component page](https://skiper-ui.com/v1/skiper53)
- Access at capture: **free**
- Collection: **Crazy Hover**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Try hovering over the images · Observe vertical expand effect
- Registry command: `npx shadcn add @skiper-ui/skiper53` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| images | Array of image objects with src, alt, and code properties |
| className | Additional CSS classes for styling |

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
