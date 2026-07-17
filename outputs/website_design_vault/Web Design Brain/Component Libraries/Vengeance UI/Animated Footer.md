---
tags:
  - web-design/component
  - web-design/vengeance
  - web-design/navigation
source: "https://www.vengenceui.com/components/animated-footer"
access: "public-source-no-license"
retrieved: 2026-07-16
---
# Animated Footer

Reveal-on-scroll footer with cursor-lit ASCII art and parallax

- Category: **Navbar & Docs**
- Documentation: [live page](https://www.vengenceui.com/components/animated-footer)
- Repository: [Ashutoshx7/VengenceUI](https://github.com/Ashutoshx7/VengenceUI)
- CLI: `npx shadcn@latest add @vengeanceui/animated-footer`
- Documented dependencies: `npm install gsap next-themes clsx tailwind-merge`
- External imports in source: `gsap`, `next-themes`, `react`
- Detected implementation primitives: canvas, GSAP, pointer tracking, scroll observer

## Props

| Prop | Type | Default | Purpose |
|---|---|---|---|
| `leftImage` | `string` | `'/animated-footer/hand-left.jpg'` | Left image URL, sampled into ASCII art. Same-origin or CORS-enabled. |
| `rightImage` | `string` | `'/animated-footer/hand-right.jpg'` | Right image URL, sampled into ASCII art. Same-origin or CORS-enabled. |
| `background` | `string` | `undefined` | Footer background color. Defaults to tailwind classes. |
| `textColor` | `string` | `undefined` | Text color for headings. Defaults to tailwind classes. |
| `asciiChars` | `string` | `'........:::=+xX#0369'` | Character ramp, ordered dark → light, used to render the ASCII art. |
| `charColor` | `string` | `Adaptive` | Color of the ASCII glyphs. Adapts to dark/light mode by default. |
| `hoverColor` | `string` | `'#ff6a00'` | Fill color of a highlighted (hovered) cell. |
| `hoverCharColor` | `string` | `Adaptive` | Glyph color inside a highlighted cell. Adapts to dark/light mode by default. |
| `columns` | `number` | `80` | Number of columns each image is sampled to. |
| `cellSize` | `number` | `20` | Pixel size of each ASCII cell. |
| `fontSize` | `number` | `18` | Font size (px) of the ASCII glyphs. |
| `parallaxStrength` | `number` | `20` | Pointer parallax strength in px; set to 0 to disable. |
| `hoverRadius` | `number` | `8` | Cursor influence radius, in cells, for the hover highlight. |
| `revealOnScroll` | `boolean` | `true` | Play the reveal when the footer scrolls into view (else show immediately). |
| `revealed` | `boolean` | `-` | Controlled reveal. When set, ignores the built-in observer and plays in (true) / out (false) to match — drive it from your own scroll trigger to reveal the footer from behind other content. |
| `className` | `string` | `-` | Additional classes for the root element. |

## Production analysis

### Interaction and implementation anatomy

Build on semantic nav, links, and buttons. Separate information architecture from the decorative shell, and make open/closed, active, focus, mobile, and overflow states deterministic.

### Accessibility and input

Support logical tab order, Escape to close overlays, focus return, clear current-page indication, and touch-sized targets. Hover-only discovery is insufficient.

### Performance and responsive behavior

Keep cursor spotlights and blur layers decorative. Prefer CSS state transitions; throttle pointer calculations and disable costly effects on coarse pointers.

### Good fit

Use when the visual treatment clarifies location or elevates a marketing shell without obscuring destinations.

### Avoid or simplify when

Avoid experimental navigation in task-heavy products where speed and predictability matter more than novelty.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
