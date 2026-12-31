## Symmetry saves work

Fold a paper butterfly along its middle line: the left wing lands exactly on the right wing. You did not need to measure both wings; one wing told you everything about the other. Waves can have the same kind of symmetry, and it saves a lot of work.

In the last lesson, finding $a_n$ and $b_n$ meant two integrals for every $n$. With symmetry, we can often say **before any integral** that a whole family of coefficients is zero, and halve the work on the rest. In the exam, many 1-mark questions are just this: "which terms are present?" Answer them by looking at the shape, not by integrating.

This lesson proves every symmetry rule from the integrals, so you know **why** it holds. Then it works out the standard waveforms one by one.

## Even and odd functions

```definition
- **Even:** $x(-t) = x(t)$. The graph is a mirror image about the vertical axis ($t = 0$). Examples: $\cos t$, $t^2$, $|t|$.
- **Odd:** $x(-t) = -x(t)$. Turn the graph by 180° about the origin and it lands on itself. Examples: $\sin t$, $t$, $t^3$. An odd function must be $0$ at $t = 0$ (if it is continuous there), because $x(0) = -x(0)$.
```

![Even: the left half is the mirror image of the right half. Odd: the left half is the right half turned upside down](fig:ss3-even-odd)

Why is $\cos$ even and $\sin$ odd? Picture the unit circle. The angle $-\theta$ is the angle $\theta$ reflected in the horizontal axis. Reflection keeps the horizontal position (cosine) and flips the vertical position (sine). So $\cos(-\theta) = \cos\theta$ and $\sin(-\theta) = -\sin\theta$.

### Multiplying even and odd functions

These work just like multiplying $+$ and $-$ signs, with "even" as $+$ and "odd" as $-$. Check each one by putting $-t$ in place of $t$:

- **even × even = even:** $g(-t)h(-t) = g(t)h(t)$.
- **odd × odd = even:** $(-g(t))(-h(t)) = g(t)h(t)$. The two minus signs cancel.
- **even × odd = odd:** $g(t)\cdot(-h(t)) = -g(t)h(t)$.

### The key fact: an odd function has zero area over a symmetric interval

Take an odd function $f$ and integrate it from $-a$ to $a$. Split the interval at zero. In the left part put $t = -u$ (so $dt = -du$, and $t = -a$ becomes $u = a$):

$$\int_{-a}^{0}f(t)\,dt = \int_{a}^{0}f(-u)(-du) = \int_0^a f(-u)\,du = -\int_0^a f(u)\,du$$

The left area is exactly minus the right area. They cancel:

$$\int_{-a}^{a}f(t)\,dt = 0 \quad(f \text{ odd})$$

For an **even** function, $f(-u) = +f(u)$, so the two areas are equal and add:

$$\int_{-a}^{a}f(t)\,dt = 2\int_0^a f(t)\,dt \quad(f \text{ even})$$

![An odd function over a symmetric interval: the area on the left of t = 0 is the negative of the area on the right, so they cancel; an even function's two areas are equal and add](fig:ss3-odd-area)

## Even signal → no sine terms; odd signal → only sine terms

Integrate over the symmetric period $-T_0/2$ to $T_0/2$.

**If $x(t)$ is even:**
- $x(t)\sin n\omega_0t$ is even × odd = **odd**. Its integral is zero. So **every $b_n = 0$**.
- $x(t)\cos n\omega_0t$ is even × even = **even**. Its integral is twice the half: $a_n = \dfrac{2}{T_0}\cdot2\displaystyle\int_0^{T_0/2}x\cos n\omega_0t\,dt$.
- $a_0$ (the average) can be anything.

**If $x(t)$ is odd:**
- $x(t)$ itself is odd, so its integral is zero: **$a_0 = 0$**.
- $x(t)\cos n\omega_0t$ is odd × even = **odd**: **every $a_n = 0$**.
- $x(t)\sin n\omega_0t$ is odd × odd = **even**: $b_n = \dfrac{4}{T_0}\displaystyle\int_0^{T_0/2}x\sin n\omega_0t\,dt$.

This matches common sense. A sum of cosines is even (each cosine is even), so an even wave can only be built from cosines (and a constant). A sum of sines is odd, so an odd wave can only be built from sines.

In the exponential form, $C_n = (a_n - jb_n)/2$. For an even signal $b_n = 0$, so $C_n = a_n/2$ is **real**. For an odd signal $a_n = 0$, so $C_n = -jb_n/2$ is **purely imaginary**.

```formula
| Symmetry | $a_0$ | $a_n$ (cosine) | $b_n$ (sine) | $C_n$ |
|---|---|---|---|---|
| Even | may be non-zero | $\dfrac{4}{T_0}\displaystyle\int_0^{T_0/2}x\cos n\omega_0t\,dt$ | **0** | real |
| Odd | **0** | **0** | $\dfrac{4}{T_0}\displaystyle\int_0^{T_0/2}x\sin n\omega_0t\,dt$ | purely imaginary |
```

```remember
- **Even function → DC and cosine terms only (no sine terms).**
- **Odd function → sine terms only** (no DC, no cosines).
- Half-range shortcut: for an even or odd wave, integrate over half a period and use $4/T_0$ instead of $2/T_0$.
```

```example Which statements are correct?
:::given
The Fourier series of a real periodic function has only P: cosine terms if it is even; Q: sine terms if it is even; R: cosine terms if it is odd; S: sine terms if it is odd.
:::find
The correct pair.
:::idea Even things are made of even parts, odd of odd parts.
:::step Even: $b_n$ integrand is even × odd = odd
$b_n = 0$, cosines (and DC) only: P ✓, Q ✗
:::step Odd: $a_n$ integrand is odd × even = odd
$a_n = 0$, sines only: S ✓, R ✗
:::answer
**P and S.** (Strictly, "only cosine terms" for an even function allows a DC term too; DC is the zeroth cosine, $\cos 0 = 1$.)
:::more **Birds of a feather:** even with even, odd with odd.

**Wrong turns**
- P and R; Q and S.
- Even confused with "even harmonics": **two different things**: even function: cosines (n any); even harmonics: n = 2, 4.

**Three independent questions:** (1) even/odd → cos or sin; (2) half-wave → only odd n; (3) mean → dc.

**Combinations:** odd + half-wave: sin with odd n: square wave; even + half-wave: cos odd n: triangle.

**Neither:** both kinds.

**Origin matters:** the same square wave is odd, even or neither, as one places t = 0; half-wave symmetry does not depend on it ✓: so question 2 is about the wave itself, question 1 about your clock.

**Check of a drawing:** fold the paper at t = 0: covers itself: even; turn by 180°: odd.

**Product rules:** even × odd = odd: integral 0: the base of it all.
:::remember **Even → cosines, odd → sines.**
```

## Half-wave symmetry

```definition
**Half-wave symmetry:** $x\left(t + \dfrac{T_0}{2}\right) = -x(t)$. The second half-cycle is the first half-cycle turned upside down.
```

![Half-wave symmetry: the second half-cycle is the first half-cycle flipped. The 2nd harmonic (dashed) repeats every half-period without flipping, so it cannot be part of such a wave](fig:ss3-half-wave)

### Proof: only odd harmonics survive

Split the $a_n$ integral at the half-period:

$$\frac{T_0}{2}a_n = \int_0^{T_0/2}x(t)\cos n\omega_0t\,dt + \int_{T_0/2}^{T_0}x(t)\cos n\omega_0t\,dt$$

In the second integral put $t = u + T_0/2$, so $u$ runs from $0$ to $T_0/2$. Two things change:
- $x(u + T_0/2) = -x(u)$, by half-wave symmetry.
- $\cos\left(n\omega_0u + n\omega_0T_0/2\right) = \cos(n\omega_0u + n\pi) = (-1)^n\cos n\omega_0u$, because $\omega_0T_0 = 2\pi$, and adding $n\pi$ flips the cosine when $n$ is odd and leaves it alone when $n$ is even.

So the second integral is $(-1)\cdot(-1)^n$ times the first one:

$$\frac{T_0}{2}a_n = \left[1 - (-1)^n\right]\int_0^{T_0/2}x(t)\cos n\omega_0t\,dt$$

- **Even $n$:** $1 - 1 = 0$. So $a_n = 0$.
- **Odd $n$:** $1 + 1 = 2$. So $a_n = \dfrac{4}{T_0}\displaystyle\int_0^{T_0/2}x\cos n\omega_0t\,dt$.

The same steps work for $b_n$ (the sine also picks up $(-1)^n$). And for $a_0$, which is the case $n = 0$: $1 - 1 = 0$, so **no DC**. That is obvious from the picture too: the second half cancels the area of the first half.

**The idea in one line:** an even harmonic (2nd, 4th, …) fits a whole number of cycles into **half** a period, so it repeats unchanged every $T_0/2$. But the wave **flips** every $T_0/2$. A part that never flips cannot belong to a wave that always flips. An odd harmonic, on the other hand, fits an odd number of half-cycles into $T_0/2$, so it flips too, just like the wave.

```formula
**Half-wave symmetry** $x(t + T_0/2) = -x(t)$:
$$a_0 = 0, \qquad a_n = b_n = 0 \ \text{for even } n$$
$$a_n = \frac{4}{T_0}\int_0^{T_0/2}x(t)\cos n\omega_0t\,dt, \qquad b_n = \frac{4}{T_0}\int_0^{T_0/2}x(t)\sin n\omega_0t\,dt \quad (n \text{ odd})$$
```

```remember
- Half-wave symmetry → **only odd harmonics** (1, 3, 5, …) and **no DC**.
- Half-wave symmetry does **not** depend on where you put $t = 0$. Even and odd symmetry **do**.
- Most AC waveforms in power engineering (square waves, transformer magnetising current, converter currents) have half-wave symmetry, so they have no even harmonics. That is why power engineers worry about the 3rd, 5th, 7th harmonics and rarely the 2nd.
```

## Combinations

A wave can have half-wave symmetry **and** be even or odd. Then both sets of rules apply together, and only one small family is left. This is sometimes called **quarter-wave symmetry**, because one quarter of the period then fixes the whole wave.

```formula
| Symmetry | Terms present |
|---|---|
| Even | DC and cosines (all $n$) |
| Odd | sines (all $n$) |
| Half-wave | odd harmonics, both cos and sin, no DC |
| Even + half-wave | odd-harmonic cosines only |
| Odd + half-wave | odd-harmonic sines only (e.g. square wave about $t = 0$) |
| None | everything |
```

```example Reading a wave
:::given
A square wave that is $+1$ for $-T/4 < t < T/4$ and $-1$ for the rest of the period.
:::find
Which terms are present, and their values.
:::idea First look at it: mirror? half-wave? Then only a little is left to work out.
:::step Mirror about $t = 0$
even → no sines
:::step Second half = first half inverted
half-wave → odd harmonics only, no DC
:::step Half-range: $a_n = \dfrac4T\left[\int_0^{T/4}\cos n\omega_0t\,dt - \int_{T/4}^{T/2}\cos n\omega_0t\,dt\right]$; at $t = T/4$ the angle is $n\pi/2$
first part $= \dfrac{\sin(n\pi/2)}{n\omega_0}$
:::step Second part: $\dfrac{\sin n\pi - \sin(n\pi/2)}{n\omega_0}$
$-\dfrac{\sin(n\pi/2)}{n\omega_0}$
:::step First minus second
$\dfrac{2\sin(n\pi/2)}{n\omega_0}$
:::step Multiply by $4/T$ and use $T\omega_0 = 2\pi$
$a_n = \dfrac{8\sin(n\pi/2)}{2\pi n} = \dfrac{4}{n\pi}\sin\dfrac{n\pi}{2}$
:::step $n = 1, 3, 5$: $\sin(n\pi/2) = +1, -1, +1$
$a_1 = \dfrac4\pi,\ a_3 = -\dfrac{4}{3\pi},\ a_5 = \dfrac{4}{5\pi}$
:::answer
Only $a_n$ for odd $n$: $x = \dfrac4\pi\left(\cos\omega_0t - \dfrac13\cos3\omega_0t + \dfrac15\cos5\omega_0t - \cdots\right)$. Sense check: at $t = 0$, $\tfrac4\pi(1 - \tfrac13 + \tfrac15 - \cdots) = \tfrac4\pi\cdot\tfrac\pi4 = 1$ ✓.
:::more **A square wave centred on the clock:** cosines, as at t = 0 it is at its highest.

**Wrong turns**
- All a_n positive: signs alternate + − +.
- sin nπ/2 for even n: 0 ✓.
- Fourth symmetric quarter integrated twice.

**From the known odd square wave** by shifting T/4: sin(nω₀(t + T/4)) = sin(nω₀t + nπ/2): n = 1: cos; n = 3: −cos; n = 5: cos ✓: no integral needed: the best way.

**Test at t = 0:** (4/π)(1 − ⅓ + ⅕) → 1 ✓.

**Quarter-wave symmetry:** even (or odd) **and** half-wave: enough to integrate over one quarter and multiply by 8/T: saves half the work.

**The same wave as pulse train:** d = ½, height 2, minus 1: C_n = 2 sin(nπ/2)/nπ ✓ a_n = 2C_n.

**Magnitudes** as before: 1.27, 0.42, 0.25: a shift changes only phases.
:::remember **Half-wave symmetry → odd n only.**
```

## Hidden symmetry

Sometimes a wave has no symmetry as drawn, but it does after one of two small changes. Neither change touches the harmonics that matter.

**1. Removing the DC.** Adding a constant $K$ to a wave changes only $a_0$. Proof: the extra part of $a_n$ is $\tfrac{2}{T_0}\int K\cos n\omega_0t\,dt = 0$ by orthogonality (step 1 of lesson 2), and the same for $b_n$. So: **subtract the average first, then look for symmetry.**

**2. Shifting the time origin.** Sliding a wave left or right by $t_0$ seconds does not change the size of any harmonic, only its phase. Proof, using the exponential form: the shifted wave $y(t) = x(t - t_0)$ is

$$y(t) = \sum_n C_n e^{jn\omega_0(t - t_0)} = \sum_n \left(C_n e^{-jn\omega_0t_0}\right)e^{jn\omega_0t}$$

So the new coefficient is $C_n e^{-jn\omega_0t_0}$. The factor $e^{-jn\omega_0t_0}$ has size 1, so $|C_n|$, and hence $c_n$, is unchanged. **So you may move $t = 0$ to wherever the wave looks even or odd.** Which harmonics are present, and their sizes, do not depend on that choice.

![Hidden symmetry: a 0-to-2 square wave; subtract its DC of 1 to get a ±1 square wave; shift it by T/4 to make it even. The harmonic sizes never change](fig:ss3-hidden)

```example Square wave shifted to 0 and 2
:::given
$x(t) = 2$ for half a period and $0$ for the other half.
:::find
DC and harmonics.
:::idea Take off the average, and a well-known wave remains.
:::step Average
$a_0 = \dfrac{2\times T/2 + 0}{T} = 1$
:::step Remove DC: $x - 1$
a $\pm1$ square wave
:::step The $\pm1$ square wave has half-wave symmetry
odd harmonics only, amplitude $\dfrac{4}{n\pi}$
:::answer
$x = 1 + \dfrac4\pi(\sin\omega_0t + \tfrac13\sin3\omega_0t + \cdots)$ (time origin at a rising edge). The second harmonic is zero. The original wave has no half-wave symmetry ($0$ does not flip to $-2$), but the DC was hiding it.
:::more **A picture hung one metre higher:** the picture is the same, only its height (dc) changed.

**Wrong turns**
- Amplitude 8/π: from 2: the swing is ±1, not ±2.
- "No symmetry, so all harmonics".
- a₀ = 2.

**Rule:** amplitude of the fundamental = (4/π) × half of the peak-to-peak value ✓ 1.273.

**rms:** 2/√2 = 1.414: also √(1 + 1): dc 1, ac rms 1 ✓.

**A logic clock signal** 0 to 5 V: dc 2.5; 3.18 V at f; 1.06 at 3f: it disturbs radios at odd multiples.

**With duty other than 50%:** even ones come: a designer measures the 2nd harmonic to test the duty.

**Chopper output** (0 and V_s): exactly this: dc = d·V_s; first ripple harmonic largest at d = ½: 2V_s/π.

**Method for any drawing:** first take off the mean; then ask symmetries.
:::remember **DC first, then symmetry.**
```

```example Pulse train with 50 % duty (GATE 2011)
:::given
Pulses of height 1 and width $T/2$, zero in between, one pulse centred at $t = 0$. Series $a_0 + \sum(a_n\cos n\omega t + b_n\sin n\omega t)$.
:::find
Which terms are non-zero.
:::idea Even, with half-wave symmetry after the DC is gone.
:::step Average
$a_0 = 1\times\dfrac12 = 0.5 \ne 0$
:::step Pulse centred at $t = 0$
even → $b_n = 0$, cosines only
:::step Remove the DC: $x - 0.5$
a $\pm0.5$ square wave
:::step It flips every half-period
half-wave → odd $n$ only
:::answer
**$a_0$ and $a_n$ for $n = 1, 3, 5, \dots$** The pulse-train formula of lesson 2 agrees: $d = \tfrac12$ makes every even $C_n$ zero. Any other duty cycle brings the even harmonics back.
:::more **Same train, seen from the middle of a wagon.**

**Wrong turns**
- a₀ = 0: "square wave".
- All n: half-wave symmetry not seen because of the dc.
- b_n: the pulse centred, not beginning, at 0.

**If the pulse began at 0:** a₀ and b_n odd n: other option in GATE: read the drawing's origin!

**If the width were T/4 centred:** a₀, all a_n except n = 4, 8.

**Values:** 0.5; a₁ = 2/π = 0.637; a₃ = −0.212; a₅ = 0.127.

**Three marks in one minute:** mean ≠ 0? centre? half-wave? → a₀, cosine, odd.

**GATE writes** "a₀ and a_n, n = 1, 3, 5 and so on": the right option was mostly missed because of a₀.

**On the oscilloscope:** "AC coupling" takes the a₀ off: the wave slides down to ±0.5.
:::remember **a₀ and odd a_n.**
```

```example Second harmonic of a square wave (GATE 2010)
:::given
$+1$ for $0 < t < T/2$, $-1$ for $T/2 < t < T$, repeating.
:::find
Amplitude of the 2nd harmonic.
:::idea Half-wave symmetry kills the even ones, no integral needed.
:::step Check $x(t + T/2) = -x(t)$
yes: half-wave symmetry
:::step So even harmonics vanish
$\ans{0}$
:::answer
0. The fundamental is $4/\pi$; $2/\pi$ is not a harmonic of this wave at all.
:::more **The second half says exactly the opposite of the first:** no even voice survives.

**Wrong turns**
- 2/π: 4/(2π): formula 4/nπ used for n = 2.
- 4/π.

**Why do even ones vanish?** For n even, the harmonic runs a whole number of turns in half a period: it is the same in both halves; the wave has changed its sign: the products cancel ✓.

**With slightly unequal halves** (52/48%): the second harmonic is about 0.08 against 1.27: even ones are a sign of dc or asymmetry.

**In power systems:** 2nd harmonic in a transformer current → inrush (one-sided magnetising): relays use it to tell inrush from a fault: "second-harmonic restraint" at about 15%: a beautiful use of this example.

**Which waves have it?** Half-wave rectified sine, sawtooth, pulse trains with d ≠ ½.
:::remember **2nd harmonic = 0.**
```

## Standard waveforms, worked out

Now we use symmetry to work out the waveforms that appear again and again. For each one: spot the symmetry, then do only the integral that is left.

![The standard waveforms with their symmetries: triangle (even, half-wave), sawtooth (odd), full-wave rectified sine (even, period halved), half-wave rectified sine (none, but hidden)](fig:ss3-waveforms)

### 1. Triangle wave

The triangle goes from $+A$ at $t = 0$ straight down to $-A$ at $t = T_0/2$, and is the mirror image on the other side. It is **even** and has **half-wave symmetry**, so only odd-harmonic cosines are present. On $0 < t < T_0/2$ it is the straight line $x(t) = A\left(1 - \dfrac{4t}{T_0}\right)$.

```example Triangle wave by the half-range integral
:::given
$x(t) = A(1 - 4t/T_0)$ on $0 < t < T_0/2$; even; half-wave symmetric.
:::find
$a_n$.
:::idea A curve without jumps needs fewer high harmonics.
:::step Half-range formula
$a_n = \dfrac{4}{T_0}\displaystyle\int_0^{T_0/2}A\left(1 - \dfrac{4t}{T_0}\right)\cos n\omega_0t\,dt$
:::step Part 1: $\int_0^{T_0/2}\cos n\omega_0t\,dt = \dfrac{\sin n\pi}{n\omega_0}$
$0$
:::step Part 2 by parts: $\int t\cos kt\,dt = \dfrac{t\sin kt}{k} + \dfrac{\cos kt}{k^2}$, with $k = n\omega_0$
$\left[\dfrac{t\sin n\omega_0t}{n\omega_0} + \dfrac{\cos n\omega_0t}{(n\omega_0)^2}\right]_0^{T_0/2}$
:::step At $T_0/2$: $\sin n\pi = 0$; at 0: $t = 0$
$\dfrac{\cos n\pi - 1}{(n\omega_0)^2}$
:::step So $a_n = \dfrac{4A}{T_0}\left(-\dfrac{4}{T_0}\right)\dfrac{\cos n\pi - 1}{n^2\omega_0^2}$
$a_n = \dfrac{16A(1 - \cos n\pi)}{n^2\,\omega_0^2T_0^2}$
:::step $\omega_0^2T_0^2 = (2\pi)^2 = 4\pi^2$
$a_n = \dfrac{4A(1 - \cos n\pi)}{n^2\pi^2}$
:::step Odd $n$: $1 - \cos n\pi = 2$
$a_n = \ans{\dfrac{8A}{n^2\pi^2}}$
:::answer
$x(t) = \dfrac{8A}{\pi^2}\left(\cos\omega_0t + \dfrac19\cos3\omega_0t + \dfrac1{25}\cos5\omega_0t + \cdots\right)$. Sense check at $t = 0$: $\dfrac{8A}{\pi^2}\times\dfrac{\pi^2}{8} = A$ ✓ (using $1 + \tfrac19 + \tfrac1{25} + \cdots = \tfrac{\pi^2}{8}$).
:::more **A roof without cliffs:** already the first cosine is nearly the roof.

**Wrong turns**
- 1/n: that is for jumps.
- 4A/π²: factor of the odd n forgotten.
- Even n: 0 ✓.

**From the square wave:** the slope of the triangle is a square wave of height 4A/T₀: divide its series by nω₀: (4/nπ)(4A/T₀)/(n2π/T₀) = 8A/n²π² ✓: integrate instead of by parts: quickest.

**Test at t = 0:** (8A/π²)(1 + 1/9 + 1/25) = A ✓.

**Fundamental's share of power:** (0.81²/2)/(1/3) = 98.6%: THD 12%.

**Rule of smoothness:** jump: 1/n; corner: 1/n²; jump only in the second derivative: 1/n³.

**In practice:** ripple current of a chopper with coil is triangular: small harmonics; the magnetic field of an evenly spread winding is triangular: therefore distributed windings give nearly sine waves.
:::remember **Triangle: 8A/n²π². Square: 1/n.**
```

**A second way, with no integral.** The slope of the triangle is $+4A/T_0$ on one half and $-4A/T_0$ on the other: the **derivative of a triangle is a square wave**. So the triangle is the **integral** of a square wave. Integrating $\sin n\omega_0t$ gives $-\cos n\omega_0t/(n\omega_0)$: each harmonic gets **divided by $n$** once more. The square wave's $1/n$ becomes the triangle's $1/n^2$.

That gives a rule worth knowing. A wave with **jumps** has harmonics falling as $1/n$. A wave with only **corners** (kinks) falls as $1/n^2$. A smoother wave falls faster still. The sharper the shape, the more high harmonics it needs.

### 2. Sawtooth wave

The sawtooth rises in a straight line from $-A$ to $+A$ over one period, then drops back at once. Take $t = 0$ at its middle, so $x(t) = \dfrac{2A}{T_0}t$ for $-T_0/2 < t < T_0/2$. It is **odd**, so sines only. It does **not** have half-wave symmetry, so expect **all** harmonics.

```example Sawtooth wave
:::given
$x(t) = \dfrac{2At}{T_0}$ for $-T_0/2 < t < T_0/2$; odd.
:::find
$b_n$.
:::idea It has jumps and no half-wave symmetry, so all harmonics are there.
:::step Half-range formula
$b_n = \dfrac{4}{T_0}\displaystyle\int_0^{T_0/2}\dfrac{2At}{T_0}\sin n\omega_0t\,dt$
:::step Pull out the constants
$b_n = \dfrac{8A}{T_0^2}\displaystyle\int_0^{T_0/2}t\sin n\omega_0t\,dt$
:::step By parts: $\int t\sin kt\,dt = -\dfrac{t\cos kt}{k} + \dfrac{\sin kt}{k^2}$
$\left[-\dfrac{t\cos n\omega_0t}{n\omega_0} + \dfrac{\sin n\omega_0t}{(n\omega_0)^2}\right]_0^{T_0/2}$
:::step At $T_0/2$ the sine part is $\sin n\pi = 0$
$-\dfrac{T_0\cos n\pi}{2n\omega_0}$
:::step So $b_n = \dfrac{8A}{T_0^2}\times\left(-\dfrac{T_0\cos n\pi}{2n\omega_0}\right)$
$b_n = -\dfrac{4A\cos n\pi}{n\,\omega_0T_0}$
:::step $\omega_0T_0 = 2\pi$, $\cos n\pi = (-1)^n$
$b_n = \ans{\dfrac{2A}{n\pi}(-1)^{n+1}}$
:::answer
$x(t) = \dfrac{2A}{\pi}\left(\sin\omega_0t - \dfrac12\sin2\omega_0t + \dfrac13\sin3\omega_0t - \cdots\right)$. All harmonics, falling as $1/n$ (it has a jump). At the jump ($t = T_0/2$) every term is $\sin n\pi = 0$: the midpoint of $+A$ and $-A$ ✓.
:::more **A slow climb and a sudden fall:** every harmonic is needed for the cliff.

**Wrong turns**
- (−1)ⁿ: sign: first term must be +: the wave rises at 0 ✓.
- Even n = 0: no half-wave symmetry.
- A/nπ.

**Test at T₀/4:** x = A/2: (2A/π)(1 − ⅓ + ⅕) = (2A/π)(π/4) = A/2 ✓.

**At the jump:** 0: mean of +A and −A.

**rms:** A/√3; fundamental's share: (0.637²/2)/(1/3) = 61%: THD 80%: rich sound: synthesisers and violins.

**0 to A type:** mean A/2, all harmonics A/nπ with minus.

**From derivative:** slope constant 2A/T₀ and an impulse −2A at each jump: impulses have equal lines for all n: divided by nω₀: 1/n ✓.

**Where?** Time base of oscilloscopes, PWM comparators (with triangle: fewer harmonics).
:::remember **Sawtooth: 2A/nπ, signs alternate.**
```

**The 0-to-A sawtooth: hidden symmetry.** A ramp $x(t) = At/T_0$ on $0 < t < T_0$ has an average of $A/2$. Subtract it, and what is left is odd about $t = 0$. So $a_n = 0$ and only sines remain. Directly: $b_n = \dfrac{2}{T_0}\displaystyle\int_0^{T_0}\dfrac{At}{T_0}\sin n\omega_0t\,dt = \dfrac{2A}{T_0^2}\left(-\dfrac{T_0\cos2n\pi}{n\omega_0}\right) = -\dfrac{2A}{n\,\omega_0T_0} = -\dfrac{A}{n\pi}$. So $x = \dfrac{A}{2} - \dfrac{A}{\pi}\left(\sin\omega_0t + \tfrac12\sin2\omega_0t + \tfrac13\sin3\omega_0t + \cdots\right)$.

### 3. Full-wave rectified sine

A bridge rectifier turns $A\sin\omega t$ into $x(t) = A|\sin\omega t|$. Here $\omega$ is the **supply's** angular frequency. Two facts first:
- The negative half is turned up, so the period **halves** (lesson 1): $T_0 = \pi/\omega$, and the fundamental of the output is $\omega_0 = 2\pi/T_0 = 2\omega$. On 50 Hz mains, the output's harmonics are at 100, 200, 300 Hz …
- $|\sin|$ is **even** about $t = 0$, so only DC and cosines.

```example Full-wave rectified sine
:::given
$x(t) = A|\sin\omega t|$, period $T_0 = \pi/\omega$, harmonics at $2k\omega$ ($k = 1, 2, 3, \dots$).
:::find
$a_0$ and $a_k$.
:::idea Turning up the negative half doubles the frequency.
:::step $a_0$: average of one hump, $\dfrac{1}{T_0}\int_0^{\pi/\omega}A\sin\omega t\,dt$
$\dfrac{\omega}{\pi}\cdot A\cdot\dfrac{1 - \cos\pi}{\omega}$
:::step Simplify
$a_0 = \ans{\dfrac{2A}{\pi}}$
:::step $a_k = \dfrac{2}{T_0}\int_0^{T_0}A\sin\omega t\cos2k\omega t\,dt$; product to sum
$\sin\omega t\cos2k\omega t = \tfrac12\left[\sin(1+2k)\omega t + \sin(1-2k)\omega t\right]$
:::step For odd $m$: $\int_0^{\pi/\omega}\sin m\omega t\,dt = \dfrac{1 - \cos m\pi}{m\omega}$
$\dfrac{2}{m\omega}$
:::step Use it with $m = 1 + 2k$ and $m = 1 - 2k$ (both odd)
$\int_0^{T_0}\sin\omega t\cos2k\omega t\,dt = \dfrac12\left[\dfrac{2}{(1+2k)\omega} + \dfrac{2}{(1-2k)\omega}\right]$
:::step Add the fractions: $\dfrac{1}{1+2k} + \dfrac{1}{1-2k} = \dfrac{2}{1 - 4k^2}$
$\dfrac{2}{(1 - 4k^2)\,\omega}$
:::step $a_k = \dfrac{2\omega}{\pi}\cdot A\cdot\dfrac{2}{(1 - 4k^2)\omega}$
$a_k = \dfrac{4A}{\pi(1 - 4k^2)} = \ans{-\dfrac{4A}{\pi(4k^2 - 1)}}$
:::answer
$A|\sin\omega t| = \dfrac{2A}{\pi} - \dfrac{4A}{\pi}\left(\dfrac{\cos2\omega t}{3} + \dfrac{\cos4\omega t}{15} + \dfrac{\cos6\omega t}{35} + \cdots\right)$.
Sense check at $t = 0$, where $|\sin 0| = 0$: the bracket is $\tfrac13 + \tfrac1{15} + \tfrac1{35} + \cdots = \tfrac12$, so $\tfrac{2A}{\pi} - \tfrac{4A}{\pi}\cdot\tfrac12 = 0$ ✓. No component at the supply frequency $\omega$; the biggest ripple is at $2\omega$.
:::more **All valleys become hills:** the ground is now 0.637, and the ripple has double rhythm.

**Wrong turns**
- Harmonics counted from ω: "2nd, 4th, 6th" of the mains; or n = 1, 2, 3 of the new period: both ways are in books.
- A/π: half wave.
- ω itself present: no.

**Formula:** x = 2A/π − (4A/π)(cos 2ωt/3 + cos 4ωt/15 + cos 6ωt/35): 3 = 1·3, 15 = 3·5, 35 = 5·7: easy to keep.

**Test at t = 0:** 2/π − (4/π)(⅓ + 1/15 + 1/35 and so on = ½) = 0 ✓.

**First ripple:** 0.424A at 100 Hz: that is 67% of the dc: a filter must take it.

**Falls as 1/n²:** corners, no jumps ✓.

**230 V bridge:** dc 207 V, 100 Hz part 138 V peak; with L filter: I₂ = 138/(2ωL): this formula sizes the choke.
:::remember **DC 2A/π, only even harmonics.**
```

### 4. Half-wave rectified sine: a clever split

A single diode keeps the positive half of $A\sin\omega t$ and blocks the negative half. As drawn, the wave is neither even nor odd and has no half-wave symmetry. But look at this split:

$$\text{half-wave} = \frac{A}{2}\sin\omega t + \frac{A}{2}|\sin\omega t|$$

Check it. When $\sin\omega t > 0$: $\tfrac A2\sin + \tfrac A2\sin = A\sin\omega t$ ✓. When $\sin\omega t < 0$: $\tfrac A2\sin - \tfrac A2\sin = 0$ ✓.

![Half-wave rectified sine = half a sine wave + half a full-wave rectified sine](fig:ss3-rectified-split)

So we already know its series: half the sine, plus half the full-wave series.

```example Half-wave rectified sine
:::given
$x(t) = A\sin\omega t$ when positive, 0 otherwise. Period $2\pi/\omega$, so $\omega_0 = \omega$.
:::find
Its Fourier series.
:::idea The half wave is half a sine plus half a full wave.
:::step Split
$x = \dfrac A2\sin\omega t + \dfrac A2|\sin\omega t|$
:::step Half of the full-wave DC
$\dfrac12\times\dfrac{2A}{\pi} = \dfrac{A}{\pi}$
:::step Half of the full-wave cosines
$-\dfrac{2A}{\pi}\left(\dfrac{\cos2\omega t}{3} + \dfrac{\cos4\omega t}{15} + \cdots\right)$
:::step Add the sine part
$+\dfrac{A}{2}\sin\omega t$
:::answer
$x(t) = \dfrac{A}{\pi} + \dfrac{A}{2}\sin\omega t - \dfrac{2A}{\pi}\left(\dfrac{\cos2\omega t}{3} + \dfrac{\cos4\omega t}{15} + \dfrac{\cos6\omega t}{35} + \cdots\right)$.
DC $A/\pi = 0.318A$ (half of the full-wave $0.637A$, as expected: half the humps). Then the fundamental, then **only even harmonics**. Sense check: average of $A\sin$ over a positive half is $2A/\pi$, and it is on half the time, giving $A/\pi$ ✓.
:::more **Half a loaf is half a sine plus half of the double-humped one.**

**Wrong turns**
- Only odd harmonics: "square-like".
- Fundamental A.
- dc 2A/π.

**Test at ωt = 90°:** 0.318 + 0.5 + 0.637(⅓ − 1/15 + 1/35) = 0.318 + 0.5 + 0.188 = 1.006 ✓ ≈ 1.

**At 270°:** 0.318 − 0.5 + 0.188 = 0.006 ✓ ≈ 0.

**The split trick:** max(x, 0) = ½(x + |x|): works for any wave: also triangle and noise.

**rms:** A/2: power A²/4 = 0.101 + 0.125 + 0.0225 and small rests ✓ 0.25.

**Why is half wave disliked?** DC in the supply current (transformer saturates), ripple at 50 Hz, large second harmonic.

**Single thyristor or a dimmer with one half missing:** the same spectrum: a fault in one valve of a rectifier is seen by the 50 Hz line in the output.
:::remember **A/π + (A/2) sin ωt + even ones.**
```

### Summary of the standard series

```formula
| Waveform (peak $A$) | Symmetry | Series |
|---|---|---|
| Square, odd ($\pm A$) | odd + half-wave | $\dfrac{4A}{\pi}\left(\sin\omega_0t + \tfrac13\sin3\omega_0t + \tfrac15\sin5\omega_0t + \cdots\right)$ |
| Square, even ($\pm A$) | even + half-wave | $\dfrac{4A}{\pi}\left(\cos\omega_0t - \tfrac13\cos3\omega_0t + \tfrac15\cos5\omega_0t - \cdots\right)$ |
| Triangle ($\pm A$, peak at 0) | even + half-wave | $\dfrac{8A}{\pi^2}\left(\cos\omega_0t + \tfrac19\cos3\omega_0t + \tfrac1{25}\cos5\omega_0t + \cdots\right)$ |
| Sawtooth ($-A$ to $A$) | odd | $\dfrac{2A}{\pi}\left(\sin\omega_0t - \tfrac12\sin2\omega_0t + \tfrac13\sin3\omega_0t - \cdots\right)$ |
| Full-wave rectified $A\lvert\sin\omega t\rvert$ | even, period halved | $\dfrac{2A}{\pi} - \dfrac{4A}{\pi}\left(\tfrac13\cos2\omega t + \tfrac1{15}\cos4\omega t + \cdots\right)$ |
| Half-wave rectified | hidden | $\dfrac{A}{\pi} + \dfrac{A}{2}\sin\omega t - \dfrac{2A}{\pi}\left(\tfrac13\cos2\omega t + \tfrac1{15}\cos4\omega t + \cdots\right)$ |
| Pulse train (duty $d$, centred) | even | $C_n = A\,d\,\dfrac{\sin n\pi d}{n\pi d}$ |
```

```remember
- Jumps → harmonics fall as $1/n$ (square, sawtooth, pulse). Corners only → $1/n^2$ (triangle, rectified sines).
- DC values: full-wave $2A/\pi = 0.637A$; half-wave $A/\pi = 0.318A$.
- Full-wave rectified: no fundamental of the supply; ripple at $2\omega$ and its multiples.
- Half-wave rectified: DC, fundamental, then only even harmonics.
```

## How the exam asks it

```remember
- Even → no sines. Odd → no DC, no cosines.
- Half-wave symmetry → only odd harmonics, no DC.
- Even + half-wave → odd cosines only; odd + half-wave → odd sines only.
- Look at the wave **after removing its DC**; move $t = 0$ if that makes it even or odd (sizes of harmonics do not change).
- Square wave (50 % duty) → odd harmonics only; any other duty cycle brings even harmonics back.
```

```watchout
- "Even function" (symmetry) is not the same as "even harmonics". An even function can be full of odd harmonics (the even square wave).
- Even/odd symmetry depends on where $t = 0$ is; half-wave symmetry does not.
- An even function can have a DC term; an odd function cannot.
- The full-wave rectified sine's fundamental is $2\omega$, not $\omega$.
```

**Typical GATE-style question:** A periodic signal with half-wave symmetry, $x(t \pm T/2) = -x(t)$, contains (A) only odd harmonics (B) only even harmonics (C) only cosine terms (D) a dc term. Answer: (A)
