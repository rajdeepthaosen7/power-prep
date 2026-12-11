## How "big" is a signal?

A signal that lasts a short time (a pulse, a decaying transient) and a signal that goes on for ever (the mains voltage) need different measures of size. For the first we add up its **energy**; for the second we take its average **power**. The ideas come straight from circuits.

## Where the formulas come from

Let $x(t)$ be a voltage across a $1\ \Omega$ resistor. The power in the resistor at time $t$ is $\dfrac{x^2(t)}{1} = x^2(t)$ watt. Adding up power over all time gives energy; dividing energy by time gives average power. A $1\ \Omega$ load is used so that the size measure depends only on the signal, not on the load. (For a current signal, $i^2 \times 1\ \Omega$ gives the same.)

```definition
**Energy** of a signal (in joule for a 1 Ω load):
$$E = \int_{-\infty}^{\infty} |x(t)|^2\,dt \qquad\qquad E = \sum_{n=-\infty}^{\infty} |x[n]|^2 \ \text{(discrete)}$$

**Average power** (in watt for a 1 Ω load): the energy per second, averaged over a very long time:
$$P = \lim_{T \to \infty} \frac{1}{2T}\int_{-T}^{T} |x(t)|^2\,dt \qquad\qquad P = \lim_{N \to \infty} \frac{1}{2N + 1}\sum_{n=-N}^{N} |x[n]|^2$$

$|x|^2$ is the square of the size; for a real signal it is just $x^2$.
```

```definition
- **Energy signal:** finite, non-zero energy, $0 < E < \infty$. Then its power is **zero** (finite energy spread over infinite time). Examples: a pulse, $e^{-2t}u(t)$, $e^{-|n|}$.
- **Power signal:** finite, non-zero power, $0 < P < \infty$. Then its energy is **infinite**. Examples: $\cos t$, $u(t)$, every periodic signal (except zero).
- **Neither:** some signals have infinite energy **and** infinite power: $e^{t}u(t)$ (grows without limit), the ramp $r(t)$, $n\,u[n]$.

A signal cannot be both an energy and a power signal.
```

```remember
**Power of a periodic signal:** average over one period is enough:
$$\fx{P = \frac{1}{T_0}\int_{T_0} x^2(t)\,dt}$$
- $A\cos(\omega t + \phi)$: $P = A^2/2$ (whatever $\omega$ and $\phi$ are).
- A constant $A$ (DC): $P = A^2$.
- Square wave $\pm A$: $P = A^2$.
```

## Worked examples on energy

```example Worked example 1: energy of a decaying exponential
Find the energy of $x(t) = e^{-2t}u(t)$.
:::given $x(t) = e^{-2t}$ for $t > 0$, zero before
:::find $E$
:::step Square it. $\fx{E = \int x^2\,dt}$
$x^2(t) = (e^{-2t})^2 = e^{-4t}$ for $t > 0$
:::step Integrate from 0 to ∞.
$E = \int_0^{\infty} e^{-4t}\,dt = \left[\dfrac{e^{-4t}}{-4}\right]_0^{\infty}$
at ∞: $e^{-\infty} = 0$; at 0: $e^{0} = 1$
$E = 0 - \left(\dfrac{1}{-4}\right) = \dfrac14$
:::answer $\ans{E = \tfrac14\ \text{J}}$ (an energy signal, so $P = 0$)
**Remember the pattern:** $e^{-at}u(t)$ has $E = \dfrac{1}{2a}$ for $a > 0$. With $a = 2$: $1/4$. ✓
```

```example Worked example 2: energy of a rectangular pulse
A pulse has height $\given{3}$ V from $t = 0$ to $t = \given{2}$ s and is zero elsewhere. Find its energy.
:::given height 3, duration 2 s
:::find $E$
:::step Square of the height.
$x^2 = 3^2 = 9$
:::step Times the duration (area of a rectangle).
$E = 9 \times 2 = 18$
:::answer $\ans{E = 18\ \text{J}}$
**Rule:** a pulse of height $A$ and width $T$ has $E = A^2T$.
```

```example Worked example 3: energy of a trapezoid
Find the energy of $x(t) = r(t - 1) - r(t - 2) - r(t - 3) + r(t - 4)$ (rises from 0 to 1 between $t = 1$ and 2, stays 1 until 3, falls to 0 at 4).
:::given ramp up 1 s, flat 1 s at height 1, ramp down 1 s
:::find $E$
:::step Energy of the flat part (rectangle). $\fx{A^2T}$
$1^2 \times 1 = 1$
:::step Energy of the rising part: on it $x = \tau$ for $\tau$ from 0 to 1.
$\int_0^1 \tau^2\,d\tau = \left[\dfrac{\tau^3}{3}\right]_0^1 = \dfrac13$
:::step The falling part is a mirror image, so the same.
$\dfrac13$
:::step Add.
$E = 1 + \dfrac13 + \dfrac13 = \dfrac53$
:::answer $\ans{E = \tfrac53}$
**Useful fact:** a ramp from 0 to height $A$ over time $T$ has energy $A^2T/3$ (one third of the rectangle).
```

## How energy changes when the signal is shifted, scaled or reversed

```remember
For $y(t) = A\,x(at + b)$ with energy $E_x$ for $x$:
$$\fx{E_y = \frac{A^2}{|a|}\,E_x}$$
- the shift $b$ and a reversal (negative $a$) change nothing;
- squeezing by $a$ shortens the signal, so the energy falls by $|a|$;
- multiplying the values by $A$ multiplies the energy by $A^2$.
```

```example Worked example 4: energy of 2x(2t − 1)
A signal $x(t)$ has energy $E$. Find the energy of $y(t) = 2x(2t - 1)$.
:::given $A = 2$, $a = 2$, $b = -1$
:::find $E_y$ in terms of $E$
:::step Shift by $b$: no change.
energy still $E$
:::step Compress by $a = 2$: divide by 2.
$E/2$
:::step Multiply values by $A = 2$: multiply by $2^2 = 4$.
$4 \times E/2 = 2E$
:::answer $\ans{E_y = 2E}$, so $c = 2.0$ (GATE 2024 Q53)
**Check with a pulse:** take $x$ = 1 on $(0, 1)$, $E = 1$. Then $2x(2t - 1)$ = 2 on $(0.5, 1)$: energy $2^2 \times 0.5 = 2$. ✓
```

## Worked examples on power

```example Worked example 5: power of the unit step
Find the power of $u(t)$.
:::given $x(t) = 1$ for $t > 0$, $0$ for $t < 0$
:::find $P$
:::step Energy between $-T$ and $T$: only the part from 0 to $T$ counts.
$\int_{-T}^{T} u^2(t)\,dt = \int_0^{T} 1\,dt = T$
:::step Divide by the total time $2T$. $\fx{P = \lim \frac{1}{2T}\int_{-T}^{T}x^2}$
$P = \dfrac{T}{2T} = \dfrac12$
:::answer $\ans{P = \tfrac12\ \text{W}}$; $u(t)$ is a power signal (its energy is infinite).
The step is "on" for half of all time, so it has half the power of the constant 1.
```

The same idea gives a quick rule for one-sided sinusoids: $\sin(\omega_0 n)u[n]$ is on for half of all time, so its power is half of $\tfrac12$, that is $\tfrac14$: a **power** signal. Likewise $e^{-|n|}$ falls fast on both sides, so its energy is finite: an **energy** signal. And $n\,u[n]$ grows without limit: **neither**.

```example Worked example 6: comparing two sampled signals
$x_1(t) = |t|$ and $x_2(t) = 1 - |t|$ for $-1 \le t \le 1$ (zero outside) are sampled every $T_s = 0.25$ s. Which sampled signal has more energy?
:::given samples at $t = -1, -0.75, \dots, 0.75, 1$ (nine samples)
:::find $E_1 = \sum x_1^2[n]$ and $E_2 = \sum x_2^2[n]$
:::step Values of $x_1 = |t|$.
$1, 0.75, 0.5, 0.25, 0, 0.25, 0.5, 0.75, 1$
:::step Squares and sum. $\fx{E = \sum x^2[n]}$
$1 + 0.5625 + 0.25 + 0.0625 + 0 + 0.0625 + 0.25 + 0.5625 + 1$
$= 2 \times (1 + 0.5625 + 0.25 + 0.0625) = 2 \times 1.875 = 3.75$
:::step Values of $x_2 = 1 - |t|$.
$0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25, 0$
:::step Squares and sum.
$1 + 2 \times (0.5625 + 0.25 + 0.0625) = 1 + 2 \times 0.875 = 2.75$
:::answer $\ans{E_1 = 3.75 > E_2 = 2.75}$
The continuous signals have equal energy ($2/3$ each), but the samples do not: $x_1$ has two samples at the full height 1, $x_2$ only one.
```

## How the exam asks it

- $E = \int x^2\,dt$ (or $\sum x^2[n]$); $P$ = long-time average of $x^2$.
- Energy signal: $0 < E < \infty$, $P = 0$. Power signal: $0 < P < \infty$, $E = \infty$. Some are neither ($e^{t}u(t)$, $r(t)$, $n\,u[n]$).
- Periodic signals are power signals: $P = \frac{1}{T_0}\int_{T_0}x^2$; $A\cos(\cdot)$ gives $A^2/2$.
- $e^{-at}u(t)$: $E = 1/2a$. Pulse: $A^2T$. Ramp to $A$ over $T$: $A^2T/3$.
- Energy of $A\,x(at + b)$ is $A^2E/|a|$.

**Typical GATE-style question:** If x(t) has energy E, the energy of x(2t) is (A) 2E (B) E (C) E/2 (D) 4E. Answer: (C)
