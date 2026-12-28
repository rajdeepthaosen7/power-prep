When an integral has no neat answer, or when we only have a table of values, we add up areas of simple shapes. The **trapezoidal rule** joins the points by straight lines. **Simpson's rule** joins them by parabolas and is far more accurate. GATE also uses the trapezoidal rule to take one step of a differential equation.

## The rules

```definition
- Split $[a, b]$ into $n$ equal strips of width $h = \dfrac{b - a}{n}$.
- The points are $x_0 = a, x_1, \dots, x_n = b$, and $y_k = f(x_k)$.
```

```formula
- **Trapezoidal rule:** $\displaystyle\int_a^b f\,dx \approx \frac{h}{2}\Big[y_0 + 2(y_1 + y_2 + \dots + y_{n-1}) + y_n\Big]$.
- **One strip:** $\dfrac{h}{2}(y_0 + y_1)$, the area of one trapezium.
- **Simpson's 1/3 rule** ($n$ even): $\displaystyle\int_a^b f\,dx \approx \frac{h}{3}\Big[y_0 + 4(\text{odd } y\text{'s}) + 2(\text{inner even } y\text{'s}) + y_n\Big]$.
- **Simpson's 3/8 rule** ($n$ a multiple of 3): $\dfrac{3h}{8}\Big[y_0 + 3y_1 + 3y_2 + 2y_3 + 3y_4 + \dots + y_n\Big]$.
- **One step of** $\dfrac{dx}{dt} = g(t)$ by the trapezoidal rule: $x(t + h) = x(t) + \dfrac{h}{2}\big[g(t) + g(t + h)\big]$.
```

How good each rule is:

| Rule | Fits the points with | Exact for | Error shrinks like |
|---|---|---|---|
| Trapezoidal | straight lines | straight lines (degree 1) | $h^2$ |
| Simpson's 1/3 | parabolas | cubics (degree 3) | $h^4$ |
| Simpson's 3/8 | cubics | cubics (degree 3) | $h^4$ |

```example Worked example 1: both rules on x squared
Find $\displaystyle\int_0^1 x^2\,dx$ with $h = 0.5$, by the trapezoidal rule and by Simpson's rule.
:::given $y_0 = 0$, $y_1 = 0.25$, $y_2 = 1$; exact value $\tfrac13$
:::find both estimates
:::idea Straight tops or curved tops on the strips.
:::step Trapezoidal: $\dfrac{0.5}{2}\big[0 + 2(0.25) + 1\big] = 0.25 \times 1.5 = 0.375$.
Simpson: $\dfrac{0.5}{3}\big[0 + 4(0.25) + 1\big] = \dfrac{0.5}{3} \times 2 = 0.3333$.
:::answer $\ans{0.375 \text{ and } \tfrac13}$. Simpson is exact for $x^2$; the trapezoidal rule is too big because the curve bends upwards.
:::remember **Trapezium: h/2(1, 2, …, 1). Simpson: h/3(1, 4, 1).**
```

```example Worked example 2: a table with five points
Find $\displaystyle\int_0^1 \frac{dx}{1 + x}$ with $h = 0.25$ by both rules.
:::given $y = 1,\ 0.8,\ 0.6667,\ 0.5714,\ 0.5$ at $x = 0, 0.25, 0.5, 0.75, 1$; exact value $\ln 2 = 0.6931$
:::find both estimates
:::idea The same with more strips.
:::step Trapezoidal: $0.125\big[1 + 2(0.8 + 0.6667 + 0.5714) + 0.5\big] = 0.125 \times 5.5762 = 0.6970$.
Simpson: $\dfrac{0.25}{3}\big[1 + 4(0.8 + 0.5714) + 2(0.6667) + 0.5\big] = 0.08333 \times 8.3190 = 0.6933$.
:::answer $\ans{0.6970 \text{ and } 0.6933}$. Simpson is off by only $0.0002$.
:::remember **Simpson: 1, 4, 2, 4, 1; even number of strips.**
```

```example Worked example 3: Simpson on a sine curve
Find $\displaystyle\int_0^{\pi}\sin x\,dx$ with four strips by both rules.
:::given $h = \tfrac{\pi}{4}$; $y = 0,\ 0.7071,\ 1,\ 0.7071,\ 0$; exact value 2
:::find both estimates
:::idea A hill lies above its chords.
:::step Trapezoidal: $\dfrac{\pi}{8}\big[0 + 2(0.7071 + 1 + 0.7071) + 0\big] = 0.3927 \times 4.8284 = 1.8961$.
Simpson: $\dfrac{\pi}{12}\big[0 + 4(0.7071 + 0.7071) + 2(1) + 0\big] = 0.2618 \times 7.6569 = 2.0046$.
:::answer $\ans{1.896 \text{ and } 2.005}$. This curve bends downwards, so the trapezoidal rule is too small.
:::remember **Bends down → trapezium too small.**
```

```example Worked example 4: Simpson is exact for a cubic
Find $\displaystyle\int_0^2 x^3\,dx$ by Simpson's rule with $h = 1$.
:::given $y_0 = 0$, $y_1 = 1$, $y_2 = 8$
:::find the estimate
:::idea Simpson is a little better than one would think.
:::step $\dfrac13\big[0 + 4(1) + 8\big] = \dfrac{12}{3} = 4$.
:::answer $\ans{4}$, which is exactly $\tfrac{2^4}{4}$.
:::remember **Exact up to x³.**
```

```example Worked example 5: one trapezoidal step of a differential equation
$\dfrac{dx}{dt} = e^{-t}$ for $t \ge 0$, with $x(0) = 0$. Find $x(0.1)$ by one trapezoidal step.
:::given $h = 0.1$, $g(0) = 1$, $g(0.1) = e^{-0.1} = 0.904837$
:::find $x(0.1)$
:::idea A step in time is one strip.
:::step $x(0.1) = 0 + \dfrac{0.1}{2}(1 + 0.904837) = 0.05 \times 1.904837$.
:::answer $\ans{x(0.1) \approx 0.095242}$. The exact value $1 - e^{-0.1} = 0.095163$ is very close.
:::remember **h/2(old slope + new slope).**
```

```remember
- Trapezoidal: ends once, inner points twice, times $\tfrac{h}{2}$.
- Simpson 1/3: pattern $1, 4, 2, 4, \dots, 2, 4, 1$, times $\tfrac{h}{3}$; needs an **even** number of strips (odd number of points).
- Simpson is exact up to cubics; the trapezoidal rule only for straight lines.
- If the curve bends upwards (like $x^2$, $e^x$), the trapezoidal rule gives too much; if it bends downwards, too little.
```

```watchout
- $h$ is the strip width, not the number of strips.
- In Simpson's rule the coefficient 4 goes on $y_1, y_3, \dots$ (odd), and 2 on the inner even ones. Swapping them is the usual slip.
- For a step input $u(t)$, the right side at $t = 0$ uses the value just after the switch ($u = 1$), as the start of the step.
- The trapezoidal estimate of one small step is very close to the exact value, so the options may differ only in the place of the decimal point. Count the zeros.
```

## Exercise 7C

1. Find $\int_0^2 x^2\,dx$ by the trapezoidal rule with $h = 1$.
2. Find $\int_0^2 x^2\,dx$ by Simpson's rule with $h = 1$.
3. Find $\int_1^2 \frac{dx}{x}$ by the trapezoidal rule with $h = 0.5$ (4 decimals).
4. Find $\int_1^2 \frac{dx}{x}$ by Simpson's rule with $h = 0.5$ (4 decimals).
5. Find $\int_0^1 e^x\,dx$ by Simpson's rule with $h = 0.5$ (4 decimals).
6. Can Simpson's 1/3 rule be used with 5 strips?
7. $\dfrac{dv}{dt} = 2t$ with $v(0) = 1$. Find $v(0.2)$ by one trapezoidal step.
8. For $\int_0^1 x\,dx$, which rules give the exact answer?

**Answers:** 1. $3$ 2. $\tfrac83 \approx 2.667$ (exact) 3. $0.7083$ 4. $0.6944$ 5. $1.7189$ 6. No, it needs an even number of strips 7. $1 + 0.1(0 + 0.4) = 1.04$ 8. Both (the trapezoidal rule is exact for straight lines)
