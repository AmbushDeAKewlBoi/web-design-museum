---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/form
source: "https://skiper-ui.com/v1/skiper69"
access: "paid"
retrieved: 2026-07-16
---
# Skiper Number flow

Advanced number flow with formatting options and smooth digit transitions. Features customizable number formatting, smooth flow animations, and configurable display options.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper69`
- Preview: [open component page](https://skiper-ui.com/v1/skiper69)
- Access at capture: **paid**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `framer-motion`, `react-use-measure`, `lucide-react`
- Public interaction classification: Click shuffle to see different formats · Observe smooth flow animations
- Registry command: `npx shadcn add @skiper-ui/skiper69` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| value | Number to display |
| prefix | Text before number |
| suffix | Text after number |
| format | Number formatting type |
| locale | Locale for formatting |
| minimumFractionDigits | Minimum decimal places |
| maximumFractionDigits | Maximum decimal places |
| className | Additional CSS classes |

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
