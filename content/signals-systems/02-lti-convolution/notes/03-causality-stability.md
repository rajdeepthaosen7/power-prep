Two questions decide whether a system can be built and trusted. Causal: does it only use the past and present, never the future? Stable: does a bounded input always give a bounded output? Both can be read straight off the impulse response, or off where the poles sit.

## Causality

```definition
**Causal system:** the output at any time depends only on the **present and past** inputs, never on future inputs.
For an LTI system: **causal ⇔ $h(t) = 0$ for $t < 0$** (or $h[n] = 0$ for $n < 0$).
```

```remember
- $e^{-at}u(t)$, $e^{at}u(t)$, $e^{-a(t-T)}u(t)$: all zero for $t < 0$ → causal (the second is unstable, but still causal).
- $1 + e^{-at}u(t)$: the "1" exists for $t < 0$ → **non-causal**.
- $y[n] = x[n + 1]$ uses a future input → non-causal.
- For a discrete LTI system, causal ⇔ its **step response** is 0 for $n < 0$ (because $h[n] = s[n] - s[n-1]$).
```

## BIBO stability

```definition
**BIBO stable:** every **b**ounded **i**nput gives a **b**ounded **o**utput.
For an LTI system: **stable ⇔ the impulse response is absolutely integrable (summable)**:
$$\int_{-\infty}^{\infty}|h(t)|\,dt < \infty, \qquad \sum_{n=-\infty}^{\infty}|h[n]| < \infty$$
```

```example Is it stable?
:::given
(a) $h(t) = e^{-2t}u(t)$; (b) $h(t) = u(t)$; (c) $h[n] = (0.5)^nu[n]$.
:::find
Stability of each.
:::step (a) $\int_0^\infty e^{-2t}dt$
$= 0.5$ (finite) → stable
:::step (b) $\int_0^\infty1\,dt$
$= \infty$ → unstable (an integrator)
:::step (c) $\sum(0.5)^n$
$= 2$ (finite) → stable
:::answer
**(a) stable, (b) unstable, (c) stable.**
```

## Poles and stability

```remember
| | Continuous time ($s$-plane) | Discrete time ($z$-plane) |
|---|---|---|
| Causal + stable | all poles in the **left half** ($\text{Re}\,s < 0$) | all poles **inside the unit circle** ($\vert z\vert  < 1$) |
| Marginal | simple poles **on the $j\omega$ axis** | simple poles **on** the unit circle |
| Zeros | can be **anywhere**; do not affect stability | anywhere |
```

```watchout
- "All poles within $|s| = 1$" is **wrong** for continuous time; a pole at $s = -10$ is outside that circle but stable. The unit circle rule belongs to the $z$-plane.
- Causal does **not** mean stable, and stable does not mean causal.
- An **FIR** system (finite-length $h[n]$ with finite values) is **always stable**.
- $0 < |h[n]| < 1$ for all $n$ does **not** guarantee stability ($h[n] = 0.9$ for all $n \ge 0$ sums to infinity).
```

![Where the poles sit decides stability](fig:ss2-poles)

## Memory and invertibility (quick)

- **Memoryless:** output depends only on the present input ($h(t) = k\delta(t)$).
- **Invertible:** a second system can recover the input ($h * h_{inv} = \delta$).

## How the exam asks it

```remember
- Causal: $h(t) = 0$ for $t < 0$.
- BIBO stable: $\int |h(t)|\,dt < \infty$.
- Causal LTI is stable when all poles of $H(s)$ are in the left half-plane (discrete: inside $|z| = 1$).
- Memoryless: $h(t) = k\,\delta(t)$.
```

**Typical GATE-style question:** A system with impulse response h(t) = e^{2t}u(t) is (A) causal and stable (B) causal and unstable (C) non-causal and stable (D) non-causal and unstable. Answer: (B)
