---
title: Key figures
---

All numbers are from the report's locked test sets (256 layouts per scene).

```figure
id: coverage
type: plane
tag: vertical coverage
title: At a wall, the sonar's 20° fan covers a thin band; the camera covers the window
subtitle: "Side view. Vehicle at the origin, wall ahead with a 1.6 m window."
equal: true
xrange: [-1, 11]
yrange: [-5.5, 5.5]
xlabel: 'x^b\ (\mathrm m)'
ylabel: 'z\ (\mathrm m,\ \text{up})'
max_width: 640
controls:
  - {name: W, label: Distance to wall, unit: m, min: 1, max: 10, step: 0.1, value: 4}
  - {name: dz, label: Window offset, unit: m, min: -3.5, max: 3.5, step: 0.1, value: 2}
derived:
  sb: "W*tan(rad(10))"
  cb: "W*tan(rad(29.35))"
  wl: "dz - 0.8"
  wh: "dz + 0.8"
marks:
  - {kind: polygon, points: [[0, 0], [W, "W*tan(rad(29.35))"], [W, "-W*tan(rad(29.35))"]], cls: muted faint}
  - {kind: polygon, points: [[0, 0], [W, sb], [W, "-sb"]], cls: hl hatch}
  - {kind: polygon, points: [[W, -5.5], ["W + 0.25", -5.5], ["W + 0.25", wl], [W, wl]], cls: ink}
  - {kind: polygon, points: [[W, wh], ["W + 0.25", wh], ["W + 0.25", 5.5], [W, 5.5]], cls: ink}
  - {kind: line, from: ["W + 0.6", wl], to: ["W + 0.6", wh], cls: hl thick, label: 'window', label_pos: 0.5, label_off: [8, 0], label_anchor: start}
  - {kind: point, at: [0, 0], shape: square, size: 4, cls: ink, label: 'BlueROV2', label_off: [0, 20]}
  - {kind: line, from: ["0.8*W", "0.4*sb"], to: ["0.55*W", 3.6], cls: hl thin}
  - {kind: text, at: ["0.55*W - 0.1", 3.95], tex: '\text{FLS}\ \pm 10^\circ', anchor: end, cls: hl}
  - {kind: line, from: ["0.7*W", "-0.55*cb"], to: ["0.55*W", -3.6], cls: ink thin}
  - {kind: text, at: ["0.55*W - 0.1", -4.1], tex: '\text{camera}\ \pm 29.35^\circ', anchor: end}
readouts:
  - {label: "Sonar band at the wall", expr: "2*sb", unit: m, digits: 2}
  - {label: "Window seen by sonar", expr: "100*max(0, min(wh, sb) - max(wl, -sb))/1.6", unit: "%", digits: 0}
  - {label: "Window seen by camera", expr: "if(W > 10, 0, 100*max(0, min(wh, cb) - max(wl, -cb))/1.6)", unit: "%", digits: 0}
source: "Sensor geometry from the report, §4.3"
caption: "Move the window up or down. Within about a metre of the vehicle's depth, both sensors see it. Offset by 2 m, the sonar reads the wall as solid while the camera still sees the opening. This is the walls scene in one picture."
```

```figure
id: walls
type: vbar
tag: walls
title: Through offset windows, sonar alone almost never succeeds and fusion does best on one seed
data: walls.csv
series: model
facet: panel
y: value
ylabel_column: ylabel
highlight: "Sonar + camera, GRU, seed 0"
columns: 2
height: 230
source: "Locked walls test sets, 256 layouts each; report Table 10"
caption: "Left: windows offset in depth. Right: the control set with every window at the start depth, which both sensors can see. Sonar-only policies mostly stall in front of the first wall (86–90 % of episodes end at the time limit)."
```

```figure
id: clutter
type: bar
tag: 3D clutter
title: In open 3D clutter, adding the camera does not beat sonar alone
data: clutter.csv
label: policy
value: value
unit: "%"
highlight: "Sonar, GRU, seed 0"
source: "Locked suspended-3D-clutter test set, 256 five-goal sequences; report Table 11"
caption: "Success means reaching all five subgoals. The privileged policy sees true obstacle geometry and is not deployable; its 23 pp lead over sonar alone estimates the cost of partial observability."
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
ylabel_column: ylabel
highlight: "GRU (recurrent)"
columns: 2
height: 210
source: "Matched seed-0 policies, 256 layouts each; report Tables 10 and 11"
caption: "Walls: +44.5 pp (p < 0.0001); the memoryless policy ends half its episodes at the time limit. 3D clutter: +4.7 pp, not significant (p = 0.26), with 28 % fewer collisions."
```
