## Sorting signals into kinds

Before we do anything with a signal we ask a few yes/no questions about it. Is it the same on both sides of $t = 0$? Does it repeat? Does it start at $t = 0$? Each answer gives a "kind" of signal, and each kind has short-cuts that save work later (in Fourier series, in convolution, and in exam MCQs).

## Deterministic and random signals

```definition
A **deterministic** signal is known exactly at every time by a formula or a graph, such as $x(t) = 5\cos(100\pi t)$.

A **random** signal cannot be predicted exactly; we know only its averages. Examples: noise in an amplifier, the load on a feeder.

In this subject almost every signal is deterministic.
```

## Even and odd signals

```definition
A signal is **even** if it is the same at $-t$ as at $t$:
$$x(-t) = x(t) \quad \text{for every } t$$
Its graph is a mirror image about the vertical axis. Examples: $\cos t$, $t^2$, $|t|$, a constant.

A signal is **odd** if its value at $-t$ is the negative of its value at $t$:
$$x(-t) = -x(t) \quad \text{for every } t$$
Its graph turned through 180° about the origin is the same. Examples: $\sin t$, $t$, $t^3$.

For discrete signals the same: even if $x[-n] = x[n]$, odd if $x[-n] = -x[n]$.
```

**Small number check:** for $x(t) = t^2$: $x(3) = 9$ and $x(-3) = 9$, equal, so even. For $x(t) = t^3$: $x(2) = 8$ and $x(-2) = -8$, so odd.

```watchout
- An odd signal must be **zero at $t = 0$** (because $x(0) = -x(0)$ gives $x(0) = 0$). So $\sin t + 1$ is not odd.
- Most signals are **neither** even nor odd. The unit step $u(t)$ (1 for $t > 0$, 0 for $t < 0$) is neither: $u(2) = 1$ but $u(-2) = 0$.
```

### Every signal = even part + odd part

Any signal can be split into an even part and an odd part:

```formula
$$x_e(t) = \frac{x(t) + x(-t)}{2} \qquad x_o(t) = \frac{x(t) - x(-t)}{2} \qquad x(t) = x_e(t) + x_o(t)$$

Same for discrete signals with $n$ in place of $t$.
```

Why it works: add the two lines and the $x(-t)$ terms cancel, leaving $x(t)$. And $x_e(-t) = \frac{x(-t) + x(t)}{2} = x_e(t)$, so $x_e$ is even; similarly $x_o$ is odd.

```example Worked example 1: even and odd parts of the unit step
Find the even and odd parts of $u(t)$, which is 1 for $t > 0$ and 0 for $t < 0$.
:::given $x(t) = u(t)$
:::find $x_e(t)$ and $x_o(t)$
:::step Write $x(-t)$. For $t > 0$, $-t$ is negative, so $u(-t) = 0$; for $t < 0$, $u(-t) = 1$.
$t > 0$: $x(t) = 1$, $x(-t) = 0$
$t < 0$: $x(t) = 0$, $x(-t) = 1$
:::step Even part. $\fx{x_e = (x(t) + x(-t))/2}$
$t > 0$: $(1 + 0)/2 = 1/2$
$t < 0$: $(0 + 1)/2 = 1/2$
:::step Odd part. $\fx{x_o = (x(t) - x(-t))/2}$
$t > 0$: $(1 - 0)/2 = +1/2$
$t < 0$: $(0 - 1)/2 = -1/2$
:::answer $\ans{x_e(t) = \tfrac12}$ for all $t$, and $\ans{x_o(t) = \tfrac12\,\text{sgn}(t)}$ (+½ for $t > 0$, −½ for $t < 0$).
**Check:** $x_e + x_o = \tfrac12 + \tfrac12 = 1$ for $t > 0$ and $\tfrac12 - \tfrac12 = 0$ for $t < 0$, which is $u(t)$ again.
```

![Splitting the unit step u(t) into its even part (a constant 1/2) and its odd part (1/2 sgn t)](fig:sg1-even-odd-step)

```remember
**Products and integrals of even and odd signals** (like multiplying + and − numbers):
- even × even = even; odd × odd = even; even × odd = odd.
- The area of an **odd** signal over a symmetric range is zero: $\int_{-a}^{a} x_o(t)\,dt = 0$.
- The area of an **even** signal over a symmetric range is twice the area of one side: $\int_{-a}^{a} x_e(t)\,dt = 2\int_{0}^{a} x_e(t)\,dt$.

**Example:** $\int_{-1}^{1} t^3\,dt = 0$ without working, because $t^3$ is odd.
```

## Periodic signals

```definition
A CT signal is **periodic** if it repeats itself after a fixed time $T$:
$$x(t + T) = x(t) \quad \text{for every } t$$
The **smallest** such positive $T$ is the **fundamental period** $T_0$ (in seconds).

**Fundamental frequency:** $f_0 = 1/T_0$ (hertz) or $\omega_0 = 2\pi/T_0$ (radian per second).

A signal that never repeats is **aperiodic** (non-periodic). Example: $e^{-t}u(t)$.
```

```formula
**Periods to remember**
- $\cos(\omega t)$, $\sin(\omega t)$, $\cos(\omega t + \phi)$: $\fx{T_0 = 2\pi/\omega}$.
- The complex exponential $e^{j\omega_0 t} = \cos\omega_0 t + j\sin\omega_0 t$: $T_0 = 2\pi/\omega_0$ (both parts repeat together).
- $\cos^2(\omega t) = \tfrac12 + \tfrac12\cos(2\omega t)$: period $\pi/\omega$ (half of $2\pi/\omega$).
- $|\sin(\omega t)|$ (full-wave rectified): period $\pi/\omega$.
- A constant is periodic with every $T$; it has no fundamental period.
```

**Small number check:** $\cos(100\pi t)$ has $\omega = 100\pi$, so $T_0 = 2\pi/100\pi = 0.02$ s, that is 50 Hz.

### Sum of two periodic signals

If $x_1$ has period $T_1$ and $x_2$ has period $T_2$, the sum $x_1 + x_2$ repeats only when **both** have finished a whole number of cycles. So we need whole numbers $m$ and $k$ with $m T_1 = k T_2 = T_0$.

```remember
- $x_1 + x_2$ is periodic **only if** $T_1/T_2$ is a **rational number** (a ratio of two whole numbers, such as 3/2).
- Then $T_0$ = the **LCM** (least common multiple) of $T_1$ and $T_2$.
- The same holds for $\omega$'s: periodic only if $\omega_1/\omega_2$ is rational; then $\omega_0$ = the **HCF** (highest common factor) of $\omega_1$ and $\omega_2$, and $T_0 = 2\pi/\omega_0$.
```

```example Worked example 2: period of a sum of cosines
Is $x(t) = \cos 2t + \cos 3t + \cos 5t$ periodic? If so, find its fundamental period.
:::given $\omega_1 = 2$, $\omega_2 = 3$, $\omega_3 = 5$ rad/s
:::find whether periodic, and $T_0$
:::step Check the ratios.
$\omega_1/\omega_2 = 2/3$, rational
$\omega_1/\omega_3 = 2/5$, rational
So the sum is periodic.
:::step HCF of 2, 3 and 5. $\fx{\omega_0 = \text{HCF}}$
the only whole number that divides 2, 3 and 5 is 1
$\omega_0 = 1$ rad/s
:::step Fundamental period. $\fx{T_0 = 2\pi/\omega_0}$
$T_0 = 2\pi/1 = 2\pi$ s
:::answer $\ans{\text{periodic},\ T_0 = 2\pi\ \text{s}}$
**Check with periods:** $T_1 = \pi$, $T_2 = 2\pi/3$, $T_3 = 2\pi/5$. In $2\pi$ seconds they complete 2, 3 and 5 whole cycles. ✓
```

```example Worked example 3: a sum that never repeats
Is $x(t) = \cos t + \cos(\sqrt{2}\,t)$ periodic?
:::given $\omega_1 = 1$, $\omega_2 = \sqrt{2}$
:::find whether periodic
:::step Ratio of the frequencies.
$\omega_2/\omega_1 = \sqrt{2} = 1.41421...$
$\sqrt{2}$ cannot be written as a ratio of two whole numbers (it is irrational)
:::answer $\ans{\text{not periodic}}$
The two cosines never come back into step at the same time.
```

```watchout
A **product** of sinusoids: first turn it into a sum. $\cos 2t \cos 4t = \tfrac12[\cos 2t + \cos 6t]$, which has $\omega_0 = \text{HCF}(2, 6) = 2$ and $T_0 = \pi$.
```

### Periodic discrete signals

```definition
A DT signal is periodic if $x[n + N] = x[n]$ for every $n$, where $N$ is a **positive whole number**. The smallest such $N$ is the fundamental period $N_0$ (in samples).
```

This "whole number" condition makes discrete sinusoids different from continuous ones.

```remember
$\cos(\Omega_0 n)$ ($\Omega_0$ in radian per sample) is periodic **only if** $\dfrac{\Omega_0}{2\pi}$ is rational, say $\dfrac{\Omega_0}{2\pi} = \dfrac{m}{N}$ in lowest terms. Then $\fx{N_0 = N}$.

So $\cos(n)$ (here $\Omega_0 = 1$) is **not** periodic, although $\cos t$ is!
```

```example Worked example 4: period of a discrete cosine
Find the fundamental period of $x[n] = \cos\left(\dfrac{3\pi n}{8}\right)$.
:::given $\Omega_0 = \given{3\pi/8}$ rad per sample
:::find $N_0$
:::step Divide by $2\pi$. $\fx{\Omega_0/2\pi}$
$\dfrac{3\pi/8}{2\pi} = \dfrac{3}{8 \times 2} = \dfrac{3}{16}$
:::step Lowest terms: 3 and 16 have no common factor, so $m = 3$, $N = 16$.
$N_0 = 16$
:::answer $\ans{N_0 = 16\ \text{samples}}$
**Check:** after 16 samples the angle grows by $16 \times 3\pi/8 = 6\pi$, which is 3 whole turns. ✓
```

**Sampling a periodic CT signal.** If $x(t)$ has period $T$ and we sample it every $T_s$, then $x[n] = x(nT_s)$ repeats after $N$ samples only if $N T_s$ is a whole number of periods, $N T_s = kT$. That needs $T/T_s$ to be **rational** (GATE 2026 asked exactly this).

## Causal, anti-causal and non-causal signals

```definition
- **Causal** signal: zero for all negative time, $x(t) = 0$ for $t < 0$. It "starts" at or after $t = 0$. Example: $e^{-2t}u(t)$.
- **Anti-causal** signal: zero for all positive time, $x(t) = 0$ for $t > 0$. Example: $e^{3t}u(-t)$.
- **Non-causal** signal: has non-zero values on both sides of $t = 0$. Example: $\cos t$, $e^{-|t|}$.

(Do not confuse with a **causal system**, Topic 7.)
```

## How the exam asks it

- Even: $x(-t) = x(t)$; odd: $x(-t) = -x(t)$ (and $x(0) = 0$). Every signal = $x_e + x_o$ with $x_e = \frac{x(t) + x(-t)}{2}$, $x_o = \frac{x(t) - x(-t)}{2}$.
- Periodic: $x(t + T) = x(t)$; $\cos\omega t$ has $T_0 = 2\pi/\omega$; $e^{j\omega_0 t}$ has $2\pi/\omega_0$.
- Sum of periodic signals is periodic only if the ratio of periods is rational; $T_0$ = LCM of periods ($\omega_0$ = HCF of frequencies).
- $\cos\Omega_0 n$ is periodic only if $\Omega_0/2\pi$ is rational; $N_0$ = denominator in lowest terms.
- Causal signal: zero before $t = 0$.

**Typical GATE-style question:** The signal x(t) = cos 2t + sin 3t is (A) not periodic (B) periodic with period π (C) periodic with period 2π (D) periodic with period 6π. Answer: (C), because the LCM of π and 2π/3 is 2π.
