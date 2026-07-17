---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/form
source: "https://skiper-ui.com/v1/skiper106"
access: "free"
retrieved: 2026-07-16
---
# Smooth caret input

A text input with a custom animated caret that smoothly tracks cursor position using canvas text measurement and spring physics, shown beside a standard input for comparison.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper106`
- Preview: [open component page](https://skiper-ui.com/v1/skiper106)
- Access at capture: **free**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `dialkit`, `framer-motion`
- Public interaction classification: Type in the smooth input · Watch the caret spring to each position · Click to move the cursor · Compare with the normal input below
- Registry command: `npx shadcn add @skiper-ui/skiper106` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| …input props | All native input attributes are supported and forwarded to the inner `<input>` (e.g. type, disabled, readOnly, name, id, autoComplete, onBlur, onFocus, onKeyDown, aria-*) |
| value | Controlled value |
| defaultValue | Initial value for uncontrolled usage |
| onChange | Called when the input value changes |
| className | Classes applied to the inner `<input>` |
| wrapperClassName | Classes applied to the outer rounded container |
| …input props | All native input attributes are forwarded to the inner `<input>` |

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
