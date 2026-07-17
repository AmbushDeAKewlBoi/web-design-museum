---
tags:
  - web-design/foundation
retrieved: 2026-07-16
---
# Accessible Motion

Motion is optional unless it communicates information that cannot be conveyed another way. Start with a complete static state, then enhance it.

## Rules

- Honor `prefers-reduced-motion: reduce`; remove large translation, zoom, parallax, continuous loops, and cursor-following effects, or replace them with brief fades.
- Moving content that starts automatically and lasts more than five seconds needs a pause, stop, or hide mechanism.
- Animation triggered by interaction should be disableable unless essential.
- Never flash more than accessibility thresholds; avoid flashing entirely when possible.
- Keep DOM meaning stable while visual glyphs or layers animate.

## Component review

Check keyboard access, touch alternatives, focus visibility, pause control, readable intermediate states, screen-reader announcements, and a no-motion rendering.

Sources: [MDN prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/prefers-reduced-motion), [W3C animation from interactions](https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions.html).
