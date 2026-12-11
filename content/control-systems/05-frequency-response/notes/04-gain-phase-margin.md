Knowing a system is stable is not enough. A bridge that stands but sways in every breeze is not a good bridge. Gain margin and phase margin say **how much room is left** before the loop becomes unstable.

Gain margin: how many times you could turn up the gain before trouble. Phase margin: how much extra delay (phase lag) the loop could take before trouble. Both are read where the plot comes closest to −1.

## Relative stability

The Nyquist criterion says whether the closed loop is stable. **Gain margin** and **phase margin** say **how far** it is from instability (how close the plot comes to −1).

```definition
- **Phase crossover frequency $\omega_{pc}$:** where $\angle G(j\omega)H(j\omega) = -180^\circ$.
- **Gain crossover frequency $\omega_{gc}$:** where $|G(j\omega)H(j\omega)| = 1$ (0 dB).
- **Gain margin (GM):** how much the gain can be multiplied before the system becomes unstable:
$$GM = \frac{1}{|GH(j\omega_{pc})|}, \qquad GM_{dB} = -20\log|GH(j\omega_{pc})|$$
- **Phase margin (PM):** how much extra phase lag can be added at $\omega_{gc}$ before instability:
$$PM = 180^\circ + \angle GH(j\omega_{gc})$$
```

```remember
For a minimum-phase system:
- **GM > 0 dB and PM > 0°** → stable closed loop.
- GM = 0 dB, PM = 0° → marginally stable (the plot passes through −1).
- Either negative → unstable.
- Good design: GM about 6–10 dB, PM about 30–60°.
- If $\omega_{gc} < \omega_{pc}$ → stable; if $\omega_{gc} > \omega_{pc}$ → unstable.
```

```example Margins from a table
:::given
Magnitude $1.3, 1.2, 1.0, 0.8, 0.5, 0.3$ at phase $-130^\circ, -140^\circ, -150^\circ, -160^\circ, -180^\circ, -200^\circ$ respectively.
:::find
GM and PM.
:::step At $-180^\circ$, $|G| = 0.5$: $GM = 20\log(1/0.5)$
$6$ dB
:::step At $|G| = 1$, phase $-150^\circ$: $PM = 180 - 150$
$30^\circ$
:::answer
**GM = 6 dB, PM = 30°** — stable.
```

## Reading the margins on a Bode plot

- **GM:** go to the frequency where the phase curve crosses −180°; GM is how far the magnitude curve is **below** 0 dB there.
- **PM:** go to the frequency where the magnitude curve crosses 0 dB; PM is how far the phase curve is **above** −180° there.

![Reading GM at the phase crossover and PM at the gain crossover](fig:ct5-margins)

## Special cases

```formula
- A **second-order** system $\dfrac{K}{s(s + a)}$: phase never reaches −180° → $GM = \infty$.
- Phase margin and damping (2nd order, approx.): $\zeta \approx \dfrac{PM^\circ}{100}$ for $PM < 70^\circ$.
- A **time delay** $e^{-sT}$ adds phase $-\omega T$ (radians) but no magnitude, so it **reduces PM** directly.
```

```example K for a 30° phase margin with delay
:::given
$G(s) = \dfrac{Ke^{-s}}{s}$, unity feedback.
:::find
$K$ for $PM = 30^\circ$.
:::step $|G| = K/\omega = 1$
$\omega_{gc} = K$
:::step Phase at $\omega_{gc}$: $-\dfrac{\pi}{2} - K$ (radians)
$PM = \pi - \dfrac{\pi}{2} - K$
:::step Set $PM = \dfrac{\pi}{6}$
$K = \dfrac{\pi}{2} - \dfrac{\pi}{6} = \dfrac{\pi}{3}$
:::answer
**K = 1.05.**
```

```example Open-loop stable plot crossing beyond −1
:::given
An open-loop stable system whose polar plot crosses the negative real axis at −1.42.
:::find
Closed-loop stability.
:::step GM $= 1/1.42$
$0.70$ ($-3$ dB, negative)
:::step The point −1 is enclosed by the full Nyquist plot
$N = 2$, $Z = N + P = 2$
:::answer
**Closed loop unstable** (two RHP poles).
```

## How the exam asks it

```remember
- $GM = 1/|GH|$ at $\omega_{pc}$ (phase = −180°); $PM = 180^\circ + \angle GH$ at $\omega_{gc}$ (|GH| = 1).
- Both positive → stable (minimum phase). $\omega_{gc} < \omega_{pc}$ → stable.
- $K/(s(s+a))$: $GM = \infty$. Delay $e^{-sT}$ cuts PM by $\omega_{gc}T$ rad.
- $\zeta \approx PM/100$.
```

**Typical GATE-style question:** For $G(s) = K/(s(s+1)(s+2))$ with unity feedback and $K = 3$, the gain margin is (A) 2 (B) 3 (C) 6 (D) infinite. Answer: (A), the critical gain is 6, so $GM = 6/3$.
