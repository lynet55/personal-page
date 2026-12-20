# SignalStack

A signal-flow diagram of a control or learning stack: blocks on a grid, wires that carry a named signal and its tensor shape.

- Block `style`: `learned` (blue spine), `frozen` (hatched spine), `plant` (dotted spine), `plain`; `kind: io` for sensors and inputs, `tensor` for a wire-grid slab, `sum`/`dot` for junctions.
- Every wire: `sig` (LaTeX) and `shape`; mark derived sizes `basis: derived` (†) and assumed ones `basis: assumed` (‡); write `n.s.` where a source does not state a size.
- Routing is right-angled and automatic; steer it with `from_side`/`to_side`, `mid`, `label_seg`.
- `bare: true` and `legend: false` give a diagram with no heading, for export.
- Follow Control.md and ML.md for notation.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: stack
type: stack
tag: signal flow
title: Perception is frozen; only the policy is trained
cols: 4
row_height: 104
legend: {learned: "Trained", frozen: "Pretrained, frozen", plant: "Robot and low-level control", dashed: "Feedback"}
nodes:
  - {id: cam, kind: io, at: [0, 0], title: Depth camera}
  - {id: enc, at: [1, 0], title: Encoder, sub: "frozen", style: frozen}
  - {id: pol, at: [2, 0], title: Policy, sub: "LSTM + MLP", style: learned}
  - {id: bot, at: [3, 0], title: Vehicle, sub: "controller + thrusters", style: plant}
wires:
  - {from: cam, to: enc, sig: 'D_t', shape: "1×96×128"}
  - {from: enc, to: pol, sig: '\mathbf{z}_t', shape: "64×6×8"}
  - {from: pol, to: bot, sig: '\mathbf{a}_t', shape: "4", style: hl}
  - {from: bot, to: cam, from_side: b, to_side: b, mid: 160, style: dashed, text: the scene changes}
source: "Example stack"
caption: "Blocks with a coloured spine show what is trained; every wire carries a named signal and its shape. Hover for detail."
```
