## Two questions before you build anything

Before an engineer builds a filter, an amplifier or a controller, two questions must be answered.

1. **Can it be built to run in real time?** A real circuit cannot react to a voltage that has not arrived yet. A system that would need the future is **non-causal**.
2. **Can it be trusted?** If a sensible, limited input can make the output grow without limit, something will burn, saturate or shake itself apart. Such a system is **unstable**.

Chapter 1 defined both properties for any system, and tested them by looking at the system's equation. For an **LTI** system there is a much faster way: both answers can be read straight off the impulse response $h(t)$. This lesson shows why, using the convolution of lesson 2.

## Causality: the bell cannot ring before it is hit

```definition
**Causal system:** the output at any time depends only on the **present and past** inputs, never on future inputs.
For an LTI system: **causal ⇔ $h(t) = 0$ for $t < 0$** (or $h[n] = 0$ for $n < 0$).
```

**Why the rule follows from convolution.** Use the "flip the impulse response" form of the convolution integral (lesson 2, commutative property):

$$y(t) = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau$$

Here $\tau$ is "how long ago". Split the integral into two parts:
- **$\tau > 0$:** the term uses $x(t - \tau)$, an input from $\tau$ seconds **ago**. That is the past: allowed.
- **$\tau < 0$:** the term uses $x(t - \tau) = x(t + |\tau|)$, an input from $|\tau|$ seconds **in the future**. Not allowed.

The future inputs enter the output only through the values $h(\tau)$ with $\tau < 0$. So:
- if $h(\tau) = 0$ for all $\tau < 0$, the future inputs are multiplied by zero and never affect the output: **causal**;
- if $h(\tau_0) \ne 0$ for even one $\tau_0 < 0$ (more exactly, on some stretch of negative time), then the input $|\tau_0|$ seconds ahead does affect the present output: **non-causal**.

The physical meaning is plain: $h(t)$ is the output when the kick comes at $t = 0$. If $h(t)$ is non-zero for $t < 0$, the system answered **before** it was kicked, like a bell ringing before the hammer lands.

The discrete version is the same argument with the sum $y[n] = \sum_k h[k]\,x[n - k]$: a term with $k < 0$ uses $x[n + |k|]$, a future sample.

![Causal impulse responses start at or after t = 0; a non-causal one has something before t = 0](fig:ss2-causal-h)

```example Which impulse responses are causal?
:::given
$a$ and $T$ are positive numbers. (a) $e^{at}u(t)$ (b) $e^{-a(t - T)}u(t)$ (c) $1 + e^{-at}u(t)$ (d) $e^{-a(t + T)}u(t)$ (e) $e^{-a(t + T)}u(t + T)$
:::find
Which are causal?
:::idea It must not answer before the kick.
:::step (a) $u(t)$ makes it zero for $t < 0$. (It grows for $t > 0$, so it is unstable, but that is a different question.)
causal
:::step (b) $e^{-a(t - T)} = e^{aT}e^{-at}$, a constant times $e^{-at}$; still switched on by $u(t)$
causal
:::step (c) The "1" has no $u(t)$: it is 1 for all negative $t$ too
non-causal
:::step (d) $e^{-a(t + T)} = e^{-aT}e^{-at}$, a constant times $e^{-at}$; switched on by $u(t)$
causal
:::step (e) $u(t + T)$ switches on at $t = -T$, before zero
non-causal
:::answer
Causal: (a), (b), (d). $\ans{\text{Non-causal: (c) and (e)}}$.
Lesson: look only at **where the switch $u(\cdot)$ turns on**; a shift inside the exponential only changes the size.
:::more **A bell must not ring before it is struck.**

**Wrong turns**
- (d): "t + T, so earlier": the exponent only changes the size; the switch is u(t).
- (b): "delayed": also no: only its size is larger.
- Growing = non-causal: two separate questions.

**Values just after 0:** (b) $e^{aT}$, (d) $e^{-aT}$: finite: fine.

**For systems given by an equation:**

| system | causal? |
|---|---|
| y(t) = x(t − 1) | yes |
| y(t) = x(t + 1) | no |
| y(t) = x(−t) | no (t = −1 needs x(1)) |
| y(t) = x(t)·cos(t + 1) | yes (cos is only a known number) |
| y(t) = x(t/2) | no (t = −2 needs x(−1)) |

Look only at the **time inside x**: must be ≤ t for every t.

**Is non-causal useless?** No: with stored data (pictures, music) one may look ahead.
:::remember **h(t) = 0 for t < 0. Look where u(·) switches on.**
```

```remember
- $e^{-at}u(t)$, $e^{at}u(t)$, $e^{-a(t-T)}u(t)$: all zero for $t < 0$ → causal (the second is unstable, but still causal).
- $1 + e^{-at}u(t)$: the "1" exists for $t < 0$ → **non-causal**.
- $y[n] = x[n + 1]$ uses a future input ($h[n] = \delta[n + 1]$, non-zero at $n = -1$) → non-causal.
- $e^{-|t|}$ is non-zero on both sides of 0 → non-causal (but stable).
```

### Causality from the step response

Sometimes the question gives the step response instead. In discrete time, lesson 1 showed

$$s[n] = \sum_{k=-\infty}^{n} h[k], \qquad h[n] = s[n] - s[n - 1]$$

- If $h[k] = 0$ for all $k < 0$, then for any $n < 0$ the running total adds only zeros, so $s[n] = 0$ for $n < 0$.
- If $s[n] = 0$ for all $n < 0$, then for $n < 0$ both $s[n]$ and $s[n - 1]$ are zero, so $h[n] = 0 - 0 = 0$.

The two statements imply each other. (The same holds in continuous time, with the running area and the slope.)

```remember
A discrete LTI system is causal **if and only if** its **step response** is 0 for $n < 0$ (because $h[n] = s[n] - s[n-1]$ and $s[n] = \sum_{k \le n} h[k]$).
```

### A memoryless LTI system

A system **without memory** uses only the present input. In the integral $\int h(\tau)\,x(t - \tau)\,d\tau$, only the term with $\tau = 0$ may survive. A function that is zero everywhere except at one point, yet still has an effect after integration, is an impulse. So $h(t) = k\,\delta(t)$, and then $y(t) = k\,x(t)$: a plain gain. A memoryless system is always causal.

## BIBO stability: is the area under |h| finite?

```definition
**BIBO stable:** every **b**ounded **i**nput gives a **b**ounded **o**utput. "Bounded" means the size never goes above some fixed number: $|x(t)| \le M$ for all $t$, with $M$ finite.
For an LTI system: **stable ⇔ the impulse response is absolutely integrable (summable)**:
$$\int_{-\infty}^{\infty}|h(t)|\,dt < \infty, \qquad \sum_{n=-\infty}^{\infty}|h[n]| < \infty$$
```

"Absolutely integrable" means: draw $|h(t)|$ (flip the negative parts up) and the **total area** under it is a finite number. The rule has two halves, and each has a short reason.

**Half 1: finite area ⇒ stable.** Take any input with $|x| \le M$. The output is a weighted sum of input values, and the size of a sum is never more than the sum of the sizes:

$$|y(t)| = \left|\int h(\tau)\,x(t - \tau)\,d\tau\right| \le \int |h(\tau)|\,|x(t - \tau)|\,d\tau \le M\int|h(\tau)|\,d\tau$$

If the area under $|h|$ is a finite number $A$, then $|y(t)| \le MA$ at every $t$. Bounded.

**Half 2: infinite area ⇒ unstable.** We must find **one** bounded input that gives an unbounded output. Choose the input that is as unkind as possible: at each moment, let $x$ be $+1$ where $h$ is positive and $-1$ where $h$ is negative, lined up so that every term $h(\tau)\,x(t - \tau)$ comes out **positive**. Then

$$y(t) = \int h(\tau)\,x(t - \tau)\,d\tau = \int |h(\tau)|\,d\tau$$

This input never goes above 1 in size, yet the output equals the whole area under $|h|$, which is infinite. So the system is not BIBO stable.

![The worst bounded input: it is +1 where h is positive and -1 where h is negative, so every piece of the output adds up](fig:ss2-worst-input)

Think of $h$ as the "echo strength" of the hall. If the echoes die out fast enough that their total is finite, no amount of steady talking can make the noise grow without limit. If the echoes add up to infinity, then talking steadily (a bounded input) piles up echo upon echo for ever.

![Left: e^(-2t)u(t) has a finite area (0.5), so the system is stable. Right: u(t) has an area that keeps growing, so the integrator is unstable](fig:ss2-abs-area)

```example Is it stable?
:::given
(a) $h(t) = e^{-2t}u(t)$; (b) $h(t) = u(t)$; (c) $h[n] = (0.5)^nu[n]$.
:::find
Stability of each.
:::idea Is the area of |h| finite?
:::step (a) $\int_0^\infty e^{-2t}\,dt = \left[\dfrac{e^{-2t}}{-2}\right]_0^\infty = 0 - \dfrac{1}{-2}$
$= 0.5$ (finite) → stable
:::step (b) $\int_0^\infty 1\,dt$
$= \infty$ → unstable (this is the integrator: a step input gives a ramp)
:::step (c) $\sum_{n=0}^{\infty}(0.5)^n = \dfrac{1}{1 - 0.5}$
$= 2$ (finite) → stable
:::answer
$\ans{\text{(a) stable, (b) unstable, (c) stable.}}$
:::more **A leaking bucket forgets, a tight one never:** the memory of a stable system fades.

**Wrong turns**
- (b): "u(t) is bounded, so stable": h itself bounded is not enough.
- Test with h² or with the end value only.

**Why just ∫|h|?** The worst input is +1 where h is plus and −1 where it is minus: then the output reaches exactly ∫|h|. For (a) at most 0.5 for |x| ≤ 1.

**With poles:** (a) −2 ✓, (b) 0: on the edge ✗, (c) 0.5: inside the unit circle ✓. The same answers.

**Which test when?** h given: area. H(s) given: poles in the left half (and not more zeros than poles). Equation given: characteristic roots.

**Special:** δ(t): stable; its derivative δ′(t) (a differentiator): **not** BIBO: a small quick input gives a huge output. $\cos t\,u(t)$: ✗: input cos t brings it to resonance.
:::remember **∫|h| < ∞ → stable.** An integrator is not.
```

```example Two tempting traps
:::given
(a) $h[n] = 0.9$ for every $n \ge 0$. (b) $h[n] = \dfrac{1}{n}$ for $n \ge 1$ (zero otherwise).
:::find
Stable or not?
:::idea Small values are not enough, there may be endlessly many.
:::step (a) Every value is between 0 and 1, but there are infinitely many of them: $0.9 + 0.9 + 0.9 + \dots$
grows without limit → unstable
:::step (b) $\sum |h| = 1 + \dfrac12 + \dfrac13 + \dfrac14 + \dots$ Group the terms: $\dfrac13 + \dfrac14 > \dfrac12$; $\dfrac15 + \dots + \dfrac18 > \dfrac12$; and so on
an endless supply of halves → $\infty$ → unstable
:::step (b) But its energy $\sum |h|^2 = 1 + \dfrac14 + \dfrac19 + \dots$ is finite (it is $\pi^2/6 \approx 1.64$)
finite energy, yet unstable
:::answer
$\ans{\text{Both are unstable.}}$ Small values are not enough: their **sum of sizes** must be finite. And finite energy ($\sum|h|^2$) is not the test either.
:::more **A tap that drips ever more slowly can still fill any tank,** if it only slows like 1/n.

**Wrong turns**
- "h → 0, so stable": (b) goes to 0 and is still unstable.
- "all values below 1".
- $(0.9)^n$ confused with constant 0.9: $(0.9)^n$: sum 10: stable!

**Which powers are enough?** $1/n^2$: sum 1.64: stable. $1/n$: not. Border at the power 1.

**How slowly does 1/n grow?** ln n: after a million terms only 14: nobody would notice it by trying on a computer: here only thinking helps.

**In time:** $h = \dfrac{1}{1 + t}$: ∫ = ln: unstable; $\dfrac{1}{1 + t^2}$: π/2: stable.

**Practical systems** (with rational H) fade exponentially or not at all: such in-between cases appear only in exam questions.
:::remember **1/n: sum grows without end.**
```

```remember
- An **FIR** system (finite impulse response: $h[n]$ has only a finite number of non-zero values, each finite) is **always stable**, because a finite sum of finite numbers is finite.
- An **IIR** system (infinite impulse response) is stable only if its values die away fast enough for $\sum|h|$ to be finite.
- Causal and stable are **separate** questions: $e^{2t}u(t)$ is causal but unstable; $e^{-|t|}$ is stable but non-causal.
```

## Reading stability from the poles

Most systems in GATE come as a transfer function $H(s)$ (continuous) or a difference equation (discrete). We do not want to find $h$ and integrate every time. The **poles** tell us at once.

### Continuous time

The **poles** of $H(s)$ are the values of $s$ that make its denominator zero (Chapter 5 studies them in full). For a causal system, partial fractions split $H(s)$ into one simple term per pole, $\dfrac{k}{s - p}$, and each such term comes from $k\,e^{pt}u(t)$ in the impulse response (the pair $e^{-at}u(t) \leftrightarrow \dfrac{1}{s + a}$ of lesson 1, with $p = -a$). So $h(t)$ is a sum of terms like $k\,e^{pt}u(t)$, one per pole.

Write the pole as $p = \sigma + j\omega$ (real part $\sigma$, imaginary part $\omega$). Then $|e^{pt}| = e^{\sigma t}$, because $|e^{j\omega t}| = 1$. The area under one term is

$$\int_0^\infty |k|\,e^{\sigma t}\,dt = \begin{cases}\dfrac{|k|}{-\sigma} & \text{finite, if } \sigma < 0\\[2mm] \infty & \text{if } \sigma \ge 0\end{cases}$$

So the impulse response is absolutely integrable exactly when **every pole has a negative real part**: every pole in the **left half** of the $s$-plane. The zeros (values of $s$ that make the numerator zero) only change the sizes $k$ of the terms, never whether a term decays. So **zeros can sit anywhere**.

A simple pole **on** the $j\omega$ axis ($\sigma = 0$) gives a term that neither grows nor dies, such as a steady $\sin\omega_0 t$. The impulse response stays bounded, but its area is infinite, so it is **not BIBO stable**. You can see the danger: feed it the bounded input $\sin\omega_0 t$ at that very frequency and the output grows like $t\sin\omega_0 t$, the way a swing pushed at its own rhythm goes higher and higher. Such a system is called **marginally stable**.

![Where the poles sit decides stability](fig:ss2-poles)

### Discrete time

Take the simple recursion $y[n] = a\,y[n - 1] + x[n]$ and feed it $\delta[n]$, starting at rest. Run it by hand:
- $n = 0$: $y[0] = a\times0 + 1 = 1$;
- $n = 1$: $y[1] = a\times1 + 0 = a$;
- $n = 2$: $y[2] = a\times a = a^2$; and so on.

So $h[n] = a^n u[n]$. The number $a$ here is the **pole** of this system (Chapter 7 finds poles of any difference equation with the $z$-transform). The sum of sizes is the geometric series

$$\sum_{n=0}^{\infty}|a|^n = 1 + |a| + |a|^2 + \dots = \frac{1}{1 - |a|} \quad\text{(finite only when } |a| < 1)$$

In discrete time a pole contributes a term $p^n$ (not $e^{pt}$), and $p^n$ dies only when $|p| < 1$. So the stable region is **inside the unit circle** $|z| < 1$, not the left half-plane.

![A discrete pole p gives the term p^n: inside the unit circle it dies, on the circle it stays, outside it grows](fig:ss2-dt-poles)

```remember
| | Continuous time ($s$-plane) | Discrete time ($z$-plane) |
|---|---|---|
| Causal + stable | all poles in the **left half** ($\text{Re}\,s < 0$) | all poles **inside the unit circle** ($\vert z\vert < 1$) |
| Marginal | simple poles **on the $j\omega$ axis** | simple poles **on** the unit circle |
| Unstable | any pole in the right half, or a repeated pole on the axis | any pole outside, or a repeated pole on the circle |
| Zeros | can be **anywhere**; do not affect stability | anywhere |
```

```example A pole cancelled by a zero
:::given
A causal LTI system: $y[n] - 2a\,y[n-1] + a^2\,y[n-2] = x[n] - a\,x[n-1]$.
:::find
For which $a$ is it unstable?
:::idea Cancel first, then look at the pole.
:::step Let $D$ stand for "delay by one sample" ($D\,y[n] = y[n-1]$, $D^2y[n] = y[n-2]$). The $y$ side is $(1 - 2aD + a^2D^2)\,y$, and the bracket factorises
$1 - 2aD + a^2D^2 = (1 - aD)^2$
:::step The $x$ side is
$(1 - aD)\,x$
:::step One factor $(1 - aD)$ cancels: the system is the same as
$y[n] - a\,y[n-1] = x[n]$
:::step So $h[n] = a^n u[n]$, pole at $a$. Stable only if
$|a| < 1$
:::answer
Unstable for $\ans{|a| \ge 1}$. Always cancel common factors first; here the cancellation leaves a single pole at $a$.
:::more **A mistake crossed out by its opposite:** from outside one sees only what is left.

**In z:** $H = \dfrac{1 - az^{-1}}{(1 - az^{-1})^2} = \dfrac{1}{1 - az^{-1}}$ ✓.

**Wrong turns**
- |a| > 1 only: at |a| = 1: h = 1, 1, 1: also unstable.
- Double pole at a: h with n·aⁿ.
- |2a| < 1.

**A deeper question:** is a cancelled pole harmless? For the output from the input yes (BIBO); inside the system the hidden part may still run away if it is disturbed: "internal stability". With $\dfrac{s - 1}{(s - 1)(s + 2)}$ the transfer function looks fine, but the system has an unstable mode that is not controllable or not observable: this is asked in state space.

**For |a| < 1** end of the step response: $\dfrac{1}{1 - a}$.

**Test with numbers:** a = 0.5: h: 1, 0.5, 0.25: from the original equation: y[0] = 1; y[1] = 2·0.5·1 − 0.5 = 0.5 ✓.
:::remember **aⁿu[n]: stable for |a| < 1.**
```

```watchout
- "All poles within $|s| = 1$" is **wrong** for continuous time; a pole at $s = -10$ is outside that circle but stable. The unit circle rule belongs to the $z$-plane.
- Causal does **not** mean stable, and stable does not mean causal.
- An **FIR** system (finite-length $h[n]$ with finite values) is **always stable**.
- $0 < |h[n]| < 1$ for all $n$ does **not** guarantee stability ($h[n] = 0.9$ for all $n \ge 0$ sums to infinity).
- The test is $\sum|h| < \infty$, not $\sum h < \infty$ and not $\sum |h|^2 < \infty$. Positive and negative values must not be allowed to cancel.
```

## Memory and invertibility (quick)

```definition
- **Memoryless:** output depends only on the present input. For an LTI system this forces $h(t) = k\,\delta(t)$ (a plain gain).
- **Invertible:** a second system can recover the input from the output. For LTI systems: there is an $h_{inv}$ with $h * h_{inv} = \delta$ (the cascade is a plain wire).
```

Why $h * h_{inv} = \delta$: putting the inverse after the system must give back $x$, so the cascade must have impulse response $\delta$ (the "do nothing" system of lesson 2).

```example Undoing an echo
:::given
An echo system $h[n] = \delta[n] + 0.5\,\delta[n - 1]$, that is $y[n] = x[n] + 0.5\,x[n-1]$.
:::find
Check that $h_{inv}[n] = (-0.5)^n u[n]$ undoes it.
:::idea To take away an echo, subtract it, then the echo of the echo, and so on.
:::step $h * h_{inv}$: the first part of $h$ gives $h_{inv}$ itself; the second gives $0.5\,h_{inv}[n - 1]$
$(-0.5)^n u[n] + 0.5\,(-0.5)^{n-1}u[n-1]$
:::step At $n = 0$ only the first term exists
$(-0.5)^0 = 1$
:::step For $n \ge 1$: $0.5\times(-0.5)^{n-1} = -(-0.5)\times(-0.5)^{n-1}$
$= -(-0.5)^n$
:::step So the two terms cancel for $n \ge 1$
$(-0.5)^n - (-0.5)^n = 0$
:::answer
$h * h_{inv} = \delta[n]$ ✓. The inverse is IIR but stable ($|-0.5| < 1$). Other inverse pairs: a delay $\delta(t - 2)$ is undone by an advance $\delta(t + 2)$ (non-causal); an integrator $u(t)$ is undone by a differentiator.
:::more **Taking off a shoe:** what was put on last goes first; for each echo one subtracts its echo.

**Wrong turns**
- $h_{inv} = \delta[n] - 0.5\delta[n - 1]$: leaves a rest of −0.25 at n = 2.
- $\dfrac{1}{h[n]}$ sample by sample.

**In z:** $\dfrac{1}{1 + 0.5z^{-1}}$: pole at −0.5 ✓ at once.

**As an equation:** $x[n] = y[n] - 0.5x[n - 1]$: "take the received signal and subtract half of the last corrected one": one line of program: used in telephones and modems (equaliser).

**When is it impossible?** If the echo is **louder** than the original: $1 + 2z^{-1}$: pole at −2: the causal inverse runs away. So: a system can be undone stably only if its zeros lie inside the unit circle ("minimum phase"). In continuous time: zeros in the left half.

**And never** if the system wipes something out completely (y = 0 for some input): what is lost cannot come back.
:::remember **h * h_inv = δ.**
```

## How the exam asks it

```remember
- Causal: $h(t) = 0$ for $t < 0$; look at where the switch $u(\cdot)$ turns on.
- Discrete causal ⇔ step response $s[n] = 0$ for $n < 0$.
- BIBO stable: $\int |h(t)|\,dt < \infty$ (discrete: $\sum |h[n]| < \infty$). Reason: $|y| \le M\int|h|$, and the worst bounded input reaches $\int|h|$.
- FIR → always stable. $u(t)$ (integrator) → unstable.
- Causal LTI is stable when all poles of $H(s)$ are in the left half-plane (discrete: inside $|z| = 1$). Zeros do not matter.
- Memoryless: $h(t) = k\,\delta(t)$. Invertible: $h * h_{inv} = \delta$.
```

**Typical GATE-style question:** A system with impulse response h(t) = e^{2t}u(t) is (A) causal and stable (B) causal and unstable (C) non-causal and stable (D) non-causal and unstable. Answer: (B)
