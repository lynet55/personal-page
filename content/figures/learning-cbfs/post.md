---
title: Key figures
---

<div class="stats">
<div class="stat lead"><div class="stat-n">0.7 %</div><div class="stat-l">closed-loop collisions in the maze with the learned CBF filter, against 90 % unfiltered</div><div class="stat-s">Report, Table 3</div></div>
<div class="stat"><div class="stat-n">97.0 %</div><div class="stat-l">held-out states where the sign of h is correct</div><div class="stat-s">Report, Table 3</div></div>
<div class="stat"><div class="stat-n">0.0 %</div><div class="stat-l">of collisions happened with h &gt; 0 at impact</div><div class="stat-s">Report, Table 3</div></div>
</div>

```figure
id: collisions
type: bar
tag: maze, closed loop
title: The learned filter stops almost every collision of a nominal controller that ignores obstacles
data: collisions.csv
label: filter
value: value
unit: "%"
highlight: Learned CBF
source: "150 episodes × 400 steps (20 s), greedy pure-pursuit nominal controller; report Table 3"
caption: "Share of episodes that end in a collision in the maze. The same episodes are run with the nominal command passed through unchanged (no filter) and through the CBF safety filter."
```

```figure
id: datasets
type: bar
tag: training data
title: The boundary set that NUTS finds is small next to the expert-safe data it is cut from
label: set
unit: "k"
value: value
source: "Report, Table 2"
caption: "Thousands of states entering each term of the training objective. Switch between the two worlds. The expert-unsafe set X_N is the sparsest 20 % of the grid-thinned expert positions."
views:
  - view: Maze
    data: datasets.csv
    where: {env: Maze}
  - view: Single obstacle
    data: datasets.csv
    where: {env: Single obstacle}
```
