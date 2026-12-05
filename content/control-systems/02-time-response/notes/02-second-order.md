## The standard second-order system

```formula
$$\frac{C(s)}{R(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$
$\omega_n$ = natural frequency (rad/s), $\zeta$ = damping ratio (no unit).
```

To read $\omega_n$ and $\zeta$ from $s^2 + bs + c$: $\omega_n = \sqrt{c}$ and $\zeta = \dfrac{b}{2\sqrt{c}}$.

```formula
| $\zeta$ | Poles | Step response | Name |
|---|---|---|---|
| 0 | on the $j\omega$ axis | keeps oscillating | undamped |
| between 0 and 1 | complex, left half | oscillates, settles; **overshoot** | underdamped |
| 1 | two equal real | fastest with no overshoot | critically damped |
| above 1 | two different real | slow, no overshoot | overdamped |
```

```remember
Fast test without square roots: compare $b^2$ with $4c$.
- $b^2 < 4c$ → underdamped; $b^2 = 4c$ → critical; $b^2 > 4c$ → overdamped.
- $s^2 + 5s + 15$: $25 < 60$ → under. $s^2 + 10s + 25$: $100 = 100$ → critical. $s^2 + 18s + 35$: $324 > 140$ → over.
```

## Time-domain specifications (underdamped)

```formula
| Quantity | Formula |
|---|---|
| Damped frequency | $\omega_d = \omega_n\sqrt{1-\zeta^2}$ |
| Peak time | $t_p = \pi/\omega_d$ |
| Peak overshoot | $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ |
| Settling time (2 %) | $t_s = 4/(\zeta\omega_n)$ |
| Settling time (5 %) | $t_s = 3/(\zeta\omega_n)$ |
```

```remember
- On the $s$-plane, a pole at angle $\theta$ from the negative real axis has $\zeta = \cos\theta$ and real part $\zeta\omega_n = \omega_n\cos\theta$.
- **Angle** sets the **overshoot**; the **real part** sets the **settling time**. A pole farther left settles faster.
- Overshoot values to remember: $\zeta = 0.5$ → 16.3 %; $\zeta = 0.6$ → 9.5 %; $\zeta = 0.707$ → 4.3 %.
```

```example Settling time
:::given
$\dfrac{121}{s^2 + 13.2s + 121}$
:::find
Nature and 2 % settling time.
:::step Natural frequency
$\omega_n = \sqrt{121} = 11$ rad/s
:::step $2\zeta\omega_n = 13.2$, so
$\zeta\omega_n = 6.6$
:::step Damping ratio
$\zeta = 6.6/11 = 0.6$ → underdamped
:::step Settling time
$t_s = 4/6.6 = 0.61$ s
:::answer
Underdamped, about 0.6 s.
```

```watchout
- Check $\zeta$ **before** using the overshoot formula. $s^2 + 16s + 49$: $\zeta = 16/14 = 1.14$ → overdamped → overshoot **zero**.
- $\zeta\omega_n$ is **half** the coefficient of $s$.
```
