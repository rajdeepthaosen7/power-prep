## The story of this lesson

The DTFT of lesson 2 is a beautiful idea, but a computer cannot actually work it out. It has two problems:

1. **Too many samples.** The DTFT sum runs over all $n$, from $-\infty$ to $\infty$. A computer can only hold a finite block of samples, say one second of sound.
2. **Too many frequencies.** The DTFT is a smooth curve in $\omega$, with a value at every one of infinitely many frequencies. A computer can only store a finite list of numbers.

The **discrete Fourier transform (DFT)** fixes both problems in the simplest way: **take $N$ samples, and find the DTFT at only $N$ evenly spaced frequencies.** Every spectrum analyser, every phone's music equaliser, and every digital relay measuring harmonics on a power line does exactly this, using a fast method called the **FFT**.

## The DFT: samples of the DTFT

Take a block of $N$ samples, $x[0], x[1], \dots, x[N-1]$, and treat everything outside the block as zero. Its DTFT (lesson 2) is a finite sum:

$$X(e^{j\omega}) = \sum_{n=0}^{N-1}x[n]\,e^{-j\omega n}$$

This curve repeats every $2\pi$, so one period, $0$ to $2\pi$, holds everything. Cut that period into $N$ equal steps and keep the curve's value only at the step points:

$$\omega_k = \frac{2\pi k}{N}, \qquad k = 0, 1, \dots, N - 1$$

Put $\omega = \omega_k$ into the sum. That list of $N$ values is the DFT:

```definition
- $N$: the number of samples in the block, and also the number of frequencies we compute (the "$N$-point DFT"). Example: $N = 4$.
- $k$: the **bin number** (no unit), $0$ to $N - 1$. Bin $k$ sits at digital frequency $\omega_k = 2\pi k/N$.
- $X[k]$: the DFT value at bin $k$, a complex number (size and phase of that frequency in the block).
$$X[k] = \sum_{n=0}^{N-1}x[n]\,e^{-j2\pi kn/N}, \qquad k = 0, 1, \dots, N - 1$$
**The DFT is the DTFT of the block, sampled at $N$ equally spaced frequencies:** $X[k] = X(e^{j\omega})\big|_{\omega = 2\pi k/N}$.
```

![The DTFT of an 8-sample block is a smooth curve; the 8-point DFT keeps only its values at ω = 2πk/8 (dots)](fig:ss6-dft-samples)

**Which real frequency is bin $k$?** Use $\omega = 2\pi f/f_s$ from lesson 2 with $\omega = 2\pi k/N$:

$$f_k = k\,\frac{f_s}{N}$$

So the bins are spaced $f_s/N$ apart. With $f_s = 1000$ Hz and $N = 100$, the bins are 10 Hz apart: bin 0 is 0 Hz, bin 1 is 10 Hz, bin 5 is 50 Hz, and bin 50 is 500 Hz $= f_s/2$, the highest frequency. Bins above $N/2$ are the negative frequencies (the second half of the $2\pi$ period, as in lesson 2).

## The twiddle factor W_N

The number $e^{-j2\pi/N}$ appears in every term, so it gets a short name:

```definition
**Twiddle factor:** $W_N = e^{-j2\pi/N}$, a point on the unit circle, $1/N$ of a full turn **clockwise** from 1.
$$X[k] = \sum_{n=0}^{N-1}x[n]\,W_N^{kn}$$
```

$W_N^{kn}$ is just "turn clockwise $kn$ steps of size $1/N$ of a turn". Like the hand of a clock with $N$ marks, it only ever points at those $N$ marks, and after $N$ steps it is back at the start.

![The powers of W₈: eight points equally spaced on the unit circle, stepping clockwise; W₈⁰ = 1, W₈² = −j, W₈⁴ = −1, W₈⁶ = j](fig:ss6-twiddle)

Three facts follow from the picture with no algebra:
- $W_N^N = 1$ (a full turn), so powers repeat: $W_N^{m + N} = W_N^m$.
- $W_N^{N/2} = -1$ (half a turn).
- For $N = 4$ each step is a quarter turn clockwise: $W_4^0 = 1$, $W_4^1 = -j$, $W_4^2 = -1$, $W_4^3 = j$.

## Getting the samples back: the inverse DFT

$N$ numbers go in and $N$ numbers come out, so we should be able to go back. The key is one sum.

**The key sum.** Add up the $N$ points $e^{j2\pi kr/N}$ for $k = 0, 1, \dots, N - 1$, where $r$ is a whole number.
- If $r$ is a multiple of $N$ (for example $r = 0$), every point is 1, and the sum is $N$.
- Otherwise, the points are spread **evenly round the circle**, and they cancel to zero. You know this already from three-phase circuits: three equal currents $120°$ apart add up to zero. $N$ equal arrows evenly spaced do the same.

(In algebra: it is a geometric series, $\dfrac{1 - e^{j2\pi r}}{1 - e^{j2\pi r/N}}$, and the top is $1 - 1 = 0$ while the bottom is not zero.)

**Using it.** Multiply $X[k]$ by $e^{j2\pi km/N}$ and add over all $k$:

$$\sum_{k=0}^{N-1}X[k]\,e^{j2\pi km/N} = \sum_{n=0}^{N-1}x[n]\sum_{k=0}^{N-1}e^{j2\pi k(m - n)/N}$$

The inner sum is the key sum with $r = m - n$. Inside the block, $m - n$ is a multiple of $N$ only when $n = m$, so it is $N$ for $n = m$ and $0$ for every other $n$. The right side is just $N\,x[m]$. Divide by $N$:

```formula
**$N$-point DFT and inverse DFT:**
$$X[k] = \sum_{n=0}^{N-1}x[n]\,W_N^{kn}, \qquad x[n] = \frac1N\sum_{k=0}^{N-1}X[k]\,W_N^{-kn}, \qquad W_N = e^{-j2\pi/N}$$
The forward DFT turns clockwise ($W_N^{kn}$); the inverse turns anticlockwise ($W_N^{-kn}$) and divides by $N$.
```

## A 4-point DFT, worked by hand

For $N = 4$, $X[k] = \sum_n x[n]W_4^{kn}$, and $W_4^{kn}$ depends only on $kn$ counted in fours (because $W_4^4 = 1$). Make the table once:

| | $n = 0$ | $n = 1$ | $n = 2$ | $n = 3$ |
|---|---|---|---|---|
| $k = 0$ | $1$ | $1$ | $1$ | $1$ |
| $k = 1$ | $1$ | $-j$ | $-1$ | $j$ |
| $k = 2$ | $1$ | $-1$ | $1$ | $-1$ |
| $k = 3$ | $1$ | $j$ | $-1$ | $-j$ |

Row $k$ is "turn $k$ quarter-turns clockwise per sample". Row 0 never turns (the average, DC). Row 2 turns half a turn per sample: $1, -1, 1, -1$, the fastest pattern ($\omega = \pi$). Each $X[k]$ is "multiply $x[n]$ by row $k$ and add".

```example 4-point DFT of {1, 2, 3, 4}
:::given $\given{x[n] = \{1, 2, 3, 4\}}$ for $n = 0, 1, 2, 3$
:::find $\find{X[k]}$ for $k = 0, 1, 2, 3$
:::idea Each row of the table is a tone; multiply and see how much of it is in the signal.
:::step $X[0]$: row 0 is all ones
$1 + 2 + 3 + 4 = 10$
:::step $X[1]$: row 1 is $1, -j, -1, j$
$1\cdot1 + 2\cdot(-j) + 3\cdot(-1) + 4\cdot j$
:::step Collect the real parts and the $j$ parts
$(1 - 3) + j(-2 + 4) = -2 + 2j$
:::step $X[2]$: row 2 is $1, -1, 1, -1$
$1 - 2 + 3 - 4 = -2$
:::step $X[3]$: row 3 is $1, j, -1, -j$
$1\cdot1 + 2\cdot j + 3\cdot(-1) + 4\cdot(-j)$
:::step Collect
$(1 - 3) + j(2 - 4) = -2 - 2j$
:::answer $\ans{X[k] = \{10,\ -2 + 2j,\ -2,\ -2 - 2j\}}$. Checks: $X[0]$ is the sum of the samples ✓; $X[2]$ is the alternating sum ✓; $X[3]$ is the conjugate of $X[1]$, as it must be for a real input (below) ✓.
:::more **A prism for four colours:** how much of each is in the light?

**Wrong turns**
- +j and −j exchanged: X[1] and X[3] swapped ✓: the forward way turns with −j.
- Division by 4: belongs to the way back.
- X[2] = 10.

**Checks:** X[0] = sum; X[3] = X[1]*; sum of all X = 10 − 4 − 2 = 4 = 4 · x[0] ✓; Parseval: (100 + 8 + 4 + 8)/4 = 30 = 1 + 4 + 9 + 16 ✓.

**By FFT:** even (1, 3): 4, −2; odd (2, 4): 6, −2: X[0] = 10, X[2] = −2, X[1] = −2 − j(−2) = −2 + 2j ✓ 2 lines.

**Twist factors for N = 4:** 1, −j, −1, j: no calculator ✓: therefore GATE likes N = 4.

**Shifted {4, 1, 2, 3}:** X[k] · (−j)^k: sizes stay.

**Constant {1,1,1,1}:** {4, 0, 0, 0}; one impulse: {1,1,1,1} ✓ duals.

**What does X[1] mean?** The tone with one turn in four samples: f_s/4.
:::remember **N = 4: turn by −j each step.** X[0] = sum.
```

```example 4-point DFT of {1, 1, 0, 0}
:::given $\given{x[n] = \{1, 1, 0, 0\}}$
:::find $\find{X[k]}$
:::idea Only two samples count, so only two terms.
:::step Only $n = 0$ and $n = 1$ count. $X[0]$: $1 + 1$
$2$
:::step $X[1]$: $1\cdot1 + 1\cdot(-j)$
$1 - j$
:::step $X[2]$: $1\cdot1 + 1\cdot(-1)$
$0$
:::step $X[3]$: $1\cdot1 + 1\cdot j$
$1 + j$
:::answer $\ans{X[k] = \{2,\ 1 - j,\ 0,\ 1 + j\}}$. Sense check: this is the two-point averager of lesson 2, $2|\cos(\omega/2)|$, sampled at $\omega = 0, \pi/2, \pi, 3\pi/2$: sizes $2,\ 1.41,\ 0,\ 1.41$, and $|1 - j| = \sqrt2 = 1.41$ ✓.
:::more **Only two people speak, the others are silent:** quickly summed.

**Wrong turns**
- X[1] = 1 + j.
- "Zeros can be left out": then N = 2: {2, 0}: another list ✓: zero filling gives more points on the same curve.
- X[2] = 2.

**Zero padding:** the DTFT 1 + e^(−jω) is looked at in 4 places instead of 2: finer picture, no new information ✓.

**With N = 8:** 8 points: sizes 2, 1.85, 1.41, 0.77, 0.

**Check:** sum X = 4 = 4x[0] ✓; Parseval 8/4 = 2 ✓.

**Inverse problem:** X[k] real? Only for x[n] = x[−n mod N] ✓: {1, 1, 0, 1}: 3, 1, −1, 1.

**{1, 0, 1, 0}:** {2, 0, 2, 0}; **{1, −1, 1, −1}:** {0, 0, 4, 0} ✓ typical quick ones.

**Phase of X[1]:** −45°: half a sample delay · 90° ✓.
:::remember **Real signal: X[3] = X[1]*.**
```

```example Back again: the inverse DFT
:::given $\given{X[k] = \{10, -2 + 2j, -2, -2 - 2j\}}$
:::find $\find{x[1]}$
:::idea Turn the other way and divide by N.
:::step Inverse: $x[1] = \frac14\sum_k X[k]W_4^{-k}$; $W_4^{-k}$ turns anticlockwise: $1, j, -1, -j$
$\frac14[10\cdot1 + (-2 + 2j)\cdot j + (-2)\cdot(-1) + (-2 - 2j)\cdot(-j)]$
:::step $(-2 + 2j)\cdot j = -2j + 2j^2$
$-2 - 2j$
:::step $(-2 - 2j)\cdot(-j) = 2j + 2j^2$
$-2 + 2j$
:::step Add: $10 + (-2 - 2j) + 2 + (-2 + 2j)$
$8$
:::step Divide by 4
$2$
:::answer $\ans{x[1] = 2}$, the second sample of $\{1, 2, 3, 4\}$ ✓.
:::more **The film backward, and the light turned down to a quarter.**

**Wrong turns**
- 8: ¼ forgotten.
- −j used: x[3] = 4 comes out ✓: reversed order: a hint for the trick below.
- Signs in j · j = −1.

**x[0] without effort:** mean of X: 4/4 = 1 ✓. **x[2]:** signs + − + −: (10 − (−2 + 2j) + (−2) − (−2 − 2j))/4 = 12/4 = 3 ✓.

**Trick:** do the forward DFT of X and read backward, ÷ N: one program for both ✓.

**DFT twice:** N · x[−n]: {4, 16, 12, 8} ✓ MCQ.

**Symmetry helps:** X[1] and X[3] are conjugate: together 2 Re(X[1] · j) = 2 · (−2) = −4: 10 + 2 − 4 = 8 ✓ shorter.

**If X is changed:** put X[2] = 0: x changes by ¼ · 2 · (−1)ⁿ: {1.5, 1.5, 3.5, 3.5} ✓ filter in the frequency range.
:::remember **Inverse: +j, and 1/N.**
```

```remember
- $X[0] = \sum x[n]$ (the DC term); $X[N/2] = \sum(-1)^nx[n]$.
- DFT of $\{1, 0, 0, 0\}$ (an impulse) is $\{1, 1, 1, 1\}$; DFT of $\{1, 1, 1, 1\}$ (a constant) is $\{4, 0, 0, 0\}$.
- $\{1, 2, 3, 4\} \to \{10, -2 + 2j, -2, -2 - 2j\}$.
```

## Properties in plain words

### The DFT sees the block as repeating for ever

Put $k + N$ in place of $k$: $W_N^{(k + N)n} = W_N^{kn}W_N^{Nn} = W_N^{kn}$, so $X[k + N] = X[k]$. Do the same in the inverse: $x[n + N] = x[n]$. So the inverse DFT does not give "the block, then zeros". It gives **the block, repeated again and again**, like a pattern on wallpaper. The DFT quietly treats the $N$ samples as **one period of a periodic signal**.

![The DFT treats the N samples (solid) as one period of a signal that repeats for ever (faded copies on each side)](fig:ss6-dft-repeat)

This one idea explains the two strange-looking properties below.

### Real inputs give mirror-image bins

For real $x[n]$, $W_N^{(N-k)n} = W_N^{-kn}$ is the conjugate of $W_N^{kn}$, so $X[N - k] = X^*[k]$. Bin $N - k$ is the negative frequency of bin $k$ (the same as lesson 2's "$|X|$ even, phase odd"). Only bins $0$ to $N/2$ carry new information.

### Circular shift

Shift a block of 4 samples one step to the right. In ordinary (linear) shifting, the last sample falls off the end. But the DFT sees a repeating pattern, so the sample that falls off the right end **comes back in at the left end**. Write the four samples round a clock face: shifting is just **turning the clock**.

$$x[(n - m) \bmod N] \leftrightarrow W_N^{km}X[k]$$

(Same proof as the DTFT time shift: put $p = n - m$; the wrap-around costs nothing because $W_N^{k(p + N)} = W_N^{kp}$.) Only the phase of each bin changes, never its size.

![Circular shift of {1, 2, 3, 4} by one step: the last sample wraps round to the front, giving {4, 1, 2, 3}; on a circle it is a simple turn](fig:ss6-circular-shift)

### Circular convolution

In lesson 2, convolution became multiplication: $Y = XH$. For the DFT, what does multiplying two DFTs, $Y[k] = X_1[k]X_2[k]$, do in time? Put each DFT's sum into the inverse:

$$y[n] = \frac1N\sum_k\Big(\sum_m x_1[m]W_N^{km}\Big)\Big(\sum_l x_2[l]W_N^{kl}\Big)W_N^{-kn} = \frac1N\sum_m\sum_l x_1[m]x_2[l]\sum_kW_N^{k(m + l - n)}$$

By the key sum, the last sum is $N$ when $m + l - n$ is a multiple of $N$, else 0. So $l = (n - m) \bmod N$, and

```formula
**Circular convolution** ($N$ points):
$$y[n] = \sum_{m=0}^{N-1}x_1[m]\,x_2[(n - m) \bmod N] \quad\leftrightarrow\quad Y[k] = X_1[k]\,X_2[k]$$
It is ordinary convolution in which anything that runs past sample $N - 1$ **wraps round** and is added to the start.
```

Plain words: do the usual flip-and-slide of Chapter 2, but on a circle. The flipped sequence is written on an inner ring, the other on an outer ring; turn the inner ring one step for each $n$, multiply the numbers that face each other, and add.

```example Circular convolution, and why it differs from linear
:::given $\given{x_1 = \{1, 2, 3, 4\}}$, $\given{x_2 = \{1, 1, 0, 0\}}$, $N = 4$
:::find $\find{x_1 \circledast x_2}$ (4-point circular), compared with the linear convolution
:::idea On a round table the tail lands on the first seat.
:::step $x_2$ has ones at $n = 0, 1$, so $y[n] = x_1[n] + x_1[(n-1) \bmod 4]$. $y[0]$: $x_1[0] + x_1[3]$ (wrap)
$1 + 4 = 5$
:::step $y[1]$: $x_1[1] + x_1[0]$
$2 + 1 = 3$
:::step $y[2]$: $x_1[2] + x_1[1]$
$3 + 2 = 5$
:::step $y[3]$: $x_1[3] + x_1[2]$
$4 + 3 = 7$
:::step Linear convolution (no wrap) has $4 + 2 - 1 = 5$ terms
$\{1, 3, 5, 7, 4\}$
:::step The 5th term (4) has no room in 4 points; it wraps onto the first: $1 + 4$
$\{5, 3, 5, 7\}$ ✓ same as above
:::answer $\ans{x_1 \circledast x_2 = \{5, 3, 5, 7\}}$, linear $= \{1, 3, 5, 7, 4\}$. Check through the DFT: $Y[k] = X_1[k]X_2[k] = \{10\times2,\ (-2 + 2j)(1 - j),\ (-2)\times0,\ (-2 - 2j)(1 + j)\} = \{20, 4j, 0, -4j\}$, and $y[0] = \frac14(20 + 4j + 0 - 4j) = 5$ ✓.
:::more **A round table with four seats and five guests:** the fifth sits on the first one's lap.

**Wrong turns**
- {1, 3, 5, 7}: tail thrown away.
- 5 values given.
- x₁[(n + 1)].

**Fold method:** linear 1, 3, 5, 7, 4 → 4 added to the first: 5, 3, 5, 7 ✓: always the quickest.

**By DFT:** {10, −2 + 2j, −2, −2 − 2j} · {2, 1 − j, 0, 1 + j} = {20, 4j, 0, −4j}: x[0] = 20/4 = 5 ✓.

**Sum check:** 10 · 2 = 20 = 5 + 3 + 5 + 7 ✓.

**When equal to linear?** N ≥ L + M − 1 = 5 ✓: fill with zeros.

**Why does the DFT do it round?** It thinks of every list as periodic.

**Long recordings:** cut in pieces, each padded: overlap-add ✓ used in audio.

**N = 5:** right; N = 6: one zero more.

**N = 3 with x₁ cut?** Both lists must fit in N.
:::remember **Circular = linear, with the end wrapped round.**
```

![Linear convolution {1, 3, 5, 7, 4} has 5 terms; in 4 points the 5th term wraps round and adds to the first, giving the circular result {5, 3, 5, 7}](fig:ss6-circ-conv)

**How to get the linear answer from the DFT.** The trouble is only the wrap-around, so make room. Linear convolution of lengths $L$ and $M$ has $L + M - 1$ terms. Pad both sequences with zeros up to $N \ge L + M - 1$; then nothing runs past the end, nothing wraps, and circular equals linear. Here $N \ge 4 + 2 - 1 = 5$.

```formula
- Periodicity: $X[k + N] = X[k]$, and the inverse gives $x[n + N] = x[n]$.
- Real $x[n]$: $X[N - k] = X^*[k]$.
- Circular shift: $x[(n - m) \bmod N] \leftrightarrow W_N^{km}X[k]$.
- Product of DFTs ↔ circular convolution. It equals linear convolution if $N \ge L + M - 1$.
- Parseval: $\sum_n|x[n]|^2 = \dfrac1N\sum_k|X[k]|^2$.
```

Check Parseval on $\{1, 2, 3, 4\}$: left side $1 + 4 + 9 + 16 = 30$. Right side: $|10|^2 + |-2 + 2j|^2 + |-2|^2 + |-2 - 2j|^2 = 100 + 8 + 4 + 8 = 120$, and $120/4 = 30$ ✓.

## Zero padding and frequency resolution

**Bin spacing.** The $N$ bins share one period, so they are $2\pi/N$ apart in $\omega$, or $f_s/N$ apart in hertz. Since $N/f_s = NT_s$ is the length of the recording, call it $T_0$:

```formula
$$\Delta f = \frac{f_s}{N} = \frac{1}{NT_s} = \frac{1}{T_0}, \qquad \Delta\omega = \frac{2\pi}{N}$$
$T_0$ = record length (s). **Frequency resolution is fixed by how long you record**, not by how fast you sample.
```

```example Bin spacing and which bin holds a tone
:::given $\given{f_s = 1000\ \text{Hz}}$, $\given{N = 200}$; a $\given{50\ \text{Hz}}$ tone
:::find $\find{\Delta f}$, record length, and the bin of the tone
:::idea The longer you listen, the finer you can tell tones apart.
:::step $\Delta f = f_s/N$
$1000/200 = 5$ Hz
:::step Record length $T_0 = N/f_s$
$200/1000 = 0.2$ s
:::step Check $\Delta f = 1/T_0$
$1/0.2 = 5$ Hz ✓
:::step Bin of 50 Hz: $k = f/\Delta f$
$50/5 = 10$
:::step Its mirror (negative frequency) bin $N - k$
$200 - 10 = 190$
:::answer $\ans{\Delta f = 5\ \text{Hz},\ T_0 = 0.2\ \text{s},\ k = 10 \text{ (and } 190)}$. To see 1 Hz detail instead, we would need $T_0 = 1$ s of data, i.e. $N = 1000$ at the same $f_s$.
:::more **The longer one listens to two almost equal notes, the surer one hears that they are two.**

**Wrong turns**
- 1000/2/200 = 2.5.
- k = 50.
- More samples by a higher f_s: Δf = 1/T₀ does not change ✓: the most important sentence.

**Highest bin with sense:** 100 = 500 Hz.

**A 52 Hz tone:** 10.4: between two bins: spills over into many: **leakage** ✓; remedy: window (Hann) or whole number of periods.

**Power network:** 200 ms = 10 periods of 50 Hz: standard for harmonic meters: 5 Hz steps: harmonics exactly on bins 10, 20, 30 ✓: this very example.

**Zero padding to 1000:** bins every 1 Hz, but two tones 2 Hz apart still melt ✓.

**Amplitude:** cos with height A: |X[10]| = A N/2 = 100A.

**Bin 190** = −50 Hz.
:::remember **Δf = f_s/N = 1/T₀; bin = f/Δf.**
```

**Zero padding.** Add zeros to the end of the block, say 8 samples padded to 32. The DTFT of the block does not change at all (zeros add nothing to the sum). But now we take 32 samples of that same curve instead of 8. The plot looks **smoother and more detailed**, which helps to read off a peak.

What zero padding does **not** do: it cannot separate two tones that are too close. Two tones closer than about $1/T_0$ make one merged hump in the DTFT of the short record itself; sampling that hump more finely only shows the merged hump more clearly. Only a **longer recording** gives real resolution. Think of a photo: enlarging a blurred photo gives more pixels, not a sharper face.

![Zero padding: the same DTFT curve (thin) sampled by an 8-point DFT (big dots) and by a 32-point DFT after padding with zeros (small dots). Padding fills in the curve; it does not change it](fig:ss6-zero-pad)

```watchout
- Zero padding gives **more bins**, not **better resolution**. Resolution is $1/T_0$, set by the real data length.
- An $N$-point DFT of a sequence longer than $N$ folds the extra samples back onto the start (time aliasing): use $N \ge$ length of the sequence.
- Multiplying two DFTs gives **circular** convolution in time, not linear convolution, unless both were padded to $N \ge L + M - 1$.
```

## The FFT idea: why N log N

**The cost of the direct DFT.** Each $X[k]$ is a sum of $N$ products $x[n]W_N^{kn}$: $N$ complex multiplications. There are $N$ bins. Total: $N\times N = N^2$ complex multiplications (and about $N(N-1)$ additions). For $N = 1024$ that is over a million. Too slow for live work.

**The trick: split even and odd samples.** Divide the $N$ samples into the even-numbered ones ($n = 2m$) and the odd-numbered ones ($n = 2m + 1$):

$$X[k] = \sum_m x[2m]W_N^{2mk} + W_N^k\sum_m x[2m + 1]W_N^{2mk}$$

Now $W_N^2 = e^{-j2\pi\cdot2/N} = e^{-j2\pi/(N/2)} = W_{N/2}$: two small steps on an $N$-mark clock are one step on an $N/2$-mark clock. So each sum is an **$N/2$-point DFT**: call them $E[k]$ (of the even samples) and $O[k]$ (of the odd samples).

$$X[k] = E[k] + W_N^kO[k]$$

And one more saving. $E$ and $O$ repeat every $N/2$, and $W_N^{k + N/2} = W_N^k\cdot W_N^{N/2} = -W_N^k$. So the bin half a period later needs **no new multiplication**:

$$X[k + N/2] = E[k] - W_N^kO[k]$$

One product $W_N^kO[k]$ is used twice, once added and once subtracted. That pair is drawn as a **butterfly**.

![A butterfly: the inputs E[k] and O[k]; O[k] is multiplied once by W_N^k; the sum gives X[k] and the difference gives X[k + N/2]](fig:ss6-butterfly)

**Counting.** One $N$-point DFT has become two $N/2$-point DFTs plus $N/2$ butterflies (each with one multiplication). Do the same to each half, and again, until the pieces are 2-point DFTs. How many times can you halve $N$ before reaching 1? $\log_2N$ times (for $N = 8$: 8, 4, 2, 1, three halvings, and $\log_28 = 3$). So there are $\log_2N$ stages, each with $N/2$ multiplications.

```formula
**Radix-2 FFT** ($N$ a power of 2):
- Complex multiplications: $\dfrac N2\log_2N$ (direct DFT: $N^2$)
- Complex additions: $N\log_2N$ (direct DFT: $N(N - 1)$)
- Stages: $\log_2N$; butterflies per stage: $N/2$
- Decimation in time: input taken in **bit-reversed** order (for $N = 8$: 0, 4, 2, 6, 1, 5, 3, 7), output in natural order.
```

| $N$ | Direct, $N^2$ | FFT, $\frac N2\log_2N$ | FFT is faster by |
|---|---|---|---|
| 8 | 64 | $4\times3 = 12$ | about 5 times |
| 64 | 4096 | $32\times6 = 192$ | about 21 times |
| 1024 | 1,048,576 | $512\times10 = 5120$ | about 205 times |

The larger $N$ is, the bigger the gain. Exactly the same answers come out; the FFT is not an approximation, only a smarter order of working. (Why bit-reversed? Each even/odd split sorts the samples by the last binary digit of $n$, then the next, and so on. Writing $n$ in binary and reading it backwards gives the order. For $N = 8$, sample 1 $= 001$ reads backwards as $100 = 4$: sample 1 goes to position 4.)

```example Counting the work
:::given $\given{N = 256}$
:::find $\find{\text{complex multiplications}}$, direct and by radix-2 FFT
:::idea The FFT halves the work again and again.
:::step Direct: $N^2 = 256\times256$
$65\,536$
:::step $\log_2256$ ($2^8 = 256$)
$8$
:::step FFT: $\frac N2\log_2N = 128\times8$
$1024$
:::step Ratio $65\,536/1024$
$64$
:::answer $\ans{65\,536 \text{ direct},\ 1024 \text{ FFT}}$, 64 times fewer. Sense check: the ratio is $N^2\big/\big(\tfrac N2\log_2N\big) = 2N/\log_2N = 512/8 = 64$ ✓.
:::more **Sorting cards by halves** instead of comparing each with each.

**Wrong turns**
- 256 · 8 = 2048: these are the additions ✓.
- 32,768.
- log₁₀.

**Additions:** direct N(N − 1) = 65,280; FFT N log₂N = 2048 ✓: asked separately.

**Growth**

| N | direct | FFT | times |
|---|---|---|---|
| 8 | 64 | 12 | 5 |
| 64 | 4096 | 192 | 21 |
| 1024 | 1.05 M | 5120 | 205 |

✓.

**Number of stages** 8, butterflies per stage 128 ✓.

**Time:** 1 µs per multiplication: 66 ms against 1 ms: only so is live sound possible.

**Order of the inputs:** bit reversal: 1 = 00000001 → 128 ✓ MCQ.

**N = 200:** fill to 256.

**History:** Cooley and Tukey 1965; Gauss had it in 1805 for the paths of asteroids.
:::remember **N² against (N/2)log₂N.**
```

## How the exam asks it

```remember
- $N$-point DFT $X[k] = \sum_{n=0}^{N-1}x[n]W_N^{kn}$, $W_N = e^{-j2\pi/N}$: samples of the DTFT at $\omega_k = 2\pi k/N$.
- Inverse: $x[n] = \frac1N\sum_k X[k]W_N^{-kn}$.
- Bin spacing $f_s/N = 1/T_0$; bin $k$ is at $kf_s/N$.
- $X[0] = \sum x[n]$; $X[N/2] = \sum(-1)^nx[n]$; real $x$: $X[N - k] = X^*[k]$.
- Product of DFTs ↔ **circular** convolution; pad to $N \ge L + M - 1$ for linear.
- Zero padding: more bins, same resolution.
- Direct DFT needs $N^2$ complex multiplications; radix-2 FFT needs $\frac N2\log_2N$, in $\log_2N$ stages.
```

**Typical GATE-style question:** The 4-point DFT of x[n] = {1, 1, 0, 0} is (A) {2, 1 − j, 0, 1 + j} (B) {2, 0, 2, 0} (C) {1, 1, 1, 1} (D) {2, 1 + j, 0, 1 − j}. Answer: (A), from row by row with $W_4 = -j$: $X[1] = 1 + (-j) = 1 - j$.
