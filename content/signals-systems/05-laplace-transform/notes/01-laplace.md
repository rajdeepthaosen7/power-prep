## What the Laplace transform does

The Laplace transform turns a function of time $f(t)$ into a function of a complex variable $s$:

```formula
$$F(s) = \mathcal{L}\{f(t)\} = \int_{0^-}^{\infty} f(t)\,e^{-st}\,dt \qquad (s = \sigma + j\omega)$$
```

Why we use it: **differentiation becomes multiplication by $s$** and **convolution becomes multiplication**, so differential equations become algebra.

## Pairs to know by heart

```formula
| $f(t)$ (for $t \ge 0$) | $F(s)$ |
|---|---|
| $\delta(t)$ | 1 |
| $u(t)$ | $1/s$ |
| $t\,u(t)$ | $1/s^2$ |
| $t^n$ | $n!/s^{n+1}$ |
| $e^{-at}$ | $1/(s+a)$ |
| $t\,e^{-at}$ | $1/(s+a)^2$ |
| $\sin\omega t$ | $\omega/(s^2+\omega^2)$ |
| $\cos\omega t$ | $s/(s^2+\omega^2)$ |
| $e^{-at}\sin\omega t$ | $\omega/((s+a)^2+\omega^2)$ |
| $e^{-at}\cos\omega t$ | $(s+a)/((s+a)^2+\omega^2)$ |
```

## Properties

```formula
| Property | Time | $s$-domain |
|---|---|---|
| Time shift | $f(t-a)\,u(t-a)$ | $e^{-as}F(s)$ |
| Shift in $s$ | $e^{-at}f(t)$ | $F(s+a)$ (so $e^{+2t}$ gives $F(s-2)$) |
| Differentiation | $f'(t)$ | $sF(s) - f(0^-)$ |
| Integration | $\int_0^t f\,d\tau$ | $F(s)/s$ |
| Multiply by $t$ | $t\,f(t)$ | $-\dfrac{dF}{ds}$ |
| Convolution | $f*g$ | $F(s)G(s)$ |
```

```example Multiply by t
:::given
$\mathcal{L}\{f\} = \dfrac{1}{s^2+s+1}$.
:::find
$\mathcal{L}\{t\,f(t)\}$.
:::step Rule
$\mathcal{L}\{tf\} = -\dfrac{dF}{ds}$
:::step Derivative of $(s^2+s+1)^{-1}$
$-\dfrac{2s+1}{(s^2+s+1)^2}$
:::step Put the minus sign in front
$-\left(-\dfrac{2s+1}{(s^2+s+1)^2}\right) = \dfrac{2s+1}{(s^2+s+1)^2}$
:::answer
$\dfrac{2s+1}{(s^2+s+1)^2}$
```

```example Differentiation rule
:::given
$\mathcal{L}\{2\sqrt{t/\pi}\} = s^{-3/2}$.
:::find
$\mathcal{L}\{1/\sqrt{\pi t}\}$.
:::step Notice the second is the derivative of the first
$\dfrac{d}{dt}\left(2\sqrt{t/\pi}\right) = \dfrac{1}{\sqrt{\pi t}}$
:::step Use $sF(s) - f(0)$ with $f(0) = 0$
$s\cdot s^{-3/2}$
:::answer
$s^{-1/2}$
```

## Inverse transform by partial fractions

Split $F(s)$ into simple pieces, then read each piece from the table.

```example Repeated pole
:::given
$H(s) = \dfrac{s+3}{s^2+2s+1}$
:::find
$h(t)$.
:::step Factor the denominator
$s^2+2s+1 = (s+1)^2$
:::step Write $s+3$ as $(s+1) + 2$
$\dfrac{(s+1)+2}{(s+1)^2} = \dfrac{1}{s+1} + \dfrac{2}{(s+1)^2}$
:::step Read from the table
$e^{-t} + 2te^{-t}$
:::answer
$h(t) = (2t+1)e^{-t}$. Check: $h(0) = 1$ = ratio of leading terms of $sH(s)$ as $s\to\infty$ ✓.
```

## Initial and final value theorems

```formula
$$f(0^+) = \lim_{s\to\infty} sF(s) \qquad\qquad f(\infty) = \lim_{s\to0} sF(s)$$
```

```remember
- **Initial value**: always usable (for a proper $F(s)$). If the denominator is two or more degrees higher than the numerator, $f(0^+) = 0$; if one degree higher, $f(0^+)$ = ratio of leading coefficients.
- **Final value**: usable **only if all poles of $sF(s)$ are in the left half plane**. A pole on the $j\omega$ axis (like $\sin\omega t$) → the signal keeps oscillating, no final value. A pole in the right half (like $1/(s-1)$) → the signal grows, unbounded.
- Quick final value of a step response: $T(0)$ (the DC gain).
```

```watchout
- $\dfrac{\omega}{s^2+\omega^2}$: blindly using $sF(s)\to0$ gives "0", but $\sin\omega t$ has **no** final value.
- $\dfrac{1}{s(s-1)}$: the formula gives −1, but $f(t) = e^t - 1$ is **unbounded**.
- $e^{2t}\sin5t$ is a **growing** signal: shift to $s - 2$, not $s + 2$.
- $e^{-s}$ alone is a delayed **impulse**; a delayed **step** is $e^{-s}/s$.
```
