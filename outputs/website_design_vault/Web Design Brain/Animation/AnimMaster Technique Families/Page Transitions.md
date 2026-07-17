---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# Page Transitions

AnimMaster publicly lists **17** examples in this family. The family covers route reveals, wipes, shared elements, loaders, and continuity.

## Reusable implementation model

Integrate with router lifecycle and data readiness; keep exit short and never trap navigation.

## Production and accessibility review

Do not mask slow loading with long choreography. History, focus restoration, and reduced motion must still work.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
