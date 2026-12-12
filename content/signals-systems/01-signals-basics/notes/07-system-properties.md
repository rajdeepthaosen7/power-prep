## Why we classify systems

A system is known by its input-output relation, such as $y(t) = x(t)\cos t$. Six yes/no properties tell us a lot about it: does it have **memory**, is it **causal**, **linear**, **time-invariant**, **stable**, **invertible**? Systems that are both linear and time-invariant (**LTI**) are the most important of all: everything from Chapter 2 onwards (convolution, Fourier, Laplace) is built for them.

For each property: the definition, a test you can do in your head, and examples. A table at the end collects the common systems.

## 1. Memory

```definition
A system is **memoryless** (static) if the output at each time depends only on the input at the **same** time. Otherwise it has **memory** (dynamic).

- Memoryless: $y(t) = 5x(t)$, $y(t) = x^2(t)$, $y(t) = x(t)\cos t$; a resistor ($v = Ri$).
- With memory: $y(t) = x(t - 1)$, $y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$; a capacitor, an inductor; $y[n] = x[n] + x[n - 1]$.
```

## 2. Causality

```definition
A system is **causal** if the output at any time depends only on the input at the **present and past** times, never on future input. Every real-time physical system is causal: it cannot react to an input that has not arrived yet.
```

```remember
**Test:** look at every place where $x$ appears. For each argument (the thing inside the bracket of $x$, or the upper limit of an integral of $x$), ask: "is it **≤ t for every t**?"
- $x(t)$, $x(t - 2)$, $\int_{-\infty}^{t} x$: arguments $\le t$, so causal.
- $x(t + 1)$: at $t = 0$ it needs $x(1)$, the future: **non-causal**.
- $x(2t)$: at $t = 1$ it needs $x(2)$: non-causal. (For $t < 0$ it needs the past, but one bad $t$ is enough.)
- $x(-t)$: at $t = -1$ it needs $x(1)$: non-causal.
- $\int_{-\infty}^{5t} x(\tau)\,d\tau$: at $t = 1$ it needs $x$ up to time 5: non-causal.
- $x(\sin t)$: at $t = -\pi$ it needs $x(\sin(-\pi)) = x(0)$, and $0 > -\pi$ is the future: non-causal.
- $x(e^t)$: $e^t > t$ for every $t$ (at $t = 0$: $e^0 = 1 > 0$), so it always needs the future: non-causal.

A memoryless system is always causal.
```

```example Worked example 1: is y(t) = ∫ x(τ) dτ from −∞ to −2t causal?
Test causality of $y(t) = \displaystyle\int_{-\infty}^{-2t} x(\tau)\,d\tau$.
:::given upper limit $-2t$
:::find causal or not
:::step Try a negative time, $t = -1$.
upper limit $= -2 \times (-1) = +2$
$y(-1)$ needs $x$ up to time 2
:::step Compare with the present time.
$2 > -1$: input from the future is needed
:::answer $\ans{\text{non-causal}}$
**Tip:** for integrals, check the upper limit against $t$ at a negative time and at a positive time.
```

## 3. Linearity

```definition
A system is **linear** if it obeys **superposition**, which has two parts:
1. **Additivity:** if $x_1 \to y_1$ and $x_2 \to y_2$, then $x_1 + x_2 \to y_1 + y_2$.
2. **Homogeneity (scaling):** if $x \to y$, then $a\,x \to a\,y$ for every number $a$.

Together: $a\,x_1 + b\,x_2 \to a\,y_1 + b\,y_2$.
```

```remember
**Quick tests**
- **Zero in, zero out:** a linear system must give $y = 0$ for $x = 0$. So $y = 2x + 3$ is **not** linear (it gives 3 for zero input). If this test passes, go on:
- **Look at how $x$ appears:** linear if $x$ appears only to the first power, multiplied by things that do not depend on $x$ (constants or functions of $t$), inside sums, derivatives, integrals or shifts.
- **Not linear:** $x^2$, $\sqrt{x}$, $|x|$, $e^{x}$, $\sin x$, $\max(0, x)$, $x(t)\,x(t - 1)$.

Multiplying by a function of **time** keeps linearity: $y(t) = t\,x(t)$ and $y(t) = x(t)\cos t$ are linear. Changing the time inside $x$ keeps linearity too: $x(2t)$, $x(-t)$, $x(\sin t)$, $x(e^{t})$ are all linear.
```

```example Worked example 2: y(t) = max(0, x(t))
Is $y(t) = \max(0, x(t))$ linear? (It passes positive values and blocks negative ones, like an ideal diode.)
:::given $y = \max(0, x)$
:::find linear or not
:::step Try homogeneity with $a = -1$ and $x(t) = 1$.
$x = 1$ gives $y = \max(0, 1) = 1$
$-x = -1$ gives $\max(0, -1) = 0$
:::step Compare with $a\,y = -1 \times 1 = -1$.
$0 \ne -1$
:::answer $\ans{\text{non-linear}}$
**One counter-example is enough** to prove a system non-linear.
```

## 4. Time invariance

```definition
A system is **time-invariant** if delaying the input only delays the output by the same amount, without changing its shape:
$$\text{if } x(t) \to y(t), \text{ then } x(t - t_0) \to y(t - t_0) \text{ for every } t_0$$
The system behaves the same today as tomorrow. Otherwise it is **time-varying**.
```

```remember
**Test in your head:**
- If $t$ appears **outside** $x(\cdot)$ as a multiplier or coefficient (for example $t\,x(t)$, $x(t)\cos t$, $(-1)^n x[n]$, $t^2\dfrac{d^2y}{dt^2}$), the system is **time-varying**.
- If the argument of $x$ is anything other than $t$ plus a constant (for example $x(2t)$, $x(-t)$, $x(t^2)$, $x(\sin t)$), it is **time-varying**.
- Integrals: $\int_{-\infty}^{t} x(\tau)\,d\tau$ is time-invariant; but $\int_{-\infty}^{t} x(\tau)\cos(3\tau)\,d\tau$ is **time-varying** (the weight $\cos 3\tau$ is tied to clock time).
- Differential equations with **constant** coefficients are time-invariant; with coefficients that depend on $t$, time-varying.
```

**The formal test** (use it when the quick test is unclear): (i) find the output for the delayed input $x(t - t_0)$; (ii) separately delay the original output, $y(t - t_0)$; (iii) if they are equal for every $t_0$, the system is time-invariant.

```example Worked example 3: y(t) = x(2t)
Is $y(t) = x(2t)$ time-invariant?
:::given $y(t) = x(2t)$
:::find TI or not
:::step Feed the delayed input $x_2(t) = x(t - t_0)$. The system replaces $t$ by $2t$ **inside** $x_2$.
$y_2(t) = x_2(2t) = x(2t - t_0)$
:::step Delay the original output by $t_0$ (replace $t$ by $t - t_0$ everywhere).
$y(t - t_0) = x(2(t - t_0)) = x(2t - 2t_0)$
:::step Compare.
$x(2t - t_0) \ne x(2t - 2t_0)$
:::answer $\ans{\text{time-varying}}$
The system squeezes time about $t = 0$, so it cares where "zero" is.
```

```example Worked example 4: a running average with a weight
Is $y(t) = e^{-t}\displaystyle\int_{-\infty}^{t} e^{\tau}x(\tau)\,d\tau$ linear, time-invariant and causal?
:::given $y(t) = e^{-t}\int_{-\infty}^{t} e^{\tau}x(\tau)\,d\tau$
:::find the three properties
:::step Linear: $x$ appears to the first power inside an integral, multiplied by functions of time only.
linear
:::step Causal: the integral stops at $t$.
causal
:::step Time-invariance: take $e^{-t}$ inside the integral.
$y(t) = \int_{-\infty}^{t} e^{-t}e^{\tau}x(\tau)\,d\tau = \int_{-\infty}^{t} e^{-(t - \tau)}x(\tau)\,d\tau$
the weight depends only on the gap $t - \tau$ ("how long ago"), not on clock time
so a delayed input gives the same output delayed: time-invariant
:::answer $\ans{\text{linear, time-invariant and causal}}$
**Lesson:** a factor of $t$ outside an integral does not always mean time-varying; combine it with the inside first. (This is an RC low-pass filter with $RC = 1$ s.)
```

## 5. Stability (BIBO)

```definition
A system is **BIBO stable** (Bounded Input, Bounded Output) if **every** bounded input gives a bounded output. "Bounded" means the size never exceeds some finite number: $|x(t)| \le M < \infty$ for all $t$.

To prove a system **unstable**, one bounded input that gives an unbounded output is enough.
```

```remember
- **Integrator** $y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$: input $u(t)$ (bounded by 1) gives the ramp $t\,u(t)$, which grows without limit: **unstable**. Likewise the **accumulator** $y[n] = \sum_{k=-\infty}^{n} x[k]$ or $x[0] + x[1] + \dots + x[n]$ (input 1 gives $n + 1$).
- $y(t) = x(t)\cos t$: $|y| \le |x| \le M$: stable.
- $y(t) = t\,x(t)$: input 1 gives $t$, unbounded: unstable.
- $y(t) = e^{-|x(t)|}$: $|x| \ge 0$, so $0 < y \le 1$ for **any** input, even an unbounded one: stable.
- An LTI system whose impulse response is $u(t)$ is exactly the integrator: unstable.
```

```example Worked example 5: a weighted sum that stays bounded
Is $y[n] = x[0] + \tfrac12 x[1] + \tfrac14 x[2] + \dots + \tfrac{1}{2^n}x[n]$ BIBO stable?
:::given weights $1, \tfrac12, \tfrac14, \dots$
:::find stable or not
:::step Bounded input: $|x[k]| \le M$ for every $k$.
$|y[n]| \le M\left(1 + \tfrac12 + \tfrac14 + \dots + \tfrac{1}{2^n}\right)$
:::step The bracket is part of a geometric series that never reaches 2.
$1 + \tfrac12 + \tfrac14 + \dots < 2$
:::step So the output is bounded.
$|y[n]| < 2M$
:::answer $\ans{\text{BIBO stable}}$
Without the halving weights ($y[n] = x[0] + \dots + x[n]$), the input $x = 1$ gives $y[n] = n + 1 \to \infty$: unstable.
```

## 6. Invertibility

```definition
A system is **invertible** if different inputs always give different outputs, so the input can be found back from the output (an "inverse system" exists).

- Invertible: $y = 3x$ (inverse $x = y/3$); $y(t) = x(t - 2)$ (inverse: advance by 2); $y(t) = x(2t)$ (inverse: $x(t) = y(t/2)$).
- Not invertible: $y = x^2$ ($x = 2$ and $x = -2$ give the same 4); $y = \dfrac{dx}{dt}$ (a constant added to $x$ is lost); $y[n] = (1 + (-1)^n)\,x[n]$ (every odd-numbered sample is multiplied by 0 and lost).
```

## LTI systems and delays

An **LTI** system is completely described by its **impulse response** $h(t)$, its output when the input is $\delta(t)$ (Chapter 2). One simple fact is needed already:

```remember
A system with impulse response $h(t - \tau)$ is the system $h(t)$ followed by a delay of $\tau$ (its answer to an impulse comes $\tau$ later). So:
- input $x(t)$ into $h(t)$ gives $y(t)$;
- input $x(t - \tau)$ into $h(t)$ gives $y(t - \tau)$ (time invariance);
- input $x(t - \tau)$ into $h(t - \tau)$ gives a further delay: $\fx{y(t - 2\tau)}$.
```

## Properties of common systems

```formula
| System | Memory | Causal | Linear | Time-inv. | Stable |
|---|---|---|---|---|---|
| $y = a\,x(t)$ | no | yes | yes | yes | yes |
| $y = x(t - t_0)$, $t_0 > 0$ | yes | yes | yes | yes | yes |
| $y = x(t + 1)$ | yes | no | yes | yes | yes |
| $y = x(2t)$ | yes | no | yes | no | yes |
| $y = x(-t)$ | yes | no | yes | no | yes |
| $y = x(t)\cos t$ | no | yes | yes | no | yes |
| $y = t\,x(t)$ | no | yes | yes | no | no |
| $y = x^2(t)$ | no | yes | no | yes | yes |
| $y = \int_{-\infty}^{t} x\,d\tau$ | yes | yes | yes | yes | no |
| $y = dx/dt$ | yes* | yes | yes | yes | no |
| $y = \sum_k x(kT)\delta(t - kT)$ (sampler) | no | yes | yes | no | no** |

*A derivative needs values just before $t$, so it counts as having memory. **Its output is made of impulses, which are not bounded.
```

## How the exam asks it

- Memoryless: only $x$ at the same time. Causal: no future input (check every argument and every upper limit at a negative and a positive $t$).
- Linear: zero in, zero out, and $x$ only to the first power (multipliers may depend on $t$).
- Time-invariant: no $t$ outside $x$, argument of $x$ is $t$ + constant, constant coefficients.
- BIBO stable: every bounded input gives a bounded output; integrator and accumulator are unstable.
- Invertible: input can be recovered; $x^2$, $d/dt$ and systems that zero out samples are not.
- $x(t - \tau)$ into $h(t - \tau)$ gives $y(t - 2\tau)$.

**Typical GATE-style question:** The system y(t) = x(t) cos t is (A) linear and time-invariant (B) linear and time-varying (C) nonlinear and time-invariant (D) nonlinear and time-varying. Answer: (B)
