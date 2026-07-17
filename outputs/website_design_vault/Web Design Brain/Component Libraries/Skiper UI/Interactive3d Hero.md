---
tags:
  - web-design/component
  - web-design/skiper
  - web-design/cursor
source: "https://skiper-ui.com/v1/skiper36"
access: "paid"
retrieved: 2026-07-16
---
# Interactive3d Hero

Interactive 3D voxel painter with Three.js that allows users to create and manipulate 3D cubes on a grid. Features real-time mouse interaction, cube placement/removal, camera controls.

- Library: [[Web Design Brain/Sources/Skiper UI|Skiper UI]]
- Registry identifier: `skiper36`
- Preview: [open component page](https://skiper-ui.com/v1/skiper36)
- Access at capture: **paid**
- Collection: **Crazy Hero**
- Publicly listed dependencies: `framer-motion`, `three.js`, `react-three-fiber`
- Public interaction classification: Click to add cubes on the grid · Hold Shift + Click to remove cubes · Drag to rotate camera, scroll to zoom
- Registry command: `npx shadcn add @skiper-ui/skiper36` (premium items may require an entitled account)

## Public usage terms shown on the component page

- Free to use and modify in both personal and commercial projects.
- Attribution to Skiper UI is required when using the free version.
- No attribution required with Skiper UI Pro.

## Publicly documented props

| Prop | Description |
|---|---|
| className | CSS classes for the container element |
| backgroundColor | Background color of the 3D scene |
| textColor | Color of the grid lines |
| gridSize | Size of the grid (width and height) |
| gridDivisions | Number of grid divisions |
| gridOpacity | Opacity of the grid lines |
| cubeSize | Size of each cube |
| cubeColor | Color of placed cubes |
| rollOverColor | Color of the hover preview cube |
| rollOverOpacity | Opacity of the hover preview cube |
| cameraPosition | Initial camera position {x, y, z} |
| enablePan | Enable camera panning |
| enableZoom | Enable camera zooming |
| enableRotate | Enable camera rotation |
| initialCubesCount | Number of initial cubes to place randomly |

## Production analysis

### Interaction and implementation anatomy

Treat the pointer effect as progressive enhancement. Maintain a non-pointer base experience, interpolate toward pointer coordinates, and define boundaries and cleanup.

### Accessibility and input

Do not require pointer precision or hover to access content. Disable or simplify on coarse pointers and under reduced-motion preferences.

### Performance and responsive behavior

Use requestAnimationFrame or motion values, avoid React state on every pointer event, cap spawned trail elements, and stop work when off-screen or hidden.

### Good fit

Suitable for expressive portfolios and campaign moments with generous performance budgets.

### Avoid or simplify when

Avoid in productivity apps, touch-first flows, dense interfaces, and pages already using several motion systems.

Related foundation: [[Web Design Brain/Foundations/Accessible Motion|Accessible Motion]], [[Web Design Brain/Foundations/Animation Performance|Animation Performance]], and [[Web Design Brain/Foundations/Progressive Enhancement for Visual Effects|Progressive Enhancement for Visual Effects]].
