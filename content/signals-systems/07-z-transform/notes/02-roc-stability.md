## The story of this lesson

In lesson 1 we found something surprising: $a^n u[n]$ (running forward in time) and $-a^n u[-n-1]$ (running backward) have the **same** formula, $X(z) = \dfrac{z}{z - a}$. Only the **region of convergence** (ROC) told them apart.

So the ROC is not a footnote. It is the name tag of the signal. In this lesson we find out **why** the ROC always has a simple shape (a disc, the outside of a circle, or a ring), and why it never contains a pole. Then we use it to read two big facts about a system at a glance: is it **causal** (does it never react before the input arrives?) and is it **stable** (does every bounded input give a bounded output?). We end with the link between the s-plane and the z-plane.

```definition
**ROC (region of convergence):** the set of $z$ for which the sum $\sum x[n]z^{-n}$ converges. The same $X(z)$ can belong to different signals; the ROC tells which one.
```

## Why the ROC is made of whole circles

Write $z = re^{j\omega}$ (lesson 1: $r$ is the distance from the centre, $\omega$ the angle). The size of each term of the sum is

$$|x[n]\,z^{-n}| = |x[n]|\cdot r^{-n}\cdot|e^{-j\omega n}| = |x[n]|\,r^{-n}$$

because $|e^{-j\omega n}| = 1$. **The angle has dropped out.** Whether the sum settles depends only on $r = |z|$, not on which direction you look. So if the sum converges at one point of a circle, it converges at every point of that circle.

That is why the ROC is always built from whole circles centred at the origin: a disc, the outside of a circle, or a ring (an **annulus**, like a flat washer or a CD).

## Deriving every ROC rule from the geometric sum

Split any signal at $n = 0$ into a **right part** (samples at $n \ge 0$) and a **left part** (samples at $n < 0$). Each part has its own simple rule.

### Right-sided signals: the ROC is outside a circle

For $n > 0$ the weight $r^{-n} = 1/r^n$ gets **smaller when $r$ gets bigger**. So suppose the sum of $|x[n]|r^{-n}$ settles for some radius $r_0$. Take any bigger radius $r > r_0$: every term is now even smaller, so the sum settles too. Once inside the ROC, you can go **outwards as far as you like**. The ROC is the outside of a circle.

Where is the edge? Take a right-sided signal made of exponentials, like $x[n] = (0.5)^n u[n] + (0.8)^n u[n]$. From lesson 1, the first term needs $|z| > 0.5$ and the second needs $|z| > 0.8$. Both must settle at the same $z$, so we need $|z| > 0.8$: the **larger** pole decides. It is like a convoy of trucks that can move only as fast as its slowest truck: the strictest condition wins.

So a right-sided signal has its ROC **outside the outermost pole**.

### Left-sided signals: the ROC is inside a circle

For $n < 0$, put $m = -n$ (so $m = 1, 2, 3, \dots$). The weight becomes $r^{-n} = r^{m}$, which gets **smaller when $r$ gets smaller**. Exactly the mirror image: once the sum settles at some radius, it settles at every smaller radius. The ROC is the inside of a circle (a disc).

Each term $-b^n u[-n-1]$ needs $|z| < |b|$ (lesson 1, Pair 4). All of them must hold together, so the **smallest** pole decides. A left-sided signal has its ROC **inside the innermost pole**.

### Two-sided signals: a ring, or nothing

A signal that runs to $+\infty$ **and** to $-\infty$ has both parts. The right part needs $|z| > r_1$ (outside its outermost pole); the left part needs $|z| < r_2$ (inside its innermost pole). Both together:

$$r_1 < |z| < r_2$$

a ring. If $r_1 \ge r_2$ the two regions do not meet, and the signal has **no z-transform at all**.

### Finite-length signals: the whole plane (almost)

If $x[n]$ has only a few non-zero samples, the sum has only a few terms. A sum of a few finite numbers is always finite. It can fail only where one single term blows up:
- a sample at $n > 0$ brings $z^{-n} = 1/z^n$, which blows up at $z = 0$;
- a sample at $n < 0$ brings $z^{|n|}$, which blows up at $z = \infty$.

So the ROC is the **whole plane**, except perhaps $z = 0$ and/or $z = \infty$. Only $\delta[n]$ (a single sample at $n = 0$) gets the whole plane with no exceptions.

The same idea holds for the Laplace transform of a continuous signal. A signal that is non-zero (and bounded) only over a finite stretch of time, like $e^{t^2}$ switched on only for $1 < t < 10$, has a Laplace integral over a finite stretch, which is always finite: its ROC is the **entire s-plane**, however fast the signal grows inside that stretch.

### The ROC never contains a pole

At a pole, $X(z)$ is infinite (the bottom of the fraction is zero). A sum that settles gives a finite number. So a pole can never be inside the ROC. This is why the edges of the ROC are always circles **through poles**, and the possible ROCs of a given $X(z)$ are the regions **between neighbouring pole circles**.

![The four ROC shapes: right-sided → outside a circle; left-sided → inside a circle; two-sided → a ring; finite length → the whole plane](fig:ss7-roc-rules)

![Region of convergence for a right-sided and a left-sided sequence](fig:ss7-roc)

```remember
**Rules:**
- The ROC is a ring (annulus) centred at the origin; it **never contains a pole**.
- **Right-sided** (causal) signal → ROC **outside** the outermost pole: $|z| > r_{max}$.
- **Left-sided** (anti-causal) → ROC **inside** the innermost pole: $|z| < r_{min}$.
- **Two-sided** → a ring between two poles (or no ROC at all if the parts do not overlap).
- **Finite-length** → whole $z$-plane (except perhaps $z = 0$ and/or $\infty$).
- The **DTFT exists** iff the ROC contains the **unit circle** $|z| = 1$.
```

```example Two-sided exponential
:::given $\given{x[n] = 0.9^{|n|}}$ (it falls away on both sides of $n = 0$)
:::find $\find{\text{ROC}}$
:::idea The right half needs outside, the left half inside.
:::step Right part, $n \ge 0$: $|n| = n$
$0.9^n u[n]$
:::step It is $a^n u[n]$ with $a = 0.9$: ROC outside the pole
$|z| > 0.9$
:::step Left part, $n < 0$: $|n| = -n$, so the samples are $0.9^{-n}$
$0.9^{-n} = (1/0.9)^n$ for $n \le -1$
:::step That is $(1/0.9)^n u[-n-1]$: left-sided, pole at $1/0.9$; ROC inside it
$|z| < 1/0.9 = 1.11$
:::step Both parts must settle: the overlap
$0.9 < |z| < 1.11$
:::answer $\ans{0.9 < |z| < 1/0.9}$: a ring containing the unit circle, so the DTFT exists. Sense check: $0.9^{|n|}$ dies away on both sides, so of course its DTFT exists ✓.
:::more **A tent with one pole in the middle:** it falls to both sides.

**Wrong turns**
- |z| > 0.9.
- 0.9 < |z| < 1: upper edge 1/0.9 ✓.
- Left part with pole at 0.9.

**Transform:** z/(z − 0.9) − z/(z − 1/0.9) ✓; at z = 1: 10 + 9 = 19 = (1 + a)/(1 − a) ✓ sum of all samples.

**For a^|n| with |a| ≥ 1:** no ring: no transform ✓.

**The narrower the tent (small a), the wider the ring** ✓: a = 0.1: from 0.1 to 10.

**DTFT:** (1 − a²)/(1 − 2a cos ω + a²): real, since even ✓.

**Symmetry:** poles p and 1/p: autocorrelation always has this form ✓: noise analysis.

**As a filter** it needs the future: usable for stored data (pictures), without phase shift.

**Continuous:** e^(−a|t|): strip −a < σ < a ✓.
:::remember **Two-sided → ring.** Here 0.9 to 1/0.9.
```

```example A sum of two signals
:::given $\given{x[n] = (0.5)^{|n|} + (0.8)^n u[n]}$
:::find $\find{\text{ROC}}$
:::idea Every part must be happy.
:::step $(0.5)^{|n|}$: right part needs $|z| > 0.5$; left part $(1/0.5)^n = 2^n$ for $n \le -1$ needs
$|z| < 2$
:::step So the first term alone has
$0.5 < |z| < 2$
:::step $(0.8)^n u[n]$ is right-sided
$|z| > 0.8$
:::step Overlap of $0.5 < |z| < 2$ and $|z| > 0.8$
$0.8 < |z| < 2$
:::answer $\ans{0.8 < |z| < 2}$. The larger right-sided pole (0.8) sets the inner edge. Trap: forgetting the second term and answering $0.5 < |z| < 2$.
:::more **A meeting date for three people:** only days when all are free.

**Wrong turns**
- |z| > 0.5.
- 0.5 < |z| < 0.8.
- Forgetting the inner part of |n|.

**If the second were (0.8)ⁿu[−n − 1]:** |z| < 0.8: ring 0.5 to 0.8: no unit circle: no DTFT ✓.

**If (3)ⁿu[n]:** |z| > 3 against < 2: nothing: no transform ✓.

**Rule:** inner edge = largest right-sided pole; outer edge = smallest left-sided pole ✓.

**Quick reading:** "u[n]" → outside; "u[−n − 1]" → inside; |n| → both.

**Typical exam form:** (1/3)^|n| − (1/2)ⁿu[n]: ½ < |z| < 3 ✓.

**Finite pieces** (δ, short lists) never narrow it, but for 0 and ∞.

**Subtraction** the same as addition; only cancelling could widen.
:::remember **Overlap of all regions.**
```

```example A signal with no z-transform
:::given $\given{x[n] = 1}$ for every $n$ (a constant that has always been there)
:::find whether $X(z)$ exists
:::idea One needs more than 1, the other less than 1: no place left.
:::step Split: $x = u[n] + u[-n-1]$; right part $u[n]$ needs
$|z| > 1$
:::step Left part $u[-n-1]$ is $1^n$ for $n \le -1$, pole at 1; it needs
$|z| < 1$
:::step Overlap of $|z| > 1$ and $|z| < 1$
empty
:::answer $\ans{\text{No z-transform}}$: no $z$ makes both halves settle. Two-sided signals need a real gap between the poles of the two sides.
:::more **One wants to go north, the other south:** no common road.

**Wrong turns**
- z/(z − 1) + z/(1 − z) = 0: "the transform is zero" ✓: a famous nonsense: the formulas belong to different regions.
- ROC |z| = 1: at no point do the sums converge.

**DTFT exists** in the sense of an impulse: 2πδ(ω) ✓: so "no z-transform" does not mean "no Fourier description".

**Same for** cos ω₀n for all n, and aⁿ for all n.

**How do engineers treat such signals?** Switch on at n = 0: u[n]: or use Fourier.

**Continuous:** 1 for all t: no Laplace transform, but 2πδ(ω) ✓.

**Practical sense:** an endless input has no beginning: steady state answer: H(1) · 1 ✓: this one can always calculate.

**MCQ:** "Which signal has no z-transform? aⁿ, a^|n| (a < 1), aⁿu[n]": the first.
:::remember **No overlap → no transform.**
```

## Same $X(z)$, three ROCs, three signals

Now we can finish the inverse z-transform properly. Each pole of $X(z)$ gives one term. Look at where the ROC lies **compared with that pole**:
- ROC **outside** the pole → that term is right-sided: $\dfrac{Az}{z - a} \to A\,a^n u[n]$.
- ROC **inside** the pole → that term is left-sided: $\dfrac{Az}{z - a} \to -A\,a^n u[-n-1]$.

```example One formula, three signals
:::given $\given{X(z) = \dfrac{z}{(z-1)(z-0.5)} = \dfrac{2z}{z - 1} - \dfrac{2z}{z - 0.5}}$ (split in lesson 1)
:::find $\find{x[n]}$ for each possible ROC
:::idea The formula alone does not tell the signal. Draw the pole circles; each region is another one.
:::step Pole radii 0.5 and 1 give three regions
$|z| > 1$, $\ 0.5 < |z| < 1$, $\ |z| < 0.5$
:::step $|z| > 1$: outside both poles, both terms right-sided
$x[n] = 2u[n] - 2(0.5)^n u[n]$
:::step $0.5 < |z| < 1$: outside the pole 0.5 (right-sided), inside the pole 1 (left-sided)
$x[n] = -2u[-n-1] - 2(0.5)^n u[n]$
:::step $|z| < 0.5$: inside both poles, both terms left-sided
$x[n] = -2u[-n-1] + 2(0.5)^n u[-n-1]$
:::answer $\ans{\text{three different signals}}$: causal, two-sided and anti-causal. None of them has a DTFT: a pole sits **on** the unit circle (at $z = 1$), so no ROC can contain the whole circle.
:::more **One recipe, three cakes:** the oven setting (ROC) decides.

**Wrong turns**
- Only the causal one named.
- Sign of the left-sided: −aⁿu[−n − 1] for +z/(z − a) ✓.
- The third signal with both signs forgotten.

**The third in full:** |z| < 0.5: −2u[−n − 1] + 2(0.5)ⁿu[−n − 1] ✓: at n = −1: −2 + 4 = 2; check by dividing in rising powers: z/(0.5 − 1.5z + z²) = 2z + 6z²: x[−1] = 2, x[−2] = 6: −2 + 8 = 6 ✓.

**Which is stable?** None: pole on the circle: |z| = 1 is an edge ✓.

**Number of regions** = number of different pole radii + 1 ✓: complex pair counts once.

**"Causal" said in the text** → outermost.

**Marks are lost** less by calculation than by not reading the region.
:::remember **Outside a pole → right-sided. Inside → left-sided.**
```

## When does the DTFT exist?

On the unit circle, $r = 1$, so the sum of sizes is $\sum |x[n]|\cdot 1^{-n} = \sum|x[n]|$. The DTFT exists when this is finite (the signal is **absolutely summable**). That is the same as saying: **the unit circle lies inside the ROC**.

![Poles at 0.2, 2/3 and 3 give four possible ROCs; only the ring 2/3 < |z| < 3 contains the unit circle](fig:ss7-four-rocs)

```example Which ROC gives a DTFT?
:::given $\given{X(z) = \dfrac{4z}{(z - \frac15)(z - \frac23)(z - 3)}}$
:::find $\find{\text{the ROC for which the DTFT converges}}$
:::idea The unit circle must lie in the region.
:::step Pole radii
$0.2$, $0.667$, $3$
:::step Possible ROCs lie between neighbouring pole circles
$|z| < 0.2$, $\ 0.2 < |z| < 0.667$, $\ 0.667 < |z| < 3$, $\ |z| > 3$
:::step Which one contains $|z| = 1$? Only the one whose edges are on both sides of 1
$\tfrac23 < |z| < 3$
:::answer $\ans{\tfrac23 < |z| < 3}$ (a two-sided signal). Trap: $|z| > 3$ (the causal choice) lies wholly outside the unit circle.
:::more **The unit circle is the town of Fourier:** which region includes it?

**Wrong turns**
- |z| > ⅔: 3 lies inside it ✓.
- |z| < 3.
- 0.2 < |z| < 0.667.

**Rule:** go from radius 1 inward to the first pole, outward to the first pole ✓: ten seconds.

**Signal:** poles 0.2 and 0.667 right-sided, 3 left-sided: dies on both sides.

**Always exactly one stable region,** unless a pole lies on the circle ✓: statement question.

**If the zero cancels a pole,** it does not count any more.

**Value at ω = 0:** 4/(0.8 · 0.333 · (−2)) = −7.5 ✓.

**As a system:** stable but not causal; causal → unstable: choose! (next example).

**Continuous twin:** poles −3, −1, +2: strip −1 < σ < 2 ✓.
:::remember **DTFT ⇔ |z| = 1 inside the ROC.**
```

## Causality and stability from the ROC

Now apply all this to a system, through its impulse response $h[n]$ and system function $H(z)$.

**Causal** means $h[n] = 0$ for $n < 0$: the system never answers before it is hit. Then $h[n]$ is right-sided, so **the ROC is outside the outermost pole** (and it includes $z = \infty$). Quick test: if the top of $H(z)$ has a higher power of $z$ than the bottom, $H(z)$ blows up as $z \to \infty$, so the system cannot be causal.

**Stable** (BIBO) means $\sum|h[n]| < \infty$ (chapter 2). We just saw that this is exactly the condition for the sum to converge on the unit circle. So **the ROC contains the unit circle**.

Put the two together. The ROC must start at the outermost pole and still contain the circle $|z| = 1$. That is possible only if the outermost pole is **inside** the unit circle. So:

**Causal and stable ⟺ all poles inside the unit circle.**

The physical meaning is simple. A pole at $z = p$ puts a term $p^n$ into $h[n]$. If $|p| < 1$ the term fades away, like an echo in a hall. If $|p| > 1$ it grows, like the howl when a microphone is held near its own speaker. If $|p| = 1$ (a pole on the circle) it neither grows nor dies, like a cosine that rings forever; such a system is **not** BIBO stable (an input at that very frequency builds up without limit), and is called marginally stable.

![Three cases: a causal system with its pole inside the unit circle is stable (h[n] dies away); causal with the pole outside is unstable (h[n] grows); anti-causal with the pole outside is stable (h[n] dies going left)](fig:ss7-causal-stable)

An **anti-causal** system works the mirror way: its ROC is inside the innermost pole, and for the ROC to reach out to the unit circle, all poles must be **outside** the unit circle.

```remember
| System | ROC must be |
|---|---|
| Causal | outside the outermost pole ($\vert z\vert  > r$) |
| Stable | includes the unit circle |
| **Causal and stable** | all poles **inside** the unit circle |
| Anti-causal and stable | inside the innermost pole, which must be **outside** the unit circle: $\vert z\vert  < r$, $r > 1$ |
```

```example Poles at 0.5 and 2: every possible system
:::given A system function with poles at $\given{z = 0.5}$ and $\given{z = 2}$
:::find $\find{\text{each possible ROC: causal? stable?}}$
:::idea Two questions for each region: outermost? contains 1?
:::step $|z| > 2$: outside the outermost pole, so causal; does it contain $|z| = 1$?
no → causal, **unstable**
:::step $0.5 < |z| < 2$: a ring, so two-sided (not causal); does it contain $|z| = 1$?
yes → non-causal, **stable**
:::step $|z| < 0.5$: inside the innermost pole, so anti-causal; contains $|z| = 1$?
no → anti-causal, **unstable**
:::answer $\ans{\text{Only the ring } 0.5 < |z| < 2 \text{ is stable, and it is not causal.}}$ A causal system with these poles is unstable, because the pole at 2 lies outside the unit circle.
:::more **One can have the penny or the cake:** here not both, causal and stable.

**Wrong turns**
- "Unstable since a pole is outside": only for the causal choice ✓.
- Ring called causal.

**Impulse answers for H = z/((z − 0.5)(z − 2)):** causal: ⅔(2ⁿ − 0.5ⁿ)u[n]: grows; ring: −⅔[0.5ⁿu[n] + 2ⁿu[−n − 1]] ✓ dies on both sides.

**Rule for both:** all poles inside the unit circle ✓.

**What to do with a pole at 2 in reality?** Feedback: moves the pole; or record data and filter backward in time.

**The inverse of a system:** its poles are the old zeros: zeros must also lie inside: "minimum phase" ✓.

**Table in words:** outside → causal; inside → anti-causal; ring → both sided.

**GATE:** "stable LTI system with poles 0.5 and 2 → is it causal?" No, non-causal ✓ mirror question.
:::remember **Outside all → causal. With |z| = 1 → stable.**
```

```example Anti-causal and stable
:::given Choices: $\given{2 < |z| < 3}$, $\given{|z| < 3}$, $\given{|z| > 1}$, $\given{|z| < 0.5}$
:::find $\find{\text{which can be anti-causal and stable}}$
:::idea Anti-causal means the inside of a circle.
:::step Anti-causal → the inside of a circle
$|z| < 3$ or $|z| < 0.5$
:::step Stable → must contain $|z| = 1$
only $|z| < 3$
:::answer $\ans{|z| < 3}$. Trap: $|z| < 0.5$ is anti-causal but misses the unit circle, so it is unstable.
:::more **Inside a circle, but the circle must be large enough to hold the town.**

**Wrong turns**
- 2 < |z| < 3: a ring: two-sided.
- |z| > 1: causal; and the edge 1 excluded.
- |z| < 0.5.

**Signal example:** −3ⁿu[−n − 1]: −⅓, −1/9: dies to the left ✓.

**Strictly anti-causal** (0 also excluded at n = 0): then z = 0 is in the region with X(0) = 0.

**Real use:** smoothing a recorded signal: once forward, once backward: no phase shift ✓: "filtfilt".

**Fast table**

| ROC | time | stable |
|---|---|---|
| \|z\| > r | causal | r < 1 |
| \|z\| < r | anti-causal | r > 1 |
| r₁ < \|z\| < r₂ | both | r₁ < 1 < r₂ |

✓ everything about ROC in three lines.

**All poles outside + anti-causal = stable** ✓ mirror of the usual rule.
:::remember **And 1 must be in it: |z| < 3.**
```

## System function from a difference equation

A discrete system is usually given as a **difference equation**: today's output from today's input and yesterday's outputs. The simplest one:

$$y[n] + a_1\,y[n-1] = b_0\,x[n]$$

($a_1$ and $b_0$ are constants.) Rewritten as $y[n] = b_0x[n] - a_1y[n-1]$, it says: take the input, and add $-a_1$ times the previous output. The output is **fed back** through a one-sample delay.

![Block diagram of y[n] = x[n] − a₁y[n − 1]: the output goes through a z⁻¹ delay and a gain −a₁ back to the adder](fig:ss7-diff-eq-block)

Take the z-transform of both sides (starting from rest, so no initial values). By the shift rule, $y[n-1] \to z^{-1}Y(z)$:

$$Y(z) + a_1z^{-1}Y(z) = b_0X(z) \quad\Rightarrow\quad Y(z)\big(1 + a_1z^{-1}\big) = b_0X(z)$$

Divide to get the ratio, then multiply top and bottom by $z$:

```formula
$y[n] + a_1y[n-1] = b_0x[n]$ → $H(z) = \dfrac{Y(z)}{X(z)} = \dfrac{b_0}{1 + a_1z^{-1}} = \dfrac{b_0z}{z + a_1}$
Pole at $z = -a_1$: stable if $|a_1| < 1$.
In general: $y[n] + \sum_k a_ky[n-k] = \sum_k b_kx[n-k]$ gives $H(z) = \dfrac{\sum_k b_kz^{-k}}{1 + \sum_k a_kz^{-k}}$.
```

A bank account is a good picture: balance today = 1.05 × yesterday's balance + today's deposit, $y[n] = 1.05\,y[n-1] + x[n]$. Here $a_1 = -1.05$, so $H(z) = \dfrac{z}{z - 1.05}$, a pole at 1.05, outside the unit circle. A single deposit grows forever: an "unstable" system, which is good news for the saver!

```example A second-order system
:::given $\given{y[n] - 0.75y[n-1] + 0.125y[n-2] = x[n]}$, causal
:::find $\find{H(z)}$, stability, and $\find{h[n]}$
:::idea Write z⁻¹ for each delay, then factor.
:::step Transform each term ($y[n-2] \to z^{-2}Y$)
$Y(1 - 0.75z^{-1} + 0.125z^{-2}) = X$
:::step Divide, then multiply top and bottom by $z^2$
$H(z) = \dfrac{z^2}{z^2 - 0.75z + 0.125}$
:::step Factor the bottom: two numbers with product 0.125 and sum 0.75
$0.5$ and $0.25$: $H(z) = \dfrac{z^2}{(z - 0.5)(z - 0.25)}$
:::step Both poles inside the unit circle, and the system is causal
stable
:::step For $h[n]$: $\dfrac{H(z)}{z} = \dfrac{z}{(z - 0.5)(z - 0.25)}$; cover-up at $z = 0.5$
$\dfrac{0.5}{0.25} = 2$
:::step Cover-up at $z = 0.25$
$\dfrac{0.25}{-0.25} = -1$
:::step Multiply back by $z$ and read the table
$h[n] = [2(0.5)^n - (0.25)^n]u[n]$
:::answer $\ans{h[n] = [2(0.5)^n - (0.25)^n]u[n]}$, stable. Check straight from the equation with $x = \delta$: $h[0] = 1$, and $h[1] = 0.75h[0] = 0.75$. The formula gives $h[0] = 2 - 1 = 1$ ✓ and $h[1] = 1 - 0.25 = 0.75$ ✓.
:::more **A memory of two days:** today = 0.75 of yesterday − 0.125 of the day before + news.

**Wrong turns**
- Signs of the poles: −0.5, −0.25.
- H with 1 on top instead of z²: multiply top **and** bottom by z² ✓.
- h[0] = 0.

**Finish:** h[n] = [2(0.5)ⁿ − (0.25)ⁿ]u[n]: 1, 0.75, 0.4375 ✓; by recursion: 1; 0.75; 0.5625 − 0.125 = 0.4375 ✓.

**dc gain:** 1/(1 − 0.75 + 0.125) = 2.667 ✓.

**Stability without roots** (Jury): |0.125| < 1; 1 + a₁ + a₂ = 0.375 > 0; 1 − a₁ + a₂ = 1.875 > 0 ✓: triangle rule: for ugly numbers.

**In parallel:** two first order filters; in series: 0.5 and 0.25 one after the other ✓.

**With x[n] = u[n]:** ends at 2.667.

**Damping:** two real poles: no swinging; complex if a₁² < 4a₂.
:::remember **Causal and all poles inside |z| = 1 → stable.**
```

A system with **no feedback**, like $y[n] = x[n] + x[n-1]$, has $H(z) = 1 + z^{-1} = \dfrac{z + 1}{z}$. Its only pole is at $z = 0$, always inside the unit circle, so such a system (called FIR, finite impulse response) is **always stable**.

## Reading the frequency response from the pole-zero map

The frequency response is $H(z)$ on the unit circle, $H(e^{j\omega})$. Write $H(z)$ in factors:

$$H(z) = K\,\frac{(z - z_1)(z - z_2)\cdots}{(z - p_1)(z - p_2)\cdots}$$

($z_1, z_2, \dots$ are the zeros, $p_1, p_2, \dots$ the poles, $K$ a constant.) At a point $e^{j\omega}$ on the circle, each factor $(e^{j\omega} - z_1)$ is the arrow from the zero $z_1$ to that point, and its size is the **distance** between them. So

$$|H(e^{j\omega})| = |K|\times\frac{\text{product of distances from the zeros}}{\text{product of distances from the poles}}$$

Walk round the circle from $\omega = 0$ (at $z = 1$) to $\omega = \pi$ (at $z = -1$) and watch the distances. A **zero on the circle** makes a distance 0 there: that frequency is killed. A **pole close to the circle** makes a tiny distance on the bottom: that frequency is boosted.

![For H(z) = (z + 1)/z, the zero at −1 and the pole at 0: the distance from the zero is 2 at ω = 0 and 0 at ω = π, so |H| falls from 2 to 0: a low-pass filter](fig:ss7-pz-geometry)

```example A low-pass filter by geometry
:::given $\given{H(z) = \dfrac{z + 1}{z}}$ (zero at $-1$, pole at $0$)
:::find $\find{|H|}$ at $\omega = 0$ and $\omega = \pi$
:::idea Stand on the unit circle and measure to zeros and poles.
:::step $\omega = 0$ is the point $z = 1$; distance from the zero at $-1$
$|1 - (-1)| = 2$
:::step Distance from the pole at 0 (always 1 on the unit circle)
$1$
:::step $|H|$ at $\omega = 0$
$2 \div 1 = 2$
:::step $\omega = \pi$ is the point $z = -1$: it sits on the zero
distance $0$, so $|H| = 0$
:::answer $\ans{|H(e^{j0})| = 2,\ |H(e^{j\pi})| = 0}$: **low-pass**. Chapter 6 found the same, $|H| = 2|\cos(\omega/2)|$, by algebra.
:::more **Stand on the rim and look at a hole and a hill.**

**Wrong turns**
- 1 at ω = 0.
- High-pass.
- Pole at 0 forgotten: harmless: distance always 1 ✓: gives only phase.

**In between ω = π/2:** z = j: distance to −1: √2 ✓: 2 cos 45°.

**The mirrored filter (z − 1)/z:** zero at 1: high-pass.

**Design by hand:** want to kill 50 Hz at f_s = 200 Hz: ω = π/2: zeros at ±j: z² + 1 → y = x[n] + x[n − 2] ✓. Want to lift it: poles at ±0.9j: height about 1/(0.1 · 1.9) = 5.3 ✓ resonator.

**Rule:** near a zero: small, near a pole: large ✓: with it all "which picture belongs to H(z)" questions are solved without calculation.

**Continuous:** the same walk along the jω axis.

**Poles close to the circle:** sharp but slow.
:::remember **|H| = distance to zeros/distance to poles.** On a zero: 0.
```

```remember
- Zero at $z = -1$ kills $\omega = \pi$ (highest frequency) → **low-pass**.
- Zero at $z = +1$ kills $\omega = 0$ (DC) → **high-pass**.
- Zeros at $\pm1$ and poles near $\pm j$ → passes the middle → **band-pass** around $\omega = \pi/2$.
- Poles at the centre ($z = 0$) are the same distance (1) from every point of the circle, so they favour no frequency.
```

## Mapping between s and z

How is the z-plane related to the s-plane of the Laplace transform? Sample a continuous signal.

Let $T$ be the **sampling period** (seconds between samples; e.g. $T = 0.5$ s). Take a continuous exponential $x(t) = e^{s_0t}$, where $s_0 = \sigma_0 + j\Omega_0$ is a point of the s-plane ($\sigma_0$ in 1/s says how fast it grows or decays; $\Omega_0$ in rad/s is its angular frequency). Its samples are

$$x[n] = x(nT) = e^{s_0nT} = \left(e^{s_0T}\right)^n$$

That is a geometric sequence $a^n$ with $a = e^{s_0T}$. From lesson 1, its z-transform has its pole at $z = a = e^{s_0T}$. So a pole at $s_0$ in the s-plane becomes a pole at $e^{s_0T}$ in the z-plane:

$$z = e^{sT}$$

Now split $s = \sigma + j\Omega$:

$$z = e^{\sigma T}\cdot e^{j\Omega T} \quad\Rightarrow\quad |z| = e^{\sigma T}, \qquad \text{angle of } z = \Omega T$$

Read it off:
- $\sigma < 0$ (left half of the s-plane): $e^{\sigma T} < 1$, so $z$ is **inside** the unit circle. Stable continuous poles become stable discrete poles. Good: sampling does not spoil stability.
- $\sigma = 0$ (the $j\Omega$ axis): $|z| = 1$, the **unit circle**. The frequency axis maps to the frequency circle, with $\omega = \Omega T$ (the same $\omega = 2\pi f/f_s$ as in chapter 6).
- $\sigma > 0$ (right half): **outside** the circle.
- $s = 0$ maps to $z = 1$; $s \to -\infty$ maps to $z = 0$.
- A vertical line $\sigma = \text{constant}$ maps to a circle of radius $e^{\sigma T}$.

One more thing. The angle $\Omega T$ goes once round the circle as $\Omega$ goes from $-\pi/T$ to $\pi/T$. A higher frequency $\Omega + 2\pi/T$ lands on **exactly the same** $z$. So the whole s-plane is cut into horizontal strips of height $2\pi/T$, and every strip is laid on top of the same z-plane. This is aliasing (chapter 6), seen in the z-plane.

![The map z = e^(sT): the left half of the s-plane goes inside the unit circle, the jΩ axis onto the unit circle, the line σ = −1/T onto the circle of radius e^(−1); each strip of height 2π/T covers the plane once](fig:ss7-s-to-z)

```formula
$$z = e^{sT}, \qquad |z| = e^{\sigma T}, \qquad \text{angle} = \Omega T$$
- Left half s-plane → **inside** the unit circle.
- $j\Omega$ axis → the unit circle.
- Right half → outside.
```

```example Mapping two poles
:::given $\given{T = 0.25}$ s; s-plane poles at $\given{s = -2}$ and $\given{s = -4 \pm j2\pi}$
:::find $\find{\text{the z-plane poles}}$
:::idea z = e^(sT): the left half becomes the inside of the circle.
:::step First pole: $sT = -2\times0.25$
$-0.5$
:::step $z = e^{-0.5}$
$0.607$ (inside the circle, on the positive real axis)
:::step Second pair: $\sigma T = -4\times0.25$
$-1$, so $|z| = e^{-1} = 0.368$
:::step Angle: $\Omega T = 2\pi\times0.25$
$\pi/2$ (90°)
:::step A point at radius 0.368 and angle ±90°
$z = \pm j0.368$
:::answer $\ans{z = 0.607 \text{ and } z = \pm j0.368}$, all inside the unit circle, as they must be for left-half-plane poles ✓.
:::more **A map that rolls the left half of the world into a disc.**

**Wrong turns**
- z = 1 + sT = 0.5: Euler: only an approximation ✓.
- Angle 2π · 0.25 in degrees as 0.5.
- e^(+0.5).

**Landmarks**

| s | z |
|---|---|
| 0 | 1 |
| −∞ | 0 |
| jω axis | unit circle |
| ±jπ/T | −1 |

✓.

**ω and ω + 2π/T** give the same z: aliasing again ✓.

**Damping lines** become spirals; settling time (σ) circles.

**Smaller T:** all poles crowd near 1: numbers must be very exact: a problem of cheap processors ✓.

**ω_s = 25.1 rad/s; pole frequency 6.28:** a quarter ✓ → 90°.

**Zeros** do not follow this rule: hold element adds its own.

**Bilinear:** z = (1 + sT/2)/(1 − sT/2): for −2: 0.75/1.25 = 0.6 ✓ near 0.607.
:::remember **Radius e^(σT), angle ΩT.**
```

## How the exam asks it

```remember
- ROC never contains a pole; it is a disc, the outside of a circle, or a ring, centred at the origin.
- Right-sided (causal): ROC outside the outermost pole. Left-sided: inside the innermost pole. Two-sided: a ring. Finite length: the whole plane (maybe not 0 or ∞).
- ROC of a sum = overlap of the separate ROCs.
- Stable: ROC includes the unit circle $|z| = 1$. DTFT exists: the same condition.
- Causal and stable: all poles inside the unit circle. Anti-causal and stable: all poles outside.
- $y[n] + a_1y[n-1] = b_0x[n]$ → $H(z) = b_0z/(z + a_1)$.
- Zero at $-1$ → low-pass; zero at $+1$ → high-pass.
- s to z: $z = e^{sT}$; left half of the s-plane maps inside the unit circle.
```

```watchout
- "Causal" alone does not mean "stable": a causal system with a pole at $z = 2$ is unstable.
- A pole **on** the unit circle (like $z = 1$ for the step) means no ROC can contain the circle: no DTFT in the ordinary sense, and not BIBO stable.
- For $x[n] = a^{|n|}$, the left part's pole is at $1/a$, not at $a$.
- In the z-plane, $z = -1$ is the **highest** frequency ($\omega = \pi$), not DC.
```

**Typical GATE-style question:** A causal LTI system has poles at z = 0.5 and z = 2. The system is (A) stable (B) unstable (C) marginally stable (D) non-causal. Answer: (B)
