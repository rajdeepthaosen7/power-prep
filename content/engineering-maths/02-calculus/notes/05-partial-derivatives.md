When a function has two or more inputs, like $f(x, y)$, we can change one input at a time. The rate of change with respect to one input, holding the others fixed, is a **partial derivative**. GATE asks for simple partial derivatives and for maxima and minima of $f(x, y)$.

## Partial derivatives

```definition
- $\dfrac{\partial f}{\partial x}$ (also $f_x$): differentiate with respect to $x$, treating $y$ (and $z$) as constants.
- Second order: $f_{xx} = \dfrac{\partial^2 f}{\partial x^2}$, $f_{yy}$, and the mixed $f_{xy} = \dfrac{\partial^2 f}{\partial y\,\partial x}$. For smooth functions $f_{xy} = f_{yx}$.
```

```formula
- **Total differential:** $df = f_x\,dx + f_y\,dy$.
- **Chain rule:** if $x = x(t)$ and $y = y(t)$, then $\dfrac{df}{dt} = f_x\dfrac{dx}{dt} + f_y\dfrac{dy}{dt}$.
- **Euler's theorem:** if $f$ is homogeneous of degree $n$ (every term has total power $n$), then $x f_x + y f_y = n f$.
```

### What a partial derivative means

Stand on the side of a hill. The height $f$ depends on how far east ($x$) and how far north ($y$) you are. Walk one step **east only**: how steep is it? That is $f_x$. One step **north only**: that is $f_y$.

**Total differential.** Walk $dx$ east and then $dy$ north. The height gained is $f_xdx$ on the first piece plus $f_ydy$ on the second. For small steps you may add them: $df = f_xdx + f_ydy$. Divide by $dt$ and you have the chain rule.

**Euler's theorem.** If every term has degree $n$, then making both inputs $t$ times as large makes $f$ exactly $t^n$ times as large: $f(tx, ty) = t^nf(x, y)$. Differentiate with $t$ and put $t = 1$: left side $xf_x + yf_y$, right side $nf$.

```example Worked example 1: first and second partial derivatives
$f(x, y) = x^3y^2 + 4xy$. Find $f_x$, $f_y$ and $f_{xy}$.
:::given $\given{f = x^3y^2 + 4xy}$
:::find the partial derivatives
:::idea Walk in one direction only; the other letter is a plain number.
:::step $y$ constant.
$f_x = 3x^2y^2 + 4y$
:::step $x$ constant.
$f_y = 2x^3y + 4x$
:::step Differentiate $f_x$ with respect to $y$.
$f_{xy} = 6x^2y + 4$
:::answer $\ans{f_x = 3x^2y^2 + 4y, \; f_y = 2x^3y + 4x, \; f_{xy} = 6x^2y + 4}$ (and $f_{yx}$ from $f_y$ is the same).
:::more **On a hillside:** how steep is it toward the east? How steep toward the north? Two different answers at the same place.

**Wrong turns**
- 4xy → f_x = 4: y is a number that stays: 4y.
- f_x with both letters differentiated.
- f_xx in place of f_xy: 6xy².

**Test at (1, 1):** f = 5; f_x = 7, f_y = 6: a step of 0.01 to the east: 5.07 (true 5.0703) ✓.

**Total change:** df = 7dx + 6dy: with both 0.01: 0.13: error calculation in measurements uses just this formula.

**Along a path** x(t), y(t): df/dt = f_x·x′ + f_y·y′: chain rule for two letters.

**Gradient** (7, 6): direction of steepest rise, size √85 = 9.2: next chapter.

**f_xy = f_yx** is a free check of your own work: do both once: 2 · 3x²y + 4 = 6x²y + 4 ✓.
:::remember **f_xy = f_yx.**
```

```example Worked example 2: a partial derivative at a point (GATE 2017 style)
$f(x, y, z) = (x^2 + 3y)(y + z^2)$. Find $\dfrac{\partial f}{\partial x}$ at $(1, 2, 1)$.
:::given only the first bracket contains $x$
:::find $f_x(1, 2, 1)$
:::idea The second bracket has no x, so it is only a factor.
:::step Treat $(y + z^2)$ as a constant.
$f_x = 2x(y + z^2)$
:::step Put in the point.
$2(1)(2 + 1) = 6$
:::answer $\ans{6}$. Expanding the product first only wastes time.
:::more **A picture frame that does not move:** only what is inside depends on x.

**Wrong turns**
- Numbers put in first: then nothing is left to differentiate.
- 3y differentiated to 3.
- Product rule for a factor without x.

**Order:** differentiate, then insert.

**Others at the same point:** f_y = 3(y + z²) + (x² + 3y) = 9 + 7 = 16; f_z = 2z(x² + 3y) = 14: for y the product rule **is** needed, since y sits in both brackets: a good comparison.

**Quick numerical test:** f(1.001, 2, 1) = (1.002001 + 6)·3 = 21.006003; f = 21: slope 6.003 ✓: with the GATE calculator every partial derivative can be checked in 20 seconds.

**Meaning:** if x grows by 1%, i.e. 0.01: f by 0.06, which is 0.29%: sensitivity = x·f_x/f = 0.286: the control chapter's word for the same.
:::remember **Don't multiply out.**
```

```example Worked example 3: Euler's theorem
Verify Euler's theorem for $f = x^2 + 3xy + y^2$.
:::given every term has degree 2, so $n = 2$
:::find $\find{xf_x + yf_y}$
:::idea If every term has the same degree n, scaling is easy.
:::step $f_x = 2x + 3y$, $f_y = 3x + 2y$.
$x(2x + 3y) + y(3x + 2y)$
:::step Expand.
$2x^2 + 6xy + 2y^2 = 2f$
:::answer $\ans{xf_x + yf_y = 2f}$
:::more **A recipe for 4 people cooked for 8:** if everything doubles, the cost of degree 1 doubles, an area of degree 2 becomes four times.

**Wrong turns**
- n = 3 because of three terms.
- 3xy has degree 1 + 1 = 2 ✓.
- Applied to x² + x: mixed degrees: not homogeneous.

**Fractions:** (x³ + y³)/(x + y): degree 2; x/y: degree 0: then x f_x + y f_y = 0.

**The exam's favourite:** u = tan⁻¹((x³ + y³)/(x − y)): tan u has degree 2: x u_x + y u_y = 2 tan u/sec² u = sin 2u: first find the homogeneous one, then the chain rule.

**Second order:** x²f_xx + 2xy f_xy + y²f_yy = n(n − 1)f: here 2f: check: 2x² + 6xy + 2y² ✓.

**In economy and physics:** gas laws, production functions; in electricity: P = V²/R has degree 2 − 1 = 1 in V and R: double both: double power ✓.
:::remember **x f_x + y f_y = n f.**
```

## Maxima and minima of f(x, y)

```formula
- Step 1: solve $f_x = 0$ and $f_y = 0$ together (stationary points).
- Step 2: at each point find $r = f_{xx}$, $s = f_{xy}$, $t = f_{yy}$.
- $rt - s^2 > 0$ and $r > 0$: **minimum**. $rt - s^2 > 0$ and $r < 0$: **maximum**. $rt - s^2 < 0$: **saddle point** (neither). $rt - s^2 = 0$: test fails.
- If $f$ depends only on $u = x + y$, then $f$ has the same value all along each line $x + y = $ constant, so a minimum is reached on a **whole line** (infinitely many points).
```

### Why the test is $rt - s^2$

At a flat point the hill looks like $\frac12(r\,h^2 + 2s\,hk + t\,k^2)$ for a small step $(h, k)$. Is this always positive (a pit), always negative (a top), or sometimes one and sometimes the other (a saddle, like a mountain pass)? Complete the square:

$$r\,h^2 + 2s\,hk + t\,k^2 = \frac1r\left[(rh + sk)^2 + (rt - s^2)k^2\right]$$

If $rt - s^2 > 0$, the bracket is a sum of two squares and never negative. Then only the sign of $r$ decides: plus is a minimum, minus a maximum. If $rt - s^2 < 0$, the bracket can have both signs, so it goes up in one direction and down in another: a **saddle**.

![Three kinds of flat point: a pit, a top and a pass](fig:cal-saddle)

```example Worked example 4: a minimum of two variables
Find the minimum of $f(x, y) = x^2 + y^2 - 4x + 6y + 15$.
:::given $\given{f_x = 2x - 4, \; f_y = 2y + 6}$
:::find the minimum value
:::idea Flat in both directions, then test: valley, hill or saddle.
:::step Stationary point.
$x = 2, \; y = -3$
:::step $r = 2$, $s = 0$, $t = 2$: $rt - s^2 = 4 > 0$ and $r > 0$.
minimum
:::step Value: $4 + 9 - 8 - 18 + 15$.
$2$
:::answer $\ans{\text{min } 2 \text{ at } (2, -3)}$. Check by completing squares: $(x - 2)^2 + (y + 3)^2 + 2$.
:::more **The lowest point of a bowl:** a marble rests there.

**Wrong turns**
- Value −(4 + 9) + 15 = 2 ✓, but −13 without +15.
- (−2, 3): signs.
- rt − s² > 0 taken alone as "minimum": look at r also.

**By completing squares** no calculus is needed: the constant that remains is the minimum: 15 − 4 − 9 ✓: for every quadratic without xy the quickest way.

**Level lines:** circles around (2, −3): f = 6: radius 2.

**With a condition** (on x + y = 1): Lagrange: here: distance from (2, −3) to the line: (x, y) = (3, −2): value 1 + 1 + 2 = 4: the condition makes it higher ✓.

**With xy-term:** x² + xy + y²: rt − s² = 4 − 1 = 3 > 0 ✓ min; x² + 3xy + y²: 4 − 9 < 0: saddle: although both squares are positive!

**Least squares, economic load dispatch:** always "bottom of a bowl".
:::remember **rt − s² > 0: r > 0 minimum, r < 0 maximum.**
```

```example Worked example 5: a saddle point
Classify the stationary point of $f(x, y) = xy$.
:::given $\given{f_x = y, \; f_y = x}$
:::find its type
:::idea Up in one direction and down in the other, like a horse's saddle.
:::step Stationary point.
$(0, 0)$
:::step $r = 0$, $s = 1$, $t = 0$: $rt - s^2 = -1 < 0$.
saddle point
:::answer $\ans{\text{saddle point at } (0, 0)}$: $f$ is positive in two quarters and negative in the other two.
:::more **A mountain pass:** the highest point of the road, the lowest point between two peaks.

**Wrong turns**
- "f = 0 there, so minimum".
- r = 0: "test fails": no: the test is silent only if rt − s² = 0.
- s²: (−1)² mistakes.

**Walk along y = x:** f = x²: up; along y = −x: −x²: down ✓: turned by 45° it is u² − v²: the standard saddle.

**By eigenvalues** of the matrix [[0, 1], [1, 0]]: +1 and −1: different signs: saddle. Both plus: minimum; both minus: maximum: the same test in matrix language: rt − s² is the determinant.

**x² − y², x³ − 3xy + y³:** at (0, 0) saddle, at (1, 1) minimum (−1): the usual full question: find all points, test each.

**Stability:** power-system swing: the unstable equilibrium is just such a saddle in the energy: transient energy function.
:::remember **rt − s² < 0 → saddle.**
```

```example Worked example 6: a whole line of minimizers (GATE 2025 style)
Find all points where $f(x, y) = (x - y)^2 + (x - y - 2)^2$ is smallest.
:::given $f$ depends only on $u = x - y$
:::find the set of minimizers
:::idea Only x − y matters, so make one letter of it.
:::step Write $g(u) = u^2 + (u - 2)^2$. $g'(u) = 2u + 2(u - 2) = 0$.
$u = 1$
:::step Every point with $x - y = 1$ gives the same smallest value $g(1) = 2$.
a straight line
:::answer $\ans{\text{infinitely many minimizers: the line } x - y = 1}$. Here $rt - s^2 = 4 \cdot 4 - (-4)^2 = 0$, so the test would have failed.
:::more **A river valley:** the whole river bed is equally low.

**Wrong turns**
- "No minimum, since the test gives 0".
- One point (1, 0) named as the only one.
- u = 0 or 2: only one of the two squares is zero there: value 4.

**Why u = 1?** Two wishes: u = 0 and u = 2: the best compromise is the middle: sum of squares 1 + 1 = 2 ✓: the mean minimises squares.

**With numbers:** (5, 4): 1 + 1 = 2 ✓; (1, 0): 2 ✓.

**What says the matrix?** [[4, −4], [−4, 4]]: eigenvalues 8 and 0: zero = direction along the valley (1, 1).

**In fitting data:** if two inputs always move together, the best coefficients are not unique: only their difference is fixed: exactly this valley: machine learning calls it "collinear", and adds a small term λ(x² + y²): then one single point (½, −½) is chosen.

**Exam words:** "unique", "infinitely many", "none": three options: picture first.
:::remember **u = x − y; a whole line of answers.**
```

```remember
- Partial derivative: hold the other variables fixed.
- $rt - s^2 > 0$: max or min (sign of $r$ decides). $< 0$: saddle.
- Euler: $xf_x + yf_y = nf$ for a homogeneous function of degree $n$.
```

```watchout
- In $f_x$, a term with no $x$ in it differentiates to 0, even if it has $y$ in it.
- $rt - s^2 = 0$ does not mean "no minimum"; look at the function itself.
```

## Exercise 2E

1. $f = x^2y + \sin y$. Find $f_x$ and $f_y$.
2. $f = e^{xy}$. Find $f_x$ and $f_{xy}$.
3. $f(x, y, z) = xyz + x^2$. Find $f_x$ at $(1, 2, 3)$.
4. $f = x^3 + y^3$, homogeneous of degree 3. Find $xf_x + yf_y$ in terms of $f$.
5. $f = x^2y$, $x = t$, $y = t^2$. Find $\dfrac{df}{dt}$.
6. Find the minimum of $f = x^2 + y^2 + 2x - 2y$.
7. Classify the stationary point of $f = x^2 - y^2$.
8. Find the maximum of $f = 10 - x^2 - 2y^2$.
9. How many points minimize $f = (x + 2y)^2$?

**Answers:** 1. $f_x = 2xy$, $f_y = x^2 + \cos y$ 2. $f_x = ye^{xy}$, $f_{xy} = e^{xy}(1 + xy)$ 3. 8 4. $3f$ 5. $4t^3$ 6. $-2$ at $(-1, 1)$ 7. saddle point at $(0, 0)$ 8. 10 at $(0, 0)$ 9. infinitely many (the line $x + 2y = 0$)
