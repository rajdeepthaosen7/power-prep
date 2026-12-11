## From series to transform

The Fourier series works for **periodic** signals, whose spectrum has lines only at $n\omega_0$. For a **non-periodic** signal (a single pulse), imagine the period growing to infinity: the lines get closer and closer and merge into a **continuous spectrum**. That continuous spectrum is the **Fourier transform**.

```formula
$$X(\omega) = \int_{-\infty}^{\infty}x(t)e^{-j\omega t}dt \qquad\text{(analysis)}$$
$$x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}X(\omega)e^{j\omega t}d\omega \qquad\text{(synthesis, inverse)}$$
```

$|X(\omega)|$ is the **magnitude spectrum** (how much of each frequency), $\angle X(\omega)$ the **phase spectrum**.

It exists (in the ordinary sense) when $x(t)$ is absolutely integrable. Signals like a step or a sinusoid need impulses in $X(\omega)$. The Fourier transform is the Laplace transform evaluated on the $j\omega$ axis ($s = j\omega$), when that axis lies in the ROC.

## Standard pairs

```formula
| $x(t)$ | $X(\omega)$ |
|---|---|
| $\delta(t)$ | 1 (flat: all frequencies equally) |
| 1 (constant) | $2\pi\delta(\omega)$ |
| $e^{-at}u(t)$, $a > 0$ | $\dfrac{1}{a + j\omega}$ |
| $e^{-a\vert t\vert }$ | $\dfrac{2a}{a^2 + \omega^2}$ |
| rectangular pulse, height 1, $\vert t\vert  < \tau/2$ | $\tau\,\dfrac{\sin(\omega\tau/2)}{\omega\tau/2}$ (sinc) |
| $\dfrac{\sin W t}{\pi t}$ | 1 for $\vert \omega\vert  < W$, 0 otherwise (ideal low-pass) |
| $\cos\omega_0t$ | $\pi[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)]$ |
| $e^{j\omega_0t}$ | $2\pi\delta(\omega - \omega_0)$ |
| $u(t)$ | $\pi\delta(\omega) + \dfrac{1}{j\omega}$ |
| $\text{sgn}(t)$ | $\dfrac{2}{j\omega}$ |
```

```example Rectangular pulse
:::given
$x(t) = 1$ for $|t| < 1$, 0 otherwise.
:::find
$X(\omega)$.
:::step $\int_{-1}^{1}e^{-j\omega t}dt$
$\left[\dfrac{e^{-j\omega t}}{-j\omega}\right]_{-1}^{1}$
:::step $\dfrac{e^{j\omega} - e^{-j\omega}}{j\omega}$
$\dfrac{2j\sin\omega}{j\omega}$
:::answer
$X(\omega) = \dfrac{2\sin\omega}{\omega}$. At $\omega = 0$ it equals 2 = area of the pulse.
```

![A rectangular pulse and its sinc-shaped spectrum](fig:ss4-sinc)

## Time width × bandwidth

```remember
- A **narrow pulse** has a **wide spectrum**, and a **wide pulse** a narrow spectrum. The product (duration × bandwidth) is roughly constant.
- In the limit: an impulse (zero width) has a flat spectrum of infinite width; a constant (infinite width) has a single line at $\omega = 0$.
```

```example Ideal low-pass spectrum
:::given
$X(\omega) = 1$ for $|\omega| < W_0$, 0 otherwise.
:::find
$x(t)$, and what happens as $W_0 \to \infty$.
:::step Inverse: $\dfrac{1}{2\pi}\int_{-W_0}^{W_0}e^{j\omega t}d\omega$
$\dfrac{\sin W_0t}{\pi t}$
:::step $x(0)$
$W_0/\pi$ (grows with $W_0$)
:::step As $W_0 \to \infty$ the spectrum → 1 everywhere
transform of $\delta(t)$
:::answer
$x(t) = \dfrac{\sin W_0t}{\pi t}$, which tends to an impulse as $W_0 \to \infty$.
```

## Duality

```formula
If $x(t) \leftrightarrow X(\omega)$, then $X(t) \leftrightarrow 2\pi x(-\omega)$.
```

So rect ↔ sinc and sinc ↔ rect. Applying the forward transform twice gives $2\pi x(-t)$: the original signal **time-reversed**. It equals $2\pi x(t)$ only for an **even** signal.

## How the exam asks it

```remember
- $X(\omega) = \int x(t)e^{-j\omega t}dt$; inverse has $\frac{1}{2\pi}$ and $e^{+j\omega t}$.
- $\delta \leftrightarrow 1$; $1 \leftrightarrow 2\pi\delta(\omega)$; rect ↔ sinc; $e^{-at}u(t) \leftrightarrow 1/(a + j\omega)$.
- Narrow in time ↔ wide in frequency.
- Duality: transform twice → $2\pi x(-t)$.
```

```watchout
- The $2\pi$ sits in the inverse transform (in this ω convention).
```

**Typical GATE-style question:** The Fourier transform of a rectangular pulse of height 1 and width τ is (A) τ sinc(fτ) (B) sinc(f) (C) 1/(jω) (D) δ(f). Answer: (A)
