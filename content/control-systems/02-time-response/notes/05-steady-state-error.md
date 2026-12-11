## What steady-state error is

A control system is built to make the output follow the input. After the transient has died out, any difference left between what we asked for and what we got is the **steady-state error**.

```definition
For a **unity feedback** system with forward (open-loop) transfer function $G(s)$:
- error $e(t) = r(t) - c(t)$
- steady-state error $e_{ss} = \lim_{t\to\infty} e(t)$
```

## The error formula

In a unity feedback loop, $E(s) = R(s) - C(s)$ and $C(s) = G(s)E(s)$. So $E(s) = R(s) - G(s)E(s)$, which gives

```formula
$$E(s) = \frac{R(s)}{1 + G(s)}, \qquad e_{ss} = \lim_{s\to0} s\,E(s) = \lim_{s\to0}\frac{s\,R(s)}{1 + G(s)}$$
(final value theorem: valid only if the closed loop is stable)
```

## Error constants: one input at a time

**Unit step** ($R = 1/s$): $e_{ss} = \dfrac{1}{1 + \lim_{s\to0}G(s)}$. Call that limit $K_p$.

**Unit ramp** ($R = 1/s^2$): $e_{ss} = \lim\dfrac{1}{s + sG(s)} = \dfrac{1}{\lim_{s\to0} sG(s)}$. Call that limit $K_v$.

**Unit parabola** ($R = 1/s^3$): $e_{ss} = \dfrac{1}{\lim_{s\to0} s^2G(s)}$. Call that limit $K_a$.

```formula
| Constant | Definition | Input | $e_{ss}$ |
|---|---|---|---|
| Position $K_p$ | $\lim_{s\to0} G(s)$ | unit step | $\dfrac{1}{1 + K_p}$ |
| Velocity $K_v$ | $\lim_{s\to0} sG(s)$ | unit ramp | $\dfrac{1}{K_v}$ |
| Acceleration $K_a$ | $\lim_{s\to0} s^2G(s)$ | unit parabola | $\dfrac{1}{K_a}$ |
```

For an input of size $A$ (e.g. $A/s$), multiply the error by $A$.

## The role of type

Write $G(s) = \dfrac{K(\ldots)}{s^N(\ldots)}$, where $N$ is the **type**. As $s \to 0$, each $1/s$ factor makes the limit blow up, so:

```formula
| Type | $K_p$ | $K_v$ | $K_a$ | Step error | Ramp error | Parabola error |
|---|---|---|---|---|---|---|
| 0 | $K$ | 0 | 0 | $\dfrac{1}{1+K}$ | $\infty$ | $\infty$ |
| 1 | $\infty$ | $K$ | 0 | **0** | $\dfrac1K$ | $\infty$ |
| 2 | $\infty$ | $\infty$ | $K$ | 0 | **0** | $\dfrac1K$ |
```

(Here $K$ means the "Bode gain": $G(s)$ written with factors like $(1 + s/a)$, so that $s^NG(s) \to K$ as $s\to0$.)

```remember
- Each integrator ($1/s$) in $G(s)$ wipes out the error for one more kind of input.
- Type 1: zero step error, finite ramp error. Type 2: zero ramp error, finite parabola error.
- "$K_v$ is finite and non-zero" ⇔ the system is exactly **type 1**.
- Adding **integral action** (a controller with $1/s$) raises the type by one: the steady-state error goes down, but the extra pole at the origin makes the system **less stable** (more phase lag, more overshoot).
```

```example Type 0 system
:::given
$G(s) = \dfrac{1}{(s+1)(s+2)}$, unit step.
:::find
$e_{ss}$.
:::step $K_p = G(0) = \dfrac{1}{1\times2}$
$0.5$
:::step $e_{ss} = \dfrac{1}{1 + 0.5}$
$\dfrac{1}{1.5}$
:::answer
$e_{ss} = 0.67$ (the output settles at 1/3 of the input; check: $T(0) = 0.5/1.5 = 1/3$, error $1 - 1/3 = 2/3$ ✓).
```

```example Type 2 with a ramp
:::given
A type-2 unity feedback system, unit ramp input.
:::find
$e_{ss}$.
:::step Type 2 has $K_v = \infty$
$e_{ss} = 1/\infty$
:::answer
Zero.
```

## When only the closed-loop transfer function is given

If you are given $T(s) = C(s)/R(s)$ instead of $G(s)$, use

```formula
$$E(s) = R(s) - C(s) = R(s)\,[1 - T(s)] \quad\Rightarrow\quad e_{ss} = \lim_{s\to0} s\,R(s)\,[1 - T(s)]$$
For a unit step: $e_{ss} = 1 - T(0)$.
```

```example Step error from T(s)
:::given
$T(s) = \dfrac{4}{s^2 + 0.4s + 4}$, unit step.
:::find
$e_{ss}$.
:::step DC gain $T(0) = 4/4$
$1$
:::step $e_{ss} = 1 - 1$
$0$
:::answer
Zero. (Its $G(s) = 4/(s(s + 0.4))$ is type 1.)
```

```example Ramp error with a zero in T(s)
:::given
$T(s) = \dfrac{Ks + b}{s^2 + as + b}$, unit ramp.
:::find
$e_{ss}$.
:::step $1 - T$: subtract the numerators over the common denominator
$\dfrac{s^2 + as + b - Ks - b}{s^2 + as + b} = \dfrac{s(s + a - K)}{s^2 + as + b}$
:::step Multiply by $sR(s) = s\cdot\dfrac{1}{s^2}$
$\dfrac{s + a - K}{s^2 + as + b}$
:::step Let $s \to 0$
$\dfrac{a - K}{b}$
:::answer
$e_{ss} = \dfrac{a - K}{b}$. (If $K = a$ it becomes zero.)
```

## A pulse input

Steady state is about $t \to \infty$. A **pulse** (a step that switches off after a while) is zero for large $t$, so a **stable** system's output also returns to zero and the steady-state error is **0**, whatever its step error was.

## How the exam asks it

```remember
- $e_{ss} = \lim_{s\to0} sR(s)/(1 + G(s))$.
- $K_p = G(0)$, $K_v = \lim sG$, $K_a = \lim s^2G$.
- Step: $1/(1+K_p)$; ramp: $1/K_v$; parabola: $1/K_a$.
- Type N gives zero error for inputs up to order N−1, finite for order N, infinite above.
- From $T(s)$: $E = R(1 - T)$; step error $= 1 - T(0)$.
- Integral action: better accuracy, worse stability.
```

```watchout
- The error-constant formulas need the **open-loop** $G(s)$ of a **unity** feedback system.
- Check stability first; an unstable system has no steady state.
```

**Typical GATE-style question:** A unity-feedback system has $G(s) = 20/(s(s+4))$. The steady-state error for a unit ramp is (A) 0 (B) 0.2 (C) 5 (D) infinite. Answer: (B), $K_v = 20/4 = 5$ and $e_{ss} = 1/K_v$.
