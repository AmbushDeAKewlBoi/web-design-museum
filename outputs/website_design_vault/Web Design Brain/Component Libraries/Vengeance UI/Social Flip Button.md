---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/button
source: "https://www.vengenceui.com/components/social-flip-button"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Social Flip Button

Social icon flip interaction

- Category: **Buttons**
- Documentation: [live page](https://www.vengenceui.com/components/social-flip-button)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/social-flip-button`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`, `react-icons/fa`
- Detected implementation primitives: Framer Motion, CSS 3D transforms

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `platform` | `string` | `-` | The social platform name (e.g. 'twitter', 'github'). |
| `href` | `string` | `-` | Link URL for the social button. |
| `className` | `string` | `-` | Additional CSS classes. |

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
