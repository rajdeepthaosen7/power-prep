## What steady-state error is

For a **unity feedback** system with open-loop $G(s)$, the error $e = r - c$. Its value after the transient dies out is the **steady-state error**:

```formula
$$E(s) = \frac{R(s)}{1 + G(s)}, \qquad e_{ss} = \lim_{s\to0} s\,E(s)$$
(valid only if the closed loop is stable)
```

## Error constants

```formula
| Constant | Definition | Input | $e_{ss}$ |
|---|---|---|---|
| Position $K_p$ | $\lim_{s\to0} G(s)$ | unit step $1/s$ | $\dfrac{1}{1+K_p}$ |
| Velocity $K_v$ | $\lim_{s\to0} sG(s)$ | unit ramp $1/s^2$ | $\dfrac{1}{K_v}$ |
| Acceleration $K_a$ | $\lim_{s\to0} s^2G(s)$ | unit parabola $1/s^3$ | $\dfrac{1}{K_a}$ |
```

```formula
| Type | Step | Ramp | Parabola |
|---|---|---|---|
| 0 | $\dfrac{1}{1+K_p}$ (finite) | $\infty$ | $\infty$ |
| 1 | **0** | $1/K_v$ (finite) | $\infty$ |
| 2 | 0 | **0** | $1/K_a$ (finite) |
```

```remember
- Each integrator (pole at origin) in $G(s)$ removes the error for one more input order.
- A **finite, non-zero** $K_v$ means exactly **Type 1**.
- Adding **integral action** raises the type: zero step error, but **less** stability margin.
```

```example Type 0
:::given
$G = \dfrac{1}{(s+1)(s+2)}$, unit step.
:::find
$e_{ss}$.
:::step Position constant
$K_p = G(0) = \dfrac{1}{1\times2} = 0.5$
:::step Error
$e_{ss} = \dfrac{1}{1 + 0.5} = \dfrac{1}{1.5}$
:::answer
$e_{ss} = 0.67$
```

## When only the closed-loop $T(s)$ is given

```formula
$$E(s) = R(s)\,[1 - T(s)]$$
For a unit step: $e_{ss} = 1 - T(0)$.
```

```example Ramp with a zero
:::given
$T = \dfrac{Ks + b}{s^2 + as + b}$, unit ramp.
:::find
$e_{ss}$.
:::step $1 - T$
$\dfrac{s^2 + as + b - Ks - b}{s^2+as+b} = \dfrac{s(s + a - K)}{s^2+as+b}$
:::step Multiply by $s\cdot\dfrac{1}{s^2}$
$\dfrac{s + a - K}{s^2+as+b}$
:::step Let $s\to0$
$\dfrac{a - K}{b}$
:::answer
$e_{ss} = \dfrac{a-K}{b}$
```

```remember
- Steady state is about $t\to\infty$: a **pulse** input ends, so its steady-state error is **0** for a stable system.
- $T(0) = 1$ → zero step error.
```

```watchout
- Use the formulas with the **open-loop** $G(s)$; with a closed-loop $T(s)$ use $1 - T$.
- Check stability first; an unstable system has no steady state.
```
