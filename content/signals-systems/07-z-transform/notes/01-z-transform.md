The z-transform does for sampled signals what Laplace does for continuous ones: it turns difference equations into algebra and convolution into multiplication. Think of z⁻¹ as "one sample of delay" and most of the subject falls into place.

## Definition

```formula
$$X(z) = \sum_{n=-\infty}^{\infty}x[n]z^{-n}$$
On the unit circle ($z = e^{j\omega}$) it becomes the DTFT. It plays the same role for discrete systems as the Laplace transform for continuous ones.
```

## Common pairs

```formula
| $x[n]$ | $X(z)$ | ROC |
|---|---|---|
| $\delta[n]$ | $1$ | all $z$ |
| $\delta[n - k]$ | $z^{-k}$ | $z \ne 0$ ($k > 0$) |
| $u[n]$ | $\dfrac{z}{z - 1}$ | $\vert z\vert  > 1$ |
| $a^nu[n]$ | $\dfrac{z}{z - a}$ | $\vert z\vert  > \vert a\vert $ |
| $-a^nu[-n - 1]$ | $\dfrac{z}{z - a}$ | $\vert z\vert  < \vert a\vert $ |
| $na^nu[n]$ | $\dfrac{az}{(z - a)^2}$ | $\vert z\vert  > \vert a\vert $ |
```

## Properties

```remember
- **Time shift:** $x[n - k] \leftrightarrow z^{-k}X(z)$ (delay by $k$).
- **Convolution:** $x * h \leftrightarrow X(z)H(z)$.
- **Scaling by $a^n$:** $a^nx[n] \leftrightarrow X(z/a)$.
- **Differentiation:** $nx[n] \leftrightarrow -z\dfrac{dX}{dz}$.
- **Initial value:** $x[0] = \lim_{z\to\infty}X(z)$ (causal).
- **Final value:** $x[\infty] = \lim_{z\to1}(z - 1)X(z)$ (if poles of $(z-1)X(z)$ are inside the unit circle).
```

```example Delay through a system
:::given
$X(z) = 1 + 2z^{-1} + z^{-2}$; system $h[n] = \delta[n - 4]$.
:::find
$y[3]$.
:::step Read $x$ from the powers of $z^{-1}$
$x = \{1, 2, 1\}$ at $n = 0, 1, 2$
:::step $H = z^{-4}$: delay by 4
$y = \{1, 2, 1\}$ at $n = 4, 5, 6$
:::answer
**$y[3] = 0$.**
```

## Inverse z-transform

Use **partial fractions of $X(z)/z$**, then match each term to $\dfrac{z}{z - a}$; or long division (power series) for a few samples.

```example Partial fractions
:::given
$X(z) = \dfrac{z}{(z - 1)(z - 0.5)}$, causal.
:::find
$x[n]$.
:::step $\dfrac{X(z)}{z} = \dfrac{1}{(z - 1)(z - 0.5)} = \dfrac{A}{z - 1} + \dfrac{B}{z - 0.5}$
$A = 2$, $B = -2$
:::step $X(z) = \dfrac{2z}{z - 1} - \dfrac{2z}{z - 0.5}$
two standard terms
:::step Inverse
$x[n] = 2[1 - (0.5)^n]u[n]$
:::answer
**$x[n] = 2(1 - 0.5^n)u[n]$** (rises to 2).
```

## Difference equations and transfer functions

```formula
$y[n] + a_1y[n-1] = b_0x[n]$ → $H(z) = \dfrac{Y(z)}{X(z)} = \dfrac{b_0}{1 + a_1z^{-1}} = \dfrac{b_0z}{z + a_1}$
Pole at $z = -a_1$: stable if $|a_1| < 1$.
```

## How the exam asks it

```remember
- $a^n u[n] \leftrightarrow \dfrac{z}{z - a}$, ROC $|z| > |a|$.
- Delay by k samples: multiply by $z^{-k}$.
- $\delta[n] \leftrightarrow 1$; $u[n] \leftrightarrow z/(z - 1)$.
- Final value: $\lim_{z \to 1}(z - 1)X(z)$.
```

**Typical GATE-style question:** The z-transform of x[n] = (0.5)^n u[n] is (A) z/(z − 0.5), |z| > 0.5 (B) z/(z − 0.5), |z| < 0.5 (C) 1/(z − 0.5) (D) z/(z + 0.5). Answer: (A)
