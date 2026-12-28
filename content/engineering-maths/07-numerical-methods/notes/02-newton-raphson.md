The Newton-Raphson method is the GATE favourite of this chapter. It uses the tangent to the curve: from the guess $x_n$, slide down the tangent line to the $x$-axis, and that point is the next guess. When it works, it is very fast.

## The formula

```definition
- At the guess $x_n$, the tangent to $y = f(x)$ is $y = f(x_n) + f'(x_n)(x - x_n)$.
- Setting $y = 0$ gives the next guess. That is the whole method.
```

```formula
- **Newton-Raphson:** $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$.
- **Square root of $N$** (from $x^2 - N = 0$): $x_{n+1} = \dfrac12\left(x_n + \dfrac{N}{x_n}\right)$.
- **Cube root of $N$** (from $x^3 - N = 0$): $x_{n+1} = \dfrac13\left(2x_n + \dfrac{N}{x_n^2}\right)$.
- **Speed:** near a simple root the error is roughly squared each step (quadratic convergence), so the number of correct digits about doubles.
- **Secant method** (no derivative needed): $x_{n+1} = x_n - f(x_n)\dfrac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}$.
```

```example Worked example 1: two steps on a cubic
Solve $x^3 - 2x - 5 = 0$ by Newton-Raphson, starting from $x_0 = 2$. Do two steps.
:::given $f(x) = x^3 - 2x - 5$, $f'(x) = 3x^2 - 2$
:::find $x_1$ and $x_2$
:::idea Slide down the tangent to the axis and start again there.
:::step $f(2) = 8 - 4 - 5 = -1$, $f'(2) = 12 - 2 = 10$, so $x_1 = 2 - \dfrac{-1}{10} = 2.1$.
$f(2.1) = 9.261 - 4.2 - 5 = 0.061$, $f'(2.1) = 13.23 - 2 = 11.23$, so $x_2 = 2.1 - \dfrac{0.061}{11.23} = 2.0946$.
:::answer $\ans{x_1 = 2.1,\ x_2 = 2.0946}$. The true root is $2.09455$, so two steps already give four decimals.
:::remember **x − f/f′.**
```

```example Worked example 2: the square-root formula
Find $\sqrt{10}$ by Newton-Raphson from $x_0 = 3$.
:::given $f(x) = x^2 - 10$, $f'(x) = 2x$
:::find the iteration formula and two steps
:::idea For a root it is the mean of guess and N/guess.
:::step $x_{n+1} = x_n - \dfrac{x_n^2 - 10}{2x_n} = \dfrac{2x_n^2 - x_n^2 + 10}{2x_n} = \dfrac12\left(x_n + \dfrac{10}{x_n}\right)$.
$x_1 = \tfrac12(3 + 3.3333) = 3.1667$. $x_2 = \tfrac12(3.1667 + 3.1579) = 3.16228$.
:::answer $\ans{x_{n+1} = \tfrac12\left(x_n + \tfrac{10}{x_n}\right),\ \sqrt{10} \approx 3.1623}$
:::remember **½(x + N/x).**
```

```example Worked example 3: the error after two steps
Solve $x^2 - 2 = 0$ from $x_0 = 1$. Find the absolute error after the second iteration.
:::given $x_{n+1} = \tfrac12\left(x_n + \tfrac{2}{x_n}\right)$, true root $\sqrt2 = 1.414214$
:::find $|x_2 - \sqrt2|$
:::idea The error is squared each time, so it dies fast.
:::step $x_1 = \tfrac12(1 + 2) = 1.5$. $x_2 = \tfrac12(1.5 + 1.3333) = 1.416667$.
Error $= 1.416667 - 1.414214 = 0.002453$.
:::answer $\ans{\approx 0.0025}$. After step 1 the error was $0.086$; after step 2 it is about $0.086^2/2.8$, which shows the squaring.
:::remember **Correct digits about double.**
```

```example Worked example 4: an engineering equation in degrees
A generator gives $P = 1.4\sin\delta + 0.15\sin 2\delta$ (per unit). Find $\delta$ for $P = 0.8$ with one Newton-Raphson step from $\delta_0 = 30^\circ$.
:::given $f(\delta) = 1.4\sin\delta + 0.15\sin 2\delta - 0.8$, $f'(\delta) = 1.4\cos\delta + 0.3\cos 2\delta$ (per radian)
:::find $\delta_1$ in degrees
:::idea The slope is per radian, so the step comes in radians.
:::step $f(30^\circ) = 0.7 + 0.1299 - 0.8 = 0.0299$. $f'(30^\circ) = 1.2124 + 0.15 = 1.3624$.
Correction $= -\dfrac{0.0299}{1.3624} = -0.02195$ **radian** $= -1.258^\circ$.
:::answer $\ans{\delta_1 \approx 28.74^\circ}$
:::remember **× 57.3 for degrees.**
```

```example Worked example 5: when Newton-Raphson breaks down
Try $f(x) = x^3 - 3x + 1$ from $x_0 = 1$.
:::given $f'(x) = 3x^2 - 3$
:::find $x_1$
:::idea A flat tangent never meets the axis.
:::step $f'(1) = 3 - 3 = 0$. The tangent at $x_0 = 1$ is flat, so it never meets the $x$-axis.
:::answer $\ans{x_1 \text{ cannot be found}}$. Pick another start, such as $x_0 = 0$ (giving $x_1 = \tfrac13$).
:::remember **f′ = 0 → take another start.**
```

```example Worked example 6: one secant step
Use the secant method on $x^3 - x - 1 = 0$ with $x_0 = 1$, $x_1 = 2$.
:::given $f(1) = -1$, $f(2) = 5$
:::find $x_2$
:::idea No derivative at hand: use the line through the last two points.
:::step $x_2 = 2 - 5 \cdot \dfrac{2 - 1}{5 - (-1)} = 2 - \dfrac56$.
:::answer $\ans{x_2 \approx 1.1667}$. The first secant step is the same as the first false-position step.
:::remember **Secant: slope from two points.**
```

```remember
- $x_{n+1} = x_n - f/f'$: the minus sign and the derivative in the bottom.
- Square root of $N$: average of $x_n$ and $N/x_n$.
- Fast (quadratic) near a simple root; needs $f'(x) \ne 0$ and a start that is close enough.
- Error at a step $= |x_n - \text{true root}|$. Find the true root first when it is easy (for $e^x - 1 = 0$ it is 0).
```

```watchout
- Work out $f'(x_n)$ with the new $x_n$ each time; do not reuse the old slope.
- With angles, the derivative is per **radian**. Change the correction to degrees only at the end.
- A flat tangent ($f'(x_n) = 0$) breaks the method, and a poor start can jump to another root or wander.
- $x_{n+1} = x_n - \dfrac{N}{x_n}$ is **not** the square-root formula: it forgets to divide by $2x_n$.
```

## Exercise 7B

1. Write the Newton-Raphson formula for $x^2 - 5 = 0$.
2. Write the Newton-Raphson formula for $x^3 - 20 = 0$.
3. Do one step for $x^3 - x - 1 = 0$ from $x_0 = 1.5$ (4 decimals).
4. Do one step for $x^2 - 3x + 1 = 0$ from $x_0 = 3$.
5. Find $\sqrt{17}$ by two steps from $x_0 = 4$ (5 decimals).
6. For $e^x - 2 = 0$ from $x_0 = 0$, find $x_1$.
7. For $\cos x - x = 0$ from $x_0 = 0$, find $x_1$.
8. For $f(x) = x^3 - 12x + 3$, which start makes the method break at once: $x_0 = 1$, $2$ or $3$?
9. One secant step for $x^2 - 3 = 0$ with $x_0 = 1$, $x_1 = 2$.

**Answers:** 1. $x_{n+1} = \tfrac12\left(x_n + \tfrac5{x_n}\right)$ 2. $x_{n+1} = \tfrac13\left(2x_n + \tfrac{20}{x_n^2}\right)$ 3. $1.5 - \tfrac{0.875}{5.75} = 1.3478$ 4. $3 - \tfrac{1}{3} = 2.6667$ 5. $x_1 = 4.125$, $x_2 = 4.12311$ 6. $1$ 7. $1$ 8. $x_0 = 2$ (there $f'(2) = 0$) 9. $\tfrac53 \approx 1.667$
