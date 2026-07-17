---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/text
source: "https://www.vengenceui.com/components/cursor-card"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Cursor Card

Inline text link with cursor tracking preview card

- Category: **Tooltip & Marquee**
- Documentation: [live page](https://www.vengenceui.com/components/cursor-card)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/cursor-card`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`, `react-dom`
- Detected implementation primitives: Framer Motion, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `children` | `React.ReactNode` | `-` | The text or element that triggers the hover effect. |
| `image` | `string` | `-` | The URL of the image to display in the hover card. |
| `description` | `string` | `-` | The description text to display in the hover card. |
| `href` | `string` | `'#'` | The destination URL for the link. |
| `className` | `string` | `-` | Additional CSS classes for the link element. |

## Production analysis

### Interaction and implementation anatomy

Keep a stable semantic text node or accessible equivalent, then layer animated glyphs or masks for presentation. Define how width changes, wrapping, and localization behave.

### Accessibility and input

Prevent screen readers from announcing intermediate characters repeatedly. Respect reduced motion, preserve selectable/copyable text where appropriate, and never encode meaning only through animation.

### Performance and responsive behavior

Avoid one permanent animation object per character for long passages. Limit splitting to short headlines and clean up timers, observers, and animation instances.

### Good fit

Best for short hero phrases, numeric milestones, or state changes where motion supports attention.

### Avoid or simplify when

Avoid for body copy, rapidly updating assistive announcements, or text whose layout must remain perfectly stable.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
