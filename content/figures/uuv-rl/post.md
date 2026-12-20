---
title: Key figures
---

The navigation stack from the report, then results on its locked test sets (256 layouts per scene).

```figure
id: stack
type: stack
tag: mapless stack
title: Two sensors and the vehicle state become four velocity commands
subtitle: "The proposed mapless navigation stack; hover a wire for its size"
width: 900
cols: 6
row_height: 84
top: 34
bottom: 10
legend: false
nodes:
  - {id: cam, at: [1, 0], size: [124, 44], title: Depth camera}
  - {id: fls, at: [1, 1], size: [124, 44], title: FLS}
  - {id: imu, at: [1, 2], size: [124, 48], title: "IMU, DVL,|pressure, goal"}
  - {id: dce, at: [2.05, 0], size: [112, 56], title: "DCE|(frozen)", outline: trap, taper: 0.2, dashed: true, tip: "Frozen β-VAE encoder of the Deep Collision Encoder; latent mean ×0.2"}
  - {id: sect, at: [2.05, 1], size: [118, 46], title: "Sector|features", tint: true, tip: "16 sector minima, front minimum, time-to-collision risk"}
  - {id: x, at: [3.1, 1], size: [16, 228], outline: bar, tex: '\mathbf x_t', tip: "Concatenated actor input, 112 numbers"}
  - {id: pol, at: [4.45, 1], size: [170, 62], math: ['\text{Recurrent policy}', '\pi_\theta(\mathbf a_t \mid o_{\le t})'], math_line: 21, tint: true, tip: "MLP 256 → 128, GRU 128, Gaussian head with tanh"}
  - {id: scl, at: [4.45, 3.55], size: [128, 44], tex: '\text{Scaling}\ \mathbf S', tint: true}
  - {id: sim, at: [2.05, 3.55], size: [150, 112], title: MarineGym, img: img/marinegym_thumb.jpg, tip: "Isaac Sim, BlueROV2 with velocities imposed, 128 parallel environments"}
  - {id: j0, kind: dot, at: [0.28, 0]}
  - {id: j1, kind: dot, at: [0.28, 1]}
  - {id: j2, kind: dot, at: [0.28, 2]}
  - {id: j3, kind: dot, at: [0.28, 3.55]}
groups:
  - {label: exteroceptive, nodes: [cam, fls], pad: 10}
  - {label: proprioceptive, nodes: [imu], pad: 10}
wires:
  - {from: cam, to: dce, sig: 'D_t', tip: "Depth image, 1 × 72 × 128"}
  - {from: dce, to: x, from_side: r, to_side: l, to_off: -84, sig: '\xi^{\mathrm{depth}}_t', tip: "Depth latent, 64"}
  - {from: fls, to: sect, sig: '\mathbf r_t', tip: "Sonar ranges, 64 beams"}
  - {from: sect, to: x, sig: '\xi^{\mathrm{sonar}}_t', tip: "Sonar features, 18"}
  - {from: imu, to: x, from_side: r, to_side: l, to_off: 84, text: "states, goal", tip: "Velocities, attitude, depth, goal and geofence bounds, 30"}
  - {from: x, to: pol, tip: "x_t, 112"}
  - {from: pol, to: pol, sig: '\mathbf h_{t-1}', rise: 24, loop_w: 62}
  - {from: pol, to: scl, sig: '\mathbf a_t', tip: "Normalized action, 4"}
  - {from: scl, to: sim, sig: '\boldsymbol\nu^*_t', style: hl, tip: "Velocity commands u, v, w, r"}
  - {from: sim, to: j3, arrow: false}
  - {from: j3, to: j2, arrow: false, sig: 'o_{t+1}', label_side: left}
  - {from: j2, to: j1, arrow: false}
  - {from: j1, to: j0, arrow: false}
  - {from: j0, to: cam}
  - {from: j1, to: fls}
  - {from: j2, to: imu}
source: "Report, Figure 7"
caption: "The frozen encoder compresses each depth image, the sonar ranges become sector features, and both join the vehicle states and goal in one input vector. The recurrent policy carries its hidden state between steps; its scaled output drives the simulated vehicle, whose next observations close the loop. The critic used in training is not shown."
```

```figure
id: walls
type: bar
tag: walls
title: Through offset windows, sonar alone almost never succeeds and fusion does best on one seed
label: model
value: value
lo: lo
hi: hi
unit: "%"
highlight: "Sonar + camera, GRU, seed 0"
source: "Locked walls test sets, 256 layouts each; report Table 10"
caption: "Whiskers: 95 % bootstrap interval over the 256 layouts (the report gives none for the level set). Offset: windows offset in depth. Level: the control set with every window at the start depth, which both sensors can see. Sonar-only policies mostly stall in front of the first wall (86–90 % of episodes end at the time limit)."
views:
  - view: Offset windows
    data: walls.csv
    where: {panel: Offset windows}
  - view: Level windows
    data: walls.csv
    where: {panel: "Level windows (Δz = 0)"}
```

```figure
id: clutter
type: bar
tag: 3D clutter
title: In open 3D clutter, adding the camera does not beat sonar alone
data: clutter.csv
label: policy
value: value
lo: lo
hi: hi
unit: "%"
highlight: "Sonar, GRU, seed 0"
source: "Locked suspended-3D-clutter test set, 256 five-goal sequences; report Table 11"
caption: "Whiskers: 95 % bootstrap interval over the 256 sequences. Success means reaching all five subgoals. The privileged policy sees true obstacle geometry and is not deployable; its 23 pp lead over sonar alone estimates the cost of partial observability."
```

```figure
id: memory
type: vbar
tag: memory
title: The recurrent actor is decisive through walls and makes little difference in open clutter
data: memory.csv
series: model
facet: panel
y: value
lo: lo
hi: hi
ylabel_column: ylabel
highlight: "GRU (recurrent)"
columns: 2
height: 210
source: "Matched seed-0 policies, 256 layouts each; report Tables 10 and 11"
caption: "Whiskers: 95 % bootstrap interval. Walls: +44.5 pp (p < 0.0001); the memoryless policy ends half its episodes at the time limit. 3D clutter: +4.7 pp, not significant (p = 0.26), with 28 % fewer collisions."
```
