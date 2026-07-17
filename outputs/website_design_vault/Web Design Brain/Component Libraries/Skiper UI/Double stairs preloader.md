---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/loader
source: "https://skiper-ui.com/v1/skiper10"
access: "paid"
retrieved: 2026-07-16
---
# Double stairs preloader

Advanced staircase preloader with dual-direction animations and complex timing. Features double staircase animations that move from both top and bottom with synchronized timing and smooth easing functions for a more complex and engaging preloader experience.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper10`
- Preview: [open component page](https://skiper-ui.com/v1/skiper10)
- Access at capture: **paid**
- Collection: **preloaders**
- Publicly listed dependencies: `framer-motion`
- Public interaction classification: Watch the double staircase animation · Wait for both staircases to complete
- Registry command: `npx shadcn add @skiper-ui/skiper10` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.


## Production analysis

### Interaction and implementation anatomy

Choose between indeterminate feedback, determinate progress, skeleton structure, and transition masking based on what the system actually knows. Keep completion and cancellation lifecycle explicit.

### Accessibility and input

Expose a concise status with `role=status` or an appropriate progress element, avoid repeated announcements, respect reduced motion, and never trap users behind a decorative intro.

### Performance and responsive behavior

A loader should be cheaper than the work it represents. Prefer CSS, stop loops immediately on completion, and do not delay already-ready content to finish choreography.

### Good fit

Use after a perceptible wait begins, or as a brief branded transition when it does not lengthen the task.

### Avoid or simplify when

Avoid elaborate loaders for sub-300ms work, fake progress, unskippable page intros, and GPU-heavy effects during resource contention.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
