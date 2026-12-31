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
:::more **Pushing a cart along a given path:** only the push along the way counts.

**Wrong turns**
- dy = 2 without dt, or dy = dt: 3t: 1.5.
- F · r = x² + y² at the end: 5.
- 5 (limits to 2).

**Second way, potential:** φ = (x² + y²)/2: 5/2 ✓: here the path would not matter at all.

**Other parametrisation:** x as letter: y = 2x, dy = 2dx: ∫₀¹(x + 4x)dx ✓ the same: the choice of the letter is free.

**Backwards:** −5/2.

**Straight line in general:** r = A + t(B − A), t from 0 to 1 ✓ works in space too: write it down as the first line of each such question.

**Recipe:** (1) curve in t; (2) dx, dy, dz; (3) everything in; (4) ordinary integral with the limits of t.

**In electricity:** V = −∫E · dl: the same.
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
:::more **Walking on a wall:** what blows from the side does no work.

**Wrong turns**
- y² and xz integrated all the same.
- (x² + y) with y = x.
- 27: not divided by 3.

**The two questions on an axis:** what is zero? (y, z) and what does not move? (dy, dz) ✓.

**Along the y axis** from 0 to 3: x = z = 0: F₂ = 0: 0. **Along the z axis:** F₃ = y² = 0: 0. So a path along the axes makes most terms vanish: if a field has a potential, choose such a path freely ✓.

**Broken path** (0,0,0) → (3,0,0) → (3,2,0): second piece: F₂ = xz = 0: total 9.

**Is this field conservative?** ∂F₁/∂y = 1, ∂F₂/∂x = z: no: other paths give other values ✓.

**A favourite trick:** each part has a factor that is zero on the path: answer 0.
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
:::more **The road is bent, so the direction changes with each step.**

**Wrong turns**
- +⅓: order of the terms.
- dy = 2x without dx.
- ∫x² − ∫x·x² = ⅓ − ¼.
- Both separately with y as constant.

**Path matters:** along the straight line y = x: x dx − x dx = 0; by the parabola −⅓ ✓: not conservative: test: P_y = 1, Q_x = −1.

**Difference of the two paths = area between them × 2:** area between y = x and y = x²: 1/6 → ⅓ ✓ Green: a beautiful check.

**Meaning of ½∫(x dy − y dx):** area swept by the arm from the origin: Kepler's second law in this form.

**In y as letter:** x = √y: longer: choose the letter that avoids roots ✓.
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
:::more **With the wind in the back all the way round:** you never come back "for free".

**Wrong turns**
- π: area.
- 0: "closed curve": only for fields with a potential.
- −2π: clockwise.

**In words:** field strength 1 along the circle, way 2π ✓: F is tangential everywhere: force × length: no integral.

**Radius a:** 2πa² (field a, way 2πa).

**Same field divided by r²:** 2π for each radius: like the field of a wire: ∮H · dl = I ✓ Ampère.

**Half circle:** π.

**Why not zero?** Curl = 2 ≠ 0.

**Use:** area of any closed curve by walking around: ½∮: land surveyors have an instrument for it, the planimeter.

**Complex twin:** ∮dz/z = 2πi: the same 2π: next chapter ✓.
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
:::more **A mountain railway or a footpath:** the gain in height is the same.

**Wrong turns**
- Straight path calculated: right, 4 minutes.
- φ = x²y + x²y + xz: doubled.
- Lower limit forgotten: here 0 by luck.

**Test first:** P_y = 2x = Q_x ✓; P_z = 1 = R_x ✓; Q_z = 0 = R_y ✓.

**Finding φ:** take each different term once: from P: x²y + xz; from Q: x²y (known); from R: xz (known) ✓.

**A constant** may be added: falls out.

**"Exact differential"** is the same thing in the differential equation chapter ✓: the whole expression is dφ.

**Alternative:** walk along the axes: (0,0,0) → (1,0,0): 0; → (1,2,0): x² · 2 = 2; → (1,2,3): x · 3 = 3: 5 ✓ also quick, and good if φ is hard to guess.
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
:::more **A lift with many stops:** only the first and the last floor count for the height.

**Wrong turns**
- Three integrals.
- 7: start forgotten.
- 8: f(A) added.

**Check by pieces:** (1,0,0) → (1,1,0): f stays 1; → (2,1,0): 4: +3; → (2,1,3): 7: +3 ✓ 6.

**The long description of the path is a decoy:** the longer, the surer that there is a potential. See the word "gradient" or "∇f": stop reading the path, look for its two ends ✓.

**Closed path:** 0.

**Turned round:** −6.

**In energy language:** work done by a conservative force = loss of potential energy: gravity, spring, static E. With friction or a changing magnetic field: not.

**Time:** 15 seconds for 1 mark: such gifts must not be missed: the question tests only calm.
:::remember **∇f → f(B) − f(A).**
```

```example Worked example 7: a curve given in t
Find $\int_C \mathbf F\cdot d\mathbf r$ for $\mathbf F = yz\,\mathbf i$ along $\mathbf r(t) = (t, t^2, t^3)$, $0 \le t \le 1$.
:::given $x = t$, $y = t^2$, $z = t^3$, $dx = dt$
:::find $\int yz\,dx$
:::idea Put the curve in, and an easy integral is left.
:::step Put in.
$t^2 \cdot t^3\,dt = t^5\,dt$
:::answer $\ans{\tfrac16}$
:::more **A path given as a timetable:** at time t you are there.

**Wrong turns**
- dy and dz worked in: F has only an x part ✓.
- t⁵ integrated to 1/5.
- t² + t³.

**Not conservative:** P_y = z ≠ 0 = Q_x: other path, other value: straight line (t, t, t): ∫t² = ⅓ ≠ 1/6 ✓.

**If F were (yz, zx, xy):** potential xyz: 1 for every path. Of it the x part gives here 1/6, the y part zx dy = t⁴ · 2t dt = 2t⁵: ⅓; the z part xy dz = t³ · 3t² = 3t⁵: ½: sum 1/6 + ⅓ + ½ = 1 ✓ a fine check.

**The twisted cubic** (t, t², t³) is the favourite curve of all textbooks.

**Limits:** always those of t, not of x, y, z.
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
:::more **First ask for the short cut; if there is none, put on your boots.**

**Wrong turns**
- Potential guessed anyway.
- dy = dt.
- 5xz = 5t.
- 2y = 2t: y = t²: 2t² ✓.

**Test for all pairs:** P_y = 0 against Q_x = 6x: one failure is enough ✓.

**Sum in decimals:** 1.667 + 2.75 = 4.417 ✓ 53/12.

**NAT answer:** 4.41 to 4.42: give two decimals.

**How long?** 2 minutes: three products, one integral. Write a table:

| | value | × d | |
|---|---|---|---|
| P | 5t² | dt | 5t² |
| Q | 5t² | 2t dt | 10t³ |
| R | t³ | dt | t³ |

So nothing is lost.

**If along straight line (t, t, t):** 5t² + 3t² + 2t + t³: 8/3 + 1 + ¼ = 3.92: another value ✓ not conservative.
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
:::more **An arc as a bait:** beautiful, but not on the way.

**Wrong turns**
- x = 3 cos t, y = 3 sin t: five minutes, then also 0, if no slip.
- Green's theorem on an open curve: only closed ones.
- 9 or 27.

**Potential:** xy² + x²y = xy(x + y): zero on both axes ✓.

**Any path** from (3,0) to (0,3): e.g. along the axes via the origin: on y = 0: P = 0; on x = 0: Q = 0: 0 ✓ second way: change the path to one where nothing happens. Allowed since Q_x = P_y.

**Change one thing:** end point (1, 2): φ = 6.

**With −x² in Q:** test fails: then really cos and sin.

**Order of attack for each line integral**
1. closed? → Green/Stokes or 0.
2. test Q_x = P_y? → ends.
3. else: parameter.
Three questions in ten seconds: the whole lesson.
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
