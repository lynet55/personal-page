# InteractiveGeometry

A 2-D drawing computed from formulas and data, with sliders and live readouts: the module for building intuition.

- `controls:` are sliders; `derived:` computes named values from them; marks use plain-string formulas.
- Marks: `curve`, `line`, `point(s)`, `segments`, `path`, `polygon`, `ellipse`, `rects`, `field` (cost map), `text`/`tex`, `image` (annotate a render), `solver` (Gauss–Newton / Levenberg–Marquardt paths), `rays` + `rangebars` (range sensors).
- `readouts:` are the numbers the caption talks about; keep 2–4.
- `equal: true` for geometry; `flip_y: true` for image coordinates.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: tri
type: plane
tag: triangulation
title: Short baselines stretch the uncertainty into a long sliver
subtitle: Top view; each wedge is a ray with angular noise (exaggerated so it is visible)
equal: true
xrange: [-0.6, 10.6]
yrange: [-2.4, 2.4]
xlabel: 'Z\ (\mathrm{m})'
controls:
  - {name: b, label: Baseline b, unit: m, min: 0.1, max: 3, step: 0.05, value: 1.2}
  - {name: Z, label: Depth Z, unit: m, min: 2, max: 9, step: 0.1, value: 6}
  - {name: dd, label: Angular noise, unit: "°", min: 0.2, max: 3, step: 0.1, value: 1}
derived:
  h: "b/2"
  d: "rad(dd)"
  p1: "atan2(-h, Z)"
  p2: "atan2(h, Z)"
  Lr: "1.6*Z"
  nA: "p1 - d"
  nB: "p2 + d"
  nS: "2*h*cos(nB)/sin(nB - nA)"
  nx: "nS*cos(nA)"
  ny: "h + nS*sin(nA)"
  fA: "p1 + d"
  fB: "p2 - d"
  fS: "2*h*cos(fB)/sin(fB - fA)"
  fx: "if(fB - fA > 0.0001, fS*cos(fA), 40)"
  fy: "if(fB - fA > 0.0001, h + fS*sin(fA), 0)"
  aA: "p1 - d"
  aB: "p2 - d"
  aS: "2*h*cos(aB)/sin(aB - aA)"
  ax_: "aS*cos(aA)"
  ay: "h + aS*sin(aA)"
  bA: "p1 + d"
  bB: "p2 + d"
  bS: "2*h*cos(bB)/sin(bB - bA)"
  bx_: "bS*cos(bA)"
  by: "h + bS*sin(bA)"
marks:
  - {kind: polygon, points: [[0, "h"], ["Lr*cos(p1 + d)", "h + Lr*sin(p1 + d)"], ["Lr*cos(p1 - d)", "h + Lr*sin(p1 - d)"]], cls: hatch}
  - {kind: polygon, points: [[0, "-h"], ["Lr*cos(p2 + d)", "-h + Lr*sin(p2 + d)"], ["Lr*cos(p2 - d)", "-h + Lr*sin(p2 - d)"]], cls: hatch}
  - {kind: polygon, points: [["nx", "ny"], ["ax_", "ay"], ["fx", "fy"], ["bx_", "by"]], cls: hl}
  - {kind: line, from: [0, "h"], to: ["Z", 0], cls: ink thin}
  - {kind: line, from: [0, "-h"], to: ["Z", 0], cls: ink thin}
  - {kind: point, at: ["Z", 0], shape: dot, size: 3, cls: hl, label: '\mathbf{X}', label_off: [0, -16]}
  - {kind: point, at: [0, "h"], shape: square, size: 4, cls: ink, label: 'C_1', label_off: [-10, 0], label_anchor: end}
  - {kind: point, at: [0, "-h"], shape: square, size: 4, cls: ink, label: 'C_2', label_off: [-10, 0], label_anchor: end}
readouts:
  - {label: "Parallax angle", expr: "deg(p2 - p1)", unit: "°", digits: 1}
  - {label: "Length of the overlap", expr: "fx - nx", unit: m, digits: 2}
  - {label: "σ_Z for f = 500 px, 1 px noise", expr: "Z*Z/(500*b)", unit: m, digits: 3}
source: "Drawn from the triangulation geometry"
caption: "Hatched wedges are the two noisy rays; the blue diamond is where both agree. Shrink the baseline or push the point away and the diamond stretches along $Z$ far faster than it widens."
```
