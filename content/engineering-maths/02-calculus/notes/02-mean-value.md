The mean value theorems say that a smooth curve must, somewhere, have a slope equal to its **average** slope. They are short to learn, and GATE asks them as "at least at one point in this interval, $dy/dx$ is exactly ..." or "find $c$".

## The idea: a toll road

You enter a toll road at 2 o'clock and leave it at 3 o'clock, 100 km further. The police send you a fine for driving at 100 km/h where 80 is allowed. No camera saw you. How can they know? If your **average** was 100, you cannot have been below 100 all the time, nor above it all the time. So at some moment your speedometer showed exactly 100.

That is the whole mean value theorem. The slope of the curve is the speed, the slope of the chord is the average.

## Rolle's theorem

```definition
- **Rolle's theorem:** if $f$ is continuous on $[a, b]$, differentiable on $(a, b)$, and $f(a) = f(b)$, then there is at least one $c$ in $(a, b)$ with $f'(c) = 0$.
- In pictures: a smooth curve that starts and ends at the same height has a flat point (a top or a bottom) in between.
```

```example Worked example 1: Rolle's theorem
Verify Rolle's theorem for $f(x) = x^2 - 4x + 3$ on $[1, 3]$ and find $c$.
:::given $\given{f(1) = 1 - 4 + 3 = 0, \; f(3) = 9 - 12 + 3 = 0}$
:::find $\find{c}$ with $f'(c) = 0$
:::idea If you start and end at the same height, somewhere the road is flat.
:::step $f$ is a polynomial, so it is continuous and differentiable. The end values are equal.
the conditions hold
:::step $f'(x) = 2x - 4 = 0$.
$x = 2$
:::answer $\ans{c = 2}$, which lies inside $(1, 3)$.
:::remember **f(a) = f(b) → f′(c) = 0.**
```

## Lagrange's mean value theorem (MVT)

```formula
- If $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, there is at least one $c$ in $(a, b)$ with
$$f'(c) = \frac{f(b) - f(a)}{b - a}$$
- Left side: slope of the curve at $c$. Right side: slope of the straight line (chord) joining the two ends.
- For a **quadratic** $f(x) = px^2 + qx + r$, the point $c$ is always the **midpoint** $\dfrac{a + b}{2}$.
- **Cauchy's MVT:** for two such functions $f$ and $g$ (with $g' \ne 0$), $\dfrac{f'(c)}{g'(c)} = \dfrac{f(b) - f(a)}{g(b) - g(a)}$.
```

### Why it is true

![Move the chord parallel to itself: at the last touch it is a tangent](fig:cal-mvt)

**Rolle first.** The curve starts and ends at the same height. Either it is flat all the way, or it goes up (or down) and must come back. To come back it must turn, and at the turning point of a smooth curve the slope is 0.

**Lagrange from Rolle.** Tilt the page until the chord is level. Now both ends have the same height, and Rolle gives a flat point. Turn the page back: there the curve is parallel to the chord.

**Why the midpoint for a quadratic?** Let $f = px^2 + qx + r$. The chord slope is $\frac{p(b^2 - a^2) + q(b - a)}{b - a} = p(a + b) + q$. The slope of the curve is $2pc + q$. Make them equal: $c = \frac{a + b}{2}$.

```example Worked example 2: MVT for a cubic
Find $c$ for $f(x) = x^3$ on $[0, 2]$.
:::given $\given{f(0) = 0, \; f(2) = 8}$
:::find $\find{c}$
:::idea Your average speed was also your real speed at some moment.
:::step Chord slope.
$\dfrac{8 - 0}{2 - 0} = 4$
:::step Set $f'(c) = 3c^2$ equal to it.
$3c^2 = 4$, $c^2 = \tfrac43$
:::answer $\ans{c = \tfrac{2}{\sqrt3} \approx 1.155}$ (the negative root is outside $(0, 2)$).
:::remember **f′(c) = [f(b) − f(a)]/(b − a).**
```

```example Worked example 3: the exact slope that must occur (GATE 2013 style)
$y = 3x^2 + 2x$ on the interval $(1, 3)$. What value must $dy/dx$ take at least once?
:::given $\given{y(1) = 5, \; y(3) = 33}$
:::find the guaranteed slope
:::idea The same: the slope of the chord must appear.
:::step Chord slope.
$\dfrac{33 - 5}{3 - 1} = 14$
:::step Check with the midpoint rule for a quadratic: $c = 2$, $y'(2) = 6(2) + 2$.
$14$
:::answer $\ans{\dfrac{dy}{dx} = 14}$ somewhere in $(1, 3)$.
:::remember **For a quadratic c is the middle.**
```

```example Worked example 4: Cauchy's mean value theorem
Find $c$ for $f(x) = x^2$ and $g(x) = x^3$ on $[1, 2]$.
:::given $\given{f(2) - f(1) = 3, \; g(2) - g(1) = 7}$
:::find $\find{c}$
:::idea Two functions, and the ratio of their gains.
:::step Ratio of derivatives.
$\dfrac{f'(c)}{g'(c)} = \dfrac{2c}{3c^2} = \dfrac{2}{3c}$
:::step Set it equal to $\dfrac37$.
$\dfrac{2}{3c} = \dfrac37$, $9c = 14$
:::answer $\ans{c = \tfrac{14}{9} \approx 1.56}$, inside $(1, 2)$.
:::remember **f′(c)/g′(c) = Δf/Δg.**
```

```remember
- Rolle: equal end values $\Rightarrow$ a flat point inside.
- MVT: some slope inside equals (change in $f$) / (change in $x$).
- Quadratic: $c$ is the midpoint of the interval.
```

```watchout
- The theorems need continuity on the closed interval **and** differentiability inside. $|x|$ on $[-1, 1]$ has equal end values but no flat point, because of the corner at 0.
- The theorem promises **at least one** $c$, not exactly one.
```

## Exercise 2B

1. Find $c$ in Rolle's theorem for $f(x) = x^2 - 6x + 8$ on $[2, 4]$.
2. Find $c$ in the MVT for $f(x) = x^2 + 2x$ on $[0, 4]$.
3. Find $c$ in the MVT for $f(x) = \ln x$ on $[1, e]$.
4. Find $c$ in the MVT for $f(x) = \sqrt{x}$ on $[1, 4]$.
5. Why does Rolle's theorem not apply to $f(x) = |x|$ on $[-2, 2]$?
6. $y = 4x^2 - x$ on $(2, 5)$. What value must $dy/dx$ take at least once?

**Answers:** 1. 3 2. 2 3. $e - 1 \approx 1.72$ 4. $\tfrac94$ 5. $|x|$ is not differentiable at 0 6. 27
