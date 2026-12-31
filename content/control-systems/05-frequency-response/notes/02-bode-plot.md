Multiplying many factors together is hard work. Adding straight lines is easy. A Bode plot turns the first job into the second: on a log scale every factor of the transfer function becomes a straight line (or two), and you just add the lines.

So learn the few building blocks below, place each one at its corner frequency, and add up the slopes as you move right. Every pole bends the line down by another 20 dB per decade. This lesson shows **why** each of those rules is true, so that nothing has to be learnt by heart.

## Why decibels? Because they turn products into sums

A Bode plot is two graphs drawn against frequency:
- the **magnitude** in decibels (dB): $20\log_{10}|G(j\omega)|$;
- the **phase** $\angle G(j\omega)$ in degrees.

```definition
**Decibel value** of a gain $M$: $\;M_{dB} = 20\log_{10}M$.
- $M = 1$ → 0 dB (the signal passes unchanged).
- $M > 1$ → positive dB (bigger); $M < 1$ → negative dB (smaller).
- Why 20 and not 10? The decibel was first defined for **power**, as $10\log_{10}(P_2/P_1)$. Power goes as amplitude squared, and $10\log_{10}(M^2) = 20\log_{10}M$.
```

The reason we use it is one rule of logs: $\log(ab) = \log a + \log b$. A transfer function is a **product** of factors, $G = G_1G_2G_3\cdots$. In decibels it becomes a **sum**:
$$20\log|G| = 20\log|G_1| + 20\log|G_2| + 20\log|G_3| + \cdots$$
The phase needs no trick: the angle of a product is already the sum of the angles.

Try it with numbers. Take three gains $10$, $0.5$ and $0.2$. Their product is $10\times0.5\times0.2 = 1$. In decibels: $20\log10 = +20$ dB, $20\log0.5 = -6$ dB, $20\log0.2 = -14$ dB. Add them: $20 - 6 - 14 = 0$ dB, which is the decibel value of 1. ✓ Multiplying became adding.

```remember
| Gain | 0.1 | 0.5 | 0.707 | 1 | 1.414 | 2 | 10 | 100 |
|---|---|---|---|---|---|---|---|---|
| dB | −20 | −6 | −3 | 0 | +3 | +6 | +20 | +40 |
```

## Why a log frequency axis? Because powers of $\omega$ become straight lines

The frequency axis is marked 0.1, 1, 10, 100, … at **equal** spacing. Two reasons.

1. **Range.** Interesting things happen from 0.01 rad/s to 1000 rad/s. A log axis fits all of that on one page.
2. **Straight lines.** Take $|G| = 1/\omega$. Its dB value is $20\log(1/\omega) = -20\log\omega$. Put in numbers:

| $\omega$ | 0.1 | 1 | 10 | 100 |
|---|---|---|---|---|
| $-20\log\omega$ | +20 dB | 0 dB | −20 dB | −40 dB |

Each step of the axis (a factor of 10) gives the same fall of 20 dB. Equal steps across, equal steps down: a **straight line**. The same is true for any $1/\omega^N$ (slope $-20N$ dB per decade) or $\omega^N$ (slope $+20N$).

```definition
- **Decade:** a factor of 10 in frequency (from 2 to 20 rad/s is one decade).
- **Octave:** a factor of 2 in frequency (from 2 to 4 rad/s is one octave).
- One octave is $\log_{10}2 = 0.301$ of a decade, so a slope of $-20$ dB/decade is $-20\times0.301 = -6$ dB per octave.
```

## Writing $G$ in time-constant form

Before drawing, write every factor so that it equals **1 at low frequency**:
$$G(s) = K\,\frac{(1 + s/z_1)(1 + s/z_2)\cdots}{s^N(1 + s/p_1)(1 + s/p_2)\cdots}$$
Here $K$ is the **gain constant**, $N$ is the number of poles at the origin (the **type** of the system), and $z_1, p_1, \ldots$ are the **corner frequencies** (rad/s). For example, $\dfrac{100}{s(s + 10)}$ becomes $\dfrac{10}{s(1 + s/10)}$: take 10 out of $(s + 10)$, so $K = 100/10 = 10$.

Why bother? Because now, at low frequency, every $(1 + s/a)$ is just 1, and the low-frequency level is set by $K/\omega^N$ alone. Each bracket only starts to matter after its own corner.

## The building blocks, one by one

![The six building blocks: straight-line magnitude (blue), exact curve (red dashed) and phase](fig:ct5-bode-blocks)

### 1. A constant $K$

$|K|$ does not change with $\omega$, so it is a **flat line** at $20\log K$. $K = 100$ gives $+40$ dB; $K = 0.1$ gives $-20$ dB. A positive number has angle $0^\circ$; a negative one has angle $-180^\circ$.

### 2. A pole at the origin, $1/s$, and a zero at the origin, $s$

$\dfrac{1}{j\omega}$ has size $\dfrac{1}{\omega}$, so its dB value is $-20\log\omega$: the straight line of **$-20$ dB/decade** from the table above. It passes **0 dB at $\omega = 1$** (where $1/\omega = 1$).

Its angle: $\dfrac{1}{j\omega} = \dfrac{-j}{\omega}$, which points straight down. So the phase is **$-90^\circ$ at every frequency**.

The zero $s$ is the mirror: $+20$ dB/decade through 0 dB at $\omega = 1$, and $+90^\circ$. With $N$ poles at the origin, $1/s^N$ gives $-20N$ dB/decade and $-90N^\circ$.

### 3. A simple pole $\dfrac{1}{1 + s/a}$

Put $s = j\omega$:
$$\left|\frac{1}{1 + j\omega/a}\right| = \frac{1}{\sqrt{1 + (\omega/a)^2}}$$

Look at the two ends.
- **Far below the corner** ($\omega$ much smaller than $a$): $(\omega/a)^2$ is tiny next to 1, so the size is about 1, that is **0 dB**. A flat line.
- **Far above the corner** ($\omega$ much larger than $a$): the 1 is tiny next to $(\omega/a)^2$, so the size is about $a/\omega$, that is $-20\log(\omega/a)$. A line of **$-20$ dB/decade**, which passes 0 dB at $\omega = a$.

The two lines meet at $\omega = a$. That is why $a$ is called the **corner** (or break) frequency. The straight-line plot is: flat at 0 dB up to $a$, then falling at $-20$ dB/decade.

**How wrong is the straight line?** Work out the exact value at a few points.
- At $\omega = a$: size $= 1/\sqrt{1 + 1} = 1/\sqrt2$, so $20\log(1/\sqrt2) = -3.01$ dB. The straight line says 0 dB. **Error: $-3$ dB**, the biggest anywhere.
- At $\omega = 2a$ (one octave above): size $= 1/\sqrt5$, so $-6.99$ dB. The straight line says $-20\log2 = -6.02$ dB. Error about $-1$ dB.
- At $\omega = a/2$ (one octave below): size $= 1/\sqrt{1.25}$, so $-0.97$ dB. The line says 0 dB. Error about $-1$ dB.

So the real curve is a smooth bend that sits 3 dB under the corner and about 1 dB under the lines one octave either side.

**The phase** is $-\tan^{-1}(\omega/a)$:
- far below the corner it is about $0^\circ$;
- far above it is about $-90^\circ$;
- **at the corner**, $\tan^{-1}1 = 45^\circ$, so the phase is exactly **$-45^\circ$**, halfway.

**The 0.1× to 10× straight-line rule.** Where does the phase really change? At $\omega = 0.1a$ it is $-\tan^{-1}0.1 = -5.7^\circ$; at $\omega = 10a$ it is $-\tan^{-1}10 = -84.3^\circ$. So nearly all of the change from $0^\circ$ to $-90^\circ$ happens within one decade either side of the corner. We draw it as a straight line from $0^\circ$ at $0.1a$ to $-90^\circ$ at $10a$: a slope of $-45^\circ$ per decade, passing through the exact $-45^\circ$ at $a$. The biggest error is only $5.7^\circ$, at the two ends.

![The simple pole: the straight lines, the exact curve, −3 dB at the corner, and the 0.1a to 10a phase line](fig:ct5-pole-corner)

### 4. A simple zero $1 + s/a$

Everything is the mirror image of the pole: 0 dB up to $a$, then **$+20$ dB/decade**; **$+3$ dB** at the corner; phase from $0^\circ$ to $+90^\circ$, **$+45^\circ$** at the corner, with the same 0.1× to 10× rule.

### 5. A quadratic pole (two complex poles)

$$\frac{1}{1 + 2\zeta(s/\omega_n) + (s/\omega_n)^2}$$
This is the second-order block from lesson 1, with $u = \omega/\omega_n$: its size is $\dfrac{1}{\sqrt{(1 - u^2)^2 + (2\zeta u)^2}}$.
- **Far below $\omega_n$:** the size is about 1, so **0 dB**.
- **Far above $\omega_n$:** the $u^4$ term wins, so the size is about $1/u^2$, that is $-40\log u$. A line of **$-40$ dB/decade** starting at $\omega_n$. (Two poles, so twice the slope of one.)

**The exact value at the corner depends on $\zeta$.** At $u = 1$ the size is $\dfrac{1}{2\zeta}$ (lesson 1), so the true curve at $\omega_n$ sits at $-20\log(2\zeta)$ dB, while the straight line says 0 dB:

| $\zeta$ | 0.1 | 0.2 | 0.3 | 0.5 | 0.707 | 1 |
|---|---|---|---|---|---|---|
| value at $\omega_n$ | +14 dB | +8 dB | +4.4 dB | 0 dB | −3 dB | −6 dB |

So a lightly damped quadratic has a tall **resonance peak** near $\omega_n$ that the straight lines miss completely. At $\zeta = 1$ the quadratic is just two equal simple poles, and each gives $-3$ dB at the corner, so $-6$ dB in all. ✓

**The phase** is $-\tan^{-1}\dfrac{2\zeta u}{1 - u^2}$. It goes from $0^\circ$ to $-180^\circ$ and is **always $-90^\circ$ at $\omega_n$**, whatever $\zeta$. A small $\zeta$ makes the whole fall happen in a very narrow band near $\omega_n$, almost a step.

![The quadratic pole: the peak at ωn grows as ζ falls; the phase is always −90° at ωn](fig:ct5-quad-peak)

### All six together

| Factor | Magnitude (asymptote) | Phase |
|---|---|---|
| Constant $K$ | flat at $20\log K$ | 0° (or −180° if $K < 0$) |
| Pole at origin $1/s$ | line of **−20 dB/dec**, 0 dB at $\omega = 1$ | **−90°** |
| Zero at origin $s$ | **+20 dB/dec** | +90° |
| Simple pole $\dfrac{1}{1 + s/a}$ | 0 dB up to $a$, then **−20 dB/dec** | 0 → −90°, −45° at $\omega = a$ |
| Simple zero $1 + s/a$ | 0 dB up to $a$, then **+20 dB/dec** | 0 → +90° |
| Quadratic pole (ω$_n$, ζ) | 0 dB up to $\omega_n$, then **−40 dB/dec**; a peak if ζ is small | 0 → −180°, −90° at $\omega_n$ |

```formula
Error of the asymptote for a simple pole: **−3 dB at the corner**, −1 dB one octave either side. Phase **−45° at the corner**; straight-line phase from $0.1a$ to $10a$ (error at most 5.7°).
Quadratic pole: value at $\omega_n$ is $-20\log(2\zeta)$ dB; phase $-90^\circ$ at $\omega_n$.
High-frequency slope $= -20(n - m)$ dB/decade for $n$ poles and $m$ zeros.
High-frequency phase (minimum phase) $= -90^\circ(n - m)$.
```

The last two lines follow straight from the blocks: far to the right every pole has added $-20$ dB/decade and $-90^\circ$, and every zero has taken back $+20$ dB/decade and $+90^\circ$.

```example Exact against straight line for a simple pole
:::given
$G(s) = \dfrac{1}{1 + s/5}$.
:::find
The exact magnitude and phase at $\omega = 5$ and $\omega = 50$, and the error of the straight-line plot.
:::idea The straight lines are only off near the corner.
:::step At $\omega = 5$: $\omega/a = 1$, size $= 1/\sqrt{1 + 1}$
$0.707 = -3$ dB (line says 0 dB)
:::step Phase at $\omega = 5$
$-\tan^{-1}1 = -45^\circ$
:::step At $\omega = 50$: $\omega/a = 10$, size $= 1/\sqrt{1 + 100}$
$1/10.05 = 0.0995$
:::step In dB
$20\log0.0995 = -20.04$ dB
:::step Straight line at 50: one decade past the corner
$-20$ dB
:::step Phase at $\omega = 50$
$-\tan^{-1}10 = -84.3^\circ$ (line says $-90^\circ$)
:::answer
At the corner the straight line is 3 dB too high; one decade later it is almost exact (error 0.04 dB). The phase line is off by 5.7° at $10a$. **The straight lines are worst right at the corner.**
:::more **A road sketched with a ruler:** good far away, rough at the bend.

**Wrong turns**
- 0.707 read as −0.707 dB.
- 20 log 0.707 = −1.5: that is 10 log.
- ω = 50 as "ten times, so −10 dB".

**Errors of the line**

| ω/a | true | line | error |
|---|---|---|---|
| 0.5 | −0.97 | 0 | 1 |
| 1 | −3 | 0 | 3 |
| 2 | −7 | −6 | 1 |
| 10 | −20.04 | −20 | 0.04 |

✓ symmetrical around the corner: 1, 3, 1.

**Octave:** × 2 = 6 dB; decade 20 dB: same slope ✓.

**Phase line:** from 0.1a to 10a: −45° per decade.

**For a zero:** the same mirrored: +3 dB at the corner.

**A double pole:** −6 dB at the corner.

**GATE** asks either the asymptotic or the exact value: look for the word. A 3 dB slip can move an answer from stable to unstable (example of margins).
:::remember **At the corner −3 dB and −45°.**
```

```example A lightly damped quadratic
:::given
$G(s) = \dfrac{100}{s^2 + 4s + 100}$.
:::find
$\omega_n$, $\zeta$ and the true magnitude at $\omega_n$.
:::idea With little damping the true curve jumps up above the lines.
:::step Compare with $\dfrac{\omega_n^2}{s^2 + 2\zeta\omega_ns + \omega_n^2}$: $\omega_n^2 = 100$
$\omega_n = 10$ rad/s
:::step $2\zeta\omega_n = 4$
$\zeta = \dfrac{4}{2\times10} = 0.2$
:::step Value at $\omega_n$: $\dfrac{1}{2\zeta}$
$\dfrac{1}{0.4} = 2.5$
:::step In dB: $20\log2.5$
$+8$ dB
:::answer
**$\omega_n = 10$ rad/s, $\zeta = 0.2$, true value $+8$ dB at 10 rad/s** while the straight lines say 0 dB. Phase there: $-90^\circ$.
:::more **A bell in the middle of the slope.**

**Wrong turns**
- 0 dB.
- 1/(2ζ²).
- ζ = 4/10 = 0.4: the 2 forgotten: 1/(0.8) = 1.25.
- 20 log 0.2 = −14.

**The true top:** 1/(2 · 0.2 · 0.98) = 2.55 at 9.6 rad/s: 8.1 dB ✓ nearly the same.

**When may one forget the correction?** ζ between 0.4 and 0.7: error below 3 dB.

**As RLC:** Q = 1/(2ζ) = 2.5 ✓: the same bell as the resonance curve.

**Phase:** falls quickly around 10: from −8° at 3.3 to −171° at 30.

**Slopes:** 0 before, −40 dB/dec after.

**Danger in a loop:** a plant with such a bell above the crossover (a robot arm, a drive shaft): the +8 dB may lift the size over 0 dB again where the phase is −180°: "resonance instability": cured by a notch at 10 ✓.
:::remember **At ω_n: 1/(2ζ).**
```

```example Slope of a 4th-order system
:::given
A 4th-order all-pole system.
:::find
High-frequency slope.
:::idea Each pole brings 20 dB per decade down and 90° back.
:::step Each pole adds −20 dB/dec
$4\times(-20)$
:::answer
**−80 dB/decade** (and, if minimum phase, a final phase of $-360^\circ$).
:::more **Four stones in the rucksack:** each pulls equally.

**Wrong turns**
- −40: order counted as pairs.
- −80 dB/octave: −24 per octave ✓.
- −24 dB/decade.

**With zeros:** slope = −20(n − m) ✓: "all-pole" says m = 0.

**Reading backward:** final slope −60: relative degree 3.

**Starting slope:** −20 × type.

**Both ends together:** start −20, end −60: one integrator, two more poles ✓ GATE gives such pictures and asks for the number of poles.

**Final phase** −90(n − m) for minimum phase ✓; with a zero on the right each such zero makes −90 instead of +90.

**Filter language:** 4th order Butterworth: −80 dB per decade: ten times above the corner a ten-thousandth.

**Noise rule:** the loop should fall quickly after the crossover.
:::remember **n poles: −20n, −90°n.**
```

## Drawing an asymptotic Bode plot, step by step

1. Write $G(j\omega)$ in **time-constant form**: $K\dfrac{(1 + s/z_1)\ldots}{s^N(1 + s/p_1)\ldots}$.
2. Start at low frequency: the line $\dfrac{K}{\omega^N}$ (slope $-20N$ dB/dec, passing through $20\log K$ at $\omega = 1$).
3. At each corner frequency change the slope: −20 for a pole, +20 for a zero (−40/+40 for quadratics).
4. Add the phases of all factors.

Let us do one completely: $G(s) = \dfrac{10}{s(1 + s)(1 + s/10)}$. It has four pieces:
- $K = 10$: flat at $+20$ dB, phase $0^\circ$;
- $1/s$: $-20$ dB/decade through 0 dB at $\omega = 1$, phase $-90^\circ$;
- $1/(1 + s)$: corner at 1, then $-20$ dB/decade; phase $-\tan^{-1}\omega$;
- $1/(1 + s/10)$: corner at 10, then $-20$ dB/decade; phase $-\tan^{-1}(\omega/10)$.

Draw each one, then add the dB values point by point (and the angles point by point).

![Each piece of 10/(s(1 + s)(1 + s/10)) drawn alone (dashed), and their sum (solid)](fig:ct5-bode-build)

```example Building the plot of 10/(s(1 + s)(1 + s/10))
:::given
$G(s) = \dfrac{10}{s(1 + s)(1 + s/10)}$.
:::find
The straight-line magnitude at $\omega = 0.1, 1, 10, 100$, and the phase at $\omega = 1$ and $\omega = \sqrt{10}$.
:::idea Begin at the left with the integrator, and bend by 20 dB at each corner.
:::step At $\omega = 0.1$: $20 + (+20) + 0 + 0$
$40$ dB
:::step From 0.1 to 1 only $1/s$ is falling ($-20$ per decade)
$40 - 20 = 20$ dB at $\omega = 1$
:::step From 1 to 10: $1/s$ and the pole at 1 both fall ($-40$ per decade)
$20 - 40 = -20$ dB at $\omega = 10$
:::step From 10 to 100: three falling pieces ($-60$ per decade)
$-20 - 60 = -80$ dB at $\omega = 100$
:::step Phase at $\omega = 1$: $-90 - \tan^{-1}1 - \tan^{-1}0.1$
$-90 - 45 - 5.7 = -140.7^\circ$
:::step Phase at $\omega = \sqrt{10} = 3.16$: $\tan^{-1}3.16 + \tan^{-1}0.316$
$72.4 + 17.6 = 90^\circ$
:::step So
$-90 - 90 = -180^\circ$
:::answer
**40, 20, −20, −80 dB; phase $-140.7^\circ$ at 1 rad/s and exactly $-180^\circ$ at 3.16 rad/s.** (Two angles whose tangents multiply to 1, here $3.16\times0.316 = 1$, always add to $90^\circ$.) This $-180^\circ$ point will matter in lesson 4.
:::more **Going down a staircase whose steps get steeper.**

**Wrong turns**
- K = 10 taken as 10 dB.
- Integrator at 0.1: −20 dB: it is +20.
- s + 10 form: 100/(s(s + 1)(s + 10)): the same G: normal form first ✓.
- Phase of 1/s forgotten.

**Exact at ω = 1:** 20 − 3 − 0.04 = 16.9 dB.

**Where is 0 dB?** From 20 dB at 1 with −40: half a decade: 3.16 by the lines; exactly 3.01 ✓ nearly the phase crossover (3.16): marginal: example in lesson 4.

**A pattern:** phase −180° at the geometric mean of the two corners: √(1 · 10) ✓ always for 1/(s(1 + sT₁)(1 + sT₂)): ω_pc = 1/√(T₁T₂): GM = (1/T₁ + 1/T₂)/K = 11/10 ✓ in one line: worth its weight.

**On paper:** mark 0.1, 1, 10, 100; write dB below; walk: 1 minute.
:::remember **Add phases one by one; tan⁻¹x + tan⁻¹(1/x) = 90°.**
```

![The final straight-line plot with the exact curve: 3 dB below at each corner](fig:ct5-bode)

## Reading $K$, the type and the corners back from a plot

Exams often give the straight-line plot and ask for $G(s)$. Run the drawing steps backwards.

- **The type** comes from the starting slope: flat means type 0 (no $1/s$), $-20$ dB/dec means type 1, $-40$ means type 2. (Each $1/s$ gives $-20$.)
- **The gain $K$** comes from the starting line, which is $K/\omega^N$ before any corner:
  - type 0: the flat level is $20\log K$;
  - type 1: $K/\omega = 1$ when $\omega = K$, so the starting line (extended if needed) **crosses 0 dB at $\omega = K$**;
  - type 2: $K/\omega^2 = 1$ when $\omega = \sqrt K$, so it crosses 0 dB at $\omega = \sqrt K$.
- **The corners** are where the slope changes. The size of the change says what is there: $-20$ is a simple pole, $+20$ a simple zero, $-40$ a quadratic (or double) pole.

![Reading K: the flat level (type 0), or where the starting line meets 0 dB (type 1 and type 2)](fig:ct5-bode-read)

```example Plot from two points
:::given
A straight-line Bode magnitude with $32$ dB at 1 rad/s and $-8$ dB at 10 rad/s; phase always negative.
:::find
$G(s)$.
:::idea The slope tells the number of integrators, the height at ω = 1 the gain.
:::step Slope over one decade
$-8 - 32 = -40$ dB/dec, so two poles at the origin
:::step At $\omega = 1$ the line $K/\omega^2$ equals $K$: $20\log K = 32$
$\log K = 1.6$
:::step $K = 10^{1.6}$
$39.8$
:::answer
**$G(s) = \dfrac{39.8}{s^2}$.** Check: it crosses 0 dB at $\sqrt{39.8} = 6.3$ rad/s, which is between 1 and 10 ✓.
:::more **Two footprints** and one knows the stride.

**Wrong turns**
- 32/20 = 1.6 → K = 1.6.
- 32.
- 39.8/s: slope −40 means square.
- 10^(3.2).

**Why "phase always negative"?** To exclude −39.8/s² or zeros on the right: minimum phase.

**Check at 10:** 39.8/100 = 0.398 → −8 dB ✓.

**Crossover for K/s²:** √K; for K/s: K; for K/s³: cube root ✓.

**If the first point were given at ω = 2 with 20 dB:** K/4 = 10: 40 ✓ general: value × ωⁿ.

**Closed loop:** s² + 39.8: swings for ever: PM = 0 ✓.

**Useful dB numbers:** 6 = 2, 10 = 3.16, 14 = 5, 20 = 10, 26 = 20, 32 = 40, 40 = 100 ✓ then no calculator is needed: 32 dB = 26 + 6 = 20 · 2.
:::remember **At ω = 1: 20 log K.**
```

```example Reading a type-1 plot
:::given
$G(s) = \dfrac{100}{s(1 + s/10)}$.
:::find
Magnitude at $\omega = 1$, slopes, gain crossover (asymptotic).
:::idea Walk along the lines to zero dB.
:::step At $\omega = 1$ (below the corner): $20\log100$
$40$ dB, slope −20 dB/dec
:::step At $\omega = 10$ (corner): fall of 20 dB per decade
$40 - 20 = 20$ dB, slope becomes −40 dB/dec
:::step From 20 dB at 10 rad/s, falling 40 dB/dec, 0 dB is reached after $20/40 = 0.5$ decade
$\omega_{gc} = 10\times10^{0.5} = 31.6$ rad/s
:::answer
**40 dB at 1 rad/s; −20 then −40 dB/dec; gain crossover ≈ 31.6 rad/s.** (The starting line alone would cross 0 dB at $\omega = K = 100$; the corner at 10 bends it down earlier.)
:::more **Reading a map from left to right:** height, slope, next bend.

**Wrong turns**
- Crossover 100.
- 10 · 0.5.
- 20 dB at 1.
- Slope −40 from the start.

**Exact:** ω√(1 + ω²/100) = 100: ω² = −50 + √(2500 + 10⁶) = 951: 30.8 ✓ near.

**PM:** 180 − 90 − tan⁻¹3.08 = 18°: small: it crosses with −40: rule: cross with −20 to have a good PM ✓ the designer's first law.

**What gain would cross just at the corner?** K = 10: PM 45°.

**K_v = 100** can be read: extend the first line to 0 dB: ω = K_v ✓ steady error from a Bode plot.

**Part of a decade:** 0.5 decade = × 3.16; 0.3 = × 2; 0.7 = × 5 ✓.

**Closed loop roughly:** ω_n = √1000 = 31.6, ζ = 0.158 ✓ PM/100.
:::remember **Part of a decade = dB/slope.**
```

```example Finding G(s) when there is a zero
:::given
A straight-line magnitude plot starts at $-20$ dB/dec, becomes flat at 2 rad/s at a level of 20 dB, and falls at $-20$ dB/dec again from 20 rad/s.
:::find
$G(s)$.
:::idea Each bend is a corner: up a zero, down a pole.
:::step Starting slope $-20$: one pole at the origin
type 1
:::step Slope change $+20$ at 2 rad/s
zero $(1 + s/2)$
:::step Slope change $-20$ at 20 rad/s
pole $1/(1 + s/20)$
:::step Up to 2 rad/s the plot is $K/\omega$; at $\omega = 2$ it is 20 dB
$20\log\dfrac{K}{2} = 20$
:::step So
$\dfrac{K}{2} = 10$, $K = 20$
:::answer
**$G(s) = \dfrac{20(1 + s/2)}{s(1 + s/20)}$.** Check: the starting line $20/\omega$, if extended, crosses 0 dB at $\omega = K = 20$ ✓.
:::more **A valley road with a flat piece:** a zero lifts, a pole lowers.

**Wrong turns**
- K = 10: level read as 20 dB = 10 directly.
- K = 40.
- Zero and pole exchanged.
- (s + 2) form with K not corrected: 20(1 + s/2) = 10(s + 2) ✓; whole: 200(s + 2)/(s(s + 20)).

**Second way for K:** on the flat part G ≈ (K/s)(s/2) = K/2 = 10 ✓.

**End:** (K/2) · 20/s = 200/s: crosses 0 dB at 200 ✓.

**What device is it?** PI controller (K_p = 10, zero at 2) with a filter at 20: typical current controller of a drive ✓.

**Phase:** −90 at both ends, in the middle (6.3) up to −35°.

**Tip:** write a small table: corner, change, factor. Then no factor is forgotten.

**Double bend** (change of 40): double factor or a pair with ζ.
:::remember **Get K from one point before the first corner.**
```

## Resonance peak in an RLC circuit

For a series RLC circuit with the output taken across $C$, the voltage divider gives
$$\frac{V_C}{V_{in}} = \frac{1/(sC)}{R + sL + 1/(sC)} = \frac{1}{LCs^2 + RCs + 1}$$
This is the quadratic block, with $\omega_0 = 1/\sqrt{LC}$ (here $\omega_n$ is usually written $\omega_0$) and $2\zeta/\omega_0 = RC$. At $\omega_0$ its size is $\dfrac{1}{2\zeta} = \dfrac{1}{RC\omega_0} = \dfrac{\omega_0L}{R}$, which is the **quality factor $Q$** of the circuit. So the capacitor voltage is $Q$ times the input there, and the Bode peak is about $20\log Q$ (for a sharp peak, $\omega_r$ and $\omega_0$ are almost the same).

```example Finding R from the peak
:::given
$L = 1$ mH, $C = 250$ µF, peak 26 dB at 2000 rad/s.
:::find
$R$.
:::idea The height of the peak is Q.
:::step Check $\omega_0 = 1/\sqrt{LC}$: $LC = 10^{-3}\times250\times10^{-6}$
$2.5\times10^{-7}$, root $= 5\times10^{-4}$, so $\omega_0 = 2000$ rad/s ✓
:::step $26$ dB as a ratio
$Q = 10^{26/20} = 10^{1.3} \approx 20$
:::step $Q = \omega_0L/R$, so $R = \omega_0L/Q$
$R = 2000\times10^{-3}/20$
:::step Divide
$2/20 = 0.1\ \Omega$
:::answer
**R = 0.10 Ω.** Sense check: $\zeta = \dfrac{1}{2Q} = 0.025$, very light damping, so a tall sharp peak is right ✓.
:::more **A tall slender tower:** its height says how small the losses are.

**Wrong turns**
- Q = 26.
- 10^(2.6) = 400: 10 log used.
- R = ω₀L · Q = 40 Ω.
- C-form: 1/(ω₀C) = 2 Ω ✓ the same reactance.

**What is measured?** V_C/V_s at resonance = Q ✓.

**Bandwidth:** 2000/20 = 100 rad/s = R/L ✓: second way to R: 100 · 10⁻³ = 0.1.

**With R doubled:** 20 dB.

**Low-frequency level** 0 dB: capacitor takes the whole voltage; far above −40 dB/dec ✓.

**The coil's own resistance** is contained: a real coil of 1 mH has about 0.1 Ω: so no resistor at all: the worst case for a filter: input filters of converters need damping: else 26 dB = 20 times over-voltage at start ✓.

**Peak a bit below ω₀:** not visible at ζ = 0.025.
:::remember **26 dB = 20. R = ω₀L/Q.**
```

```watchout
A Bode magnitude plot that is **flat** with phase going to −180° is an **all-pass** with a RHP zero (non-minimum phase). The magnitude alone cannot tell you the phase for such systems. The rules "slope $-20$ ↔ phase $-90^\circ$" and "final phase $= -90^\circ(n - m)$" hold only for minimum-phase systems.
```

## How the exam asks it

```remember
- dB $= 20\log|G|$: products become sums. ×2 = +6 dB, ×10 = +20 dB, ×0.707 = −3 dB.
- $1/s$: −20 dB/dec through 0 dB at $\omega = 1$; phase −90°.
- Each simple pole: −20 dB/dec after its corner, −45° at the corner, −3 dB error there; phase changes over 0.1× to 10× the corner.
- Quadratic: −40 dB/dec after $\omega_n$; value at $\omega_n$ is $-20\log(2\zeta)$; phase −90° at $\omega_n$.
- Final slope $= -20(n - m)$ dB/dec; final phase $= -90^\circ(n - m)$ (minimum phase).
- Read $K$ from the low-frequency line: type 0 → level $20\log K$; type 1 → meets 0 dB at $\omega = K$; type 2 → at $\omega = \sqrt K$.
```

**Typical GATE-style question:** The asymptotic Bode magnitude of a system falls at −20 dB/decade, then −40, then −60. With no zeros, the system has (A) 1 pole (B) 2 poles (C) 3 poles (D) 3 poles and 1 zero. Answer: (C).
