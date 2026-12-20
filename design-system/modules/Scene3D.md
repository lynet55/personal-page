# Scene3D

A 3-D scene of coordinate frames, cameras, points, rays, trajectories and wire-grid surfaces, rotated by dragging.

- Frames nest (`in:`), cameras draw as wire frustums, `meshes:` draw curved surfaces as grids of their own coordinate lines.
- Any value can be a formula of slider values (`"=s*mx + dx"`), so geometry moves with the controls.
- Set `view` (azimuth, elevation), `center`, `radius` and `zoom` so the subject fills the plate.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: pinhole
type: scene
tag: pinhole projection
title: Slide the point along its ray and the pixel does not move
view: {azimuth: -62, elevation: 18}
center: [2.8, 0, 0.1]
radius: 3.4
zoom: 2.6
height: 330
params: {mx: 0.24, my: -0.13}
controls:
  - {name: s, label: Depth along the ray, unit: m, min: 1.5, max: 7, step: 0.05, value: 4.5}
  - {name: dx, label: Move off the ray, unit: m, min: -1, max: 1, step: 0.02, value: 0}
derived: {X: "s*mx + dx", Y: "s*my", u: "X/s", v: "Y/s"}
frames:
  - {name: cam, rpy: [-90, 0, -90], labels: [x_c, y_c, z_c], length: 0.8, label: C}
quads:
  - {in: cam, corners: [[-0.75, -0.55, 1], [0.75, -0.55, 1], [0.75, 0.55, 1], [-0.75, 0.55, 1]]}
lines:
  - {in: cam, from: [0, 0, 0], to: ["=7.5*mx", "=7.5*my", 7.5], dashed: true}
  - {in: cam, from: [0, 0, 0], to: ["=X", "=Y", "=s"], highlight: true}
points:
  - {in: cam, at: ["=X", "=Y", "=s"], label: '\mathbf{X}', label_offset: [12, 10]}
  - {in: cam, at: ["=u", "=v", 1], label: '\mathbf{x}', highlight: true, label_offset: [-4, 16]}
readouts:
  - {label: "u (px, f = 500)", expr: "500*u + 320", digits: 1}
  - {label: "v (px)", expr: "500*v + 240", digits: 1}
source: "Drawn from the pinhole model"
caption: "The dashed line is the ray through the pixel $\\mathbf{x}$. Moving $\\mathbf{X}$ along it leaves $u$ and $v$ unchanged; moving it off the ray changes them. Drag to rotate."
```
