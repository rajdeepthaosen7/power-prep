## The whole chapter on one page

This page is for quick revision. Nothing new is taught here. Every line says, in brackets, the topic and section where it was derived, so if a line looks strange, go back and read the reasoning there.

The chapter tells one story. A physical system obeys a law, which gives a differential equation (topic 7). The Laplace transform turns that equation into algebra (topic 2), and the result is one fraction, the transfer function (topic 3). Systems are joined by drawing blocks (topic 4) or signal flow graphs (topic 5), and the loop rule from those pictures explains everything feedback does (topic 6), including the numbers we first met in topic 1.

![A map of the chapter: physical systems and the Laplace toolkit lead to the transfer function; transfer functions fill block diagrams and signal flow graphs, which give the same answer; the loop rule leads to the feedback effects, which explain the open versus closed loop story of topic 1](fig:ct1-chapter-map)

### Formulas

```formula
- Laplace: $\delta \to 1$, $u \to \frac1s$, $t \to \frac{1}{s^2}$, $e^{-at} \to \frac{1}{s + a}$, $\sin\omega t \to \frac{\omega}{s^2 + \omega^2}$, $\cos\omega t \to \frac{s}{s^2 + \omega^2}$ (topic 2, "Deriving the standard pairs").
- $e^{-at}f(t) \to F(s + a)$; $f(t - T)u(t - T) \to e^{-sT}F(s)$; $\frac{d}{dt} \to s$, $\int dt \to \frac1s$ (topic 2, "The properties, each with its reason").
- Final value $= \lim_{s\to0} sF(s)$; initial value $= \lim_{s\to\infty} sF(s)$ (topic 2, "Initial and final value theorems").
- $G(s) = \frac{C(s)}{R(s)}$ with zero initial conditions = transform of the impulse response; from a unit-step response $y(t)$, $G = s\,Y(s)$ (topic 3, first three sections).
- DC gain $= G(0)$ (topic 3, "DC gain").
- Series $G_1G_2$; parallel $G_1 \pm G_2$; loop $\frac{G}{1 + GH}$ (negative), $\frac{G}{1 - GH}$ (positive); error $\frac{E}{R} = \frac{1}{1 + GH}$ (topic 4, "The three basic rules").
- Mason: $T = \frac{1}{\Delta}\sum P_k\Delta_k$, $\Delta = 1 - \sum L + \sum L_iL_j - \dots$ (non-touching pairs) (topic 5, "Mason's gain formula").
- Sensitivity: open loop 1; closed loop $S_G^T = \frac{1}{1 + GH}$; $S_H^T = \frac{-GH}{1 + GH} \approx -1$ (topic 6, section 2).
- Bandwidth: $\frac{K}{s + a}$ in a unity loop has its pole moved from $-a$ to $-(a + K)$ (topic 6, section 4).
- Mass–spring–damper: $\frac{X}{F} = \frac{1}{Ms^2 + Bs + K}$; tank with valve: $\frac{H}{Q} = \frac{R}{RCs + 1}$; gears: $J_{eq} = J_1 + (N_1/N_2)^2J_2$ (topic 7).
```

### One-line facts that are asked again and again

```remember
- Transfer function: output/input transforms with **zero initial conditions**; it is a property of the system (topic 3).
- Order = number of poles (highest power of $s$ in the denominator); type = number of poles at the origin (topic 3, "Poles and zeros").
- Stable: all poles in the left half plane. Any missing power or sign change in the characteristic polynomial: not stable (topic 3, "Why the poles decide the shape of the response").
- Minimum phase: no poles or zeros in the right half plane; non-minimum phase has more phase lag for the same magnitude, and its step response may start the wrong way (topic 3, last section).
- Signal flow graph is used to find the **transfer function** (by Mason's formula) (topic 5).
- Negative feedback reduces gain and sensitivity, rejects disturbances, **increases** bandwidth, and may affect stability (topic 6, the table at the start).
- Open-loop examples: toaster, washing machine on a timer, fixed-time traffic light. Closed-loop: thermostat, AVR, governor (topic 1, "Open loop and closed loop").
- Servomechanism: output is a position/speed following a changing reference. Regulator: holds a constant output (topic 1, "Servomechanisms and regulators").
- Resistance is analogous to the viscous damper (friction) in both analogies (topic 7, "The analogy table").
- F–V: $M \to L$, $B \to R$, $K \to 1/C$. F–I: $M \to C$, $B \to 1/R$, $K \to 1/L$ (topic 7).
- Tank → capacitance; valve/pipe → resistance (topic 7, "The liquid-level system").
- Block reduction order: series, parallel, inner loops, then move summing/take-off points (topic 4, "The usual order of work").
```

### Traps

```watchout
- Positive feedback gives $1 - GH$ in the denominator (topic 4).
- Count **parallel branches** of an SFG as separate paths and loops (topic 5).
- Non-touching means **no common node** (topic 5).
- The transfer function is not the transform of the step response: divide by $1/s$ (topic 3, "Getting G(s) from a step response").
- Final value theorem only when the output settles (all poles of $sF(s)$ in the left half plane: none on the right, none on the $j\omega$ axis) (topic 2, the worked example where the FVT fails).
- When a summing or take-off point is moved, add a block so that the signal at every output stays the same (topic 4, "Moving summing points and take-off points").
- Feedback can make a stable system unstable if the gain is too high, and can make an unstable one stable (topic 6, section 5).
```

## How the exam asks it

Most questions on this chapter are short: a Laplace pair, a final value, a loop reduction, a Mason count, a sensitivity or an analogy. Read the bracket after the matching line above and redo one worked example from that section before the exam.

**Typical GATE-style question:** A unity-feedback loop has $G = \frac{10}{s + 1}$. Find the closed-loop pole. Answer: $T = \frac{10}{s + 11}$, so the pole is at $-11$ (topic 6, section 4: the pole moves from $-a$ to $-(a + K)$).
