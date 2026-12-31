## The story of this lesson

A film camera does not record movement continuously. It takes about 24 still photos (frames) every second, and our eye joins them into smooth motion. A computer does the same with any signal: it cannot store a smooth curve with infinitely many points, so it **records the value at regular instants** and keeps only that list of numbers.

Two questions decide everything in this lesson:

1. **How often is often enough?** Take too few frames of a fast movement and you see something false. In old films the wheels of a moving cart sometimes seem to turn slowly backwards. That false motion is called **aliasing**.
2. **Can we get the smooth signal back** from the list of numbers, exactly, with nothing lost?

The answer is a surprise: if we sample fast enough, the answer to question 2 is **yes, exactly**. The rule that says "fast enough" is the **sampling theorem**. We will not just state it; we will see it come out of a picture of the spectrum.

## Sampling: the words and symbols

Let $x(t)$ be the continuous signal: a voltage, a sound, a temperature, with time $t$ in seconds.

```definition
- **Sampling interval** $T_s$: the time gap between two samples (seconds). Example: $T_s = 1$ ms.
- **Sampling frequency (sampling rate)** $f_s = 1/T_s$: the number of samples taken per second (Hz, or samples/s). Example: $T_s = 1$ ms gives $f_s = 1000$ Hz.
- **Samples** $x[n] = x(nT_s)$: the value of the signal at the instant $t = nT_s$, where $n = \dots, -1, 0, 1, 2, \dots$ is the sample number (no unit). Square brackets mean "only at whole numbers $n$".
- **Highest frequency** $f_m$ (also written $f_{max}$): the largest frequency present in $x(t)$ (Hz). A signal with nothing above $f_m$ is called **band-limited** to $f_m$.
```

A small number to hold on to: speech on a telephone line has nothing useful above about 3.4 kHz, and the telephone system samples it at $f_s = 8$ kHz, that is, every $T_s = 125\ \mu$s.

## Ideal sampling as a multiplication

How do we write "keep only the values at $t = nT_s$" in maths? Use the **impulse** $\delta(t)$ from Chapter 1: a very tall, very thin spike at $t = 0$ with area 1. Its key property (the sifting property) is

$$x(t)\,\delta(t - t_0) = x(t_0)\,\delta(t - t_0)$$

A signal multiplied by a spike keeps only its value at the spike, and is zero everywhere else.

Now take a whole **train of impulses**, one every $T_s$ seconds:

$$p(t) = \sum_{n=-\infty}^{\infty}\delta(t - nT_s)$$

Multiply the signal by this train. At each spike we keep the signal's value; between spikes we get zero:

$$x_s(t) = x(t)\,p(t) = \sum_{n=-\infty}^{\infty}x(nT_s)\,\delta(t - nT_s)$$

So the **sampled signal** $x_s(t)$ is a row of spikes whose areas are the samples $x[n]$. Think of the impulse train as a comb, and of sampling as pressing the comb onto the curve: only the teeth touch it.

![Ideal sampling: the signal x(t) times the impulse train p(t) gives a row of spikes whose heights follow x(t)](fig:ss6-sample-process)

## Why sampling repeats the spectrum

Now the main question: what does sampling do to the **spectrum** $X(f)$ (the Fourier transform from Chapter 4, which tells how much of each frequency $f$ the signal has)? We go in three short steps.

**Step 1. The impulse train has a Fourier series.** $p(t)$ repeats every $T_s$, so it is a periodic signal with fundamental frequency $f_s = 1/T_s$. By Chapter 3 it can be written as a sum of harmonics $c_k e^{j2\pi kf_st}$, with coefficient

$$c_k = \frac{1}{T_s}\int_{-T_s/2}^{T_s/2}p(t)\,e^{-j2\pi kf_st}\,dt$$

Inside one period (from $-T_s/2$ to $T_s/2$) the train has only the one spike $\delta(t)$ at $t = 0$. By sifting, the integral picks the value of $e^{-j2\pi kf_st}$ at $t = 0$, which is $e^0 = 1$. So every coefficient is the same:

$$c_k = \frac{1}{T_s}\times1 = f_s \quad\text{for every } k$$

and therefore

$$p(t) = f_s\sum_{k=-\infty}^{\infty}e^{j2\pi kf_st}$$

In plain words: **a train of sharp clicks contains every harmonic of $f_s$, all of the same strength.** (A buzzer that clicks 100 times a second sounds harsh because it holds 100 Hz, 200 Hz, 300 Hz and so on, all equally.) So the spectrum of $p(t)$ is itself a train of impulses, one at every multiple of $f_s$, each of area $f_s$.

![The impulse train in time (spacing Ts) and its spectrum, another impulse train (spacing fs, each of size fs)](fig:ss6-comb-spectrum)

**Step 2. Multiply.** Put this series into $x_s(t) = x(t)\,p(t)$:

$$x_s(t) = f_s\sum_{k}x(t)\,e^{j2\pi kf_st}$$

**Step 3. Each term is a shifted copy.** Multiplying a signal by $e^{j2\pi f_0t}$ moves its whole spectrum to the right by $f_0$ (the frequency-shift property of Chapter 4: every frequency inside the signal gets $f_0$ added, like a song played in a higher key). So the term with $e^{j2\pi kf_st}$ has spectrum $X(f - kf_s)$: a copy of $X(f)$ centred at $kf_s$.

Adding all the terms:

```formula
$$X_s(f) = f_s\sum_{k=-\infty}^{\infty}X(f - kf_s)$$
**Sampling repeats the spectrum of $x(t)$ at every multiple of $f_s$** (copies at $0, \pm f_s, \pm2f_s, \dots$), each copy scaled by $f_s$.
```

**The same result by convolution.** Chapter 4 also says: multiplication in time is convolution in frequency. Here we multiply $x(t)$ by $p(t)$, so $X_s(f) = X(f) * P(f)$, where $P(f)$ is the comb of impulses at $kf_s$. Convolving with an impulse at $kf_s$ simply places a copy of $X(f)$ at $kf_s$. Both routes give the same picture: **a row of copies**.

The original spectrum is still there: it is the copy at $k = 0$. Sampling has not destroyed it. It has only **added extra copies** at $\pm f_s, \pm2f_s, \dots$. Whether we can get the original back depends on one thing only: **do the copies overlap?**

## The Nyquist condition: copies must not overlap

Let $x(t)$ be band-limited to $f_m$. Its spectrum then lives between $-f_m$ and $+f_m$.

- The **original copy** (centred at 0) ends on the right at $f_m$.
- The **next copy** (centred at $f_s$) starts on the left at $f_s - f_m$.

![The copy at 0 ends at fm; the copy at fs begins at fs − fm. They stay apart only if fs − fm is at least fm](fig:ss6-nyquist-gap)

For the two not to overlap, the start of the second copy must not come before the end of the first:

$$f_s - f_m \ge f_m$$

Add $f_m$ to both sides:

$$f_s \ge 2f_m$$

That is the whole sampling theorem. It came from one picture and one line of algebra.

```definition
**Sampling (Nyquist) theorem:** a signal band-limited to $f_m$ is completely described by its samples, and can be recovered exactly from them, if
$$f_s \ge 2f_m$$
- **Nyquist rate** $= 2f_m$: the minimum sampling rate (Hz).
- **Nyquist interval** $= \dfrac{1}{2f_m}$: the largest allowed gap between samples (s).
- The gap between the copies, $f_s - 2f_m$, is called the **guard band**.
```

Now see the three possible cases side by side.

![Over-sampling: copies apart with a guard band. Critical sampling: copies just touch. Under-sampling: copies overlap and their sum is a wrong shape](fig:ss6-three-cases)

- **Over-sampling** ($f_s > 2f_m$): the copies are separated by a guard band. Easy to recover.
- **Critical sampling** ($f_s = 2f_m$): the copies just touch. Recovery needs a "brick-wall" filter that cuts off exactly at $f_m$, which cannot be built.
- **Under-sampling** ($f_s < 2f_m$): the copies overlap and **add**. Where they overlap, the spectrum is a mixture, and no filter can separate the two. Information is lost.

```example Nyquist rate of a sum
:::given $\given{x(t) = 3\cos(50\pi t) + 10\sin(300\pi t) - \cos(100\pi t)}$
:::find $\find{\text{Nyquist rate}}$
:::idea The fastest tone sets the camera speed: at least two pictures per turn.
:::step Each term is $\cos(\omega t)$ or $\sin(\omega t)$ with $\omega = 2\pi f$, so $f = \omega/2\pi$. First term
$f = 50\pi/2\pi = 25$ Hz
:::step Second term
$f = 300\pi/2\pi = 150$ Hz
:::step Third term
$f = 100\pi/2\pi = 50$ Hz
:::step A sum keeps each frequency as it is, so the highest is
$f_m = 150$ Hz
:::step Nyquist rate $= 2f_m$
$2\times150 = 300$ Hz
:::answer $\ans{300\ \text{Hz}}$. Sense check: 150 Hz ($f_m$ itself) is the usual trap; the rate is always twice the highest frequency. The sizes 3, 10 and 1 play no part.
:::more **The class walks at the speed of its slowest child, but the camera must follow the quickest.**

**Wrong turns**
- 150: f_m itself.
- 300π: rad/s taken as Hz.
- 25 + 150 + 50 = 225: frequencies added: only for products ✓.

**In rad/s:** ω_s = 600π.

**Amplitudes** 3, 10, 1 do not matter: even a tiny fast tone counts.

**Exactly 300 Hz?** For a sine at just 150 Hz all samples could fall on zeros: sin(πn) = 0 ✓: so in practice more: 2.2 times: CD: 20 kHz sound, 44.1 kHz.

**Nyquist interval:** 1/300 = 3.33 ms ✓ second form of the question.

**If 200 Hz were used:** the 150 Hz tone would appear at 50 Hz and add to the true 50 Hz tone: damage for ever ✓: therefore the filter comes **before** the sampler.

**Constants or shifts** in time change nothing.
:::remember **Nyquist rate = 2 × highest frequency.** f = ω/2π.
```

```example Is this sampling rate valid?
:::given A signal band-limited to $\given{f_m = 5\ \text{kHz}}$; possible rates 5, 12, 15, 20 kHz
:::find $\find{\text{which rate is not valid}}$
:::idea Below twice, the copies run into each other.
:::step Minimum rate $= 2f_m$
$2\times5 = 10$ kHz
:::step Compare each with 10 kHz
5 is below; 12, 15 and 20 are above
:::answer $\ans{5\ \text{kHz is not valid}}$. Sampling at $f_m$ itself puts the copies at every 5 kHz while each copy is 10 kHz wide: they overlap heavily.
:::more **Copies of a photo laid side by side:** the table must be wide enough for each.

**Wrong turns**
- 12: "too near".
- 20: "too much": more is always allowed.
- 5 seen as the Nyquist rate.

**Gap between the copies:** f_s − 2f_m: at 12 kHz 2 kHz: the filter must fall within it; at 20 kHz 10 kHz: a cheap filter ✓: oversampling buys simple filters.

**At 5 kHz:** the tone of 4 kHz appears at 1 kHz.

**At exactly 10 kHz:** copies touch: only an ideal filter could do it.

**Filter cut-off allowed at 12 kHz:** between 5 and 7 kHz ✓ the next typical question: f_m to f_s − f_m.

**Reasons for the choice:** telephone: 3.4 kHz → 8 kHz; relay protection: 1 kHz; vibration: 2.56 times by habit.

**Data amount** grows with f_s: 20 kHz · 16 bit = 320 kbit/s.
:::remember **Rate < 2f_m → not valid.**
```

### A trap at exactly the Nyquist rate

For a pure sinusoid at frequency $f_0$, "$f_s = 2f_0$" is the edge case, and it can fail. Take $\sin(2\pi f_0t)$ sampled at $f_s = 2f_0$, so $T_s = 1/(2f_0)$. The samples are $\sin(2\pi f_0\cdot n/(2f_0)) = \sin(\pi n) = 0$ for every $n$. We sample exactly at the zero crossings and record nothing at all. So for a tone sitting right at $f_m$, sampling must be **strictly faster** than $2f_m$.

```watchout
- Nyquist **rate** $= 2f_m$; Nyquist **interval** $= 1/(2f_m)$. Do not confuse the two.
- Read $\omega$ in rad/s and convert: $f = \omega/2\pi$. In $\sin(14\pi t)$ the frequency is 7 Hz, not 14.
- At exactly $f_s = 2f_m$ a sine at $f_m$ can give all-zero samples. For a tone at the edge, sample faster than $2f_m$.
```

## Aliasing: the wagon-wheel picture

Now let us see what under-sampling looks like in time. Go back to the film.

A cart wheel has one painted spoke. It turns at **23 turns per second**. The camera takes **24 frames per second**. Between two frames, the wheel turns $23/24$ of a turn: almost a full turn, but $1/24$ of a turn short. Your eye cannot know the wheel went nearly all the way round. It joins the frames by the shortest path and sees the spoke move **back** by $1/24$ of a turn per frame. In one second (24 frames) that is one full turn backwards.

So the eye sees a wheel turning slowly backwards at 1 turn per second. In numbers: $23 - 24 = -1$. The minus sign means "backwards".

![A spoke turning 23 times a second, filmed at 24 frames a second, seems to move back by 1/24 of a turn per frame](fig:ss6-wagon-wheel)

The same thing happens to a sinusoid. Sample a 9 Hz cosine at 10 Hz. The dots fall exactly on a 1 Hz cosine. Given only the dots, nobody can tell the two apart.

![A 9 Hz cosine sampled at 10 Hz: the same dots fit a 1 Hz cosine, the alias](fig:ss6-alias-time)

```definition
**Aliasing:** when $f_s < 2f_m$, a high frequency takes on the identity ("alias") of a lower frequency after sampling. The copies of the spectrum overlap, and the signal cannot be recovered.
```

### The folding rule, derived

Why do 9 Hz and 1 Hz give the same samples at 10 Hz? Write the samples of a cosine at frequency $f$:

$$\cos(2\pi f\,nT_s) = \cos\left(2\pi\frac{f}{f_s}n\right)$$

Now replace $f$ by $f - kf_s$ for any whole number $k$:

$$\cos\left(2\pi\frac{f - kf_s}{f_s}n\right) = \cos\left(2\pi\frac{f}{f_s}n - 2\pi kn\right)$$

Since $k$ and $n$ are whole numbers, $2\pi kn$ is a whole number of full turns, and a cosine does not change when its angle moves by full turns. So **$f$ and $f - kf_s$ give exactly the same samples.** And because $\cos(-\theta) = \cos\theta$, the frequency $-(f - kf_s)$ gives them too.

So every frequency has a whole family of look-alikes: $f$, $|f - f_s|$, $|f - 2f_s|$, and so on. After sampling, a low-pass filter keeps only the member of the family that lies between 0 and $f_s/2$. That is the frequency you hear.

```formula
**Apparent (alias) frequency** of a tone $f$ sampled at $f_s$:
$$f_a = |f - kf_s|, \text{ with the whole number } k \text{ chosen so that } 0 \le f_a \le \frac{f_s}{2}$$
The middle point $f_s/2$ is called the **folding frequency**.
```

Why "folding"? Draw the apparent frequency against the true frequency. From 0 up to $f_s/2$ it rises with it. From $f_s/2$ to $f_s$ it falls back down, as if the frequency axis were a strip of paper **folded** at $f_s/2$. Then it rises again, then falls again: a zig-zag.

![The folding rule as a zig-zag: true frequency on the bottom, apparent frequency up the side, folding at every multiple of fs/2](fig:ss6-folding)

```example A tone above half the sampling rate
:::given A $\given{70\ \text{Hz}}$ tone, sampled at $\given{f_s = 100\ \text{Hz}}$, then passed through a low-pass filter at 50 Hz
:::find $\find{\text{frequency heard}}$
:::idea A wheel that is filmed too slowly seems to turn at another speed.
:::step Folding frequency $f_s/2$
$100/2 = 50$ Hz; 70 Hz is above it, so it will fold
:::step Try $k = 1$: $|70 - 100|$
$30$ Hz
:::step Is it between 0 and 50 Hz?
yes
:::answer $\ans{30\ \text{Hz}}$. Sense check on the zig-zag: 70 Hz is 20 Hz above the fold at 50, so it lands 20 Hz below it, at 30 Hz ✓.
:::more **The wagon wheel in a western film** that seems to roll backward.

**Wrong turns**
- 70: goes through.
- 20: 70 − 50.
- 0: "the filter stops it": after sampling there are copies at 30, 130, 170 and so on ✓.

**All frequencies in the sampled signal:** 70, 30, 170, 130, 270 ✓: |70 ± 100k|.

**Phase turns:** cos(2π70t) → cos(2π30t): same; for a sine: −sin(2π30t) ✓ sign: a fine trap.

**Which tones sound like 30 Hz?** 30, 70, 130, 170, 230 ✓: backward question: endlessly many.

**Remedy:** filter at 50 Hz **before** sampling: then silence instead of a false tone.

**Use of it:** stroboscope: a motor of 1500 rpm flashed at 25 Hz stands still: folding to 0 ✓; at 24.8 Hz it creeps: slip measurement.
:::remember **Heard = |f − k·f_s|, between 0 and f_s/2.**
```

```example Far above the sampling rate
:::given A $\given{1.3\ \text{kHz}}$ tone, sampled at $\given{f_s = 500\ \text{Hz}}$
:::find $\find{\text{apparent frequency}}$
:::idea Take the multiple of f_s that lies nearest.
:::step Folding frequency
$500/2 = 250$ Hz
:::step Try $k = 2$: $1300 - 2\times500$
$1300 - 1000 = 300$ Hz, still above 250
:::step Try $k = 3$: $|1300 - 3\times500|$
$|1300 - 1500| = 200$ Hz
:::answer $\ans{200\ \text{Hz}}$. The nearest multiple of 500 to 1300 is 1500, and 1300 is 200 away from it ✓.
:::more **How far is it to the nearest milestone?**

**Wrong turns**
- 300: above half the rate.
- 1300 mod 500 = 300: stop too early ✓.
- 250.

**Quick:** 1300/500 = 2.6: nearest whole 3: difference 0.4 · 500 = 200 ✓ one line.

**With digital angle:** 2.6 · 2π → −0.4 · 2π: ω = 0.8π ✓.

**Zig-zag picture:** 0 to 250 up, to 500 down, to 750 up, to 1000 down, to 1250 up, 1300: down from 250: 200 ✓.

**Same samples:** 200, 300, 700, 800, 1200, 1300 Hz.

**If the reconstruction filter is wider than f_s/2** (say 350 Hz): one hears 200 **and** 300: read the filter in the question ✓.

**Sampling on purpose too slow:** a 2.4 GHz radio signal is brought down so: band-pass sampling (example 7).
:::remember **1300 − 1500 = 200.**
```

## Getting the signal back: the ideal low-pass filter

Look again at the over-sampled spectrum. The original copy sits alone around 0. To get it back, we need a filter that **keeps everything near 0 and throws away all the other copies**. That is an ideal **low-pass filter (LPF)**.

![Reconstruction: an ideal low-pass filter (dashed box) keeps the copy at 0 and removes the copies at ±fs](fig:ss6-ideal-lpf)

Two things fix the filter.

- **Cut-off frequency $f_c$.** It must let through all of the original, so $f_c \ge f_m$. It must stop the next copy, which starts at $f_s - f_m$, so $f_c \le f_s - f_m$. The usual choice is the middle, $f_c = f_s/2$.
- **Gain $T_s$.** Each copy was multiplied by $f_s$ in sampling. To undo that, the filter's gain is $1/f_s = T_s$.

```formula
**Recovery:** pass the samples through an ideal LPF of gain $T_s$ and cut-off $f_c$ with
$$f_m \le f_c \le f_s - f_m \qquad(\text{usually } f_c = f_s/2)$$
```

### What the filter does in time: sinc interpolation

What does this filter actually do to the row of spikes? Find its impulse response $h(t)$, the inverse Fourier transform of a box of height $T_s$ from $-f_c$ to $f_c$:

$$h(t) = \int_{-f_c}^{f_c}T_s\,e^{j2\pi ft}\,df = T_s\left[\frac{e^{j2\pi ft}}{j2\pi t}\right]_{-f_c}^{f_c} = T_s\,\frac{e^{j2\pi f_ct} - e^{-j2\pi f_ct}}{j2\pi t}$$

The top is $2j\sin(2\pi f_ct)$, so $h(t) = T_s\,\dfrac{\sin(2\pi f_ct)}{\pi t}$. Put $f_c = f_s/2 = 1/(2T_s)$:

$$h(t) = T_s\,\frac{\sin(\pi t/T_s)}{\pi t} = \frac{\sin(\pi t/T_s)}{\pi t/T_s}$$

This shape has a name. Define $\text{sinc}(u) = \dfrac{\sin(\pi u)}{\pi u}$, with $\text{sinc}(0) = 1$. Then $h(t) = \text{sinc}(t/T_s)$.

Each spike of area $x[n]$ at time $nT_s$ makes the filter ring out one sinc of height $x[n]$, centred at $nT_s$. The output is the sum of all these sincs:

```formula
$$x(t) = \sum_{n=-\infty}^{\infty}x[n]\,\text{sinc}\left(\frac{t - nT_s}{T_s}\right), \qquad \text{sinc}(u) = \frac{\sin\pi u}{\pi u}$$
This is **sinc interpolation**: every sample sends out a sinc pulse, and the pulses add up to the original signal.
```

Why does the sum pass exactly through every sample? Each sinc is 1 at its own sample instant, and **exactly 0 at every other sample instant** ($\sin(\pi m) = 0$ for every whole number $m \ne 0$). So at $t = nT_s$ only the $n$-th sinc counts, and the sum equals $x[n]$. Between the samples, the sincs overlap and fill in the smooth curve.

![Sinc interpolation: each sample sends out a sinc (thin, dashed), each zero at the other sample times; their sum (thick) is the smooth signal](fig:ss6-sinc-recon)

## Band-limited by how much? Rules for sums, products and squares

Exams love to hide $f_m$ inside an expression. Each rule below follows from what an operation does to the spectrum.

**Sum.** $x(t) + y(t)$ has spectrum $X(f) + Y(f)$: nothing new is created. So $f_m$ is the **largest** of the two.

**Product.** Multiplication in time is convolution in frequency. Convolving a spectrum that spans $-f_1$ to $f_1$ with one spanning $-f_2$ to $f_2$ gives one spanning $-(f_1 + f_2)$ to $f_1 + f_2$ (when you slide one box over another, they touch over a total width equal to the sum of their widths). So the highest frequency is $f_1 + f_2$. For two sinusoids you can see it directly from trigonometry:

$$\sin A\sin B = \tfrac12[\cos(A - B) - \cos(A + B)]$$

The product holds the **difference** and the **sum** frequencies, and the sum is the highest.

**Square.** $x^2(t) = x(t)\cdot x(t)$ is a product of $x$ with itself, so its highest frequency is $f_m + f_m = 2f_m$. **Squaring doubles the bandwidth.**

**Convolution.** $x(t) * y(t)$ has spectrum $X(f)\,Y(f)$. A product of spectra is non-zero only where **both** are non-zero, so the highest frequency is the **smaller** of the two.

**Time scaling.** $x(at)$ with $a > 1$ is the signal played $a$ times faster, so every frequency is multiplied by $a$: $f_m$ becomes $af_m$. (A tape played at double speed sounds an octave higher.)

**Delay, derivative, integral, multiplying by a constant** change sizes and phases, not which frequencies are present: $f_m$ stays the same.

```remember
- **Sum** of signals: $f_m$ = the largest component.
- **Product:** $f_m$ = the sum of the highest frequencies.
- **Squaring** a signal doubles its bandwidth: $x^2(t)$ has $2f_m$.
- **Convolution:** $f_m$ = the smaller of the two.
- **Time compression** by $a$ ($x(at)$) multiplies the bandwidth by $a$.
- Delay, $d/dt$, integration, scaling by a constant: $f_m$ unchanged.
```

```example Nyquist rate of a product
:::given $\given{s(t) = \sin(500\pi t)\,\sin(700\pi t)}$
:::find $\find{\text{Nyquist rate}}$
:::idea Multiplying makes new tones: sum and difference.
:::step Frequency of the first factor, $f = \omega/2\pi$
$500\pi/2\pi = 250$ Hz
:::step Frequency of the second factor
$700\pi/2\pi = 350$ Hz
:::step Product gives the difference frequency
$350 - 250 = 100$ Hz
:::step and the sum frequency
$350 + 250 = 600$ Hz
:::step Highest is 600 Hz; Nyquist rate $= 2\times600$
$1200$ Hz
:::answer $\ans{1200\ \text{Hz}}$. Trap: taking the larger input (350 Hz, giving 700 Hz) forgets that multiplying creates the sum frequency.
:::more **Two dancers turning at different speeds:** together they make a slow and a fast figure.

**Wrong turns**
- 700.
- 500: twice the smaller.
- 2400.

**Formula:** sin A sin B = ½[cos(A − B) − cos(A + B)] ✓.

**In the spectrum** multiplying is convolving: widths add ✓: valid for any two signals: f_m1 + f_m2.

**Square of a tone:** sin²(500πt): dc and 500 Hz: Nyquist 1000 Hz.

**Three factors:** all three highest are added.

**Convolution instead of product** (x₁ * x₂): spectra multiply: smaller of the two widths ✓: MCQ pair: product: sum; convolution: minimum.

**x(2t):** doubles; x(t/2): halves; x(t − 3): same; dx/dt: same ✓ complete table of the topic.

**AM radio:** voice 5 kHz on 1 MHz: 0.995 to 1.005: low-pass rule says 2.01 MHz; band-pass far less.
:::remember **Product → add the frequencies.**
```

```example Nyquist rate of a sinc and a sinc squared
:::given $\given{x(t) = \text{sinc}(200t) = \dfrac{\sin(200\pi t)}{200\pi t}}$
:::find $\find{\text{Nyquist rate of } x(t) \text{ and of } x^2(t)}$
:::idea Its spectrum is a box, so it has a hard end. Squaring doubles the width.
:::step From the reconstruction filter above: a box spectrum up to $f_c$ gives a sinc whose sine is $\sin(2\pi f_ct)$. Match $2\pi f_c = 200\pi$
$f_c = 100$ Hz, so $x(t)$ is band-limited to $f_m = 100$ Hz
:::step Nyquist rate of $x(t)$: $2\times100$
$200$ Hz
:::step Squaring doubles the bandwidth: $f_m$ of $x^2$
$2\times100 = 200$ Hz
:::step Nyquist rate of $x^2(t)$: $2\times200$
$400$ Hz
:::answer $\ans{200\ \text{Hz and } 400\ \text{Hz}}$. A sinc in time is a box in frequency, so it is perfectly band-limited, a favourite exam fact.
:::more **A box and its shadow:** a sharp box in frequency gives an endless ripple in time.

**Wrong turns**
- 200 as f_m: definition of sinc: sinc(200t) holds sin(200πt), and 200π = 2π · 100 ✓.
- 400 and 800.
- Squaring the frequency.

**Rule:** sinc(at): f_m = a/2, Nyquist rate = a ✓; sinc²(at): 2a. So here one reads: 200 and 400.

**With sin(200πt)/(πt):** same width, only height 200.

**Products:** sinc(100t) · sinc(300t): 50 + 150 = 200: rate 400 ✓; sum: 300; convolution: 100.

**Shape:** sinc² has a triangle as spectrum.

**Sampled just at 200 Hz:** samples 1, 0, 0, 0: a single one: spectrum flat: copies fit seamlessly ✓ beautiful.

**Signals limited in time** (a pulse) are never band-limited: no finite Nyquist rate ✓: statement question.
:::remember **sinc(200t): 100 Hz.** Square: 200 Hz.
```

## Band-pass signals: sampling slower than twice the top

Some signals live only in a band away from zero, for example a radio channel from $f_L = 20$ kHz up to $f_H = 25$ kHz, with nothing below 20 kHz. Its **bandwidth** is $B = f_H - f_L = 5$ kHz. Does it really need $2\times25 = 50$ kHz?

No. The theorem only asks that **copies must not overlap**. Below 20 kHz the spectrum is empty, so there is room for copies to sit there. Try $f_s = 2B = 10$ kHz. The spectrum has a band at 20 to 25 kHz and its mirror at $-25$ to $-20$ kHz. Shifting these by multiples of 10 kHz puts copies at 0 to 5, 5 to 10, 10 to 15, 15 to 20, 20 to 25, 25 to 30 kHz and so on. They sit **edge to edge**, like books on a shelf, with no overlap. A band-pass filter from 20 to 25 kHz then picks out the original.

![Band-pass sampling: a 20 to 25 kHz band sampled at 10 kHz. Copies of the band and its mirror fill the axis edge to edge without overlapping](fig:ss6-bandpass)

This worked so neatly because $f_H$ (25) is a whole number of bandwidths ($5\times5$). In general the copies fit when $f_s = 2f_H/k$, where $k$ is the largest whole number not more than $f_H/B$. (It comes from the same "no overlap" test, applied to the band and to its mirror image; the full working is longer than GATE needs, so here we only check it on the picture. With $k = 5$: $2\times25/5 = 10$ kHz, the rate we just found.)

```formula
**Band-pass sampling** (band from $f_L$ to $f_H$, bandwidth $B = f_H - f_L$):
$$f_{s,\min} = \frac{2f_H}{k}, \quad k = \text{largest whole number} \le \frac{f_H}{B}$$
If $f_H$ is a whole multiple of $B$, this is simply $f_{s,\min} = 2B$.
```

```example Band-pass sampling rate
:::given Band from $\given{f_L = 18\ \text{kHz}}$ to $\given{f_H = 25\ \text{kHz}}$
:::find $\find{f_{s,\min}}$
:::idea The band stands high up, but it is narrow, so the copies can be put in the empty place below.
:::step Bandwidth $B = f_H - f_L$
$25 - 18 = 7$ kHz
:::step $f_H/B$
$25/7 = 3.57$
:::step Largest whole number not more than 3.57
$k = 3$
:::step $f_{s,\min} = 2f_H/k$
$2\times25/3 = 50/3 = 16.7$ kHz
:::answer $\ans{f_{s,\min} \approx 16.7\ \text{kHz}}$, far below the 50 kHz of the low-pass rule, but above $2B = 14$ kHz because 25 is not a whole multiple of 7.
:::more **A tall narrow cupboard fits into the gap** if one chooses the right place.

**Wrong turns**
- 50.
- 14: 2B: only if f_H/B is a whole number ✓.
- k = 4: rounding up: 12.5 kHz: below 2B: impossible.

**Where do the copies land?** f_s = 16.7: 18 → 1.33; 25 → 8.33: band from 1.33 to 8.33 kHz ✓ inside 0 to 8.33.

**Is every rate above 16.7 allowed?** No: windows: 2f_H/k ≤ f_s ≤ 2f_L/(k − 1): k = 3: 16.67 to 18; k = 2: 25 to 36; k = 1: above 50 ✓: between them overlap! E.g. 20 kHz: folding at 20 (= f_s) inside the band: bad.

**Practice:** 17.3 kHz in the middle of the window.

**With 20 to 25 kHz:** ratio 5: f_s = 10 = 2B ✓.

**Used in** software radio, radar.
:::remember **k = whole part of f_H/B, f_s = 2f_H/k.**
```

## Practical sampling

Real hardware cannot make true impulses or brick-wall filters. Three practical points follow.

**1. Anti-aliasing filter.** Real signals are never perfectly band-limited: there is always a little noise at high frequencies. Any of it above $f_s/2$ would fold down and spoil the band we want. So a **low-pass filter is placed before the sampler** to remove everything above $f_s/2$. Once aliasing has happened, nothing can undo it, so the filter must come **first**.

**2. Sample a little above the Nyquist rate (guard band).** Real filters slope down gradually, not like a wall. A guard band between the copies gives that slope room. Audio CDs carry sound up to 20 kHz but sample at 44.1 kHz, not 40 kHz; telephones carry 3.4 kHz and sample at 8 kHz, not 6.8 kHz.

**3. Real pulses, not impulses.**
- **Natural sampling:** the signal is multiplied by a train of short, flat pulses. During each pulse the top **follows the shape of the signal**.
- **Flat-top sampling (sample-and-hold):** each pulse **holds the sampled value constant** for its width. A digital-to-analog converter that holds each value until the next one, making a staircase, is called a **zero-order hold (ZOH)**.

![Zero-order hold: each sample is held flat until the next, giving a staircase that follows the signal](fig:ss6-zoh)

Holding each value for $T_s$ is the same as passing the spikes through a filter whose impulse response is a box of width $T_s$. A box in time is a sinc in frequency (Chapter 4), so the hold multiplies the spectrum by $\text{sinc}(fT_s)$. This dips at higher frequencies: at $f = f_s/2$ it is $\text{sinc}(0.5) = \sin(\pi/2)/(\pi/2) = 2/\pi \approx 0.64$. That droop is the **aperture effect**. It is corrected by an **equalizer** whose gain rises as $1/\text{sinc}$.

```remember
- Anti-aliasing filter: **low-pass, before the sampler**, cut-off at about $f_s/2$.
- Sample a little above $2f_m$ (guard band) because real filters are not ideal.
- Natural sampling: pulse tops follow the signal. Flat-top (sample-and-hold, ZOH): tops are flat.
- Flat-top causes the **aperture effect**: a $\text{sinc}(fT_s)$ high-frequency droop (to 0.64 at $f_s/2$), fixed by an equalizer.
```

## How the exam asks it

![Summary: copies stay apart when fs ≥ 2fm and overlap (aliasing) when fs < 2fm](fig:ss6-alias)

```remember
- Ideal sampling = multiplying by an impulse train; its spectrum is $X_s(f) = f_s\sum_k X(f - kf_s)$: copies at every multiple of $f_s$.
- Nyquist rate $= 2f_m$ (highest frequency); Nyquist interval $= 1/(2f_m)$. Comes from "copies must not overlap": $f_s - f_m \ge f_m$.
- For $x(t)$ squared or multiplied, the highest frequencies add: $x^2(t)$ has $2f_m$.
- A sampled sinusoid of frequency $f$ looks like $|f - kf_s|$, folded into $0$ to $f_s/2$ (alias).
- Recovery: ideal LPF, gain $T_s$, cut-off between $f_m$ and $f_s - f_m$; in time this is sinc interpolation.
- Band-pass signal with $f_H$ a whole multiple of $B$: $f_{s,\min} = 2B$.
- Anti-aliasing filter: low-pass before the sampler.
```

```watchout
- If the copies overlap, **no filter** can undo it. The anti-aliasing filter must act before sampling, not after.
- Sampling a triangle spectrum (zero at $\pm f_m$) at only $f_s = f_m$ makes neighbouring copies overlap so that one copy's falling edge and the next copy's rising edge add up to a **flat** line: the result looks nothing like the original.
- The alias is folded into $0$ to $f_s/2$, not $0$ to $f_s$.
```

**Typical GATE-style question:** The Nyquist rate for x(t) = 5 cos(400πt) + 3 sin(1000πt) is (A) 400 Hz (B) 500 Hz (C) 1000 Hz (D) 1400 Hz. Answer: (C), because the highest frequency is 1000π/2π = 500 Hz, and twice that is 1000 Hz.
