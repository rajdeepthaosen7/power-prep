## What "time response" means

When we give an input to a control system, the output does not jump to its new value at once. It moves in some way over time and then settles. The **time response** $c(t)$ is this output as a function of time. It has two parts:

```definition
- **Transient response:** the part that dies out with time (the "getting there" part: rise, overshoot, oscillation).
- **Steady-state response:** what remains as $t \to \infty$ (the "where it ends up" part).
$$c(t) = c_{transient}(t) + c_{ss}(t)$$
```

A good system has a transient that is **fast** and **not too oscillatory**, and a steady state that is **close to what we asked for** (small steady-state error).

## Standard test inputs

Real inputs are unknown in advance, so we test a system with a few simple inputs:

```formula
| Input | $r(t)$ | $R(s)$ | Tests… |
|---|---|---|---|
| Impulse | $\delta(t)$ | 1 | the system's natural behaviour (impulse response $= \mathcal L^{-1}\{T(s)\}$) |
| **Step** | $A\,u(t)$ | $A/s$ | sudden change (most used) |
| Ramp | $A\,t$ | $A/s^2$ | following a steadily changing input |
| Parabola | $At^2/2$ | $A/s^3$ | following an accelerating input |
| Sinusoid | $A\sin\omega t$ | $A\omega/(s^2+\omega^2)$ | frequency response |
```

```remember
Each input is the integral of the one above it (step → ramp → parabola), so each response is the integral of the one before. The impulse response is the **derivative** of the step response.
```

## Poles decide the shape of the response

For a closed-loop transfer function $T(s) = C(s)/R(s)$, the **poles** are the roots of the denominator (the characteristic equation). Each pole puts one term into the response:

```formula
| Pole at | Term in $c(t)$ | Behaviour |
|---|---|---|
| $s = -a$ (real, left half) | $e^{-at}$ | dies out; faster for larger $a$ |
| $s = 0$ | constant | stays (this is how a step input produces the steady state) |
| $s = +a$ (right half) | $e^{at}$ | grows → **unstable** |
| $s = -\sigma \pm j\omega$ (complex, left half) | $e^{-\sigma t}\sin(\omega t + \phi)$ | decaying oscillation |
| $s = \pm j\omega$ (on the axis) | $\sin\omega t$ | oscillates for ever |
```

So the real part of a pole decides **how fast** its term dies, and the imaginary part decides **how fast it oscillates**. All poles in the left half → the transient dies out → the system is **stable**.

```definition
- **Order** of a system = the highest power of $s$ in the denominator of its transfer function = the number of poles.
- **Type** of a system = the number of poles at the origin ($1/s^N$ factors) in the **open-loop** transfer function $G(s)H(s)$. Type decides the steady-state error (topic 5).
```

```example Order and type
:::given
$G(s) = \dfrac{10(s+2)}{s^2(s+5)(s+10)}$ (unity feedback).
:::find
Order and type.
:::step Count all powers of $s$ in the denominator: $s^2\times s\times s$
order 4
:::step Count only $s$ factors at the origin
$s^2$ → type 2
:::answer
Order 4, type 2.
```

![Where a pole sits decides what its part of the response looks like](fig:ct2-poles)

## The final value: let all derivatives go to zero

In steady state nothing is changing, so every derivative is zero. This gives a quick way to find the final value straight from a differential equation.

```example Steady state of a differential equation
:::given
$\ddot x + 6\dot x + 5x = 12(1 - e^{-2t})$.
:::find
$x(\infty)$.
:::step As $t \to \infty$ the right side becomes
$12(1 - 0) = 12$
:::step Derivatives are zero in steady state
$5x = 12$
:::step Divide
$x = 2.4$
:::answer
2.4. (The roots of $s^2 + 6s + 5$ are −1 and −5, both in the left half, so a steady state does exist.)
```

For a transfer function the same idea is the **final value theorem** with a unit step: $c(\infty) = \lim_{s\to0} s\cdot T(s)\cdot\dfrac1s = T(0)$, the **DC gain**. Use it only when all poles are in the left half.

## Solving a step response by partial fractions

```example Output of a system with a zero in the right half
:::given
$T(s) = \dfrac{2(s-1)}{(s+2)(s+1)}$, unit step input.
:::find
$c(t)$.
:::step Output transform
$C(s) = \dfrac{2(s-1)}{s(s+1)(s+2)}$
:::step Coefficient at $s = 0$: put $s = 0$ in the rest
$\dfrac{2(-1)}{(1)(2)} = -1$
:::step Coefficient at $s = -1$
$\dfrac{2(-2)}{(-1)(1)} = 4$
:::step Coefficient at $s = -2$
$\dfrac{2(-3)}{(-2)(-1)} = -3$
:::step Read from the table
$c(t) = -1 + 4e^{-t} - 3e^{-2t}$
:::answer
$c(t) = -3e^{-2t} + 4e^{-t} - 1$. Checks: $c(0) = -3 + 4 - 1 = 0$ ✓ (starts at rest); $c(\infty) = -1 = T(0) = 2(-1)/2$ ✓.
```

```remember
- A **zero in the right half plane** (like $s - 1$) makes the response first move the **wrong way** (here it starts upward but ends at −1). Such a system is called **non-minimum phase**.
- Always check $c(0)$ and $c(\infty)$ against the options; it usually leaves only one.
```

## Time invariance: a delayed input gives a delayed output

```definition
A system is **time-invariant** when delaying the input by $T$ simply delays the output by $T$, nothing else changes.
```

A block $e^{-sT}$ is a pure delay of $T$ seconds (time-shift property of the Laplace transform). So if input $r(t)$ gives output $c(t)$, then $r(t)$ passed through $e^{-s}$ gives $c(t - 1)\,u(t-1)$: the same output, starting 1 s later.

## How the exam asks it

```remember
- Response = transient (dies) + steady state (stays).
- Test inputs: impulse 1, step $1/s$, ramp $1/s^2$, parabola $1/s^3$.
- Left-half poles die out; right-half poles grow; $j\omega$-axis poles oscillate.
- Order = number of poles; type = poles at origin in **open-loop** $GH$.
- Final value of a step response = $T(0)$; in a differential equation put derivatives = 0.
- RHP zero → response starts the wrong way.
- Input through $e^{-s}$ → output $c(t-1)u(t-1)$.
```

```watchout
- Type is counted in the **open-loop** transfer function, not the closed-loop one.
- Use the final value theorem only if the system is stable.
```

**Typical GATE-style question:** A system has $G(s) = 10/(s^2+3s+2)$. The final value of its unit step response is (A) 10 (B) 5 (C) 2 (D) 0. Answer: (B), since $G(0) = 10/2 = 5$.
