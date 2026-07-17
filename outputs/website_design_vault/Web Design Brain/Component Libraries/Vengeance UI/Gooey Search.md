---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/button
source: "https://www.vengenceui.com/components/gooey-search"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Gooey Search

Morphing gooey blob search button with animated results

- Category: **Navbar & Docs**
- Documentation: [live page](https://www.vengenceui.com/components/gooey-search)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/gooey-search`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: SVG, Framer Motion

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `items` | `string[]` | `[]` | Strings to search through locally (case-insensitive substring match). Ignored when onSearch is provided. |
| `onSearch` | `(query: string) => Promise<string[]> \| string[]` | `-` | Custom search function for external/async data sources. Overrides the local items filter when supplied. |
| `onSelect` | `(item: string) => void` | `-` | Called when a result item is clicked or activated with Enter. |
| `placeholder` | `string` | `'Type to search...'` | Placeholder text shown inside the expanded search input. |
| `buttonLabel` | `string` | `'Search'` | Label shown on the collapsed pill button before it expands. |
| `debounceMs` | `number` | `500` | Delay in milliseconds before the search runs after the last keystroke. |
| `maxResults` | `number` | `5` | Maximum number of result pills to render. |
| `className` | `string` | `-` | Additional CSS classes for the outermost wrapper. |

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
