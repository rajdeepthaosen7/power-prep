## The story of this chapter

In chapter 6 we met signals that are **lists of numbers**: one number per sample, written $x[n]$. Here $n$ is the **sample number** (an integer: …, −2, −1, 0, 1, 2, …; it has no unit). For example, the temperature read once every hour, or the samples of a song on a CD.

For such signals we already have one tool, the **DTFT** (discrete-time Fourier transform). It breaks a sequence into waves of different frequencies, like a prism splits white light into colours:

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}$$

Here $\omega$ (omega) is the **digital frequency**, in radians per sample: how much the phase of a wave turns from one sample to the next.

The z-transform does for sampled signals what the Laplace transform does for continuous ones. It turns difference equations into ordinary algebra, and convolution into plain multiplication. Think of $z^{-1}$ as "**one sample of delay**" and most of this subject falls into place.

But first: why do we need it at all, when we already have the DTFT?

## Why the DTFT is not enough

The DTFT is an infinite sum. An infinite sum gives a number only if it **settles** (converges). Try it on a signal that grows, like money in a bank that pays 20 % interest every year:

$$x[n] = (1.2)^n\,u[n] = 1,\ 1.2,\ 1.44,\ 1.73,\ 2.07,\ \dots$$

($u[n]$ is the unit step sequence: 1 for $n \ge 0$, 0 for $n < 0$. Multiplying by it just switches the signal on at $n = 0$.)

The size of each term of the DTFT is $|x[n]e^{-j\omega n}| = (1.2)^n$, because $|e^{-j\omega n}| = 1$ always. The terms keep getting bigger, so the sum runs away to infinity. **No DTFT.** The same happens for the plain step $u[n]$ (adding 1 + 1 + 1 + … forever never settles), and for the impulse response of every unstable system. Yet these are exactly the signals an engineer must study.

### The fix: multiply by a "taming" factor

The Laplace transform solved this for continuous signals by multiplying with $e^{-\sigma t}$. We do the same thing for sequences: multiply $x[n]$ by $r^{-n}$, where $r$ is a positive real number we are free to choose.

Why does this help? If $r = 1.5$, then $r^{-n} = (1/1.5)^n = (0.667)^n$, which **shrinks** quickly as $n$ grows. It is like a bank working out "today's value" of money promised in the future: money far in the future is worth less today, so it is divided down. Multiply our growing signal by it:

$$(1.2)^n \times (1.5)^{-n} = \left(\frac{1.2}{1.5}\right)^n = (0.8)^n$$

Now the terms shrink, and the sum settles.

![A growing sequence (1.2)^n times the shrinking weight (1.5)^(-n) gives the decaying sequence (0.8)^n, whose sum is finite](fig:ss7-taming)

Now take the DTFT of the tamed signal $x[n]\,r^{-n}$:

$$\sum_{n} x[n]\,r^{-n}\,e^{-j\omega n} = \sum_n x[n]\,\left(r\,e^{j\omega}\right)^{-n}$$

The two factors joined into one, because $r^{-n}e^{-j\omega n} = (re^{j\omega})^{-n}$. Give the bracket a short name: $z = re^{j\omega}$. This is the z-transform.

```definition
**z-transform** of a sequence $x[n]$:
$$X(z) = \sum_{n=-\infty}^{\infty} x[n]\,z^{-n}$$
- $z$ is a **complex number**, $z = re^{j\omega}$: $r = |z|$ is its distance from the origin (the taming factor), $\omega$ is its angle (the frequency, radians per sample).
- It is the DTFT of $x[n]\,r^{-n}$. It plays the same role for discrete systems as the Laplace transform for continuous ones.
```

## The z-plane and the unit circle

Since $z$ is a complex number, every value of $z$ is a point on a flat plane, the **z-plane**. The point $z = re^{j\omega}$ sits at distance $r$ from the centre, at angle $\omega$ from the positive real axis.

![The z-plane: a point z = r e^(jω) at distance r and angle ω; the unit circle r = 1 with ω = 0 at z = 1 and ω = π at z = −1](fig:ss7-z-plane)

The most important curve in this plane is the **unit circle**, $|z| = 1$ (radius $r = 1$). On it, $r^{-n} = 1^{-n} = 1$, so the taming factor does nothing, and the z-transform becomes the plain DTFT:

$$X(z)\Big|_{z = e^{j\omega}} = \sum_n x[n]\,e^{-j\omega n} = X(e^{j\omega})$$

Walking round the unit circle is the same as sweeping the frequency:
- $z = 1$ is angle $\omega = 0$: **DC** (a constant, no change from sample to sample).
- $z = j$ is $\omega = \pi/2$: a wave that repeats every 4 samples.
- $z = -1$ is $\omega = \pi$: the **fastest** possible wave, $+1, -1, +1, -1, \dots$ (it flips sign every sample).

Points **inside** the circle have $r < 1$; points **outside** have $r > 1$. Keep this in mind: in the next lesson the region where the sum settles turns out to be a ring around the centre.

```remember
- On the unit circle ($z = e^{j\omega}$) the z-transform becomes the DTFT.
- $z = 1$ ↔ $\omega = 0$ (DC); $z = -1$ ↔ $\omega = \pi$ (highest frequency); $z = \pm j$ ↔ $\omega = \pi/2$.
- In the s-plane the frequency axis is the $j\Omega$ axis; in the z-plane it is the unit circle.
```

### $X(z)$ as a labelled list

Write out the sum for a sequence that starts at $n = 0$:

$$X(z) = x[0] + x[1]\,z^{-1} + x[2]\,z^{-2} + x[3]\,z^{-3} + \dots$$

So the z-transform is just the list of samples, each one tied to a **label** $z^{-n}$ that says where it sits, like coach numbers on a train. The power of $z^{-1}$ tells you the sample number. That is why $z^{-1}$ means "one sample later".

```example Reading samples off X(z)
:::given $\given{X(z) = 3 + z^{-1} + 2z^{-2}}$
:::find $\find{x[n]}$ and where the sum converges
:::idea z⁻¹ is only a label: "one sample later".
:::step The term with $z^{0}$ is sample $n = 0$
$x[0] = 3$
:::step The term with $z^{-1}$ is sample $n = 1$
$x[1] = 1$
:::step The term with $z^{-2}$ is sample $n = 2$
$x[2] = 2$
:::step Where can the sum fail? $z^{-1} = 1/z$ and $z^{-2} = 1/z^2$ blow up only at $z = 0$
fails only at $z = 0$
:::answer $\ans{x[n] = \{3, 1, 2\}}$ at $n = 0, 1, 2$; it converges for every $z$ except $z = 0$. A list with a finite number of samples is a finite sum, so it can only fail where a single term blows up.
:::more **Numbered pigeonholes:** z⁻² only says "hole number 2".

**Wrong turns**
- x[−1] = 1: sign of the exponent.
- "Converges everywhere": not at 0 ✓.
- 2z⁻² read as (2z)⁻².

**Values at special places:** z = 1: 6 = sum of the samples; z = −1: 3 − 1 + 2 = 4: sum with changing signs ✓.

**If the list began at n = −1:** z(3 + z⁻¹ + 2z⁻²) = 3z + 1 + 2/z: fails at 0 **and** at ∞ ✓: ROC 0 < |z| < ∞: MCQ on finite sequences:

| samples at | not at |
|---|---|
| only n ≥ 0 | z = 0 |
| only n ≤ 0 | z = ∞ |
| both sides | 0 and ∞ |
| only n = 0 | converges everywhere |

✓.

**As a filter:** FIR with coefficients 3, 1, 2: always stable: poles only at 0.

**In products** the holes are added: z⁻¹ · z⁻² = z⁻³ ✓: convolution.
:::remember **The factor at z⁻ⁿ is x[n].**
```

## The one tool we need: the geometric series

Almost every z-transform in the exam comes from one sum. Let us prove it once and then use it again and again.

Take a number $q$ and add its powers: $S_N = 1 + q + q^2 + \dots + q^{N-1}$ ($N$ terms). Multiply by $q$: $qS_N = q + q^2 + \dots + q^N$. Subtract the first line from the second; everything cancels except the two ends:

$$qS_N - S_N = q^N - 1 \quad\Rightarrow\quad S_N = \frac{1 - q^N}{1 - q}$$

Now let $N \to \infty$. If $|q| < 1$, then $q^N$ shrinks to 0 (half of a half of a half … of a cake is almost nothing), and $S_N \to \dfrac{1}{1-q}$. If $|q| \ge 1$, $q^N$ does not shrink and the sum never settles.

```formula
$$\sum_{n=0}^{\infty} q^n = \frac{1}{1 - q}\quad \text{only if } |q| < 1, \qquad\qquad \sum_{n=1}^{\infty} q^n = \frac{q}{1 - q}\quad \text{only if } |q| < 1$$
(The second one is the first one minus its first term: $\frac{1}{1-q} - 1 = \frac{q}{1-q}$.)
```

The condition "$|q| < 1$" is the whole secret of the region of convergence. Watch it in every pair below.

## Standard pairs, each derived

### Pair 1: the impulse $\delta[n]$

$\delta[n]$ (the unit impulse) is 1 at $n = 0$ and 0 everywhere else. In the sum only one term survives:

$$X(z) = \delta[0]\,z^{0} = 1$$

It is a single number, finite for every $z$. **ROC: all $z$.** (ROC means **region of convergence**: the set of $z$ where the sum settles.)

A shifted impulse $\delta[n - k]$ is 1 only at $n = k$, so $X(z) = z^{-k}$. For a delay $k > 0$ this is $1/z^k$, which blows up at $z = 0$: **ROC: all $z$ except 0.** (For an advance, $k < 0$, the term $z^{|k|}$ blows up at $z = \infty$ instead.)

### Pair 2: the unit step $u[n]$

$$X(z) = \sum_{n=0}^{\infty} 1\cdot z^{-n} = \sum_{n=0}^{\infty} \left(z^{-1}\right)^n$$

This is the geometric series with $q = z^{-1}$:

$$X(z) = \frac{1}{1 - z^{-1}} = \frac{z}{z - 1} \qquad(\text{multiply top and bottom by } z)$$

Condition: $|q| = |z^{-1}| < 1$, that is $|z| > 1$. **ROC: $|z| > 1$**, everything outside the unit circle.

### Pair 3: the right-sided exponential $a^n u[n]$

$a$ is any number (real or complex). Now each term is $a^n z^{-n} = (az^{-1})^n$, so $q = az^{-1}$:

$$X(z) = \sum_{n=0}^{\infty}\left(az^{-1}\right)^n = \frac{1}{1 - az^{-1}} = \frac{z}{z - a}$$

Condition: $|az^{-1}| < 1$, that is $|z| > |a|$. **ROC: outside the circle of radius $|a|$.**

$X(z)$ is infinite at $z = a$ (the bottom becomes zero). Such a point is called a **pole**, marked × on the z-plane. $X(z)$ is zero at $z = 0$ (the top becomes zero), called a **zero**, marked ○. The step is the special case $a = 1$.

```example Signals that grow
:::given $\given{x[n] = 3^n u[n]}$
:::find $\find{X(z)}$ and its ROC
:::idea The brake 1/z must be stronger than the growth 3ⁿ.
:::step Match with $a^n u[n]$
$a = 3$
:::step Use the pair
$X(z) = \dfrac{z}{z - 3}$
:::step ROC: $|z| > |a|$
$|z| > 3$
:::answer $\ans{X(z) = \dfrac{z}{z-3},\ |z| > 3}$. The unit circle ($|z| = 1$) is **not** in the ROC, so this signal has no DTFT; that fits, since $3^n$ grows without limit. Trap: $|z| < 3$ belongs to the left-sided signal $-3^n u[-n-1]$ (Pair 4 below).
:::more **A brake must be stronger than the hill is steep.**

**Wrong turns**
- |z| < 3.
- 1/(z − 3): this is 3^(n−1)u[n − 1] ✓: one step later: a frequent slip.
- "No transform, because it grows."

**From the sum:** Σ(3/z)ⁿ = 1/(1 − 3/z), if |3/z| < 1 ✓: school series.

**Test with the first samples:** z/(z − 3) = 1 + 3/z + 9/z² ✓.

**A bank account** with 200% interest: y[n] = 3y[n − 1], start 1: the same pole 3.

**Pole outside the circle + causal = unstable** ✓.

**With −3ⁿu[−n − 1]:** same formula, |z| < 3: this one has a DTFT ✓: the signal dies toward the left.

**Which signals have no transform at all?** Those that grow faster than any aⁿ: 2^(n²) ✓.

**Link:** z = e^(sT): a = 3, T = 1: s = ln 3 = 1.1: right half plane.
:::remember **aⁿu[n] → z/(z − a), |z| > |a|.**
```

```example A sign that flips
:::given $\given{x[n] = (-0.5)^n u[n] = 1, -0.5, 0.25, -0.125, \dots}$
:::find $\find{X(z)}$
:::idea A negative a flips the sign each time.
:::step Match with $a^n u[n]$
$a = -0.5$
:::step Put it in $\dfrac{z}{z-a}$
$\dfrac{z}{z - (-0.5)} = \dfrac{z}{z + 0.5}$
:::step ROC: $|z| > |-0.5|$
$|z| > 0.5$
:::answer $\ans{\dfrac{z}{z + 0.5},\ |z| > 0.5}$. A pole on the **negative** real axis means a sign that flips every sample. Trap: $\dfrac{z}{z + 1}$ is $(-1)^n u[n]$, not the step.
:::more **A ball thrown to and fro, weaker each time.**

**Wrong turns**
- z/(z − 0.5).
- |z| > −0.5: a radius is positive ✓.
- (−0.5)ⁿ and −(0.5)ⁿ mixed: the second is all negative ✓.

**Sum of the samples:** z = 1: 1/1.5 = 0.667 ✓.

**Where on the plane?**

| pole | sample pattern |
|---|---|
| +0.5 | quiet decay |
| −0.5 | flipping decay |
| ±j0.5 | period of 4, decaying |
| 0 | gone after one step |

✓ picture question.

**Frequency view:** large at ω = π: 1/(1 − 0.5) = 2; at 0: 0.667: high-pass ✓.

**Continuous systems** know no such pole on the negative axis: a sampled system can swing with half the sampling rate: "ringing" in digital control ✓.

**First order recursion:** y[n] = −0.5y[n − 1] + x[n].
:::remember **z − (−0.5) = z + 0.5.**
```

### Pair 4: the left-sided exponential $-a^n u[-n-1]$: same formula, different ROC

$u[-n-1]$ is 1 when $-n - 1 \ge 0$, that is for $n \le -1$. So this signal lives only at **negative** sample numbers: it runs backwards in time from $n = -1$ to $-\infty$.

$$X(z) = \sum_{n=-\infty}^{-1} -a^n z^{-n}$$

Negative $n$ is awkward, so count backwards: put $m = -n$, so $m$ runs from 1 to $\infty$, and $a^n z^{-n} = a^{-m}z^{m} = (z/a)^m$:

$$X(z) = -\sum_{m=1}^{\infty}\left(\frac{z}{a}\right)^m = -\frac{z/a}{1 - z/a}$$

(the second geometric sum, with $q = z/a$). Multiply top and bottom by $a$:

$$X(z) = -\frac{z}{a - z} = \frac{z}{z - a}$$

**Exactly the same formula as Pair 3!** Only the condition is different: $|q| = |z/a| < 1$, that is $|z| < |a|$. **ROC: inside the circle of radius $|a|$.**

![a^n u[n] and −a^n u[−n−1] have the same X(z) = z/(z − a); only the ROC (outside or inside the pole circle) tells them apart](fig:ss7-same-formula)

This is the most important idea of the chapter. **A formula $X(z)$ alone does not fix the signal.** The ROC is the name tag that says which signal it is: outside the pole means the signal runs forward in time; inside the pole means it runs backward.

```watchout
- $\dfrac{z}{z - a}$ with $|z| > |a|$ is $a^n u[n]$ (right-sided). The same $\dfrac{z}{z-a}$ with $|z| < |a|$ is $-a^n u[-n-1]$ (left-sided). Never write an inverse z-transform without checking the ROC.
- If a question gives no ROC, it means the **causal** (right-sided) one.
```

### Pair 5: $n\,a^n u[n]$ (a ramp times an exponential)

Start from the geometric series and **differentiate both sides with respect to $q$**:

$$\sum_{n=0}^{\infty} q^n = \frac{1}{1-q} \quad\Rightarrow\quad \sum_{n=0}^{\infty} n\,q^{n-1} = \frac{1}{(1-q)^2}$$

(the derivative of $q^n$ is $nq^{n-1}$; the derivative of $(1-q)^{-1}$ is $(1-q)^{-2}$). Multiply both sides by $q$:

$$\sum_{n=0}^{\infty} n\,q^{n} = \frac{q}{(1-q)^2}$$

Put $q = az^{-1}$, then multiply top and bottom by $z^2$:

$$\sum_n n\,a^n z^{-n} = \frac{az^{-1}}{(1 - az^{-1})^2} = \frac{az}{(z - a)^2}, \qquad |z| > |a|$$

A **double pole** at $z = a$ means a factor $n$ in the signal. With $a = 1$: the ramp $n\,u[n] \leftrightarrow \dfrac{z}{(z-1)^2}$, $|z| > 1$.

### Pair 6: $\cos(\omega_0 n)\,u[n]$ and $\sin(\omega_0 n)\,u[n]$

A cosine is two rotating exponentials added (Euler's formula): $\cos(\omega_0 n) = \tfrac12\left(e^{j\omega_0 n} + e^{-j\omega_0 n}\right)$. Here $\omega_0$ is the frequency of the wave (radians per sample). Each part is $a^n$ with $a = e^{\pm j\omega_0}$, a point on the unit circle. Use Pair 3 twice:

$$X(z) = \frac12\left[\frac{z}{z - e^{j\omega_0}} + \frac{z}{z - e^{-j\omega_0}}\right]$$

Bottom, multiplied out: $(z - e^{j\omega_0})(z - e^{-j\omega_0}) = z^2 - z(e^{j\omega_0} + e^{-j\omega_0}) + 1 = z^2 - 2z\cos\omega_0 + 1$.

Top over that common bottom: $z(z - e^{-j\omega_0}) + z(z - e^{j\omega_0}) = 2z^2 - 2z\cos\omega_0$. Half of it is $z^2 - z\cos\omega_0$. So

$$\cos(\omega_0 n)u[n] \leftrightarrow \frac{z(z - \cos\omega_0)}{z^2 - 2z\cos\omega_0 + 1}$$

For the sine, $\sin(\omega_0 n) = \tfrac{1}{2j}\left(e^{j\omega_0 n} - e^{-j\omega_0 n}\right)$. The top becomes $z(z - e^{-j\omega_0}) - z(z - e^{j\omega_0}) = z(e^{j\omega_0} - e^{-j\omega_0}) = z\cdot 2j\sin\omega_0$; divide by $2j$:

$$\sin(\omega_0 n)u[n] \leftrightarrow \frac{z\sin\omega_0}{z^2 - 2z\cos\omega_0 + 1}$$

Both have ROC $|z| > 1$ (both exponentials have $|a| = 1$). The poles sit **on the unit circle** at angles $\pm\omega_0$: a wave that neither grows nor dies.

![cos(πn/3)u[n] repeats every 6 samples; its two poles sit on the unit circle at angles ±π/3, zeros at 0 and cos(π/3) = 0.5](fig:ss7-cos-poles)

```example Check the cosine pair with a simple case
:::given $\given{x[n] = \cos(\pi n/2)\,u[n] = 1, 0, -1, 0, 1, \dots}$
:::find $\find{X(z)}$, and check it against the samples
:::idea Use the pair, then divide out to see the samples.
:::step $\cos\omega_0 = \cos(\pi/2)$
$0$
:::step Top: $z(z - 0)$
$z^2$
:::step Bottom: $z^2 - 2z(0) + 1$
$z^2 + 1$
:::step So $X(z) = \dfrac{z^2}{z^2 + 1}$; divide top and bottom by $z^2$
$\dfrac{1}{1 + z^{-2}}$
:::step Geometric series with $q = -z^{-2}$
$1 - z^{-2} + z^{-4} - z^{-6} + \dots$
:::answer $\ans{X(z) = \dfrac{z^2}{z^2 + 1}}$, ROC $|z| > 1$. Reading the labels: $x[0] = 1$, $x[2] = -1$, $x[4] = 1$, odd samples 0. Exactly $1, 0, -1, 0, 1$ ✓.
:::more **A clock hand moving by quarters:** right, up, left, down: only the shadow on the floor is seen: 1, 0, −1, 0.

**Wrong turns**
- z/(z² + 1): this is the **sine**: 0, 1, 0, −1 ✓.
- ROC |z| > 0.
- Poles ±1.

**Poles at ±j:** on the unit circle at ±90° ✓: angle of the pole = digital frequency.

**General:** cos: z(z − cos ω₀)/(z² − 2z cos ω₀ + 1); sine: z sin ω₀ over the same ✓: test both at n = 0: cos gives 1, sine 0.

**With ω₀ = 0:** z(z − 1)/(z − 1)² = z/(z − 1): the step ✓; ω₀ = π: z/(z + 1).

**Damped by rⁿ:** z² − 2rz cos ω₀ + r² ✓.

**As a machine:** y[n] = −y[n − 2]: started once, it swings for ever: digital oscillator: two memory cells ✓.

**Final value theorem** may not be used: poles on the circle.
:::remember **cos: z(z − cos ω₀)/(z² − 2z cos ω₀ + 1).**
```

Every pair is now derived, so here is the table for revision:

```formula
| $x[n]$ | $X(z)$ | ROC |
|---|---|---|
| $\delta[n]$ | $1$ | all $z$ |
| $\delta[n - k]$ | $z^{-k}$ | $z \ne 0$ ($k > 0$) |
| $u[n]$ | $\dfrac{z}{z - 1}$ | $\vert z\vert  > 1$ |
| $a^nu[n]$ | $\dfrac{z}{z - a}$ | $\vert z\vert  > \vert a\vert $ |
| $-a^nu[-n - 1]$ | $\dfrac{z}{z - a}$ | $\vert z\vert  < \vert a\vert $ |
| $na^nu[n]$ | $\dfrac{az}{(z - a)^2}$ | $\vert z\vert  > \vert a\vert $ |
| $\cos(\omega_0n)u[n]$ | $\dfrac{z(z - \cos\omega_0)}{z^2 - 2z\cos\omega_0 + 1}$ | $\vert z\vert  > 1$ |
| $\sin(\omega_0n)u[n]$ | $\dfrac{z\sin\omega_0}{z^2 - 2z\cos\omega_0 + 1}$ | $\vert z\vert  > 1$ |
```

## Properties, each derived

Each property below comes from putting the new signal into the definition $\sum x[n]z^{-n}$ and tidying up. There is nothing to learn by heart once you have seen it done.

### Linearity

$$\sum_n \big(\alpha x_1[n] + \beta x_2[n]\big)z^{-n} = \alpha\sum_n x_1[n]z^{-n} + \beta\sum_n x_2[n]z^{-n} = \alpha X_1(z) + \beta X_2(z)$$

($\alpha$, $\beta$ are any constants.) A sum can be split, so the transform of a sum is the sum of the transforms. **The ROC is (at least) the overlap** of the two ROCs, because both sums must settle at the same $z$. (Rarely it is bigger, when a pole of one term is cancelled by a zero of the other.)

### Time shift: a delay multiplies by $z^{-k}$

Let $y[n] = x[n - k]$: the same samples, $k$ places later. Then

$$Y(z) = \sum_n x[n-k]\,z^{-n}$$

Rename the counter: $m = n - k$, so $n = m + k$:

$$Y(z) = \sum_m x[m]\,z^{-(m + k)} = z^{-k}\sum_m x[m]\,z^{-m} = z^{-k}X(z)$$

![Delaying x[n] = {1, 2, 1} by 2 samples raises every power of z⁻¹ by 2: Y(z) = z⁻² X(z)](fig:ss7-shift)

The picture makes it obvious: every sample moves $k$ coaches down the train, so every label $z^{-n}$ becomes $z^{-(n+k)}$. The ROC stays the same, except that $z = 0$ (for a delay) or $z = \infty$ (for an advance) may be added or removed.

```example Delay through a system
:::given $\given{X(z) = 1 + 2z^{-1} + z^{-2}}$; the system has $\given{h[n] = \delta[n - 4]}$
:::find $\find{y[3]}$
:::idea z⁻⁴ means: everything four places later.
:::step Read $x$ from the powers of $z^{-1}$
$x = \{1, 2, 1\}$ at $n = 0, 1, 2$
:::step $H(z) = z^{-4}$, so $Y(z) = z^{-4}X(z)$
$Y(z) = z^{-4} + 2z^{-5} + z^{-6}$
:::step Read $y$ from the powers
$y = \{1, 2, 1\}$ at $n = 4, 5, 6$
:::step There is no $z^{-3}$ term
$y[3] = 0$
:::answer $\ans{y[3] = 0}$. Sense check: a system that only delays by 4 has nothing to show before $n = 4$. Trap: delaying by 3 instead of 4.
:::more **A letter that needs four days:** on day 3 the box is still empty.

**Wrong turns**
- 1 or 2: list read without delay.
- z⁺⁴.
- y[3] = x[3] = 0: right number, wrong reason ✓.

**y[5] = 2** ✓ the likely sister question.

**General:** y[n] = x[n − 4].

**Two systems in a row:** z⁻³ · z⁻¹ = z⁻⁴ ✓.

**With h = {1, 0, 0, 0, 0.5}:** echo: y = {1, 2, 1, 0, 0.5, 1, 0.5} ✓: sound engineers make echo so.

**Delay in hertz:** 4 samples at 8 kHz = 0.5 ms.

**Size** |z⁻⁴| = 1 on the circle; phase −4ω: linear ✓.

**Poles of z⁻⁴:** four at the origin: harmless for stability, but delay eats phase in a control loop: a digital controller with one step delay has a pole at 0 and less margin ✓.
:::remember **First output at n = 4.**
```

```example Does a delay change the ROC?
:::given $\given{x[n] = (1/4)^n u[n]}$, delayed by $k > 0$
:::find $\find{\text{ROC of } x[n - k]}$
:::idea Sliding later does not change how fast it dies.
:::step Transform of $x$: pole at $\tfrac14$
$\dfrac{1}{1 - \frac14 z^{-1}},\ |z| > \tfrac14$
:::step Delay multiplies by $z^{-k}$
$\dfrac{z^{-k}}{1 - \frac14 z^{-1}}$
:::step $z^{-k}$ only adds trouble at $z = 0$, which is already outside $|z| > \tfrac14$
ROC unchanged
:::answer $\ans{|z| > 1/4}$. The delayed signal still runs forward in time, so its ROC is still outside the pole at $\tfrac14$. Trap: $|z| > 4$ uses $1/(1/4)$; the pole is at $\tfrac14$, not 4. (An **advance**, $k < 0$, would instead remove $z = \infty$ from the ROC, because $z^{|k|}$ blows up there.)
:::more **A late train is as fast as a punctual one.**

**Wrong turns**
- |z| > 4.
- |z| > ¼ + k.
- Empty.

**Exception:** z = 0 or ∞ may join or leave ✓: advance (k < 0): z^|k| makes ∞ bad; if the ROC contained z = 0 (left-sided), a delay takes it out.

**Compare with other operations**

| operation | ROC |
|---|---|
| delay | same |
| aⁿx[n] | × \|a\| |
| x[−n] | 1/radius |
| n x[n] | same |
| sum | at least the overlap |

✓: "ROC of x[−n]": |z| < 4: here the 4 has its place!

**Overlap may grow** by cancelling: u[n] − u[n − 1] = δ[n]: whole plane ✓: statement question.

**In continuous time** the same: e^(−st₀) never changes the strip.
:::remember **ROC stays, only z = 0 may be lost.**
```

### Multiply by $a^n$: the z-plane is stretched

$$\sum_n a^n x[n]\,z^{-n} = \sum_n x[n]\left(\frac{z}{a}\right)^{-n} = X\!\left(\frac{z}{a}\right)$$

Wherever $X$ had $z$, write $z/a$. A pole of $X$ at $z = p$ moves to $z = ap$, and the ROC is stretched by $|a|$.

```example Get a^n u[n] from the step
:::given $\given{u[n] \leftrightarrow \dfrac{z}{z-1}}$, $|z| > 1$
:::find $\find{(0.5)^n u[n]}$
:::idea A factor aⁿ stretches the z-plane.
:::step Replace $z$ by $z/0.5 = 2z$
$\dfrac{2z}{2z - 1}$
:::step Divide top and bottom by 2
$\dfrac{z}{z - 0.5}$
:::step ROC: $|2z| > 1$
$|z| > 0.5$
:::answer $\ans{\dfrac{z}{z - 0.5},\ |z| > 0.5}$: the same as Pair 3 ✓. In the same way, $r^n\cos(\omega_0 n)u[n]$ (a dying wave) has its poles pulled in from the unit circle to radius $r$.
:::more **Same tune, record played with the volume turned down step by step.**

**Wrong turns**
- z/0.5 written as 0.5z.
- X(0.5z).
- ROC |z| > 2.

**Check with samples:** 1, 0.5, 0.25 ✓.

**Why z/a?** Σ aⁿx[n]z⁻ⁿ = Σ x[n](z/a)⁻ⁿ ✓: one line proof.

**Poles move:** p → a p ✓: 1 → 0.5.

**With a = e^(jω₀):** poles turn instead of shrinking: modulation ✓. With a = −1: z → −z: low-pass becomes high-pass.

**Damped cosine:** 0.9ⁿcos(πn/2)u[n]: z²/(z² + 0.81) ✓ from example 4 in one step.

**Continuous counterpart:** e^(−at)x(t) ↔ X(s + a): shift there, stretch here ✓: because z = e^s.

**Use:** testing stability with reserve: "all poles within 0.9": put z → 0.9z and test the unit circle ✓.
:::remember **aⁿx[n] → X(z/a).**
```

### Multiply by $n$: differentiate

Differentiate the definition with respect to $z$. The derivative of $z^{-n}$ is $-n\,z^{-n-1}$:

$$\frac{dX}{dz} = \sum_n x[n]\,(-n)\,z^{-n-1}$$

Multiply both sides by $-z$; the $z^{-1}$ goes and the minus signs cancel:

$$-z\frac{dX}{dz} = \sum_n n\,x[n]\,z^{-n}$$

So $n\,x[n] \leftrightarrow -z\,\dfrac{dX}{dz}$, same ROC. **Check** with Pair 5: for $X = \dfrac{z}{z-a}$, $\dfrac{dX}{dz} = \dfrac{(z - a) - z}{(z-a)^2} = \dfrac{-a}{(z-a)^2}$, and $-z\times\dfrac{-a}{(z-a)^2} = \dfrac{az}{(z-a)^2}$ ✓.

### Time reversal: $z$ becomes $1/z$

Let $y[n] = x[-n]$ (the signal played backwards). Put $m = -n$:

$$Y(z) = \sum_n x[-n]\,z^{-n} = \sum_m x[m]\,z^{m} = \sum_m x[m]\,\left(\frac1z\right)^{-m} = X\!\left(\frac1z\right)$$

The ROC is turned inside out: $|z| > a$ becomes $|1/z| > a$, that is $|z| < 1/a$. A forward signal becomes a backward one, and its ROC goes from outside a circle to inside one. We will use this for $(0.9)^{|n|}$ in the next lesson.

### Convolution becomes multiplication

The output of an LTI system is the convolution $y[n] = \sum_k x[k]\,h[n-k]$ (chapter 2), where $h[n]$ is the impulse response. Transform it and swap the order of the two sums:

$$Y(z) = \sum_n\sum_k x[k]\,h[n-k]\,z^{-n} = \sum_k x[k]\left(\sum_n h[n-k]\,z^{-n}\right)$$

The inner sum is the transform of $h$ delayed by $k$, which by the shift rule is $z^{-k}H(z)$:

$$Y(z) = \sum_k x[k]\,z^{-k}H(z) = X(z)\,H(z)$$

So the long flip-and-slide of convolution becomes one multiplication. $H(z) = Y(z)/X(z)$ is called the **system function** (transfer function).

```example Convolution by multiplying polynomials
:::given $\given{x = \{1, 1\}}$, $\given{h = \{1, 2\}}$, both starting at $n = 0$
:::find $\find{y = x * h}$
:::idea Convolving is multiplying two polynomials, like school.
:::step Write the transforms
$X = 1 + z^{-1}$, $H = 1 + 2z^{-1}$
:::step Multiply: $1\times(1 + 2z^{-1})$
$1 + 2z^{-1}$
:::step $z^{-1}\times(1 + 2z^{-1})$
$z^{-1} + 2z^{-2}$
:::step Add
$Y = 1 + 3z^{-1} + 2z^{-2}$
:::answer $\ans{y = \{1, 3, 2\}}$. Check by direct convolution: $y[1] = x[0]h[1] + x[1]h[0] = 2 + 1 = 3$ ✓. Convolving short sequences is just multiplying polynomials in $z^{-1}$.
:::more **Multiplying 11 by 12 on paper:** 132 ✓ the same digits!

**Wrong turns**
- {1, 2}: term by term.
- Length 2: it is 2 + 2 − 1 = 3 ✓.
- Carries: with larger numbers do not carry over.

**Table method**

| | 1 | 2 |
|---|---|---|
| 1 | 1 | 2 |
| 1 | 1 | 2 |

add along the slanted lines: 1, 3, 2 ✓.

**Sum check:** 2 · 3 = 6 = 1 + 3 + 2 ✓; changing signs: 0 · (−1) = 0 = 1 − 3 + 2 ✓.

**Backward (deconvolution):** Y/X: divide polynomials: h found from y and x ✓: GATE: "x = {1, 1}, y = {1, 3, 2}: find h".

**Start points add:** if x starts at −1 and h at 2: y at 1.

**Order does not matter:** commutative.

**ROC:** all but 0.
:::remember **Collect equal powers.**
```

### Accumulation (running sum)

A bank balance is the sum of all deposits so far: $y[n] = \sum_{k=-\infty}^{n} x[k]$. Today's balance = yesterday's balance + today's deposit:

$$y[n] - y[n-1] = x[n]$$

Transform with the shift rule: $Y(z) - z^{-1}Y(z) = X(z)$, so

$$Y(z) = \frac{X(z)}{1 - z^{-1}} = \frac{z}{z-1}X(z)$$

That is the same as convolving with $u[n]$ (the step adds up everything before). Check: the running sum of $\delta[n]$ is $u[n]$, and $1\times\dfrac{z}{z-1}$ is indeed the step ✓.

### Initial value theorem

For a **causal** signal ($x[n] = 0$ for $n < 0$):

$$X(z) = x[0] + x[1]z^{-1} + x[2]z^{-2} + \dots$$

Let $z \to \infty$. Every term with $z^{-1}, z^{-2}, \dots$ goes to zero, and only $x[0]$ is left:

$$x[0] = \lim_{z\to\infty} X(z)$$

(Next: $x[1] = \lim_{z\to\infty} z\big(X(z) - x[0]\big)$, by the same trick.)

### Final value theorem

We want $x[\infty]$, the value the signal settles to. Look at the change from one sample to the next, $x[n] - x[n-1]$. By the shift rule its transform is $(1 - z^{-1})X(z)$:

$$(1 - z^{-1})X(z) = \sum_{n=0}^{\infty}\big(x[n] - x[n-1]\big)z^{-n}$$

Now put $z = 1$ (so every $z^{-n} = 1$). The right side becomes a sum of all the changes:

$$(x[0] - 0) + (x[1] - x[0]) + (x[2] - x[1]) + \dots$$

Everything cancels in pairs (like the steps of a staircase adding up to its total height), leaving the last value, $x[\infty]$. And near $z = 1$, $(1 - z^{-1}) = (z-1)/z$ behaves just like $(z - 1)$. So

$$x[\infty] = \lim_{z\to1}(z - 1)X(z)$$

**The condition:** putting $z = 1$ into the sum is allowed only if the sum converges there, which means the signal really does settle. In pole terms: all poles of $(z-1)X(z)$ must be **inside** the unit circle. (An honest note: a full proof of when the limit may be taken is beyond GATE; this is the reason in plain words.)

![x[n] = 2(1 − 0.5^n)u[n] starts at 0 (initial value theorem) and settles at 2 (final value theorem)](fig:ss7-ivt-fvt)

```example Both theorems on one signal
:::given $\given{X(z) = \dfrac{z}{(z-1)(z-0.5)}}$, causal
:::find $\find{x[0]}$ and $\find{x[\infty]}$
:::idea Large z for the start, z = 1 for the end.
:::step Initial value: for large $z$ the top grows like $z$, the bottom like $z^2$
$X(z) \approx \dfrac{z}{z^2} = \dfrac1z \to 0$
:::step So
$x[0] = 0$
:::step Final value: cancel $(z - 1)$
$(z-1)X(z) = \dfrac{z}{z - 0.5}$
:::step Its pole is at 0.5, inside the unit circle, so the theorem may be used. Put $z = 1$
$\dfrac{1}{1 - 0.5} = \dfrac{1}{0.5}$
:::step Divide
$2$
:::answer $\ans{x[0] = 0,\ x[\infty] = 2}$. The picture above shows this very signal: it starts at 0 and climbs to 2 ✓.
:::more **Look at the first page and the last page of the book** without reading the rest.

**Wrong turns**
- x[0] = 1: tops cancelled carelessly.
- (z − 1) forgotten: ∞.
- Used with a pole at 2: gives a number, but the signal grows ✓: the trap.

**x[1]:** z · X(z) at ∞ = 1 ✓ (if x[0] = 0).

**Final value in words:** 2 = height of the step part: residue at z = 1 of X/z · 1 ✓.

**Table: when is the final value allowed?**

| poles | allowed |
|---|---|
| inside | yes: 0 |
| one at z = 1, rest inside | yes |
| z = −1 or on the circle elsewhere | no: swings |
| outside | no |

✓.

**Steady error of digital control loops** is calculated just so.

**Continuous cousin:** lim s X(s), s → 0: here (z − 1)X, z → 1.
:::remember **End: (z − 1)X at z = 1, only if the rest is inside the circle.**
```

```watchout
The final value theorem gives nonsense if the signal does not settle. For $X(z) = \dfrac{z}{z - 2}$, blindly putting $z = 1$ gives $(z-1)X(z) \to 0$, but $2^n$ grows to infinity. Always check the poles of $(z-1)X(z)$ first.
```

Every property is now derived; the list for revision:

```remember
- **Linearity:** $\alpha x_1 + \beta x_2 \leftrightarrow \alpha X_1 + \beta X_2$ (ROC at least the overlap).
- **Time shift:** $x[n - k] \leftrightarrow z^{-k}X(z)$ (delay by $k$).
- **Scaling by $a^n$:** $a^nx[n] \leftrightarrow X(z/a)$ (poles move from $p$ to $ap$).
- **Differentiation:** $nx[n] \leftrightarrow -z\dfrac{dX}{dz}$.
- **Time reversal:** $x[-n] \leftrightarrow X(1/z)$ (ROC turned inside out).
- **Convolution:** $x * h \leftrightarrow X(z)H(z)$.
- **Accumulation:** $\sum_{k\le n}x[k] \leftrightarrow \dfrac{z}{z-1}X(z)$.
- **Initial value:** $x[0] = \lim_{z\to\infty}X(z)$ (causal).
- **Final value:** $x[\infty] = \lim_{z\to1}(z - 1)X(z)$ (if poles of $(z-1)X(z)$ are inside the unit circle).
```

## Inverse z-transform: from $X(z)$ back to $x[n]$

There are three ways. Use the quickest one that works.

### Way 1: by inspection

If $X(z)$ already looks like a table entry, just read it. $X(z) = \dfrac{3z}{z - 0.8}$, $|z| > 0.8$, is $3\,(0.8)^n u[n]$. $X(z) = 2 + z^{-3}$ is $2\delta[n] + \delta[n-3]$ (the labels tell you directly).

### Way 2: partial fractions of $X(z)/z$

Every table entry has a **$z$ on top**: $\dfrac{z}{z - a}$. So we want to break $X(z)$ into pieces of the form $\dfrac{Az}{z - a}$. The trick: first divide $X(z)$ by $z$, break $\dfrac{X(z)}{z}$ into simple pieces $\dfrac{A}{z - a}$, then multiply back by $z$. (If you split $X(z)$ itself you get $\dfrac{A}{z-a}$ with no $z$ on top, which is a delayed sequence: correct, but messier.)

The **cover-up** rule finds each $A$: to get the number over $(z - a)$, cover up that factor and put $z = a$ in what is left.

```example Partial fractions
:::given $\given{X(z) = \dfrac{z}{(z - 1)(z - 0.5)}}$, causal
:::find $\find{x[n]}$
:::idea First divide by z, so that a z is left for the table.
:::step Divide by $z$
$\dfrac{X(z)}{z} = \dfrac{1}{(z - 1)(z - 0.5)} = \dfrac{A}{z - 1} + \dfrac{B}{z - 0.5}$
:::step $A$: cover up $(z - 1)$, put $z = 1$
$\dfrac{1}{1 - 0.5} = \dfrac{1}{0.5} = 2$
:::step $B$: cover up $(z - 0.5)$, put $z = 0.5$
$\dfrac{1}{0.5 - 1} = \dfrac{1}{-0.5} = -2$
:::step Multiply back by $z$
$X(z) = \dfrac{2z}{z - 1} - \dfrac{2z}{z - 0.5}$
:::step Causal, so both terms are right-sided: use Pairs 2 and 3
$x[n] = 2u[n] - 2(0.5)^n u[n]$
:::answer $\ans{x[n] = 2(1 - 0.5^n)u[n]}$ (rises to 2). Checks: $x[0] = 2(1 - 1) = 0$ ✓ (initial value theorem); $x[\infty] = 2$ ✓ (final value theorem).
:::more **Bake a small cake for the table:** the table knows only pieces with a z on top.

**Wrong turns**
- Not divided by z: 1/(z − 1) pieces: gives u[n − 1]: also right, but harder ✓.
- B = +2.
- Left-sided.

**Checks:** x[0] = 0, x[1] = 1, x[2] = 1.5, x[3] = 1.75 ✓ against long division (example 13).

**As a system:** y[n] = 0.5y[n − 1] + step delayed by one: fills up to 2 ✓: digital RC circuit.

**Shortcut for two simple poles:** z/((z − a)(z − b)) ↔ (aⁿ − bⁿ)/(a − b) ✓: (1 − 0.5ⁿ)/0.5: in one line: learn it.

**If top is z²:** ↔ (a^(n+1) − b^(n+1))/(a − b) ✓: one step earlier.

**Fibonacci:** a, b = 1.618, −0.618: just this formula ✓: rabbits by z-transform.
:::remember **X/z, cover-up, times z.**
```

```example Partial fractions, two decaying terms
:::given $\given{X(z) = \dfrac{3z^2 - z}{(z - 0.5)(z - 0.25)}}$, causal
:::find $\find{x[n]}$
:::idea The same way with two decaying ones.
:::step Divide by $z$
$\dfrac{X(z)}{z} = \dfrac{3z - 1}{(z - 0.5)(z - 0.25)}$
:::step $A$: cover up $(z - 0.5)$, put $z = 0.5$; top: $3\times0.5 - 1$
$1.5 - 1 = 0.5$
:::step Bottom: $0.5 - 0.25$
$0.25$
:::step $A = 0.5/0.25$
$A = 2$
:::step $B$: cover up $(z - 0.25)$, put $z = 0.25$; top: $3\times0.25 - 1$
$0.75 - 1 = -0.25$
:::step Bottom: $0.25 - 0.5$
$-0.25$
:::step $B = -0.25/(-0.25)$
$B = 1$
:::step Multiply back by $z$ and read the table
$x[n] = 2(0.5)^n u[n] + (0.25)^n u[n]$
:::answer $\ans{x[n] = [2(0.5)^n + (0.25)^n]u[n]}$. Check: $x[0] = 2 + 1 = 3$, and $\lim_{z\to\infty}X(z) = 3z^2/z^2 = 3$ ✓.
:::more **Two leaking buckets with different holes.**

**Wrong turns**
- Top 3z² − z divided wrongly: 3z − 1 ✓.
- Signs of B.
- A + B not tested: must be 3 = x[0] ✓.

**Check x[1]:** 2 · 0.5 + 0.25 = 1.25; by division: 3z² − z over z² − 0.75z + 0.125: 3, then −1 + 2.25 = 1.25 ✓.

**Final value** 0.

**Sum of all samples:** X(1) = 2/(0.5 · 0.75) = 5.33 = 4 + 1.333 ✓.

**Slow term** 0.5ⁿ rules after a few steps: n = 5: 0.0625 against 0.001.

**With z⁻¹ given:** (3 − z⁻¹)/((1 − 0.5z⁻¹)(1 − 0.25z⁻¹)): cover-up with z⁻¹ = 2: (3 − 2)/(1 − 0.5) = 2 ✓; z⁻¹ = 4: (3 − 4)/(1 − 2) = 1 ✓: many find this way quicker: no dividing by z.
:::remember **Check: x[0] = X at z → ∞.**
```

```example A repeated pole
:::given $\given{X(z) = \dfrac{z}{(z - 0.5)^2}}$, causal
:::find $\find{x[n]}$
:::idea A double pole brings a factor n.
:::step Pair 5 is $\dfrac{az}{(z - a)^2} \leftrightarrow n\,a^n u[n]$; here $a = 0.5$, so we need $0.5z$ on top
$\dfrac{z}{(z-0.5)^2} = 2\times\dfrac{0.5z}{(z - 0.5)^2}$
:::step Read Pair 5
$x[n] = 2n(0.5)^n u[n]$
:::answer $\ans{x[n] = 2n(0.5)^n u[n]}$: 0, 1, 1, 0.75, 0.5, … Check by the initial value theorem: $X \approx z/z^2 \to 0$, so $x[0] = 0$ ✓.
:::more **Two pushes at the same rhythm:** first it rises, then the decay wins.

**Wrong turns**
- n(0.5)ⁿ: factor 1/a forgotten ✓.
- (n + 1)(0.5)ⁿ: this belongs to z²/(z − 0.5)² ✓.
- 2(0.5)ⁿ.

**Another way to write:** n(0.5)^(n−1) ✓: easier to remember: derivative of aⁿ with respect to a: exactly how the pair arises.

**Greatest value:** n = 1 and 2: both 1 ✓.

**Sum:** z = 1: 1/0.25 = 4.

**By convolution:** (0.5)ⁿu * (0.5)ⁿu = (n + 1)(0.5)ⁿ; one step later: n(0.5)^(n−1) ✓.

**Double pole at 1:** n u[n]: the ramp: z/(z − 1)² ✓; on the circle twice → unstable.

**Triple:** n(n − 1)/2 · a^(n−2) ↔ z/(z − a)³ ✓ pattern of Pascal.
:::remember **naⁿ ↔ az/(z − a)².**
```

### Way 3: long division (power series)

Since $X(z) = x[0] + x[1]z^{-1} + x[2]z^{-2} + \dots$, we can simply **divide** the top by the bottom and read the samples off the answer. It does not give a neat formula, but it is the fastest way to get the first few samples, and it needs no factorising. For a causal signal, divide so that the answer comes out in **falling** powers of $z$ ($z^0, z^{-1}, z^{-2}, \dots$).

![Long division of z by z² − 1.5z + 0.5: the quotient z⁻¹ + 1.5z⁻² + 1.75z⁻³ + … lists the samples](fig:ss7-long-division)

```example Long division, one step at a time
:::given $\given{X(z) = \dfrac{z}{(z - 1)(z - 0.5)} = \dfrac{z}{z^2 - 1.5z + 0.5}}$, causal
:::find $\find{x[0], x[1], x[2], x[3]}$
:::idea Ordinary long division gives the samples one by one.
:::step First term of the quotient: $z \div z^2$
$z^{-1}$
:::step Multiply it by the divisor
$z^{-1}(z^2 - 1.5z + 0.5) = z - 1.5 + 0.5z^{-1}$
:::step Subtract from $z$
$z - (z - 1.5 + 0.5z^{-1}) = 1.5 - 0.5z^{-1}$
:::step Next term: $1.5 \div z^2$
$1.5z^{-2}$
:::step Multiply it by the divisor
$1.5z^{-2}(z^2 - 1.5z + 0.5) = 1.5 - 2.25z^{-1} + 0.75z^{-2}$
:::step Subtract
$(-0.5 + 2.25)z^{-1} - 0.75z^{-2} = 1.75z^{-1} - 0.75z^{-2}$
:::step Next term: $1.75z^{-1} \div z^2$
$1.75z^{-3}$
:::step Quotient so far
$X(z) = 0 + z^{-1} + 1.5z^{-2} + 1.75z^{-3} + \dots$
:::answer $\ans{x[0] = 0,\ x[1] = 1,\ x[2] = 1.5,\ x[3] = 1.75}$. Check with the partial-fraction answer $2(1 - 0.5^n)$: $n = 3$ gives $2(1 - 0.125) = 1.75$ ✓.
:::more **Paying out coins one by one:** each step gives one sample.

**Wrong turns**
- First sample taken as x[0] = 1: the first term is z⁻¹: x[0] = 0 ✓.
- Divided in rising powers: gives the left-sided signal ✓: order of the division = choice of the ROC.
- Signs when subtracting.

**Quicker: recursion:** X(z² − 1.5z + 0.5) = z: x[n] = 1.5x[n − 1] − 0.5x[n − 2] with x[1] = 1: 0, 1, 1.5, 1.75, 1.875 ✓: ten seconds: use this always.

**What is it good for?** If only x[3] is asked, or roots are ugly.

**Differences:** 1, 0.5, 0.25: halving: the end is 2 ✓.

**A computer** does just that: a filter program is a long division that never ends.

**Limit:** gives no formula for x[n].
:::remember **Good when only the first few are asked.**
```

For a **left-sided** signal (ROC inside a circle), divide the other way, so the answer comes out in **rising** powers of $z$ ($z^1, z^2, \dots$), which are the samples at $n = -1, -2, \dots$.

```remember
**Inverse z-transform:**
- **Inspection:** match the table directly.
- **Partial fractions of $X(z)/z$:** split, multiply back by $z$; then each $\dfrac{Az}{z - a}$ is $A\,a^n u[n]$ (if the ROC is outside that pole) or $-A\,a^n u[-n-1]$ (if inside).
- **Long division:** divide top by bottom; the number in front of $z^{-n}$ is $x[n]$. Best for "find $x[2]$".
```

## How the exam asks it

```remember
- $X(z) = \sum x[n]z^{-n}$; on the unit circle $z = e^{j\omega}$ it is the DTFT.
- $a^n u[n] \leftrightarrow \dfrac{z}{z - a}$, ROC $|z| > |a|$. The same formula with $|z| < |a|$ is $-a^nu[-n-1]$.
- Delay by $k$ samples: multiply by $z^{-k}$.
- $\delta[n] \leftrightarrow 1$; $u[n] \leftrightarrow z/(z - 1)$; $na^nu[n] \leftrightarrow az/(z-a)^2$.
- Convolution ↔ multiplication: $Y(z) = X(z)H(z)$.
- Initial value: $\lim_{z\to\infty}X(z)$. Final value: $\lim_{z \to 1}(z - 1)X(z)$, only if the signal settles.
- Inverse: partial fractions of $X(z)/z$, or long division for a few samples.
```

```watchout
- $\dfrac{z}{z + 1}$ is $(-1)^nu[n]$, not $u[n]$. The step is $\dfrac{z}{z - 1}$; $\dfrac{1}{z - 1}$ is the step **delayed by one** ($u[n-1]$).
- Do partial fractions on $X(z)/z$, not on $X(z)$, or you lose the $z$ on top.
- The same $X(z)$ is a different signal for a different ROC.
```

**Typical GATE-style question:** The z-transform of x[n] = (0.5)^n u[n] is (A) z/(z − 0.5), |z| > 0.5 (B) z/(z − 0.5), |z| < 0.5 (C) 1/(z − 0.5) (D) z/(z + 0.5). Answer: (A)
