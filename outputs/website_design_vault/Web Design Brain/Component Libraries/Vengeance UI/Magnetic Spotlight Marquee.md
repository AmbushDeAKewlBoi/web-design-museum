---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/cursor
source: "https://www.vengenceui.com/components/magnetic-spotlight-marquee"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Magnetic Spotlight Marquee

Interactive full-screen marquee with spotlight cursor effect

- Category: **Tooltip & Marquee**
- Documentation: [live page](https://www.vengenceui.com/components/magnetic-spotlight-marquee)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/magnetic-spotlight-marquee`
- Documented dependencies: `npm install gsap clsx tailwind-merge`
- External imports in source: `gsap`, `react`
- Detected implementation primitives: GSAP, pointer tracking

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `images` | `string[]` | `DEFAULT_IMAGES` | Array of image URLs to use in the infinite marquee track. |
| `title` | `string[]` | `['VengeanceUI']` | Array representing lines of the main title. Each element is rendered on its own line. |
| `subtitle` | `string[]` | `['BUILD FASTER', 'SHIP BETTER']` | Array representing lines of the subtitle. |
| `paragraphs` | `string[][]` | `-` | Array of paragraph blocks. Each paragraph block is an array of strings representing individual text lines for the 'wake effect'. |
| `navEmail` | `string` | `'hello@vengeance.ui'` | The email address displayed in the top navigation bar. |
| `navLinks` | `string` | `'Documentation, Components, GitHub'` | Links displayed in the top navigation bar. |
| `footerText` | `string` | `-` | Text displayed at the bottom of the component. |
| `className` | `string` | `-` | Additional CSS classes. |

## Production analysis

### Interaction and implementation anatomy

Treat the pointer effect as progressive enhancement. Maintain a non-pointer base experience, interpolate toward pointer coordinates, and define boundaries and cleanup.

### Accessibility and input

Do not require pointer precision or hover to access content. Disable or simplify on coarse pointers and under reduced-motion preferences.

### Performance and responsive behavior

Use requestAnimationFrame or motion values, avoid React state on every pointer event, cap spawned trail elements, and stop work when off-screen or hidden.

### Good fit

Suitable for expressive portfolios and campaign moments with generous performance budgets.

### Avoid or simplify when

Avoid in productivity apps, touch-first flows, dense interfaces, and pages already using several motion systems.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
