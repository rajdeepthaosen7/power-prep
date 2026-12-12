## Getting the start and the end without inverting

Often we only want to know where a signal **starts** ($t = 0^+$) or where it **ends up** ($t \to \infty$). Two theorems give these straight from $F(s)$, without any partial fractions.

```formula
$$\textbf{Initial value theorem:}\quad f(0^+) = \lim_{s\to\infty} sF(s)$$
$$\textbf{Final value theorem:}\quad f(\infty) = \lim_{s\to0} sF(s)$$
```

Where they come from: in the differentiation property $\mathcal L\{f'\} = sF(s) - f(0)$, let $s \to \infty$ (the integral dies, leaving the start value) or $s \to 0$ (the integral of $f'$ becomes $f(\infty) - f(0)$).

## The initial value theorem

```remember
- Works for any proper $F(s)$; the poles do **not** matter (the signal may even be unstable).
- Shortcut: if the denominator's degree is **two or more** above the numerator's, $f(0^+) = 0$. If it is **one** above, $f(0^+)$ = (leading coefficient of numerator) ÷ (leading coefficient of denominator).
```

```example Degree one apart
:::given
$X(s) = \dfrac{3s + 5}{s^2 + 10s + 21}$.
:::find
$x(0^+)$.
:::step $sX(s) = \dfrac{3s^2 + 5s}{s^2 + 10s + 21}$
divide top and bottom by $s^2$
:::step As $s \to \infty$
$\dfrac{3}{1} = 3$
:::answer
$x(0^+) = 3$.
```

```example Degree two apart
:::given
$F(s) = \dfrac{5}{s(s^2 + 3s + 2)}$.
:::find
$f(0^+)$.
:::step Numerator degree 0, denominator degree 3
$sF(s) = \dfrac{5}{s^2 + 3s + 2} \to 0$
:::answer
$f(0^+) = 0$.
```

```example A system with a right-half pole
:::given
$X(s) = \dfrac{s + 2}{s^2 + 2s - 2}$ (one root of the denominator is positive).
:::find
$x(0^+)$.
:::step $sX = \dfrac{s^2 + 2s}{s^2 + 2s - 2}$
$\to 1$
:::answer
$x(0^+) = 1$. The unstable pole does not matter for the initial value. (The value $X(0) = -1$ is **not** an initial value.)
```

## The final value theorem

```remember
The final value theorem is valid **only if $sF(s)$ has all its poles in the left half plane** (a single pole of $F(s)$ at the origin is fine, because the $s$ cancels it). Otherwise $f(t)$ has no final value:
- a pole on the $j\omega$ axis (other than one at the origin of $F$) → $f(t)$ keeps oscillating;
- a pole in the right half plane → $f(t)$ grows without limit (unbounded).
Always check the poles **first**.
```

```example A valid case
:::given
$Y(s) = \dfrac{10}{s(s^2 + s + 100\sqrt2)}$.
:::find
$y(\infty)$.
:::step Poles of $sY$: roots of $s^2 + s + 100\sqrt2$ — all coefficients positive (2nd order)
left half → valid
:::step $sY = \dfrac{10}{s^2 + s + 100\sqrt2}$ at $s = 0$
$\dfrac{10}{100\sqrt2}$
:::answer
$\dfrac{1}{10\sqrt2}$.
```

```example A sine has no final value
:::given
$F(s) = \dfrac{\omega}{s^2 + \omega^2}$.
:::find
$f(\infty)$.
:::step Poles at $\pm j\omega$: on the axis
theorem not valid
:::answer
No final value ($f = \sin\omega t$ keeps oscillating). Blindly using the formula gives 0 — wrong. Answer "none of the above".
```

```example An unbounded signal
:::given
$Y(s) = \dfrac{1}{s(s - 1)}$.
:::find
Final value.
:::step Pole at $s = +1$: right half
theorem not valid
:::step Actual signal: $\dfrac{1}{s(s-1)} = \dfrac{1}{s-1} - \dfrac1s$
$y = e^t - 1$
:::answer
Unbounded. (The formula would wrongly give −1.)
```

## How the exam asks it

```remember
- $f(0^+) = \lim_{s\to\infty}sF(s)$: always valid; degree gap ≥ 2 → 0; gap 1 → ratio of leading coefficients.
- $f(\infty) = \lim_{s\to0}sF(s)$: only if all poles of $sF(s)$ are in the left half.
- $j\omega$-axis poles → oscillates; RHP poles → unbounded.
```

```watchout
- Check stability before the final value theorem, never after.
- The initial value is a limit at $s \to \infty$, not the value at $s = 0$.
```

**Typical GATE-style question:** The final value of f(t) whose transform is F(s) = 10/(s(s + 5)) is (A) 10 (B) 0 (C) 2 (D) 5. Answer: (C)
