The gradient turns a scalar field into a vector field. Now we go the other way and ask two questions about a vector field. How much does it spread out from a point? That is the **divergence**. How much does it swirl around a point? That is the **curl**. In EE, $\nabla\cdot\mathbf D = \rho$ and $\nabla\times\mathbf H = \mathbf J$ are exactly these two ideas.

## Divergence

```definition
- **Divergence** of $\mathbf F = F_1\mathbf i + F_2\mathbf j + F_3\mathbf k$: $\quad \nabla\cdot\mathbf F = \dfrac{\partial F_1}{\partial x} + \dfrac{\partial F_2}{\partial y} + \dfrac{\partial F_3}{\partial z}$. It is a **scalar**.
- Positive divergence: the field flows out of the point (a source). Negative: flows in (a sink).
- **Solenoidal field:** $\nabla\cdot\mathbf F = 0$ everywhere (nothing created or lost, like a magnetic field).
```

```formula
- $\nabla\cdot\mathbf r = 1 + 1 + 1 = 3$ for $\mathbf r = x\mathbf i + y\mathbf j + z\mathbf k$.
- $\nabla\cdot(\phi\mathbf F) = \phi\,(\nabla\cdot\mathbf F) + \mathbf F\cdot\nabla\phi$.
- **Laplacian:** $\nabla^2\phi = \nabla\cdot(\nabla\phi) = \phi_{xx} + \phi_{yy} + \phi_{zz}$.
- Each component is differentiated only with respect to its **own** variable: $F_1$ by $x$, $F_2$ by $y$, $F_3$ by $z$.
```

### Why the divergence is this sum: count what leaves a small box

Take a tiny box with sides $\Delta x, \Delta y, \Delta z$ in flowing water. How much more flows out than in?

Look at the two faces that look along $x$. Through the left face $F_1$ comes in. Through the right face $F_1$ goes out, but there it is a little different, by $\dfrac{\partial F_1}{\partial x}\Delta x$. So the surplus of this pair is

$$\frac{\partial F_1}{\partial x}\Delta x\times(\Delta y\,\Delta z)$$

![A small box: what goes out minus what comes in](fig:vec-box)

The parts $F_2, F_3$ only slide along these faces and don't pass through. That is why $F_1$ is differentiated **only** by $x$. The other two pairs of faces give $\dfrac{\partial F_2}{\partial y}$ and $\dfrac{\partial F_3}{\partial z}$ in the same way. Add the three and divide by the volume:

$$\nabla\cdot\mathbf F = \frac{\partial F_1}{\partial x} + \frac{\partial F_2}{\partial y} + \frac{\partial F_3}{\partial z}$$

This is the surplus that flows out **for each unit of volume**.

So a positive divergence means: there is a tap inside. And for the magnetic field it is always 0, because its lines have no beginning and no end.

```example Worked example 1: divergence at a point
Find $\nabla\cdot\mathbf F$ for $\mathbf F = x^2y\,\mathbf i + yz\,\mathbf j + xz^2\,\mathbf k$ at $(1, 1, 1)$.
:::given $F_1 = x^2y$, $F_2 = yz$, $F_3 = xz^2$
:::find $\nabla\cdot\mathbf F$ at $(1, 1, 1)$
:::idea Does more flow out of a small box than in?
:::step Differentiate each component by its own variable.
$\dfrac{\partial F_1}{\partial x} = 2xy$, $\quad \dfrac{\partial F_2}{\partial y} = z$, $\quad \dfrac{\partial F_3}{\partial z} = 2xz$
:::answer $\ans{2 + 1 + 2 = 5}$
:::more **A room with many doors:** count who goes out minus who comes in; the rest was born inside.

**Wrong turns**
- (2, 1, 2): an arrow: divergence is a number.
- ∂F₁/∂y and so on: wrong letters: that is curl's business.
- Only one of the three terms taken.

**Signs**

| div | meaning |
|---|---|
| > 0 | source: more out (positive charge) |
| < 0 | sink |
| 0 | what comes in goes out: magnetic field, water |

**At other points** it changes: at (−1, 1, 1): −2 + 1 − 2 = −3: a sink.

**Physical unit:** per volume: Gauss: ∇ · D = ρ.

**Common partner question:** curl of the same field: (0 − y, 0 − z², 0 − x²) = (−1, −1, −1) at the point ✓.

**Quick test for sense:** F = (x, y, z) blows outward: 3; F = (−y, x, 0) turns: 0; F = (5, 0, 0) steady wind: 0.
:::remember **Each part by its own letter, then add.** A number.
```

```example Worked example 2: terms that cancel
Find $\nabla\cdot\mathbf F$ for $\mathbf F = (x\sin y)\,\mathbf i + (\cos y)\,\mathbf j + z^3\,\mathbf k$.
:::given $F_1 = x\sin y$, $F_2 = \cos y$, $F_3 = z^3$
:::find $\nabla\cdot\mathbf F$
:::idea The same; look for things that cancel.
:::step Each part.
$\dfrac{\partial F_1}{\partial x} = \sin y$, $\quad \dfrac{\partial F_2}{\partial y} = -\sin y$, $\quad \dfrac{\partial F_3}{\partial z} = 3z^2$
:::answer $\ans{\nabla\cdot\mathbf F = 3z^2}$. The first two cancel; GATE likes fields built this way.
:::more **Two hands of a balance:** what one gives, the other takes.

**Wrong turns**
- cos y · x from F₁: differentiated by y.
- + sin y for cos y's derivative: 2 sin y + 3z².
- 3z² + sin y.

**The trick behind:** examiners build F₁ = x · g(y) and F₂ = −G(y) with G′ = g: cancels always. If your answer still holds an ugly sin y, look again ✓.

**Solenoidal?** Only where z = 0; without the z³ yes.

**Curl:** (0, 0, −x cos y).

**With a flux question:** through the unit cube: ∭3z² = 1 ✓: thanks to the cancelling the integral is easy: this is the usual second half.

**Similar:** F = (e^x sin y, e^x cos y, 0): e^x sin y − e^x sin y = 0 ✓.

**Speed:** write only the three derivatives in a row, no text.
:::remember **sin y − sin y.**
```

```example Worked example 3: divergence of a product
$\mathbf A = x\mathbf i + y\mathbf j + z\mathbf k$ and $u = x^2 + y^2 + z^2$. Find $\nabla\cdot(u\mathbf A)$ at $(1, 1, 1)$.
:::given $\nabla\cdot\mathbf A = 3$, $\nabla u = (2x, 2y, 2z)$
:::find $\nabla\cdot(u\mathbf A) = u\,\nabla\cdot\mathbf A + \mathbf A\cdot\nabla u$
:::idea A product rule here too.
:::step First term.
$u\,\nabla\cdot\mathbf A = 3 \times 3 = 9$
:::step Second term.
$\mathbf A\cdot\nabla u = 2x^2 + 2y^2 + 2z^2 = 6$
:::answer $\ans{15}$. Direct check: $u\mathbf A = (xu, yu, zu)$ and $\sum \partial(xu)/\partial x = 3u + 2u = 5u = 15$.
:::more **A growing crowd that also moves outward:** two reasons why the place empties.

**Wrong turns**
- u · 3 only: 9.
- ∇u · ∇A.
- 18.

**General for a power of r:** ∇ · (rⁿ r⃗) = (n + 3)rⁿ: n = 2: 5r² = 15 ✓. The special case n = −3: 0: the field of a point charge has no divergence outside the charge ✓ the most important line of this lesson.

**All product rules in one table**

| | |
|---|---|
| ∇(uv) | u∇v + v∇u |
| ∇ · (uA) | u∇ · A + A · ∇u |
| ∇ × (uA) | u∇ × A + ∇u × A |

**In lossy or changing materials:** ∇ · (εE) = ε∇ · E + E · ∇ε: if ε changes from place to place, charges seem to appear ✓.

**Curl of this field:** ∇u × A = 2r⃗ × r⃗ = 0 ✓ radial fields do not swirl.
:::remember **u ∇·A + A·∇u.**
```

```example Worked example 4: making a field solenoidal
Find $a$ so that $\mathbf F = (x + 3y)\,\mathbf i + (y - 2z)\,\mathbf j + (x + az)\,\mathbf k$ is solenoidal.
:::given $\nabla\cdot\mathbf F = 1 + 1 + a$
:::find $a$ with $\nabla\cdot\mathbf F = 0$
:::idea No source and no drain.
:::answer $\ans{a = -2}$
:::more **Close the books so that income and spending are equal.**

**Wrong turns**
- a = 2.
- The other terms (3y, −2z, x) worked in: they do not count for divergence.
- Irrotational mixed with solenoidal.

**Words**
- solenoidal: ∇ · F = 0: no beginning, no end: field lines are closed: B.
- irrotational: ∇ × F = 0: no whirl: has a potential: static E.

**Is this field irrotational?** Curl = (0 + 2, 0 − 1, 0 − 3) ≠ 0: no, for no a.

**Twin question:** "find a, b, c so that F = (x + 2y + az, bx − 3y − z, 4x + cy + 2z) is irrotational": c = −1, a = 4, b = 2 ✓ symmetrical matrix: coefficients mirror each other. And solenoidal: sum of the diagonal 1 − 3 + 2 = 0 ✓.

**So for linear fields F = Mr:** divergence = trace of M; curl = 0 if M is symmetric ✓ links to matrices.
:::remember **Solenoidal: ∇·F = 0.**
```

## Curl

```definition
- **Curl** of $\mathbf F$: $\quad \nabla\times\mathbf F = \begin{vmatrix} \mathbf i & \mathbf j & \mathbf k \\ \dfrac{\partial}{\partial x} & \dfrac{\partial}{\partial y} & \dfrac{\partial}{\partial z} \\ F_1 & F_2 & F_3 \end{vmatrix}$. It is a **vector**.
- Written out: $\nabla\times\mathbf F = \left(\dfrac{\partial F_3}{\partial y} - \dfrac{\partial F_2}{\partial z}\right)\mathbf i + \left(\dfrac{\partial F_1}{\partial z} - \dfrac{\partial F_3}{\partial x}\right)\mathbf j + \left(\dfrac{\partial F_2}{\partial x} - \dfrac{\partial F_1}{\partial y}\right)\mathbf k$.
- **Irrotational field:** $\nabla\times\mathbf F = \mathbf 0$. Then $\mathbf F = \nabla\phi$ for some scalar $\phi$ (the **potential**), and $\mathbf F$ is called **conservative**.
```

```formula
- $\nabla\times\mathbf r = \mathbf 0$.
- $\nabla\times(\nabla\phi) = \mathbf 0$ always (a gradient never swirls).
- $\nabla\cdot(\nabla\times\mathbf F) = 0$ always (a curl never spreads).
- $\nabla\times(\phi\mathbf F) = \phi\,(\nabla\times\mathbf F) + \nabla\phi\times\mathbf F$.
```

### Why the curl looks like this: put in a small paddle wheel

Hold a tiny wheel in the water, its axis along $z$. Does it turn? Walk once round a small square with sides $\Delta x, \Delta y$, against the clock, and add up the push along the way.

- Right side, up: $F_2$ there is larger by $\dfrac{\partial F_2}{\partial x}\Delta x$ than on the left side, where we walk down. The pair gives $\dfrac{\partial F_2}{\partial x}\Delta x\,\Delta y$.
- Bottom, to the right, and top, to the left: at the top $F_1$ is larger by $\dfrac{\partial F_1}{\partial y}\Delta y$, and there we walk **against** it. The pair gives $-\dfrac{\partial F_1}{\partial y}\Delta y\,\Delta x$.

![Walk round a small square: the sides that do not cancel make the curl](fig:vec-curl)

Divide by the area: $\dfrac{\partial F_2}{\partial x} - \dfrac{\partial F_1}{\partial y}$. This is the $z$ part of the curl. The other two parts come from wheels with their axes along $x$ and $y$: just move the letters round, $x\to y\to z\to x$.

**So curl is circulation for each unit of area**, and its arrow is the axis of the wheel.

**Why is curl grad = 0?** A gradient is the slope of a hill. Walk round any closed path on a hill: you come back to the same height, so the total rise is 0. No circulation, no curl. (By letters: $\phi_{yx} - \phi_{xy} = 0$.)

**Why is div curl = 0?** Cover a closed box with small loops. Each edge belongs to two faces and is walked in both directions. Everything cancels.

```example Worked example 5: a field that does not swirl
Find $\nabla\times\mathbf F$ for $\mathbf F = yz\,\mathbf i + zx\,\mathbf j + xy\,\mathbf k$. Find a potential if one exists.
:::given $F_1 = yz$, $F_2 = zx$, $F_3 = xy$
:::find $\nabla\times\mathbf F$
:::idea Put in a small wheel: does it turn?
:::step The three components.
$\mathbf i: x - x = 0$, $\quad \mathbf j: y - y = 0$, $\quad \mathbf k: z - z = 0$
:::answer $\ans{\nabla\times\mathbf F = \mathbf 0}$, so $\mathbf F$ is irrotational with potential $\phi = xyz$ (check: $\nabla(xyz) = (yz, zx, xy)$).
:::more **A staircase with fair steps:** up here, down there, always back at the same height.

**Wrong turns**
- Signs in the j part: F₁ by z − F₃ by x ✓: y − y.
- "Curl zero, so the field is zero".
- φ = 3xyz: each part integrated and added.

**How to find φ safely:** integrate F₁ by x: xyz + g(y, z); compare φ_y = xz + g_y with zx: g_y = 0; φ_z: g_z = 0 ✓. Take each term once.

**What follows**
- work between two points = φ(end) − φ(start).
- around a loop 0.
- F = −∇V: V = −xyz.

**Divergence:** 0 too: φ satisfies Laplace: a possible electric potential in charge-free space ✓.

**Determinant form** of the curl is safe but long; for exam use the mirror test: ∂F_i/∂x_j = ∂F_j/∂x_i for the three pairs ✓ 10 seconds.
:::remember **Curl 0 → a potential exists.**
```

```example Worked example 6: a field that swirls
Find $\nabla\times\mathbf F$ for $\mathbf F = -y\,\mathbf i + x\,\mathbf j$.
:::given $F_1 = -y$, $F_2 = x$, $F_3 = 0$
:::find $\nabla\times\mathbf F$
:::idea Water that is stirred in a bucket.
:::step Only the $\mathbf k$ part survives.
$\dfrac{\partial F_2}{\partial x} - \dfrac{\partial F_1}{\partial y} = 1 - (-1) = 2$
:::answer $\ans{\nabla\times\mathbf F = 2\mathbf k}$. This field turns round the $z$-axis, like water in a bucket being stirred.
:::more **A merry-go-round:** the seats go round, and each seat also turns on itself.

**Wrong turns**
- 0: 1 − 1: sign of −y.
- 2: a number: curl is an arrow: 2k.
- −2k: turning clockwise.

**General:** rigid turning with ω: v = (−ωy, ωx): curl = 2ω: twice the angular speed ✓ physics of the paddle wheel.

**Divergence:** 0.

**Surprise:** the field (−y, x)/(x² + y²) also goes in circles, but its curl is 0 (outside the axis): each paddle keeps its direction: this is the magnetic field around a wire ✓: whirl only where the current is. So "circular lines" does not mean "curl".

**And a straight flow** (y, 0): shear: curl −1k: a paddle turns though all lines are straight ✓.

**Line integral round the unit circle:** 2 · π = 2π ✓ Stokes: lesson 5.
:::remember **−y i + x j: curl 2k.**
```

```remember
- Divergence: vector in, scalar out. Curl: vector in, vector out. Gradient: scalar in, vector out.
- $\nabla\cdot\mathbf r = 3$, $\nabla\times\mathbf r = \mathbf 0$.
- curl grad $= \mathbf 0$ and div curl $= 0$ for every field.
- For $\nabla\cdot(u\mathbf A)$, use $u\,\nabla\cdot\mathbf A + \mathbf A\cdot\nabla u$.
```

```watchout
- In the divergence, $F_1$ is differentiated by $x$ only. A $y$ or $z$ inside $F_1$ is a constant there.
- The $\mathbf j$ component of the curl is $\dfrac{\partial F_1}{\partial z} - \dfrac{\partial F_3}{\partial x}$; the sign is easy to get wrong if you expand the determinant carelessly.
- The divergence of a vector is a number, not a vector, so an option like $\mathbf i + \mathbf j + \mathbf k$ for $\nabla\cdot\mathbf r$ is wrong on sight.
```

## Exercise 4B

1. Find $\nabla\cdot\mathbf F$ for $\mathbf F = 3x^2\,\mathbf i + 5xy^2\,\mathbf j + xyz^3\,\mathbf k$ at $(1, 2, 3)$.
2. Find $\nabla\times\mathbf F$ for $\mathbf F = x^2y\,\mathbf i - 2xz\,\mathbf j + 2yz\,\mathbf k$ at $(1, 0, 2)$.
3. Is $\mathbf F = (y + z)\,\mathbf i + (z + x)\,\mathbf j + (x + y)\,\mathbf k$ irrotational? If so, find a potential.
4. Find $\nabla\cdot\mathbf r$ and $\nabla\times\mathbf r$.
5. Find $a$ so that $\mathbf F = (ax + y)\,\mathbf i + (2y - z)\,\mathbf j + (x + 3z)\,\mathbf k$ is solenoidal.
6. Find $\nabla^2\phi$ for $\phi = x^2 + y^2 + z^2$.
7. $\mathbf v = y\mathbf i + z\mathbf j + x\mathbf k$ and $f = xyz$. Find $\mathbf v\cdot\nabla f$ and $\nabla\cdot(f\mathbf v)$.
8. What is $\nabla\cdot(\nabla\times\mathbf F)$ for any field $\mathbf F$?
9. $\mathbf A = x\mathbf i + 2y\mathbf j + 3z\mathbf k$ and $u = xyz$. Find $\nabla\cdot(u\mathbf A)$ at $(1, 1, 1)$.
10. Find $\nabla\times\mathbf F$ for $\mathbf F = y^2\,\mathbf i$.

**Answers:** 1. 80 2. $6\mathbf i - 5\mathbf k$ 3. Yes; $\phi = xy + yz + zx$ 4. 3 and $\mathbf 0$ 5. $-5$ 6. 6 7. both equal $x^2y + y^2z + z^2x$ (because $\nabla\cdot\mathbf v = 0$) 8. 0 9. 12 10. $-2y\,\mathbf k$
