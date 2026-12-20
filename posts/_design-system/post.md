---
title: "Design system gallery"
date: November 2026
summary: One figure per basic module, used to export live previews into the design system.
findings:
  - "Each module is one fenced figure block; this page is the source of the design-system previews."
---

## Charts {#charts}

```figure
id: line
type: line
tag: learning curves
title: A pretrained encoder reaches 90% success in a fifth of the steps
subtitle: Success rate over training, illustrative data
data: curves.csv
x: step
y: value
series: method
highlight: Pretrained encoder
xlabel: Training step (thousands)
ylabel: Success rate
height: 260
source: "Illustrative data"
caption: "One highlighted series in signal blue; the others in context colours with direct labels. Hover to read values."
```

```figure
id: bars
type: bar
tag: comparison
title: The depth foundation model is ahead in the hardest scene
data: success.csv
label: method
value: value
unit: "%"
highlight: Depth foundation model
source: "Illustrative data"
caption: "Horizontal bars, sorted, one highlighted. Hover a bar for its value."
```

```figure
id: panels
type: vbar
tag: grouped results
title: Ours is first in every environment
data: panels.csv
series: model
facet: panel
y: value
ylabel_column: ylabel
highlight: Ours
columns: 3
share_y: true
ymax: 100
height: 200
source: "Illustrative data"
caption: "Small multiples with one shared legend above. Non-highlighted series are hatched, so they separate without extra colours."
```

## Diagrams {#diagrams}

```figure
id: stack
type: stack
tag: signal flow
title: Perception is frozen; only the policy is trained
width: 900
cols: 4
row_height: 104
bottom: 64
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
  - {from: bot, to: cam, from_side: b, to_side: b, mid: 140, style: dashed, text: the scene changes}
source: "Example stack"
caption: "Blocks with a coloured spine show what is trained; every wire carries a named signal and its shape. Hover for detail."
```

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

## Interactive geometry {#interactive}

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

## Text {#text}

| Problem | You know | You solve for |
|---|---|---|
| 2D–2D | Matched pixels in two images | Rotation and the direction of translation |
| 3D–2D (PnP) | Map points and their pixels | The full 6-DoF pose |
| 3D–3D | Two matched point sets | Rigid or similarity transform |

$$\mathbf{M}\dot{\boldsymbol{\nu}} + \mathbf{C}(\boldsymbol{\nu})\boldsymbol{\nu} + \mathbf{D}(\boldsymbol{\nu})\boldsymbol{\nu} + \mathbf{g}(\boldsymbol{\eta}) = \boldsymbol{\tau}$$

## Control and learning diagrams {#control-ml}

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

```figure
id: vae
type: stack
tag: autoencoder
title: The encoder squeezes an image into eight numbers and the decoder rebuilds it
subtitle: "Variational autoencoder; every tensor with its shape"
width: 900
cols: 5
row_height: 150
legend: {learned: "Trained", dashed: "Sampled noise"}
nodes:
  - {id: x, kind: tensor, at: [0, 0], dims: [1, 64, 64], sig: 'x', sub: input image}
  - {id: enc, at: [1, 0], size: [120, 54], title: Encoder, sub: "4 conv, stride 2", style: learned}
  - {id: z, kind: tensor, at: [2, 0], dims: [8, 1, 1], sig: 'z', sub: "μ + σ ⊙ ε"}
  - {id: dec, at: [3, 0], size: [120, 54], title: Decoder, sub: "4 deconv", style: learned}
  - {id: xh, kind: tensor, at: [4, 0], dims: [1, 64, 64], sig: '\hat x', sub: reconstruction}
  - {id: eps, at: [2, 1], size: [110, 40], tex: '\varepsilon \sim \mathcal N(0, I)', style: prior}
wires:
  - {from: x, to: enc}
  - {from: enc, to: z, sig: '\mu,\ \sigma', shape: "2 × 8"}
  - {from: eps, to: z, style: dashed}
  - {from: z, to: dec, style: hl}
  - {from: dec, to: xh}
source: "ML.md"
caption: "Tensors are drawn as wire-grid slabs with their shape below; the bottleneck is the highlighted wire."
```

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

## Text modules {#text-modules}

<div class="stats">
<div class="stat lead"><div class="stat-n">12.4×</div><div class="stat-l">fewer training steps to 90% success</div><div class="stat-s">Fig. 1, illustrative</div></div>
<div class="stat"><div class="stat-n">0.31 m</div><div class="stat-l">mean position error after a 60 s GNSS outage</div><div class="stat-s">Simulated</div></div>
<div class="stat"><div class="stat-n">4</div><div class="stat-l">thrusters, one of them azimuthing</div><div class="stat-s">Vehicle spec</div></div>
</div>

**Problem.** Solve $y'' + 6y' + 9y = 0$ with $y(0) = 1$, $y'(0) = 1$.

<details class="sol" markdown="1"><summary>Solution</summary>

$(r + 3)^2 = 0$, so $y = (A + Bt)e^{-3t}$; $A = 1$, $B = 4$.
</details>
