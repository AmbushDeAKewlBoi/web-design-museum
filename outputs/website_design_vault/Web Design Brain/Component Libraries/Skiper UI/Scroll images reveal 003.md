---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/form
source: "https://skiper-ui.com/v1/skiper34"
access: "free"
retrieved: 2026-07-16
---
# Scroll images reveal 003

Interactive sticky card stack with smooth scroll-based scaling animations. Features a collection of project cards that scale and transform as users scroll, creating an engaging parallax effect with framer-motion animations and Lenis smooth scrolling.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper34`
- Preview: [open component page](https://skiper-ui.com/v1/skiper34)
- Access at capture: **free**
- Collection: **Scroll Effects**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Scroll to see card sticky animations · Observe cards transform and rotate · Feel the smooth scrolling
- Registry command: `npx shadcn add @skiper-ui/skiper34` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| imgUrl | Image URL |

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
