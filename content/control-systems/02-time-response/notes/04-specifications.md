## Describing a step response with numbers

To say how good an underdamped response is, we use a few standard numbers read off the unit step response:

```definition
- **Delay time** $t_d$: time to reach 50 % of the final value.
- **Rise time** $t_r$: time to rise from 0 to 100 % (underdamped systems) or 10 % to 90 % (overdamped).
- **Peak time** $t_p$: time to reach the first (highest) peak.
- **Peak overshoot** $M_p$: how far the first peak goes above the final value, as a fraction or % of the final value.
- **Settling time** $t_s$: time after which the response stays within a band (2 % or 5 %) of the final value.
```

![Peak time, peak overshoot and settling time on one step response](fig:ct2-second)

## The formulas and where they come from

Start from the underdamped response of topic 3:
$$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \theta)$$

**Peak time.** The peaks are where $dc/dt = 0$, which happens when $\sin\omega_dt = 0$: $\omega_dt = \pi, 2\pi, \dots$. The first peak is at $\omega_dt = \pi$.

**Overshoot.** Put $t_p = \pi/\omega_d$ into $c(t)$. The sine term becomes $\sin(\pi + \theta) = -\sin\theta = -\sqrt{1-\zeta^2}$, which cancels the $\sqrt{1-\zeta^2}$ below. What is left is $c(t_p) = 1 + e^{-\zeta\omega_n\pi/\omega_d}$.

**Settling time.** The envelope $e^{-\zeta\omega_nt}$ falls to 2 % when $\zeta\omega_nt \approx 4$ (since $e^{-4} \approx 0.018$), and to 5 % when $\zeta\omega_nt \approx 3$.

```formula
| Quantity | Formula |
|---|---|
| Damped frequency | $\omega_d = \omega_n\sqrt{1-\zeta^2}$ |
| Rise time (0–100 %) | $t_r = \dfrac{\pi - \theta}{\omega_d}$, $\theta = \cos^{-1}\zeta$ (rad) |
| Peak time | $t_p = \dfrac{\pi}{\omega_d}$ |
| Peak overshoot | $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ |
| Settling time, 2 % | $t_s = \dfrac{4}{\zeta\omega_n}$ |
| Settling time, 5 % | $t_s = \dfrac{3}{\zeta\omega_n}$ |
```

```remember
- **Overshoot depends only on $\zeta$.** Values to remember: $\zeta = 0.4$ → 25.4 %; 0.5 → 16.3 %; 0.6 → 9.5 %; 0.707 → 4.3 %; 0.8 → 1.5 %.
- **Settling time depends only on $\zeta\omega_n$** (the real part of the poles).
- **Peak time depends only on $\omega_d$** (the imaginary part of the poles).
- More damping → less overshoot but a slower rise. $\zeta \approx 0.4$–0.8 is the usual design range; $\zeta = 0.707$ is a common choice.
```

```example All specs for one system
:::given
$\dfrac{121}{s^2 + 13.2s + 121}$ ($\omega_n = 11$, $\zeta = 0.6$ from topic 3).
:::find
$\omega_d$, $t_p$, $M_p$, $t_s$ (2 %).
:::step $\sqrt{1 - 0.36} = \sqrt{0.64}$
$0.8$
:::step $\omega_d = 11\times0.8$
$8.8$ rad/s
:::step $t_p = \pi/8.8$
$0.357$ s
:::step Overshoot exponent: $\pi\times0.6/0.8$
$2.356$
:::step $M_p = e^{-2.356}$
$0.095$ (9.5 %)
:::step $\zeta\omega_n = 6.6$; $t_s = 4/6.6$
$0.61$ s
:::answer
$\omega_d = 8.8$ rad/s, $t_p = 0.36$ s, $M_p = 9.5\%$, $t_s \approx 0.6$ s.
```

## Using the pole angle

From topic 3: a pole at angle $\theta$ from the negative real axis has $\zeta = \cos\theta$ and real part $\zeta\omega_n = \omega_n\cos\theta$.

```example Compare settling times
:::given
System 1: $\omega_n = 3$ rad/s, $\theta = 60^\circ$. System 2: $\omega_n = 1$ rad/s, $\theta = 70^\circ$.
:::find
Which settles slower?
:::step Real part, system 1: $3\cos60^\circ$
$3\times0.5 = 1.5$
:::step Real part, system 2: $1\times\cos70^\circ$
$\approx 0.34$
:::step $t_s = 4/(\zeta\omega_n)$
$t_{s1} = 4/1.5 = 2.7$ s; $t_{s2} = 4/0.34 = 11.7$ s
:::answer
System 2 has the longer settling time: its poles are closer to the $j\omega$ axis.
```

## Designing from a specification

```example ζ from overshoot
:::given
A design needs overshoot about 16 % and 2 % settling time 2 s.
:::find
$\zeta$ and $\omega_n$.
:::step 16.3 % ↔ known value
$\zeta = 0.5$
:::step $t_s = 4/(\zeta\omega_n) = 2$
$\zeta\omega_n = 2$
:::step $\omega_n = 2/0.5$
$4$ rad/s
:::answer
$\zeta = 0.5$, $\omega_n = 4$ rad/s → $T(s) = \dfrac{16}{s^2 + 4s + 16}$.
```

## How the exam asks it

```remember
- $t_p = \pi/\omega_d$; $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$; $t_s = 4/(\zeta\omega_n)$ (2 %), $3/(\zeta\omega_n)$ (5 %).
- Overshoot ↔ $\zeta$ (pole angle); settling ↔ real part; peak time ↔ imaginary part.
- $\zeta = 0.5$ → 16.3 %, 0.6 → 9.5 %, 0.707 → 4.3 %.
```

```watchout
- Use $\omega_d$ (not $\omega_n$) in $t_p$.
- In $t_s$ use $\zeta\omega_n$, the real part, not $\omega_n$ alone.
```

**Typical GATE-style question:** A unit-step response has 16.3 % peak overshoot. The damping ratio is about (A) 0.3 (B) 0.5 (C) 0.6 (D) 0.707. Answer: (B).
