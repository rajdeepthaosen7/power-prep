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
:::more **Standing on a hillside with a compass:** one step east raises you 4, one step north 2, one step up 6.

**Wrong turns**
- 4 + 2 + 6 = 12: a gradient is an arrow, not a sum. (The sum of second derivatives would be something else.)
- φ_y = x² only: yz³ also holds a y.
- φ_z = z³.
- Numbers put in before differentiating: everything 0.

**Test by a small step:** x from 1 to 1.01: φ = 2.0402 + 2 = 4.0402 against 4: rise 0.04 = 4 · 0.01 ✓. This checks any partial derivative with the calculator.

**What else can one read?**
- Steepest rate: √(16 + 4 + 36) = 7.48.
- Tangent plane at the point: 4(x − 1) + 2(y − 2) + 6(z − 1) = 0.
- Electric field, if φ is a potential: E = −∇φ = (−4, −2, −6).

**In GATE** this is always the first step of something: directional derivative, normal, field. Do it cleanly and write it as a triple (4, 2, 6): no i, j, k needed on rough paper.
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
:::more **Crossing a slope at an angle:** the road rises less than the direct way up.

**Wrong turns**
- 10: not divided by 3: the most common slip in this topic. Each paper has 10 among the options.
- 10/9: divided by the square.
- (2, 4, 4)/3 as an arrow: a rate is a number.

**Compare with the maximum:** |∇φ| = √12 = 3.46; here 3.33: so nearly straight uphill: cos θ = 3.33/3.46 = 0.962: 16° beside the best way ✓ always the answer must be ≤ |∇φ|: a free check.

**Other directions**
- Opposite: −3.33.
- At right angles to (1,1,1), e.g. (1, −1, 0): 0: along the level surface: you stay at the same height ✓.

**Why a unit vector?** The rate is per metre. A longer arrow for the direction would mean "per three metres".

**Shortcut** for φ = r²: ∇φ = 2r⃗: dot with unit vector: 2 r⃗ · â.

**Physical:** temperature felt by a fly that moves with speed v: dT/dt = v ∇T · â.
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
:::more **Water runs down the hill along the same line, only the other way.**

**Wrong turns**
- 12: 5 + 4 + 3.
- 50: root forgotten.
- Direction (1, 2, 3): the point itself.
- Unit direction asked: (5, 4, 3)/7.07 = (0.71, 0.57, 0.42).

**Fastest decrease:** −(5, 4, 3), rate −7.07 ✓ often the second half.

**No change:** each direction at right angles, e.g. (3, 0, −5): 15 − 15 = 0 ✓.

**Why is the maximum just the length?** ∇φ · â = |∇φ| cos θ: largest at cos θ = 1 ✓. One line, and three question types are explained: maximum, minimum, zero.

**Change one thing:** point (1, 1, 1): (2, 2, 2): rate 3.46.

**Where used:** training of neural networks: "gradient descent" goes in the direction −∇ step by step; load flow and economic dispatch too.

**In a field:** E is strongest where the equipotential lines lie closest ✓ map with dense height lines.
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
:::more **A signpost to the next village** gives the direction, not the distance.

**Wrong turns**
- Direction = (4, 5): end point itself: (8 + 15)/6.4 = 3.6!: 23/6.403 = 3.59: treacherously near: be careful.
- 18: not divided by 5.
- (1, 1) − (4, 5): sign: −3.6.
- ∇f at (4, 5): at the **starting** point.

**Check with a small step:** to (1.006, 1.008): f = 1.012 + 3.024 = 4.036: rise 0.036 for 0.01 ✓.

**3-4-5:** GATE loves lengths that come out: 3-4-5, 1-2-2 (3), 2-3-6 (7), 1-4-8 (9), 2-1-2 (3) ✓ recognise them and save the root.

**Maximum possible:** √13 = 3.606: we are walking almost exactly uphill.

**Given as an angle:** "at 30° to the x axis": â = (cos 30, sin 30).

**Along a curve** y = x²: direction = tangent (1, 2x).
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
:::more **Unpack the parcel before weighing the pieces.**

**Wrong turns**
- Derivative of the log of the whole: 2xy³z/(x²y³z): right too, but longer: gives 2/x ✓.
- log₁₀ thought.
- 10.
- ln(x²y³z) = 2 ln x · 3 ln y.

**In general** for ln(xᵃyᵇz^c) at (1, 1, 1): gradient (a, b, c): only read the exponents ✓ five seconds.

**At another point,** (2, 1, 1): (1, 3, 1): 9/3 = 3.

**Meaning:** logs measure per cent: the gradient says "1% more of y gives 3% more of the product": elasticity: also error calculus: relative errors add with the exponents ✓ measurements.

**Same trick elsewhere:** derivative of products of many factors: take ln first.

**With e:** φ = e^(xy): ∇ = e^(xy)(y, x, 0).

**Check against the maximum:** √14 = 3.74 > 3.33 ✓.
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
:::more **A hedgehog's spines** stand straight out of its round back.

**Wrong turns**
- (1, 2, 2): not unit: length 3.
- (2, 4, 4)/36.
- Inner normal: −: when "outward" is asked take care; for "a unit normal" both ± are right.

**For every sphere** the normal is r⃗/a: (1, 2, 2)/3 ✓ without gradient.

**Other surfaces**
- Plane 2x + 3y + 6z = 7: (2, 3, 6)/7: only the coefficients ✓.
- Surface z = f(x, y): write φ = z − f: (−f_x, −f_y, 1).
- Cylinder x² + y² = a²: (x, y, 0)/a.

**Tangent plane here:** 1(x − 1) + 2(y − 2) + 2(z − 2) = 0 → x + 2y + 2z = 9.

**Angle between two surfaces** = angle of their normals: cos θ = n₁ · n₂ ✓ common exam question.

**In fields:** charge on a conductor: E stands along this n: σ/ε. The boundary conditions chapter needs n all the time.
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
:::more **Sort the coins before counting.**

**Wrong turns**
- Collected wrongly: x: 2 + 3 = 5; y: 2 + 1 = 3; z: 1 + 3 = 4 ✓ sum 12 = 2·2 + 2·1 + 2·3: check.
- 21.
- Coefficients differentiated.

**Maximum rate:** √(25 + 9 + 16) = 7.07: only a little more than 7 ✓ plausible.

**In the exam** this form is worth 1 mark and takes 30 seconds.

**At a point other than (1, 1, 1):** divide: (5/x, 3/y, 4/z).

**Why do examiners choose logs?** They test whether you first simplify. The one who differentiates each log separately writes nine fractions.

**General lesson of the topic in three lines**
- arrow: (φ_x, φ_y, φ_z)
- rate: arrow · unit direction
- best: length of the arrow.

**Next step:** ∇ · ∇φ (Laplacian): here −5 − 3 − 4 = −12 at (1, 1, 1).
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
