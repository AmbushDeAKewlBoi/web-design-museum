---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/button
source: "https://www.vengenceui.com/components/my-animated-button"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Animated Button

Animated CTA button with shine effect

- Category: **Buttons**
- Documentation: [live page](https://www.vengenceui.com/components/my-animated-button)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/my-animated-button`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: Framer Motion

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `children` | `React.ReactNode` | `'Browse Components'` | The content to be displayed inside the button. |
| `className` | `string` | `''` | Additional CSS classes to apply to the button. |
| `as` | `string` | `'button'` | The HTML element or motion element to render as. |
| `whileTap` | `TargetAndTransition` | `{ scale: 0.97 }` | Framer Motion animation properties for the tap (click) state. |
| `transition` | `Transition` | `{ ...spring }` | Framer Motion transition configuration. |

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
