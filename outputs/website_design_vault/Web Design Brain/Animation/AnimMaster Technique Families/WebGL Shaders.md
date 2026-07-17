---
tags:
  - web-design/animation
  - web-design/animmaster
source: "https://animmasterlib.dev/"
access: "paid-concept-only"
retrieved: 2026-07-16
---
# WebGL Shaders

AnimMaster publicly lists **18** examples in this family. The family covers fragment shaders, displacement, ripples, noise, image transitions, and fluid effects.

## Reusable implementation model

Separate shader uniforms, textures, lifecycle, resize, and fallback; lazy-load rendering libraries.

## Production and accessibility review

Budget GPU fill rate and texture memory. Canvas needs a DOM equivalent and a still fallback.

## Retrieval checklist

- What user or narrative purpose does the motion serve?
- What is the complete static/no-motion state?
- Which input modes work: keyboard, touch, pointer, switch control?
- Which rendering primitive is cheapest: CSS, SVG, Canvas, or WebGL?
- How is cleanup handled on route change and component unmount?
- How is the effect tested on mid-tier mobile hardware?

See [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]] and [[Web Design Brain/Foundations/Animation Performance|Animation Performance]].
