## The story of this lesson

After sampling, a signal is just a list of numbers $x[n]$. Music on a phone, readings from a sensor, the samples of a power-line voltage taken by a digital relay: all lists of numbers. We still want to ask the old question of Chapter 4: **which frequencies are inside, and how much of each?** A prism splits white light into colours; we want a "prism" for a list of numbers.

That prism is the **discrete-time Fourier transform (DTFT)**. It has one big difference from the continuous Fourier transform: **its spectrum always repeats every $2\pi$**. In this lesson we will not just accept that; we will see exactly why, and why it is the same fact as "sampling repeats the spectrum" from lesson 1.

## From samples to a spectrum: the DTFT, derived

In lesson 1 we wrote the sampled signal as a row of spikes:

$$x_s(t) = \sum_{n}x[n]\,\delta(t - nT_s)$$

Take its Fourier transform. A single spike $\delta(t - nT_s)$ at time $nT_s$ has transform $e^{-j2\pi fnT_s}$ (Chapter 4: an impulse has a flat spectrum, and a delay of $nT_s$ multiplies by $e^{-j2\pi fnT_s}$). So

$$X_s(f) = \sum_{n}x[n]\,e^{-j2\pi fnT_s}$$

Notice that $f$ and $T_s$ only ever appear together, as $2\pi fT_s$. Give that product its own name:

$$\omega = 2\pi fT_s = \frac{2\pi f}{f_s}$$

Then the spectrum depends only on the numbers $x[n]$ and on $\omega$:

```formula
**DTFT:**
$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty}x[n]\,e^{-j\omega n}$$
```

Read it like the continuous transform: to find how much of frequency $\omega$ is in $x[n]$, multiply each sample by $e^{-j\omega n}$ and **add** (a sum, because there are only samples; no integral).

```definition
**Digital frequency** $\omega$: the angle a sinusoid turns through **from one sample to the next**. Unit: **radians per sample**.
$$\omega = 2\pi\frac{f}{f_s}$$
where $f$ is the analog frequency (Hz) and $f_s$ the sampling rate (Hz).
Example: a 1 kHz tone sampled at 8 kHz has $\omega = 2\pi\times1/8 = \pi/4$ rad/sample: 8 samples per cycle.
```

Why write $X(e^{j\omega})$ and not just $X(\omega)$? Because $\omega$ only enters through $e^{j\omega}$ (the sum has $e^{-j\omega n} = (e^{j\omega})^{-n}$). The notation keeps reminding us of that, and in Chapter 7 it will link the DTFT to the z-transform.

## Why the DTFT repeats every 2π

Change $\omega$ to $\omega + 2\pi$ and look at one term of the sum:

$$e^{-j(\omega + 2\pi)n} = e^{-j\omega n}\cdot e^{-j2\pi n}$$

Now $n$ is a **whole number**, so $e^{-j2\pi n}$ is $n$ full turns around the circle, which lands back at 1. So

$$e^{-j(\omega + 2\pi)n} = e^{-j\omega n}$$

Every term of the sum is unchanged, so the whole sum is unchanged:

```formula
$$X(e^{j(\omega + 2\pi)}) = X(e^{j\omega})$$
The DTFT is **periodic in $\omega$ with period $2\pi$**. All the information is in one period, usually $-\pi < \omega \le \pi$.
```

Why doesn't the continuous Fourier transform repeat? There time $t$ is any real number, and $e^{-j2\pi t}$ is **not** 1 for $t = 0.3$, say. Only because $n$ jumps in whole steps does the extra $2\pi$ vanish.

**The same fact seen from lesson 1.** Sampling made copies of the spectrum every $f_s$ Hz. Put $f = f_s$ into $\omega = 2\pi f/f_s$: you get $\omega = 2\pi$. So "copies every $f_s$" in hertz is exactly "repeats every $2\pi$" in $\omega$. One fact, two units.

![The DTFT magnitude repeats every 2π. One period from −π to π (shaded) holds everything](fig:ss6-dtft-periodic)

A helpful picture: $e^{j\omega}$ is a point on a circle of radius 1. As $\omega$ grows from 0 to $2\pi$, the point goes once around the circle and comes back to where it started. Going round again gives the same points, so the same spectrum. Think of a clock hand: 2 o'clock and 14 o'clock point the same way.

![The point e^(jω) on the unit circle: ω = 0 is the lowest frequency, ω = π the highest; going once round is 2π](fig:ss6-unit-circle)

### Why π is the highest frequency

Look at $\cos(\omega n)$ for a few values of $\omega$:

- $\omega = 0$: $\cos(0) = 1$ for every $n$. A constant: **no change at all**. The lowest frequency.
- $\omega = \pi/4$: 8 samples per cycle, a slow wave.
- $\omega = \pi$: $\cos(\pi n) = (-1)^n = 1, -1, 1, -1, \dots$ The value **flips at every sample**. Nothing can change faster than that.

![cos(ωn) for ω = 0, π/4 and π: from no change at all to a flip at every sample](fig:ss6-low-high)

What about $\omega$ between $\pi$ and $2\pi$? Using $\cos(2\pi n - \theta) = \cos\theta$ (whole turns do not count):

$$\cos((2\pi - \omega)n) = \cos(2\pi n - \omega n) = \cos(\omega n)$$

So $\omega = 1.8\pi$ gives the **same samples** as $\omega = 0.2\pi$. A frequency above $\pi$ looks like a lower one. This is aliasing again (lesson 1), seen in digital units: $\omega = \pi$ is $f = f_s/2$, the folding frequency.

```remember
- The DTFT is **periodic with period $2\pi$** (because $e^{-j(\omega + 2\pi)n} = e^{-j\omega n}$ for whole $n$).
- $\omega = 0$ is the lowest frequency; $\omega = \pi$ is the **highest** frequency a discrete signal can have ($(-1)^n$).
- Digital and analog frequency: $\omega = 2\pi f/f_s$. So $\omega = \pi$ is $f = f_s/2$, and $\omega = 2\pi$ is $f = f_s$.
```

```example Digital frequency and its alias
:::given $\given{x(t) = \cos(2\pi\times900t)}$ sampled at $\given{f_s = 1000\ \text{Hz}}$
:::find $\find{\omega}$, and the lowest frequency with the same samples
:::idea Frequency is now counted per sample, and past π it folds back.
:::step $\omega = 2\pi f/f_s$
$2\pi\times900/1000 = 1.8\pi$ rad/sample
:::step It is above $\pi$, so use $2\pi - \omega$
$2\pi - 1.8\pi = 0.2\pi$ rad/sample
:::step Back to hertz: $f = \omega f_s/2\pi$
$0.2\pi\times1000/2\pi = 100$ Hz
:::answer $\ans{\omega = 1.8\pi,\ \text{same samples as } 0.2\pi \ (100\ \text{Hz})}$. Check with lesson 1's rule: $|900 - 1000| = 100$ Hz ✓.
:::more **A clock hand photographed each 54 minutes:** it seems to go 6 minutes backward.

**Wrong turns**
- 0.9π: factor 2 forgotten.
- 1.8π left as "highest frequency": in discrete time π is the fastest ✓.
- −0.2π and 0.2π thought different: for a cosine the same.

**Highest possible:** ω = π: +1, −1, +1: f_s/2 ✓.

**Table**

| f (at 1000 Hz) | ω |
|---|---|
| 0 | 0 |
| 250 | π/2 |
| 500 | π |
| 900 | 1.8π = 0.2π |
| 1000 | 2π = 0 |

✓.

**Is it periodic?** ω/2π = 0.1: a fraction: yes: 10 samples; cos(n) never ✓: a well-liked MCQ.

**The original 900 Hz** cannot be won back: information is lost when sampling, not later.

**Spectrum of each discrete signal** repeats every 2π: draw only −π to π.
:::remember **ω = 2πf/f_s; above π take 2π − ω.**
```

## Getting x[n] back: the inverse DTFT

Since $X(e^{j\omega})$ repeats every $2\pi$, it is a periodic function of $\omega$, and the sum $\sum x[n]e^{-j\omega n}$ is exactly its Fourier series (Chapter 3), with $x[n]$ playing the part of the coefficients. So we find $x[n]$ the way we found Fourier coefficients: multiply by $e^{j\omega m}$ and integrate over one period.

$$\int_{-\pi}^{\pi}X(e^{j\omega})\,e^{j\omega m}\,d\omega = \sum_{n}x[n]\int_{-\pi}^{\pi}e^{j\omega(m - n)}\,d\omega$$

The inner integral is the key:
- If $n = m$: the integrand is $e^0 = 1$, and the integral is $2\pi$.
- If $n \ne m$: $e^{j\omega(m - n)}$ goes round the circle a whole number of times; its ups and downs cancel, and the integral is $0$.

So only the term $n = m$ survives, giving $2\pi\,x[m]$. Divide by $2\pi$:

```formula
**Inverse DTFT:**
$$x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi}X(e^{j\omega})\,e^{j\omega n}\,d\omega$$
**Existence:** the DTFT sum settles to a finite value if $\sum_n|x[n]| < \infty$ (absolutely summable). Then (Chapter 7) it equals the z-transform on the unit circle: $X(e^{j\omega}) = X(z)|_{z = e^{j\omega}}$, so the ROC of $X(z)$ must include the unit circle.
```

The integral runs over only one period, $-\pi$ to $\pi$, not over all frequencies. That is the second difference from the continuous transform.

## Standard pairs, derived

**1. Unit impulse.** $\delta[n]$ is 1 at $n = 0$ and 0 elsewhere. In the sum, only $n = 0$ survives:
$$X(e^{j\omega}) = 1\cdot e^{0} = 1$$
A single click holds every frequency equally. For a click at $n = k$, only $n = k$ survives: $\delta[n - k] \leftrightarrow e^{-j\omega k}$.

**2. Decaying exponential $a^nu[n]$.** Here $u[n]$ is the unit step (1 for $n \ge 0$, 0 before), and $a$ is a number with $|a| < 1$, for example $a = 0.5$ gives $1, 0.5, 0.25, \dots$ Put it in the sum; terms before $n = 0$ are zero:

$$X(e^{j\omega}) = \sum_{n=0}^{\infty}a^ne^{-j\omega n} = \sum_{n=0}^{\infty}(ae^{-j\omega})^n$$

This is a geometric series $1 + r + r^2 + \dots$ with ratio $r = ae^{-j\omega}$. It adds up to $1/(1 - r)$ when $|r| < 1$, and $|r| = |a|$, so we need $|a| < 1$:

$$a^nu[n] \leftrightarrow \frac{1}{1 - ae^{-j\omega}}, \qquad |a| < 1$$

(For $|a| \ge 1$ the samples do not die out, the sum blows up, and there is no DTFT.)

Its size at the two ends of the band tells its character:
- At $\omega = 0$: $e^0 = 1$, so $X = \dfrac{1}{1 - a}$.
- At $\omega = \pi$: $e^{-j\pi} = -1$, so $X = \dfrac{1}{1 + a}$.

For $a = 0.5$: $2$ at $\omega = 0$ and $0.67$ at $\omega = \pi$. Big at low frequency, small at high: a **low-pass** shape. For $a = -0.5$ the two swap ($0.67$ and $2$): **high-pass**. That makes sense: $(-0.5)^n$ flips sign every sample, so it is made mostly of fast changes.

![|X| of aⁿu[n] over one period: a = 0.5 is low-pass (peak 2 at ω = 0); a = −0.5 is high-pass (peak 2 at ω = ±π)](fig:ss6-anu-mag)

**3. Rectangular sequence.** Let $x[n] = 1$ for $n = 0, 1, \dots, N - 1$ ($N$ ones in a row) and 0 elsewhere. The sum is a **finite** geometric series of $N$ terms with ratio $r = e^{-j\omega}$:

$$X(e^{j\omega}) = \sum_{n=0}^{N-1}e^{-j\omega n} = \frac{1 - e^{-j\omega N}}{1 - e^{-j\omega}}$$

To see its size, take out half of each power. The top is $e^{-j\omega N/2}(e^{j\omega N/2} - e^{-j\omega N/2}) = e^{-j\omega N/2}\cdot2j\sin(\omega N/2)$. The bottom is, in the same way, $e^{-j\omega/2}\cdot2j\sin(\omega/2)$. Divide:

$$X(e^{j\omega}) = e^{-j\omega(N-1)/2}\,\frac{\sin(N\omega/2)}{\sin(\omega/2)}$$

- At $\omega = 0$, adding $N$ ones gives $X = N$ (the formula gives 0/0 there; going back to the sum is quicker).
- It is **zero** wherever $\sin(N\omega/2) = 0$ but $\omega \ne 0$: at $\omega = 2\pi k/N$, $k = 1, 2, \dots$
- The front factor $e^{-j\omega(N-1)/2}$ is a pure delay of $(N-1)/2$ samples: the middle of the block. Its phase is a straight line (**linear phase**).

This is the discrete cousin of "rectangle in time, sinc in frequency" from Chapter 4. Because it repeats every $2\pi$ it is sometimes called a periodic sinc.

![A block of N = 5 ones and its DTFT magnitude: peak 5 at ω = 0, zeros at multiples of 2π/5](fig:ss6-rect-seq)

**4. A complex tone.** Which $X$ gives $x[n] = e^{j\omega_0n}$? Try a spike, $X(e^{j\omega}) = 2\pi\delta(\omega - \omega_0)$ in $-\pi$ to $\pi$, repeated every $2\pi$. The inverse DTFT gives $\frac{1}{2\pi}\cdot2\pi\cdot e^{j\omega_0n} = e^{j\omega_0n}$ ✓. With $\omega_0 = 0$: the constant $1 \leftrightarrow 2\pi\delta(\omega)$ (repeated every $2\pi$). A pure tone has all its energy at one frequency.

```formula
| $x[n]$ | $X(e^{j\omega})$ | Reason |
|---|---|---|
| $\delta[n]$ | $1$ | only $n = 0$ in the sum |
| $\delta[n - k]$ | $e^{-j\omega k}$ | only $n = k$ in the sum |
| $a^nu[n]$, $\lvert a\rvert < 1$ | $\dfrac{1}{1 - ae^{-j\omega}}$ | infinite geometric series |
| $1$ for $0 \le n \le N-1$ | $e^{-j\omega(N-1)/2}\dfrac{\sin(N\omega/2)}{\sin(\omega/2)}$ | finite geometric series |
| $e^{j\omega_0n}$ | $2\pi\delta(\omega - \omega_0)$, repeated every $2\pi$ | inverse DTFT of a spike |
```

```example DTFT of a short sequence
:::given $\given{x[n] = \{1, 2, 1\}}$ at $n = -1, 0, 1$
:::find $\find{X(e^{j\omega})}$, its value at $\omega = 0$ and $\omega = \pi$
:::idea One term for each sample.
:::step One term per sample, $x[n]e^{-j\omega n}$
$1\cdot e^{j\omega} + 2\cdot e^{0} + 1\cdot e^{-j\omega}$
:::step $e^{j\omega} + e^{-j\omega} = 2\cos\omega$
$X(e^{j\omega}) = 2 + 2\cos\omega$
:::step At $\omega = 0$: $\cos 0 = 1$
$2 + 2 = 4$
:::step At $\omega = \pi$: $\cos\pi = -1$
$2 - 2 = 0$
:::answer $\ans{X(e^{j\omega}) = 2 + 2\cos\omega}$; $\ans{4}$ at $\omega = 0$, $\ans{0}$ at $\omega = \pi$. Checks: at $\omega = 0$ the DTFT is just the sum of samples, $1 + 2 + 1 = 4$ ✓; at $\omega = \pi$ it is the alternating sum $1 - 2 + 1 = 0$ ✓. The result is real because the sequence is symmetric about $n = 0$.
:::more **A small choir of three: one word from each.**

**Wrong turns**
- e^(−jω) for n = −1: sign: n = −1 gives e^(+jω) ✓.
- 4 cos ω.
- Value at π: 4.

**Real and even in time → real and even in frequency** ✓ as in the continuous case.

**Shifted to n = 0, 1, 2:** (2 + 2 cos ω)e^(−jω): same size, linear phase ✓.

**As a square:** (1 + e^(−jω))² shifted: 4 cos²(ω/2) ✓: two averagers in a row (example 4).

**Middle value:** x[0] = 2 = mean of X over a period ✓: (1/2π)∫X dω: often asked without calculating X.

**Parseval:** 1 + 4 + 1 = 6 = (1/2π)∫|X|² = 4 + 2 ✓.

**Filter view:** low-pass with zero at π, never negative: smoothing without ringing: used for images.
:::remember **ω = 0: sum. ω = π: sum with changing signs.**
```

## Key properties, each derived

Each property comes from changing the sum in one small way.

**Linearity.** The sum of $ax_1[n] + bx_2[n]$ splits into $aX_1 + bX_2$. Nothing to prove beyond that.

**Time shift.** For $x[n - k]$, put $m = n - k$, so $n = m + k$:
$$\sum_n x[n - k]e^{-j\omega n} = \sum_m x[m]e^{-j\omega(m + k)} = e^{-j\omega k}X(e^{j\omega})$$
A delay of $k$ samples changes no size, only adds a phase $-\omega k$ that grows in a straight line with $\omega$ (**linear phase**).

**Frequency shift (modulation).** Multiply by $e^{j\omega_0n}$:
$$\sum_n x[n]e^{j\omega_0n}e^{-j\omega n} = \sum_n x[n]e^{-j(\omega - \omega_0)n} = X(e^{j(\omega - \omega_0)})$$
The whole spectrum slides by $\omega_0$. A neat case: $(-1)^n = e^{j\pi n}$, so $(-1)^nx[n]$ slides the spectrum by $\pi$, turning low-pass into high-pass. That is exactly why $(-0.5)^nu[n]$ was the high-pass mirror of $(0.5)^nu[n]$.

**Time reversal.** For $x[-n]$, put $m = -n$: $\sum_m x[m]e^{j\omega m} = X(e^{-j\omega})$.

**Convolution.** The output of an LTI system is $y[n] = \sum_k x[k]h[n - k]$ (Chapter 2). Its DTFT is
$$Y = \sum_n\sum_k x[k]h[n - k]e^{-j\omega n}$$
Put $m = n - k$ and split $e^{-j\omega n} = e^{-j\omega k}e^{-j\omega m}$:
$$Y = \sum_k x[k]e^{-j\omega k}\sum_m h[m]e^{-j\omega m} = X(e^{j\omega})H(e^{j\omega})$$
**Convolution in time becomes multiplication in frequency**, just as in Chapter 4.

**Multiplying by $n$.** Differentiate the DTFT sum with respect to $\omega$: each term gives $(-jn)x[n]e^{-j\omega n}$. So $nx[n] \leftrightarrow j\,\dfrac{dX}{d\omega}$.

**Real signals.** If every $x[n]$ is real, replacing $\omega$ by $-\omega$ just conjugates each term, so $X(e^{-j\omega}) = X^*(e^{j\omega})$. Hence $|X|$ is **even** and the phase is **odd**: we only need to plot $0$ to $\pi$.

**Special values.** Put $\omega = 0$: $X(e^{j0}) = \sum x[n]$. Put $\omega = \pi$: $X(e^{j\pi}) = \sum(-1)^nx[n]$. Put $n = 0$ in the inverse: $x[0] = \frac{1}{2\pi}\int_{-\pi}^{\pi}X\,d\omega$ (the average height of the spectrum over one period).

**Parseval (energy).** Write $\sum|x[n]|^2 = \sum x[n]x^*[n]$, replace $x^*[n]$ by the conjugate of the inverse DTFT, and swap the sum and the integral. The sum becomes $X$ itself, leaving $\frac{1}{2\pi}\int X^*X\,d\omega$. Energy counted sample by sample equals energy counted frequency by frequency.

```formula
| Property | Time | Frequency |
|---|---|---|
| Time shift | $x[n - k]$ | $e^{-j\omega k}X(e^{j\omega})$ |
| Frequency shift | $e^{j\omega_0n}x[n]$ | $X(e^{j(\omega - \omega_0)})$ |
| Time reversal | $x[-n]$ | $X(e^{-j\omega})$ |
| Convolution | $x[n] * h[n]$ | $X(e^{j\omega})H(e^{j\omega})$ |
| Multiply by $n$ | $nx[n]$ | $j\,dX/d\omega$ |
| Real $x[n]$ | | $X(e^{-j\omega}) = X^*(e^{j\omega})$ |

**Parseval:** $\displaystyle\sum_n|x[n]|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi}|X(e^{j\omega})|^2d\omega$. **Values:** $X(e^{j0}) = \sum x[n]$; $X(e^{j\pi}) = \sum(-1)^nx[n]$; $x[0] = \frac{1}{2\pi}\int_{-\pi}^{\pi}X\,d\omega$.
```

```example Using the shift property
:::given $\given{x[n] = (0.5)^{n-2}u[n - 2]}$
:::find $\find{X(e^{j\omega})}$
:::idea A delay only turns the angle.
:::step It is $(0.5)^nu[n]$ delayed by $k = 2$ samples. Transform of the undelayed one
$\dfrac{1}{1 - 0.5e^{-j\omega}}$
:::step A delay of 2 multiplies by $e^{-j\omega k}$ with $k = 2$
$e^{-j2\omega}$
:::answer $\ans{X(e^{j\omega}) = \dfrac{e^{-j2\omega}}{1 - 0.5e^{-j\omega}}}$. Sense check: the size is the same as for $(0.5)^nu[n]$ (a delay never changes size), $|X| = 2$ at $\omega = 0$ ✓.
:::more **The same letter, two days later in the post.**

**Wrong turns**
- 0.25 in front: that would be (0.5)ⁿu[n − 2] ✓: this trap is the real question: compare exponent and step.
- e^(+j2ω).
- e^(−jω/2).

**The twin:** (0.5)ⁿu[n − 2] = 0.25 · (0.5)^(n−2)u[n − 2]: 0.25 e^(−j2ω)/(1 − 0.5e^(−jω)) ✓.

**Size at ω = π:** 1/1.5 = 0.667; low-pass.

**Phase:** −2ω more; group delay + 2 samples ✓.

**Table of properties**

| time | frequency |
|---|---|
| x[n − k] | e^(−jωk) X |
| e^(jω₀n)x[n] | X(ω − ω₀) |
| x[−n] | X(−ω) |
| n x[n] | j dX/dω |

✓.

**(−1)ⁿx[n]:** shift by π: low-pass becomes high-pass ✓: one-mark question.

**Sum of all samples:** X(0) = 2: 1/(1 − 0.5) ✓.
:::remember **k samples → e^(−jωk).**
```

## Frequency response of discrete systems

Why do we care about the DTFT of $h[n]$? Feed an LTI system with impulse response $h[n]$ a pure tone $x[n] = e^{j\omega n}$. By the convolution sum,

$$y[n] = \sum_k h[k]\,e^{j\omega(n - k)} = e^{j\omega n}\sum_k h[k]e^{-j\omega k} = H(e^{j\omega})\,e^{j\omega n}$$

The tone comes out as **the same tone**, only multiplied by the number $H(e^{j\omega})$, the DTFT of $h[n]$. Like a singer's note passing through a wall: the pitch stays, only the loudness and timing change. For a real cosine the result is:

```formula
**Frequency response** $H(e^{j\omega}) = \sum_n h[n]e^{-j\omega n}$ (the DTFT of the impulse response).
$$\cos(\omega_0n) \;\to\; |H(e^{j\omega_0})|\,\cos\big(\omega_0n + \angle H(e^{j\omega_0})\big)$$
The size is scaled by $|H|$ and the phase shifted by $\angle H$.
```

### The two-point averager and the difference

```example Two-point averager
:::given $\given{h[n] = \{1, 1\}}$ at $n = 0, 1$, i.e. $y[n] = x[n] + x[n-1]$
:::find $\find{|H(e^{j\omega})|}$ and the phase
:::idea Take out half the delay, and a cosine is left.
:::step DTFT, one term per sample
$H(e^{j\omega}) = 1 + e^{-j\omega}$
:::step Take $e^{-j\omega/2}$ out of both terms
$e^{-j\omega/2}(e^{j\omega/2} + e^{-j\omega/2})$
:::step $e^{j\theta} + e^{-j\theta} = 2\cos\theta$
$2\cos(\omega/2)\,e^{-j\omega/2}$
:::step $|H|$ at $\omega = 0$: $2\cos 0$
$2$
:::step $|H|$ at $\omega = \pi$: $2\cos(\pi/2)$
$0$
:::answer $\ans{|H| = 2|\cos(\omega/2)|}$: a **cosine-shaped low-pass**, with linear phase $-\omega/2$ (a delay of half a sample, the middle of the two points). Sense check: adding two neighbours doubles a constant, and cancels $1, -1, 1, -1$ completely ✓.
:::more **Two neighbours vote:** when they agree the sum doubles, when they always contradict it is zero.

**Wrong turns**
- 1 + cos ω.
- |H| at π = 2.
- Phase −ω.

**By squares:** |H|² = (1 + cos ω)² + sin²ω = 2 + 2 cos ω = 4 cos²(ω/2) ✓ second way.

**Half-power frequency:** cos(ω/2) = 0.707: ω = π/2 ✓: a quarter of the sampling rate.

**The brother y = x[n] − x[n − 1]:** 2|sin(ω/2)|: high-pass: kills dc ✓: the same picture mirrored.

**With 1/2 in front:** gain 1 at dc: true average.

**Linear phase** = symmetrical coefficients ✓: all tones are delayed by half a sample: the shape stays.

**At f_s = 100 Hz:** zero at 50 Hz: kills mains hum with one addition! ✓ practice: sample at 100 Hz, add neighbours.

**FIR, always stable.**
:::remember **|H| = 2|cos(ω/2)|: low-pass.**
```

Change the plus to a minus: $h[n] = \{1, -1\}$, $y[n] = x[n] - x[n-1]$. The same steps give $1 - e^{-j\omega} = e^{-j\omega/2}(e^{j\omega/2} - e^{-j\omega/2}) = 2j\sin(\omega/2)e^{-j\omega/2}$, so $|H| = 2|\sin(\omega/2)|$: zero at $\omega = 0$ and 2 at $\omega = \pi$. A difference kills a constant and doubles a flip-flop: **high-pass**.

![Two-point averager (sum, low-pass, cosine shape) and two-point difference (high-pass, sine shape) over 0 to π](fig:ss6-two-point)

```example A tone through the averager
:::given $\given{y[n] = x[n] + x[n-1]}$, input $\given{x[n] = \cos(\pi n/2)}$
:::find $\find{y[n]}$
:::idea The tone goes through; only size and angle change.
:::step Here $\omega_0 = \pi/2$. Size: $2\cos(\omega_0/2) = 2\cos(\pi/4)$
$2\times0.707 = 1.414 = \sqrt2$
:::step Phase: $-\omega_0/2$
$-\pi/4$
:::step Output = size × cosine with the phase added
$y[n] = \sqrt2\cos(\pi n/2 - \pi/4)$
:::answer $\ans{y[n] = \sqrt2\cos(\pi n/2 - \pi/4)}$. Check at $n = 0$ directly: $x[0] + x[-1] = \cos 0 + \cos(-\pi/2) = 1 + 0 = 1$; formula: $\sqrt2\cos(-\pi/4) = \sqrt2\times0.707 = 1$ ✓.
:::more **A traveller through a gate:** same person, slightly bigger, a little later.

**Wrong turns**
- New frequency.
- cos(π/4) with the full angle: 2 cos(π/2) = 0.
- + π/4.

**Table by hand:** x: 1, 0, −1, 0: y: 1, 1, −1, −1 ✓: √2 cos at −45°, +45°, 135°: 1, 1, −1 ✓.

**Only valid if the tone runs since ever:** with x[n]u[n] there is a start effect of one sample (FIR length − 1) ✓.

**Two tones:** each by its own H, then add.

**Constant 3 added:** + 6 (H(0) = 2) ✓.

**The same with ω₀ = π:** 0; ω₀ = 0: 2.

**Continuous relative:** y = |H| cos(ω₀t + ∠H) ✓ no new thought.

**GATE's favourite:** given difference equation, given cos: find size and phase: 90 seconds.
:::remember **Put ω₀ into H.**
```

### The M-point moving average

A **moving average** smooths a signal by averaging the latest $M$ samples, as a stock-market chart smooths daily prices with a 5-day average:

$$y[n] = \frac1M\big(x[n] + x[n-1] + \dots + x[n - M + 1]\big)$$

Its impulse response is $\frac1M$ times a block of $M$ ones, so the rectangular-sequence pair gives at once

$$H(e^{j\omega}) = \frac1M\,e^{-j\omega(M-1)/2}\,\frac{\sin(M\omega/2)}{\sin(\omega/2)}$$

It is 1 at $\omega = 0$ (a constant passes unchanged), falls with frequency (low-pass), and is **exactly zero at $\omega = 2\pi k/M$**. A tone with exactly $M/k$ samples per cycle is wiped out, because its $M$ values add to zero, like three-phase currents adding to zero.

![Magnitude of the M-point moving average for M = 2, 4 and 8: all start at 1; the larger M, the narrower the pass band; zeros at multiples of 2π/M](fig:ss6-moving-avg)

```example A three-point average removes a tone
:::given Centred average $\given{y[n] = \tfrac13(x[n+1] + x[n] + x[n-1])}$, input $\given{x[n] = \cos(2\pi n/3)}$
:::find $\find{H(e^{j\omega})}$ and $\find{y[n]}$
:::idea Three samples in one turn add up to zero, so the average of three kills this tone.
:::step DTFT of $h = \{1/3, 1/3, 1/3\}$ at $n = -1, 0, 1$
$\tfrac13(e^{j\omega} + 1 + e^{-j\omega})$
:::step $e^{j\omega} + e^{-j\omega} = 2\cos\omega$
$H = \tfrac13(1 + 2\cos\omega)$
:::step At $\omega = 2\pi/3$: $\cos(2\pi/3) = -0.5$
$\tfrac13(1 + 2\times(-0.5)) = \tfrac13(1 - 1) = 0$
:::answer $\ans{H = \tfrac13(1 + 2\cos\omega),\ y[n] = 0}$. Check by hand: the input runs $1, -0.5, -0.5, 1, -0.5, -0.5, \dots$ and any three neighbours add to $1 - 0.5 - 0.5 = 0$ ✓.
:::more **A round table of three:** whoever sits evenly around is balanced out.

**Wrong turns**
- 1/3.
- cos(2π/3) = +0.5.
- "Average is a low-pass, so it only weakens."

**General:** a mean over N samples kills all tones with N samples per period and their multiples ✓: 2π/N, 4π/N and so on.

**Practice:** mains hum 50 Hz sampled at 1000 Hz: mean over 20 samples: hum gone ✓: digital voltmeters integrate exactly 20 ms for this reason: link to measurements.

**Negative values:** at ω = π: (1 − 2)/3 = −⅓: sign turned: 180° phase ✓.

**General size:** |sin(Nω/2)/(N sin(ω/2))|: N = 3: at 2π/3: sin π = 0 ✓.

**Non-causal** because of x[n + 1]; delayed by one it can be built, phase −ω.

**Other choice for only one tone:** 1 − 2 cos ω₀ z⁻¹ + z⁻²: for 2π/3: 1 + z⁻¹ + z⁻² ✓ the same three ones!
:::remember **H = ⅓(1 + 2 cos ω).**
```

### A first-order feedback system

Now a system that uses its own past output: $y[n] = a\,y[n-1] + x[n]$, with $|a| < 1$. (A bank account: this month's balance is $a$ times last month's plus this month's deposit.) Put in $x[n] = e^{j\omega n}$ and expect $y[n] = He^{j\omega n}$; then $y[n-1] = He^{j\omega(n-1)} = He^{j\omega n}e^{-j\omega}$:

$$He^{j\omega n} = a\,He^{j\omega n}e^{-j\omega} + e^{j\omega n}$$

Divide by $e^{j\omega n}$ and collect $H$: $H(1 - ae^{-j\omega}) = 1$, so

$$H(e^{j\omega}) = \frac{1}{1 - ae^{-j\omega}}$$

the same as the DTFT of $a^nu[n]$ (which is its impulse response). With $a = 0.9$ it is a strong low-pass: $1/(1 - 0.9) = 10$ at $\omega = 0$ and $1/1.9 = 0.53$ at $\omega = \pi$.

### Reading the response from poles and zeros

Chapter 7 will place the **poles** (where $H$ blows up) and **zeros** (where $H$ is zero) of a system on the $z$-plane. The frequency $\omega$ is the point $e^{j\omega}$ on the unit circle (the picture above): $\omega = 0$ is the point $z = 1$, $\omega = \pi$ is $z = -1$. As the point walks round the circle, $|H|$ rises when it passes **close to a pole** and dips when it passes **close to a zero**. For $1/(1 - 0.9e^{-j\omega})$ the pole is at $z = 0.9$, right next to $z = 1$, hence the low-pass peak at $\omega = 0$.

```remember
- $\{1, 1\}$ (sum, average) → $2|\cos(\omega/2)|$: **low-pass**, linear phase $-\omega/2$.
- $\{1, -1\}$ (difference) → $2|\sin(\omega/2)|$: **high-pass**.
- $M$-point moving average: low-pass, zeros at $\omega = 2\pi k/M$.
- Poles near $z = 1$ (and zeros near $z = -1$) → **low-pass**; poles near $z = -1$ → **high-pass**; poles near $e^{\pm j\omega_0}$ → **band-pass** around $\omega_0$.
```

## What a computer still cannot do

The DTFT needs **all** the samples (often infinitely many) and gives a smooth curve in $\omega$ (infinitely many values). A computer has neither. Lesson 3 fixes both problems: take a block of $N$ samples, and work out the DTFT at only $N$ evenly spaced frequencies. That is the **DFT**, and its fast method is the **FFT**.

## How the exam asks it

```remember
- DTFT $X(e^{j\omega}) = \sum x[n]e^{-j\omega n}$ is **periodic with period $2\pi$**; inverse integrates over one period with $\frac{1}{2\pi}$.
- $\omega = 2\pi f/f_s$ in rad/sample; $\omega = \pi$ ($f_s/2$) is the highest frequency.
- $a^nu[n] \leftrightarrow \dfrac{1}{1 - ae^{-j\omega}}$ for $|a| < 1$: low-pass for $a > 0$, high-pass for $a < 0$.
- Block of $N$ ones ↔ $\dfrac{\sin(N\omega/2)}{\sin(\omega/2)}$ with linear phase; value $N$ at $\omega = 0$, zeros at $2\pi k/N$.
- $X(e^{j0}) = \sum x[n]$; $X(e^{j\pi}) = \sum(-1)^nx[n]$.
- Frequency response = DTFT of $h[n]$; a cosine comes out as $|H|\cos(\omega n + \angle H)$.
```

```watchout
- The **continuous** Fourier transform is not periodic; only the DTFT is.
- The DTFT of $a^nu[n]$ exists only for $|a| < 1$.
- A delay changes only the phase, never $|X|$.
- Do not mix rad/s and rad/sample: $\omega$ here is per **sample**, and $\pi$ rad/sample means $f_s/2$.
```

**Typical GATE-style question:** The DTFT of any discrete-time sequence is periodic with period (A) π (B) 2π (C) N (D) 1. Answer: (B), because $e^{-j(\omega + 2\pi)n} = e^{-j\omega n}$ for every whole number $n$.
