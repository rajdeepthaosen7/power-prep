A polar plot draws the same information as a Bode plot, but on one picture: for each frequency, put a dot at distance $|G|$ and angle $\angle G$, then join the dots.

The point to watch is **−1**. If the open loop $GH$ ever equals −1, then $1 + GH = 0$ and the closed loop has a pole right on the edge. The Nyquist test counts how the plot wraps around −1 to tell you whether the closed loop is stable, without solving for any roots. This lesson builds the test from one simple picture: an arrow that turns once when you walk round it.

## Polar plot

```definition
**Polar plot:** the curve traced by the tip of the phasor $G(j\omega)$ in the complex plane as $\omega$ goes from 0 to $\infty$. Each point has magnitude $|G(j\omega)|$ (its distance from the origin) and angle $\angle G(j\omega)$ (measured from the positive real axis, negative = clockwise). Mark the direction of increasing $\omega$ with an arrow.
```

To draw one, make a small table. For $G(s) = \dfrac{1}{1 + s}$:

| $\omega$ | 0 | 0.5 | 1 | 2 | $\infty$ |
|---|---|---|---|---|---|
| $\lvert G\rvert = 1/\sqrt{1 + \omega^2}$ | 1 | 0.894 | 0.707 | 0.447 | 0 |
| $\angle G = -\tan^{-1}\omega$ | $0^\circ$ | $-26.6^\circ$ | $-45^\circ$ | $-63.4^\circ$ | $-90^\circ$ |

Plot the five dots and join them: you get a half-circle below the real axis, from 1 to the origin. (It really is a circle, of centre 0.5 and radius 0.5.)

### Where a polar plot starts and ends

You rarely need the whole table. The two ends follow from which terms win.

**Start ($\omega \to 0$).** Every bracket $(1 + s/a)$ becomes 1, so $G \approx \dfrac{K}{(j\omega)^N}$, where $N$ is the type.
- Type 0 ($N = 0$): $G \to K$, a **finite point on the positive real axis**.
- Type 1: size $K/\omega \to \infty$, angle $-90^\circ$. The plot comes in **from infinity along $-90^\circ$** (from far below).
- Type 2: size $K/\omega^2 \to \infty$, angle $-180^\circ$. It comes in **from infinity along $-180^\circ$** (from far left).

**End ($\omega \to \infty$).** Only the highest powers of $s$ matter: $G \approx \dfrac{\text{const}}{(j\omega)^{n - m}}$ for $n$ poles and $m$ zeros. If $n > m$ (strictly proper) the size goes to 0 and the angle to $-90^\circ(n - m)$. So the plot **ends at the origin, arriving along the angle $-90^\circ(n - m)$**.

A small extra for type 1. For $\dfrac{K}{s(1 + sT)}$, the real part is $\dfrac{-KT}{1 + \omega^2T^2}$, which tends to $-KT$ as $\omega \to 0$. So the curve comes in from far below, not along the imaginary axis itself, but along the **vertical line $\text{Re} = -KT$**.

![Polar plots of a type 0, type 1 and type 2 system: where each starts and where each ends](fig:ct5-polar-types)

```remember
Where the polar plot starts and ends (for $G = \dfrac{K(\ldots)}{s^N(\ldots)}$, $n$ poles, $m$ zeros):
- **Start ($\omega \to 0$):** type 0 → finite point $K$ on the positive real axis; type 1 → infinite, along −90°; type 2 → infinite, along −180°.
- **End ($\omega \to \infty$):** at the origin, approaching along the angle $-90^\circ(n - m)$ (strictly proper).
- **Crossing the negative real axis:** where $\angle G = -180^\circ$ (phase crossover frequency $\omega_{pc}$), i.e. where the imaginary part of $G(j\omega)$ is zero.
```

### Where does it cross the negative real axis?

This crossing is the most important point of the plot, because −1 lies on the negative real axis. Find it by making the **imaginary part zero**, or the **phase $-180^\circ$**.

```example Crossing point of K/(s(s + 1)(s + 2))
:::given
$G(s) = \dfrac{K}{s(s + 1)(s + 2)}$.
:::find
The frequency and the point where the polar plot crosses the negative real axis.
:::idea On the real axis there is no imaginary part. That gives ω, and ω the point.
:::step Put $s = j\omega$ in the denominator: $(j\omega + 1)(j\omega + 2)$
$2 - \omega^2 + j3\omega$
:::step Multiply by $j\omega$ (use $j^2 = -1$)
$-3\omega^2 + j\omega(2 - \omega^2)$
:::step The plot is on the real axis when this has no imaginary part
$2 - \omega^2 = 0$, so $\omega_{pc} = \sqrt2$ rad/s
:::step Denominator there: $-3\times2$
$-6$
:::step So
$G(j\sqrt2) = \dfrac{K}{-6} = -\dfrac{K}{6}$
:::answer
**Crosses at $-K/6$, when $\omega = \sqrt2 = 1.41$ rad/s.** For $K = 3$ that is $-0.5$; for $K = 6$ the plot passes right through −1.
:::more **A comet's path** meets the axis at one place: find the date first, then the place.

**Wrong turns**
- ω = 2.
- Denominator +6.
- K/6.
- Real part set to zero: that gives the crossing with the **imaginary** axis.

**Second way, Routh:** s³ + 3s² + 2s + K: K = 6, ω = √2 ✓: the crossing at K = 6 is −1, so for any K it is −K/6. For third order always quicker.

**Shortcut:** for K/(s(s + a)(s + b)): ω = √(ab), crossing −K/(ab(a + b)) ✓: 1 · 2 · 3 = 6.

**Start and end of the plot:** ω → 0: at −90°, far down, along the line Re = −0.75K; ω → ∞: into the origin at −270° ✓: "type 1, relative degree 3".

**With a further zero** at −3: s + 3: no crossing any more: compare.
:::remember **Im = 0 → ω → value.** Same as Routh.
```

```example Crossing point with a time delay
:::given
$G(s) = \dfrac{\pi e^{-0.25s}}{s}$.
:::find
Where the plot crosses the negative real axis.
:::idea The delay turns by ωT, in radians.
:::step Phase $= -\dfrac{\pi}{2}$ (from $1/s$) $- 0.25\omega$ (from the delay); set equal to $-\pi$
$0.25\omega = \dfrac{\pi}{2}$
:::step Solve
$\omega_{pc} = 2\pi$ rad/s
:::step Magnitude there $= \pi/\omega$ (the delay has size 1)
$\dfrac{\pi}{2\pi} = 0.5$
:::answer
**At $(-0.5, j0)$.**
:::more **A clock hand that keeps turning** while the size shrinks: a spiral.

**Wrong turns**
- Degrees: 0.25ω = 90.
- ω = 2π Hz.
- −π/ω with ω = 1.
- Only one crossing: there are more: at 0.25ω = π/2 + 2π: 10π: −0.1 ✓: the first one counts.

**Stable?** −0.5 lies right of −1 ✓: GM = 2.

**Longest delay with K = π:** crossing −1: π/ω = 1: ω = π, T = 0.5 s ✓.

**General:** K e^(−sT)/s: crossing −2KT/π; stable for KT < π/2 = 1.57 ✓ a formula worth keeping: here 0.785.

**PM:** ω_gc = π; 90° − π · 0.25 · 57.3 = 45° ✓.

**Meaning of KT:** gain × dead time: a pilot with slow reaction must steer gently: drunk driving: T large: weaving.
:::remember **−90° − ωT = −180°.**
```

![Polar plot of 3/(s(s+1)(s+2)): it crosses the real axis at −0.5, short of −1](fig:ct5-nyquist)

## Why we need something more than the polar plot

The closed loop $\dfrac{G}{1 + GH}$ has its poles where $1 + G(s)H(s) = 0$. We want to know whether any of them lie in the right half-plane (RHP). We know $GH$ as a neat product of factors, but the roots of $1 + GH$ are messy. Nyquist found a way to count the RHP roots of $1 + GH$ **from the plot of $GH$ alone**. The tool is the argument principle.

### The Nyquist contour

First, draw a closed path in the s-plane that fences in the whole right half-plane:
1. go **up the $j\omega$ axis** from $-j\infty$ to $+j\infty$;
2. come back along a **huge semicircle** of radius $R \to \infty$ through the right half-plane.

It is travelled **clockwise**. Anything inside this fence is in the RHP.

![The Nyquist contour fences in the whole right half-plane; a pole on the jω axis is stepped around by a small semicircle](fig:ct5-nyquist-contour)

### The argument principle, as a picture

Take one factor $(s - z)$, where $z$ is a zero. It is an arrow from $z$ to the point $s$. Now walk $s$ once around a closed fence, clockwise, and watch the arrow.

- **If $z$ is inside the fence**, the arrow points every way in turn, right, down, left, up, and back to right. It turns **one full circle, clockwise**: $-360^\circ$. Think of a goat tied to a post inside a fenced field: as you walk round the fence, the goat must turn a full circle to keep watching you.
- **If $z$ is outside the fence**, the arrow only swings to and fro inside a fan, and comes back to where it started. Net turn: **zero**. A goat outside the field only turns its head a little left and right.

![The arrow from a zero turns once when the zero is inside the contour, and not at all when it is outside](fig:ct5-argument-principle)

Now take a whole function $F(s) = \dfrac{(s - z_1)(s - z_2)\cdots}{(s - p_1)(s - p_2)\cdots}$. Its angle is the sum of the zero arrows' angles **minus** the sum of the pole arrows' angles. Walk $s$ once round the fence, clockwise:
- each zero inside adds one clockwise turn;
- each pole inside adds one **anti**clockwise turn (because it is subtracted);
- everything outside adds nothing.

So if $Z$ zeros and $P$ poles of $F$ are inside the fence, the angle of $F(s)$ turns $(Z - P)$ times clockwise in all. That means the plot of $F(s)$ **winds round the origin $(Z - P)$ times clockwise**:
$$N = Z - P \quad\Longleftrightarrow\quad Z = N + P$$
This is the **argument principle** ("argument" is the old word for angle).

### Applying it to $1 + GH$

Choose $F(s) = 1 + G(s)H(s)$ and the Nyquist contour as the fence. Write $G = \dfrac{N_G}{D_G}$ and $H = \dfrac{N_H}{D_H}$:
$$1 + GH = \frac{D_GD_H + N_GN_H}{D_GD_H}$$
- The **zeros** of $1 + GH$ are the roots of $D_GD_H + N_GN_H = 0$, the characteristic equation: they are the **closed-loop poles**. So $Z$ = closed-loop poles in the RHP. This is what we want.
- The **poles** of $1 + GH$ are the roots of $D_GD_H$: the **open-loop poles**. So $P$ = open-loop poles in the RHP. We can read these from $GH$.
- $N$ = how many times the plot of $1 + GH$ winds round the origin, clockwise.

### Why count around −1 instead of the origin

We have the plot of $GH$, not of $1 + GH$. But $1 + GH$ is just $GH$ with 1 added to every point: the **same curve moved one unit to the right**. Moving the curve right by 1 moves the point −1 to the origin. So "the plot of $1 + GH$ winds round the origin" is exactly the same as "the plot of $GH$ winds round −1". That is why −1 is the critical point.

**Counting the windings.** Draw a straight ray from −1 out to infinity in any direction (to the left is easiest). Walk along the plot in the direction of the arrows. Each time the plot crosses the ray, decide if it is going round −1 clockwise (count +1) or anticlockwise (count −1). The total is $N$. You can also simply follow the arrow from −1 to the moving point and count its full turns.

![The same curve in the GH plane (count around −1) and shifted by 1 in the 1 + GH plane (count around the origin); crossings of a ray give N](fig:ct5-shift-count)

```formula
$$Z = N + P$$
- $P$ = number of **open-loop** poles ($GH$) in the right half-plane;
- $N$ = number of **clockwise** encirclements of the point $(-1, j0)$ by the Nyquist plot of $GH$ (anticlockwise counts as negative);
- $Z$ = number of **closed-loop** poles in the right half-plane.
The closed loop is **stable only if $Z = 0$**, i.e. $N = -P$ (the plot must encircle −1 **anticlockwise** $P$ times).
```

The same count can be done for $1 + GH$ around the **origin** (it is just the $GH$ plot shifted right by 1).

## Drawing the full Nyquist plot

The Nyquist plot is the image of the whole contour. It has three parts.

1. **The positive $j\omega$ axis** ($\omega$ from 0 to $\infty$): this is just the **polar plot**.
2. **The negative $j\omega$ axis** ($\omega$ from $-\infty$ to 0): $GH(-j\omega)$ is the complex conjugate of $GH(j\omega)$, because the coefficients are real. So this part is the **mirror image of the polar plot in the real axis**.
3. **The huge semicircle** ($|s| \to \infty$): $GH \approx \dfrac{\text{const}}{s^{n - m}}$. For a strictly proper $GH$ ($n > m$) this is 0, so the whole semicircle shrinks to **the origin**. For $n = m$ it shrinks to one point, the ratio of the leading coefficients.

```example Image of the infinite arc
:::given
$G(s)H(s) = \dfrac{3s + 5}{s - 1}$.
:::find
Where the infinite semicircle of the Nyquist contour maps.
:::idea For huge s only the highest powers live.
:::step Let $s \to \infty$: only the highest powers matter
$\dfrac{3s}{s}$
:::answer
**To the single point $GH = 3$.** (Numerator and denominator have the same degree, so it is a constant, not the origin.)
:::more **From very far away every house looks like a point.**

**Wrong turns**
- Origin: only if the denominator has the higher degree.
- −5: value at s = 0.
- 5/(−1).

**The whole plot:** a circle: from −5 (ω = 0) to 3 (ω = ∞): centre −1, radius 4 ✓: goes round −1 once, against the clock: N = −1; P = 1: Z = 0: stable ✓: direct: s − 1 + 3s + 5 = 0: s = −1 ✓.

**If the numerator were of higher degree:** the arc maps to an infinite arc: not physical.

**Type 1:** the small half circle at the origin gives the big arc from +90° to −90° clockwise ✓ other half of the topic.

**Where GATE asks it:** statement type: "image of the infinite semicircle for a proper, not strictly proper function": constant.

**D = 3:** the direct path in state space.
:::remember **Same degree: one point.** Strictly proper: the origin.
```

### Poles on the $j\omega$ axis: the small detour and the big arc

If $GH$ has a pole at $s = 0$ (type 1 or more), the contour cannot pass through it: $GH$ would be infinite there. So we step round it with a **tiny semicircle** of radius $\varepsilon$ (epsilon, a very small number), bulging into the right half-plane. This keeps the pole **outside** the fence, so it is not counted in $P$.

What does the tiny semicircle map to? On it, $s = \varepsilon e^{j\theta}$, with $\theta$ going from $-90^\circ$ (point A, just below the origin) through $0^\circ$ (point B) to $+90^\circ$ (point C, just above). Close to $s = 0$ the factor $1/s$ dominates, so for a type-1 $GH$:
$$GH \approx \frac{K}{s} = \frac{K}{\varepsilon}e^{-j\theta}$$
- The size $K/\varepsilon$ is **huge**, because $\varepsilon$ is tiny.
- The angle $-\theta$ goes from $+90^\circ$ through $0^\circ$ to $-90^\circ$: it **decreases**, so it turns **clockwise**.

So the tiny half-circle around the pole becomes a **huge half-circle**, of infinite radius, swept **clockwise through the positive real axis**, joining the end of the mirror branch ($\omega = 0^-$) to the start of the polar plot ($\omega = 0^+$). For a type-2 $GH$ the angle turns twice as fast: a full $360^\circ$ huge circle.

![The tiny detour around the pole at 0 maps to a huge clockwise half-circle in the GH plane](fig:ct5-indent-arc)

```remember
- **Open-loop stable** ($P = 0$): the closed loop is stable iff the plot does **not** encircle −1. In practice: the polar plot must cross the negative real axis **to the right of −1**.
- If $|G(s)H(s)| < 1$ everywhere, the plot can never reach −1, so $N = 0$ and $Z = P$: stable iff **all open-loop poles are in the LHP**.
- The infinite semicircle maps to $\lim_{s\to\infty}GH$: the origin for strictly proper $GH$, a constant (ratio of leading coefficients) for proper $GH$.
- Poles of $GH$ on the $j\omega$ axis are avoided by small semicircles; each pole at the origin gives a large clockwise arc of $180^\circ$ in the plot.
```

## Worked examples with the whole plot

### A type-1 system at two gains

Take $GH = \dfrac{K}{s(s + 1)(s + 2)}$. All open-loop poles are at 0, −1, −2: none in the RHP (the one at 0 is stepped around), so $P = 0$. From the example above the polar plot crosses the negative real axis at $-K/6$.

Put the three parts together: the polar plot comes in from far below (type 1), crosses at $-K/6$ and curls into the origin from above (it ends along $-270^\circ$); the mirror image goes the other way above; the big clockwise arc on the right joins them at infinity; the huge semicircle of the contour maps to the origin.

![The full Nyquist plot for K = 3 (−1 not enclosed) and K = 12 (−1 enclosed twice)](fig:ct5-nyquist-full)

```example Nyquist count for K/(s(s + 1)(s + 2))
:::given
$GH = \dfrac{K}{s(s + 1)(s + 2)}$, with $K = 3$ and with $K = 12$.
:::find
$N$, $Z$ and stability in each case.
:::idea Look whether the curve goes round −1.
:::step Open-loop poles 0, −1, −2 (the one at 0 is stepped around)
$P = 0$
:::step $K = 3$: crossing at $-3/6$
$-0.5$, to the right of −1
:::step −1 lies outside every loop of the plot
$N = 0$, so $Z = 0 + 0 = 0$
:::step $K = 12$: crossing at $-12/6$
$-2$, to the left of −1
:::step Ray from −1 to the left: the polar branch and its mirror both cross it at −2, both going clockwise round −1
$N = 2$
:::step $Z = N + P$
$2 + 0 = 2$
:::answer
**$K = 3$: stable. $K = 12$: unstable, with 2 closed-loop poles in the RHP.** Check with Routh: $s^3 + 3s^2 + 2s + K$ is stable only if $3\times2 > K$, that is $K < 6$ ✓; and the crossing reaches −1 exactly at $K = 6$ ✓.
:::more **A fence post at −1:** has the rope been thrown around it?

**Wrong turns**
- N = 1: only one branch counted: the mirror (negative ω) counts too.
- K = 12: "crosses at −2, |−2| > 1, stable".
- P = 1 because of the pole at 0: stepped round to the right: not counted ✓.

**Z = 2:** poles always enter as a pair here: at K = 6 they cross at ±j√2 ✓.

**At K = 12:** roots −3.43 and 0.22 ± j1.86.

**GM at K = 3:** 2; at K = 12: 0.5.

**Why this method, when Routh is quicker?** It works with measured curves and with delays, and shows **how far** one is from the danger ✓.

**Ray trick:** draw a line from −1 to the left: count crossings: clockwise plus, anticlockwise minus ✓ no need to imagine turning.
:::remember **Z = N + P, N clockwise. Z = 0 → stable.**
```

### An open-loop unstable system

Take $G(s) = \dfrac{K}{s - 1}$ with unity feedback. Now the open loop has a pole at $+1$: $P = 1$. For the closed loop to be stable we need $Z = 0$, so $N = -1$: the plot must go round −1 **anticlockwise** once.

Work out the plot: $G(j\omega) = \dfrac{K}{j\omega - 1} = \dfrac{K(-1 - j\omega)}{1 + \omega^2}$.
- $\omega = 0$: $G = -K$.
- $\omega$ from 0 to $+\infty$: the imaginary part is negative, so the curve runs below the axis from $-K$ to the origin.
- The mirror branch ($\omega < 0$) runs above the axis from the origin back to $-K$, and the big arc maps to the origin.

So the whole plot is a circle through $-K$ and the origin (centre $-K/2$). Following $\omega$ from $-\infty$ to $+\infty$: origin → over the top → $-K$ → under the bottom → origin. That is **anticlockwise**.

![Nyquist plot of K/(s − 1): a circle through −K and 0, travelled anticlockwise](fig:ct5-nyquist-rhp)

```example Open-loop pole in the RHP
:::given
$G(s) = \dfrac{K}{s - 1}$, unity feedback, $K = 2$ and $K = 0.5$.
:::find
Closed-loop stability from the Nyquist plot, checked directly.
:::idea With an unstable plant the curve **must** go round −1, against the clock.
:::step Open-loop pole at $+1$
$P = 1$
:::step $K = 2$: circle from −2 to 0, −1 inside, anticlockwise
$N = -1$
:::step $Z = N + P$
$-1 + 1 = 0$, stable
:::step $K = 0.5$: circle from −0.5 to 0, −1 outside
$N = 0$, $Z = 0 + 1 = 1$, unstable
:::step Direct check: $1 + G = 0$ gives $s - 1 + K = 0$
closed-loop pole at $s = 1 - K$
:::answer
**$K = 2$: stable (pole at $-1$). $K = 0.5$: unstable (pole at $+0.5$).** Here feedback makes an unstable plant stable, and the anticlockwise turn is exactly what shows it.
:::more **A stick balanced on a finger:** without a hand it falls; with a strong hand it stands.

**Wrong turns**
- "Gain small = stable": here the other way round.
- N = +1.
- P = 0.

**The circle:** G(jω) = K/(jω − 1) = −K(1 + jω)/(1 + ω²): from −K at ω = 0 to 0 ✓ circle with centre −K/2.

**Limit:** K = 1.

**GM here is below 1:** 1/2 for K = 2: "lower gain margin": the gain may fall to half: so the usual rule "GM > 1 = stable" is valid only for open-loop stable plants ✓ MSQ.

**Real examples:** magnetic bearing, inverted pendulum, fighter plane, bicycle at low speed.

**With a delay of 0.5 s:** too slow: stick shorter → falls quicker → impossible to balance a pencil ✓ try it.

**Z = N + P** with N clockwise positive: some books take Z = P − N: read the sign.
:::remember **P = 1 needs N = −1.**
```

```example Counting RHP closed-loop poles
:::given
$G(s) = \dfrac{K}{(s + a)(s - b)(s + c)}$ (all constants positive). The plot of $1 + G$ encircles the origin once clockwise.
:::find
RHP poles of the closed loop.
:::idea 1 + G around zero is the same as G around −1.
:::step Open-loop RHP poles (from $s - b$)
$P = 1$
:::step Clockwise encirclements of the origin by $1 + G$ (same as of −1 by $G$)
$N = 1$
:::step $Z = N + P$
$1 + 1 = 2$
:::answer
**2 closed-loop poles in the RHP** — unstable.
:::more **Two ways to count the same turns:** walk around −1 or shift the map by 1 and walk around the origin.

**Wrong turns**
- 0: N taken as −1.
- 1.
- 3.

**Reading words:** "1 + G round the origin" is the same as "G round −1" ✓ the wording changes from paper to paper.

**Meaning of 2:** not only was the unstable plant not saved, one more pole went over.

**For stability** one anticlockwise turn would be needed: N = −1.

**When K = 0:** Z = P = 1: no turn ✓.

**Zeros of 1 + G = closed-loop poles; poles of 1 + G = open-loop poles** ✓ the heart of the theorem: number of turns = zeros − poles inside.

**Check by the principle of the argument** in complex variables: (1/2πj)∮f′/f = Z − P ✓ same theorem.

**Time:** 15 seconds.
:::remember **Just add P.**
```

```watchout
- Count encirclements of **−1** for $GH$ (or of the origin for $1 + GH$) — not of the origin for $GH$.
- Always check $P$: forgetting an open-loop RHP pole gives the wrong answer.
- Clockwise is **positive** in $N$. With $P > 0$ the plot must go round −1 **anticlockwise**; "not encircling −1" is then unstable.
- Poles **on** the $j\omega$ axis (at the origin) are not counted in $P$: the small detour puts them outside.
```

## How the exam asks it

```remember
- $Z = N + P$: closed-loop RHP poles = clockwise encirclements of −1 + open-loop RHP poles.
- It comes from the argument principle: a zero inside the contour turns the arrow once clockwise, a pole once anticlockwise; $1 + GH$ is $GH$ moved right by 1, so count around −1.
- Open loop stable ($P = 0$): closed loop stable if −1 is not encircled.
- Crossing of the negative real axis: set the imaginary part to 0 (or phase to $-180^\circ$). Crossing at $-a$ on the real axis: $GM = 1/a$.
- Type 1 starts from far away along −90°; type 2 along −180°; end at the origin along $-90^\circ(n - m)$.
- Mirror image for $\omega < 0$; huge arc of $s$ → origin (strictly proper); pole at origin → huge clockwise arc of $180^\circ$ per pole.
```

**Typical GATE-style question:** The polar plot of an open-loop stable $G(s)H(s)$ crosses the negative real axis at −0.25. The gain margin is (A) 0.25 (B) 4 (C) −12 dB (D) cannot say. Answer: (B), $1/0.25 = 4$, that is 12 dB.
