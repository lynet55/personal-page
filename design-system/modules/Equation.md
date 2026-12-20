# Equation

Display maths in LaTeX, rendered by MathJax and centred in the text column.

- Inline `$…$`, display `$$…$$`; multi-line with `\begin{aligned}…\end{aligned}` inside `$$`.
- Follow the notation registry: bold vectors (`\mathbf{}`, `\boldsymbol{}` for Greek), Fossen symbols for vehicle dynamics, upright word subscripts (`r_{\max}`).
- Introduce every symbol in the sentence before or after the equation, with its space and size.

```
$$\mathbf{M}\dot{\boldsymbol{\nu}} + \mathbf{C}(\boldsymbol{\nu})\boldsymbol{\nu} + \mathbf{D}(\boldsymbol{\nu})\boldsymbol{\nu} + \mathbf{g}(\boldsymbol{\eta}) = \boldsymbol{\tau}$$
```
