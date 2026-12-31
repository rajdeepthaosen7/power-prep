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
