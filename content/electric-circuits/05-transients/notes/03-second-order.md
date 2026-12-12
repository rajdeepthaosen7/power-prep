## Second-order circuits

A circuit with **two** independent energy stores (one L and one C, as in a series or parallel RLC) gives a second-order differential equation. Now energy can swing back and forth between L and C, so the response **can oscillate**.

## Series RLC with a DC step

KVL for a series RLC switched onto $V$: $L\dfrac{di}{dt} + Ri + \dfrac1C\int i\,dt = V$. Differentiate:

$$\frac{d^2i}{dt^2} + \frac RL\frac{di}{dt} + \frac{1}{LC}i = 0$$

The characteristic equation $s^2 + \dfrac RLs + \dfrac{1}{LC} = 0$ has the same form as in Control: $s^2 + 2\zeta\omega_ns + \omega_n^2$.

```formula
$$\omega_n = \frac{1}{\sqrt{LC}}, \qquad \zeta = \frac R2\sqrt{\frac CL}, \qquad \alpha = \zeta\omega_n = \frac{R}{2L}$$
$\alpha$ = damping (neper) factor.
```

```formula
| Condition | Name | Response |
|---|---|---|
| $R > 2\sqrt{L/C}$ ($\zeta > 1$) | overdamped | two real roots, slow, no oscillation |
| $R = 2\sqrt{L/C}$ ($\zeta = 1$) | critically damped | fastest without oscillation |
| $R < 2\sqrt{L/C}$ ($\zeta < 1$) | underdamped | decaying oscillation at $\omega_d = \sqrt{\omega_n^2 - \alpha^2}$ |
| $R = 0$ | undamped | sustained oscillation at $\omega_n$ |
```

```example Nature of an RLC transient
:::given
Series RLC: $R = 10\ \Omega$, $L = 1$ mH, $C = 10\ \mu$F; step input.
:::find
Is it underdamped? $\omega_n$ and $\zeta$.
:::step $LC = 10^{-3}\times10^{-5}$
$10^{-8}$
:::step $\omega_n = 1/\sqrt{10^{-8}}$
$10^4$ rad/s
:::step $\sqrt{C/L} = \sqrt{10^{-5}/10^{-3}}$
$0.1$
:::step $\zeta = \dfrac{10}{2}\times0.1$
$0.5$
:::answer
Underdamped, $\zeta = 0.5$ → the capacitor voltage overshoots by about 16 %, at $\omega_d = 10^4\sqrt{0.75} = 8660$ rad/s.
```

## Parallel RLC

For a parallel RLC (fed by a current source), the roles flip:

```formula
$$\omega_n = \frac{1}{\sqrt{LC}}, \qquad \alpha = \frac{1}{2RC}, \qquad \zeta = \frac{1}{2R}\sqrt{\frac LC}$$
A **large** R gives **little** damping in a parallel circuit (opposite of series).
```

## Initial conditions for second order

To solve a second-order circuit we need two initial conditions: the value and the first derivative of the unknown at $0^+$, found exactly as in topic 1 ($i_L$, $v_C$ continuous; $di_L/dt = v_L/L$; $dv_C/dt = i_C/C$).

```example Initial derivative in an RLC circuit
:::given
Series RLC with $v_C(0^-) = 4$ V, $i(0^-) = 0$, switched onto 10 V; $L = 2$ H.
:::find
$di/dt$ at $0^+$.
:::step $i(0^+) = 0$ → no drop on R
$v_R = 0$
:::step KVL: $v_L = 10 - v_C(0^+)$
$10 - 4 = 6$ V
:::step $di/dt = 6/2$
$3$ A/s
:::answer
3 A/s.
```

## How the exam asks it

```remember
- Series RLC: $\omega_n = 1/\sqrt{LC}$, $\zeta = \frac R2\sqrt{C/L}$; critical $R = 2\sqrt{L/C}$.
- Parallel RLC: $\zeta = \frac{1}{2R}\sqrt{L/C}$.
- Two initial conditions: value and derivative at $0^+$.
```

```watchout
- Series: more R → more damping. Parallel: more R → less damping.
```

**Typical GATE-style question:** A series RLC has R = 2 Ω, L = 1 H, C = 1 F. The response is (A) underdamped (B) critically damped (C) overdamped (D) undamped. Answer: (B), $R = 2\sqrt{L/C} = 2$.
