---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/form
source: "https://skiper-ui.com/v1/skiper33"
access: "paid"
retrieved: 2026-07-16
---
# Scroll images reveal 002

Perspective scroll effect with grid layout featuring smooth 3D transformations on scroll. Images rotate and translate with depth-based animations using both Framer Motion and GSAP implementations.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper33`
- Preview: [open component page](https://skiper-ui.com/v1/skiper33)
- Access at capture: **paid**
- Collection: **Scroll Effects**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Scroll to trigger 3D image animations · Images rotate and translate in 3D space · Each image has unique animation timing
- Registry command: `npx shadcn add @skiper-ui/skiper33` (premium items may require an entitled account)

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

Keep native form semantics, labels, validation, submission, and focus behavior as the base. Animation can clarify state changes but must not own the data model.

### Accessibility and input

Use persistent labels, programmatic descriptions, clear inline errors, announced status, keyboard operation, and predictable focus. Do not rely on placeholder text, color, or motion alone.

### Performance and responsive behavior

Keep typing synchronous and cheap. Avoid layout-changing animation on every keystroke, debounce expensive suggestions, and reserve space for validation and completion UI.

### Good fit

Useful when animation makes mode, validation, progress, or AI-generation state easier to understand.

### Avoid or simplify when

Avoid novelty that makes entry slower, shifts controls while typing, or obscures ordinary browser behavior such as autofill and password managers.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
