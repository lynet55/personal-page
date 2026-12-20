# Solution

A worked answer folded under its problem, so the reader can try first; used in exam and tutorial pages.

- `<details class="sol" markdown="1">` with `<summary>Solution</summary>` (or Answer, Answers) directly after the problem paragraph; the blank line after `<summary>` lets Markdown and maths render inside.
- Closed it shows a mono "+ Solution" link in `signal-text`; open, a 2px rule runs down the left of the answer.
- Keep the answer short: the result first, then the key steps. Printing opens every solution.
- Provide: the problem, the answer, the steps.

```html
**Problem.** Solve $y'' + 6y' + 9y = 0$ with $y(0) = 1$, $y'(0) = 1$.

<details class="sol" markdown="1"><summary>Solution</summary>

$(r + 3)^2 = 0$, so $y = (A + Bt)e^{-3t}$; $A = 1$, $B = 4$.
</details>
```
