---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Background Animations

AnimMaster publicly lists **10** examples in this family. The family covers gradients, particles, noise, meshes, rays, and ambient loops.

## Reusable implementation model

Isolate decoration, preserve contrast, pause off-screen, and prefer the least expensive rendering primitive.

## Production and accessibility review

Continuous motion competes with reading and battery life. One ambient system is usually enough.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
