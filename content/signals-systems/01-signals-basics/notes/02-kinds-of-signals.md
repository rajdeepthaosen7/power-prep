## Sorting signals into kinds

Before we do anything with a signal we ask a few yes/no questions about it. Is it the same on both sides of $t = 0$? Does it repeat? Does it start at $t = 0$? Each answer gives a "kind" of signal, and each kind has short-cuts that save work later (in Fourier series, in convolution, and in exam MCQs).

Think of sorting a pile of letters by size, by colour and by stamp. One letter can be "large, white, foreign" at the same time. In the same way one signal can be "even, periodic and non-causal" at the same time ($\cos t$ is all three). The questions are separate, so we take them one at a time.

## Deterministic and random signals
<!-- gate: skip -->

```definition
A **deterministic** signal is known exactly at every time by a formula or a graph, such as $x(t) = 5\cos(100\pi t)$.

A **random** signal cannot be predicted exactly; we know only its averages. Examples: noise in an amplifier, the load on a feeder.

In this subject almost every signal is deterministic.
```

The load on a feeder is a good example of "random": we know it is high in the evening and low at night (its average pattern), but nobody can say what it will be at exactly 7:03:12 pm tomorrow.

## Even and odd signals

Look at the two graphs below.

![Left: cos t is even; the values at t = −2 and t = 2 are the same, so the left half is a mirror image of the right half. Right: sin t is odd; the value at −a is the negative of the value at a, and the graph passes through 0 at t = 0](fig:sg1-even-odd-shapes)

On the left, fold the paper along the vertical axis: the left half lands exactly on the right half. The value at $t = -2$ equals the value at $t = 2$. On the right, folding does not work, but **turning the paper half a circle about the origin** does: the value at $-a$ is the same size as the value at $a$, with the opposite sign.

```definition
A signal is **even** if it is the same at $-t$ as at $t$:
$$x(-t) = x(t) \quad \text{for every } t$$
Its graph is a mirror image about the vertical axis. Examples: $\cos t$, $t^2$, $|t|$, a constant.

A signal is **odd** if its value at $-t$ is the negative of its value at $t$:
$$x(-t) = -x(t) \quad \text{for every } t$$
Its graph turned through 180° about the origin is the same. Examples: $\sin t$, $t$, $t^3$.

For discrete signals the same: even if $x[-n] = x[n]$, odd if $x[-n] = -x[n]$.
```

**Small number check:** for $x(t) = t^2$: $x(3) = 9$ and $x(-3) = 9$, equal, so even. For $x(t) = t^3$: $x(2) = 8$ and $x(-2) = -8$, so odd. For $\cos t$: the cosine of an angle and of minus that angle are equal ($\cos 60° = \cos(-60°) = 0.5$), so even. For $\sin t$: $\sin(-30°) = -0.5 = -\sin 30°$, so odd.

**Why an odd signal must be zero at $t = 0$.** Put $t = 0$ into the odd rule $x(-t) = -x(t)$. Since $-0 = 0$, it says $x(0) = -x(0)$. Move one term across: $2x(0) = 0$, so $x(0) = 0$. A number that equals its own negative can only be zero. (This is the red dot at the origin in the picture.)

```watchout
- An odd signal must be **zero at $t = 0$** (because $x(0) = -x(0)$ gives $x(0) = 0$). So $\sin t + 1$ is not odd.
- Most signals are **neither** even nor odd. The unit step $u(t)$ (1 for $t > 0$, 0 for $t < 0$) is neither: $u(2) = 1$ but $u(-2) = 0$.
```

### Every signal = even part + odd part

Most signals are neither even nor odd. But here is a useful fact: **every** signal can be split into an even piece and an odd piece. Let us find these pieces, not guess them.

Suppose $x(t) = x_e(t) + x_o(t)$, where $x_e$ is even and $x_o$ is odd. Replace $t$ by $-t$ everywhere:

$$x(-t) = x_e(-t) + x_o(-t)$$

Use the two rules: $x_e(-t) = x_e(t)$ (even) and $x_o(-t) = -x_o(t)$ (odd). So we have two equations:

$$x(t) = x_e(t) + x_o(t) \qquad\qquad x(-t) = x_e(t) - x_o(t)$$

**Add them:** the $x_o$ terms cancel, leaving $x(t) + x(-t) = 2x_e(t)$.
**Subtract them:** the $x_e$ terms cancel, leaving $x(t) - x(-t) = 2x_o(t)$.

Divide each by 2 and we have both pieces:

```formula
$$x_e(t) = \frac{x(t) + x(-t)}{2} \qquad x_o(t) = \frac{x(t) - x(-t)}{2} \qquad x(t) = x_e(t) + x_o(t)$$

Same for discrete signals with $n$ in place of $t$.
```

**Plain words:** the even part is the **average** of the signal and its mirror image; the odd part is **half the difference**. **Check that they really are even and odd:** $x_e(-t) = \frac{x(-t) + x(t)}{2}$, which is the same as $x_e(t)$ ✓. And $x_o(-t) = \frac{x(-t) - x(t)}{2} = -\frac{x(t) - x(-t)}{2} = -x_o(t)$ ✓. Since we **solved** for them, the split is also the only one possible.

```example Worked example 1: even and odd parts of the unit step
Find the even and odd parts of $u(t)$, which is 1 for $t > 0$ and 0 for $t < 0$.
:::given $x(t) = u(t)$
:::find $x_e(t)$ and $x_o(t)$
:::idea Lay the mirror image next to the signal. Half the sum is even, half the difference odd.
:::step Write $x(-t)$. For $t > 0$, $-t$ is negative, so $u(-t) = 0$; for $t < 0$, $u(-t) = 1$.
$t > 0$: $x(t) = 1$, $x(-t) = 0$
$t < 0$: $x(t) = 0$, $x(-t) = 1$
:::step Even part. $\fx{x_e = (x(t) + x(-t))/2}$
$t > 0$: $(1 + 0)/2 = 1/2$
$t < 0$: $(0 + 1)/2 = 1/2$
:::step Odd part. $\fx{x_o = (x(t) - x(-t))/2}$
$t > 0$: $(1 - 0)/2 = +1/2$
$t < 0$: $(0 - 1)/2 = -1/2$
:::answer $\ans{x_e(t) = \tfrac12}$ for all $t$, and $\ans{x_o(t) = \tfrac12\,\text{sgn}(t)}$ (+½ for $t > 0$, −½ for $t < 0$).
**Check:** $x_e + x_o = \tfrac12 + \tfrac12 = 1$ for $t > 0$ and $\tfrac12 - \tfrac12 = 0$ for $t < 0$, which is $u(t)$ again.
:::more **Paper test:** draw the step on thin paper, turn the paper round the vertical axis: that is u(−t). Put both on each other: the sum is 1 everywhere: half of it: ½.

**Wrong turns**
- "The step is neither even nor odd, so it has no such parts": **every** signal has both.
- Forgetting the ½ in front.

**Why useful?** $u(t) = \frac12 + \frac12\text{sgn}(t)$: so its Fourier transform is $\pi\delta(\omega) + \dfrac{1}{j\omega}$: at once from the two parts. That is how this strange-looking result is found and remembered.

**Energy and power:** power of u: ½; of the parts: ¼ and ¼: together ½ ✓: even and odd parts share the power without a mixed term.

**At t = 0** the odd part is 0, always.
:::remember **x_e = (x(t) + x(−t))/2.**
```

![Splitting the unit step u(t) into its even part (a constant 1/2) and its odd part (1/2 sgn t)](fig:sg1-even-odd-step)

The same recipe works for a one-sided exponential. The picture shows how the mirror image fills in the empty left side.

![x(t) = exp(−t) u(t) and its mirror x(−t); the even part ½ exp(−|t|) is a two-sided tent, the odd part is +½ exp(−t) on the right and −½ exp(t) on the left](fig:sg1-even-odd-exp)

```example Even and odd parts of a one-sided exponential
Find the even and odd parts of $x(t) = \given{4}e^{-3t}u(t)$.
:::given $x(t) = 4e^{-3t}$ for $t > 0$, zero for $t < 0$
:::find $x_e(t)$, $x_o(t)$
:::idea Half of the height goes to each side; the odd part turns the left one over.
:::step Mirror image: replace $t$ by $-t$.
$x(-t) = 4e^{3t}u(-t)$: equal to $4e^{3t}$ for $t < 0$, zero for $t > 0$
:::step Even part for $t > 0$ (only $x(t)$ is there). $\fx{(x(t) + x(-t))/2}$
$(4e^{-3t} + 0)/2 = 2e^{-3t}$
:::step Even part for $t < 0$ (only the mirror is there).
$(0 + 4e^{3t})/2 = 2e^{3t}$
:::step Both pieces in one formula: for $t > 0$, $-3t = -3|t|$; for $t < 0$, $3t = -3|t|$.
$x_e(t) = 2e^{-3|t|}$
:::step Odd part: same halves, but the left one gets a minus sign. $\fx{(x(t) - x(-t))/2}$
$t > 0$: $+2e^{-3t}$; $t < 0$: $-2e^{3t}$
:::answer $\ans{x_e = 2e^{-3|t|},\ x_o = 2\,\text{sgn}(t)\,e^{-3|t|}}$
**Check at $t = 0.1$:** $x_e + x_o = 2e^{-0.3} + 2e^{-0.3} = 4e^{-0.3} = x(0.1)$ ✓. At $t = -0.1$: $2e^{-0.3} - 2e^{-0.3} = 0 = x(-0.1)$ ✓.
:::more **A picture:** the even part looks like a tent with its top at 0; the odd part like the same tent with the left half hanging down.

**Wrong turns**
- $x_e = 4e^{-3|t|}$: the half forgotten.
- $e^{-3t}$ also for negative t: it would grow there without end: that is why |t| is needed.

**With areas:** area of x: $\frac43$; of $x_e$: $2\times\frac23 = \frac43$ ✓: all the area sits in the even part; the odd part has none.

**In the frequency domain:** the even part gives the **real** part of the spectrum, the odd one the imaginary part: $\dfrac{4}{3 + j\omega}$: real part $\dfrac{12}{9 + \omega^2}$: this is the transform of $2e^{-3|t|}$ ✓.

**Jump:** x jumps by 4 at 0; the even part does not jump at all; the whole jump is in the odd part.
:::remember **e^(−a|t|).** Even + odd = the signal.
```

### Products and areas of even and odd signals

**Products.** Let $x_1$ be odd and $x_2$ be even, and look at their product at $-t$:

$$x_1(-t)\,x_2(-t) = [-x_1(t)]\,[x_2(t)] = -\,x_1(t)\,x_2(t)$$

The product changes sign when $t$ changes sign, so it is **odd**. Do the same with two odd signals: $[-x_1(t)][-x_2(t)] = +x_1(t)x_2(t)$, so the product is **even**. It works exactly like multiplying signs: even behaves like "+", odd like "−".

**Areas.** Now the area of an odd signal from $-a$ to $a$. Look at $t^3$:

![Left: the odd signal t³ from −1 to 1; the area on the right (+¼) and the area on the left (−¼) cancel. Right: the even signal t²; the two side areas are equal (⅓ each), so the total is twice one side](fig:sg1-odd-even-area)

The left half of an odd signal is the right half turned upside down. So the left area is the **same size** as the right area but **negative**, and the two cancel. For an even signal the left half is the mirror of the right half, so the two areas are **equal**, and the total is twice one side. (With symbols: put $t = -\tau$ in the left-hand integral; for an odd signal it becomes minus the right-hand one, for an even signal it becomes the right-hand one.)

```remember
**Products and integrals of even and odd signals** (like multiplying + and − numbers):
- even × even = even; odd × odd = even; even × odd = odd.
- The area of an **odd** signal over a symmetric range is zero: $\int_{-a}^{a} x_o(t)\,dt = 0$.
- The area of an **even** signal over a symmetric range is twice the area of one side: $\int_{-a}^{a} x_e(t)\,dt = 2\int_{0}^{a} x_e(t)\,dt$.

**Example:** $\int_{-1}^{1} t^3\,dt = 0$ without working, because $t^3$ is odd.
```

```example An integral done by spotting odd and even
Find $\displaystyle\int_{-3}^{3} (t^5 + 2t\cos t + 6)\,dt$.
:::given range $-3$ to $3$ (symmetric)
:::find the integral
:::idea An odd curve has as much area below as above.
:::step $t^5$: odd power, so odd. Area 0.
$0$
:::step $2t\cos t$: $t$ is odd, $\cos t$ is even; odd × even = odd. Area 0.
$0$
:::step $6$: a constant is even; area = height × width.
$6 \times (3 - (-3)) = 6 \times 6 = 36$
:::answer $\ans{36}$
No integration was needed for the first two terms. Sense check: only the flat part 6 can leave any net area ✓.
:::more **Like minus and minus of school:**

| × | even | odd |
|---|---|---|
| even | even | **odd** |
| odd | **odd** | even |

(even = +, odd = −.)

**Wrong turns**
- Limits not symmetric: from 0 to 3 nothing vanishes.
- $t\sin t$: odd × odd = **even**: does not vanish!
- Integrating t cos t by parts: right, but five lines for nothing.

**For even functions:** twice the half: $\int_{-3}^{3}t^2dt = 2\int_0^3t^2dt = 18$.

**Where you save most time:** Fourier series: an even signal has no sine terms, an odd one no cosines and no average. One look at the picture, and half of all coefficients are zero.

**GATE** likes integrals that look terrible and are zero for this reason.
:::remember **∫ of odd over −a to a = 0. Odd × even = odd.**
```

## Periodic signals

A clock's second hand comes back to the same place every 60 s. The mains voltage comes back to the same value every 20 ms. Such a signal is **periodic**: shift it by one period and you cannot tell the difference.

```definition
A CT signal is **periodic** if it repeats itself after a fixed time $T$:
$$x(t + T) = x(t) \quad \text{for every } t$$
The **smallest** such positive $T$ is the **fundamental period** $T_0$ (in seconds).

**Fundamental frequency:** $f_0 = 1/T_0$ (hertz) or $\omega_0 = 2\pi/T_0$ (radian per second).

A signal that never repeats is **aperiodic** (non-periodic). Example: $e^{-t}u(t)$.
```

Why "smallest"? If a signal repeats after 20 ms, it also repeats after 40 ms, 60 ms, and so on. All of these are periods; the **fundamental** one is the smallest.

**Where $T_0 = 2\pi/\omega$ comes from.** The cosine repeats when its angle grows by one full turn, $2\pi$ radians. The angle of $\cos(\omega t + \phi)$ is $\omega t + \phi$. After a time $T$ it is $\omega(t + T) + \phi = \omega t + \phi + \omega T$. For one full turn we need $\omega T = 2\pi$, so $T = 2\pi/\omega$. The phase $\phi$ only moves the starting point; it never changes the period. The complex exponential $e^{j\omega t} = \cos\omega t + j\sin\omega t$ has a cosine and a sine with the same angle, so both repeat together after $2\pi/\omega$.

**Where the "half periods" come from.**
- $\cos^2(\omega t)$: from $\cos 2\theta = 2\cos^2\theta - 1$ we get $\cos^2\theta = \tfrac12 + \tfrac12\cos 2\theta$. So $\cos^2(\omega t)$ is a constant plus a cosine at **double** frequency $2\omega$, whose period is $2\pi/2\omega = \pi/\omega$.
- $|\sin(\omega t)|$: half a cycle later the sine has the same size with the opposite sign ($\sin(\theta + \pi) = -\sin\theta$). Taking the size $|\ |$ removes the sign, so the shape already repeats after half a cycle, $\pi/\omega$.

```formula
**Periods to remember**
- $\cos(\omega t)$, $\sin(\omega t)$, $\cos(\omega t + \phi)$: $\fx{T_0 = 2\pi/\omega}$.
- The complex exponential $e^{j\omega_0 t} = \cos\omega_0 t + j\sin\omega_0 t$: $T_0 = 2\pi/\omega_0$ (both parts repeat together).
- $\cos^2(\omega t) = \tfrac12 + \tfrac12\cos(2\omega t)$: period $\pi/\omega$ (half of $2\pi/\omega$).
- $|\sin(\omega t)|$ (full-wave rectified): period $\pi/\omega$.
- A constant is periodic with every $T$; it has no fundamental period.
```

**Small number check:** $\cos(100\pi t)$ has $\omega = 100\pi$, so $T_0 = 2\pi/100\pi = 0.02$ s, that is 50 Hz. And $5\cos(300\pi t + 45°)$ has $T_0 = 2\pi/300\pi = 1/150$ s $\approx 6.67$ ms; the 5 and the 45° play no part.

### Sum of two periodic signals

If $x_1$ has period $T_1$ and $x_2$ has period $T_2$, when does $x_1 + x_2$ repeat? Only when **both** have finished a whole number of their own cycles at the same moment; otherwise one of them is at a different point and the sum looks different. Think of two runners on a track, one taking 3 minutes a lap and the other 2 minutes. They are together at the start line again only after 6 minutes (2 laps and 3 laps).

![cos 2t (period π), cos 3t (period 2π/3) and their sum. The sum repeats only at 2π, when cos 2t has done 2 cycles and cos 3t has done 3](fig:sg1-period-sum)

So we need whole numbers $m$ and $k$ with

$$T_0 = mT_1 = kT_2 \quad\Rightarrow\quad \frac{T_1}{T_2} = \frac{k}{m}$$

The ratio of the periods must be a ratio of two whole numbers, a **rational** number. The smallest such $T_0$ is the smallest time that is a whole multiple of both periods: the **least common multiple** (LCM).

**The same idea with frequencies.** In the time $T_0$ each cosine $\cos(\omega_k t)$ must turn a whole number of full turns: $\omega_k T_0 = 2\pi \times (\text{whole number})$. Write $\omega_0 = 2\pi/T_0$; then $\omega_k = (\text{whole number}) \times \omega_0$. So every frequency in the sum must be a whole multiple of $\omega_0$: $\omega_0$ is a common factor of all of them. The **largest** such common factor (the HCF) gives the **smallest** $T_0$.

```remember
- $x_1 + x_2$ is periodic **only if** $T_1/T_2$ is a **rational number** (a ratio of two whole numbers, such as 3/2).
- Then $T_0$ = the **LCM** (least common multiple) of $T_1$ and $T_2$.
- The same holds for $\omega$'s: periodic only if $\omega_1/\omega_2$ is rational; then $\omega_0$ = the **HCF** (highest common factor) of $\omega_1$ and $\omega_2$, and $T_0 = 2\pi/\omega_0$.
```

```example Worked example 2: period of a sum of cosines
Is $x(t) = \cos 2t + \cos 3t + \cos 5t$ periodic? If so, find its fundamental period.
:::given $\omega_1 = 2$, $\omega_2 = 3$, $\omega_3 = 5$ rad/s
:::find whether periodic, and $T_0$
:::idea When do all three stand again at the start? At the greatest common step.
:::step Check the ratios.
$\omega_1/\omega_2 = 2/3$, rational
$\omega_1/\omega_3 = 2/5$, rational
So the sum is periodic.
:::step HCF of 2, 3 and 5. $\fx{\omega_0 = \text{HCF}}$
the only whole number that divides 2, 3 and 5 is 1
$\omega_0 = 1$ rad/s
:::step Fundamental period. $\fx{T_0 = 2\pi/\omega_0}$
$T_0 = 2\pi/1 = 2\pi$ s
:::answer $\ans{\text{periodic},\ T_0 = 2\pi\ \text{s}}$
**Check with periods:** $T_1 = \pi$, $T_2 = 2\pi/3$, $T_3 = 2\pi/5$. In $2\pi$ seconds they complete 2, 3 and 5 whole cycles. ✓
:::more **Three runners** on a track do 2, 3 and 5 rounds in the same time. When are all at the start together? After just this time.

**Wrong turns**
- Adding: ω = 10.
- LCM of the ω (30): T = 2π/30: a time in which the slowest has hardly moved.
- Taking the period of the slowest (π): then cos 3t has done 1.5 turns ✗.

**With fractions:** HCF of $\frac23$ and $\frac45$: (HCF of tops)/(LCM of bottoms) = $\frac{2}{15}$.

**With a constant added:** no change of the period.

**Remember that ω₀ itself need not appear:** there is no cos 1t in this signal, and still 1 is the fundamental frequency: "missing fundamental": our ear even hears it! In small loudspeakers one uses this trick for bass.
:::remember **ω₀ = HCF, T = 2π/ω₀.**
```

```example A sine plus a cosine, by the LCM of periods
Find the fundamental period of $x(t) = \sin 6t + \cos 9t$.
:::given $\omega_1 = 6$, $\omega_2 = 9$ rad/s
:::find $T_0$
:::idea By the periods it is the least common multiple.
:::step Periods. $\fx{T = 2\pi/\omega}$
$T_1 = 2\pi/6 = \pi/3$
$T_2 = 2\pi/9$
:::step Ratio of the periods.
$T_1/T_2 = (\pi/3) \div (2\pi/9) = \dfrac{\pi}{3} \times \dfrac{9}{2\pi} = \dfrac{9}{6} = \dfrac32$, rational
:::step Smallest whole numbers with $mT_1 = kT_2$: from $T_1/T_2 = 3/2$, take $m = 2$, $k = 3$.
$2 \times \pi/3 = 2\pi/3$ and $3 \times 2\pi/9 = 2\pi/3$, equal
:::step The same answer by the HCF route.
$\text{HCF}(6, 9) = 3$, so $T_0 = 2\pi/3$
:::answer $\ans{T_0 = 2\pi/3\ \text{s}}$
Sense check: in $2\pi/3$ s the sine turns $6 \times 2\pi/3 = 4\pi$ (2 cycles) and the cosine $9 \times 2\pi/3 = 6\pi$ (3 cycles) ✓. Note that "sin" or "cos" makes no difference to the period.
:::more **Two ways:** by the periods (LCM) or by the frequencies (HCF). The second is nearly always faster: HCF(6, 9) = 3 → $\dfrac{2\pi}{3}$.

**Wrong turns**
- LCM of 6 and 9 = 18.
- Thinking that sin and cos are different: a cosine is a sine that started earlier.

**A product instead of a sum:** $\sin6t\cos9t = \frac12[\sin15t - \sin3t]$: ω = 15 and 3: HCF 3: here the same, but not in general: always change products into sums first.

**A square:** $\sin^26t$: contains cos 12t: period π/6: half of π/3. A favourite trap: squaring halves the period.

**With π:** $\sin6\pi t + \cos9\pi t$: $\omega_0 = 3\pi$: $T = \frac23$ s: then the period is a plain number.
:::remember **LCM of the periods = 2π/HCF of ω.**
```

```example Worked example 3: a sum that never repeats
Is $x(t) = \cos t + \cos(\sqrt{2}\,t)$ periodic?
:::given $\omega_1 = 1$, $\omega_2 = \sqrt{2}$
:::find whether periodic
:::idea If the ratio is not a fraction, they never meet again.
:::step Ratio of the frequencies.
$\omega_2/\omega_1 = \sqrt{2} = 1.41421...$
$\sqrt{2}$ cannot be written as a ratio of two whole numbers (it is irrational)
:::answer $\ans{\text{not periodic}}$
The two cosines never come back into step at the same time.
:::more **Nearly, but never:** after 2π·5 seconds the first has made 5 turns, the second 7.07: nearly together, but not quite. After 12: 16.97: nearer. It never becomes exact.

**Wrong turns**
- Taking √2 ≈ 1.4 = 7/5 and answering 10π: a rounded number changes the nature of the signal.
- "Both are periodic, so the sum is": not in continuous time.

**In discrete time it is different:** there the sum of two periodic sequences is **always** periodic, as both periods are whole numbers: LCM.

**Mixed case:** cos t + cos πt: ratio π: not periodic. $\cos2t + \sin\pi$: sin π is a constant (0): periodic! Read carefully.

**What is such a signal called?** Almost periodic. It still has a spectrum of sharp lines, only not at multiples of one frequency.
:::remember **Irrational ratio → not periodic.**
```

The same trap hides in $\cos 2t + \sin \pi t$: the ratio $\pi/2$ has a $\pi$ on top and none below, so it is irrational, and the sum is **not periodic**. A $\pi$ must appear in **every** frequency or in **none** of them.

```watchout
A **product** of sinusoids: first turn it into a sum. $\cos 2t \cos 4t = \tfrac12[\cos 2t + \cos 6t]$, which has $\omega_0 = \text{HCF}(2, 6) = 2$ and $T_0 = \pi$.
```

Where does that come from? Add the two formulas $\cos(A + B) = \cos A\cos B - \sin A\sin B$ and $\cos(A - B) = \cos A\cos B + \sin A\sin B$: the sine terms cancel and $\cos(A + B) + \cos(A - B) = 2\cos A\cos B$. So a product of two cosines is half the sum of the cosines at the **sum** and the **difference** frequencies. With $A = 4t$, $B = 2t$: $\cos 4t\cos 2t = \tfrac12[\cos 6t + \cos 2t]$.

### Periodic discrete signals

```definition
A DT signal is periodic if $x[n + N] = x[n]$ for every $n$, where $N$ is a **positive whole number**. The smallest such $N$ is the fundamental period $N_0$ (in samples).
```

This "whole number" condition makes discrete sinusoids different from continuous ones. Let us see why. Take $x[n] = \cos(\Omega_0 n)$, where $\Omega_0$ (capital omega) is the angle the cosine turns **per sample** (radian per sample). After $N$ more samples the angle is $\Omega_0(n + N) = \Omega_0 n + \Omega_0 N$. For the same value again, the extra angle $\Omega_0 N$ must be a whole number of full turns:

$$\Omega_0 N = 2\pi m \quad\Rightarrow\quad \frac{\Omega_0}{2\pi} = \frac{m}{N}$$

with $m$ and $N$ **both whole numbers**. In continuous time we could stretch $T$ to any real number, so a single sinusoid always repeats. Here $N$ must be a whole count of samples, so a period exists **only if** $\Omega_0/2\pi$ is a ratio of whole numbers. The smallest $N$ comes from writing the fraction in lowest terms.

![Top: cos(πn/6) repeats exactly after 12 samples. Bottom: cos(n) takes values from the dashed cosine but never lands on the same pattern again](fig:sg1-dt-periodic)

```remember
$\cos(\Omega_0 n)$ ($\Omega_0$ in radian per sample) is periodic **only if** $\dfrac{\Omega_0}{2\pi}$ is rational, say $\dfrac{\Omega_0}{2\pi} = \dfrac{m}{N}$ in lowest terms. Then $\fx{N_0 = N}$.

So $\cos(n)$ (here $\Omega_0 = 1$) is **not** periodic, although $\cos t$ is!
```

For $\cos(\pi n/6)$ in the picture: $\Omega_0/2\pi = (\pi/6)/(2\pi) = 1/12$, so $N_0 = 12$. For $\cos(n)$: $\Omega_0/2\pi = 1/(2\pi)$, and $\pi$ is irrational, so no whole $N$ works.

```example Worked example 4: period of a discrete cosine
Find the fundamental period of $x[n] = \cos\left(\dfrac{3\pi n}{8}\right)$.
:::given $\Omega_0 = \given{3\pi/8}$ rad per sample
:::find $N_0$
:::idea In discrete time the turn must fit into whole samples.
:::step Divide by $2\pi$. $\fx{\Omega_0/2\pi}$
$\dfrac{3\pi/8}{2\pi} = \dfrac{3}{8 \times 2} = \dfrac{3}{16}$
:::step Lowest terms: 3 and 16 have no common factor, so $m = 3$, $N = 16$.
$N_0 = 16$
:::answer $\ans{N_0 = 16\ \text{samples}}$
**Check:** after 16 samples the angle grows by $16 \times 3\pi/8 = 6\pi$, which is 3 whole turns. ✓
:::more **A clock hand** that moves 67.5° per tick: it stands at the top again only after 16 ticks, having gone round 3 times.

**Wrong turns**
- $\dfrac{2\pi}{\Omega} = \dfrac{16}{3} = 5.33$: a period must be a whole number: multiply until it is: × 3: 16 ✓.
- Forgetting to cancel: $\frac{6}{32}$ → 32: that is a period, but not the smallest.

**No π in the angle:** cos(3n/8): Ω/2π is irrational: **not** periodic, though it looks like a cosine. This is the big difference to continuous time.

**Another surprise:** cos(3πn/8) and cos(19πn/8) are the same sequence, as 2π more per tick cannot be seen. So in discrete time the highest speed is Ω = π.

**m tells** how many turns of the envelope lie in one period: 3.
:::remember **Ω/2π = m/N in lowest terms → N.**
```

Notice that the continuous cosine $\cos(3\pi t/8)$ would have period $2\pi/(3\pi/8) = 16/3 \approx 5.33$ s. The discrete one cannot stop at 5.33 samples; it waits until 16 samples, where three continuous periods fit exactly ($3 \times 16/3 = 16$).

**Sampling a periodic CT signal.** If $x(t)$ has period $T$ and we sample it every $T_s$, then $x[n] = x(nT_s)$ and $x[n + N] = x(nT_s + NT_s)$. These are equal for every $n$ when $NT_s$ is a whole number of periods: $NT_s = kT$ for whole numbers $N$ and $k$. That needs $T/T_s = N/k$, a **rational** number (GATE 2026 asked exactly this). Example: $T = 1$ s, $T_s = 0.4$ s gives $T/T_s = 5/2$; then $N = 5$ samples cover 2 whole periods, so $N_0 = 5$.

## Causal, anti-causal and non-causal signals

The last question: **when does the signal live?** Before $t = 0$, after it, or both?

![Three exponentials: exp(−2t) u(t) is zero before t = 0 (causal); exp(3t) u(−t) is zero after t = 0 (anti-causal); exp(−|t|) is non-zero on both sides (non-causal)](fig:sg1-causal-kinds)

```definition
- **Causal** signal: zero for all negative time, $x(t) = 0$ for $t < 0$. It "starts" at or after $t = 0$. Example: $e^{-2t}u(t)$.
- **Anti-causal** signal: zero for all positive time, $x(t) = 0$ for $t > 0$. Example: $e^{3t}u(-t)$.
- **Non-causal** signal: has non-zero values on both sides of $t = 0$. Example: $\cos t$, $e^{-|t|}$.

(Do not confuse with a **causal system**, Topic 7.)
```

Real signals that we switch on (a supply closed at $t = 0$, a motor started at $t = 0$) are causal: nothing happens before the switch. Multiplying by the step $u(t)$ (Topic 3) is the usual way to make a signal causal, and multiplying by $u(-t)$ makes it anti-causal. Note that $e^{3t}u(-t)$ does not blow up: for $t < 0$ the power $3t$ is negative, so the value **shrinks** as we go further back in time.

## How the exam asks it

```remember
- Even: $x(-t) = x(t)$; odd: $x(-t) = -x(t)$ (and $x(0) = 0$). Every signal = $x_e + x_o$ with $x_e = \frac{x(t) + x(-t)}{2}$, $x_o = \frac{x(t) - x(-t)}{2}$.
- Even × odd = odd; odd × odd = even. Area of an odd signal over $-a$ to $a$ is 0.
- Periodic: $x(t + T) = x(t)$; $\cos\omega t$ has $T_0 = 2\pi/\omega$; $e^{j\omega_0 t}$ has $2\pi/\omega_0$; $\cos^2\omega t$ and $|\sin\omega t|$ have $\pi/\omega$.
- Sum of periodic signals is periodic only if the ratio of periods is rational; $T_0$ = LCM of periods ($\omega_0$ = HCF of frequencies). Turn products into sums first.
- $\cos\Omega_0 n$ is periodic only if $\Omega_0/2\pi$ is rational; $N_0$ = denominator in lowest terms. Sampled periodic signal: periodic only if $T/T_s$ is rational.
- Causal signal: zero before $t = 0$.
```

**Typical GATE-style question:** The signal x(t) = cos 2t + sin 3t is (A) not periodic (B) periodic with period π (C) periodic with period 2π (D) periodic with period 6π. Answer: (C), because the LCM of π and 2π/3 is 2π.
