Vector calculus studies quantities that change from point to point in space, like the temperature in a room (one number at each point) or the electric field around a charge (an arrow at each point). The first tool is the **gradient**. It tells you, at each point, which way the quantity climbs fastest and how steep that climb is. In EE you meet it as $\mathbf E = -\nabla V$.

## Scalar fields, vector fields and the del operator

```definition
- **Scalar field $\phi(x, y, z)$:** a number at each point (temperature, potential $V$).
- **Vector field $\mathbf F(x, y, z) = F_1\mathbf i + F_2\mathbf j + F_3\mathbf k$:** an arrow at each point (velocity, electric field). $F_1, F_2, F_3$ are its components.
- **Del operator:** $\nabla = \mathbf i\dfrac{\partial}{\partial x} + \mathbf j\dfrac{\partial}{\partial y} + \mathbf k\dfrac{\partial}{\partial z}$. On its own it does nothing; it acts on a field.
- **Position vector:** $\mathbf r = x\mathbf i + y\mathbf j + z\mathbf k$, with length $r = \sqrt{x^2 + y^2 + z^2}$.
```

## Gradient

```formula
- **Gradient:** $\nabla\phi = \dfrac{\partial\phi}{\partial x}\mathbf i + \dfrac{\partial\phi}{\partial y}\mathbf j + \dfrac{\partial\phi}{\partial z}\mathbf k$. It is a **vector**.
- $\nabla\phi$ points in the direction in which $\phi$ **increases fastest**. $-\nabla\phi$ is the direction of fastest decrease.
- **Maximum rate of change** of $\phi$ at a point $= |\nabla\phi|$ at that point.
- $\nabla\phi$ is **normal (perpendicular)** to the surface $\phi(x, y, z) = c$. Unit normal: $\hat{\mathbf n} = \dfrac{\nabla\phi}{|\nabla\phi|}$.
- $\nabla(\phi\psi) = \phi\nabla\psi + \psi\nabla\phi$, $\quad \nabla r = \dfrac{\mathbf r}{r}$ (the unit radial vector).
```

### Why the gradient points straight uphill

Stand on a hillside. The height is $\phi(x, y)$. Take a small step $d\mathbf r = (dx, dy)$. How much do you rise?

The step has two parts. Going $dx$ to the east lifts you by (slope to the east) × $dx$. Going $dy$ to the north lifts you by (slope to the north) × $dy$. Together:

$$d\phi = \frac{\partial\phi}{\partial x}dx + \frac{\partial\phi}{\partial y}dy$$

Look at the right side. It is a **dot product** of the step with an arrow made of the two slopes. We give this arrow a name: the gradient. So

$$d\phi = \nabla\phi\cdot d\mathbf r = |\nabla\phi|\,|d\mathbf r|\cos\theta$$

![On a contour map the gradient stands at right angles to the lines and points uphill](fig:vec-grad)

Everything in the box above can now be read from this one line.

- **Largest rise:** $\cos\theta = 1$: walk along $\nabla\phi$. The rise for each metre is then $|\nabla\phi|$.
- **No rise:** $\cos\theta = 0$: walk at right angles to $\nabla\phi$. But the way without rise is the **contour line** ($\phi = c$). So the gradient stands at right angles to the contour line, and in space to the surface $\phi = c$.
- **Any other direction:** only the share $\cos\theta$ counts. This is the directional derivative in the next section. For it the direction must have length 1, because we ask for the rise for **one metre**.

In electricity: $V$ is the height, a charge rolls downhill, so $\mathbf E = -\nabla V$, and $\mathbf E$ stands at right angles to the equipotential surfaces.

```example Worked example 1: a gradient at a point
Find $\nabla\phi$ for $\phi = x^2y + yz^3$ at $(1, 2, 1)$.
:::given $\phi = x^2y + yz^3$
:::find $\nabla\phi$ at $(1, 2, 1)$
:::idea How steep in x, in y, in z: together an arrow uphill.
:::step Partial derivatives.
$\phi_x = 2xy$, $\quad \phi_y = x^2 + z^3$, $\quad \phi_z = 3yz^2$
:::step Put in $(1, 2, 1)$.
$\phi_x = 4$, $\quad \phi_y = 1 + 1 = 2$, $\quad \phi_z = 6$
:::answer $\ans{\nabla\phi = 4\mathbf i + 2\mathbf j + 6\mathbf k}$
:::remember **∇φ = (φ_x, φ_y, φ_z).**
```

## Directional derivative

```formula
- **Directional derivative** of $\phi$ in the direction of a vector $\mathbf a$: $\quad D_{\mathbf a}\phi = \nabla\phi \cdot \hat{\mathbf a} = \nabla\phi \cdot \dfrac{\mathbf a}{|\mathbf a|}$.
- It is the rate of change of $\phi$ per unit distance moved along $\mathbf a$.
- Largest value $|\nabla\phi|$ (along $\nabla\phi$); zero along any direction perpendicular to $\nabla\phi$.
- "Towards the point $Q$" from the point $P$ means $\mathbf a = Q - P$.
```

```example Worked example 2: directional derivative
Find the directional derivative of $\phi = x^2 + y^2 + z^2$ at $(1, 1, 1)$ in the direction of $\mathbf i + 2\mathbf j + 2\mathbf k$.
:::given $\nabla\phi = 2x\mathbf i + 2y\mathbf j + 2z\mathbf k = (2, 2, 2)$ at the point
:::find $\nabla\phi \cdot \hat{\mathbf a}$
:::idea Walk not straight uphill but in another direction: only its share counts.
:::step Make the direction a unit vector.
$|\mathbf a| = \sqrt{1 + 4 + 4} = 3$, $\quad \hat{\mathbf a} = \tfrac13(1, 2, 2)$
:::step Dot product.
$\tfrac13(2 \cdot 1 + 2 \cdot 2 + 2 \cdot 2) = \tfrac{10}{3}$
:::answer $\ans{\tfrac{10}{3} \approx 3.33}$
:::remember **∇φ · unit vector.** Divide by the length!
```

```example Worked example 3: the fastest climb
For $\phi = xy + yz + zx$ at $(1, 2, 3)$, find the direction of fastest increase and the maximum rate of change.
:::given $\nabla\phi = (y + z)\mathbf i + (x + z)\mathbf j + (x + y)\mathbf k$
:::find direction and $|\nabla\phi|$
:::idea The arrow itself shows the steepest way; its length is the steepness.
:::step Put in the point.
$\nabla\phi = 5\mathbf i + 4\mathbf j + 3\mathbf k$
:::step Its length.
$|\nabla\phi| = \sqrt{25 + 16 + 9} = \sqrt{50} = 5\sqrt2$
:::answer $\ans{\text{direction } 5\mathbf i + 4\mathbf j + 3\mathbf k, \text{ maximum rate } 5\sqrt2 \approx 7.07}$
:::remember **Maximum rate = |∇φ|.**
```

```example Worked example 4: towards a point (two variables)
Find the rate of change of $f(x, y) = x^2 + 3y$ at $(1, 1)$ in the direction towards the point $(4, 5)$.
:::given $\nabla f = (2x, 3) = (2, 3)$ at $(1, 1)$
:::find $\nabla f \cdot \hat{\mathbf a}$
:::idea First the direction: end minus start.
:::step Direction from $(1, 1)$ to $(4, 5)$.
$\mathbf a = (3, 4)$, $\quad |\mathbf a| = 5$, $\quad \hat{\mathbf a} = (0.6, 0.8)$
:::step Dot product.
$2(0.6) + 3(0.8) = 1.2 + 2.4$
:::answer $\ans{3.6}$
:::remember **3, 4 → length 5.**
```

```example Worked example 5: logs, split first
Find the directional derivative of $\phi = \ln(x^2y^3z)$ at $(1, 1, 1)$ along $\mathbf i + 2\mathbf j + 2\mathbf k$.
:::given $\phi = 2\ln x + 3\ln y + \ln z$ (split the log first)
:::find $\nabla\phi \cdot \hat{\mathbf a}$
:::idea Break up the log, and it is easy.
:::step Gradient.
$\nabla\phi = \left(\tfrac2x, \tfrac3y, \tfrac1z\right) = (2, 3, 1)$ at $(1, 1, 1)$
:::step Unit direction $\tfrac13(1, 2, 2)$.
$\tfrac13(2 + 6 + 2)$
:::answer $\ans{\tfrac{10}{3}}$
:::remember **ln(x²y³z) = 2 ln x + 3 ln y + ln z.**
```

```example Worked example 6: unit normal to a surface
Find the unit normal to the sphere $x^2 + y^2 + z^2 = 9$ at $(1, 2, 2)$.
:::given $\phi = x^2 + y^2 + z^2$, $\nabla\phi = (2x, 2y, 2z)$
:::find $\nabla\phi / |\nabla\phi|$
:::idea The gradient stands at right angles on the surface.
:::step At the point.
$\nabla\phi = (2, 4, 4)$, $\quad |\nabla\phi| = \sqrt{4 + 16 + 16} = 6$
:::answer $\ans{\hat{\mathbf n} = \tfrac13(\mathbf i + 2\mathbf j + 2\mathbf k)}$, which points straight out from the centre, as it should.
:::remember **n = ∇φ/|∇φ|.**
```

```example Worked example 7: with logs, at a point (GATE 2024 style)
Find the directional derivative of $f = 2\ln(xy) + \ln(yz) + 3\ln(xz)$ at $(1, 1, 1)$ along $2\mathbf i + \mathbf j + 2\mathbf k$.
:::given $\given{f\ \text{with logs}},\ \given{\mathbf u = (2, 1, 2)}$
:::find $\nabla f\cdot\hat{\mathbf u}$
:::idea Split the logs first and collect.
:::step Collect.
$f = 5\ln x + 3\ln y + 4\ln z$
:::step Gradient at $(1, 1, 1)$.
$(5, 3, 4)$
:::step Unit vector: length $\sqrt{4 + 1 + 4} = 3$.
$\tfrac13(5\cdot2 + 3\cdot1 + 4\cdot2) = \tfrac{21}{3}$
:::answer $\ans{7}$
:::remember **Collect the logs, then it is three divisions.**
```

```remember
- Gradient = vector of first partial derivatives.
- Directional derivative $= \nabla\phi \cdot$ (**unit** vector).
- Maximum rate of change $= |\nabla\phi|$; its direction is $\nabla\phi$ itself.
- With logs, split $\ln(x^a y^b z^c) = a\ln x + b\ln y + c\ln z$ before differentiating.
```

```watchout
- Forgetting to divide by $|\mathbf a|$ is the most common slip. GATE options often include the answer without that division.
- "Towards the point $Q$" uses $Q - P$, not $Q$ itself (they are the same only when $P$ is the origin).
- The gradient acts on a scalar and gives a vector. Divergence (next lesson) acts on a vector and gives a scalar.
```

## Exercise 4A

1. Find $\nabla\phi$ for $\phi = 3x^2y - y^3z^2$ at $(1, -2, -1)$.
2. Find the directional derivative of $\phi = xyz$ at $(1, 1, 1)$ along $\mathbf i + \mathbf j + \mathbf k$.
3. Find the maximum rate of change of $\phi = x^2 + y^2 - z$ at $(1, 2, 0)$.
4. In which direction does $\phi = x^2yz$ increase fastest at $(1, 1, 2)$?
5. Find the unit normal to the plane $2x + y - 2z = 5$.
6. Find the rate of change of $f = x^2 + y^2$ at $(1, 1)$ towards the point $(4, 5)$.
7. Find $\nabla r$, where $r = \sqrt{x^2 + y^2 + z^2}$.
8. Along which direction is the directional derivative of $\phi = x^2 - y^2$ at $(1, 1)$ equal to zero?
9. Find $\nabla\phi$ for $\phi = \ln(xy^2z^3)$ at $(1, 1, 1)$.
10. $\phi = ax^2 + y$ has maximum rate of change 5 at $(1, 0)$. Find $a > 0$.

**Answers:** 1. $-12\mathbf i - 9\mathbf j - 16\mathbf k$ 2. $\sqrt3$ 3. $\sqrt{21}$ 4. $4\mathbf i + 2\mathbf j + \mathbf k$ 5. $\tfrac13(2\mathbf i + \mathbf j - 2\mathbf k)$ 6. $2.8$ 7. $\dfrac{\mathbf r}{r}$ 8. along $\pm\tfrac{1}{\sqrt2}(\mathbf i + \mathbf j)$ 9. $\mathbf i + 2\mathbf j + 3\mathbf k$ 10. $\sqrt6$
