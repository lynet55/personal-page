---
title: Key figures
---

<div class="stats">
<div class="stat lead"><div class="stat-n">95.5 %</div><div class="stat-l">best test accuracy of the TinyViT with GE-GLU feed-forward blocks</div><div class="stat-s">Homework 1, Ex. 4</div></div>
<div class="stat"><div class="stat-n">92.45 %</div><div class="stat-l">final accuracy of the first classifier</div><div class="stat-s">Homework 1, Ex. 3</div></div>
</div>

```figure
id: params
type: table
data: params.csv
columns: [Model, Trainable parameters]
caption: "Trainable parameters per model (Homework 1, Ex. 4). A GLU block has three weight matrices instead of two, so a naive swap grows the model by about 3/2. Resizing the hidden width brings GE-GLU and SwiGLU to 71 198 parameters, against 71 242 for the baseline, so the accuracy comparison is fair."
```
