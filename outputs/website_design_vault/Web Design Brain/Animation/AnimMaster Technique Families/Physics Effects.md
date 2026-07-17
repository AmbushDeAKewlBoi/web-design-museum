---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Physics Effects

AnimMaster publicly lists **10** examples in this family. The family covers springs, inertia, collisions, elasticity, and constraint-based interactions.

## Reusable implementation model

Use physics for direct manipulation feedback, clamp parameters, and expose deterministic resting states.

## Production and accessibility review

Never require drag-only input. Strong overshoot or endless settling makes interfaces feel imprecise.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
