---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/form
source: "https://skiper-ui.com/v1/skiper105"
access: "paid"
retrieved: 2026-07-16
---
# Auto Scale input

An auto-scaling input for big number entry. Uses the responsive font approach seen in Uniswap and Wise so large amounts stay readable in crypto and finance apps without overflowing.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper105`
- Preview: [open component page](https://skiper-ui.com/v1/skiper105)
- Access at capture: **paid**
- Collection: **Minimal interactions**
- Publicly listed dependencies: `dialkit`
- Public interaction classification: Enter a number · Watch text auto-scale
- Registry command: `npx shadcn add @skiper-ui/skiper105` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| …input props | All native input attributes are supported and forwarded to the inner `<input>` (e.g. disabled, readOnly, name, id, onBlur, onFocus, onKeyDown, aria-*) |
| numberFormat | Locale number format: US, EU, SPACE, CH, IN, NONE, or STRING (free text, no formatting) |
| prefix | Prepended adornment (e.g. $, €, ₹). Scales with the input font size. |
| suffix | Appended adornment (e.g. USD, /mo). Scales with the input font size. |
| placeholder | Empty-state text; auto-derived from numberFormat when omitted |
| minSize | Minimum auto-scale font size in px (default 18) |
| maxSize | Maximum auto-scale font size in px (default 100) |
| value | Controlled formatted value |
| defaultValue | Initial value for uncontrolled usage |
| onChange | Called with the formatted value in e.target.value |
| className | Classes applied to the inner `<input>` |
| wrapperClassName | Classes applied to the flex row wrapping prefix, input, and suffix |
| containerClassName | Classes applied to the outer width-constrained container |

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
