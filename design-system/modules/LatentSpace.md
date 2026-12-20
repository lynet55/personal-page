# LatentSpace

A 2-D view of a latent space: one mark per class, labelled in place, with a slider that walks between two codes.

- Built with `type: plane`: one `points` mark per class from the same CSV, split with `filter` on 0/1 class columns.
- Tell classes apart by mark and lightness (`ink` dots, `hl` dots, `muted` rings), never by colour alone; label clusters with `text` marks, not a legend.
- The interpolated code is a `point` whose position is a formula of the slider; show its coordinates in `readouts`.
- Label synthetic or projected data as such in `source`. Provide: the codes (CSV), the class of each, the two endpoints.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: latent
type: plane
tag: latent space
title: Similar scenes land close together in the latent space
subtitle: "Two latent dimensions of 120 encoded depth images; illustrative data"
equal: true
xrange: [-3.2, 3]
yrange: [-2.8, 2.4]
xlabel: 'z_1'
ylabel: 'z_2'
max_width: 600
controls:
  - {name: s, label: Interpolate, min: 0, max: 1, step: 0.01, value: 0.5}
marks:
  - {kind: points, data: latent.csv, filter: "cls_wall > 0.5", x: z1, y: z2, shape: dot, size: 2.6, cls: ink, tip: "Wall"}
  - {kind: points, data: latent.csv, filter: "cls_pillar > 0.5", x: z1, y: z2, shape: dot, size: 2.6, cls: hl, tip: "Pillar"}
  - {kind: points, data: latent.csv, filter: "cls_open > 0.5", x: z1, y: z2, shape: ring, size: 2.6, cls: muted, tip: "Open water"}
  - {kind: line, from: [-1.6, 0.6], to: [1.2, 1.1], cls: ink dash}
  - {kind: point, at: ["-1.6 + 2.8*s", "0.6 + 0.5*s"], shape: square, size: 4, cls: hl, label: 'z(s)', label_off: [10, -10], label_anchor: start}
  - {kind: text, at: [-2.9, 1.6], tex: '\text{wall}', anchor: start}
  - {kind: text, at: [1.4, 2.0], tex: '\text{pillar}', anchor: start}
  - {kind: text, at: [0.9, -2.5], tex: '\text{open water}', anchor: start}
readouts:
  - {label: "z₁", expr: "-1.6 + 2.8*s", digits: 2}
  - {label: "z₂", expr: "0.6 + 0.5*s", digits: 2}
source: "Illustrative data"
caption: "Each class gets its own mark, not only its own colour. Slide along the dashed line to walk from the wall cluster to the pillar cluster."
```
