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
:::more **The sign of the slope is the traffic light:** plus: up; minus: down.

**Wrong turns**
- Setting f < 0 instead of f′ < 0.
- (x − 3)(x + 1) negative outside.
- Roots with wrong signs: −3 and 1.

**A number line with one test value:** x = 0: −9 < 0 ✓ between; x = 10: plus; x = −10: plus.

**Turning points:** at −1: f = 9: local maximum; at 3: −23: local minimum: a cubic with two flat points always goes up, down, up (if a > 0).

**Middle of the two:** x = 1: there f″ = 6x − 6 = 0: the steepest fall: slope −12: inflection point: a cubic is point-symmetric about it.

**How many zeros?** 9 > 0 and −23 < 0: three crossings.

**Without real roots of f′** (x³ + x): always increasing: discriminant of f′ negative: "for which k is x³ + kx increasing everywhere?": k ≥ 0.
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
:::more **A path over a hill and through a valley.**

**Wrong turns**
- f″(1) = −6, "negative, so minimum".
- x-value given as the answer when the **value** is asked: 1 and 5 against 3 and 1: read the question.
- f″ = 0 taken as "neither": then the test is silent: x⁴ has a minimum there.

**Without f″:** sign of f′ before and after: + → −: top; − → +: bottom: always works.

**Sketch:** f(0) = 1, top (1, 5), bottom (3, 1), then up: f(4) = 5: symmetrical about (2, 3) ✓.

**"Local" only:** f grows without limit: no absolute maximum on the whole line: next example.

**Equation f(x) = m:** three solutions for 1 < m < 5: one drawing answers "for how many m?".

**In engineering:** cost, loss, bending line of a beam: moment largest where shear force = 0 ✓ the same thought.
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
:::more **The highest point of a walk may be the place where you stopped,** not a peak.

**Wrong turns**
- 5: the local top.
- f(5) by estimation: 125 − 150 + 45 + 1 = 21 ✓ do it carefully.
- f″ needed: no: compare values only.

**Method for closed intervals:** (1) flat points inside, (2) points without derivative, (3) both ends: a list of four or five numbers: the largest and the smallest are the answer. No test of type needed.

**The smallest here:** 1: at x = 0 **and** x = 3: a tie.

**Change the interval:** [0, 3.5]: f(3.5) = 1.875: then 5 wins. [0, 4]: f(4) = 5: tie. So the question "for which end b does the maximum change?" 4.

**On open intervals** (0, 5): no maximum: 21 is approached but never reached.

**In machines:** the largest load at the end of the allowed range: thermal limit instead of optimum: the same thing.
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
:::more **First the square pushes up, then the e-function pulls down and wins.**

**Wrong turns**
- x = 0 as the maximum: there f = 0: minimum.
- Product rule forgotten.
- e^(−2) alone: 0.135.

**General pattern:** xⁿe^(−x): maximum at x = n; xⁿe^(−ax): at n/a: with it such questions take ten seconds.

**Why is this top also the highest of all?** f(0) = 0, f(∞) = 0, between them positive with only one flat point ✓.

**Not on the whole line:** for x → −∞: x²e^(−x) → ∞: that is why x > 0 stands there: a detail with consequences.

**Where does it occur?** Step response differences $e^{-t} - e^{-2t}$, critically damped impulse te^(−t): peak at 1/a; radiation curves; probability densities (gamma).

**Inflection points:** f″ = e^(−x)(x² − 4x + 2) = 0: x = 2 ± √2: 0.59 and 3.41: symmetrical around the top.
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
:::more **A bird's beak pointing down:** the tip is the lowest point, though no tangent lies flat there.

**Wrong turns**
- "f′ = 0 has no solution, so no minimum".
- (x + 2)^(2/3) thought undefined for x < −2: cube root of a square: fine.
- Minimum −2: this is the place, the value is 0.

**Which points are critical?** f′ = 0 **or** f′ does not exist (and f itself exists). For 1/x at 0 f does not exist: no critical point.

**Left and right of the tip:** slope → −∞ and +∞: a cusp. |x|: finite slopes: a corner. x^(1/3): both +∞: vertical tangent, no extreme value: compare the sign change of f′: this decides.

**The calculator** may refuse (−1)^(2/3): write ((−1)²)^(1/3).

**In practice:** a search program that only looks for "slope zero" misses such minima: cost functions with |error| have them: they are used in statistics (median).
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
:::more **A water meter that runs forward and backward:** its reading falls as long as the flow is negative.

**Wrong turns**
- Integrating first: x³/3 − 5x²/2 + 4x: right but long.
- Decreasing where the integrand **falls** (x < 2.5): mixing f′ and f″.
- Limit 0 important? No: it only shifts f.

**Values:** f(1) = 11/6 = 1.83 (local max), f(4) = −2.67 (local min): f(1) − f(4) = 4.5 = area under the axis: (4 − 1)³/6 ✓ a handy formula for parabolas between their zeros.

**With another upper limit:** ∫₀^(x²): times 2x: chain rule: (x² − 1)(x² − 4)·2x.

**With x in both limits:** upper minus lower, each with its own derivative (Leibniz).

**With x inside the integrand too:** then an additional integral of the partial derivative: read closely.

**In circuits:** capacitor voltage falls while the current is negative: exactly this.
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
:::more **The letter W:** two feet on the ground, one bump in the middle.

**Wrong turns**
- 3 minima.
- f(0) = 1 as a minimum since f′ = 0.
- Multiplying out: x⁴ − 2x² + 1: right, but the square shows more.

**By f″** = 12x² − 4: at ±1: 8 > 0 ✓; at 0: −4 < 0 ✓.

**General:** (g(x))²: minima at the real zeros of g; maxima where |g| has a local peak. For a cubic g with three real zeros: three minima, two maxima.

**If g has no real zero** (x² + 1)²: only the minimum of g: x = 0: one.

**GATE's variant:** (x² − 4)²: the same: 2; "(x² − 1)² + x"? then the symmetry is broken: calculate.

**In physics:** a ball in a double well: two rest positions, one unstable: a flip-flop, a snap switch: two stable states and one tipping point.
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
