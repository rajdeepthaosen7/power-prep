Maxima and minima is the most asked calculus topic in GATE EE: about one question every year. The method is always the same three steps: find where the slope is zero, test each point, and on a closed interval also check the two ends.

## Increasing, decreasing and critical points

```definition
- $f$ is **increasing** where $f'(x) > 0$ and **decreasing** where $f'(x) < 0$.
- **Critical point:** a point where $f'(x) = 0$ or $f'(x)$ does not exist (a corner or a cusp).
- **Local maximum:** higher than all nearby points. **Local minimum:** lower than all nearby points.
- **Absolute (global) maximum / minimum:** the highest / lowest value over the whole interval asked about.
- **Point of inflection:** where the curve changes from bending up to bending down ($f''$ changes sign).
```

```formula
- **First derivative test:** at a critical point, $f'$ changes $+ \to -$: maximum; $- \to +$: minimum; no change: neither.
- **Second derivative test:** $f'(c) = 0$ and $f''(c) < 0$: maximum; $f''(c) > 0$: minimum; $f''(c) = 0$: test fails, use the first derivative test.
- **Closed interval $[a, b]$:** absolute max/min is the biggest/smallest of $f(a)$, $f(b)$ and $f$ at the critical points **inside** $[a, b]$.
- **If $f'' > 0$ everywhere** (convex, bowl shape): $f$ has **at most one** local minimum and **no** local maximum. It may have no minimum at all ($e^x$).
- A **cubic** has at most 2 turning points and at least 1 real root. A polynomial of degree $n$ has at most $n - 1$ turning points.
- **Derivative of an integral:** $\dfrac{d}{dx}\displaystyle\int_a^x g(t)\,dt = g(x)$.
```

### Why these tests work

![Slope + 0 −: a top. Slope − 0 +: a bottom](fig:cal-turning)

- **Flat at the top.** Walk over a hill. First you go up (slope positive), then down (slope negative). Between them the slope must pass through 0. In a valley it is the other way.
- **$f''$ tells the bending.** $f''$ is the change of the slope. If $f'' < 0$, the slope is falling: from plus to minus. That is a hill. If $f'' > 0$, the slope is rising: a valley. If $f'' = 0$, it does not tell, so look at the signs of $f'$ yourself.
- **Why the ends count.** On a closed piece of road the highest place may simply be where the road stops, still going up. There the slope is not 0. So the ends must always be compared.
- **$f'' > 0$ everywhere: at most one minimum.** The slope only grows. So it can pass through 0 only once, from minus to plus. It may never reach 0 at all, as with $e^x$, so even one minimum is not promised.
- **Derivative of an integral.** $\int_a^xg\,dt$ is the area up to $x$. Move $x$ by a small $dx$, and a thin strip of height $g(x)$ is added. So the area grows at the rate $g(x)$.

```example Worked example 1: increasing and decreasing
Where is $f(x) = x^3 - 3x^2 - 9x + 4$ decreasing?
:::given $\given{f'(x) = 3x^2 - 6x - 9}$
:::find the interval where $f'(x) < 0$
:::idea Falling means negative slope.
:::step Factor.
$3(x^2 - 2x - 3) = 3(x - 3)(x + 1)$
:::step The product is negative between the roots.
$-1 < x < 3$
:::answer $\ans{f \text{ decreases on } (-1, 3)}$ and increases outside it.
:::remember **Factor f′; negative between the roots (when it opens upwards).**
```

```example Worked example 2: local maximum and minimum
Find the local maximum and minimum of $f(x) = x^3 - 6x^2 + 9x + 1$.
:::given $\given{f'(x) = 3x^2 - 12x + 9, \; f''(x) = 6x - 12}$
:::find the turning points and their type
:::idea On top and at the bottom the road is flat; the second derivative tells which.
:::step $f'(x) = 3(x - 1)(x - 3) = 0$.
$x = 1, \; x = 3$
:::step $f''(1) = -6 < 0$: maximum. $f(1) = 1 - 6 + 9 + 1$.
local max $= 5$ at $x = 1$
:::step $f''(3) = 6 > 0$: minimum. $f(3) = 27 - 54 + 27 + 1$.
local min $= 1$ at $x = 3$
:::answer $\ans{\text{max } 5 \text{ at } x = 1; \; \text{min } 1 \text{ at } x = 3}$
:::remember **f″ < 0: top. f″ > 0: bottom.**
```

```example Worked example 3: absolute maximum on a closed interval
Find the largest value of $f(x) = x^3 - 6x^2 + 9x + 1$ on $[0, 5]$.
:::given the turning points $x = 1, 3$ from Worked example 2, both inside $[0, 5]$
:::find the absolute maximum
:::idea On a closed piece the end may be the highest.
:::step Values at the turning points.
$f(1) = 5, \; f(3) = 1$
:::step Values at the ends.
$f(0) = 1, \; f(5) = 125 - 150 + 45 + 1 = 21$
:::answer $\ans{\text{absolute max} = 21 \text{ at } x = 5}$. The end point beats the local maximum. Always check the ends.
:::remember **Always check the ends too.**
```

```example Worked example 4: a maximum on an open interval
Find the maximum of $f(x) = x^2e^{-x}$ for $x > 0$.
:::given $\given{f'(x) = 2xe^{-x} - x^2e^{-x} = xe^{-x}(2 - x)}$
:::find the maximum value
:::idea Only one flat point, first up and then down: this is the top.
:::step For $x > 0$, $f' = 0$ only at $x = 2$. Before 2, $f' > 0$; after 2, $f' < 0$.
maximum at $x = 2$
:::step Value.
$f(2) = 4e^{-2}$
:::answer $\ans{4e^{-2} \approx 0.54}$
:::remember **x²e^(−x): at x = 2.**
```

```example Worked example 5: a minimum where the derivative does not exist
Find the minimum of $f(x) = (x + 2)^{2/3}$.
:::given $\given{f'(x) = \tfrac23 (x + 2)^{-1/3}}$
:::find where the minimum is
:::idea A sharp point can also be the lowest.
:::step $f'$ is never 0, but it does not exist at $x = -2$ (a cusp).
critical point $x = -2$
:::step $f(x) \ge 0$ always, and $f(-2) = 0$.
lowest value 0
:::answer $\ans{\text{minimum at } x = -2}$. A critical point can be where $f'$ does not exist.
:::remember **Check where f′ does not exist.**
```

```example Worked example 6: a function defined by an integral (GATE 2022 style)
$f(x) = \displaystyle\int_0^x (t - 1)(t - 4)\,dt$. Where is $f$ decreasing?
:::given the integrand $(t - 1)(t - 4)$
:::find where $f'(x) < 0$
:::idea Differentiating undoes the integral, so f′ stands there already.
:::step Derivative of an integral with upper limit $x$ is the integrand at $x$.
$f'(x) = (x - 1)(x - 4)$
:::step Negative between the roots.
$1 < x < 4$
:::answer $\ans{f \text{ decreases on } (1, 4)}$. No need to do the integration.
:::remember **f′(x) = the function inside at x.**
```

```example Worked example 7: counting minima of a squared function
How many local minima does $f(x) = (x^2 - 1)^2$ have?
:::given $\given{f'(x) = 2(x^2 - 1) \cdot 2x = 4x(x - 1)(x + 1)}$
:::find the type of each critical point
:::idea A square cannot go below zero, so its zeros are the lowest points.
:::step Critical points.
$x = -1, 0, 1$
:::step $f(\pm1) = 0$ and $f \ge 0$ everywhere, so $\pm1$ are minima. $f(0) = 1$ is higher than its neighbours.
two minima, one maximum
:::answer $\ans{2 \text{ minima } (x = \pm1), \; 1 \text{ maximum } (x = 0)}$
:::remember **Minima where the inside is 0.**
```

```remember
- Closed interval: compare $f$ at the ends and at the critical points inside. The answer is often at an end.
- A critical point outside the interval does not count.
- $f'' > 0$ everywhere: at most one minimum, no maximum.
- A downward parabola $-x^2 + \dots$ has only a maximum; an upward one only a minimum.
```

```watchout
- $f'(c) = 0$ does not by itself mean a max or min: $x^3$ at 0 is a point of inflection.
- Do not forget points where $f'$ does not exist.
- "Maximum value" asks for $f(c)$, not $c$.
```

## Exercise 2C

1. Where is $f(x) = 2x^3 - 9x^2 + 12x$ increasing?
2. Find the local maximum and minimum values of $f(x) = 2x^3 - 9x^2 + 12x$.
3. Find the absolute maximum and minimum of $f(x) = x^2 - 4x + 5$ on $[0, 5]$.
4. Find the maximum of $f(x) = xe^{-2x}$ for $x > 0$.
5. Find the minimum value of $f(x) = x + \dfrac1x$ for $x > 0$.
6. $f(x) = \displaystyle\int_0^x t(t - 2)\,dt$. Where is $f$ decreasing?
7. How many turning points can a polynomial of degree 4 have, at most?
8. Find the maximum of $f(x) = 4 + 2x - x^2$.
9. Is $x = 0$ a maximum, a minimum or neither for $f(x) = x^3$?
10. Find the absolute maximum of $f(x) = x^3 - 3x$ on $[-2, 3]$.

**Answers:** 1. $x < 1$ and $x > 2$ 2. max $5$ at $x = 1$, min $4$ at $x = 2$ 3. max $10$ (at 5), min $1$ (at 2) 4. $\tfrac{1}{2e} \approx 0.184$ (at $x = \tfrac12$) 5. 2 (at $x = 1$) 6. $(0, 2)$ 7. 3 8. 5 (at $x = 1$) 9. neither (inflection) 10. 18 (at $x = 3$)
