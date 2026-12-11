## Periodic signals

```definition
A signal is **periodic** if it repeats itself exactly: $x(t + T) = x(t)$ for all $t$. The smallest such $T > 0$ is the **fundamental period** $T_0$.
- **Fundamental frequency:** $f_0 = 1/T_0$ (Hz), $\omega_0 = 2\pi/T_0$ (rad/s).
```

For a single sinusoid $A\sin(\omega t + \theta)$: $T_0 = 2\pi/\omega$. The phase $\theta$ and amplitude $A$ do not change the period.

```example Period of one sinusoid
:::given
$x(t) = 8\sin\left(0.8\pi t + \dfrac\pi4\right)$.
:::find
Period.
:::step $\omega = 0.8\pi$, so $T = 2\pi/\omega$
$T = 2\pi/(0.8\pi)$
:::step Divide
$2.5$ s
:::answer
2.5 s.
```

## Sum of sinusoids

A sum $x(t) = x_1(t) + x_2(t)$ is periodic **only if** the ratio of the two periods (or frequencies) is a **rational number** (a ratio of whole numbers). Then:

```formula
$$T_0 = \text{LCM}(T_1, T_2), \qquad \omega_0 = \text{HCF (GCD)}(\omega_1, \omega_2)$$
```

```example Fundamental of a sum
:::given
$v(t) = 30\sin100t + 10\cos300t + 6\sin(500t + \pi/4)$.
:::find
Fundamental frequency.
:::step Frequencies
100, 300, 500 rad/s
:::step GCD
$100$ rad/s
:::answer
$\omega_0 = 100$ rad/s; the terms are the 1st, 3rd and 5th harmonics.
```

```example Not periodic
:::given
$x(t) = \sin t + \cos\sqrt3t$.
:::find
Is it periodic?
:::step Frequency ratio $\sqrt3/1$
irrational
:::answer
Not periodic: no common period exists. ($\cos\sqrt3t + \cos3\sqrt3t$ **is** periodic: ratio 3.)
```

```remember
- $\sin(\pi t)$ and $\sin t$ together: ratio $\pi$ → not periodic.
- A periodic signal has **infinite energy** but **finite average power**: it is a power signal.
```

## Harmonics

```definition
A periodic signal with fundamental $\omega_0$ can contain only frequencies $n\omega_0$ ($n = 1, 2, 3, \dots$). The component at $n\omega_0$ is the **$n$th harmonic**. The constant part is the **DC component** (zeroth harmonic).
```

That is exactly what the Fourier series (next topic) shows: a periodic signal = DC + fundamental + harmonics.

## How the exam asks it

```remember
- $T_0 = 2\pi/\omega_0$.
- Sum is periodic only if the frequency ratio is rational; $\omega_0 = \text{GCD}$, $T_0 = \text{LCM}$.
- Periodic signals contain only harmonics of $\omega_0$.
```

```watchout
- Use the GCD of the frequencies, not the LCM.
```

**Typical GATE-style question:** The fundamental period of x(t) = sin(4πt) + cos(6πt) is (A) 1/2 (B) 1/3 (C) 1 (D) 1/6. Answer: (C)
