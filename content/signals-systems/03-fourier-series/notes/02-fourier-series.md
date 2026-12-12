## The idea

Fourier's discovery: **any periodic signal** (of practical interest) can be built by adding sines and cosines of its fundamental frequency and its harmonics. The Fourier series tells us **how much** of each harmonic is present.

## Trigonometric Fourier series

```formula
$$x(t) = a_0 + \sum_{n=1}^{\infty}\left(a_n\cos n\omega_0t + b_n\sin n\omega_0t\right)$$
$$a_0 = \frac{1}{T_0}\int_{T_0}x(t)\,dt \quad(\text{average value / DC})$$
$$a_n = \frac{2}{T_0}\int_{T_0}x(t)\cos n\omega_0t\,dt, \qquad b_n = \frac{2}{T_0}\int_{T_0}x(t)\sin n\omega_0t\,dt$$
```

Why these integrals work: sines and cosines of different harmonics are **orthogonal** — the integral of their product over one period is zero. Multiplying $x(t)$ by $\cos n\omega_0t$ and integrating kills every term except the $n$th cosine.

The amplitude of the $n$th harmonic: $c_n = \sqrt{a_n^2 + b_n^2}$.

![A square wave built up from its odd harmonics](fig:ss3-square)

## Exponential (complex) Fourier series

```formula
$$x(t) = \sum_{n=-\infty}^{\infty}C_ne^{jn\omega_0t}, \qquad C_n = \frac{1}{T_0}\int_{T_0}x(t)e^{-jn\omega_0t}dt$$
$$C_0 = a_0, \qquad C_n = \frac{a_n - jb_n}{2}, \qquad |C_n| = \frac{c_n}{2}$$
For a real signal $C_{-n} = C_n^*$.
```

```example Square wave
:::given
$x(t) = +A$ for $0 < t < T_0/2$, $-A$ for $T_0/2 < t < T_0$.
:::find
Its Fourier series.
:::step Average over a period
$a_0 = 0$
:::step The wave is odd (about $t = 0$)
$a_n = 0$
:::step $b_n = \dfrac{2}{T_0}\left[\int_0^{T_0/2}A\sin n\omega_0t\,dt - \int_{T_0/2}^{T_0}A\sin n\omega_0t\,dt\right]$
$b_n = \dfrac{2A}{n\pi}(1 - \cos n\pi)$
:::step Odd $n$: $1 - (-1) = 2$; even $n$: 0
$b_n = \dfrac{4A}{n\pi}$ for odd $n$
:::answer
$x(t) = \dfrac{4A}{\pi}\left(\sin\omega_0t + \dfrac13\sin3\omega_0t + \dfrac15\sin5\omega_0t + \cdots\right)$. Harmonic $n$ is $1/n$ of the fundamental.
```

## When does the series exist and converge?

```definition
**Dirichlet conditions** (sufficient): over one period $x(t)$ is absolutely integrable, has a finite number of maxima and minima, and a finite number of finite discontinuities.
```

```remember
- Where $x(t)$ is continuous, the series converges to $x(t)$.
- At a **jump**, it converges to the **average** of the values on the two sides.
- Near a jump the partial sums overshoot by about 9 % of the jump, however many terms are taken: the **Gibbs phenomenon**.
- So for a square wave: the coefficients exist, and the reconstruction converges at **most** points (all except the jumps).
```

## Power: Parseval's theorem

```formula
$$P = \frac{1}{T_0}\int_{T_0}|x(t)|^2dt = a_0^2 + \frac12\sum_{n=1}^\infty(a_n^2 + b_n^2) = \sum_{n=-\infty}^{\infty}|C_n|^2$$
In words: total power = DC power + the power of each harmonic ($\text{peak}^2/2$ each).
```

```example RMS from harmonics
:::given
$x(t) = 3 + 4\sin\omega_0t$.
:::find
RMS value.
:::step Power $= 3^2 + 4^2/2$
$9 + 8 = 17$
:::step RMS $= \sqrt{17}$
$4.12$
:::answer
4.12.
```

## How the exam asks it

```remember
- $a_0$ = average; $a_n$, $b_n$ by multiplying with cos/sin and integrating.
- $C_n = (a_n - jb_n)/2$.
- Square wave: odd harmonics, $4A/n\pi$.
- Dirichlet conditions; at a jump → midpoint; Gibbs overshoot ≈ 9 %.
- Parseval: power = $a_0^2 + \frac12\sum(a_n^2 + b_n^2)$.
```

```watchout
- $a_0$ has $1/T_0$; $a_n$, $b_n$ have $2/T_0$.
```

**Typical GATE-style question:** The Fourier series of a square wave with zero average contains (A) all harmonics (B) only even harmonics (C) only odd harmonics (D) only the dc term. Answer: (C)
