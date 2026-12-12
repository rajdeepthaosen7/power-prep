## Frequency response

For a stable LTI system with impulse response $h(t)$:

```definition
**Frequency response** $H(\omega) = \mathcal F\{h(t)\} = H(s)\big|_{s = j\omega}$.
For an input $A\cos(\omega t + \theta)$ the steady-state output is $A|H(\omega)|\cos(\omega t + \theta + \angle H(\omega))$.
```

So $|H(\omega)|$ scales each frequency and $\angle H(\omega)$ shifts it. And for any input: $Y(\omega) = H(\omega)X(\omega)$.

## Telling a filter's type from $H(s)$

Look at $|H|$ at $\omega = 0$ (put $s = 0$) and at $\omega \to \infty$ (keep the highest powers):

```formula
| $H(s)$ for second order, denominator $s^2 + bs + c$ | DC | High frequency | Type |
|---|---|---|---|
| numerator constant | finite | 0 | **low-pass** |
| numerator $s^2$ | 0 | finite | high-pass |
| numerator $s$ | 0 | 0 | band-pass |
| numerator $s^2 + \omega_0^2$ | finite | finite, zero at $\omega_0$ | **notch** (band-stop) |
| numerator = denominator with $s \to -s$ | 1 | 1 | all-pass |
```

```example Which filter?
:::given
$H(s) = \dfrac{a_1s^2 + b_1s + c_1}{a_2s^2 + b_2s + c_2}$ with $a_1 = b_1 = 0$, others positive.
:::find
Type.
:::step $H = \dfrac{c_1}{a_2s^2 + b_2s + c_2}$: check both ends
at $s = 0$: $c_1/c_2$; at $s \to \infty$: 0
:::answer
Low-pass.
```

```remember
A first-order $H(s) = \dfrac{K}{s + a}$ is low-pass; $\dfrac{Ks}{s + a}$ is high-pass. A pure $\dfrac1s$ is an integrator (also low-pass in shape).
```

## Distortionless transmission

A system passes a signal **without distortion** if the output is only a scaled and delayed copy: $y(t) = Kx(t - t_d)$.

```formula
$$H(\omega) = Ke^{-j\omega t_d} \quad\Rightarrow\quad |H(\omega)| = K\ \text{(constant)}, \quad \angle H(\omega) = -\omega t_d\ \text{(linear phase)}$$
**Group delay** $\tau_g = -\dfrac{d\angle H}{d\omega} = t_d$ (the same for all frequencies).
```

```remember
- Non-constant magnitude → **amplitude distortion**; non-linear phase → **phase (delay) distortion**.
- Linear phase means every frequency is delayed by the same time.
- A moving average over $T$ has linear phase $-\omega T/2$ (delay $T/2$), so it smooths without phase distortion.
```

## Ideal filters are not realisable

The ideal low-pass filter ($H = 1$ for $|\omega| < W$, 0 elsewhere) has impulse response $\dfrac{\sin Wt}{\pi t}$, which starts before $t = 0$: it is **non-causal**. Real filters (Butterworth, Chebyshev) only approximate it.

## How the exam asks it

```remember
- $H(\omega) = H(s)|_{s=j\omega}$; output amplitude × $|H|$, phase + $\angle H$.
- Filter type from DC and high-frequency gain.
- Distortionless: constant $|H|$, linear phase $-\omega t_d$.
- Ideal filters are non-causal.
```

```watchout
- A band-pass has gain zero at **both** ends; a notch has gain at both ends and zero in the middle.
```

**Typical GATE-style question:** For distortionless transmission, a system's phase response must be (A) zero (B) constant (C) a linear function of frequency (D) proportional to the square of frequency. Answer: (C)
