## What "stable" means: a ball, a bowl and a hill

Put a ball inside a round bowl and give it a push. It rolls up the side, comes back, swings a little and settles at the bottom again. Now balance the same ball on top of a smooth hill. The smallest push and it runs down and never comes back. Last, put the ball on a flat table. Push it and it rolls a bit, then stops wherever it stops. It does not come back, but it does not run away either.

![A ball in a bowl comes back (stable), a ball on a hill top runs away (unstable), a ball on a flat table stays where it is pushed (marginally stable)](fig:ct3-ball)

A control system behaves like one of these three balls. A room heater with a thermostat, the cruise control of a car, a voltage regulator: after a disturbance we want each of them to **come back and settle**, like the ball in the bowl. A system that runs away (a microphone that howls when held near its own speaker, a motor speed that keeps rising) is useless and often dangerous. So the very first question about any control system is: **is it stable?** Only after that do we ask how fast or how accurate it is (chapter 2).

In this topic we turn the ball picture into a precise test, and find that the whole answer sits in one place: the **poles** of the closed-loop transfer function.

## Bounded and unbounded signals

To make "runs away" precise, we need one word: **bounded**.

```definition
A signal $x(t)$ is **bounded** if there is some fixed number $M$ (a finite ceiling) such that $|x(t)| \le M$ for all time.
In words: the signal stays inside a band from $-M$ to $+M$ for ever. A unit step is bounded ($M = 1$). $\sin 5t$ is bounded ($M = 1$). A ramp $t$ is **not**: whatever band you draw, it climbs out of it one day.
```

![Bounded outputs stay inside a band from −M to +M; unbounded outputs (growing exponential, growing wave, ramp) leave every band](fig:ct3-bounded)

Look at the picture. On the left, a signal that dies out, a wave that dies out and a steady wave: all stay inside the band, so all are bounded. On the right, a growing exponential, a growing wave and a plain ramp: each one leaves the band. Note the ramp: it grows slowly and never "explodes", but it is still unbounded, because no ceiling holds it.

## Two ways to say "stable"

```definition
- **BIBO stability (bounded input, bounded output):** a system is BIBO stable if **every bounded input gives a bounded output**.
- **Absolute (asymptotic) stability:** with no input, the system's own response (its **natural response**, for example the impulse response) **dies out to zero** as $t \to \infty$. The ball returns to the bottom of the bowl.
- **Absolute stability** answers "yes or no: is it stable?". **Relative stability** (end of this topic) answers "how strongly stable is it?".
```

For the linear time-invariant (LTI) systems of this course, the two ideas give the same verdict as long as nothing is hidden inside the system (we will meet the one exception, pole-zero cancellation, later in this topic). And both lead to the same simple test on the poles. Let us see why.

## Every pole puts one term into the response

Recall from chapter 1: $s = \sigma + j\omega$ is the **complex frequency**. Its real part $\sigma$ (unit: 1/s) says how fast a term grows or dies; its imaginary part $\omega$ (rad/s) says how fast it oscillates. A **pole** is a value of $s$ that makes the denominator of the transfer function zero.

When we find the output by partial fractions, each pole $p$ gives one piece $\dfrac{A}{s - p}$, and its inverse Laplace transform is $A\,e^{pt}$. So **every pole adds one term $e^{pt}$** to the response.

```example Poles become terms
Find the impulse response of $T(s) = \dfrac{6}{(s + 1)(s + 3)}$ and say whether it dies out.
:::given $\given{T(s) = \dfrac{6}{(s + 1)(s + 3)}}$, impulse input so $R(s) = 1$
:::find $h(t)$
:::idea Each pole becomes one e-function.
:::step Split into partial fractions.
$\dfrac{6}{(s + 1)(s + 3)} = \dfrac{A}{s + 1} + \dfrac{B}{s + 3}$
:::step Cover-up for $A$: put $s = -1$ in the rest.
$A = \dfrac{6}{-1 + 3} = \dfrac{6}{2} = 3$
:::step Cover-up for $B$: put $s = -3$ in the rest.
$B = \dfrac{6}{-3 + 1} = \dfrac{6}{-2} = -3$
:::step Each piece gives one exponential.
$h(t) = 3e^{-t} - 3e^{-3t}$
:::answer $\ans{h(t) = 3e^{-t} - 3e^{-3t}}$. Pole $-1$ gave $e^{-t}$ and pole $-3$ gave $e^{-3t}$. Both have negative exponents, so $h(t) \to 0$: stable. Sense check: $h(0) = 3 - 3 = 0$, as expected when there are two more poles than zeros.
:::more **A choir after the conductor's sign to stop:** each voice fades with its own speed.

**Wrong turns**
- B = +3: h(0) would be 6: impossible with two spare poles.
- "The zero decides": here none; and never.
- Step instead of impulse response: 2 − 3e^(−t) + e^(−3t).

**Highest point:** e^(−2t) = ⅓: t = 0.55 s: h = 1.155.

**With a pole at +1:** one voice gets louder and louder: only one bad pole among a hundred is enough.

**With poles ±j2:** sin 2t for ever: marginal.

**Double pole at 0 or ±jω:** t or t·sin: grows: unstable: "simple poles on the axis: marginal; repeated: unstable".

**Area of h** = T(0) = 2 = end of the step response ✓ (3 − 1).

**Table**

| pole | term |
|---|---|
| −a | dies |
| 0 | constant |
| +a | grows |
| −a ± jb | dying swing |
| ±jb | steady swing |
:::remember **Left: dies. Right: grows. Axis: stays.**
```

Now look at one term $e^{pt}$ with $p = \sigma + j\omega$:
$$e^{pt} = e^{\sigma t}\cdot e^{j\omega t}$$
The second factor $e^{j\omega t} = \cos\omega t + j\sin\omega t$ only turns round and round; its size is always 1. So the **size** of the term is $e^{\sigma t}$, and everything depends on the sign of $\sigma$, the real part of the pole:

- $\sigma < 0$ (pole in the **left half** of the $s$-plane): $e^{\sigma t}$ shrinks to zero. The term dies.
- $\sigma > 0$ (pole in the **right half**): $e^{\sigma t}$ grows without limit. The term runs away.
- $\sigma = 0$ (pole **on the $j\omega$ axis**): size stays 1. A constant (pole at the origin) or a steady wave (pair at $\pm j\omega$).

### Repeated poles bring a factor $t$

If a pole is repeated, the partial fraction has a piece $\dfrac{A}{(s - p)^2}$, and from the Laplace table $\mathcal L\{t\,e^{pt}\} = \dfrac{1}{(s - p)^2}$. So a **double pole gives $t\,e^{pt}$**: the old term multiplied by $t$.

- Double pole in the left half, say at $-1$: $t\,e^{-t}$. The $t$ grows but $e^{-t}$ shrinks much faster. At $t = 10$: $10\times e^{-10} = 10\times0.0000454 = 0.00045$. It still dies.
- Double pole at the origin: $1/s^2$ gives $t$, a ramp. Unbounded.
- Double pair on the axis, $(s^2 + \omega^2)^2$: gives $t\sin\omega t$, a wave whose height grows in a straight line. Unbounded.

![Pole map with the response of each region: left half terms die, axis terms stay, right half terms grow, and repeated axis poles grow like t or t·sin ωt](fig:ct3-pole-responses)

So the rule is: on the left, even repeated poles are safe, because the shrinking exponential always beats $t$. On the axis there is no shrinking exponential to fight the $t$, so a repeated axis pole is unstable.

```formula
| Pole location | Term in the response | System |
|---|---|---|
| All in left half (real part $< 0$) | $e^{-at}$, $e^{-\sigma t}\sin\omega t$, even $t\,e^{-at}$: all die out | **stable** |
| Any in right half (real part $> 0$) | $e^{at}$ or $e^{\sigma t}\sin\omega t$: grows | **unstable** |
| Simple (non-repeated) poles on the $j\omega$ axis, none in right half | constant or steady oscillation | **marginally stable** (not BIBO stable) |
| Repeated poles on the $j\omega$ axis | $t$ or $t\sin\omega t$: grows | **unstable** |
```

![Stability is decided by which side of the jω axis the closed-loop poles sit](fig:ct3-regions)

```definition
**Stability test (LTI system):** the system is stable (BIBO and absolutely) **if and only if every closed-loop pole has a negative real part**, that is, every pole lies strictly in the **left half** of the $s$-plane. The $j\omega$ axis is the border and does **not** count as safe.
A polynomial whose roots are all in the left half is called a **Hurwitz polynomial**.
```

## Marginal stability: why it is not BIBO stable

A marginally stable system is the ball on the flat table. Left alone, its natural response neither dies nor grows. For example $G(s) = \dfrac{1}{s^2 + 4}$ has poles at $\pm j2$ and impulse response $\tfrac12\sin 2t$: bounded for ever. So why do we refuse to call it stable?

Because BIBO asks about **every** bounded input, and for a marginal system there is always one bounded input that breaks it: an input that "matches" the axis pole.

![Two bounded inputs that give unbounded outputs: a step into an integrator gives a ramp; sin t into 1/(s²+1) gives a wave that grows like t](fig:ct3-resonance)

```example A step into an integrator
A system is $G(s) = \dfrac{1}{s}$ (an integrator, one pole at the origin). The input is a unit step. Find the output.
:::given $\given{G(s) = 1/s}$, $\given{R(s) = 1/s}$ (unit step, bounded with $M = 1$)
:::find $c(t)$
:::idea An integrator adds up. A steady input piles up without end.
:::step Output in $s$.
$C(s) = G(s)R(s) = \dfrac1s\cdot\dfrac1s = \dfrac{1}{s^2}$
:::step Inverse transform.
$c(t) = t$
:::answer $\ans{c(t) = t}$, a ramp: unbounded. A bounded input made two poles at the origin (one from the system, one from the input), and a double axis pole grows. So the integrator is marginally stable, **not** BIBO stable.
:::more **A bath with a tap and no drain:** each steady drip fills it to the brim.

**Wrong turns**
- "Impulse response 1 is bounded, so stable": BIBO asks for ∫|h|: infinite.
- "Closed loop also unstable": 1/(s + 1): feedback gives the drain.

**Which bounded input keeps it bounded?** A sine: 1 − cos t; a pulse: constant. BIBO demands **all** inputs: one bad example is enough for "no".

**For the pair ±j2:** the bad input is sin 2t: resonance: t·cos 2t.

**In real life** the ramp ends at a stop: valve fully open, amplifier at 15 V: "saturation"; integrator wind-up in PI controllers.

**Name game:** marginally stable = stable in the sense of "free movement does not grow"; not BIBO stable. GATE uses both words: read closely.

**Tank, capacitor with current source, motor angle:** all of this kind: without a controller they never find a steady state.
:::remember **Pole on the axis: not BIBO stable.**
```

The same happens with a pair $\pm j\omega$ when the input is a sine at the **same** $\omega$. Think of pushing a child on a swing, each push in time with the swing: small pushes, but the swing goes higher and higher. This is **resonance**. For $G(s) = \dfrac{1}{s^2 + 1}$ and input $\sin t$ (transform $\dfrac{1}{s^2 + 1}$), the output is $\dfrac{1}{(s^2 + 1)^2}$, a double pair on the axis, and $c(t) = \tfrac12(\sin t - t\cos t)$, which grows like $t$ (right half of the picture).

```remember
- A marginally stable system oscillates for ever at the frequency of its $j\omega$-axis poles (or holds a constant, for a pole at the origin).
- It is **not** BIBO stable: the input that matches its axis pole (a step for a pole at 0, $\sin\omega t$ for poles at $\pm j\omega$) gives an unbounded output.
```

## Stability belongs to the closed-loop poles

In a feedback system with forward path $G(s)$ and feedback path $H(s)$, the closed-loop transfer function is $\dfrac{G}{1 + GH}$ (chapter 1). Its poles are the roots of
$$1 + G(s)H(s) = 0,$$
the **characteristic equation**. These closed-loop poles, and nothing else, decide stability. Two consequences:

- **Zeros and the input do not decide stability.** Zeros only change how much of each term appears, not whether a term grows.
- **Feedback can make an unstable plant stable, and a stable plant unstable.** The open-loop poles are not the closed-loop poles.

<!-- paper: 2022 -->
```example Feedback rescues an unstable plant
Unity feedback, $G(s) = \dfrac{k}{s^2 + 4s - 5}$. Find the range of $k$ for a stable closed loop.
:::given $\given{G(s) = \dfrac{k}{s^2 + 4s - 5}}$, $\given{H(s) = 1}$
:::find range of $k$
:::idea The gain shifts the last term until it is plus.
:::step Open-loop poles: factor the denominator.
$s^2 + 4s - 5 = (s + 5)(s - 1)$: a pole at $+1$, so the plant alone is unstable
:::step Characteristic equation $1 + G = 0$: multiply through by $s^2 + 4s - 5$.
$s^2 + 4s - 5 + k = 0$
:::step A quadratic $s^2 + bs + c$ has both roots on the left when $b > 0$ and $c > 0$ (proved in the next section).
$b = 4 > 0$; need $c = k - 5 > 0$
:::answer $\ans{k > 5}$. Check with $k = 9$: $s^2 + 4s + 4 = (s + 2)^2$, both poles at $-2$ ✓. The open loop was unstable, yet enough feedback gain stabilises it.
:::more **A stick on the palm:** alone it falls; a quick enough hand holds it.

**Wrong turns**
- k > 0.
- k < 5: sign.
- "Open loop unstable, so closed loop too".
- Checking only the b = 4.

**What if b were negative?** s² − 4s − 5 + k: no k helps: gain moves only the last term; a derivative part (k_d·s) is needed: PD.

**How much k?** k = 5.1: root at −0.025: very slow; k = 9: critical; k = 100: swings (ζ = 0.2), but stable for every greater k (second order).

**Steady error:** G(0) = −k/5: K_p negative: e = 1/(1 − k/5): for k = 9: −1.25: output 2.25 for a wanted 1! Integral action is needed too.

**Real examples:** magnetic levitation, rockets, fighter planes, bicycle: **conditionally** stable: if the gain falls (weak battery), they tip over: a lower **and** no upper limit: different from the usual.
:::remember **Second order: all coefficients > 0.**
```

## A quick test from the coefficients

Finding the roots of a cubic or a quartic by hand is slow. Before any real work, a glance at the coefficients can already say "not stable". Here is where that glance comes from.

**Step 1: multiply out left-half factors.** Take three poles on the left, at $-a$, $-b$, $-c$ with $a, b, c > 0$. The polynomial is

$$(s + a)(s + b)(s + c)$$

First $(s + a)(s + b) = s^2 + (a + b)s + ab$. Then multiply by $(s + c)$:

$$s^3 + (a + b)s^2 + abs + cs^2 + c(a + b)s + abc$$
$$= s^3 + (a + b + c)s^2 + (ab + bc + ca)s + abc$$

Every coefficient is a **sum of products of positive numbers**, so every coefficient is **positive**, and none can be zero. With numbers: $(s + 1)(s + 2)(s + 3) = s^3 + 6s^2 + 11s + 6$.

A complex pair on the left, $-\sigma \pm j\omega$ with $\sigma > 0$, gives the factor $(s + \sigma)^2 + \omega^2 = s^2 + 2\sigma s + (\sigma^2 + \omega^2)$: again all positive. So **any** polynomial built only from left-half roots has all coefficients positive and no term missing.

**Step 2: turn it round.** If a coefficient is **negative** or **missing** (zero), the polynomial cannot be built only from left-half roots. At least one root is on the axis or on the right. (If all the coefficients are negative, multiply the whole equation by $-1$ first; that does not move any root.)

A second way to see the missing-term rule: the coefficient of $s^{n-1}$ (when $s^n$ has coefficient 1) equals **minus the sum of all the roots**. If every root has a negative real part, that sum is negative and the coefficient is positive. A missing $s^{n-1}$ term means the roots add up to zero, so some root must have a real part of zero or more.

```remember
**Necessary condition.** For all roots of $a_0s^n + a_1s^{n-1} + \cdots + a_n = 0$ to lie in the left half, it is **necessary** that
- **no coefficient is missing** (zero), and
- **all coefficients have the same sign**.
If either fails, the system is **not stable** at once (unstable, or at best marginally stable, as with $s^2 + 4$).
```

### Positive coefficients are enough for order 1 and 2

- Order 1: $a_0s + a_1 = 0$ gives $s = -a_1/a_0$, negative when both are positive.
- Order 2: $a_0s^2 + a_1s + a_2 = 0$ gives $s = \dfrac{-a_1 \pm \sqrt{a_1^2 - 4a_0a_2}}{2a_0}$. If the roots are complex, the real part is $-a_1/2a_0 < 0$. If they are real, $\sqrt{a_1^2 - 4a_0a_2}$ is **less than** $a_1$ (we took away a positive $4a_0a_2$ under the root), so even the "+" root is negative. Both roots are on the left.

### ...but not for order 3 and above

Take $s^3 + s^2 + 2s + 8 = 0$. Every coefficient is positive and nothing is missing. Yet it factors as

$$(s + 2)(s^2 - s + 4) = s^3 - s^2 + 4s + 2s^2 - 2s + 8 = s^3 + s^2 + 2s + 8$$

The quadratic $s^2 - s + 4$ has a **negative** middle coefficient, so its roots $0.5 \pm j1.94$ are on the right. When we multiplied out, the $-s^2$ was swamped by the $+2s^2$ and the warning sign disappeared.

![s³ + s² + 2s + 8 has all coefficients positive, yet two of its roots, 0.5 ± j1.94, are in the right half](fig:ct3-coeff-counter)

That is why for order 3 and above we need the Routh test (topic 2), which can see through such hidden factors.

```example Missing term
Is the system with characteristic equation $3s^4 + 10s^3 + 5s^2 + 2 = 0$ stable?
:::given $\given{3s^4 + 10s^3 + 5s^2 + 0\cdot s + 2 = 0}$
:::find stable or not
:::idea A gap in the row is enough to say no.
:::step Check each power from $s^4$ down to $s^0$.
$s^4: 3,\ s^3: 10,\ s^2: 5,\ s^1:$ missing, $s^0: 2$
:::step The $s$ term is missing, so the necessary condition fails.
not stable
:::answer $\ans{\text{not stable}}$. In fact it is unstable: the Routh array (topic 2) shows two sign changes, so two roots on the right ($0.17 \pm j0.47$).
:::more **A ladder with a missing rung:** you need not try it.

**Wrong turns**
- "All given numbers positive, so stable".
- Only marginal: for even polynomials (s⁴ + 5s² + 4) that is possible: roots ±j1, ±j2: also gaps! So "missing term → **not** stable": either marginal or unstable: Routh tells.

**Short proof:** all roots left → factors (s + a) and (s² + bs + c) with positive numbers: a product of plus signs only gives plus signs, no gaps ✓.

**The turned sentence is false:** all plus does not guarantee stable: s³ + s² + 2s + 8: ab = 2 < 8: unstable. Necessary, not sufficient: asked in words.

**For order 1 and 2** it is sufficient.

**Routh here:** 3, 10, 5, −4, 2: two changes ✓ (b₁: (10 · 5 − 3 · 0)/10 = 5; then (5 · 0 − 10 · 2)/5 = −4).

**In exam:** first look: 2 seconds; then calculate.
:::remember **Missing or negative term → not stable.** All there: only then Routh.
```

```example Second order with a gain
Find the range of $K$ for which $s^2 + 4s + K = 0$ has both roots on the left.
:::given $\given{s^2 + 4s + K = 0}$
:::find range of $K$
:::idea For second order plus signs are enough.
:::step Order 2: all coefficients positive is enough.
$1 > 0,\ 4 > 0$, need $K > 0$
:::answer $\ans{K > 0}$. At $K = 0$ one root sits at the origin (marginal); for $K < 0$ one root is on the right.
:::more **A spring with a damper:** as long as it pulls back (K > 0) and rubs (4 > 0), it comes to rest.

**Wrong turns**
- 0 < K < 4: border between damped and swinging: that is not the border of stability.
- K < ∞ thought to need an upper limit.

**What changes with K?** 0 to 4: two real roots; 4: double at −2; above: −2 ± j√(K − 4): the real part stays −2: settling time 2 s for every K > 4, but ever more swing.

**ζ = 2/√K:** for ζ = 0.5: K = 16.

**In reality** a second-order loop also becomes unstable at high gain, since there are always small extra delays (third, fourth pole): the model is then too simple.

**With dead time** 0.1 s: limit about K = 42: Padé or Bode.

**Root locus:** two branches meet at −2 and go up and down: never cross the axis ✓.
:::remember **K > 0.**
```

```example A negative coefficient
$s^3 + 2s^2 - s + 5 = 0$. Stable, marginal or unstable?
:::given $\given{s^3 + 2s^2 - s + 5 = 0}$
:::find the verdict
:::idea Roots on the left can only make plus signs.
:::step Look at the signs.
$+1,\ +2,\ -1,\ +5$: one sign is different
:::answer $\ans{\text{unstable}}$, not merely "cannot say". Axis factors ($s$, $s^2 + \omega^2$) and left-half factors all have coefficients of zero or more, and so does any product of them. A negative coefficient is therefore only possible with at least one root on the right.
:::more **A single red card:** the team plays unstable.

**Wrong turns**
- "Marginal".
- Overall sign: −s² − 3s − 2 = 0: **all** negative: multiply by −1: stable! Only **different** signs count.

**How many on the right?** Routh: 1, −1; 2, 5; −3.5; 5: two changes: two roots: 0.46 ± j1.22; the third at −2.93.

**Parity trick:** last coefficient: product of roots = −5: (negative root) × |pair|² ✓: with odd order and positive constant the number of right-half roots is even: 0 or 2: here 2, since not 0: no table needed!

**For even order:** constant positive → even number too; negative constant → odd number: at least one real positive root.

**For s³ + 2s² + s − 5:** exactly one (odd): 1 or 3: sum −2 → 1.

**Such quick countings** win time in MCQs.
:::remember **One minus among pluses: unstable.**
```

## Hidden instability: pole-zero cancellation

Here is a trap that catches many students. Join two blocks in a row (cascade):

$$\frac{1}{s - 1}\quad\text{followed by}\quad\frac{s - 1}{s + 2}$$

The overall transfer function is $\dfrac{1}{s - 1}\cdot\dfrac{s - 1}{s + 2} = \dfrac{1}{s + 2}$, a single pole at $-2$. It **looks** stable. But the right-half pole at $+1$ has not gone anywhere; it has only been hidden from the output.

![Cascade of 1/(s−1) and (s−1)/(s+2): the output settles but the inside signal x grows as eᵗ; in the other order a small disturbance between the blocks makes the output grow](fig:ct3-cancel)

```example The inside signal grows
For the cascade above with a unit step input $u$, find the signal $x$ between the blocks and the output $y$. If $x$ is an amplifier voltage that can swing only up to 15 V, when does it hit the limit?
:::given $\given{X(s) = \dfrac{1}{s - 1}U(s)}$, $\given{U(s) = 1/s}$, limit $\given{15\ \text{V}}$
:::find $x(t)$, $y(t)$, time to reach 15 V
:::idea The zero hides the bad pole from the output, but inside it grows on.
:::step Inside signal in $s$.
$X(s) = \dfrac{1}{s(s - 1)}$
:::step Partial fractions (cover-up): at $s = 0$ the rest is $\dfrac{1}{0 - 1} = -1$; at $s = 1$ the rest is $\dfrac11 = 1$.
$X(s) = -\dfrac1s + \dfrac{1}{s - 1}$
:::step Inverse transform.
$x(t) = e^{t} - 1$
:::step Output: $Y(s) = \dfrac{1}{s(s + 2)}$. Cover-up gives $\dfrac{1}{2}$ at $s = 0$ and $\dfrac{1}{-2}$ at $s = -2$.
$y(t) = 0.5 - 0.5e^{-2t} = 0.5(1 - e^{-2t})$
:::step Limit: set $x = 15$.
$e^{t} - 1 = 15$, so $e^{t} = 16$
:::step Take the natural log.
$t = \ln 16 = 2.77\ \text{s}$
:::answer $\ans{x = e^{t} - 1,\ y = 0.5(1 - e^{-2t}),\ \text{limit reached at } 2.77\ \text{s}}$. The output looks perfect while the inside signal races away (at $t = 10$ s it would be $e^{10} - 1 \approx 22\,000$). In real hardware the amplifier saturates, the "cancellation" breaks and the system misbehaves.
:::more **A smooth facade in front of a burning house.**

**Wrong turns**
- "T = 1/(s + 2), so all is well".
- Limit 15 = e^t: 2.71: near, but −1 forgotten.
- y also stops at 15.

**After 2.77 s:** the amplifier saturates; the equations no longer hold: y runs away: in the laboratory one sees it at once.

**Internal stability:** all signals inside stay bounded for all bounded inputs **and** disturbances: demands: no cancelling in the right half.

**In state space:** the mode e^t is not seen (not observable) or not reached (not controllable): with rank tests one finds it: chapter 7.

**Which order of the blocks?** Zero first, then the pole: then the mode is not **excited** by u, but any disturbance between them lets it out; pole first: excited, but not visible.

**Right cure:** feedback that **moves** the pole, as in example 3.
:::remember **Never cancel a right-half pole.**
```

Even if we could live with a large inside signal, exact cancellation is impossible in practice. Parts age, temperatures change. Suppose the zero sits at $1.01$ instead of $1$.

```example A 1 % mismatch
With the zero at $1.01$, the overall transfer function is $\dfrac{s - 1.01}{(s - 1)(s + 2)}$. Find the size of the $e^{t}$ term in the step response, and its value at $t = 10$ s.
:::given $\given{Y(s) = \dfrac{s - 1.01}{s(s - 1)(s + 2)}}$
:::find the $e^{t}$ term
:::idea The slightest mismatch lets it out again.
:::step Cover-up at $s = 1$: the numerator.
$1 - 1.01 = -0.01$
:::step Cover-up at $s = 1$: the other factors.
$s(s + 2) = 1\times3 = 3$
:::step Coefficient of $e^{t}$.
$-0.01/3 = -0.0033$
:::step At $t = 10$: $e^{10} \approx 22\,026$.
$-0.0033\times22\,026 \approx -73$
:::answer $\ans{\text{term} = -0.0033\,e^{t},\ \approx -73\ \text{at}\ 10\ \text{s}}$. The output should have settled at 0.5; instead it has run to $-73$ and is still growing. A tiny mismatch lets the hidden pole show itself.
:::more **A tiny leak in a dam:** at first a drop, after an hour the flood.

**Wrong turns**
- Neglecting −0.0033: as "0.3%".
- e¹⁰ = 10e.

**When does it exceed 1?** e^t = 300: t = 5.7 s. With a mismatch of only one in a million: 14.9 s: precision merely buys some seconds: time grows with the logarithm.

**The sign depends** on which side the zero lies: 0.99: runs to +73.

**So the rule:** never cancel poles in the right half; in the left half allowed, if they are quick and well damped: rest: 0.0033·e^(−t): vanishes.

**Lead compensator, PI tuning** cancel stable plant poles: fine; slow ones leave a long tail.

**The rest of the output:** at s = 0: −1.01/(−1 · 2) = 0.505; at −2: (−3.01)/((−2)(−3)) = −0.502 ✓ sum with −0.0033 = 0.
:::remember **No two parts are ever exactly equal.**
```

Now swap the order (lower half of the picture): zero first, then $\dfrac{1}{s - 1}$. For the input $u$ the overall result is again $\dfrac{1}{s + 2}$. But any small disturbance $d$ (noise, a second input) that enters **between** the blocks passes only through $\dfrac{1}{s - 1}$, and grows as $e^{t}$. This is exactly the exam question where a system is "stable for input $u_1$ but unstable for input $u_2$".

```definition
**Internal stability:** a system is internally stable if every signal **inside** it stays bounded for bounded inputs applied at **any** point. Cancelling a right-half pole by a zero gives a system that is **not internally stable**, even though its overall transfer function looks stable.
```

```watchout
- **Never cancel a right-half-plane pole with a zero.** The instability stays inside; it is only hidden from one output.
- Cancelling a **left-half** pole is harmless: the hidden term is $e^{-at}$, which dies anyway. That is why designers do cancel slow left-half poles with a controller zero.
- To judge a system with two inputs, find the transfer function from **each** input separately.
```

## All-pass systems
<!-- gate: skip -->

An **all-pass system** lets every frequency through at the same size; it only shifts the phase. The simplest one is

$$G(s) = \frac{a - s}{a + s}, \qquad a > 0$$

It has a **pole at $-a$** and a **zero at $+a$**: mirror images of each other across the $j\omega$ axis.

**Why the gain is exactly 1.** Put $s = j\omega$:
$$|G(j\omega)| = \frac{|a - j\omega|}{|a + j\omega|} = \frac{\sqrt{a^2 + \omega^2}}{\sqrt{a^2 + \omega^2}} = 1$$
In the picture: the distance from the pole to the point $j\omega$ and the distance from the zero to the same point are the two equal sides of a mirror-image triangle. Equal lengths, so the ratio is 1, at every $\omega$.

![All-pass system: pole at −a and zero at +a are mirror images, so their distances to any point jω are equal; the gain is flat at 1 and the phase falls from 0 to −180°](fig:ct3-allpass)

**The phase.** The angle of $a + j\omega$ is $\tan^{-1}(\omega/a)$. The angle of $a - j\omega$ is $-\tan^{-1}(\omega/a)$. Dividing subtracts angles:
$$\angle G(j\omega) = -\tan^{-1}\frac{\omega}{a} - \tan^{-1}\frac{\omega}{a} = -2\tan^{-1}\frac{\omega}{a}$$
It is $0°$ at $\omega = 0$, $-90°$ at $\omega = a$, and tends to $-180°$ at high frequency. (Some books write $\dfrac{s - a}{s + a}$; that is just $-1$ times ours, which adds a fixed $180°$ and changes nothing else.)

```formula
**All-pass:** poles and zeros are **mirror images about the $j\omega$ axis** (pole at $-a$, zero at $+a$).
$$G(s) = \frac{a - s}{a + s}: \qquad |G(j\omega)| = 1 \text{ at all } \omega, \qquad \angle G(j\omega) = -2\tan^{-1}\frac{\omega}{a}$$
Higher order: $\dfrac{s^2 - bs + c}{s^2 + bs + c}$ (complex pole pair on the left, zero pair mirrored on the right).
```

```example Output of an all-pass filter
Find the steady-state output of $G(s) = \dfrac{2 - s}{2 + s}$ for the input $3\sin 2t$.
:::given $\given{a = 2}$, input amplitude $\given{3}$, $\given{\omega = 2\ \text{rad/s}}$
:::find the output
:::idea An all-pass changes only the phase, not the size.
:::step Gain of an all-pass.
$|G(j2)| = 1$, so amplitude $= 3\times1 = 3$
:::step Phase: $\fx{-2\tan^{-1}(\omega/a)}$
$-2\tan^{-1}(2/2) = -2\times45° = -90°$
:::step Check directly: $G(j2) = \dfrac{2 - j2}{2 + j2} = \dfrac{1 - j}{1 + j}$; multiply top and bottom by $1 - j$.
$\dfrac{(1 - j)^2}{(1 + j)(1 - j)} = \dfrac{1 - 2j + j^2}{1 + 1} = \dfrac{-2j}{2} = -j$
:::answer $\ans{c(t) = 3\sin(2t - 90°) = -3\cos 2t}$. Sense check: $-j$ has size 1 and angle $-90°$, matching both steps.
:::more **A tape recorder with a delay head:** the same loudness, only later.

**Wrong turns**
- Phase −45: only the pole counted; the zero on the right turns the same way.
- (2 − s) taken as zero on the left: phase cancels: 0.
- Amplitude 3 × (√8/√8) ✓.

**Range of phase:** 0 at ω = 0 to −180° at ∞; at ω = a just −90°.

**Step response:** starts at −1 (G(∞) = −1), ends at +1: 1 − 2e^(−2t): first the wrong way ✓ RHP zero.

**What for?** Phase shifters, delay lines, sound effects; Padé approximation of a dead time T: (1 − sT/2)/(1 + sT/2): here T = 1 s: at ω = 2: true delay phase −114.6°, Padé −90°: good only for small ω.

**Closing a loop around it** reduces the phase margin without any change of gain: that is why dead time is so nasty.
:::remember **Gain 1, phase −2 tan⁻¹(ω/a).**
```

```example Spot the all-pass
Which of these are all-pass and stable? (i) $\dfrac{s - 3}{s + 3}$ (ii) $\dfrac{s + 3}{s - 3}$ (iii) $\dfrac{s - 2}{s + 3}$
:::given three transfer functions
:::find all-pass and stable
:::idea Zero and pole must be mirror images, with the pole on the left.
:::step (i): zero $+3$, pole $-3$: mirror images, pole on the left.
all-pass, stable
:::step (ii): zero $-3$, pole $+3$: mirror images, so gain 1, but the pole is on the right.
all-pass, **unstable**
:::step (iii): zero $+2$, pole $-3$: not mirror images. At $\omega = 0$:
$|G(j0)| = 2/3$, not 1: not all-pass
:::answer $\ans{\text{only (i)}}$. A useful all-pass has its poles on the left and its zeros on the right.
:::more **A mirror on the axis:** pole left, zero right, at equal distance.

**Wrong turns**
- (ii) chosen for "gain 1".
- (iii): "one zero, one pole".
- Sign outside: (3 − s)/(3 + s) also all-pass ✓.

**Second order:** (s² − 2s + 5)/(s² + 2s + 5) ✓ pairs mirrored.

**Discrete version:** zero at 1/a* for pole at a: (z⁻¹ − a)/(1 − az⁻¹): mirror at the unit **circle**.

**Every** non-minimum-phase system = minimum-phase × all-pass: (s − 2)/(s + 3) = (s + 2)/(s + 3) × (s − 2)/(s + 2): same gain, extra phase: standard decomposition, asked for marks.

**From a Bode plot:** gain plot alone cannot tell (s + 2) from (s − 2): the phase does: "minimum phase" is the statement that lets us skip the phase plot.

**Gain of (iii) at ∞:** 1; at 0: ⅔.
:::remember **(s − a)/(s + a).**
```

```remember
- A zero in the right half makes a system **non-minimum phase**: it adds extra phase lag for the same gain. A stable all-pass is the purest example, since all its zeros are on the right.
- Any stable non-minimum-phase system = (a minimum-phase system with the same gain) × (an all-pass).
- The step response of $\dfrac{a - s}{a + s}$ starts at $-1$ and ends at $+1$: it first moves the **wrong way**, a typical sign of a right-half zero.
```

## Relative stability: how far to the left?

Two systems can both be stable, yet one is "barely" stable and the other "strongly" stable. Look at system A with poles $-0.3 \pm j2$ and system B with poles $-3 \pm j2$. Both are on the left. But A's term $e^{-0.3t}\sin 2t$ shrinks slowly, while B's term $e^{-3t}\sin 2t$ is gone almost at once. Also, a small change in A's parameters (aging, heat) could push its poles across the axis; B has a big safety gap, like a car driven well away from the edge of the road.

![Pole pair A close to the jω axis dies slowly; pair B far to the left dies fast; all poles left of the line s = −σ die at least as fast as e^(−σt)](fig:ct3-relative)

From chapter 2, a term $e^{-\sigma t}$ settles (within 2 %) in about $4/\sigma$ seconds. So the **distance of the closest pole from the $j\omega$ axis** measures how strongly stable the system is.

```definition
**Relative stability** tells how stable a system is. One simple measure: if every closed-loop pole lies to the left of the vertical line $s = -\sigma$, every term dies at least as fast as $e^{-\sigma t}$, and the 2 % settling time is at most about $4/\sigma$. The pole closest to the axis (the **dominant** pole) sets this.
(Gain margin and phase margin, from frequency response, are the other measures of relative stability.)
```

```example Which is more stable?
System A has poles $-0.3 \pm j2$; system B has poles $-3 \pm j2$. Compare their settling times.
:::given $\given{\sigma_A = 0.3}$, $\given{\sigma_B = 3}$
:::find settling time of each
:::idea Both are stable, but one takes ten times as long.
:::step A: $\fx{t_s \approx 4/\sigma}$
$4/0.3 = 13.3\ \text{s}$
:::step B:
$4/3 = 1.33\ \text{s}$
:::answer $\ans{A: 13.3\ \text{s},\ B: 1.33\ \text{s}}$. Both are absolutely stable; B is relatively more stable. Topic 2 shows how Routh can check "all poles left of $s = -\sigma$" without finding them.
:::more **Two swings with the same rhythm, one in water:** both stop, but not equally soon.

**Wrong turns**
- "Both stable, so equal".
- Swing frequency 2 thought to decide.
- 4/2.

**ζ:** A: 0.3/2.02 = 0.148: 62% overshoot; B: 3/3.6 = 0.83: 0.9%: also calmer.

**Three measures of relative stability:** distance from the axis (σ), damping ratio, gain and phase margin: three languages for the same: how far from trouble.

**Why does it matter?** Parameters drift: if a gain change shifts poles by 0.5 to the right, A becomes unstable, B hardly notices.

**Power systems:** low-frequency swings between regions: σ = 0.05 to 0.3: 0.5 Hz: they need more than 10 s: stabilisers (PSS) push σ to the left: exactly case A → B.

**Number of swings:** A: 13.3/3.14 = 4.2; B: 0.4.
:::remember **t_s = 4/σ.**
```

## How the exam asks it

```remember
- Stable (BIBO and absolute) ⇔ **all closed-loop poles strictly in the left half** of the $s$-plane. Reason: each pole $p$ gives a term $e^{pt}$ whose size is $e^{\sigma t}$.
- Stability depends only on the closed-loop poles (roots of $1 + G(s)H(s) = 0$), not on the zeros or the input. Feedback can stabilise an unstable plant ($k/(s^2 + 4s - 5)$ needs $k > 5$).
- Marginal: **simple** poles on the $j\omega$ axis, none on the right. Steady oscillation at the axis frequency; not BIBO stable.
- Repeated poles on the axis: unstable ($t$, $t\sin\omega t$). Repeated poles on the left: still stable.
- Necessary: no missing term, all coefficients of one sign. Enough by itself only for order 1 and 2.
- A right-half pole cancelled by a zero is still there: not internally stable.
- All-pass: pole and zero mirror images about the $j\omega$ axis; $|G(j\omega)| = 1$; phase $-2\tan^{-1}(\omega/a)$.
- Relative stability: how far left the closest pole is; settling time about $4/\sigma$.
```

```watchout
- Positive coefficients guarantee stability **only** for first- and second-order polynomials ($s^3 + s^2 + 2s + 8$ is unstable).
- "Marginally stable" is **not** stable in the BIBO sense.
- A ramp output is unbounded even though it never "blows up" fast.
- Do not cancel $(s - 1)$ against $(s - 1)$ and call the system stable.
- $\dfrac{s + 3}{s - 3}$ has gain 1 everywhere but is **unstable**: all-pass does not mean stable.
```

**Typical GATE-style question:** The system with characteristic equation $s^3 + 2s^2 - s + 5 = 0$ is (A) stable (B) marginally stable (C) unstable (D) cannot say without Routh. Answer: (C), a coefficient is negative, so at least one root is in the right half.
