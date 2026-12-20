# StepResponse

A step response computed from the closed-form solution, with the setpoint, the ±2% settling band and live metrics.

- Built with `type: plane`: the response is a `curve` whose formula uses the slider values; the band is a `polygon` in `muted faint`.
- The design under discussion in `hl thick`, a reference design (e.g. ζ = 1) in `muted`.
- Put overshoot and settling time in `readouts`, computed from the same parameters, never typed in.
- Provide: the system and its parameters, which one is the slider. Full rules: Control.md §4.

The figure block (from the gallery post, `posts/_design-system/post.md`):

```figure
id: step
type: plane
tag: step response
title: Less damping buys a faster rise at the price of overshoot
subtitle: "Second-order system, ωₙ = 1 rad/s; ±2% settling band"
xrange: [0, 12]
yrange: [0, 1.6]
xlabel: 't\ (\mathrm s)'
max_width: 640
controls:
  - {name: z, label: Damping ζ, min: 0.15, max: 1, step: 0.01, value: 0.4}
derived: {wd: "sqrt(abs(1 - z^2))"}
marks:
  - {kind: polygon, points: [[0, 0.98], [12, 0.98], [12, 1.02], [0, 1.02]], cls: muted faint}
  - {kind: line, from: [0, 1], to: [12, 1], cls: muted dash, label: 'r = 1', label_pos: 1, label_off: [-4, -8], label_anchor: end}
  - {kind: curve, t: [0, 12], n: 300, x: "t", y: "1 - exp(-t)*(1 + t)", cls: muted}
  - {kind: curve, t: [0, 12], n: 300, x: "t", y: "if(z > 0.995, 1 - exp(-t)*(1 + t), 1 - exp(-z*t)*(cos(wd*t) + z/wd*sin(wd*t)))", cls: hl thick}
readouts:
  - {label: "Overshoot", expr: "if(z > 0.995, 0, 100*exp(-pi*z/wd))", unit: "%", digits: 1}
  - {label: "Settling time ≈ 4/(ζωₙ)", expr: "4/z", unit: s, digits: 1}
source: "Drawn from the closed-form step response"
caption: "Grey: critically damped ($\\zeta = 1$). Drag $\\zeta$ down and watch the overshoot readout climb while the settling band is reached later."
```
