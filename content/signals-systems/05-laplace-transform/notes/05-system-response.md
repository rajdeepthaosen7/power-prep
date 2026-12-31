## The transfer function

Chapter 2 told us that an LTI system (linear and time-invariant) is completely described by its **impulse response** $h(t)$: the output when the input is a unit impulse $\delta(t)$ and the system starts **at rest** (nothing stored in it: every capacitor uncharged, every inductor without current, every initial value zero). For any other input $x(t)$ the output is the convolution $y = x * h$.

Lesson 2 proved that convolution in time is multiplication in $s$. So in the s-domain a system is just a **multiplier**:

```definition
$$Y(s) = H(s)\,X(s), \qquad H(s) = \frac{Y(s)}{X(s)} = \mathcal L\{h(t)\}$$
- $H(s)$ is the **transfer function**: the ratio (output transform) ÷ (input transform), with the system starting at rest.
- $h(t)$, the output when the input is $\delta(t)$, is the **impulse response**. Since $\mathcal L\{\delta\} = 1$, $Y = H\cdot1$: the impulse response is simply $\mathcal L^{-1}\{H(s)\}$.
```

Three kinds of questions, three operations:
- output from input: $Y = H\,X$;
- input from output: $X = Y/H$;
- system from input and output: $H = Y/X$.

**Why "at rest"?** If something was stored before $t = 0$ (a charged capacitor), the output has an extra part caused by that energy, even with no input at all. That part does not scale with the input, so the ratio $Y/X$ would no longer describe the system alone. We handle stored energy separately, later in this lesson.

## From a differential equation to $H(s)$

Circuits and machines are described by differential equations. The differentiation property (lesson 2) with zero initial values says $\mathcal L\{y'\} = sY(s)$, $\mathcal L\{y''\} = s^2Y(s)$, and so on: **every $d/dt$ becomes a factor $s$**.

![Four moves: the differential equation, its s-domain form, the transfer function H = Y/X, and the impulse response by inverse transform](fig:ss5-ode-to-h)

```example Impulse response from a differential equation
:::given
$\dfrac{dy}{dt} + 3y = 2x$, system at rest.
:::find
$H(s)$ and $h(t)$.
:::idea Write s for each derivative; then it is only algebra.
:::step Transform each term ($dy/dt \to sY$)
$sY + 3Y = 2X$
:::step Take $Y$ out as a common factor
$(s + 3)Y = 2X$
:::step $H = Y/X$
$\dfrac{2}{s+3}$
:::step Inverse: $\dfrac{1}{s+a} \to e^{-at}u(t)$, times 2
$2e^{-3t}u(t)$
:::answer
$h(t) = 2e^{-3t}u(t)$. (GATE 2023.) The option $2e^{-3t}$ without $u(t)$ would exist before $t = 0$ too: not causal. Time constant $= 1/3$ s.
:::more **The machine's fingerprint** is taken with one short knock.

**Wrong turns**
- 2e^(−3t) for all t.
- 3e^(−2t).
- 2/(s − 3).

**Without Laplace:** the knock 2δ lifts y at once to 2, then y′ = −3y: 2e^(−3t) ✓.

**DC gain:** ⅔; bandwidth 3 rad/s.

**Step answer:** ⅔(1 − e^(−3t)).

**Why must the system be at rest?** Otherwise the old energy adds its own part (last examples).

**In circuits:** RC with x = source: RC y′ + y = x: h = (1/RC)e^(−t/RC) ✓.

**Causal** because of u(t); **stable** because the area under h is finite: ⅔ ✓.

**Two seconds:** "y′ + a y = b x → b e^(−at)u(t)".
:::remember **H = Y/X at rest.** h is its inverse, with u(t).
```

The same steps work for any order. For

$$a_n\frac{d^ny}{dt^n} + \cdots + a_1\frac{dy}{dt} + a_0y = b_m\frac{d^mx}{dt^m} + \cdots + b_1\frac{dx}{dt} + b_0x$$

every derivative becomes a power of $s$ on both sides, $Y$ and $X$ come out as common factors, and

```formula
$$H(s) = \frac{b_ms^m + \cdots + b_1s + b_0}{a_ns^n + \cdots + a_1s + a_0}$$
- The **input side** of the equation gives the numerator; the **output side** gives the denominator.
- **Characteristic equation:** denominator $= 0$. Its roots are the **poles** of the system. The roots of the numerator are the **zeros**.
- **Order** of the system = $n$, the highest derivative of $y$ = the number of poles.
```

```example A second-order system
:::given
$y'' + 3y' + 2y = x$, at rest.
:::find
$h(t)$.
:::idea Two poles, two parts that die.
:::step Transform
$s^2Y + 3sY + 2Y = X$
:::step $H = \dfrac{1}{s^2 + 3s + 2}$; factor (1 and 2 multiply to 2 and add to 3)
$\dfrac{1}{(s+1)(s+2)}$
:::step Cover-up at $-1$: $\dfrac{1}{-1+2}$; at $-2$: $\dfrac{1}{-2+1}$
$1$ and $-1$
:::answer
$h(t) = (e^{-t} - e^{-2t})u(t)$: two poles, two exponential terms, both dying out.
:::more **Two pots, one behind the other:** the water comes out later and smoother.

**Wrong turns**
- e^(−t) + e^(−2t).
- 1/((s + 1)(s + 2)) not split.
- x read as step.

**Start:** 0, slope 1 ✓: a second-order system never jumps.

**Step answer:** ½ − e^(−t) + ½e^(−2t).

**Peak of h:** 0.25 at 0.69 s.

**From coefficients:** ω_n = 1.414, ζ = 1.06: overdamped ✓ two real roots.

**If 3 is replaced:** by 2: complex: e^(−t) sin t; by 2.83: critical; by 0: sin √2 t/√2; by −1: grows ✓ one letter, all behaviours.

**As a circuit:** series RLC with L = 1, R = 3, C = ½.
:::remember **h = sum of one exponential per pole.**
```

```example Derivatives on the input side
:::given
$y' + 2y = x' + 3x$, at rest.
:::find
$h(t)$.
:::idea Derivatives of the input on the top. Equal degrees: part goes straight through.
:::step Transform both sides
$(s + 2)Y = (s + 3)X$
:::step $H = \dfrac{s+3}{s+2}$: equal degrees, so divide
$1 + \dfrac{1}{s+2}$
:::answer
$h(t) = \delta(t) + e^{-2t}u(t)$. Part of the input passes straight through (the impulse), because the input's derivative appears on the right.
:::more **A window with a curtain:** some light goes straight through, some comes slowly.

**Wrong turns**
- (s + 2)/(s + 3): turned round.
- e^(−2t) only.
- δ + 3e^(−2t).

**Check:** H(0) = 1.5 = 1 + ½ ✓; H(∞) = 1 = size of δ ✓.

**Step answer:** starts at 1, goes to 1.5: 1.5 − 0.5e^(−2t).

**Kind of filter:** gain 1.5 at dc and 1 at high frequency: lag network ✓ control.

**Inverse system:** (s + 2)/(s + 3): 1 − 1/(s + 3): δ − e^(−3t): undoes it ✓.

**With numerator of higher degree** (x″): derivative of δ: not physical.

**In exam:** "h contains an impulse ↔ equal degrees" as MSQ.
:::remember **Divide → δ(t).**
```

## Impulse response and step response

The unit step $u(t)$ is the running area of the unit impulse (the impulse's area of 1 arrives at $t = 0$ and then stays collected). For an LTI system, whatever we do to the input happens to the output. So:

- step input = integral of impulse input → **step response = integral of the impulse response**;
- in $s$: $U(s) = 1/s$, so $Y_{step}(s) = H(s)\cdot\dfrac1s$ (integration = divide by $s$).

```formula
$$y_{step}(t) = \int_0^t h(\tau)\,d\tau, \qquad h(t) = \frac{d}{dt}y_{step}(t), \qquad Y_{step}(s) = \frac{H(s)}{s}, \qquad H(s) = s\,Y_{step}(s)$$
The ramp response is the integral of the step response ($\times\frac1s$ again).
```

![Left: the impulse response h(t) = 2e^(-3t) with the area up to t shaded. Right: the step response, which is that running area, rising to 2/3 = H(0)](fig:ss5-impulse-step)

For $H(s) = \dfrac{2}{s+3}$: $Y_{step} = \dfrac{2}{s(s+3)} = \dfrac{2/3}{s} - \dfrac{2/3}{s+3}$, so $y_{step} = \dfrac23(1 - e^{-3t})$. It settles at $\dfrac23 = H(0)$, the **dc gain** (lesson 4).

```example Impulse response from a step response
:::given
The unit step response has transform $\dfrac{1}{s^2 + 4s}$.
:::find
The impulse response.
:::idea The impulse is the slope of the step.
:::step $H = s\times Y_{step}$; factor the bottom $s^2 + 4s = s(s+4)$
$\dfrac{s}{s(s+4)}$
:::step Cancel $s$
$\dfrac{1}{s+4}$
:::answer
$h(t) = e^{-4t}u(t)$. (APGCL 2023. The option $\tfrac14(1 - e^{-4t})u(t)$ is the step response itself. APSC's provisional key gave $-e^{-4t}u(t)$, but $1/(s+4)$ has no minus sign: $e^{-4t}u(t)$ is right.)
:::more **From the filled tank back to the flow:** take the slope.

**Wrong turns**
- ¼(1 − e^(−4t)).
- −e^(−4t).
- 1/(s² + 4s) seen as H.

**In time:** d/dt[¼(1 − e^(−4t))] = e^(−4t) ✓ second way.

**If the step answer jumps at 0,** its derivative holds an impulse: 2 + 3e^(−t): 5δ − 3e^(−t) ✓ do not forget.

**Ramp answer given:** s²· ✓.

**In practice** one measures the step answer (easy) and calculates h (hard to measure: a true impulse would break the machine) ✓.

**Provisional keys** can be wrong: with a check in time you can object with a reason. This example has taught it.

**H = 1/(s + 4):** dc gain ¼ ✓ = final of the step.
:::remember **H = s × step response.**
```

```example DC gain
:::given
$H(s) = \dfrac{1}{s + 2}$.
:::find
Its dc gain.
:::idea A steady input is s = 0.
:::step The pole $-2$ is in the left half, so the step response settles; dc gain $= H(0)$
$\dfrac{1}{0 + 2}$
:::answer
$0.5$. A steady input of 1 V ends up as 0.5 V at the output.
:::more **Leave the tap half open and wait:** what level comes?

**Wrong turns**
- 1.
- 2.
- At ∞: 0.

**Frequency view:** s = jω with ω = 0 ✓: H(j0).

**When not?** Pole at 0 (integrator): dc gain ∞; pole on the right: no meaning.

**Area under h:** ∫e^(−2t) = ½ ✓ third meaning.

**In dB:** −6 dB.

**Circuit:** two equal resistors with a capacitor over one: dc gain ½ ✓.

**Also called** K in "K/(1 + sT)": ½/(1 + 0.5s): bring to this form first: then dc gain and τ can be read ✓ typical slip: reading 1 from 1/(s + 2).

**With sine input of 2 rad/s:** 0.354 at −45°.
:::remember **DC gain = H(0), if stable.**
```

## Output for any input: forced part and natural part

```example Exponential input
:::given
$\dfrac{dy}{dt} + \dfrac16y = 3x$, input $x = 3e^{-t/3}u(t)$, system at rest.
:::find
$y(t)$.
:::idea Multiply in s, then break it up.
:::step Transfer function: $(s + \tfrac16)Y = 3X$
$H = \dfrac{3}{s + 1/6}$
:::step Input transform
$X = \dfrac{3}{s + 1/3}$
:::step Output $= H\times X$
$Y = \dfrac{9}{(s + 1/6)(s + 1/3)}$
:::step Cover-up at $s = -1/6$: $\dfrac{9}{-1/6 + 1/3} = \dfrac{9}{1/6}$
$54$
:::step Cover-up at $s = -1/3$: $\dfrac{9}{-1/3 + 1/6} = \dfrac{9}{-1/6}$
$-54$
:::answer
$y(t) = 54\left(e^{-t/6} - e^{-t/3}\right)u(t)$. Check: $y(0) = 0$ ✓ (gap 2).
:::more **Two clocks tick in the answer:** the system's and the input's.

**Wrong turns**
- H = 3/(s + 6).
- X = 3/(s − ⅓).
- 9/(⅙ · ⅓).

**General:** k(e^(−at) − e^(−bt))/(b − a) with k = 9, b − a = 1/6 ✓ 54.

**Peak:** t = ln(b/a)/(b − a) = 6 ln 2 = 4.16: 54 · (0.5 − 0.25) = 13.5 ✓.

**Which one lasts?** e^(−t/6): the system's own (slower).

**Natural and forced part:** 54e^(−t/6) natural; −54e^(−t/3) forced ✓: names asked.

**Forced part alone:** try y = Ae^(−t/3): −A/3 + A/6 = 9 → A = −54 ✓ the classical method.

**If the input had e^(−t/6):** same pole: 9te^(−t/6): next but one.

**y(0) = 0** gives the other factor.
:::remember **Y = H·X.** One part from the system, one from the input.
```

Look at where each term came from. $54e^{-t/6}$ came from the pole at $-1/6$, which belongs to the **system**. $-54e^{-t/3}$ came from the pole at $-1/3$, which belongs to the **input**. This is always so, because partial fractions give one term per pole of $Y = HX$, and the poles of $Y$ are the poles of $H$ plus the poles of $X$:

```definition
- **Forced response:** the terms from the poles of the **input** $X(s)$. They have the shape of the input.
- **Natural response:** the terms from the poles of the **system** $H(s)$. Their shapes are the system's own **natural modes**, the same whatever the input; the input only decides their sizes.
```

![A step into H = 2/(s+3): the forced part 2/3 (from the input's pole at 0) plus the natural part -(2/3)e^(-3t) (from the system's pole at -3) give the total response](fig:ss5-forced-natural)

A bell is a good picture. However you strike it (with a hammer, a stick, a finger), it rings with **its own** notes: those are its natural modes, set by its shape, like the poles. How hard you strike sets only how loud each note is.

### Pole position decides the shape of each mode

A real pole at $p$ gives $e^{pt}$; a complex pair $\sigma \pm j\omega$ gives $e^{\sigma t}\cos(\omega t + \phi)$ (lesson 3). So the position of each pole draws the shape of its mode:

![Six pole positions and the natural mode each one gives: real left (decays), origin (constant), real right (grows), complex left (decaying ringing), on the j-omega axis (rings for ever), complex right (growing ringing)](fig:ss5-pole-shapes)

- The **real part** of a pole says how fast its mode dies (negative) or grows (positive). Further left = faster decay: a pole at $-a$ falls to 37 % in $1/a$ seconds (the **time constant**).
- The **imaginary part** says how fast it rings (rad/s). On the real axis: no ringing.

```formula
**Stability (causal LTI system):** every natural mode must die out, so
- **all poles in the open left half** → stable (a bounded input always gives a bounded output);
- simple poles on the $j\omega$ axis, none in the right half → **marginally stable** (rings or stays for ever);
- any pole in the right half, or a repeated pole on the $j\omega$ axis → **unstable**.
For a causal system the ROC is to the right of the rightmost pole, so "stable" is the same as "the ROC contains the $j\omega$ axis", that is, the frequency response $H(j\omega)$ exists.
```

### Sine in, sine out

Feed a **stable** system the input $e^{j\omega_0 t}$, whose transform is $\dfrac{1}{s - j\omega_0}$ (a pole on the axis at $j\omega_0$). Then $Y(s) = \dfrac{H(s)}{s - j\omega_0}$. The cover-up at $s = j\omega_0$ gives the forced term $H(j\omega_0)e^{j\omega_0 t}$; all natural terms die. Taking real parts, a cosine input gives, in the steady state,

```formula
$$\cos\omega_0 t \;\longrightarrow\; |H(j\omega_0)|\,\cos\big(\omega_0 t + \angle H(j\omega_0)\big)$$
The size is multiplied by $|H(j\omega_0)|$ and the phase is shifted by $\angle H(j\omega_0)$ (stable system, after the natural part has died).
```

## Input from output

```example Divide in s
:::given
$h = e^{-5t}u(t)$; output $y = (e^{-3t} - e^{-5t})u(t)$.
:::find
The input $x(t)$.
:::idea Going back: divide.
:::step $Y = \dfrac{1}{s+3} - \dfrac{1}{s+5}$; common denominator, top $(s+5) - (s+3)$
$\dfrac{2}{(s+3)(s+5)}$
:::step System
$H = \dfrac{1}{s+5}$
:::step $X = Y/H$: dividing by $\dfrac{1}{s+5}$ is multiplying by $(s+5)$
$\dfrac{2}{(s+3)(s+5)}\times(s+5) = \dfrac{2}{s+3}$
:::answer
$x(t) = 2e^{-3t}u(t)$. (GATE 2014; missing the 2 from the subtraction picks $e^{-3t}u(t)$.)
:::more **A detective:** from the footprints and the shoe back to the walker.

**Wrong turns**
- x = y/h.
- e^(−3t).
- Multiplied: Y · H.

**In time:** x = y′ + 5y: −3e^(−3t) + 5e^(−5t) + 5e^(−3t) − 5e^(−5t) = 2e^(−3t) ✓ neat second way.

**Why does e^(−5t) vanish?** It was the system's own; the input holds only the foreign exponent ✓: so by looking: input ~ e^(−3t); factor from y: k/(5 − 3) = 1 → k = 2 ✓ ten seconds.

**Name:** deconvolution: sharpening blurred photos, seismology, taking the room's echo out of a record.

**Danger:** divides by small numbers at high frequency: noise explodes.

**System identification:** the same with H = Y/X.
:::remember **X = Y/H.**
```

```example Feeding a system its own impulse response
:::given
$h = e^{-2t}u(t)$; wanted output $te^{-2t}u(t)$.
:::find
The input.
:::idea The input has the same pole as the system, so the pole is double.
:::step Transforms
$Y = \dfrac{1}{(s+2)^2}$, $H = \dfrac{1}{s+2}$
:::step $X = Y/H$
$\dfrac{1}{s+2}$
:::answer
$x = e^{-2t}u(t)$. (GATE 1995.) A first-order system fed its own impulse response gives $t\,h(t)$: the input sits exactly on the system's pole, making a double pole (resonance).
:::more **Pushing at the system's own speed:** the answer lasts longer than either.

**Wrong turns**
- δ(t).
- te^(−2t) as input.
- t.

**Time check:** e^(−2t) * e^(−2t) = ∫₀ᵗe^(−2t)dτ = te^(−2t) ✓.

**Compare with near poles:** 2 and 2.1: (e^(−2t) − e^(−2.1t))/0.1 ≈ te^(−2t) ✓: so nothing dramatic happens when the poles meet: the formula only changes its dress.

**Peak:** t = ½: 0.184.

**With an undamped pole** (integrator fed by a step): t: grows: true resonance ✓; with damping it remains finite.

**General:** exponent equal to a pole of order m → t^m times that exponential.

**Classical method:** trial solution Ate^(−2t) ✓ the well-known rule "multiply by t".
:::remember **Then a factor t comes in.**
```

## When the system does not start at rest

Then we use the full differentiation rule, with the initial values, and the answer splits into two honest parts.

```example A charged system with a step input
:::given
$\dfrac{dy}{dt} + 2y = 4u(t)$, with $y(0^-) = 1$.
:::find
$y(t)$.
:::idea The stored value goes in at the derivative.
:::step Transform, keeping the initial value: $\mathcal L\{y'\} = sY - y(0^-)$
$sY - 1 + 2Y = \dfrac4s$
:::step Move the 1 across and take $Y$ out
$(s + 2)Y = \dfrac4s + 1 = \dfrac{4 + s}{s}$
:::step Solve
$Y = \dfrac{s+4}{s(s+2)}$
:::step Cover-up at 0: $\dfrac{4}{2}$; at $-2$: $\dfrac{-2+4}{-2}$
$2$ and $-1$
:::step Back to time
$y = 2 - e^{-2t}$
:::answer
$y(t) = 2 - e^{-2t}$ for $t \ge 0$. Checks: $y(0) = 2 - 1 = 1$ ✓ (the stored value); $y(\infty) = 2 = 4\times H(0) = 4\times\dfrac12$ ✓.
The two parts: from the stored value alone, $\dfrac{1}{s+2} \to e^{-2t}$ (**zero-input response**); from the input alone, $\dfrac{4}{s(s+2)} \to 2 - 2e^{-2t}$ (**zero-state response**). Their sum is the answer.
:::more **A half-full tank and an open tap.**

**Wrong turns**
- 1 forgotten: 2 − 2e^(−2t).
- Sign: s Y + 1.
- 4u(t) → 4.

**Two parts:** old store alone e^(−2t); tap alone 2(1 − e^(−2t)); sum 2 − e^(−2t) ✓: "zero-input" and "zero-state": names in MCQs.

**One-line way:** y = end + (start − end)e^(−t/τ) = 2 + (1 − 2)e^(−2t) ✓: for each first-order system with a dc source: the transients chapter: fastest of all.

**Start from y(0⁻) = 2:** then y = 2 for ever: no transient: "choose the initial value so that there is no transient" ✓ favourite question.

**Transfer function** describes only the zero-state part ✓.

**y(0) = 3:** falls: 2 + e^(−2t).
:::remember **y′ → sY − y(0).**
```

## Systems joined together

- **Cascade** (one after the other): the first output is the second input. $Y = H_2(H_1X)$, so $H = H_1H_2$. In time, the impulse responses **convolve**: $h = h_1 * h_2$.
- **Parallel** (same input, outputs added): $Y = H_1X + H_2X$, so $H = H_1 + H_2$.
- **Feedback** (the output, through $H_2$, is subtracted from the input): the error is $E = X - H_2Y$ and $Y = H_1E$. So $Y = H_1X - H_1H_2Y$, which gives $H = \dfrac{H_1}{1 + H_1H_2}$ (Control Systems uses this all the time).

```example Two pulse systems in cascade
:::given
A system G has impulse response $g(t)$ = a rectangular pulse of height 1 from $t = 0$ to $t = 1$. Two G blocks are cascaded.
:::find
The largest value of the overall impulse response.
:::idea Box times box in a row makes a triangle.
:::step $G(s)$, the pulse of width 1 (lesson 1)
$\dfrac{1 - e^{-s}}{s}$
:::step Cascade: $H = G^2$; expand $(1 - e^{-s})^2 = 1 - 2e^{-s} + e^{-2s}$
$\dfrac{1 - 2e^{-s} + e^{-2s}}{s^2}$
:::step Each term is a ramp, the last two delayed (lesson 2)
$h = t\,u(t) - 2(t-1)u(t-1) + (t-2)u(t-2)$
:::step For $0 \le t \le 1$: $h = t$, rising to 1
$h(1) = 1$
:::step For $1 \le t \le 2$: $t - 2(t - 1) = 2 - t$, falling to 0; after 2: $2 - t + (t - 2) = 0$
triangle
:::answer
A triangle from 0 to 2 with peak **1** at $t = 1$. (GATE 2015.) Sense check: the peak equals the full overlap area of the two unit pulses, $1\times1 = 1$.
:::more **Two sliding windows:** the overlap grows to the full pane, then shrinks.

**Wrong turns**
- 2.
- Flat pulse from 0 to 2.
- ½.

**By areas:** total area 1 · 1 = 1 = ½ · 2 · 1 ✓.

**Height h, width T each:** peak h²T ✓: with h = 2, T = 3: 12.

**Different widths** (1 and 3): trapezoid: top 1, from 1 to 3, end at 4 ✓.

**Three blocks:** smooth bell of parabolas: toward the Gauss curve: central limit ✓ probability.

**Frequency:** (sin(ω/2)/(ω/2))²: zeros at 1 Hz, 2 Hz: a double averaging filter kills 1 Hz better.

**Step answer:** S-shaped, 0 to 1 in 2 s: "soft start" for lifts.

**Causal:** starts at 0 ✓.
:::remember **Each block multiplies in s.**
```

![The three delayed ramps of G squared add up to a triangle with peak 1 at t = 1](fig:ss5-cascade-tri)

## Time invariance and delay

A pure delay of $T$ seconds is the system $H(s) = e^{-sT}$. Passing any input through it gives $e^{-sT}X(s)$: the same signal, $T$ seconds later (lesson 2). On the $j\omega$ axis, $H(j\omega) = e^{-j\omega T}$ has size 1 at every frequency and phase $-\omega T$. So **a delay changes the phase only, never the size**, and the phase falls in a straight line with frequency (**linear phase**).

A system is time-invariant exactly when delaying its input just delays its output: with $Y = HX$, a delayed input $e^{-sT}X$ gives $H e^{-sT}X = e^{-sT}Y$.

## The moving average: a linear-phase filter

A **moving average** over a window of $T$ seconds outputs, at each instant, the average of the input over the last $T$ seconds:

$$y(t) = \frac1T\int_{t-T}^{t} u(\tau)\,d\tau$$

(here $u(\tau)$ is the input signal, not the step; this is the letter the question uses).

**Finding $H(s)$.** Let $g(t) = \int_0^t u(\tau)\,d\tau$, the running area of the input, with $G(s) = U(s)/s$. The area over the window from $t - T$ to $t$ is "area up to $t$" minus "area up to $t - T$": $\;y(t) = \dfrac1T\big[g(t) - g(t - T)\big]$. Transform, using the delay tag:

$$Y(s) = \frac1T\left[G(s) - e^{-sT}G(s)\right] = \frac1T\cdot\frac{1 - e^{-sT}}{s}\,U(s) \quad\Rightarrow\quad H(s) = \frac{1 - e^{-sT}}{sT}$$

**Its phase.** Put $s = j\omega$ and take out $e^{-j\omega T/2}$ from the top:

$$H(j\omega) = \frac{e^{-j\omega T/2}\left(e^{j\omega T/2} - e^{-j\omega T/2}\right)}{j\omega T} = e^{-j\omega T/2}\cdot\frac{2j\sin(\omega T/2)}{j\omega T} = e^{-j\omega T/2}\cdot\frac{\sin(\omega T/2)}{\omega T/2}$$

(using $e^{j\theta} - e^{-j\theta} = 2j\sin\theta$). The second factor is real (a sinc shape, positive while $\omega T/2 < \pi$); it passes low frequencies and weakens high ones, so it is a **low-pass filter**. The first factor is a **pure delay of $T/2$**: phase $-\omega T/2$. That makes sense: averaging over the last $T$ seconds "centres" the output in the middle of the window, $T/2$ in the past.

![A sine of period 2T and its moving average over T: the output is the same wave delayed by T/2, a quarter period (90°), and shrunk to 2/π](fig:ss5-moving-avg)

```example Phase lag of a moving average
:::given
Window $T$; a sine input of frequency $\dfrac{1}{2T}$ Hz.
:::find
The phase lag of the output, in steady state.
:::idea An average over a window looks back by half the window.
:::step Angular frequency $\omega = 2\pi f = 2\pi\times\dfrac{1}{2T}$
$\dfrac{\pi}{T}$
:::step Lag $= \omega T/2 = \dfrac{\pi}{T}\times\dfrac{T}{2}$
$\dfrac{\pi}{2}$ rad
:::step Check the sinc factor is positive: $\omega T/2 = \pi/2$, and $\sin(\pi/2) = 1 > 0$
no extra 180°
:::answer
$90^\circ$. (GATE 2015.) The size is multiplied by $\dfrac{\sin(\pi/2)}{\pi/2} = \dfrac{2}{\pi} \approx 0.64$. Trap: the window is $T$ but the delay is only $T/2$.
:::more **A newspaper with the average of the last week:** it tells about the middle of the week, not about today.

**Wrong turns**
- 180: delay T.
- 45.
- 90 lead.

**H:** (1 − e^(−sT))/(sT): = e^(−jωT/2) · sinc ✓: delay T/2.

**Test with a ramp:** average of t over the last T: t − T/2 ✓ the plainest proof.

**At f = 1/T:** size 0: whole period averaged: 0: used by meters: 20 ms window kills 50 Hz ✓.

**At f = 1.5/T:** size 0.21, sinc negative: extra 180°.

**In power electronics:** current sampling and PWM: total delay 1.5T: a hold gives T/2 ✓: limits the control speed.

**At low frequency** nearly only the delay: size 1.

**Stock charts:** the "20-day line" lags by 10 days.
:::remember **Lag = ωT/2.**
```

## How the exam asks it

```remember
- $H = Y/X = \mathcal L\{h\}$ (system at rest). Output $Y = HX$; input $X = Y/H$.
- Differential equation: $d/dt \to s$; input side → numerator, output side → denominator; characteristic equation = denominator = 0.
- $Y_{step} = H/s$; $h = dy_{step}/dt$, i.e. $H = s\,Y_{step}$. dc gain $= H(0)$ = final value of the unit step response (if stable).
- Poles of $H$ → natural modes (shape fixed by pole position); poles of $X$ → forced response.
- Stable ⇔ all poles in the open left half ⇔ (causal) ROC contains the $j\omega$ axis.
- Not at rest: use $sY - y(0^-)$; answer = zero-input + zero-state.
- Cascade $H_1H_2$ (impulse responses convolve); parallel $H_1 + H_2$; feedback $H_1/(1 + H_1H_2)$.
- Delay $T$ → $e^{-sT}$, size 1, phase $-\omega T$.
- Moving average over $T$: $H = (1 - e^{-sT})/(sT)$; delay $T/2$, phase $-\omega T/2$, low-pass.
```

```watchout
- Do not confuse $H(s)$ with $Y_{step}(s)$; they differ by a factor $s$.
- Initial conditions must be zero for $H = Y/X$.
- An impulse response without $u(t)$ (like $2e^{-3t}$ for all $t$) is not causal.
- In "find the input" questions, combine the output's fractions first; the numerator constant (like the 2) is easy to lose.
```

**Typical GATE-style question:** A system has H(s) = 1/(s + 2). Its dc gain is (A) 1 (B) 0.5 (C) 2 (D) 0. Answer: (B)
