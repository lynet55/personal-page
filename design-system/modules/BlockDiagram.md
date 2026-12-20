# BlockDiagram

Simulink-style block diagram of a control loop: blocks with transfer functions, summing junctions, branch points and every signal named in LaTeX, with the signal the title is about in signal blue.

- Built with `type: stack`: blocks take `tex:` (the transfer function) and `sub:` (its name); `kind: sum` for junctions, `kind: dot` for branch points.
- Forward path left to right, feedback below (`from_side: b`, `to_side: b`), disturbances from above as `style: dashed`.
- Put the junction sign in the wire's `note` (`"+"`, `"−"`); highlight one signal with `style: hl`.
- `top:` leaves room for inputs placed above the first row (negative `at` rows).
- Provide: blocks with their transfer functions, signals and their symbols, which signal to highlight. Full rules: Control.md §3.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: loop
type: stack
tag: block diagram
title: The controller only sees the measured output, not the output itself
subtitle: "Unity-gain reference, disturbance at the plant input, sensor in the feedback path"
width: 900
cols: 7
row_height: 96
top: 70
legend: {learned: "Designed by you", plant: "Plant and sensor", dashed: "Disturbance"}
nodes:
  - {id: r, kind: io, at: [0, 0], size: [70, 40], tex: 'r'}
  - {id: e, kind: sum, at: [1, 0]}
  - {id: C, at: [2, 0], size: [100, 50], tex: 'C(s)', sub: controller, style: learned}
  - {id: s2, kind: sum, at: [3, 0]}
  - {id: d, kind: io, at: [3, -0.62], size: [64, 32], tex: 'd'}
  - {id: G, at: [4, 0], size: [100, 50], tex: 'G(s)', sub: plant, style: plant}
  - {id: j, kind: dot, at: [5, 0]}
  - {id: y, kind: io, at: [6, 0], size: [70, 40], tex: 'y'}
  - {id: H, at: [4, 1], size: [100, 50], tex: 'H(s)', sub: sensor, style: plant}
wires:
  - {from: r, to: e, sig: 'r', note: "+"}
  - {from: e, to: C, sig: 'e'}
  - {from: C, to: s2, sig: 'u'}
  - {from: d, to: s2, style: dashed, sig: 'd'}
  - {from: s2, to: G}
  - {from: G, to: j, sig: 'y', style: hl}
  - {from: j, to: y, style: hl}
  - {from: j, to: H, from_side: b, to_side: r, style: hl}
  - {from: H, to: e, from_side: l, to_side: b, sig: 'y_m', note: "−", label_seg: 0}
source: "Control.md §3"
caption: "One block per transfer function, every wire named, the signal the title is about in signal blue. Signs sit at the junction entries."
```
