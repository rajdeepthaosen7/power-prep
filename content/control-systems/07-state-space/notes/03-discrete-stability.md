## Why discrete time?

Most controllers today are small computers. A computer cannot watch a signal all the time. It **reads** the plant (a motor's speed, a tank's level) once every $T$ seconds, does a sum, sends out a new command, and waits for the next reading. Between two readings it is blind.

Think of a nurse who checks a patient's temperature once every hour. The temperature changes smoothly all the time, but the chart only has one dot per hour. That list of dots is all the nurse can work with.

![Top: a smooth signal and its samples every T seconds. Bottom: a computer control loop with a sampler and a hold](fig:ct7-sampled)

```definition
- **Sampling time** $T$ (s): the gap between two readings. A sampler that reads 100 times a second has $T = 0.01$ s.
- **Sampled signal** $x[k] = x(kT)$: the list of readings, numbered $k = 0, 1, 2, \ldots$ (square brackets mean "the $k$-th sample", not a time in seconds).
- **Hold:** keeps the computer's last command steady until the next one, so the plant always gets a voltage.
```

Such a system is called a **discrete-time** (or **sampled-data**) system. The question of this topic: when is it stable, and why is the rule different from the continuous rule "poles in the left half"?

## The computer's rule: a difference equation

A continuous system obeys a **differential** equation ("how fast is it changing now?"). A discrete system obeys a **difference** equation ("what is the next value, given the present and past values?").

**Example 1: a cooling cup, read once a minute.** Suppose each minute the tea loses half of its excess heat. If $y[k]$ is the excess temperature at minute $k$:

$$y[k + 1] = 0.5\,y[k]$$

Start at $y[0] = 8$ °C: then 4, 2, 1, 0.5, … It dies away.

**Example 2: money in a bank at 1 % a month.** $y[k + 1] = 1.01\,y[k]$. Start with 1000: then 1010, 1020.1, … It grows for ever.

Both have the form $y[k + 1] = a\,y[k]$. Apply it again and again:

$$y[1] = a\,y[0], \quad y[2] = a\,y[1] = a^2y[0], \quad \ldots, \quad y[k] = a^k\,y[0]$$

So everything depends on what happens to $a^k$ as $k$ grows:

| $a$ | sequence $a^k$ (from $y[0] = 1$) | behaviour |
|---|---|---|
| 0.5 | 1, 0.5, 0.25, 0.125, … | dies away |
| −0.5 | 1, −0.5, 0.25, −0.125, … | dies away, flipping sign |
| 1 | 1, 1, 1, 1, … | stays (marginal) |
| −1 | 1, −1, 1, −1, … | flips for ever (marginal) |
| 1.2 | 1, 1.2, 1.44, 1.73, … | grows |
| −1.2 | 1, −1.2, 1.44, −1.73, … | grows, flipping sign |

**The sign of $a$ does not decide stability here; its size does.** A negative $a$ only makes the sequence flip. The sequence dies away exactly when $|a| < 1$. Compare the continuous case, where $e^{at}$ dies when $a < 0$. This one difference is the whole story of this topic.

```formula
First order: $y[k + 1] = a\,y[k] \ \Rightarrow\ y[k] = a^ky[0]$
Stable (dies away) $\Leftrightarrow |a| < 1$; marginal if $|a| = 1$; unstable if $|a| > 1$.
```

## Second order: the characteristic equation

Take $y[k + 2] + a_1y[k + 1] + a_0y[k] = 0$. In the first-order case the answer was a power, so try $y[k] = r^k$ (for some number $r$):

$$r^{k + 2} + a_1r^{k + 1} + a_0r^k = r^k\left(r^2 + a_1r + a_0\right) = 0$$

This works when $r^2 + a_1r + a_0 = 0$. That quadratic is the **characteristic equation**. Its two roots $r_1$, $r_2$ give two **modes** $r_1^k$ and $r_2^k$, and the general response is $c_1r_1^k + c_2r_2^k$. Each mode must die away, so **each root must have $|r| < 1$**.

What if the roots are complex, $r = \rho\angle\pm\theta$ (size $\rho$, angle $\theta$)? Raising to the power $k$ multiplies sizes and adds angles: $r^k = \rho^k\angle\pm k\theta$. So the response turns by $\theta$ every step (an oscillation) while its size goes as $\rho^k$. Again it dies away only if $\rho = |r| < 1$.

```example A second-order sequence
:::given
$y[k + 2] - 1.1y[k + 1] + 0.3y[k] = 0$, $y[0] = 1$, $y[1] = 1$.
:::find
The roots, the verdict, and the first few values as a check.
:::idea Each step multiplies by r. If |r| < 1 it shrinks.
:::step Characteristic equation
$r^2 - 1.1r + 0.3 = 0$
:::step Two numbers with sum 1.1 and product 0.3
$r = 0.5,\ 0.6$
:::step Both have size below 1
stable
:::step $y[2] = 1.1\times1 - 0.3\times1$
$0.8$
:::step $y[3] = 1.1\times0.8 - 0.3\times1$
$0.88 - 0.3 = 0.58$
:::step $y[4] = 1.1\times0.58 - 0.3\times0.8$
$0.638 - 0.24 = 0.398$
:::answer
$\ans{\text{stable}}$: roots 0.5 and 0.6, both inside $|r| < 1$, and the values 1, 1, 0.8, 0.58, 0.398 are indeed shrinking ✓.
:::more **Money that shrinks each year** to a share of the year before.

**Wrong turns**
- Roots must be negative: that is continuous time ✓: the main mix-up.
- −0.5, −0.6.
- "1, 1: does not shrink: unstable": the start is not the end.

**Formula:** A + B = 1 and 0.6A + 0.5B = 1 give A = 5, B = −4: y[k] = 5(0.6)^k − 4(0.5)^k ✓: 1, 1, 0.8.

**Jury:** 0.3 < 1; 1 − 1.1 + 0.3 = 0.2 > 0; 2.4 > 0 ✓.

**What patterns do roots give?** positive: smooth; negative: flips; complex: swings.

**r = 1:** stays; **r = 1.1:** grows 10% per step.

**Computer programs** for Euler's method are such sequences: stability of the method = |1 + hλ| < 1 ✓ link.
:::remember **Discrete: stable inside the unit circle.**
```

## Just enough z-transform

Writing $r^k$ by hand works, but exams speak in the language of the **z-transform**, so we need a little of it. For a sequence $x[k]$ ($k = 0, 1, 2, \ldots$):

```definition
**z-transform:** $X(z) = \displaystyle\sum_{k = 0}^{\infty}x[k]\,z^{-k} = x[0] + x[1]z^{-1} + x[2]z^{-2} + \ldots$
$z$ is a complex number. Each power $z^{-k}$ is a "label" that marks the sample taken at step $k$.
```

The one property we need is the **shift**. Move the whole sequence one step earlier, $x[k + 1]$:

$$\sum_{k = 0}^{\infty}x[k + 1]z^{-k} = z\sum_{k = 0}^{\infty}x[k + 1]z^{-(k + 1)} = z\big(X(z) - x[0]\big)$$

(the sum after $z$ is $X(z)$ with its first term missing). With zero starting values this is just $zX(z)$. So:

```formula
$$\mathcal Z\{x[k + 1]\} = zX(z) - z\,x[0], \qquad \mathcal Z\{x[k - 1]\} = z^{-1}X(z)$$
**Multiply by $z$ = one step ahead; multiply by $z^{-1}$ = one step of delay** (one memory cell in the computer).
```

Now transform $y[k + 1] = a\,y[k] + b\,u[k]$ (starting at rest): $zY = aY + bU$, so

$$H(z) = \frac{Y(z)}{U(z)} = \frac{b}{z - a}$$

The **pole** is at $z = a$: exactly the number that multiplies each step. For any order, the denominator of $H(z)$ is the characteristic polynomial, and **the poles are the roots $r$** we met above. In the $z$-plane, "$|r| < 1$" means **inside the circle of radius 1**, the **unit circle**.

```formula
**Stability of a causal discrete-time system:** all poles of $H(z)$ (all roots of the characteristic equation) must lie **inside the unit circle**, $|z| < 1$.
- Simple poles **on** the circle (none outside): marginally stable.
- Any pole outside, or a repeated pole on the circle: unstable.
(For a system that is not causal, the general rule is: the region of convergence of $H(z)$ must contain the unit circle; see the z-transform topic in Signals and Systems.)
```

If the equation is written with delays, like $y[k] - 0.5y[k - 1] = u[k]$, you get $H(z) = \dfrac{1}{1 - 0.5z^{-1}}$. Multiply top and bottom by $z$: $H(z) = \dfrac{z}{z - 0.5}$, pole at 0.5.

**State space in discrete time.** The same works with matrices. A computer model is $x[k + 1] = Ax[k] + Bu[k]$; with no input, $x[k] = A^kx[0]$. Along an eigenvector, $A^kv = \lambda^kv$, so each mode is $\lambda^k$, and the test is **every eigenvalue of $A$ has $|\lambda| < 1$** (roots of $\det(zI - A) = 0$). Compare: for $\dot x = Ax$ the test was "negative real parts".

```example A system cancels a pole
:::given
A causal system: $y[k] - 2a\,y[k - 1] + a^2y[k - 2] = u[k] - a\,u[k - 1]$. It is known to be **unstable**.
:::find
What must be true of $a$?
:::idea Cancel first, then look at what is left.
:::step Transform (each delay gives $z^{-1}$)
$H(z) = \dfrac{1 - az^{-1}}{1 - 2az^{-1} + a^2z^{-2}}$
:::step Multiply top and bottom by $z^2$
$\dfrac{z(z - a)}{z^2 - 2az + a^2} = \dfrac{z(z - a)}{(z - a)^2}$
:::step Cancel one $(z - a)$
$H(z) = \dfrac{z}{z - a}$: one pole at $z = a$
:::step Unstable means this pole is on or outside the circle
$|a| \ge 1$
:::answer
$\ans{|a| \ge 1}$. Always cancel common factors first; here the double pole and the single pole give the same condition, but in general they need not.
:::more **Two locks on the door, one key already turned.**

**Wrong turns**
- |a| < 1.
- a > 1: negative a forgotten ✓.
- |a| > 1 only: at |a| = 1 not BIBO stable: also "unstable" in this sense ✓.

**Check by impulse:** h[k] = aᵏ ✓: 1, 2a − a = a, 2a² − a² = a² ✓.

**What is hidden?** The second pole at a: same place, so no difference for the verdict; if they were different, the hidden one would matter inside ✓.

**Why is one written so complicated?** To see if one cancels.

**Final word for causal systems:** all poles strictly inside.

**If a = 0.5:** sum of h = 2: stable.

**a = 1:** the running sum: u = step → ramp ✓: bounded in, unbounded out.

**Same trick** in continuous time: (s + 1)/(s + 1)².
:::remember **Pole at a: unstable if |a| ≥ 1.**
```

## Why the unit circle? The map $z = e^{sT}$

The continuous world says "left half of the $s$-plane". The discrete world says "inside the unit circle". They must be the same rule in two languages. Here is the link.

A continuous mode is $e^{st}$. Sample it at $t = kT$:

$$e^{s(kT)} = \left(e^{sT}\right)^k$$

That is a discrete mode $z^k$ with

```formula
$$z = e^{sT}$$
A continuous pole at $s$ becomes a discrete pole at $z = e^{sT}$ after sampling every $T$ seconds.
```

Now write $s = \sigma + j\omega$ ($\sigma$ = real part in 1/s, $\omega$ = frequency in rad/s). Then

$$z = e^{\sigma T}\cdot e^{j\omega T}, \qquad |z| = e^{\sigma T}, \qquad \angle z = \omega T$$

The **real part** of $s$ sets the **size** of $z$; the **frequency** sets the **angle**. And:
- $\sigma < 0$ (left half) gives $e^{\sigma T} < 1$: **inside** the circle.
- $\sigma = 0$ (the $j\omega$ axis) gives $|z| = 1$: **on** the circle.
- $\sigma > 0$ (right half) gives $|z| > 1$: **outside**.

![The map z = e^(sT): the left half s-plane goes inside the unit circle, the j-omega axis onto the circle](fig:ct7-s-to-z)

Some landmarks worth knowing:
- $s = 0$ (a constant) → $z = e^0 = 1$.
- $s$ far to the left (a very fast decay) → $z$ near 0. A pole at $z = 0$ dies in a single step (a **deadbeat** response).
- Walk up the $j\omega$ axis from $\omega = 0$ to $\omega = \pi/T$: the angle $\omega T$ goes from 0 to $\pi$, so $z$ walks round the upper half of the circle from $+1$ to $-1$. The lower half of the axis gives the lower half of the circle.
- A vertical line $\sigma = -a$ (all poles with the same decay rate) becomes a circle of radius $e^{-aT}$.
- Frequencies $\omega$ and $\omega + 2\pi/T$ land on the **same** $z$: after sampling they look identical (this is **aliasing**). So only the strip $-\pi/T < \omega < \pi/T$ maps one-to-one onto the plane.

```example Mapping single poles
:::given
$T = 0.1$ s. Continuous poles: (a) $s = -10$; (b) $s = +5$.
:::find
The matching $z$ poles and their verdict.
:::idea The left half-plane is wrapped up into the circle.
:::step (a) $sT = -10\times0.1$
$-1$
:::step (a) $z = e^{-1}$
$0.368$, inside the circle
:::step (b) $sT = 5\times0.1$
$0.5$
:::step (b) $z = e^{0.5}$
$1.65$, outside the circle
:::answer
(a) $\ans{z = 0.368}$, stable; (b) $\ans{z = 1.65}$, unstable. The verdicts agree with the $s$-plane, as they must.
:::more **A globe rolled up:** west (stable) comes inside the circle.

**Wrong turns**
- 1 + sT = 0: Euler: differs strongly here ✓.
- z = −1 for sT = −1.
- Sign: e^(−0.5).

**Table (T = 0.1)**

| s | z |
|---|---|
| −1 | 0.905 |
| −10 | 0.368 |
| −50 | 0.0067 |
| 0 | 1 |
| +5 | 1.65 |

✓.

**Sampling choice:** pole −10: τ = 0.1 s = T: rather coarse: better T = τ/10 → z = 0.905 ✓: good digital poles lie between 0.8 and 0.95.

**Per sample** (b) grows 65%.

**Backward:** z = 0.5, T = 0.1: s = ln 0.5/0.1 = −6.93 ✓.

**z on the negative axis:** no real s gives it: only s = σ ± jπ/T.

**Zero-order hold:** G = 10/(s + 10): 0.632/(z − 0.368) ✓ same pole.
:::remember **z = e^(sT).**
```

```example Mapping a complex pair
:::given
$T = 0.2$ s, $s = -3.466 \pm j7.854$.
:::find
$z$.
:::idea The real part gives the size, the imaginary part the angle.
:::step Size: $e^{\sigma T}$ with $\sigma T = -3.466\times0.2$
$e^{-0.693} = 0.5$
:::step Angle: $\omega T = 7.854\times0.2$
$1.571$ rad $= 90^\circ$
:::step $z = 0.5\angle\pm90^\circ$
$z = \pm j0.5$
:::answer
$\ans{z = \pm j0.5}$: inside the circle (stable), and the response turns by a quarter turn per sample (a decaying oscillation that repeats every 4 samples).
:::more **A spiral staircase:** each step a quarter turn and half the height.

**Wrong turns**
- Angle 7.854 rad.
- e^(−3.466) = 0.031.
- 1.571 as degrees.

**Values:** 1, 0, −0.25, 0, 0.0625 ✓ (cos type).

**Where do the numbers come from?** ln 2/0.2 = 3.466; (π/2)/0.2 = 7.854 ✓: made backward from z = ±j0.5.

**Damping:** ω_n = 8.58; ζ = 0.40 ✓: in continuous time a clear swing; with only 4 samples per turn hardly to be recognised.

**Another s with the same z:** −3.466 ± j(31.4 − 7.854) = ±j23.56 ✓: aliasing: so from z one never knows s for sure.

**Difference equation:** y[k + 2] + 0.25y[k] = 0 ✓.

**For 10 samples per turn:** T = 0.08: z = 0.758∠36°.

**Lines of equal ζ** are spirals in the z-plane.
:::remember **|z| = e^(σT), ∠z = ωT.**
```

## Pole positions and the sequences they give

Put the poles in the $z$-plane and read the response from them. The size $|z|$ says "shrink, stay or grow"; the angle says "steady, flip each step, or rotate".

![Eight pole positions in the z-plane and the sequence each one gives](fig:ct7-z-poles)

```remember
| Pole | Sequence | Verdict |
|---|---|---|
| real, $0 < z < 1$ | shrinks smoothly | stable |
| real, $-1 < z < 0$ | shrinks, flipping sign each step | stable |
| $z = 0$ | gone after one step (deadbeat) | stable |
| $z = 1$ | constant (like $s = 0$, an integrator) | marginal |
| $z = -1$ | $+1, -1, +1, \ldots$ for ever | marginal |
| complex inside | decaying oscillation | stable |
| complex on the circle | steady oscillation | marginal |
| outside, or repeated on the circle | grows (e.g. double pole at 1 gives $k$) | unstable |
```

**Two facts about BIBO stability** (bounded input gives bounded output; it needs $\sum|h[k]|$ finite):
- An **FIR** system (finite impulse response), like $y[k] = u[k] + u[k - 1] + u[k - 2]$, has $H(z) = \dfrac{z^2 + z + 1}{z^2}$: all its poles are at $z = 0$. It is **always stable**.
- A **marginally stable** system is **not** BIBO stable. The accumulator $y[k] = y[k - 1] + u[k]$ has its pole at $z = 1$; feed it a unit step (bounded) and the output is 1, 2, 3, … (unbounded).

## Testing stability without finding the roots

### Test 1: just find the roots (first order, or a quadratic that factors)

```example Factor first
:::given
$z^3 - 0.2z^2 - 0.25z + 0.05 = 0$.
:::find
Is the system stable?
:::idea Look for pairs before you use a big method.
:::step Group the terms in pairs
$z^2(z - 0.2) - 0.25(z - 0.2)$
:::step Take out $(z - 0.2)$
$(z - 0.2)(z^2 - 0.25)$
:::step Roots
$z = 0.2,\ +0.5,\ -0.5$
:::answer
$\ans{\text{stable}}$: all three roots have size below 1.
:::more **Look for the hidden pair before you call the heavy machine.**

**Wrong turns**
- Roots tested for the left half plane ✓: +0.5 is fine here.
- Only the constant 0.05 looked at.
- Sign: −0.25(z − 0.2) ✓.

**Jury's first tests:** F(1) = 0.6 > 0; −F(−1) = −(−1 − 0.2 + 0.25 + 0.05) = 0.9 > 0; |0.05| < 1 ✓; for third order one more row: |a₀² − 1| > |a₀a₂ − a₁|: 0.9975 > 0.24 ✓.

**Signs for odd order:** F(−1) must be negative ✓: trap.

**Slowest part:** ±0.5: together 0.5ᵏ.

**Product of the roots** = −0.05 ✓.

**Numbers for grouping:** ratio of first two (0.2) = ratio of last two (0.05/0.25 = 0.2) ✓: this tells at once whether it works.

**In the s-plane** the same trick: s³ + 2s² + 9s + 18 = (s + 2)(s² + 9).
:::remember **All |z| < 1.**
```

### Test 2: the Jury conditions for a second-order equation

For $F(z) = z^2 + a_1z + a_0$ with roots $r_1$, $r_2$, recall $r_1r_2 = a_0$ and $r_1 + r_2 = -a_1$. We want both roots inside the circle. Three conditions do it, and each has a reason.

1. **$|a_0| < 1$.** $a_0$ is the product of the roots. If both sizes are below 1, so is the size of their product. For a complex pair, $r_1r_2 = |r|^2$, so this condition says exactly $|r| < 1$.
2. **$F(1) > 0$, that is $1 + a_1 + a_0 > 0$.**
3. **$F(-1) > 0$, that is $1 - a_1 + a_0 > 0$.**

Why conditions 2 and 3? For real $z$, $F(z)$ is an upward-opening parabola: it is **negative only between its two roots**. If both roots are real and lie between −1 and +1, then the points $z = 1$ and $z = -1$ are outside the roots, where the parabola is positive: so $F(1) > 0$ and $F(-1) > 0$. If a root has escaped past $+1$ (or past $-1$), that point now lies between the roots and $F$ turns negative there. If the roots are complex, the parabola never crosses zero, so both values are positive anyway and condition 1 does the work.

(Going the other way: if all three hold and the roots are real, they cannot both be beyond $+1$ or both beyond $-1$, because then their product would exceed 1. So they are both inside. For GATE, the three conditions are the test.)

```formula
**Jury conditions,** $F(z) = z^2 + a_1z + a_0$: both roots inside $|z| = 1$ $\Leftrightarrow$
$$|a_0| < 1, \qquad F(1) = 1 + a_1 + a_0 > 0, \qquad F(-1) = 1 - a_1 + a_0 > 0$$
If the $z^2$ coefficient is $a_2 > 0$ instead of 1: $|a_0| < a_2$, $F(1) > 0$, $F(-1) > 0$.
For order $n$ the first conditions are $F(1) > 0$, $(-1)^nF(-1) > 0$, $|a_0| < a_n$; the full Jury table adds more rows (beyond GATE level: use the bilinear method below instead).
```

Drawn on a graph of $a_1$ across and $a_0$ up, the three conditions cut out a triangle. Every stable second-order system sits inside it.

![The stability triangle for z-squared + a1 z + a0: the three Jury conditions are its three sides](fig:ct7-jury-triangle)

```example Jury: a stable one
:::given
$x[k + 1] = Ax[k]$ with $A = \begin{bmatrix}0 & 1\\ -0.5 & 1\end{bmatrix}$.
:::find
Stability.
:::idea Three quick tests for second order.
:::step $\det(zI - A) = z(z - 1) - (1)(-0.5)$
$z^2 - z + 0.5$, so $a_1 = -1$, $a_0 = 0.5$
:::step $|a_0| < 1$?
$0.5 < 1$ ✓
:::step $F(1) = 1 - 1 + 0.5$
$0.5 > 0$ ✓
:::step $F(-1) = 1 + 1 + 0.5$
$2.5 > 0$ ✓
:::answer
$\ans{\text{stable}}$. Check: the roots are $0.5 \pm j0.5$, of size $\sqrt{0.25 + 0.25} = 0.707 < 1$ ✓.
:::more **Three quick questions at the gate:** all three must be answered with yes.

**Wrong turns**
- Continuous rule: a₁ = −1 negative: "unstable" ✓.
- det with signs.
- Only |a₀| tested.

**Meaning of the three:** |a₀| < 1: product of the roots (for a complex pair: size²); F(1) > 0: none beyond +1; F(−1) > 0: none beyond −1 ✓.

**Size** √0.5 = 0.707; **angle** 45°: 8 samples per turn ✓.

**For complex roots** the first test alone decides ✓.

**Values from [1; 0]:** 1, 0, −0.5, −0.5, −0.25, 0 ✓ shrinking.

**Trace 1, determinant 0.5** ✓: F(z) = z² − (trace)z + det.

**Triangle:** corners (−2, 1), (2, 1), (0, −1) in the (a₁, a₀) plane ✓: point (−1, 0.5) inside.

**Settling:** 0.707ᵏ = 0.02: 11 steps.
:::remember **|a₀| < 1, F(1) > 0, F(−1) > 0.**
```

```example Jury: an unstable one
:::given
$F(z) = z^2 - 2.5z + 1$.
:::find
Stability.
:::idea One failed test is enough.
:::step $|a_0| < 1$?
$|1| = 1$, not less than 1 ✗
:::step $F(1) = 1 - 2.5 + 1$
$-0.5 < 0$ ✗
:::answer
$\ans{\text{unstable}}$. $F(1) < 0$ says a root has passed $+1$. Indeed $F(z) = (z - 2)(z - 0.5)$: one root at 2.
:::more **A chain is as weak as its weakest link.**

**Wrong turns**
- 0.5 is inside, so stable.
- Discriminant.
- |a₀| = 1 accepted.

**a₀ = 1 with real roots:** roots p and 1/p: one always outside ✓; with complex roots: both on the circle: marginal.

**Example of the second:** z² − z + 1: roots at ±60°: swings for ever.

**What does the sequence do?** 2ᵏ: 1000 times after 10 steps.

**Save it by feedback?** Yes, if controllable.

**Quick for sum/product:** 2.5 and 1: 2 and 0.5 ✓.

**Order of testing:** F(1) first: just the sum of the coefficients ✓: 3 seconds; then F(−1); then a₀.

**Reciprocal polynomial** (1, −2.5, 1 reads the same backward): always p and 1/p ✓: appears in digital filter design.
:::remember **F(1) < 0: a root beyond +1.**
```

```example Range of a gain
:::given
$F(z) = z^2 + Kz + 0.5$.
:::find
The values of $K$ for stability.
:::idea Each test gives a border for K.
:::step $|a_0| = 0.5 < 1$
holds for every $K$
:::step $F(1) = 1 + K + 0.5 > 0$
$K > -1.5$
:::step $F(-1) = 1 - K + 0.5 > 0$
$K < 1.5$
:::answer
$\ans{-1.5 < K < 1.5}$. In the triangle picture: $a_0 = 0.5$ is a horizontal line, and it crosses the two sloping sides at $a_1 = \pm1.5$ ✓.
:::more **A corridor between two walls.**

**Wrong turns**
- K < 1.5 only.
- |K| < 2: limit for a₀ = 1 ✓.
- Edges included.

**What happens at the walls?** K = 1.5: roots −1 and −0.5: flips for ever; K = −1.5: +1 and 0.5: stays ✓.

**When complex?** K² < 2: |K| < 1.41: then size always 0.707 ✓: only beyond do they become real and one runs to the wall.

**General:** |a₁| < 1 + a₀ and |a₀| < 1 ✓: the whole Jury for second order in one line.

**a₀ unknown, a₁ = −1:** 0 < a₀ < 1.

**Fastest settling:** smallest largest root: at the double root |K| = 1.41 or anywhere in between: 0.707 ✓ all equal.

**Continuous relative:** s² + Ks + 0.5: K > 0, no upper wall: digital loops always have one ✓.
:::remember **−(1 + a₀) < K < 1 + a₀.**
```

### Test 3: the bilinear transform, so that Routh can be used
<!-- gate: skip -->

The Routh array (Chapter 3) counts roots in the **left half** of a plane. It knows nothing about circles. So we change variables so that the inside of the circle becomes a left half:

```formula
**Bilinear transform:** $$w = \frac{z - 1}{z + 1} \qquad\Leftrightarrow\qquad z = \frac{1 + w}{1 - w}$$
Inside $|z| = 1$ ↔ left half of the $w$-plane; the circle ↔ the imaginary axis.
```

**Why it works.** Put a point of the circle, $z = e^{j\theta}$, into $w$. Take out $e^{j\theta/2}$ from top and bottom:

$$w = \frac{e^{j\theta} - 1}{e^{j\theta} + 1} = \frac{e^{j\theta/2} - e^{-j\theta/2}}{e^{j\theta/2} + e^{-j\theta/2}} = \frac{2j\sin(\theta/2)}{2\cos(\theta/2)} = j\tan\frac{\theta}{2}$$

Purely imaginary: the circle lands on the imaginary axis. And the centre $z = 0$ goes to $w = -1$, in the left half. So the whole inside of the circle goes to the left half.

![The bilinear map: the inside of the unit circle becomes the left half of the w-plane](fig:ct7-bilinear)

**The recipe:** put $z = \dfrac{1 + w}{1 - w}$ into $F(z)$, multiply through by $(1 - w)^n$ to clear the fractions, and apply Routh to the polynomial in $w$.

For a general quadratic this gives a neat result. With $z = (1 + w)/(1 - w)$ and multiplying by $(1 - w)^2$:

$$(1 + w)^2 + a_1(1 + w)(1 - w) + a_0(1 - w)^2 = (1 - a_1 + a_0)w^2 + 2(1 - a_0)w + (1 + a_1 + a_0)$$

For a second-order polynomial, Routh just asks for all coefficients to have the same sign: $F(-1) > 0$, $1 - a_0 > 0$, $F(1) > 0$. Adding the first and last gives $2 + 2a_0 > 0$, so $a_0 > -1$ as well. These are **exactly the Jury conditions**, found a second way.

```example Bilinear by hand
:::given
$F(z) = z^2 - z + 0.5$.
:::find
The $w$-polynomial and the verdict.
:::idea The circle is bent back into a half-plane; then Routh works again.
:::step Put $z = \dfrac{1 + w}{1 - w}$, multiply by $(1 - w)^2$
$(1 + w)^2 - (1 + w)(1 - w) + 0.5(1 - w)^2$
:::step Expand each piece
$(1 + 2w + w^2) - (1 - w^2) + (0.5 - w + 0.5w^2)$
:::step Collect $w^2$: $1 + 1 + 0.5$
$2.5w^2$
:::step Collect $w$: $2 - 1$
$w$
:::step Constant: $1 - 1 + 0.5$
$0.5$
:::answer
$\ans{2.5w^2 + w + 0.5}$: all coefficients positive, so both roots in the left half of $w$, so both inside the unit circle: **stable**. It agrees with the Jury example ✓.
:::more **Unroll the circle into a straight fence,** then use the old dog Routh.

**Wrong turns**
- (1 − w)(1 + w) = 1 − w² ✓ sign.
- z = (w − 1)/(w + 1): other half plane.
- Multiplying by (1 − w)² forgotten for the constant.

**Meaning of the three coefficients:** w²: F(−1) = 2.5; constant: F(1) = 0.5; w: 2(1 − a₀) = 1 ✓: exactly the three Jury tests: the same thing in other clothes!

**So for second order** never calculate this by hand: write F(1), 2(1 − a₀), F(−1).

**For third and higher** it pays: Routh's table is familiar.

**Roots in w:** −0.2 ± j0.4 ✓: back: z = 0.5 ± j0.5.

**With T:** s ≈ 2w/T: Tustin: digital filters ✓; frequency bends: ω_a = (2/T)tan(ωT/2): "pre-warping".

**The mapping** is one-to-one: no aliasing.
:::remember **z = (1 + w)/(1 − w).**
```

## Sampling can make a stable loop unstable
<!-- gate: skip -->

Here is the result that surprises everyone. The continuous loop with $G(s) = \dfrac{K}{s(s + 1)}$ and unity feedback has the characteristic equation $s^2 + s + K = 0$: all coefficients positive, so it is stable for **every** $K > 0$. Now put a computer in the loop, sampling every $T = 1$ s with a hold. Working out the sampled loop (a step we do not need here) gives the characteristic equation

$$z^2 + (0.368K - 1.368)z + (0.368 + 0.264K) = 0$$

```example The largest gain of a sampled loop
:::given
$F(z) = z^2 + (0.368K - 1.368)z + (0.368 + 0.264K)$, $K > 0$.
:::find
The range of $K$ for stability.
:::idea Take all three tests and keep the tightest.
:::step $a_0 < 1$: $0.368 + 0.264K < 1$
$0.264K < 0.632$
:::step Divide
$K < 0.632/0.264 = 2.39$
:::step $F(1) = 1 + 0.368K - 1.368 + 0.368 + 0.264K$; constants: $1 - 1.368 + 0.368$
$0$
:::step $K$ terms: $0.368 + 0.264$
$F(1) = 0.632K > 0$, so $K > 0$
:::step $F(-1) = 1 - 0.368K + 1.368 + 0.368 + 0.264K$; constants: $1 + 1.368 + 0.368$
$2.736$
:::step $K$ terms: $-0.368 + 0.264$
$F(-1) = 2.736 - 0.104K > 0$, so $K < 26.3$
:::step Take the tightest limits
$0 < K < 2.39$
:::answer
$\ans{0 < K < 2.39}$. At $K = 2.39$, $a_0 = 1$: a complex pair sits on the circle and the loop oscillates steadily.
:::more **A child who sees only photos of his swing:** pushes too late and must push gently.

**Wrong turns**
- 26.3.
- "Second order: always stable": true in continuous time ✓: G = K/(s(s + 1)): never unstable there!
- K < 1.

**Why the difference?** Sampling (T = 1 s) and holding are a delay of about T/2 ✓: eats phase.

**At K = 2.39:** z = 0.244 ± j0.97: angle 75.9°: about 4.7 samples per turn ✓.

**K = 1:** z² − z + 0.632: size 0.795, angle 51°: overshoot about 40%.

**With T = 0.1:** limit about 20 ✓: rule: ten times quicker, ten times more gain.

**Steady ramp error:** 1/K, not depending on T.

**Origin of the numbers:** e^(−1) = 0.368, 1 − 2e^(−1) = 0.264 ✓.

**First test decides** because the roots are complex.
:::remember **Sampling makes even a second-order loop unstable at large K.**
```

**Why does sampling hurt?** The computer acts on a reading up to $T$ seconds old, and holds its command for $T$ seconds. It is like steering a car while opening your eyes only once a second: with gentle corrections you are fine, but if you steer hard (large $K$) you overshoot the lane, correct too late the other way, and swing wider and wider. A smaller $T$ (faster sampling) raises the safe gain back towards the continuous answer.

## How the exam asks it

```remember
- Discrete mode: $r^k$ (not $e^{\lambda t}$). It dies away when $|r| < 1$: the **size** matters, not the sign.
- Causal discrete system stable ⇔ all poles of $H(z)$ (roots of the characteristic equation, or eigenvalues of $A$ in $x[k + 1] = Ax[k]$) **inside the unit circle**.
- $z = e^{sT}$: $|z| = e^{\sigma T}$, $\angle z = \omega T$. Left half → inside; $j\omega$ axis → the circle; right half → outside; $s = 0$ → $z = 1$.
- Simple poles on the circle: marginal (not BIBO stable). Repeated on the circle or any outside: unstable.
- FIR systems (all poles at $z = 0$) are always stable.
- Jury for $z^2 + a_1z + a_0$: $|a_0| < 1$, $F(1) > 0$, $F(-1) > 0$.
- Bilinear $z = (1 + w)/(1 - w)$, then Routh in $w$.
```

```watchout
- The unit-circle rule is for **discrete** time only. For continuous time the boundary is the $j\omega$ axis; "all poles within $|s| < 1$" is wrong (a pole at $s = -10$ is stable).
- A negative real pole such as $z = -0.8$ is stable; $z = -1.2$ is not. Look at the size.
- Write a delay-form $H(z)$ with positive powers of $z$ before reading the poles, and cancel common factors first.
- Sampling can destabilise a loop that is stable for every gain in continuous time.
```

**Typical GATE-style question:** The characteristic equation of a discrete-time system is $z^2 - 0.5z + K = 0$. It is stable for (A) $0 < K < 1$ (B) $-0.5 < K < 1$ (C) $-1 < K < 1$ (D) $K < 1.5$. Answer: (B). $|K| < 1$; $F(1) = 0.5 + K > 0$ gives $K > -0.5$; $F(-1) = 1.5 + K > 0$ gives $K > -1.5$; together $-0.5 < K < 1$.
