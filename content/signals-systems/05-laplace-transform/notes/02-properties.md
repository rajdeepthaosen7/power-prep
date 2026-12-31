## Why properties matter

Nobody integrates $\int f(t)e^{-st}dt$ again for every new signal. A builder does not make every house from sand; he makes bricks once and then puts them together. Our bricks are the pairs of lesson 1. The **properties** are the ways of putting bricks together: shift a signal, damp it, squeeze it, differentiate it, integrate it, multiply it by $t$, convolve it.

Each property below is **derived from the definition in a few lines**, so you never need to trust a table. Then it is used on examples, easy to hard. At the end, all of them sit together in one box for revision.

Throughout, $f(t)$ is a signal that starts at $t = 0$ and $F(s) = \int_{0^-}^{\infty} f(t)e^{-st}dt$ is its transform.

## 1. Linearity: transform each part

The integral of a sum is the sum of the integrals, and a constant can come out of an integral:

$$\int_{0^-}^{\infty}\big[a f(t) + b g(t)\big]e^{-st}dt = a\int_{0^-}^{\infty} f e^{-st}dt + b\int_{0^-}^{\infty} g e^{-st}dt = aF(s) + bG(s)$$

```example A signal made of three bricks
:::given
$f(t) = 3 - 2e^{-4t} + 5\sin 2t$, for $t \ge 0$.
:::find
$F(s)$.
:::idea Each brick by itself, then add.
:::step The constant 3 is $3u(t)$
$\dfrac3s$
:::step $-2e^{-4t}$: table with $a = 4$
$-\dfrac{2}{s+4}$
:::step $5\sin2t$: $\omega = 2$, so $\dfrac{\omega}{s^2+\omega^2} = \dfrac{2}{s^2+4}$; times 5
$\dfrac{10}{s^2+4}$
:::answer
$F(s) = \dfrac3s - \dfrac{2}{s+4} + \dfrac{10}{s^2+4}$.
:::more **A shopping bill:** each item by itself, then the sum.

**Wrong turns**
- 5 · 2/(s² + 4) = 10 ✓, but 5/(s² + 4) is written often.
- 3 → 3: a constant is a step here, not an impulse.
- −2/(s − 4).

**Check by the start:** f(0) = 3 − 2 + 0 = 1; sF at ∞: 3 − 2 + 0 = 1 ✓: ten seconds and all signs are tested.

**End:** no final value because of the sine.

**Poles:** 0, −4, ±j2: read back: steady part, dying part, swing ✓.

**What is not linear?** Products: L{f · g} is not F · G. So sin 2t cos 2t first becomes ½ sin 4t: 2/(s² + 16) ✓.

**Typical one-mark question:** "L{(1 + e^(−t))²}" = 1 + 2e^(−t) + e^(−2t): 1/s + 2/(s + 1) + 1/(s + 2) ✓ multiply out first.
:::remember **Linearity: factors just go along.**
```

## 2. Time shift: a delay multiplies by $e^{-sT}$

Think of an echo: the same sound, arriving $T$ seconds later. A **delayed** signal is the whole picture slid $T$ seconds to the right: $f(t - T)\,u(t - T)$. The factor $u(t - T)$ makes sure it is zero before it "arrives".

![A ramp, the same ramp delayed by 2, and the wrong signal t·u(t-2) that is chopped instead of slid](fig:ss5-time-shift)

**Derivation.** The delayed signal is zero before $t = T$, so the integral starts at $T$:

$$\mathcal L\{f(t-T)u(t-T)\} = \int_{T}^{\infty} f(t - T)\,e^{-st}\,dt$$

Put $\tau = t - T$ (the time since the signal arrived). Then $t = \tau + T$, $dt = d\tau$, and $t = T$ becomes $\tau = 0$:

$$= \int_0^\infty f(\tau)\,e^{-s(\tau + T)}\,d\tau = e^{-sT}\int_0^\infty f(\tau)\,e^{-s\tau}\,d\tau = e^{-sT}F(s)$$

The factor $e^{-sT}$ does not depend on $\tau$, so it came out of the integral. **A delay of $T$ attaches a "delay tag" $e^{-sT}$**; the rest of the transform is unchanged.

```example A delayed ramp
:::given
$f(t) = (t - 2)\,u(t - 2)$.
:::find
$F(s)$.
:::idea The whole ramp is slid, so only the tag comes on.
:::step It is the ramp $t\,u(t)$ slid by $T = 2$. The ramp's transform
$\dfrac{1}{s^2}$
:::step Attach the delay tag $e^{-2s}$
$\dfrac{e^{-2s}}{s^2}$
:::answer
$\dfrac{e^{-2s}}{s^2}$.
:::more **The whole hill moved two metres:** its shape is the same.

**Wrong turns**
- e^(−2s)/s² for t · u(t − 2): next example.
- 1/(s − 2)².
- (1/s²) − 2/s: that is t − 2 from t = 0 on: starts at −2.

**Look at the letters:** the same (t − 2) in the function and in the step ✓: only then the simple rule.

**Test at s = 1:** ∫₂^∞(t − 2)e^(−t)dt = e^(−2) ✓.

**More of this kind:** sin(3(t − 1))u(t − 1): 3e^(−s)/(s² + 9); e^(−(t−4))u(t − 4): e^(−4s)/(s + 1) ✓.

**In a circuit:** the ramp generator starts 2 s late: the whole answer is the old one, 2 s later: time invariance ✓.

**Units:** s · T must be a pure number.
:::remember **f(t − T)u(t − T) → e^(−sT)F(s).**
```

```example The trap: chopped, not slid
:::given
$g(t) = t\,u(t - 2)$: zero until $t = 2$, then it equals $t$ (so it jumps straight to 2).
:::find
$G(s)$.
:::idea The ramp is cut here, not slid. First write it with (t − 2).
:::step This is **not** a slid ramp. Rewrite $t$ as $(t - 2) + 2$
$g(t) = (t - 2)u(t - 2) + 2\,u(t - 2)$
:::step First part: the delayed ramp
$\dfrac{e^{-2s}}{s^2}$
:::step Second part: a delayed step of height 2
$\dfrac{2e^{-2s}}{s}$
:::step Add, over the common denominator $s^2$
$\dfrac{e^{-2s}(1 + 2s)}{s^2}$
:::answer
$G(s) = \dfrac{e^{-2s}(1 + 2s)}{s^2}$. Sense check: the extra $\dfrac{2e^{-2s}}{s}$ is exactly the jump of 2 at $t = 2$ that the picture shows.
:::more **A cake cut at 2:** the left part is thrown away, the rest stays in its place.

**Wrong turns**
- e^(−2s)/s²: the hill moved: would start at 0, not at 2.
- 2e^(−2s)/s² .
- (1/s²) · e^(−2s) · t.

**General recipe:** g(t)u(t − T): write G as L{g(t + T)} · e^(−sT) ✓: here g(t + 2) = t + 2 → 1/s² + 2/s. No thinking about pictures needed.

**More examples:** t²u(t − 1): (t + 1)² = t² + 2t + 1: e^(−s)(2/s³ + 2/s² + 1/s) ✓. sin t · u(t − π): sin(t + π) = −sin t: −e^(−πs)/(s² + 1) ✓. e^(−t)u(t − 3): e^(−3) · e^(−3s)/(s + 1) ✓.

**Test at s = 1:** ∫₂^∞ te^(−t)dt = 3e^(−2) = 0.406; formula e^(−2)(3)/1 ✓.

**In exams** four options: each belongs to one slip: do the test with s = 1: safest.
:::remember **t = (t − 2) + 2.**
```

## 3. Shift in $s$: multiplying by $e^{-at}$

**Derivation.** Multiply $f(t)$ by $e^{-at}$ and transform:

$$\mathcal L\{e^{-at}f(t)\} = \int_{0^-}^{\infty} f(t)\,e^{-at}e^{-st}\,dt = \int_{0^-}^{\infty} f(t)\,e^{-(s+a)t}\,dt = F(s + a)$$

The last integral is the definition of $F$ with $s + a$ written wherever $s$ was. So **damping a signal by $e^{-at}$ slides its whole transform by $a$**: every pole moves $a$ units to the **left** in the s-plane.

![Multiplying sin 3t by e^(-t) moves its poles from ±j3 to -1±j3, and the steady wave becomes a decaying one](fig:ss5-s-shift)

This is the property behind the damped sine and cosine pairs of lesson 1.

```example A growing sinusoid
:::given
$f(t) = e^{2t}\sin5t\;u(t)$.
:::find
$F(s)$.
:::idea A factor e^(at) moves the poles.
:::step Start from $\sin5t$
$\dfrac{5}{s^2 + 25}$
:::step Multiplying by $e^{+2t}$ means $a = -2$: write $s - 2$ in place of $s$
$\dfrac{5}{(s-2)^2 + 25}$
:::answer
$\dfrac{5}{(s-2)^2 + 25}$. Poles at $2 \pm j5$, in the right half: a growing wave. (Watch the sign: $e^{+2t}$ → $s - 2$.)
:::more **A microphone that howls:** louder and louder.

**Wrong turns**
- (s + 2)² + 25.
- 5/(s² + 25 − 2).
- s − 2 only in one place, if s stands also on top (for cos).

**With cosine:** (s − 2)/((s − 2)² + 25) ✓ both places.

**Written out:** 5/(s² − 4s + 29): from this form back: square: (s − 2)² + 25 ✓.

**Sign rule in words:** multiply by e^(−at): **plus** a: poles move left by a: dies; by e^(+2t): poles move right.

**Doubling time:** 0.35 s; in one period (1.26 s) grows 12 times.

**Unstable by a glance:** the coefficient −4: Routh ✓.

**In control:** ζ negative: −2/√29 = −0.37.

**Fourier transform:** does not exist.
:::remember **e^(+2t): s → s − 2.**
```

```example A power of t, damped
:::given
$f(t) = t^2e^{-3t}$.
:::find
$F(s)$.
:::idea First without damping, then shift s.
:::step Start from $t^2$
$\dfrac{2!}{s^3} = \dfrac{2}{s^3}$
:::step Write $s + 3$ in place of $s$
$\dfrac{2}{(s+3)^3}$
:::answer
$\dfrac{2}{(s+3)^3}$: a triple pole at $-3$.
:::more **A splash in honey:** rises, hesitates, dies.

**Wrong turns**
- 2/(s³ + 3).
- 1/(s + 3)³: factorial.
- 2/(s + 3)².
- 2/(s − 3)³.

**Check by area:** F(0) = 2/27 = ∫t²e^(−3t)dt ✓.

**Peak:** t = 2/3 s: value 0.444 · e^(−2) = 0.060.

**Start:** order gap 3: f(0) = 0, f′(0) = 0, f″(0) = 2 ✓: lim s³F.

**Three equal RC stages** (buffered): 1/(s + 3)³ → ½t²e^(−3t) ✓.

**In probability:** waiting time for the third event (Erlang).

**Rule of two steps** (first the power, then the shift) works for all: t sin 2t · e^(−t): first 4s/(s² + 4)², then s + 1 ✓.

**Triple pole:** in partial fractions three terms are needed.
:::remember **tⁿ → n!/s^(n+1), then s → s + a.**
```

## 4. Time scaling: squeezing time

$f(at)$ with $a > 1$ is the same signal run **faster**: everything that took 1 second now takes $1/a$ seconds, like a film played at double speed.

**Derivation.** Put $\tau = at$, so $t = \tau/a$ and $dt = d\tau/a$:

$$\mathcal L\{f(at)\} = \int_0^\infty f(at)\,e^{-st}\,dt = \int_0^\infty f(\tau)\,e^{-s\tau/a}\,\frac{d\tau}{a} = \frac1a\,F\!\left(\frac sa\right)$$

![Squeezing time by 2 makes e^(-t) into e^(-2t); its pole moves from -1 to -2, twice as far out](fig:ss5-scaling)

So squeezing time by $a$ **stretches** the s-plane by $a$: a pole at $p$ moves to $ap$. Faster signals have poles further from the origin.

```example Check the scaling rule
:::given
$\mathcal L\{e^{-t}\} = \dfrac{1}{s+1}$.
:::find
$\mathcal L\{e^{-2t}\}$ by scaling with $a = 2$.
:::idea Twice as fast in time, twice as wide in s.
:::step $\dfrac1a F\!\left(\dfrac sa\right)$
$\dfrac12\cdot\dfrac{1}{s/2 + 1}$
:::step Multiply top and bottom of the fraction by 2
$\dfrac12\cdot\dfrac{2}{s + 2}$
:::answer
$\dfrac{1}{s+2}$, which agrees with the table ✓.
:::more **A film run at double speed.**

**Wrong turns**
- 2/(2s + 1): 1/(s + ½): slow motion instead.
- ½ forgotten: 2/(s + 2).
- 1/(2(s + 1)).

**Area:** ∫e^(−2t) = ½ ✓ = F(0).

**Start value stays:** 1 ✓: s/(s + 2) → 1: speed does not change the height.

**Meaning for poles:** all distances from the origin × a: faster signals have poles further out.

**With a circuit:** all C halved (R same): twice as quick: "frequency scaling": filter tables are made for 1 rad/s and then scaled ✓.

**sin 2t from sin t:** ½ · 1/(s²/4 + 1) = 2/(s² + 4) ✓.

**Combined with delay:** f(2t − 6) = f(2(t − 3)): ½F(s/2)e^(−3s) ✓: 3, not 6.

**Negative a:** only two-sided.
:::remember **(1/a)F(s/a).**
```

## 5. Differentiation: $d/dt$ becomes "multiply by $s$"

This is the property that turns differential equations into algebra.

**Derivation.** Use integration by parts on $\int_{0^-}^{\infty} f'(t)e^{-st}dt$, taking "$u$" $= e^{-st}$ (so $du = -se^{-st}dt$) and "$dv$" $= f'(t)dt$ (so $v = f(t)$):

$$\mathcal L\{f'\} = \Big[f(t)\,e^{-st}\Big]_{0^-}^{\infty} - \int_{0^-}^{\infty} f(t)\,(-s)e^{-st}\,dt$$

- The bracket: at $\infty$, $f(t)e^{-st} \to 0$ inside the ROC (the damping wins); at $0^-$ it is $f(0^-)\cdot1$. So the bracket is $0 - f(0^-)$.
- The integral: the $-s$ comes out as $+s$, leaving $sF(s)$.

```formula
$$\mathcal L\{f'(t)\} = sF(s) - f(0^-)$$
$$\mathcal L\{f''(t)\} = s^2F(s) - s\,f(0^-) - f'(0^-)$$
$f(0^-)$ = the value just before $t = 0$ (the initial condition).
```

The second line comes from using the first line twice. Call $g = f'$. Then $\mathcal L\{g'\} = sG(s) - g(0^-)$, and $G(s) = sF(s) - f(0^-)$. So $\mathcal L\{f''\} = s\big[sF - f(0^-)\big] - f'(0^-)$, which opens out to the line above.

**Why $0^-$ and not $0^+$?** Take $f(t) = e^{-t}u(t)$. Just before $t = 0$ it is 0; just after, it is 1. It **jumps**. The slope of a jump is an impulse, so $f'(t)$ contains $\delta(t)$ as well as the smooth slope $-e^{-t}$.

![e^(-t)u(t) jumps from 0 to 1 at t = 0, so its derivative is an impulse δ(t) plus -e^(-t)](fig:ss5-diff-jump)

The rule with $0^-$ catches the impulse: $sF(s) - f(0^-) = \dfrac{s}{s+1} - 0 = \dfrac{(s+1) - 1}{s+1} = 1 - \dfrac{1}{s+1}$. The "1" is $\delta(t)$ and $-\dfrac{1}{s+1}$ is $-e^{-t}$, exactly the picture. Using $f(0^+) = 1$ instead would give $\dfrac{s}{s+1} - 1 = -\dfrac{1}{s+1}$: the impulse is lost. So we start everything at $0^-$, just before the switch.

```example Find cos from sin, without integrating
:::given
$\sin\omega t \leftrightarrow \dfrac{\omega}{s^2+\omega^2}$, and $\sin 0 = 0$.
:::find
$\mathcal L\{\cos\omega t\}$.
:::idea A derivative is a multiplication by s.
:::step Differentiate: $\dfrac{d}{dt}\sin\omega t$
$\omega\cos\omega t$
:::step Rule: $sF(s) - f(0^-)$ with $f(0^-) = 0$
$s\cdot\dfrac{\omega}{s^2+\omega^2} - 0$
:::step So $\omega\cdot\mathcal L\{\cos\omega t\} = \dfrac{\omega s}{s^2+\omega^2}$; divide by $\omega$
$\dfrac{s}{s^2+\omega^2}$
:::answer
$\cos\omega t \leftrightarrow \dfrac{s}{s^2+\omega^2}$, the same as lesson 1 ✓.
:::more **Speed from position:** derivative costs one multiplication.

**Wrong turns**
- −f(0) forgotten: harmless here, not in the next step.
- Sine from cosine: derivative −ω sin: s · s/(s² + ω²) − 1 = −ω²/(s² + ω²) ✓: here the f(0) = 1 is needed.
- Divided by ω twice.

**Second derivative:** s²F − sf(0) − f′(0) ✓: differential equations.

**Test for sine:** f″ = −ω²f: s²F − ω = −ω²F → F = ω/(s² + ω²) ✓: so the pair can be derived without any integral at all: from its own differential equation: elegant.

**In circuits:** v_L = L di/dt: V = sLI − Li₀; i_C = C dv/dt: I = sCV − Cv₀ ✓ the starting energy comes in just by this term.

**0⁻ or 0⁺?** Take 0⁻: then jumps give impulses by themselves.
:::remember **f′ → sF − f(0).**
```

```example Use the derivative instead of integrating
:::given
$\mathcal L\{2\sqrt{t/\pi}\} = s^{-3/2}$.
:::find
$\mathcal L\{1/\sqrt{\pi t}\}$.
:::idea See first that one function is the slope of the other.
:::step Notice: $2\sqrt{t/\pi} = \dfrac{2}{\sqrt\pi}\,t^{1/2}$; its derivative is $\dfrac{2}{\sqrt\pi}\cdot\dfrac12 t^{-1/2}$
$\dfrac{1}{\sqrt{\pi t}}$
:::step So the wanted signal is $f'(t)$, and $f(0^-) = 0$
$sF(s) - 0$
:::step Multiply
$s\cdot s^{-3/2}$
:::answer
$s^{-1/2}$. (GATE 2015.) Trap: differentiating $F$ with respect to $s$ is a different property (number 7).
:::more **Look for a relative** before you try to break a door open.

**Wrong turns**
- −dF/ds = 1.5s^(−5/2): rule for t · f.
- s^(−5/2): divided.
- √π worked out: not necessary.

**Known by heart for GATE:** 1/√(πt) ↔ 1/√s; 2√(t/π) ↔ s^(−3/2) ✓.

**General:** t^p ↔ Γ(p + 1)/s^(p+1): p = −½: Γ(½) = √π: √π/√s, divided by √π ✓ second way.

**Where does 1/√s live?** Heat flowing into the ground, skin effect, a cable of R and C only: "half-order" systems: voltage at a long RC cable.

**Exam sense:** the given pair is always a hint: first find how the asked function is related: derivative, integral, × t, shift, scaling: five candidates: test which fits ✓.
:::remember **Then only multiply by s.**
```

## 6. Integration: "divide by $s$"

Let $g(t) = \int_{0^-}^{t} f(\tau)\,d\tau$, the **area under $f$ collected so far**, from the start up to time $t$.

![Left: f = e^(-t) with the area up to time t shaded. Right: that area g(t) = 1 - e^(-t), growing towards 1](fig:ss5-integral-area)

**Derivation.** Run the differentiation rule backwards. The derivative of $g$ is $f$ (the area grows at the rate of the current height). And $g(0^-) = 0$ (no area collected yet). So

$$F(s) = \mathcal L\{g'\} = sG(s) - 0 \quad\Rightarrow\quad G(s) = \frac{F(s)}{s}$$

```example Area under a decaying exponential
:::given
$f(t) = e^{-t}$.
:::find
The transform of its running area $g(t)$, and $g(t)$ itself.
:::idea Adding up is division by s.
:::step $F(s)$
$\dfrac{1}{s+1}$
:::step Divide by $s$
$G(s) = \dfrac{1}{s(s+1)}$
:::step Direct integration: $\int_0^t e^{-\tau}d\tau = \left[-e^{-\tau}\right]_0^t$
$1 - e^{-t}$
:::answer
$\dfrac{1}{s(s+1)} \leftrightarrow 1 - e^{-t}$. The same chain explains the table: step $\dfrac1s$ → ramp $\dfrac{1}{s^2}$ → $\dfrac{t^2}{2}$ is $\dfrac{1}{s^3}$, each one the area under the one before.
:::more **A tank with an ever thinner inflow:** fills toward a limit.

**Wrong turns**
- 1/(s + 1)²: product with itself.
- s/(s + 1).
- g = −e^(−t).

**Limit:** 1 = F(0) ✓: the whole area = value of F at 0: always.

**Partial fractions:** 1/s − 1/(s + 1) ✓ second way.

**Circuit:** charge of a capacitor = integral of the current: V = I/(sC) ✓.

**Step answer = integral of the impulse answer** ✓ the same statement in system words: H/s.

**Area twice:** 1/(s²(s + 1)): t − 1 + e^(−t) ✓ next lesson.

**For signals with mean:** ∫ of a sine: 1/(s(s² + 1)) → 1 − cos t: always positive: the inrush flux of a transformer switched on at zero crossing ✓ a lovely link: doubled flux.
:::remember **∫f → F/s.**
```

## 7. Multiplying by $t$: "minus $d/ds$"

**Derivation.** Differentiate the definition with respect to $s$. Only $e^{-st}$ contains $s$, and $\dfrac{d}{ds}e^{-st} = -t\,e^{-st}$:

$$\frac{dF}{ds} = \int_{0^-}^{\infty} f(t)\,(-t)\,e^{-st}\,dt = -\mathcal L\{t\,f(t)\}$$

```formula
$$\mathcal L\{t\,f(t)\} = -\frac{dF(s)}{ds}, \qquad \mathcal L\{t^n f(t)\} = (-1)^n\frac{d^nF}{ds^n}$$
```

Check it on the table: $\mathcal L\{t e^{-at}\} = -\dfrac{d}{ds}\dfrac{1}{s+a} = -\left(-\dfrac{1}{(s+a)^2}\right) = \dfrac{1}{(s+a)^2}$ ✓.

```example t times a function
:::given
$\mathcal L\{f\} = \dfrac{1}{s^2 + s + 1}$.
:::find
$\mathcal L\{t\,f(t)\}$.
:::idea A factor t is a slope in s, with a minus.
:::step Rule: $-\dfrac{dF}{ds}$, with $F = (s^2+s+1)^{-1}$
$-\dfrac{d}{ds}(s^2+s+1)^{-1}$
:::step Chain rule: bring the power down, lower it by one, times the inside's derivative $2s + 1$
$-\left[-(s^2+s+1)^{-2}(2s+1)\right]$
:::step The two minus signs cancel
$\dfrac{2s+1}{(s^2+s+1)^2}$
:::answer
$\dfrac{2s+1}{(s^2+s+1)^2}$. (GATE 2012; forgetting the minus sign gives the wrong option with $-(2s+1)$.)
:::more **The slope of a hill in the s-world is a factor t in ours.**

**Wrong turns**
- −(2s + 1) on top: a planted option.
- Only F squared, without 2s + 1.
- Minus twice: +.

**Check at s = 0:** ∫tf dt = 1; formula 1/1 ✓. Is it sensible? For small s, F ≈ 1 − s: area 1, first moment 1 ✓.

**Used backward:** 2s/(s² + 1)² → t sin t ✓; ln((s + 3)/(s + 1)): derivative is simple: −d/ds: 1/(s + 1) − 1/(s + 3) → tf = e^(−t) − e^(−3t): f = (e^(−t) − e^(−3t))/t ✓ the way to handle logs.

**t²f:** +d²F/ds².

**Division by t:** ∫ₛ^∞F du.

**Center of gravity in time:** −F′(0)/F(0) = 1 s: "mean delay" of a system: Elmore delay in chips ✓.
:::remember **tf → −dF/ds.**
```

```example t times a sine
:::given
$f(t) = t\sin\omega t$.
:::find
$F(s)$.
:::idea The same rule with the sine.
:::step Start from $\dfrac{\omega}{s^2+\omega^2} = \omega(s^2+\omega^2)^{-1}$
$\dfrac{d}{ds}: \;\omega\cdot\left[-(s^2+\omega^2)^{-2}\cdot 2s\right]$
:::step Simplify
$-\dfrac{2\omega s}{(s^2+\omega^2)^2}$
:::step Put the minus sign in front
$\dfrac{2\omega s}{(s^2+\omega^2)^2}$
:::answer
$t\sin\omega t \leftrightarrow \dfrac{2\omega s}{(s^2+\omega^2)^2}$: a **double** pair of poles on the $j\omega$ axis gives a wave whose size grows like $t$ (resonance).
:::more **A child on a swing, pushed at each return:** higher and higher.

**Wrong turns**
- −2ωs.
- 2ω/(s² + ω²)²: s lost.
- One pole pair only.

**Its brother:** t cos ωt ↔ (s² − ω²)/(s² + ω²)² ✓.

**And the clean one:** 2ω³/(s² + ω²)² ↔ sin ωt − ωt cos ωt ✓ used in inverse problems.

**When does it occur?** An L-C circuit fed exactly at its own frequency: output amplitude ~ t: until something breaks or R limits it: V = E·ω₀t/2.

**Double pole on the axis = unstable** though each single pole there is only "marginal" ✓ an important MCQ.

**Test:** small t: tωt = ωt²: → 2ω/s³ ✓ for large s.

**In mechanics:** soldiers do not march in step over a bridge.
:::remember **2ωs/(s² + ω²)²: double poles, grows.**
```

## 8. Convolution: the key to systems

Chapter 2 showed that an LTI system's output is the **convolution** of the input $x(t)$ with the impulse response $h(t)$:

$$y(t) = x(t) * h(t) = \int_0^t x(\tau)\,h(t - \tau)\,d\tau$$

(for signals that start at $t = 0$). Doing this by hand means "flip, slide, multiply, add up" for every single $t$. In $s$ it becomes one multiplication.

**Derivation.** Write the transform of $y$, and write $h(t - \tau)u(t - \tau)$ so the inner integral may run to $\infty$:

$$Y(s) = \int_0^\infty \left[\int_0^\infty x(\tau)\,h(t-\tau)u(t-\tau)\,d\tau\right] e^{-st}\,dt$$

Swap the order of the two integrals (we may, since both converge in the ROC), and take $x(\tau)$ out of the inner one, because it does not depend on $t$:

$$Y(s) = \int_0^\infty x(\tau)\left[\int_0^\infty h(t-\tau)u(t-\tau)\,e^{-st}\,dt\right]d\tau$$

The inner bracket is the transform of $h$ **delayed by $\tau$**. By property 2 it equals $e^{-s\tau}H(s)$. So

$$Y(s) = \int_0^\infty x(\tau)\,e^{-s\tau}H(s)\,d\tau = H(s)\int_0^\infty x(\tau)\,e^{-s\tau}\,d\tau = H(s)\,X(s)$$

![The same system in time (y = x * h, an integral for every t) and in s (Y = H·X, one multiplication)](fig:ss5-conv-product)

```formula
$$x(t) * h(t) \;\leftrightarrow\; X(s)\,H(s)$$
```

This one line is why the Laplace transform is the main tool of system analysis (lesson 5).

```example Convolve two exponentials both ways
:::given
$x(t) = e^{-t}u(t)$, $h(t) = e^{-2t}u(t)$.
:::find
$y = x * h$, first in $s$, then by the convolution integral as a check.
:::idea The hard sliding in time is a plain product in s.
:::step In $s$: multiply the transforms
$Y = \dfrac{1}{s+1}\cdot\dfrac{1}{s+2}$
:::step Split into simple fractions (lesson 3): $\dfrac{1}{s+1} - \dfrac{1}{s+2}$; back to time
$y = e^{-t} - e^{-2t}$
:::step Check in time: $\int_0^t e^{-\tau}e^{-2(t-\tau)}d\tau$; take $e^{-2t}$ out
$e^{-2t}\int_0^t e^{\tau}\,d\tau$
:::step Integrate
$e^{-2t}\left(e^{t} - 1\right)$
:::step Multiply out
$e^{-t} - e^{-2t}$
:::answer
$y(t) = (e^{-t} - e^{-2t})u(t)$ both ways ✓. The $s$ route needed no integral at all.
:::more **Two filters in a row:** hard with sliding pictures, easy with fractions.

**Wrong turns**
- e^(−3t): exponents added.
- (e^(−t) · e^(−2t)).
- e^(−2t) − e^(−t): negative.

**General:** (e^(−at) − e^(−bt))/(b − a) ✓ worth keeping; a = b: te^(−at).

**Peak:** t = ln 2 = 0.693: value 0.25 ✓.

**Area:** ½ = 1 · ½: product of the areas ✓ quick test: Y(0) = X(0)H(0).

**Start:** 0 with slope 1.

**When is the time way better?** With short pulses and pictures; with exponentials and sines always s.

**Same thing as** an RC with τ = ½ fed by a dying source with τ = 1; or drug level in the blood (absorbed and removed).

**Order does not matter:** x * h = h * x ✓.
:::remember **x * h → X·H.**
```

## 9. Periodic signals

A periodic signal repeats every $T$ seconds. Call its first period (from 0 to $T$, zero elsewhere) $f_1(t)$, with transform $F_1(s)$. Then the whole signal is the first period, plus a copy delayed by $T$, plus a copy delayed by $2T$, and so on.

![A periodic signal is its first period plus copies of it delayed by T, 2T, 3T and so on](fig:ss5-periodic)

**Derivation.** Each copy gets a delay tag (property 2):

$$F(s) = F_1(s)\left[1 + e^{-sT} + e^{-2sT} + e^{-3sT} + \cdots\right]$$

The bracket is a geometric series $1 + r + r^2 + \cdots$ with $r = e^{-sT}$. For $\sigma > 0$, $|r| < 1$, and the series adds up to $\dfrac{1}{1 - r}$. So

```formula
$$F(s) = \frac{F_1(s)}{1 - e^{-sT}} \qquad (F_1 = \text{transform of the first period alone})$$
```

```example A square wave
:::given
$f(t)$ = 1 for $0 < t < 1$, 0 for $1 < t < 2$, repeating with period $T = 2$.
:::find
$F(s)$.
:::idea Do one period, then divide for the repeats.
:::step First period: a pulse of width 1 (lesson 1)
$F_1 = \dfrac{1 - e^{-s}}{s}$
:::step Divide by $1 - e^{-2s}$
$F = \dfrac{1 - e^{-s}}{s\left(1 - e^{-2s}\right)}$
:::step Factor $1 - e^{-2s} = (1 - e^{-s})(1 + e^{-s})$, like $1 - x^2 = (1 - x)(1 + x)$
$F = \dfrac{1 - e^{-s}}{s(1 - e^{-s})(1 + e^{-s})}$
:::step Cancel $(1 - e^{-s})$
$\dfrac{1}{s(1 + e^{-s})}$
:::answer
$F(s) = \dfrac{1}{s\,(1 + e^{-s})}$.
:::more **A lighthouse:** know one turn and you know the night.

**Wrong turns**
- 1 − e^(−s) below: period 1.
- F₁ alone.
- F₁ · (1 − e^(−2s)).

**Why?** Each repeat brings one more factor e^(−2s): 1 + e^(−2s) + e^(−4s) and so on: a geometric series with the sum 1/(1 − e^(−2s)) ✓.

**Test at small s:** 1/(2s): mean value ½ as a step ✓.

**Square wave ±1:** 2 × this − 1/s = (1/s)(1 − e^(−s))/(1 + e^(−s)) = (1/s) tanh(s/2) ✓ standard result.

**Full-wave rectified sine:** (ω/(s² + ω²)) coth(πs/2ω).

**Poles:** at 0 and at ±jπ, ±j3π: exactly the odd harmonics ✓ Fourier series hidden in it.

**In a circuit:** L-R load of a square wave: one can also match the ends of a period: quicker for the steady state; Laplace gives the start-up too.
:::remember **F₁/(1 − e^(−sT)).**
```

## All the properties together

Every row below was derived above.

```formula
| Property | Time domain | $s$ domain | In words |
|---|---|---|---|
| Linearity | $af(t) + bg(t)$ | $aF(s) + bG(s)$ | transform each part |
| **Time shift** | $f(t - T)\,u(t - T)$ | $e^{-sT}F(s)$ | delay by $T$ → multiply by $e^{-sT}$ |
| **Shift in $s$** | $e^{-at}f(t)$ | $F(s + a)$ | multiply by $e^{-at}$ → write $s + a$ for $s$ |
| Time scaling | $f(at)$, $a > 0$ | $\dfrac1aF\left(\dfrac sa\right)$ | squeeze time → stretch $s$ |
| **Differentiation** | $f'(t)$ | $sF(s) - f(0^-)$ | differentiate → multiply by $s$ |
| Second derivative | $f''(t)$ | $s^2F(s) - sf(0^-) - f'(0^-)$ | |
| **Integration** | $\int_{0^-}^t f(\tau)d\tau$ | $\dfrac{F(s)}{s}$ | integrate → divide by $s$ |
| **Multiply by $t$** | $t\,f(t)$ | $-\dfrac{dF(s)}{ds}$ | |
| **Convolution** | $f(t) * g(t)$ | $F(s)\,G(s)$ | the key to system analysis |
| Periodic (period $T$) | $f(t + T) = f(t)$ | $\dfrac{F_1(s)}{1 - e^{-sT}}$ | first period ÷ $(1 - e^{-sT})$ |
```

## How the exam asks it

```remember
- Delay $T$ → $e^{-sT}$. Multiply by $e^{-at}$ → $F(s+a)$ (poles slide left by $a$).
- $d/dt$ → $s$ (minus the value at $0^-$). $\int$ → $1/s$.
- $t\,f(t)$ → $-dF/ds$.
- Convolution → product.
- $f(at)$ → $\frac1aF(s/a)$.
- Periodic → first period over $(1 - e^{-sT})$.
```

```watchout
- Time shift needs the **whole** function shifted: $f(t-T)u(t-T)$, not $f(t)u(t-T)$. Rewrite $t\,u(t-2)$ as $(t-2)u(t-2) + 2u(t-2)$ first.
- Shift in $s$ sign: $e^{-at}$ → $s + a$; $e^{+at}$ → $s - a$.
- Multiply by $t$ has a **minus** sign: $-dF/ds$.
- The differentiation rule uses $f(0^-)$, the value **before** the switch.
```

**Typical GATE-style question:** The Laplace transform of t·e^{−2t}u(t) is (A) 1/(s + 2) (B) 1/(s + 2)² (C) 2/(s + 2)² (D) s/(s + 2)². Answer: (B)
