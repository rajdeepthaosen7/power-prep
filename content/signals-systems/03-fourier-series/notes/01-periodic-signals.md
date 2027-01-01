## The story of this chapter

Many things in life repeat. Your heart beats again and again. The mains voltage in your house goes up and down 50 times every second. A song has a beat that comes back every bar. The tick of a clock, the turning of a ceiling fan, the hum of a transformer: all of them repeat.

Signals that repeat are called **periodic**. This chapter is about one big idea: **every periodic signal, however strange its shape, is a sum of simple sine waves.** The square wave from a digital clock, the spiky current of a rectifier, the sound of a violin: each one is a mix of sines. Taking a signal apart into its sines is called the **Fourier series**.

Before we take a signal apart, we need two simple things: how to find **how often** it repeats, and what the **harmonics** are. That is this lesson.

## What "periodic" means

First the symbols.

- **$t$** is time, in seconds (s).
- **$x(t)$** is the value of the signal at time $t$: a voltage in volts, a current in amperes, or just a number.
- **$T$** is a length of time, in seconds.

A signal is periodic if, after some time $T$, it comes back to exactly the same value, and keeps doing so forever. In symbols, $x(t + T) = x(t)$ for **every** $t$. "Every $t$" is important: the whole shape must repeat, not just one point.

![A periodic wave: the shape in one period T0 repeats forever; 2T0 and 3T0 are also periods, but T0 is the smallest](fig:ss3-periodic-def)

Look at the picture. If the wave repeats after $T_0$, then it also repeats after $2T_0$ (repeat twice), after $3T_0$, and so on. So a periodic signal has **many** periods. We pick the **smallest** one and call it the fundamental period.

```definition
A signal is **periodic** if it repeats itself exactly: $x(t + T) = x(t)$ for all $t$. The smallest such $T > 0$ is the **fundamental period** $T_0$ (seconds).
- **Fundamental frequency:** $f_0 = 1/T_0$ (Hz, repeats per second), $\omega_0 = 2\pi/T_0 = 2\pi f_0$ (rad/s).
- Example: the mains repeats every 0.02 s, so $T_0 = 0.02$ s, $f_0 = 50$ Hz, $\omega_0 = 314$ rad/s.
```

Two small facts follow from the definition:
- A **constant** signal $x(t) = 5$ repeats after every $T$, however small. There is no smallest one, so it has **no fundamental period**. We still call it periodic.
- A periodic signal must go on **forever**, in both directions of time. A sine switched on at $t = 0$ is, strictly, not periodic. In practice we treat a long-running signal as periodic.

## The period of one sinusoid

A **sinusoid** is $x(t) = A\sin(\omega t + \theta)$, where
- $A$ is the **amplitude**, the peak value (volts, amperes);
- $\omega$ is the **angular frequency**, in rad/s: how fast the angle $\omega t$ grows;
- $\theta$ is the **phase**, in radians: where the wave starts at $t = 0$.

Why is its period $2\pi/\omega$? The sine of an angle repeats when the angle grows by one full turn, $2\pi$ radians. The angle here is $\omega t + \theta$. In a time $T$ it grows by $\omega T$. So the wave repeats when

$$\omega T = 2\pi \quad\Rightarrow\quad T = \frac{2\pi}{\omega}$$

Notice what is **not** in this answer. The amplitude $A$ only makes the wave taller. The phase $\theta$ only slides it left or right. Neither changes how long one cycle takes.

```formula
$$x(t) = A\sin(\omega t + \theta)\ \text{or}\ A\cos(\omega t + \theta): \qquad T_0 = \frac{2\pi}{\omega}, \qquad f_0 = \frac{\omega}{2\pi}$$
The amplitude $A$ and the phase $\theta$ do not change the period.
```

```example Period of one sinusoid
:::given
$x(t) = 8\sin\left(0.8\pi t + \dfrac\pi4\right)$.
:::find
The fundamental period.
:::idea How long until ωt has gone once round?
:::step Read the angular frequency
$\omega = \given{0.8\pi}$ rad/s
:::step $T = 2\pi/\omega$
$T = \dfrac{2\pi}{0.8\pi}$
:::step The $\pi$ cancels
$T = \dfrac{2}{0.8}$
:::step Divide
$\ans{T = 2.5\ \text{s}}$
:::answer
2.5 s. Sense check: $0.8\pi \times 2.5 = 2\pi$, one full turn ✓. The 8 and the $\pi/4$ play no part. A common wrong answer is 1.25 s, which comes from using $\pi/\omega$.
:::more **A wheel that turns 0.4 times a second:** how long for one turn?

**Wrong turns**
- 1.25: π/ω.
- 0.8 taken as Hz: 1.25 again: f is 0.4 Hz.
- 8 or π/4 put into it.

**Safest thinking:** "ω·T = 2π": put the T of each option in: only one gives a full turn.

**Shift in time:** π/4 is one eighth of a turn: 2.5/8 = 0.3125 s earlier: phase ↔ time.

**Change one thing:** sin(0.8t): without π: T = 7.85 s. In mixed sums (0.8π and 0.8) no common period exists: watch the π.

**|x(t)|:** half the period: 1.25 s: then the wrong answer becomes right.

**Discrete:** sin(0.8πn): 2π/0.8π = 2.5: not whole: N = 5 (two turns): in discrete time the period must be a whole number: the usual follow-up trap. sin(0.8n): never periodic.
:::remember **T = 2π/ω.** Size and phase do not matter.
```

### A trap: squares and absolute values

Squaring a sine, or taking its absolute value, **halves** the period. The negative half-cycle is turned upwards, so it looks exactly like the positive half-cycle, and the shape now repeats twice as often.

You can see it in algebra too. From the double-angle identity, $\cos^2\theta = \dfrac{1 + \cos2\theta}{2}$. The angle has doubled, so the frequency has doubled.

```example Period of a squared cosine
:::given
$x(t) = \cos^2(3t)$.
:::find
The fundamental period.
:::idea A square has no minus, so it repeats twice as often.
:::step Use $\cos^2\theta = \dfrac{1 + \cos 2\theta}{2}$ with $\theta = 3t$
$x(t) = \dfrac12 + \dfrac12\cos 6t$
:::step The only changing part has $\omega = 6$ rad/s
$T = \dfrac{2\pi}{6}$
:::step Simplify
$\ans{T = \dfrac{\pi}{3} \approx 1.05\ \text{s}}$
:::answer
$\pi/3$ s, not $2\pi/3$ s. Sense check: $\cos 3t$ itself has period $2\pi/3$; squaring halves it ✓. The constant $\tfrac12$ does not affect the period.
:::more **A pendulum seen as "how far from the middle":** left and right count alike: twice as often.

**Wrong turns**
- 2π/3.
- π/6: halved twice.
- cos²(3t) = cos(9t²).

**Check by values:** t = 0: 1; t = π/6: cos² 90° = 0; t = π/3: cos² 180° = 1 ✓ again at the start.

**Powers:** even powers halve the period, odd ones (cos³) keep it: cos³θ = (3 cos θ + cos 3θ)/4: the fundamental is still there.

**Mean:** ½; rms of cos²: √(3/8) = 0.612.

**Where?** Power of an ac current: i²R pulses at 100 Hz with 50 Hz mains; torque of a single-phase motor; brightness of a lamp.

**|cos 3t|:** also π/3: same period, other shape: corners, so endless harmonics; cos² has only one: the smoothest way of making all positive.
:::remember **cos² θ = (1 + cos 2θ)/2.**
```

## Adding two periodic signals: the runners on a track

Now the main question of this lesson. Suppose $x_1(t)$ repeats every $T_1$ and $x_2(t)$ repeats every $T_2$. Does their sum $x(t) = x_1(t) + x_2(t)$ repeat? And if so, how often?

Think of two runners on a round track. Runner A completes a lap every 2 minutes. Runner B completes a lap every 3 minutes. They start together at the start line. When are they **both** at the start line again?

- A is at the line at 2, 4, **6**, 8, 10, **12** … minutes.
- B is at the line at 3, **6**, 9, **12** … minutes.

The first time they meet is at **6 minutes**: the **lowest common multiple (LCM)** of 2 and 3.

A sum of two signals is the same story. The sum is back to its starting shape only when **both** parts are back to their starting shapes at the same moment. Part 1 is back after $T_1, 2T_1, 3T_1, \dots$ Part 2 is back after $T_2, 2T_2, 3T_2, \dots$ So the sum repeats after a time $T$ that is a whole number of $T_1$ **and** a whole number of $T_2$:

$$T = m\,T_1 = k\,T_2 \qquad (m, k \text{ whole numbers})$$

The smallest such $T$ is the LCM of $T_1$ and $T_2$.

![Two sines with periods 2 s and 3 s; their sum repeats only after 6 s, the LCM, when both are back at the start together](fig:ss3-lcm-sum)

### When does a common period exist at all?

From $mT_1 = kT_2$ we get

$$\frac{T_1}{T_2} = \frac{k}{m}$$

So a common period exists **only if the ratio $T_1/T_2$ is a ratio of two whole numbers**, that is, a **rational number** (like 2/3, 5, 7/4). If the ratio is irrational (like $\sqrt2$, $\sqrt3$ or $\pi$), no whole numbers $m$ and $k$ can ever make $mT_1$ equal $kT_2$. The runners come close to meeting again and again, but they **never** meet exactly. Then the sum is **not periodic**.

![sin t + sin(√2 t): it looks almost repeating, but no stretch of it ever repeats exactly](fig:ss3-not-periodic)

Since $\omega = 2\pi/T$, the ratio of the frequencies is just the period ratio turned upside down: $\omega_1/\omega_2 = T_2/T_1$. So you can test either ratio.

### The fundamental frequency is the HCF

Working with frequencies is usually quicker. Here is the reasoning.

In one fundamental period $T_0$ of the sum, each part must complete a **whole number** of its own cycles (otherwise that part would not be back at its start). If part $k$ completes $n_k$ cycles, then $T_0 = n_k T_k$. Turn this into frequencies by putting $T_0 = 2\pi/\omega_0$ and $T_k = 2\pi/\omega_k$:

$$\frac{2\pi}{\omega_0} = n_k\frac{2\pi}{\omega_k} \quad\Rightarrow\quad \omega_k = n_k\,\omega_0$$

So **every frequency in the sum is a whole-number multiple of $\omega_0$**. In other words, $\omega_0$ divides every $\omega_k$ exactly: it is a common factor. The fundamental period is the **smallest** $T_0$, which means the **largest** $\omega_0$. The largest common factor is the **highest common factor (HCF)**, also called the greatest common divisor (GCD).

```formula
A sum of periodic signals is periodic **only if** every ratio $T_1/T_2$ (or $\omega_1/\omega_2$) is a **rational number**. Then
$$T_0 = \text{LCM}(T_1, T_2, \dots), \qquad \omega_0 = \text{HCF}(\omega_1, \omega_2, \dots)$$
Each term's frequency is then a whole-number multiple of $\omega_0$.
```

Two shortcuts for awkward numbers:
- **Fractions** (in lowest terms). $\text{HCF}\left(\dfrac{a}{b}, \dfrac{c}{d}\right) = \dfrac{\text{HCF}(a, c)}{\text{LCM}(b, d)}$ and $\text{LCM}\left(\dfrac{a}{b}, \dfrac{c}{d}\right) = \dfrac{\text{LCM}(a, c)}{\text{HCF}(b, d)}$. Or simply put both over a common denominator first.
- **A common factor like $\pi$ or $\sqrt3$.** Take it out, find the HCF of what is left, and put it back. $\text{HCF}(4\pi, 6\pi) = 2\pi$.

```example Fundamental of a sum of three sines
:::given
$v(t) = 30\sin100t + 10\cos300t + 6\sin(500t + \pi/4)$.
:::find
The fundamental frequency, and which harmonic each term is.
:::idea The greatest common step of all frequencies.
:::step List the frequencies (rad/s)
$100,\ 300,\ 500$
:::step Ratios $300/100$ and $500/100$
$3$ and $5$: rational, so the sum is periodic
:::step HCF of 100, 300, 500
$\ans{\omega_0 = 100\ \text{rad/s}}$
:::step Divide each by $\omega_0$
$100/100 = 1,\quad 300/100 = 3,\quad 500/100 = 5$
:::step Fundamental period
$T_0 = 2\pi/100 = 0.0628$ s
:::answer
$\omega_0 = 100$ rad/s. The terms are the 1st, 3rd and 5th harmonics. A common wrong answer is 1500, which is the LCM of the frequencies: the LCM belongs to the **periods**, the HCF to the **frequencies**.
:::more **Three staircases with steps of 100, 300 and 500 cm:** the smallest step fitting all is 100.

**Wrong turns**
- 1500.
- 300: the mean.
- π/4 thought to disturb the period: phases never do.

**If the 100 term were missing:** 300 and 500: HCF 100 all the same: 3rd and 5th harmonics without the first.

**With 100, 300 and 450:** HCF 50: harmonics 2, 6, 9.

**What else is asked of this signal?** rms: √((900 + 100 + 36)/2) = 22.8 V; THD = √(100 + 36)/30 = 38.9%; power in 1 Ω: 518 W.

**What kind of wave?** Only odd harmonics: upper and lower half mirror each other (half-wave symmetry): typical for power systems: transformers and rectifiers make odd ones.

**HCF of decimals:** 0.4 and 0.6: take them times 10: 4 and 6: 2 → 0.2.
:::remember **HCF; each one ÷ HCF = its harmonic.**
```

```example A GATE favourite with π inside
:::given
$x(t) = \sin(4\pi t) + \cos(6\pi t)$.
:::find
The fundamental period.
:::idea Two runners on a ring: when do both stand at the start again?
:::step Periods $T = 2\pi/\omega$
$T_1 = \dfrac{2\pi}{4\pi} = \dfrac12$ s, $\quad T_2 = \dfrac{2\pi}{6\pi} = \dfrac13$ s
:::step Over a common denominator of 6
$T_1 = \dfrac36,\quad T_2 = \dfrac26$
:::step LCM of the tops, over 6
$\dfrac{\text{LCM}(3, 2)}{6} = \dfrac66$
:::step So
$\ans{T_0 = 1\ \text{s}}$
:::step Check by frequencies: $\text{HCF}(4\pi, 6\pi)$
$2\pi$ rad/s, and $2\pi/2\pi = 1$ s ✓
:::answer
1 s. Sense check: in 1 s the first term does 2 cycles and the second does 3, both whole numbers ✓.
:::more **Two bells ring every ½ and every ⅓ minute:** together every full minute.

**Wrong turns**
- LCM of 4 and 6 = 12: LCM of frequencies.
- 1/6: product.
- ½ + ⅓.

**Rule for fractions:** LCM of tops/HCF of bottoms: LCM(1, 1)/HCF(2, 3) = 1/1 ✓.

**By Hz:** 2 Hz and 3 Hz: HCF 1 Hz: T = 1 s: the shortest way: first turn everything to hertz.

**Harmonics:** 2nd and 3rd; none at 1 Hz.

**When the π is only in one:** sin 4πt + cos 6t: ratio irrational: never repeats.

**Difference of phase** or sine/cosine do not matter.

**Power** ½ + ½ = 1.

**In music:** 200 and 300 Hz: a fifth: the ear hears a "missing" ground tone of 100 Hz: this very effect is used in small loudspeakers.
:::remember **LCM of the periods: LCM of the tops over HCF of the bottoms.**
```

```example The fundamental need not be present
:::given
$x(t) = \sin\left(\dfrac t3\right) + \cos\left(\dfrac t2\right)$.
:::find
The fundamental frequency and period.
:::idea The common step may be a tone that is not there at all.
:::step Frequencies
$\omega_1 = \dfrac13,\quad \omega_2 = \dfrac12$ rad/s
:::step Over a common denominator of 6
$\omega_1 = \dfrac26,\quad \omega_2 = \dfrac36$
:::step HCF of the tops, over 6
$\omega_0 = \dfrac{\text{HCF}(2, 3)}{6} = \dfrac16$ rad/s
:::step $T_0 = 2\pi/\omega_0$
$T_0 = 2\pi\times6 = \ans{12\pi\ \text{s}}$
:::step Check by periods: $T_1 = 2\pi\times3 = 6\pi$, $T_2 = 2\pi\times2 = 4\pi$
$\text{LCM}(6\pi, 4\pi) = 12\pi$ ✓
:::answer
$\omega_0 = 1/6$ rad/s, $T_0 = 12\pi \approx 37.7$ s. The two terms are the **2nd** and **3rd** harmonics. There is no term at $\omega_0$ itself, and that is fine: the fundamental frequency is about how often the **whole** sum repeats.
:::more **Two gear wheels that mark the same spot only after 12π seconds.**

**Wrong turns**
- 5/6: added.
- ½ − ⅓ = 1/6: here right by chance; for ⅕ and ½ it gives 3/10 against the true 1/10: so do not subtract.
- LCM of ⅓ and ½ = 1.
- "Not periodic, as the fundamental is missing".

**General for fractions:** HCF of tops/LCM of bottoms: HCF(1, 1)/LCM(3, 2) = 1/6 ✓.

**Compare with the last example:** there times, here frequencies: two rules that mirror each other: learn one, turn it for the other.

**Fourier series here:** b₂ = 1, a₃ = 1; all others 0.

**Exam trap:** "the fundamental component": size 0; "fundamental frequency": 1/6: two different things.

**Hertz:** 0.0265 Hz.
:::remember **HCF of ⅓ and ½ is 1/6. Same bottom first.**
```

### A product: turn it into a sum first

A product of two sinusoids is not in the "sum" form, so first use a product-to-sum identity, such as $\sin A\cos B = \tfrac12\left[\sin(A+B) + \sin(A-B)\right]$.

```example Product of two sinusoids
:::given
$x(t) = \sin 2t\cdot\cos 3t$.
:::find
The fundamental period.
:::idea A product hides two other frequencies: sum and difference.
:::step Product to sum with $A = 2t$, $B = 3t$
$x(t) = \dfrac12\left[\sin 5t + \sin(-t)\right]$
:::step $\sin(-t) = -\sin t$
$x(t) = \dfrac12\sin 5t - \dfrac12\sin t$
:::step Frequencies 5 and 1 rad/s; HCF
$\omega_0 = 1$ rad/s
:::step Period
$\ans{T_0 = 2\pi\ \text{s}}$
:::answer
$2\pi$ s. Sense check: the factor periods are $\pi$ and $2\pi/3$; their LCM is also $2\pi$ ✓.
:::more **Two tones multiplied:** a slow one that beats and a quick one.

**Wrong turns**
- HCF of 2 and 3 = 1: right number, by luck! For sin 2t · cos 4t: HCF 2: T = π, by sums: 6 and 2: HCF 2 ✓; for sin 3t · cos 3t: ½ sin 6t: HCF(3, 3) = 3 would say 2π/3, true π/3 ✗. So always turn it into a sum.
- Period 2π/6.

**Four formulas:** sin·cos → sines; cos·cos → ½[cos(A − B) + cos(A + B)]; sin·sin → ½[cos(A − B) − cos(A + B)].

**Where?** Amplitude modulation: carrier × message: two side bands; single-phase power; mixer in a radio.

**Mean value:** 0: unequal frequencies; for equal ones a constant remains.

**Triple products** (sin t · cos 2t · cos 4t): take two of them first, then the third, step by step.

**Spectrum:** lines at 1 and 5, heights ½.
:::remember **sin A cos B = ½[sin(A + B) + sin(A − B)].**
```

```example Which one is not periodic?
:::given
(A) $\cos\pi t + \cos\pi t$ (B) $\cos\sqrt3t + \cos3\sqrt3t$ (C) $\sin t + \cos 5t$ (D) $\sin t + \cos\sqrt3 t$.
:::find
Which sums are periodic.
:::idea Only the ratio matters, not the root itself.
:::step (A) is $2\cos\pi t$, one frequency
periodic, $T = 2\pi/\pi = 2$ s
:::step (B) ratio $3\sqrt3/\sqrt3$
$3$: rational, periodic, $\omega_0 = \sqrt3$ rad/s
:::step (C) ratio $5/1$
$5$: rational, periodic, $T = 2\pi$ s
:::step (D) ratio $\sqrt3/1$
irrational: **not periodic**
:::answer
(A), (B), (C) are periodic; only (D) is not. A $\sqrt3$ in **both** terms (as in B) cancels in the ratio, so it does no harm. A $\sqrt3$ in only **one** term (as in D) spoils it. In the same way $\sin\pi t + \sin t$ has ratio $\pi$, so it is not periodic.
:::more **Two walkers whose step lengths have no common measure** never step in line again.

**Wrong turns**
- (B) rejected because √3 is irrational.
- (D) approximated by 1.732 = 433/250: then "periodic": in theory no.
- (A) treated as two terms with problems.

**Quick test:** divide both frequencies: fraction → yes.

**Three terms:** each pair must be rational: 1, 2, √3: no.

**Almost periodic:** (D) comes as near to its start as one likes, but never exactly.

**In practice** every measured frequency is a rational number with a tolerance: question of theory; but beat patterns of two generators not synchronised look just so.

**Constant + periodic:** periodic. **e^(−t) sin t, sin t · u(t):** not periodic: must repeat for all time, also the past: other favourite options.

**Product or chirp sin(t²):** not periodic.
:::remember **√3 in both: fine. In one only: not periodic.**
```

## Periodic signals are power signals

Recall from chapter 1: the **energy** of a signal is $E = \int|x(t)|^2dt$ over all time, and its **average power** is the energy per second over a long time.

Let one period hold an energy $E_1$ (a finite number). A periodic signal has an endless number of periods, each with the same $E_1$. So the total energy is $E_1 + E_1 + E_1 + \cdots$, which is **infinite**. But the energy **per second** is the same in every period: $E_1/T_0$, a finite number. So the average power is finite.

```formula
$$P = \frac{1}{T_0}\int_{T_0}|x(t)|^2\,dt \qquad (\text{average over any one period})$$
A periodic signal has **infinite energy** but **finite average power**: it is a **power signal**.
```

Here $\int_{T_0}$ means "integrate over any one full period", for example from $0$ to $T_0$ or from $-T_0/2$ to $T_0/2$. Every period holds the same area, so the choice does not matter.

## Harmonics: the notes inside a sound

We saw that in a periodic sum, every frequency is a whole-number multiple of $\omega_0$. The same is true for **any** periodic signal. The reason is the one we used above: anything that is to repeat every $T_0$ must fit a **whole number of cycles** into $T_0$. A sine with $1\tfrac12$ cycles in $T_0$ would end at a different point than it started, so the next period would not match. The only sines that fit are those with exactly $1, 2, 3, \dots$ cycles in $T_0$, that is, frequencies $\omega_0, 2\omega_0, 3\omega_0, \dots$

![The fundamental fits 1 cycle into T0, the 2nd harmonic 2 cycles, the 3rd harmonic 3 cycles: each is back at its start at T0](fig:ss3-harmonics)

```definition
A periodic signal with fundamental $\omega_0$ can contain only the frequencies $n\omega_0$, where $n = 1, 2, 3, \dots$ is the **harmonic number**.
- The component at $n\omega_0$ is the **$n$th harmonic**. The 1st harmonic is the **fundamental**.
- The constant part (the average value) is the **DC component**, the **zeroth harmonic** ($n = 0$).
- Example: on 50 Hz mains, the 3rd harmonic is at 150 Hz and the 5th at 250 Hz.
```

### Music and the prism
<!-- gate: skip -->

Play the note A on a violin, then on a flute. Both notes have the same fundamental, 440 Hz, and a tuner shows the same note. Yet you can tell at once which is which. Why? Because each instrument also sends out the harmonics, 880 Hz, 1320 Hz, 1760 Hz …, and each instrument has its **own mix** of them. The violin is rich in high harmonics and sounds bright. The flute has very few and sounds pure and soft. Musicians call this mix the **timbre** (tone colour).

![Two waves with the same fundamental but a different mix of harmonics: the shapes, and the bar charts of their harmonics, are different](fig:ss3-timbre)

A glass prism does the same thing to light. White light goes in. A spread of colours comes out, each colour at its own angle. The prism does not create the colours; they were inside the white light all along, mixed together. The prism only **separates** them.

![A prism splits white light into colours; the Fourier series splits a periodic wave into DC plus its harmonics](fig:ss3-prism)

The Fourier series (next lesson) is the prism for signals. A periodic signal goes in. Out comes a list: how much DC, how much fundamental, how much 2nd harmonic, and so on. Drawn as bars against frequency, this list is called the **spectrum** of the signal.

```remember
- A periodic signal = DC + fundamental + harmonics. Nothing else is allowed.
- The harmonics sit only at $\omega_0, 2\omega_0, 3\omega_0, \dots$: the spectrum of a periodic signal is a set of separate lines, never a smooth spread.
- Two signals with the same fundamental can have very different shapes: the shape is decided by the mix of harmonics.
```

## How the exam asks it

```remember
- Single sinusoid: $T_0 = 2\pi/\omega$; amplitude and phase do not change the period.
- $\sin^2$, $\cos^2$, $|\sin|$: the period **halves**.
- Sum is periodic only if every frequency ratio is **rational**. Then $\omega_0 = \text{HCF}$ of the frequencies and $T_0 = \text{LCM}$ of the periods.
- The fundamental frequency need not be present in the signal (e.g. $\sin\tfrac t3 + \cos\tfrac t2$).
- $\sin t + \cos\sqrt3t$ and $\sin\pi t + \sin t$: not periodic. $\cos\sqrt3t + \cos3\sqrt3t$: periodic (ratio 3).
- A periodic signal has infinite energy but finite average power: it is a **power signal**.
- A periodic signal contains only the harmonics $n\omega_0$ (and DC).
```

```watchout
- Use the **HCF** of the frequencies, not the LCM. (LCM is for the periods.)
- $T = 2\pi/\omega$, not $\pi/\omega$.
- Turn a product of sinusoids into a sum before finding the period.
```

**Typical GATE-style question:** The fundamental period of $x(t) = \sin(4\pi t) + \cos(6\pi t)$ is (A) 1/2 (B) 1/3 (C) 1 (D) 1/6. Answer: (C), since $\text{HCF}(4\pi, 6\pi) = 2\pi$ rad/s and $T_0 = 2\pi/2\pi = 1$ s.
