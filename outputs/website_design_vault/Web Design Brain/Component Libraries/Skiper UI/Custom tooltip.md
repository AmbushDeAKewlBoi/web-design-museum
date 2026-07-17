---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/interactive
source: "https://skiper-ui.com/v1/skiper101"
access: "free"
retrieved: 2026-07-16
---
# Custom tooltip

A custom tooltip component built with Radix UI primitives, featuring smooth animations, arrow indicators, and flexible positioning options View live demo, source code, and implementation details for this free React component.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper101`
- Preview: [open component page](https://skiper-ui.com/v1/skiper101)
- Access at capture: **free**
- Collection: **Out of the box**
- Publicly listed dependencies: `@radix-ui/react-tooltip`
- Public interaction classification: Hover to see tooltip · Watch arrow animation
- Registry command: `npx shadcn add @skiper-ui/skiper101` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| sideOffset | Distance from trigger |
| className | Additional CSS classes |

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
