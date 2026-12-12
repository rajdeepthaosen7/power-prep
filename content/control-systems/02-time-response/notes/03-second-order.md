## Why second-order systems matter

A system with two energy stores (a mass and a spring, an inductor and a capacitor, a motor's inertia with a feedback loop) is second order. Most practical control systems behave like one, at least through their two dominant poles. Unlike a first-order system, a second-order system **can overshoot and oscillate**.

## The standard form

```formula
$$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$
- $\omega_n$ = **undamped natural frequency** (rad/s): how fast it would oscillate with no damping.
- $\zeta$ (zeta) = **damping ratio** (no unit): how strongly the oscillation is damped.
```

Think of a car's suspension: $\omega_n$ is how fast it bounces, $\zeta$ is how good the shock absorbers are.

### Reading $\omega_n$ and $\zeta$ from a given denominator

Compare $s^2 + bs + c$ with $s^2 + 2\zeta\omega_n s + \omega_n^2$:

```formula
$$\omega_n = \sqrt{c}, \qquad 2\zeta\omega_n = b \ \Rightarrow\ \zeta = \frac{b}{2\sqrt c}$$
```

```example Read ζ and ωn
:::given
$\dfrac{121}{s^2 + 13.2s + 121}$
:::find
$\omega_n$ and $\zeta$.
:::step $\omega_n = \sqrt{121}$
$11$ rad/s
:::step $2\zeta\omega_n = 13.2$, so $\zeta\omega_n$
$6.6$
:::step $\zeta = 6.6/11$
$0.6$
:::answer
$\omega_n = 11$ rad/s, $\zeta = 0.6$.
```

## Where the poles are

The poles are the roots of $s^2 + 2\zeta\omega_ns + \omega_n^2 = 0$:

```formula
$$s = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$$
```

The value of $\zeta$ decides whether the square root is real, zero or imaginary. That gives four cases.

```formula
| $\zeta$ | Poles | Step response | Name |
|---|---|---|---|
| $\zeta = 0$ | $\pm j\omega_n$ (on the $j\omega$ axis) | oscillates for ever at $\omega_n$ | **undamped** |
| $0 < \zeta < 1$ | complex: $-\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$ | oscillates, overshoots, settles | **underdamped** |
| $\zeta = 1$ | two equal real: $-\omega_n, -\omega_n$ | fastest response **without** overshoot | **critically damped** |
| $\zeta > 1$ | two different real negative | slow, no overshoot (like two first-order lags) | **overdamped** |
| $\zeta < 0$ | right half plane | grows | unstable |
```

### A fast test without square roots

For $s^2 + bs + c$, the nature depends on the sign of $b^2 - 4c$ (the discriminant of the quadratic):

```remember
- $b^2 < 4c$ → complex poles → **underdamped**
- $b^2 = 4c$ → equal poles → **critically damped**
- $b^2 > 4c$ → real unequal poles → **overdamped**
```

```example Classify three systems
:::given
P: $s^2 + 5s + 15$; Q: $s^2 + 10s + 25$; R: $s^2 + 18s + 35$.
:::find
Nature of each.
:::step P: $b^2 = 25$, $4c = 60$
$25 < 60$ → underdamped
:::step Q: $b^2 = 100$, $4c = 100$
equal → critically damped
:::step R: $b^2 = 324$, $4c = 140$
$324 > 140$ → overdamped
:::answer
P under, Q critical, R over.
```

```example Overshoot of an overdamped system
:::given
Characteristic equation $s^2 + 16s + 49 = 0$, step input.
:::find
Nature of the response.
:::step $\omega_n = \sqrt{49}$
$7$
:::step $\zeta = 16/(2\times7)$
$16/14 = 1.14$
:::answer
$\zeta > 1$: overdamped, **no overshoot**, no oscillation. (Never use the overshoot formula before checking $\zeta < 1$.)
```

![The same system with four values of the damping ratio ζ](fig:ct2-zeta)

## The underdamped response

For $0 < \zeta < 1$ and a unit step:

```formula
$$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \theta), \qquad \omega_d = \omega_n\sqrt{1-\zeta^2}, \quad \cos\theta = \zeta$$
- $\omega_d$ = **damped frequency**: the actual frequency of the ringing.
- $e^{-\zeta\omega_nt}$ = the **envelope** that squeezes the oscillation; its "time constant" is $1/(\zeta\omega_n)$.
```

## The pole picture on the $s$-plane

Plot one complex pole $-\zeta\omega_n + j\omega_d$:
- its distance from the origin is $\sqrt{(\zeta\omega_n)^2 + \omega_d^2} = \omega_n$;
- its real part is $-\zeta\omega_n$ (the decay rate);
- its imaginary part is $\omega_d$ (the ringing frequency);
- the angle $\theta$ it makes with the **negative real axis** has $\cos\theta = \zeta$.

```remember
- Poles on a **circle** of radius $\omega_n$ have the same natural frequency.
- Poles on a **ray** from the origin (same angle $\theta$) have the same $\zeta$, hence the same % overshoot.
- Poles on a **vertical line** (same real part) have the same settling time.
```

## How the exam asks it

```remember
- $T = \omega_n^2/(s^2 + 2\zeta\omega_ns + \omega_n^2)$; $\omega_n = \sqrt{c}$, $\zeta = b/(2\sqrt c)$.
- $\zeta = 0$ undamped, $<1$ underdamped, $=1$ critical, $>1$ overdamped.
- Quick test: $b^2$ vs $4c$.
- $\omega_d = \omega_n\sqrt{1-\zeta^2}$; $\cos\theta = \zeta$; real part $= \zeta\omega_n$.
```

```watchout
- $\zeta\omega_n$ is **half** the coefficient of $s$, not the whole of it.
- Check $\zeta < 1$ before talking about overshoot.
```

**Typical GATE-style question:** For $C/R = 16/(s^2+4s+16)$, the damping ratio and natural frequency are (A) 0.5, 4 rad/s (B) 0.25, 4 rad/s (C) 0.5, 16 rad/s (D) 1, 4 rad/s. Answer: (A), $\omega_n = 4$ and $2\zeta\omega_n = 4$.
