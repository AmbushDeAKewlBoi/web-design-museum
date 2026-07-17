---
tags:
  - web-design/foundation
retrieved: 2026-07-16
---
# Progressive Enhancement for Visual Effects

The base document must communicate content and support actions without animation, hover, WebGL, or a precision pointer.

## Layering order

1. Semantic HTML and source order
2. Responsive layout and readable themes
3. Keyboard, touch, pointer, and assistive states
4. CSS feedback and transitions
5. Library-driven choreography
6. Canvas/WebGL enhancement with a static fallback

Use feature detection, lazy loading, coarse-pointer checks, reduced-motion preferences, and error boundaries. A failed decorative effect should not break navigation or content.
