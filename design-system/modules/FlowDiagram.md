# FlowDiagram

A left-to-right pipeline of stages, each with its rate or method, and the signal and size handed to the next.

- Built with `type: stack` on one row; `kind: io` for sensors and inputs, `style: plant` for hardware, `style: learned` for what you design or estimate.
- Every wire carries `sig` (LaTeX) and `shape`; extra detail goes in `note`. Keep `sig` short, the gap between blocks is narrow.
- Highlight the hand-off the title is about (`style: hl`).
- Provide: the stages in order, what each passes on and its size.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: flow
type: stack
tag: flow diagram
title: Every stage hands the next one a smaller, more useful signal
subtitle: "A GNC pipeline, left to right, with the rate of each stage"
width: 900
cols: 5
row_height: 96
legend: {learned: "Estimated or designed", plant: "Hardware"}
nodes:
  - {id: s, kind: io, at: [0, 0], title: Sensors, sub: "IMU 100 Hz|GNSS 5 Hz"}
  - {id: n, at: [1, 0], title: Navigation, sub: "ESKF", style: learned}
  - {id: g, at: [2, 0], title: Guidance, sub: "LOS, 10 Hz", style: learned}
  - {id: c, at: [3, 0], title: Control, sub: "PID + allocation", style: learned}
  - {id: a, at: [4, 0], title: Thrusters, sub: "4 × T200", style: plant}
wires:
  - {from: s, to: n, sig: 'y', shape: "9"}
  - {from: n, to: g, sig: '\hat{\boldsymbol\eta}', shape: "6"}
  - {from: g, to: c, sig: '\chi_d', shape: "1", note: "+ U_d", style: hl}
  - {from: c, to: a, sig: '\mathbf u', shape: "4"}
source: "Example pipeline"
caption: "Read left to right. Rates and sizes sit on the blocks and wires, so the reader never has to guess what flows where."
```
