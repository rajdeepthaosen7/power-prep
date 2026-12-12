## The transfer function

```definition
The **transfer function** $G(s)$ of a linear time-invariant system is the ratio of the Laplace transform of the **output** to the Laplace transform of the **input**, with **all initial conditions zero**:
$$\fx{G(s) = \frac{C(s)}{R(s)}\Bigg|_{\text{zero initial conditions}}}$$
It depends only on the system, not on the input. Knowing $G(s)$, the output for any input is $C(s) = G(s)\,R(s)$.
```

**Impulse response link:** if the input is $\delta(t)$, then $R(s) = 1$ and $C(s) = G(s)$. So the transfer function is the Laplace transform of the **impulse response** $g(t)$.

```example Worked example 1: transfer function from a differential equation
Find $\dfrac{Y(s)}{U(s)}$ for $\dfrac{d^2y}{dt^2} + 4\dfrac{dy}{dt} + 3y = \dfrac{du}{dt} + 5u$.
:::given the differential equation, zero initial conditions
:::find $G(s) = Y(s)/U(s)$
:::step Transform each side. $\fx{d/dt \to s}$
left: $s^2Y + 4sY + 3Y = (s^2 + 4s + 3)Y(s)$
right: $sU + 5U = (s + 5)U(s)$
:::step Divide.
$G(s) = \dfrac{s + 5}{s^2 + 4s + 3}$
:::answer $\ans{G(s) = \dfrac{s + 5}{s^2 + 4s + 3} = \dfrac{s + 5}{(s + 1)(s + 3)}}$
```

```example Worked example 2: transfer function from a step response
A system at rest gives $y(t) = 1 - e^{-2t}$ for a unit step input. Find $G(s)$.
:::given $r(t) = u(t)$, $y(t) = 1 - e^{-2t}$
:::find $G(s) = Y(s)/R(s)$
:::step Transform the output.
$Y(s) = \dfrac1s - \dfrac{1}{s + 2} = \dfrac{(s + 2) - s}{s(s + 2)} = \dfrac{2}{s(s + 2)}$
:::step Divide by $R(s) = 1/s$ (multiply by $s$).
$G(s) = \dfrac{2}{s(s + 2)} \times s = \dfrac{2}{s + 2}$
:::answer $\ans{G(s) = \dfrac{2}{s + 2}}$
**Trap:** the transfer function is **not** the transform of the step response; divide by $1/s$ first.
```

## Poles, zeros, order and type

Write $G(s)$ as a ratio of polynomials and factorise:
$$G(s) = \frac{K(s - z_1)(s - z_2)\cdots}{s^N(s - p_1)(s - p_2)\cdots}$$

```definition
- **Zeros:** values of $s$ that make $G(s) = 0$ (roots of the numerator): $z_1, z_2, \dots$
- **Poles:** values of $s$ that make $G(s)$ infinite (roots of the denominator), including the $N$ poles at $s = 0$.
- **Characteristic equation:** denominator = 0. Its roots are the poles; they decide the natural behaviour (how the system responds by itself).
- **Order:** the **highest power of $s$ in the denominator** = the total number of poles.
- **Type** (of an open-loop transfer function $G(s)H(s)$): the number of poles **at the origin**, $N$ (number of pure integrators). Type decides steady-state error (Chapter 2).
```

```example Worked example 3: poles, zeros, order, type
For $G(s)H(s) = \dfrac{10(s + 2)}{s^2(s + 5)(s^2 + 2s + 2)}$ find the zeros, poles, order and type.
:::given $G(s)H(s)$
:::find zeros, poles, order, type
:::step Zero: numerator $= 0$.
$s + 2 = 0 \Rightarrow s = -2$
:::step Poles: $s^2 = 0$ gives two at $s = 0$; $s + 5 = 0$ gives $-5$.
$s^2 + 2s + 2 = 0$: $s = \dfrac{-2 \pm \sqrt{4 - 8}}{2} = -1 \pm j1$
:::step Order: count the poles.
$2 + 1 + 2 = 5$
:::step Type: poles at the origin.
2
:::answer $\ans{\text{zero } -2;\ \text{poles } 0, 0, -5, -1 \pm j;\ \text{order } 5;\ \text{type } 2}$
```

## Where the poles lie: stability at a glance

Each pole $p$ gives a term $e^{pt}$ in the natural response. If $p = -a$ (real, negative) the term $e^{-at}$ dies away; if $p = +a$ it grows. Complex poles $-a \pm j\omega$ give $e^{-at}\sin\omega t$, a dying oscillation when $a > 0$.

```remember
- All poles in the **left half** of the s-plane (negative real parts): **stable**; the natural response dies away.
- Any pole in the **right half**: **unstable**; the response grows.
- Simple poles **on the $j\omega$ axis** (e.g. $\pm j2$) and none in the right half: **marginally stable**; a steady oscillation that neither grows nor dies. Repeated poles on the axis: unstable.

**Quick test on the characteristic polynomial** $a_ns^n + \dots + a_1s + a_0$: for stability **every coefficient must be present and of the same sign**. A missing power of $s$ or a sign change means "not stable" at once. (If all are present and positive, use the Routh test of Chapter 3 to be sure, except for first and second order, where it is enough.)
```

```example Worked example 4: poles of a differential equation
Find the poles of $\dfrac{d^2y}{dt^2} + 9y = 4r(t)$ and say what the response looks like.
:::given $y'' + 9y = 4r$
:::find the poles
:::step Characteristic equation (left side, $d/dt \to s$).
$s^2 + 9 = 0$
:::step Solve.
$s^2 = -9 \Rightarrow s = \pm j3$
:::answer $\ans{s = \pm j3}$: marginally stable, a steady oscillation at 3 rad/s.
**Quick test:** the $s^1$ term is missing, so it cannot be (asymptotically) stable. ✓
```

## Minimum-phase and non-minimum-phase systems

```definition
- **Minimum-phase** transfer function: **no poles and no zeros in the right half** of the s-plane.
- **Non-minimum-phase:** at least one zero (or pole) in the right half. Example: $\dfrac{s - 1}{(s + 2)(s + 3)}$ is stable (poles $-2$, $-3$) but non-minimum-phase (zero at $+1$).
- For the same magnitude response, the minimum-phase system has the **least phase lag**; the non-minimum-phase one always has more. Its step response often starts in the **wrong direction** first.
- An **all-pass** system has poles and zeros as mirror images about the $j\omega$ axis (e.g. pole $-2$, zero $+2$); its magnitude is the same at all frequencies.
```

## DC gain

```formula
**DC gain** (steady-state gain for a constant input) $= G(0)$, the transfer function at $s = 0$ (when $G(0)$ is finite and the system is stable).

Example: $G(s) = \dfrac{s + 2}{(s + 1)(s + 3)(s + 4)}$: $G(0) = \dfrac{2}{1 \times 3 \times 4} = \dfrac{1}{6}$. A 6 V step in gives 1 V out in steady state.
```

## How the exam asks it

- $G(s) = C(s)/R(s)$ with zero initial conditions = Laplace transform of the impulse response.
- From a step response: $G(s) = s \times Y(s)$.
- Zeros: numerator roots. Poles: denominator roots. Order: total poles. Type: poles at the origin.
- Stable if all poles are in the left half; quick test: all coefficients present and of one sign.
- Minimum phase: no right-half poles or zeros. DC gain $= G(0)$.

**Typical GATE-style question:** $G(s) = (s+3)/(s(s+1)(s+5))$ has order and type (A) 3, 1 (B) 3, 0 (C) 2, 1 (D) 1, 3. Answer: (A).
