---
tags:
  - web-design/foundation
retrieved: 2026-07-16
---
# Animation Performance

Choose the least expensive primitive that achieves the purpose: CSS transitions/keyframes, then WAAPI or a motion library, then Canvas/WebGL for effects that truly require raster or shader rendering.

## Rendering model

- Prefer `transform` and `opacity`; layout properties such as width, height, top, and left can trigger layout or paint.
- Reserve image/video dimensions to prevent layout shift.
- Avoid React state updates for every pointer or scroll event; use animation values, refs, `requestAnimationFrame`, or a library's imperative timeline.
- Pause loops, observers, and renderers when off-screen or when the document is hidden.
- Clean up timelines, event listeners, observers, textures, geometries, materials, and animation frames on unmount.
- Treat `will-change` as a temporary optimization, not a blanket rule.

Source: [web.dev high-performance CSS animations](https://web.dev/articles/animations-guide), [web.dev CLS](https://web.dev/articles/cls).
