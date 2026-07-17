---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/layout
source: "https://www.vengenceui.com/components/folder-preview"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Folder Preview

Folder stack visual preview

- Category: **Collections**
- Documentation: [live page](https://www.vengenceui.com/components/folder-preview)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/folder-preview`
- Documented dependencies: `npm install framer-motion clsx tailwind-merge`
- External imports in source: `framer-motion`, `react`
- Detected implementation primitives: SVG, Framer Motion, CSS 3D transforms

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `variant` | `'devi' \| 'rudras' \| 'ardra' \| 'shakti' \| 'kubera' \| 'hari' \| 'ravi' \| 'durga' \| 'nandi'` | `'devi'` | The folder animation and visual style. |
| `images` | `string[]` | `default avatars` | Images used by the image-preview folder variants. |
| `files` | `{ name: string; type?: 'txt' \| 'gif' \| 'mp3' \| 'default' }[]` | `default files` | Files used by the file-list folder variants. |
| `label` | `string` | `-` | Optional label shown below the folder. |
| `size` | `'sm' \| 'md' \| 'lg'` | `'md'` | Folder size. |
| `className` | `string` | `-` | Additional CSS classes. |
| `onClick` | `() => void` | `-` | Optional click handler for the folder wrapper. |

## Production analysis

### Interaction and implementation anatomy

Define content hierarchy first, then grid tracks, spanning rules, breakpoints, and expansion behavior. Ensure the DOM order remains meaningful when the visual layout rearranges.

### Accessibility and input

Keep source order aligned with reading and focus order. Expanded panels need explicit controls and state; hidden content should not remain focusable.

### Performance and responsive behavior

Prefer CSS Grid for composition and animate inner wrappers rather than grid dimensions. Reserve media aspect ratios and avoid measuring every tile every frame.

### Good fit

Useful for feature summaries, dashboards, editorial groupings, and portfolio compositions with varied content weight.

### Avoid or simplify when

Avoid arbitrary bento layouts that give equal visual weight to unrelated content or collapse poorly on narrow screens.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
