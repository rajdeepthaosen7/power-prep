## From a differential equation to one fraction

In topic 2 the equation $\frac{dy}{dt} + 3y = 6x$ became, from rest, $(s + 3)Y(s) = 6X(s)$, so

$$Y(s) = \frac{6}{s + 3}\,X(s)$$

Look at what happened. The output transform is the input transform **multiplied by a fraction**, $\frac{6}{s+3}$, and that fraction contains only the system's own numbers (the 3 and the 6). It does not care whether $x$ is a step, a ramp or a sine. This fraction is the **personality of the system**, and it has a name.

Think of a cooking recipe that says "double whatever you put in, then let it settle with a time constant of $\frac13$ second". The recipe is the same whatever ingredient you bring. The transfer function is that recipe, written in $s$.

```definition
The **transfer function** $G(s)$ of a linear time-invariant (LTI) system is the ratio of the Laplace transform of the **output** to the Laplace transform of the **input**, with **all initial conditions zero**:
$$\fx{G(s) = \frac{C(s)}{R(s)}\Bigg|_{\text{zero initial conditions}}}$$
It depends only on the system, not on the input. Knowing $G(s)$, the output for any input is $C(s) = G(s)\,R(s)$.
```

**Why "zero initial conditions"?** If a capacitor is already charged, or a spring already stretched, at $t = 0$, the output has an extra part caused by that stored energy, not by the input. The derivative rule would bring in extra terms like $f(0)$. The ratio $C/R$ would then depend on how the system was left last time, and would no longer be a property of the system alone. So we define $G(s)$ for a system starting at rest.

**Why only LTI?** The algebra $C = G\cdot R$ uses linearity (the transform of a sum is the sum) and constant coefficients (so the $s$-polynomials do not change with time). For a non-linear or time-varying system there is no single fraction that works for every input.

## The impulse response is the transfer function in disguise

Suppose the input is a unit impulse $\delta(t)$, a sharp kick of area 1 (a hammer tap on a bell). Its transform is $R(s) = 1$. Then

$$C(s) = G(s)\times 1 = G(s)$$

So the output after a unit kick, the **impulse response** $g(t)$, has transform exactly $G(s)$. The transfer function is the Laplace transform of the impulse response. Tap the bell once and listen: the sound you hear is the bell's whole personality.

```example Worked example 1: transfer function from a differential equation
Find $\dfrac{Y(s)}{U(s)}$ for $\dfrac{d^2y}{dt^2} + 4\dfrac{dy}{dt} + 3y = \dfrac{du}{dt} + 5u$.
:::given
The differential equation, zero initial conditions.
:::find
$G(s) = Y(s)/U(s)$.
:::idea Put s for each d/dt and divide output by input.
:::step Left side: $\fx{d/dt \to s,\ d^2/dt^2 \to s^2}$
$s^2Y + 4sY + 3Y$
$= (s^2 + 4s + 3)Y(s)$
:::step Right side
$sU + 5U = (s + 5)U(s)$
:::step Divide output by input
$G(s) = \dfrac{s + 5}{s^2 + 4s + 3}$
:::step Factorise the bottom: two numbers with product 3 and sum 4 are 1 and 3
$s^2 + 4s + 3 = (s + 1)(s + 3)$
:::answer
$\ans{G(s) = \dfrac{s + 5}{(s + 1)(s + 3)}}$
Sense check: the **input** side of the equation becomes the **top**, the **output** side becomes the **bottom**.
:::more **The poles tell the nature:** −1 and −3: two dying exponentials, no swinging. The zero −5 only changes how much of each is mixed in.

**Wrong turns**
- Top and bottom exchanged: ask: what is divided by what? Output by input.
- Leaving starting values in: a transfer function is always "from rest".

**DC gain at a glance:** set all derivatives to zero: $3y = 5u$: 5/3 ✓ = G(0).

**Backwards:** given $G = \dfrac{s + 5}{s^2 + 4s + 3}$: cross-multiply: $(s^2 + 4s + 3)Y = (s + 5)U$ and put d/dt for s: the equation is back. So both contain the same information.

**Where not?** Terms such as $y^2$, $\sin y$ or $t\,y$: no transfer function exists: the system must be linear and time-invariant.
:::remember **Input side on top, output side below.**
```

## Getting $G(s)$ from a step response

Often we know how a system answers a **step** (switch on and watch). Since $R(s) = \frac1s$ for a unit step,

$$G(s) = \frac{C(s)}{1/s} = s\,C(s)$$

```example Worked example 2: transfer function from a step response
A system at rest gives $y(t) = 1 - e^{-2t}$ for a unit step input. Find $G(s)$.
:::given
$r(t) = u(t)$, $y(t) = 1 - e^{-2t}$.
:::find
$G(s) = Y(s)/R(s)$.
:::idea The step has brought in a 1/s. Take it out again.
:::step Transform the output term by term
$Y(s) = \dfrac1s - \dfrac{1}{s + 2}$
:::step Common denominator
$Y(s) = \dfrac{(s + 2) - s}{s(s + 2)} = \dfrac{2}{s(s + 2)}$
:::step Divide by $R(s) = 1/s$, which means multiply by $s$
$G(s) = s\times\dfrac{2}{s(s + 2)} = \dfrac{2}{s + 2}$
:::answer
$\ans{G(s) = \dfrac{2}{s + 2}}$
**Trap:** the transfer function is **not** the transform of the step response; that would be $\frac{2}{s(s+2)}$. Divide by $\frac1s$ first.
:::more **Another way:** differentiate the step response: $\dfrac{d}{dt}(1 - e^{-2t}) = 2e^{-2t}$: this is the impulse response, and its transform is G ✓. "Impulse = slope of the step": so also for the outputs.

**Wrong turns**
- As above: forgetting the step.
- $y(0)$ not zero? Here $1 - 1 = 0$ ✓.

**Read it from the graph:** end value 1 → DC gain 1; $e^{-2t}$ → pole at −2; no jump at the start → degree of the bottom is larger. So $G = \dfrac{k}{s+2}$ with $k/2 = 1$: k = 2 ✓. In ten seconds.

**In the laboratory** one finds the model of an unknown motor or oven just so: give a step, draw the curve, read the end value and the time constant (63%).
:::remember **G = s × (step response).**
```

```example Worked example 3: a step response that rises and falls
A system at rest answers a unit step with $y(t) = 2t\,e^{-2t}$. Find $G(s)$.
:::given
$y(t) = 2t\,e^{-2t}$ for a unit step.
:::find
$G(s)$.
:::idea An output that goes back to zero under a steady input has a zero at the origin.
:::step Pair $t\,e^{-at} \to \dfrac{1}{(s + a)^2}$ with $a = 2$
$Y(s) = \dfrac{2}{(s + 2)^2}$
:::step Multiply by $s$
$G(s) = \dfrac{2s}{(s + 2)^2}$
:::answer
$\ans{G(s) = \dfrac{2s}{(s + 2)^2}}$
Sense check: the output goes back to 0 although the input stays at 1. That needs DC gain $G(0) = 0$, and indeed the top has a factor $s$ ✓.
:::more **What thing behaves so?** A capacitor in series: at first the step comes through, then the capacitor is full and nothing more passes. Such an output that "answers only to changes" is a **high-pass** or washout.

**Wrong turns**
- $\dfrac{2}{(s + 2)^2}$: forgot to multiply by s.
- $te^{-2t} \to \dfrac{1}{s + 2}$: the t makes the pole double.

**Where is the top of the hump?** $\dfrac{d}{dt}(te^{-2t}) = 0$: $t = \frac12$ s: height $2\times0.5\times e^{-1} = 0.37$.

**Meaning of a double pole:** critically damped: fastest way without swinging.

**A general rule:** each zero at the origin takes away the answer to a constant input; two zeros: also the answer to a ramp.
:::remember **s on top: blocks DC.**
```

## Poles and zeros

Factorise the top and the bottom of $G(s)$:

$$G(s) = \frac{K(s - z_1)(s - z_2)\cdots}{s^N(s - p_1)(s - p_2)\cdots}$$

Here $K$ is a constant gain, the $z$'s are the roots of the top, the $p$'s (and the $N$ zeros at the origin) are the roots of the bottom.

```definition
- **Zeros:** values of $s$ that make $G(s) = 0$ (roots of the numerator): $z_1, z_2, \dots$ Drawn as **○** on the s-plane.
- **Poles:** values of $s$ that make $G(s)$ infinite (roots of the denominator), including the $N$ poles at $s = 0$. Drawn as **×**.
- **Characteristic equation:** denominator = 0. Its roots are the poles; they decide the **natural** behaviour (how the system moves by itself).
- **Order:** the **highest power of $s$ in the denominator** = the total number of poles.
- **Type** (of an open-loop transfer function $G(s)H(s)$): the number of poles **at the origin**, $N$ (the number of pure integrators $\frac1s$). Type decides the steady-state error (Chapter 2).
```

The **s-plane** is a flat map of all values of $s = \sigma + j\omega$: the real part $\sigma$ across, the imaginary part $\omega$ up. A **pole-zero map** marks the poles and zeros on it.

![Pole-zero map: a double pole at 0, a pole at −5, poles at −1 ± j drawn as crosses, and a zero at −2 drawn as a circle](fig:ct1-pz-map)

```example Worked example 4: poles, zeros, order, type
For $G(s)H(s) = \dfrac{10(s + 2)}{s^2(s + 5)(s^2 + 2s + 2)}$ find the zeros, poles, order and type. (This is the map above.)
:::given
$G(s)H(s)$.
:::find
Zeros, poles, order, type.
:::idea Top zero: zeros. Bottom zero: poles. Order counts all poles, type only those at the origin.
:::step Zero: numerator $= 0$
$s + 2 = 0 \Rightarrow s = -2$
:::step Poles from $s^2$ and $(s + 5)$
two at $s = 0$; one at $s = -5$
:::step Poles from $s^2 + 2s + 2 = 0$ (quadratic formula)
$s = \dfrac{-2 \pm \sqrt{4 - 8}}{2} = \dfrac{-2 \pm j2}{2} = -1 \pm j1$
:::step Order: count all poles
$2 + 1 + 2 = 5$
:::step Type: poles at the origin
2
:::answer
$\ans{\text{zero } -2;\ \text{poles } 0, 0, -5, -1 \pm j;\ \text{order } 5;\ \text{type } 2}$
:::more **Check your count:** the bottom multiplied out would begin with $s^5$: order 5 ✓. Poles minus zeros: 5 − 1 = 4: so four "zeros at infinity": in the root locus four branches go to infinity.

**Wrong turns**
- Counting the double pole at 0 once: order 4, type 1.
- Type = order.
- Taking the poles of GH for those of the closed loop: these are other numbers.

**Why does the type matter?** It tells the steady error: type 2 follows a step and a ramp without error, and a parabola with a constant one.

**Is it stable?** This is GH, the open loop. Closed: $s^2(s+5)(s^2+2s+2) + 10(s+2) = 0$: to be tested by Routh. With two poles at the origin that is never sure.

**Complex pairs** always come together: $-1 + j$ never without $-1 - j$, as the equation has real numbers.
:::remember **Type = number of 1/s.**
```

**Order has a physical meaning:** it equals the number of independent energy stores. An RC circuit (one capacitor) is first order; an RLC circuit or a spring-mass-damper (two stores) is second order.

## Why the poles decide the shape of the response

Take any output $C(s) = G(s)R(s)$ and split it by partial fractions (topic 2). Each pole $p$ gives one piece:

$$\frac{A}{s - p} \ \longrightarrow\ A\,e^{pt}$$

So **each pole puts a term $e^{pt}$ into the response.** Everything follows from that one line:

- **Real negative pole**, $p = -a$: the term $e^{-at}$ dies away. The farther left, the faster it dies (time constant $\frac1a$).
- **Pole at the origin**, $p = 0$: $e^{0} = 1$, a constant that never dies.
- **Real positive pole**, $p = +a$: $e^{at}$ grows for ever.
- **Complex pair**, $p = -a \pm j\omega$: the two terms combine (Euler) into $e^{-at}\sin(\omega t + \phi)$, a swing inside an envelope $e^{-at}$. It dies if $a > 0$, stays steady if $a = 0$ (poles on the $j\omega$ axis), grows if $a < 0$.

![The s-plane with pole positions and the small response each gives: far left real gives fast decay, near the origin slow decay, at the origin a constant, right half real growth; complex poles in the left half give a decaying swing, on the jω axis a steady swing, in the right half a growing swing](fig:ct1-pole-map)

And the **zeros**? They only change the sizes $A$ of the pieces (how much of each shape is mixed in). They do not create new shapes. That is why stability depends on the poles alone.

```remember
- All poles in the **left half** of the s-plane (negative real parts): **stable**; the natural response dies away.
- Any pole in the **right half**: **unstable**; the response grows.
- Simple (non-repeated) poles **on the $j\omega$ axis** (for example $\pm j2$, or one pole at 0) and none in the right half: **marginally stable**; a steady oscillation (or constant) that neither grows nor dies. **Repeated** poles on the axis: unstable (they give $t\sin\omega t$ or $t$, which grow).
- Farther left = faster decay; farther from the real axis = faster oscillation.
```

```example Worked example 5: poles of a differential equation
Find the poles of $\dfrac{d^2y}{dt^2} + 9y = 4r(t)$ and say what the response looks like.
:::given
$y'' + 9y = 4r$.
:::find
The poles and the type of response.
:::idea No middle term means no damping: it swings for ever.
:::step Characteristic equation (left side, $d/dt \to s$)
$s^2 + 9 = 0$
:::step Solve
$s^2 = -9$
$s = \pm\sqrt{-9} = \pm j3$
:::answer
$\ans{s = \pm j3}$: on the $j\omega$ axis, so marginally stable, a steady oscillation at 3 rad/s (no damping term $\frac{dy}{dt}$, so nothing removes energy).
:::more **A mass on a spring without friction:** $y''$ is the mass, $9y$ the spring; a damper ($y'$) is missing. Or an L-C circuit without R.

**Wrong turns**
- s = ±3: sign lost: that would be one pole on the right: running away.
- ω = 9: the root is 3 rad/s: period $2\pi/3 = 2.1$ s.

**Response to a unit step:** $y = \frac49(1 - \cos3t)$: swings between 0 and $\frac89$, around the DC value 4/9.

**What if one drives it with sin 3t?** Exactly its own rhythm: the swing grows without end: resonance. So "marginally stable" is a dangerous neighbour: bounded input, unbounded output is possible: in the strict BIBO sense it counts as unstable.

**With a little friction** ($0.6y'$): $\zeta = 0.1$: dies away slowly.
:::remember **s² + ω² → ±jω.**
```

```example Worked example 6: closed-loop poles
A unity negative feedback system has open-loop $G(s) = \dfrac{8}{s(s + 6)}$. The closed loop is $\dfrac{G}{1 + G}$ (topic 4). Find the closed-loop poles.
:::given
$G(s) = \dfrac{8}{s(s + 6)}$, unity feedback.
:::find
Roots of $1 + G(s) = 0$.
:::idea Feedback moves the poles.
:::step Write $1 + G = 0$ over one denominator
$\dfrac{s(s + 6) + 8}{s(s + 6)} = 0$
:::step The top must be zero
$s^2 + 6s + 8 = 0$
:::step Two numbers with product 8 and sum 6: 2 and 4
$(s + 2)(s + 4) = 0$
:::answer
$\ans{s = -2,\ -4}$: both left half, stable.
Notice: the open-loop poles were $0$ and $-6$. Feedback **moved** them. Closing a loop changes the poles, and that is the whole game of control design.
:::more **The gain is the steering wheel:** $s^2 + 6s + K = 0$:

| K | poles |
|---|---|
| 0 | 0, −6 |
| 8 | −2, −4 |
| 9 | −3, −3 |
| 25 | $-3\pm j4$ |

They come together at −3 and then go apart up and down: this is already the root locus.

**Wrong turns**
- Taking the open-loop poles.
- $1 + G$ → 1 forgotten: $s(s + 6) = 0$.

**Can it get unstable?** Never here: the real part stays −3. With a third pole it could.

**Quick test:** sum of the poles = −6 in all cases: the sum does not change if there are two more poles than zeros. A nice check for your numbers.
:::remember **1 + G = 0: numerator + denominator = 0.**
```

### A quick stability test on the coefficients

Suppose all poles are in the left half. Then the characteristic polynomial is a product of factors like $(s + a)$ and $(s^2 + bs + c)$ with $a$, $b$, $c$ **all positive**. Multiply out any number of such factors: you only ever add and multiply positive numbers, so **every coefficient comes out positive, and no power of $s$ is missing**. Turn that round:

```formula
**Necessary condition for stability:** in $a_ns^n + \dots + a_1s + a_0$, every coefficient must be **present and of the same sign**. A missing power of $s$ or a sign change means "not stable" at once.

For **first and second order** this is also enough. For third order and above it is **not enough**: use the Routh test (Chapter 3).
```

```example Worked example 7: all coefficients positive, still unstable
Is $s^3 + s^2 + 2s + 8 = 0$ stable?
:::given
All coefficients present and positive.
:::find
Whether it is really stable.
:::idea For a cubic it is not enough that all signs are plus.
:::step Try $s = -2$
$(-8) + 4 + (-4) + 8 = 0$, so $(s + 2)$ is a factor
:::step Divide out $(s + 2)$
$s^3 + s^2 + 2s + 8 = (s + 2)(s^2 - s + 4)$
:::step Roots of $s^2 - s + 4 = 0$
$s = \dfrac{1 \pm \sqrt{1 - 16}}{2} = 0.5 \pm j1.94$
:::answer
Two poles at $+0.5 \pm j1.94$, in the right half: **unstable**, although every coefficient is positive.
Sense check: the factor $s^2 - s + 4$ has a minus sign; it only "hid" when multiplied by $(s + 2)$.
:::more **The quick test for a cubic** $s^3 + as^2 + bs + c$: all positive **and** $ab > c$. Here $1\times2 = 2$, not larger than 8: unstable. Done in three seconds.

**Wrong turns**
- "All signs positive, so stable": true only for first and second order.
- Trying small roots and giving up when none fits.

**How far away is it from stability?** With c = 2: just at the border: $s^3 + s^2 + 2s + 2 = (s + 1)(s^2 + 2)$: swings at √2 rad/s.

**What does it do in time?** $e^{0.5t}\cos1.94t$: after 5 s already 12 times as large.

**Without the test:** a missing or negative coefficient always means trouble; all positive means: look further. That is just what the Routh table is for.
:::remember **s³ + as² + bs + c: also ab > c.** Here 2 < 8.
```

## DC gain: why it is $G(0)$

Put a **constant** input into a stable system (a steady 6 V, a fixed throttle) and wait. What does the output settle to?

**Reason 1 (from the equation).** Once everything has settled, nothing changes any more, so every $\frac{d}{dt}$ is zero. Since $\frac{d}{dt} \leftrightarrow s$, "all derivatives zero" is the same as putting $s = 0$. The equation shrinks to $a_0y = b_0u$, and $\frac{y}{u} = \frac{b_0}{a_0} = G(0)$.

**Reason 2 (final value theorem).** A step of height $A$ has $R = \frac{A}{s}$. Then $c(\infty) = \lim_{s\to0} s\cdot G(s)\frac{A}{s} = A\,G(0)$.

![A constant 6 V input and the output settling at 1 V, because G(0) = 1/6](fig:ct1-dc-gain)

```formula
**DC gain** (steady-state gain for a constant input) $= G(0)$, the transfer function at $s = 0$ (valid when the system is stable, so that it settles).

Example: $G(s) = \dfrac{s + 2}{(s + 1)(s + 3)(s + 4)}$: $G(0) = \dfrac{2}{1 \times 3 \times 4} = \dfrac{1}{6}$. A 6 V step in gives 1 V out in steady state.
```

```example Worked example 8: DC gain
Find the DC gain of $G(s) = \dfrac{5(s + 2)}{s^2 + 4s + 8}$ and the settled output for a 3 V step.
:::given
$G(s) = \dfrac{5(s + 2)}{s^2 + 4s + 8}$, step height 3 V.
:::find
$G(0)$ and $c(\infty)$.
:::idea A steady input means s = 0.
:::step Check it settles: $s^2 + 4s + 8$ is second order with all coefficients positive
stable
:::step Top at $s = 0$
$5\times(0 + 2) = 10$
:::step Bottom at $s = 0$
$0 + 0 + 8 = 8$
:::step DC gain
$G(0) = 10/8 = 1.25$
:::step Settled output
$3\times1.25 = 3.75$ V
:::answer
$\ans{G(0) = 1.25,\ c(\infty) = 3.75\ \text{V}}$
:::more **What does the 3 V step really do?** After some swinging (poles $-2\pm j2$) the output rests at 3.75 V.

**Wrong turns**
- $5\times3/8$ with s = 1.
- 1.25 as the answer for a 3 V step.
- Final value theorem with the 1/s forgotten: gives 0.

**Why s = 0?** In the end nothing changes any more: all d/dt are zero: and s stands for d/dt.

**For a sine input** one would put $s = j\omega$ instead of 0: DC is only the special case ω = 0. So this one idea, "put in the frequency", covers both.

**In dB:** $20\log1.25 = 1.9$ dB: this is the height at which the Bode plot begins on the left.
:::remember **DC gain = G(0); check stability first.**
```

## Minimum-phase and non-minimum-phase systems

Compare a zero at $-1$ with a zero at $+1$. Write the factors as $(1 + s)$ and $(1 - s)$, so that both equal 1 at $s = 0$ (same DC gain; $(1 - s)$ is just $-(s - 1)$). On the $j\omega$ axis:

$$1 + j\omega \quad\text{and}\quad 1 - j\omega$$

Both have the **same size**, $\sqrt{1 + \omega^2}$. But their **angles** are opposite: $1 + j\omega$ has angle $+\tan^{-1}\omega$ (a **lead**), while $1 - j\omega$ has angle $-\tan^{-1}\omega$ (a **lag**).

![Left: the vectors from a zero at −1 and from a zero at +1 to the point jω have equal length but different angles. Right: phase of 1 + s rises to +90°, phase of 1 − s falls to −90°](fig:ct1-min-phase)

So two systems can have **exactly the same magnitude** at every frequency, yet the one with the right-half zero has more phase lag at every frequency. Among all systems with a given magnitude curve, the one with no right-half poles or zeros has the **least** phase lag. Hence the name **minimum phase**.

```definition
- **Minimum-phase** transfer function: **no poles and no zeros in the right half** of the s-plane.
- **Non-minimum-phase:** at least one zero (or pole) in the right half. Example: $\dfrac{s - 1}{(s + 2)(s + 3)}$ is stable (poles $-2$, $-3$) but non-minimum-phase (zero at $+1$).
- For the same magnitude response, the minimum-phase system has the **least phase lag**; the non-minimum-phase one always has more. Its step response often starts in the **wrong direction** first.
- An **all-pass** system has poles and zeros as mirror images about the $j\omega$ axis (for example pole $-2$, zero $+2$): $\dfrac{2 - s}{2 + s}$ has magnitude 1 at every frequency and only adds lag. Any non-minimum-phase system = a minimum-phase one × an all-pass one.
```

### The wrong-way start

Take two systems with the same poles ($-2$, $-3$) and the same DC gain 1: $\frac{6(1 + s)}{(s + 2)(s + 3)}$ and $\frac{6(1 - s)}{(s + 2)(s + 3)}$.

![Step responses: the system with the zero at −1 rises at once to above 1 and settles; the system with the zero at +1 first dips below zero, then rises to 1](fig:ct1-nmp-step)

The second one first moves the **wrong way**, then turns round. You see this when reversing a car: the front of the car first swings the opposite way. A boiler drum does it too: let in more cold feed water and the level first **falls** for a moment, because the cold water collapses steam bubbles ("shrink"), before it rises. A controller that reacts to the first wrong-way move will be fooled, which is why such systems are hard to control.

```example Worked example 9: which way does the step response start?
For $G(s) = \dfrac{6(1 - s)}{(s + 2)(s + 3)}$ and a unit step input, find the starting value and starting slope of $y(t)$.
:::given
$Y(s) = G(s)\cdot\dfrac1s$.
:::find
$y(0^+)$ and $y'(0^+)$.
:::idea A zero on the right makes the output start the wrong way, like a car that swings out before it turns.
:::step Starting value (initial value theorem) $\fx{y(0^+) = \lim_{s\to\infty} sY}$
$sY = G(s) = \dfrac{6(1 - s)}{(s + 2)(s + 3)} \to \dfrac{-6s}{s^2} \to 0$
:::step The slope $y'$ has transform $sY - y(0) = sY = G(s)$. Its initial value:
$\lim_{s\to\infty} s\,G(s) = \lim \dfrac{6s(1 - s)}{(s + 2)(s + 3)}$
:::step For large $s$ keep the highest powers
$\dfrac{-6s^2}{s^2} = -6$
:::step Final value $G(0)$
$\dfrac{6\times1}{2\times3} = 1$
:::answer
Starts at 0 with slope $\ans{-6}$ (downwards), but ends at $+1$: it starts the wrong way.
With $(1 + s)$ on top the slope would be $+6$: the right-half zero flips the start.
:::more **Turning a lorry:** to go round a right corner the driver first swings out to the left. Such a system "begins by going wrong".

**Real examples:** a hydro turbine: open the gate, and for a moment the power **falls**, since the water in the pipe must first be accelerated. The boost converter behaves alike.

**Wrong turns**
- Taking the slope from the end value: +.
- Thinking it is unstable: the poles −2, −3 are on the left. Only the **zero** is on the right.

**Why a problem?** A controller that reacts quickly sees "wrong direction" and presses harder: it makes things worse. So one must be slow and patient: such systems allow only little gain.

**Quick sign test:** sign of the start = sign of the leading coefficients (−6); sign of the end = G(0) (+1). Different: non-minimum phase.
:::remember **Non-minimum phase: first down, then up.**
```

## How the exam asks it

```remember
- $G(s) = C(s)/R(s)$ with zero initial conditions, for LTI systems only = Laplace transform of the impulse response.
- From a step response: $G(s) = s\,Y(s)$.
- Zeros (○): numerator roots. Poles (×): denominator roots. Order: total poles. Type: poles at the origin.
- Each pole $p$ adds $e^{pt}$: left half dies, right half grows, $j\omega$ axis swings steadily. Zeros only change the amounts.
- Stable if all poles are in the left half. Quick (necessary) test: all coefficients present and of one sign; enough only up to second order.
- DC gain $= G(0)$ (constant input: all $\frac{d}{dt} = 0$, i.e. $s = 0$).
- Minimum phase: no right-half poles or zeros; least phase lag for a given magnitude. A right-half zero makes the step response start the wrong way.
```

```watchout
- The transform of the **step response** is not $G(s)$: multiply it by $s$.
- A zero at the origin (factor $s$ on top) gives DC gain 0, not "infinite".
- A stable system can still be non-minimum-phase ($\frac{s-1}{(s+2)(s+3)}$): stability looks at poles, minimum phase looks at poles **and** zeros.
- Positive coefficients do not prove stability beyond second order.
```

**Typical GATE-style question:** $G(s) = \frac{s+3}{s(s+1)(s+5)}$ has order and type (A) 3, 1 (B) 3, 0 (C) 2, 1 (D) 1, 3. Answer: (A). Three poles in all ($0$, $-1$, $-5$), one of them at the origin.
