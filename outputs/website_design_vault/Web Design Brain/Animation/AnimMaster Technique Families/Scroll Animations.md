---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Scroll Animations

AnimMaster publicly lists **63** examples in this family. The family covers scroll-linked reveals, pinned sequences, parallax, scrubbed timelines.

## Reusable implementation model

IntersectionObserver for discrete reveals; ScrollTimeline or GSAP ScrollTrigger for continuous mapping; deterministic section geometry.

## Production and accessibility review

Do not hide essential content by default. Avoid scroll hijacking, excessive pinning, and parallax on reading content. Provide a no-motion state.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
