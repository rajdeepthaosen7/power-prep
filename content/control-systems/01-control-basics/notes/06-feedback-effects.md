## What negative feedback buys, and what it costs

Feeding back the output and acting on the error changes a system in five ways. These are favourite one-line questions.

```remember
| Effect of negative feedback | Why |
|---|---|
| **Overall gain falls** from $G$ to $\dfrac{G}{1 + GH}$ | the fed-back signal opposes the input |
| **Sensitivity to parameter changes falls** by the factor $1 + GH$ | see below |
| **Disturbances and noise inside the loop are reduced** by $1 + GH$ | the error drives the correction |
| **Bandwidth increases** (faster response) | the loop pushes the poles further left |
| **Stability can change**: it can make a stable system unstable or an unstable one stable | the closed-loop poles move with the gain |

Feedback does **not** reduce bandwidth, and does **not** increase sensitivity.
```

## Sensitivity

```definition
The **sensitivity** of the overall transfer function $T$ to a parameter $K$ is the per-unit change of $T$ divided by the per-unit change of $K$:
$$S_K^T = \frac{\Delta T/T}{\Delta K/K} = \frac{\partial T}{\partial K}\cdot\frac{K}{T}$$
"If $K$ changes by 1 %, $T$ changes by $S$ %."
```

```formula
- Open loop $T = G$: $S_G^T = 1$ (a 10 % change in $G$ gives a 10 % change in the output).
- Closed loop $T = \dfrac{G}{1 + GH}$: $\fx{S_G^T = \dfrac{1}{1 + GH}}$ (a change in the forward path is divided by $1 + GH$).
- But to the feedback element: $S_H^T = \dfrac{-GH}{1 + GH} \approx -1$ when $GH$ is large. **The feedback element must be accurate**; a 1 % error in $H$ gives about a 1 % error in $T$.
```

**Where $S_G^T$ comes from:** $\dfrac{\partial T}{\partial G} = \dfrac{(1 + GH) - GH}{(1 + GH)^2} = \dfrac{1}{(1 + GH)^2}$; times $\dfrac{G}{T} = 1 + GH$ gives $\dfrac{1}{1 + GH}$.

```example Worked example 1: an amplifier with a loose tolerance
An amplifier of gain $\given{200 \pm 20\%}$ is used with negative feedback of $\given{H = 0.045}$. Find the overall gain and its tolerance.
:::given $G = 200$, change $\pm 20\%$; $H = 0.045$
:::find $T$ and its tolerance
:::step Loop gain.
$GH = 200 \times 0.045 = 9$
:::step Overall gain. $\fx{T = G/(1 + GH)}$
$T = \dfrac{200}{1 + 9} = 20$
:::step Sensitivity. $\fx{S = 1/(1 + GH)}$
$S = \dfrac{1}{10} = 0.1$
:::step Change in $T$.
$0.1 \times 20\% = 2\%$
:::answer $\ans{T = 20 \pm 2\%}$
**Exact check** with $G = 240$: $T = 240/(1 + 10.8) = 20.34$, about $+1.7\%$. The sensitivity method gives a quick, slightly larger estimate. Gain fell 10 times, and so did the spread: that is the bargain feedback offers.
```

## Disturbance rejection

If a disturbance $D$ enters between $G_1$ and $G_2$ in a unity-feedback loop, its effect on the output is
$$C_D = \frac{G_2}{1 + G_1G_2}D$$
instead of $G_2D$ without feedback. A large $G_1$ (high loop gain) makes the effect small. This is why an AVR holds the voltage almost constant when the load changes.

## Bandwidth and speed

```example Worked example 2: feedback speeds up a first-order system
$G(s) = \dfrac{10}{s + 1}$ is put in a unity negative feedback loop. Compare the open-loop and closed-loop pole and DC gain.
:::given $G = \dfrac{10}{s + 1}$, $H = 1$
:::find closed-loop transfer function
:::step Loop formula.
$T = \dfrac{10/(s + 1)}{1 + 10/(s + 1)} = \dfrac{10}{s + 1 + 10} = \dfrac{10}{s + 11}$
:::step Poles.
open loop: $s = -1$ (time constant 1 s); closed loop: $s = -11$ (time constant $1/11$ s)
:::step DC gains.
open loop $G(0) = 10$; closed loop $T(0) = 10/11 \approx 0.91$
:::answer $\ans{\text{pole moves from } -1 \text{ to } -11:\ 11 \text{ times faster; DC gain falls from 10 to } 0.91}$
Bandwidth (= pole frequency here) rises from 1 to 11 rad/s: gain × bandwidth stays 10 × 1 ≈ 0.91 × 11.
```

## How the exam asks it

- Negative feedback: lowers gain by $1 + GH$; lowers sensitivity ($S_G^T = \frac{1}{1 + GH}$); rejects disturbances; widens bandwidth; may change stability.
- The feedback element itself must be accurate ($S_H^T \approx -1$).
- Open-loop sensitivity is 1.

**Typical GATE-style question:** For $T = G/(1+GH)$ with $GH = 99$, the sensitivity of $T$ to $G$ is (A) 1 (B) 0.1 (C) 0.01 (D) 99. Answer: (C), $S = 1/(1+GH)$.
