A line integral adds up a vector field along a path. Think of pushing a trolley along a curved track while a wind blows: at each small step, only the part of the wind along the track helps or hurts. Adding all those small pieces gives the work done. Line integrals are the most asked vector calculus topic in GATE EE.

## The line integral of a vector field

```definition
- **Line integral** of $\mathbf F$ along a curve $C$: $\quad \displaystyle\int_C \mathbf F\cdot d\mathbf r = \int_C (F_1\,dx + F_2\,dy + F_3\,dz)$, where $d\mathbf r = dx\,\mathbf i + dy\,\mathbf j + dz\,\mathbf k$.
- If $C$ is a closed loop we write $\displaystyle\oint_C$. The circulation of $\mathbf F$ round $C$ is $\oint_C \mathbf F\cdot d\mathbf r$.
- Reversing the direction of the path changes the sign of the answer.
```

```formula
- **Method:** write the path in one parameter $t$, put $x(t), y(t), z(t)$ and $dx = x'(t)\,dt$ (and so on) into the integrand, then integrate in $t$.
- **Straight segment** from $A$ to $B$: $\mathbf r(t) = A + t(B - A)$, $0 \le t \le 1$.
- **Curve $y = g(x)$:** use $x$ as the parameter, $dy = g'(x)\,dx$.
- **Circle** of radius $a$ (counter-clockwise): $x = a\cos t$, $y = a\sin t$, $0 \le t \le 2\pi$.
- **Along the $x$-axis:** $y = z = 0$ and $dy = dz = 0$, so only $\int F_1(x, 0, 0)\,dx$ is left.
```

### Why we may put in $t$

The integral is a sum of small pushes: (field at the place) · (small step). To add them, a computer would need a list of places in order. The parameter $t$ is this list: think of it as **time**. At time $t$ you are at $(x(t), y(t))$, and in the next moment $dt$ you make the step $dx = x'(t)\,dt$, $dy = y'(t)\,dt$. So all small pushes become a function of $t$ times $dt$, and that is an ordinary integral.

The answer does not depend on how fast you walk: twice the speed gives twice the step in half the time.

![Only the part of the field along the step counts](fig:vec-line)

```example Worked example 1: a straight segment
Find $\int_C \mathbf F\cdot d\mathbf r$ for $\mathbf F = x\,\mathbf i + y\,\mathbf j$ along the straight line from $(0, 0)$ to $(1, 2)$.
:::given $x = t$, $y = 2t$, $dx = dt$, $dy = 2\,dt$, $0 \le t \le 1$
:::find $\int (x\,dx + y\,dy)$
:::idea Add up the push along the path. Write everything with one letter t.
:::step Put in the path.
$t\,dt + 2t \cdot 2\,dt = 5t\,dt$
:::answer $\ans{\displaystyle\int_0^1 5t\,dt = \tfrac52}$
:::remember **x, y, dx, dy by t.**
```

```example Worked example 2: along an axis
Find $\int_C \mathbf F\cdot d\mathbf r$ for $\mathbf F = (x^2 + y)\,\mathbf i + xz\,\mathbf j + y^2\,\mathbf k$ along the $x$-axis from $x = 0$ to $x = 3$.
:::given on the $x$-axis $y = z = 0$, $dy = dz = 0$
:::find $\int F_1\,dx$
:::idea On the axis the others are zero.
:::step Only the $\mathbf i$ part counts, with $y = 0$.
$\displaystyle\int_0^3 x^2\,dx$
:::answer $\ans{9}$. If $F_1$ itself had a factor $y$ or $z$, the whole integral would be 0.
:::remember **y = z = 0, dy = dz = 0.**
```

```example Worked example 3: along a parabola
Find $\int_C (y\,dx - x\,dy)$ along $y = x^2$ from $(0, 0)$ to $(1, 1)$.
:::given $y = x^2$, $dy = 2x\,dx$
:::find the integral in $x$
:::idea The curve gives y and dy.
:::step Put in the curve.
$x^2\,dx - x(2x\,dx) = -x^2\,dx$
:::answer $\ans{\displaystyle\int_0^1 -x^2\,dx = -\tfrac13}$
:::remember **All in x.**
```

```example Worked example 4: round a circle
Find $\oint_C (-y\,dx + x\,dy)$ counter-clockwise round the unit circle.
:::given $x = \cos t$, $y = \sin t$, $dx = -\sin t\,dt$, $dy = \cos t\,dt$
:::find $\int_0^{2\pi}(\dots)\,dt$
:::idea Go round with cos and sin.
:::step Put in.
$-\sin t(-\sin t) + \cos t\cos t = \sin^2 t + \cos^2 t = 1$
:::answer $\ans{\displaystyle\int_0^{2\pi} dt = 2\pi}$. This is twice the area of the circle; Lesson 5 explains why.
:::remember **−y dx + x dy = 2 × area.**
```

## Conservative fields: the short cut

```formula
- If $\mathbf F = \nabla\phi$ (equivalently $\nabla\times\mathbf F = \mathbf 0$), then $\displaystyle\int_A^B \mathbf F\cdot d\mathbf r = \phi(B) - \phi(A)$ for **every** path from $A$ to $B$.
- Round any closed loop, such a field gives $\oint \mathbf F\cdot d\mathbf r = 0$.
- **Test in two variables:** $P\,dx + Q\,dy$ is exact when $\dfrac{\partial P}{\partial y} = \dfrac{\partial Q}{\partial x}$.
- **Test in three variables:** $\nabla\times\mathbf F = \mathbf 0$.
- $\displaystyle\int_C \nabla f\cdot d\mathbf r = f(\text{end}) - f(\text{start})$, however many pieces the path has.
```

### Why the path does not matter for a gradient

From lesson 1: a small step raises the height by $d\phi = \nabla\phi\cdot d\mathbf r$. So the line integral of $\nabla\phi$ just adds up small rises. And the sum of all rises between two points is the difference of the heights, whichever way you climb:

$$\int_A^B\nabla\phi\cdot d\mathbf r = \int_A^B d\phi = \phi(B) - \phi(A)$$

![Three ways up a hill, one difference in height](fig:vec-path)

Come back to where you started and the total is 0. For electricity this is **Kirchhoff's voltage law**: once round a loop, the voltages add up to 0.

**Why is $P_y = Q_x$ the test?** If $P = \phi_x$ and $Q = \phi_y$, then $P_y = \phi_{xy}$ and $Q_x = \phi_{yx}$. The order of differentiation does not matter, so they must be equal. If they are not, there is no hill behind the field.

**How to find $\phi$:** integrate $P$ over $x$ (keep $y, z$ fixed). Then compare with $Q$ and $R$ and add what is still missing. For $(2xy + z,\ x^2,\ x)$: $\int P\,dx = x^2y + xz$. Its $y$ slope is $x^2$ ✓, its $z$ slope is $x$ ✓. Nothing is missing.

```example Worked example 5: find the potential
Evaluate $\displaystyle\int (2xy + z)\,dx + x^2\,dy + x\,dz$ from $(0, 0, 0)$ to $(1, 2, 3)$.
:::given try $\phi = x^2y + xz$
:::find $\phi(1, 2, 3) - \phi(0, 0, 0)$
:::idea With a potential only the heights at start and end count.
:::step Check the guess.
$\phi_x = 2xy + z$, $\quad \phi_y = x^2$, $\quad \phi_z = x$. All three match.
:::answer $\ans{\phi(1, 2, 3) = 2 + 3 = 5}$, whatever the path.
:::remember **φ(end) − φ(start).**
```

```example Worked example 6: a gradient over a broken path
$f = x^2 + yz$. Find $\int_C \nabla f\cdot d\mathbf r$ along the path $(1, 0, 0) \to (1, 1, 0) \to (2, 1, 0) \to (2, 1, 3)$.
:::given a gradient field, so only the end points matter
:::find $f(2, 1, 3) - f(1, 0, 0)$
:::idea Whatever the way, only the ends.
:::step End values.
$f(2, 1, 3) = 4 + 3 = 7$, $\quad f(1, 0, 0) = 1$
:::answer $\ans{6}$. The three pieces of the path never need to be done one by one.
:::remember **∇f → f(B) − f(A).**
```

```example Worked example 7: a curve given in $t$
Find $\int_C \mathbf F\cdot d\mathbf r$ for $\mathbf F = yz\,\mathbf i$ along $\mathbf r(t) = (t, t^2, t^3)$, $0 \le t \le 1$.
:::given $x = t$, $y = t^2$, $z = t^3$, $dx = dt$
:::find $\int yz\,dx$
:::idea Put the curve in, and an easy integral is left.
:::step Put in.
$t^2 \cdot t^3\,dt = t^5\,dt$
:::answer $\ans{\tfrac16}$
:::remember **t²·t³ = t⁵.**
```

```example Worked example 8: not conservative, so walk (GATE 2016)
Find $\int\mathbf F\cdot d\mathbf r$ for $\mathbf F = (5xz,\ 3x^2 + 2y,\ x^2z)$ along $(t, t^2, t)$ from $t = 0$ to $1$.
:::given $\given{x = t,\ y = t^2,\ z = t}$, $dx = dt$, $dy = 2t\,dt$, $dz = dt$
:::find the integral
:::idea Test first: $P_y = 0$, $Q_x = 6x$. Not equal, so there is no short cut.
:::step First part.
$5t^2$
:::step Second part, with $dy = 2t\,dt$.
$(3t^2 + 2t^2)\,2t = 10t^3$
:::step Third part.
$t^3$
:::step Integrate the sum.
$\int_0^1(5t^2 + 11t^3)\,dt = \tfrac53 + \tfrac{11}4$
:::answer $\ans{\tfrac{53}{12} = 4.42}$
:::remember **Test, then choose: ends or path.**
```

```example Worked example 9: the arc that is not needed (GATE 2018)
$C$ is the arc of $x^2 + y^2 = 9$ from $(3, 0)$ to $(0, 3)$. Find $\int(y^2 + 2xy)\,dx + (2xy + x^2)\,dy$.
:::given $\given{P = y^2 + 2xy},\ \given{Q = 2xy + x^2}$
:::find the integral
:::idea Test: $P_y = 2y + 2x$ and $Q_x = 2y + 2x$. Equal: only the ends count.
:::step Potential.
$\phi = xy^2 + x^2y$
:::step Ends: at each one coordinate is 0.
$\phi(0, 3) - \phi(3, 0) = 0 - 0$
:::answer $\ans{0}$
:::remember **Never start with cos and sin before the test.**
```

```remember
- Before doing any work, test whether the field is conservative. If it is, use end points only.
- Words like "along any path" or "evaluated over the contour made of segments" with a gradient field are a hint that the answer is $\phi(B) - \phi(A)$.
- A conservative field round a closed loop gives 0.
- Along an axis, the other coordinates and their differentials are zero.
```

```watchout
- Do not forget $dy = g'(x)\,dx$ on a curve; leaving $dy$ as $dx$ is the usual wrong option.
- Watch the direction: from $B$ to $A$ is minus the answer from $A$ to $B$.
- A field like $-y\,\mathbf i + x\,\mathbf j$ is **not** conservative, so its closed-loop integral is not 0.
```

## Exercise 4C

1. Find $\int (x\,dx + y\,dy)$ from $(0, 0)$ to $(3, 4)$ along any path.
2. Find $\oint (y\,dx + x\,dy)$ counter-clockwise round the unit circle.
3. Find $\int (x^2\,dx + xy\,dy)$ along $y = x$ from $(0, 0)$ to $(1, 1)$.
4. Find $\int \mathbf F\cdot d\mathbf r$ for $\mathbf F = z\,\mathbf i + x\,\mathbf j + y\,\mathbf k$ along the $x$-axis from $x = 0$ to $x = 5$.
5. Find $\oint (y\,dx - x\,dy)$ counter-clockwise round the circle of radius 2 centred at the origin.
6. Show that $3x^2y\,dx + (x^3 + 1)\,dy$ is exact and integrate it from $(0, 0)$ to $(1, 2)$.
7. Find $\int \nabla(xyz)\cdot d\mathbf r$ from $(0, 0, 0)$ to $(1, 2, 3)$.
8. Find $\int x\,dx$ along $y = x^2$ from $x = 0$ to $x = 2$.
9. Find $\int y\,dx$ along the straight line from $(0, 0)$ to $(2, 4)$.
10. Find $\oint yz\,dx$ counter-clockwise round $x^2 + y^2 = 4$ in the plane $z = 1$.

**Answers:** 1. 12.5 2. 0 3. $\tfrac23$ 4. 0 5. $-8\pi$ 6. 4 7. 6 8. 2 9. 4 10. $-4\pi$
