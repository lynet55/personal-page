---
title: Key figures
---

All numbers are from the report's locked test sets (256 layouts per scene).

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
