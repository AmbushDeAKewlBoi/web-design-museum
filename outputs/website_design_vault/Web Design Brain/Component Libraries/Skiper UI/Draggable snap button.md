---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/button
source: "https://skiper-ui.com/v1/skiper100"
access: "paid"
retrieved: 2026-07-16
---
# Draggable snap button

A draggable floating button inspired by Vercel's design, with snap-to-boundary behavior, popover menu, and smooth spring animations. Drop in designated area to close View live demo, source code, and implementation details for this paid React component.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper100`
- Preview: [open component page](https://skiper-ui.com/v1/skiper100)
- Access at capture: **paid**
- Collection: **Vercel Unlocked**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Drag the button around and see the snap effect · Click to open menu · Observe the hover interactions · Try dropping the button in the designated area
- Registry command: `npx shadcn add @skiper-ui/skiper100` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| No props required | This component is self-contained and doesn't accept any props |

## Production analysis

### Interaction and implementation anatomy

Use a semantic button or link, keep the label stable, and place decorative layers behind the hit target. Model hover, focus, pressed, disabled, loading, and reduced-motion states explicitly.

### Accessibility and input

Preserve a visible focus indicator, an accessible name, keyboard activation, and a minimum 44×44 CSS-pixel target. Decoration must not replace the label or change the control's role.

### Performance and responsive behavior

Animate transform, opacity, gradients, or pseudo-elements. Avoid pointer-tracking work unless the button is a focal CTA, and do not let press animation shift surrounding layout.

### Good fit

Good for one or two high-value calls to action where extra feedback reinforces hierarchy.

### Avoid or simplify when

Avoid for dense toolbars, repeated table actions, destructive actions that need sober clarity, or every button on a page.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
