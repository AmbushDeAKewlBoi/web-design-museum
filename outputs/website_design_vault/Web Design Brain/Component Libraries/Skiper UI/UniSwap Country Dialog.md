---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/form
source: "https://skiper-ui.com/v1/skiper20"
access: "paid"
retrieved: 2026-07-16
---
# UniSwap Country Dialog

A modern country selector dialog with real-time search functionality. Features a clean, modern UI with flag display, search capabilities, and seamless integration with React Query for efficient data fetching and caching.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper20`
- Preview: [open component page](https://skiper-ui.com/v1/skiper20)
- Access at capture: **paid**
- Collection: **Web3 Unlocked**
- Publicly listed dependencies: `framer-motion`, `@tanstack/react-query`, `lucide-react`
- Public interaction classification: Click to open country selector · Search countries by name or code
- Registry command: `npx shadcn add @skiper-ui/skiper20` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| isOpen | Controls dialog open/close state |
| onClose | Callback when dialog should close |
| onSelectCountry | Callback when country is selected |
| selectedCountry | Currently selected country or null |
## Commands visible in public documentation

- `npx shadcn-ui@latest add dialog`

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
