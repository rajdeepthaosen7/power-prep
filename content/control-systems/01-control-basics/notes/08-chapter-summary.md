## The whole chapter on one page

### Formulas

```formula
- Laplace: $\delta \to 1$, $u \to \frac1s$, $t \to \frac{1}{s^2}$, $e^{-at} \to \frac{1}{s + a}$, $\sin\omega t \to \frac{\omega}{s^2 + \omega^2}$, $\cos\omega t \to \frac{s}{s^2 + \omega^2}$; $e^{-at}f(t) \to F(s + a)$; $\frac{d}{dt} \to s$, $\int dt \to \frac1s$.
- Final value $= \lim_{s\to0} sF(s)$; initial value $= \lim_{s\to\infty} sF(s)$.
- $G(s) = \frac{C(s)}{R(s)}$ (zero initial conditions) = transform of the impulse response; from a step response $G = s\,Y(s)$.
- DC gain $= G(0)$.
- Series $G_1G_2$; parallel $G_1 \pm G_2$; loop $\frac{G}{1 + GH}$ (negative), $\frac{G}{1 - GH}$ (positive); error $\frac{E}{R} = \frac{1}{1 + GH}$.
- Mason: $T = \frac{1}{\Delta}\sum P_k\Delta_k$, $\Delta = 1 - \sum L + \sum L_iL_j - \dots$ (non-touching pairs).
- Sensitivity: open loop 1; closed loop $S_G^T = \frac{1}{1 + GH}$; $S_H^T \approx -1$.
- Mass–spring–damper: $\frac{X}{F} = \frac{1}{Ms^2 + Bs + K}$.
```

### One-line facts that are asked again and again

```remember
- Transfer function: output/input transforms with **zero initial conditions**; it is a property of the system.
- Order = number of poles (highest power of $s$ in the denominator); type = number of poles at the origin.
- Stable: all poles in the left half plane. Any missing power or sign change in the characteristic polynomial: not stable.
- Minimum phase: no poles or zeros in the right half plane; non-minimum phase has more phase lag for the same magnitude.
- Signal flow graph is used to find the **transfer function** (by Mason's formula).
- Negative feedback reduces gain and sensitivity, rejects disturbances, **increases** bandwidth, and may affect stability.
- Open-loop examples: toaster, washing machine on a timer, fixed-time traffic light. Closed-loop: thermostat, AVR, governor.
- Servomechanism: output is a position/speed following a changing reference. Regulator: holds a constant output.
- Resistance is analogous to the viscous damper (friction) in both analogies.
- F–V: $M \to L$, $B \to R$, $K \to 1/C$. F–I: $M \to C$, $B \to 1/R$, $K \to 1/L$.
- Tank → capacitance; valve/pipe → resistance.
- Block reduction order: series, parallel, inner loops, then move summing/take-off points.
```

### Traps

```watchout
- Positive feedback gives $1 - GH$ in the denominator.
- Count **parallel branches** of an SFG as separate paths and loops.
- Non-touching means **no common node**.
- The transfer function is not the transform of the step response: divide by $1/s$.
- Final value theorem only when the output settles (no right-half or repeated $j\omega$ poles in $sF(s)$).
```
