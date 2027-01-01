## The whole chapter on one page

### The chain of ideas

1. A small step on a hill: $d\phi = \nabla\phi\cdot d\mathbf r$. So the **gradient** is the steepest way.
2. A small box in a flow: out minus in = **divergence**.
3. A small wheel in a flow: turning = **curl**.
4. Put many small steps, wheels or boxes together. All inner parts cancel. What is left is the edge: end points, rim, skin.

![The chapter as one map](fig:vec-map)

### Formulas

```formula
- $\nabla\phi = (\phi_x, \phi_y, \phi_z)$. Directional derivative $= \nabla\phi\cdot\hat{\mathbf a}$. Maximum rate $= |\nabla\phi|$, along $\nabla\phi$.
- Unit normal to $\phi = c$: $\nabla\phi/|\nabla\phi|$.
- $\nabla\cdot\mathbf F = \partial_x F_1 + \partial_y F_2 + \partial_z F_3$ (scalar). $\nabla\times\mathbf F$ = the determinant (vector).
- $\nabla\cdot\mathbf r = 3$, $\nabla\times\mathbf r = \mathbf 0$, $\nabla\times\nabla\phi = \mathbf 0$, $\nabla\cdot(\nabla\times\mathbf F) = 0$.
- $\nabla\cdot(u\mathbf A) = u\,\nabla\cdot\mathbf A + \mathbf A\cdot\nabla u$.
- Line integral: $\int_C (F_1\,dx + F_2\,dy + F_3\,dz)$; put in the path in one parameter.
- Conservative ($\nabla\times\mathbf F = \mathbf 0$, or $P_y = Q_x$): $\int_A^B \mathbf F\cdot d\mathbf r = \phi(B) - \phi(A)$; closed loop gives 0.
- Divergence theorem: $\oiint_S \mathbf F\cdot d\mathbf S = \iiint_V \nabla\cdot\mathbf F\,dV$.
- Green: $\oint (P\,dx + Q\,dy) = \iint (Q_x - P_y)\,dA$. Area $= \oint x\,dy = -\oint y\,dx = \tfrac12\oint(x\,dy - y\,dx)$.
- Stokes: $\oint_C \mathbf F\cdot d\mathbf r = \iint_S (\nabla\times\mathbf F)\cdot d\mathbf S$.
```

### Facts that GATE asks again and again

```remember
- A directional derivative at a point, with the direction given as a vector or "towards a point".
- The direction of fastest increase is just $\nabla f$ at the point; its size is the maximum rate.
- Line integrals of exact differentials or of $\nabla f$: use end points only (asked in 2016, 2018 and 2019).
- A line integral along an axis where $F_1$ carries a factor $y$ or $z$ is 0.
- Closed-surface flux of a field with constant (or zero) divergence: divergence $\times$ volume.
- Which expression is **not** the area: $\oint y\,dx$ (it is minus the area).
- Matching Gauss, divergence, Stokes and Cauchy to their formulas.
```

### Traps

```watchout
- Use the **unit** vector in a directional derivative.
- "Towards $Q$ from $P$" uses $Q - P$.
- On a curve, $dy = g'(x)\,dx$; do not drop the $g'(x)$.
- $\oint y\,dx$ counter-clockwise is negative.
- The divergence theorem needs a closed surface with the outward normal.
- Divergence gives a number; an option written as a vector cannot be a divergence.
```

### How marks are spread
<!-- gate: skip -->

Vector calculus has carried about 2 marks a paper in GATE EE from 2021 to 2026 (2022 alone had three 2-mark questions), and about 1.5 marks a paper before that. Line integrals and directional derivatives make up most of the questions.
