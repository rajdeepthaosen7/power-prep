Push a swing gently, once every few seconds, and it swings back and forth at exactly your rhythm. Push at a different rhythm and the swing still follows your rhythm, only it swings higher or lower, and it lags a little behind your hand.

A linear system does the same with a sine wave. Feed in a sine and, after the start-up dies away, out comes a sine of **the same frequency**. Only two things change: its **size** and its **timing (phase)**. Frequency response is simply a record of those two changes at every frequency. It is how engineers test real plants: you can't always find the transfer function, but you can always feed in sines and measure.

## What is frequency response?

```definition
**Frequency response:** the steady-state output of a stable system when the input is a sinusoid, as the frequency is varied. For an input $A\sin\omega t$, the steady-state output is
$$A\,|G(j\omega)|\,\sin\big(\omega t + \angle G(j\omega)\big)$$
Get $G(j\omega)$ by putting $s = j\omega$ in the transfer function.
```

Only the **amplitude** and **phase** change; the frequency stays the same.

```example Output of a first-order system
:::given
$\dfrac{C(s)}{R(s)} = \dfrac{1}{1 + s}$, input $r(t) = \sin t$.
:::find
Steady-state output.
:::step Put $s = j1$
$T(j1) = \dfrac{1}{1 + j}$
:::step Magnitude
$\dfrac{1}{\sqrt2} = 0.707$
:::step Phase
$-\tan^{-1}1 = -45^\circ$
:::answer
**$c(t) = 0.707\sin(t - 45^\circ)$.**
```

![The output is the same sine, made smaller and shifted later](fig:ct5-sine)

## Zeros on the jω axis block a frequency

```example Notch at 3 rad/s
:::given
$G(s) = \dfrac{(s^2 + 9)(s + 2)}{(s + 1)(s + 3)(s + 4)}$, input $\sin\omega t$.
:::find
Frequency at which the steady-state output is zero.
:::step At $s = j\omega$: $s^2 + 9$
$9 - \omega^2$
:::step Zero when
$\omega = 3$ rad/s
:::answer
**3 rad/s** — the zeros $\pm j3$ sit on the $j\omega$ axis.
```

## Frequency-domain specifications

```definition
- **Resonant peak $M_r$:** the maximum value of $|T(j\omega)|$ (closed loop).
- **Resonant frequency $\omega_r$:** where the peak occurs.
- **Bandwidth $\omega_b$:** the frequency where $|T|$ falls to $0.707$ (−3 dB) of its low-frequency value.
```

```formula
For a standard second-order system $\dfrac{\omega_n^2}{s^2 + 2\zeta\omega_ns + \omega_n^2}$:
$$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}, \qquad \omega_r = \omega_n\sqrt{1 - 2\zeta^2}\quad(\zeta < 0.707)$$
$$\omega_b = \omega_n\sqrt{1 - 2\zeta^2 + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$$
- For $\zeta \ge 0.707$: no resonant peak.
- At $\omega = \omega_n$: $|T| = \dfrac{1}{2\zeta}$, phase $= -90^\circ$.
```

```remember
- Larger **bandwidth** → faster response (smaller rise time), but more noise.
- Larger **$M_r$** → smaller $\zeta$ → more overshoot.
- First-order $\dfrac{1}{1 + sT}$: bandwidth $= 1/T$.
```

```example Resonant peak
:::given
$\zeta = 0.4$, $\omega_n = 10$ rad/s.
:::find
$M_r$ and $\omega_r$.
:::step $\sqrt{1 - 0.16}$
$0.9165$
:::step $M_r = 1/(2\times0.4\times0.9165)$
$1.364$
:::step $\omega_r = 10\sqrt{1 - 2\times0.16}$
$10\sqrt{0.68} = 8.25$ rad/s
:::answer
**$M_r = 1.36$ (2.7 dB) at $\omega_r = 8.25$ rad/s.**
```

## Minimum-phase and all-pass systems

```definition
- **Minimum-phase:** all poles and zeros in the left half-plane. For a given magnitude plot it has the least phase lag, and the phase can be found from the magnitude.
- **Non-minimum phase:** at least one zero (or pole) in the right half-plane.
- **All-pass:** $\dfrac{1 - s/a}{1 + s/a}$: magnitude **1 at all frequencies**, phase $= -2\tan^{-1}(\omega/a)$, going from $0$ to $-180^\circ$.
- **Time delay** $e^{-sT}$: magnitude 1, phase $= -\omega T$ radians (grows without limit).
```

## How the exam asks it

```remember
- Put $s = j\omega$: output amplitude $= A|G(j\omega)|$, phase shift $= \angle G(j\omega)$; frequency unchanged.
- Zeros at $\pm j\omega_0$ block that frequency completely.
- $M_r = 1/(2\zeta\sqrt{1-\zeta^2})$ for $\zeta < 0.707$; bandwidth rises as $\omega_n$ rises.
```

**Typical GATE-style question:** For $G(s) = 1/(s+1)$ and input $\sin t$, the steady-state output is (A) $\sin t$ (B) $0.707\sin(t - 45^\circ)$ (C) $0.5\sin(t - 90^\circ)$ (D) $0.707\sin(t + 45^\circ)$. Answer: (B).
