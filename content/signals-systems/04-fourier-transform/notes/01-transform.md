## From a sum of notes to a smooth spectrum

Hold a glass prism in sunlight. White light goes in, and a band of colours comes out: red, orange, yellow, … violet. The prism does not add anything. It only **sorts** the light by frequency and shows how much of each colour was hiding inside.

The Fourier series (chapter 3) did this for a **periodic** signal. A periodic signal is like one musical note held forever: it is made of a fundamental frequency and its harmonics (2 times, 3 times, … the fundamental). So its spectrum is a set of separate **lines**.

But most real signals are **not** periodic. A single clap. One radar pulse. One spoken word. They happen once and are gone. Such a signal contains not a few separate frequencies but a smooth **spread** of frequencies. The tool that sorts a non-periodic signal into its frequencies, like the prism, is the **Fourier transform**.

In this lesson we will not just write the formula down. We will **build** it out of the Fourier series, by letting the period grow longer and longer. Then we will work out the standard pairs one by one from the definition.

## The symbols we need

```definition
- **$t$**: time, in seconds (s).
- **$\omega$**: angular frequency, in rad/s. $\omega = 2\pi f$, where $f$ is the ordinary frequency in hertz (Hz). So 50 Hz is $\omega = 314$ rad/s.
- **$T_0$**: the period of a periodic signal (s). Its fundamental angular frequency is $\omega_0 = 2\pi/T_0$. For $T_0 = 4$ s, $\omega_0 = \pi/2 = 1.57$ rad/s.
- **$C_n$**: the $n$th **exponential Fourier series coefficient** (chapter 3): $x_T(t) = \sum_n C_n e^{jn\omega_0t}$ with $C_n = \dfrac{1}{T_0}\displaystyle\int_{-T_0/2}^{T_0/2} x_T(t)e^{-jn\omega_0t}dt$. It is the amount of the frequency $n\omega_0$ in the signal.
- **$x(t)$**: a **non-periodic** signal (a single pulse, one burst). **$X(\omega)$**: its Fourier transform (the spectrum we are about to build). Some books write $X(j\omega)$; it is the same thing.
```

## Step 1: a pulse train and its lines

Take one rectangular pulse $x(t)$: height 1, width $\tau$ (tau, in seconds), centred at $t = 0$. Now repeat it every $T_0$ seconds. This gives a periodic **pulse train** $x_T(t)$. The Fourier series of this train has lines at $0, \pm\omega_0, \pm2\omega_0, \dots$

Look at the formula for $C_n$. Over one period, from $-T_0/2$ to $T_0/2$, the train is just our single pulse $x(t)$, and outside that period the single pulse is zero anyway. So the limits can be stretched to $-\infty$ and $+\infty$ without changing anything:

$$C_n = \frac{1}{T_0}\int_{-\infty}^{\infty}x(t)e^{-jn\omega_0t}dt$$

The integral on the right does not depend on $T_0$ at all. It depends only on the single pulse and on the frequency $n\omega_0$. Give it a name. For **any** frequency $\omega$, define

$$X(\omega) = \int_{-\infty}^{\infty}x(t)e^{-j\omega t}dt$$

Then the line at frequency $n\omega_0$ is simply

$$T_0\,C_n = X(n\omega_0)$$

Read it in plain words: **the lines of the pulse train, multiplied by $T_0$, all sit on one fixed curve $X(\omega)$.** Changing the period does not change the curve. It only changes **where along the curve** the lines are placed, because the spacing between them is $\omega_0 = 2\pi/T_0$.

![The same pulse repeated every 2τ, 4τ and 8τ: the lines T0·Cn sit on one fixed curve and crowd together as T0 grows](fig:ss4-period-grow)

```example One curve, two periods
:::given
A pulse of height 1 and width $\tau = 1$ s, centred at 0. It is repeated with period $T_0 = 4$ s (train A) and with $T_0 = 8$ s (train B).
:::find
The line at $\omega = \pi/2$ rad/s in each train: $C_n$ and $T_0C_n$.
:::idea The more rarely the pulse comes, the closer the lines stand and the smaller they are. Their outline stays.
:::step $C_n = \dfrac{1}{T_0}\displaystyle\int_{-1/2}^{1/2}e^{-jn\omega_0t}dt$; the integral is $\left[\dfrac{e^{-jn\omega_0t}}{-jn\omega_0}\right]_{-1/2}^{1/2}$
$\dfrac{e^{jn\omega_0/2} - e^{-jn\omega_0/2}}{jn\omega_0} = \dfrac{2\sin(n\omega_0/2)}{n\omega_0}$
:::step At $n\omega_0 = \pi/2$: $\sin(\pi/4)$
$0.7071$
:::step The integral: $\dfrac{2\times0.7071}{\pi/2} = \dfrac{1.4142}{1.5708}$
$0.900$
:::step Train A: $\omega_0 = 2\pi/4 = \pi/2$, so this is $n = 1$; $C_1 = 0.900/4$
$\given{C_1 = 0.225}$, $\;T_0C_1 = 0.900$
:::step Train B: $\omega_0 = 2\pi/8 = \pi/4$, so this is $n = 2$; $C_2 = 0.900/8$
$\given{C_2 = 0.1125}$, $\;T_0C_2 = 0.900$
:::answer
The line itself halves when the period doubles ($0.225 \to 0.1125$), because the same pulse is now shared out over a longer time. But $T_0C_n = 0.900$ in both: the same point on the same curve $X(\omega)$.
:::more **The same comb seen from nearer and nearer:** the teeth stand closer, the outline of the hand that shaped it stays.

**Wrong turns**
- C_n equal in both trains: only T₀C_n is equal: 0.900.
- n = 1 used in both: in train B the line at π/2 is number 2.
- "Twice the period, half the heights, so half the spectrum": the transform describes **one** pulse; it does not know the period.

**In numbers:** A: C₁ = 0.900/4 = 0.225; B: C₂ = 0.900/8 = 0.1125 ✓ half as high, but twice as many lines per hertz: the total stays.

**At n = 0:** T₀C₀ = 1 = area of the pulse ✓ both.

**The step to the transform:** T₀ → ∞: lines melt together: X(ω) = T₀C_n. So each Fourier series is a transform with samples taken from it: C_n = X(nω₀)/T₀. This formula saves work: find X once and you have the series for every period.

**Where it is met:** a spectrum analyser shows single lines for a repeating pulse, and a smooth curve for a single one.
:::remember **T₀C_n is the curve X(ω).**
```

## Step 2: let the period grow to infinity

Now let $T_0$ grow without limit. Three things happen, and the picture above shows all three.

1. The pulses move apart. In the limit only **one** pulse is left, at $t = 0$. The periodic train becomes our non-periodic $x(t)$.
2. The spacing $\omega_0 = 2\pi/T_0$ shrinks towards zero. The lines crowd together until they fill the whole curve.
3. Each line $C_n = X(n\omega_0)/T_0$ shrinks towards zero, but $T_0C_n$ stays on the curve $X(\omega)$.

Now rebuild the signal. The Fourier series says

$$x_T(t) = \sum_{n=-\infty}^{\infty}C_n e^{jn\omega_0t}$$

Put $C_n = X(n\omega_0)/T_0$, and use $\dfrac{1}{T_0} = \dfrac{\omega_0}{2\pi}$ (just the definition $\omega_0 = 2\pi/T_0$ turned around):

$$x_T(t) = \frac{1}{2\pi}\sum_{n=-\infty}^{\infty}X(n\omega_0)\,e^{jn\omega_0t}\,\omega_0$$

Look at the sum. Each term is (a height, $X(n\omega_0)e^{jn\omega_0t}$) × (a width, $\omega_0$). That is the area of a thin strip. Adding thin strips is exactly how an integral is defined. As $T_0 \to \infty$, the strip width $\omega_0$ becomes the tiny $d\omega$, the points $n\omega_0$ become every value of $\omega$, and the sum becomes an integral:

$$x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}X(\omega)e^{j\omega t}d\omega$$

This is where the famous $\dfrac{1}{2\pi}$ comes from: it is the $\dfrac{1}{T_0} = \dfrac{\omega_0}{2\pi}$ of the Fourier series, with $\omega_0$ turned into $d\omega$. (A strict proof needs careful limits. This strip argument is the honest idea behind it and is all GATE needs.)

```formula
**Fourier transform pair** (ω form):
$$X(\omega) = \int_{-\infty}^{\infty}x(t)e^{-j\omega t}dt \qquad\text{(analysis: signal → spectrum)}$$
$$x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}X(\omega)e^{j\omega t}d\omega \qquad\text{(synthesis, inverse: spectrum → signal)}$$
We write $x(t) \leftrightarrow X(\omega)$.
```

Notice the two signs: $e^{-j\omega t}$ in the analysis, $e^{+j\omega t}$ in the synthesis. And the $\dfrac{1}{2\pi}$ sits only in the inverse.

### The same pair in hertz

Many GATE questions use $f$ instead of $\omega$. Put $\omega = 2\pi f$, so $d\omega = 2\pi\,df$. The $2\pi$ from $d\omega$ cancels the $\dfrac{1}{2\pi}$, and the pair becomes neat and symmetric:

```formula
**f form:** $\;X(f) = \displaystyle\int_{-\infty}^{\infty}x(t)e^{-j2\pi ft}dt, \qquad x(t) = \int_{-\infty}^{\infty}X(f)e^{j2\pi ft}df$
(no $2\pi$ in front of either integral). $X(f)$ is simply $X(\omega)$ read at $\omega = 2\pi f$.
```

## What $X(\omega)$ really tells us

In the Fourier series each line is a definite **amount**, like separate coins on a table. In the transform the amount is spread smoothly along the frequency axis, like sand poured along a line. You can't ask "how much sand is at exactly this point?" (the answer is zero). You can only ask "how much sand per centimetre here?" That is a **density**.

$X(\omega)$ is such a density: the amount of the signal **per unit of frequency** near $\omega$. That is why its unit is (unit of $x$) × seconds. If $x(t)$ is in volts, $X(\omega)$ is in volt-seconds (V·s), that is, volts per hertz.

$X(\omega)$ is a complex number at each frequency, so we draw it as two pictures:

```definition
- **Magnitude spectrum** $|X(\omega)|$: how much of each frequency is present.
- **Phase spectrum** $\angle X(\omega)$: how each frequency component is shifted in time (its starting angle).
- **$X(0) = \displaystyle\int_{-\infty}^{\infty}x(t)\,dt$**: put $\omega = 0$ in the definition and $e^{0} = 1$. So the spectrum at zero frequency is just the **area** under the signal. This is a quick check on every answer.
```

## When does the transform exist?

The integral $\int x(t)e^{-j\omega t}dt$ must give a finite number. Since $|e^{-j\omega t}| = 1$, it is enough that the area under $|x(t)|$ is finite:

```definition
**Existence (sufficient condition):** $x(t)$ is **absolutely integrable**, $\displaystyle\int_{-\infty}^{\infty}|x(t)|\,dt < \infty$, and (Dirichlet conditions) it has only a finite number of maxima, minima and finite jumps in any finite time.
```

Example: $e^{-2t}u(t)$ (where $u(t)$ is the unit step: 0 before $t = 0$, 1 after) has area $\int_0^\infty e^{-2t}dt = 1/2$. Finite, so it has an ordinary transform. A pulse, a decaying exponential: all fine.

But a constant, a step or a cosine goes on forever; its area is infinite. Their transforms still exist in a wider sense, by allowing **impulses** $\delta(\omega)$ in the spectrum. We will meet them below.

### The link with the Laplace transform

The (two-sided) Laplace transform is $X(s) = \int x(t)e^{-st}dt$ with $s = \sigma + j\omega$. Put $\sigma = 0$, that is $s = j\omega$, and it becomes the Fourier transform. So:

```formula
$$X(\omega) = X(s)\big|_{s = j\omega}\quad\text{only when the } j\omega \text{ axis lies inside the ROC of } X(s)$$
```

(ROC = region of convergence: the values of $s$ for which the Laplace integral is finite.)
- $e^{-3t}u(t)$: $X(s) = \dfrac{1}{s+3}$, ROC $\text{Re}(s) > -3$. The $j\omega$ axis ($\text{Re}(s) = 0$) is inside. So $X(\omega) = \dfrac{1}{3 + j\omega}$. ✓
- $e^{2t}u(t)$: ROC $\text{Re}(s) > 2$. The axis is outside: the signal grows, and it has **no** Fourier transform.
- $u(t)$: ROC $\text{Re}(s) > 0$. The axis is the **edge** of the ROC, so $1/s$ with $s = j\omega$ is **not** the whole answer. We will see that an impulse must be added.

## The standard pairs, worked out one by one

### Pair 1: the rectangular pulse gives a sinc

Let $x(t) = A$ for $|t| < \tau/2$ and 0 elsewhere (height $A$, width $\tau$). The integral only runs over the pulse:

$$X(\omega) = A\int_{-\tau/2}^{\tau/2}e^{-j\omega t}dt = A\left[\frac{e^{-j\omega t}}{-j\omega}\right]_{-\tau/2}^{\tau/2} = A\,\frac{e^{j\omega\tau/2} - e^{-j\omega\tau/2}}{j\omega}$$

The top is $2j\sin(\omega\tau/2)$ (Euler: $e^{j\theta} - e^{-j\theta} = 2j\sin\theta$). The $j$ cancels:

$$X(\omega) = \frac{2A\sin(\omega\tau/2)}{\omega} = A\tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2}$$

The shape $\dfrac{\sin u}{u}$ is so common that it has a name.

```definition
**sinc function:** $\text{sinc}(x) = \dfrac{\sin(\pi x)}{\pi x}$, with $\text{sinc}(0) = 1$. It is 1 at $x = 0$ and zero at $x = \pm1, \pm2, \dots$
Since $\omega\tau/2 = \pi f\tau$, the pulse's spectrum is $A\tau\,\text{sinc}(f\tau)$.
```

```formula
$$A\ \text{for}\ |t| < \tfrac{\tau}{2} \quad\leftrightarrow\quad A\tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2} = A\tau\,\text{sinc}(f\tau)$$
Peak $A\tau$ at $\omega = 0$ (= area of the pulse). Zeros at $\omega = \pm\dfrac{2\pi}{\tau}, \pm\dfrac{4\pi}{\tau}, \dots$, that is at $f = \pm\dfrac{1}{\tau}, \pm\dfrac{2}{\tau}, \dots$
```

Why zeros there? At $f = 1/\tau$ exactly one full cycle of the sine fits inside the pulse. Its positive half and negative half cancel, so the pulse contains none of that frequency.

![A rectangular pulse and its sinc-shaped spectrum](fig:ss4-sinc)

```example Rectangular pulse of width 2
:::given
$x(t) = 1$ for $|t| < 1$, 0 otherwise.
:::find
$X(\omega)$.
:::idea A box in time makes a ripple in frequency.
:::step $\int_{-1}^{1}e^{-j\omega t}dt$
$\left[\dfrac{e^{-j\omega t}}{-j\omega}\right]_{-1}^{1}$
:::step Put in the limits
$\dfrac{e^{j\omega} - e^{-j\omega}}{j\omega}$
:::step Euler: top $= 2j\sin\omega$
$\dfrac{2j\sin\omega}{j\omega}$
:::step Cancel $j$
$\ans{X(\omega) = \dfrac{2\sin\omega}{\omega}}$
:::answer
$X(\omega) = \dfrac{2\sin\omega}{\omega}$. Check: as $\omega \to 0$, $\sin\omega \approx \omega$, so $X(0) = 2$ = area of the pulse (height 1 × width 2) ✓. First zero at $\omega = \pi$, which is $2\pi/\tau$ with $\tau = 2$ ✓.
:::more **A short clap contains every tone,** a long hum only one.

**Wrong turns**
- 2 sin(2ω)/ω: full width put in place of half width.
- Zero at π/2.
- sin ω/ω: factor 2 lost; X(0) = 1 would not be the area.
- "sinc" with or without π: books differ: write the sine out.

**General:** height A, half width c: 2A sin(cω)/ω ✓: the one form to keep.

**Height and zeros:** first side lobe −0.217 · 2 = −0.43 at ω = 4.49.

**Energy check:** the pulse has energy 2 · 1² = 2, so ∫|X|² dω = 4π.

**Change one thing**
- Width doubled: twice as high, half as wide.
- Height doubled: everything doubled.
- Moved to 0 to 2: only an extra angle.

**Where?** Antenna: the same formula gives the beam of an opening; a wide dish makes a narrow beam. In optics: light behind a slit.
:::remember **Width 2: 2 sin ω/ω. X(0) = area.**
```

```example A 1 ms pulse in hertz
:::given
A 5 V pulse lasting $\tau = 1$ ms.
:::find
Its spectrum at $f = 0$ and its first zero.
:::idea Short pulse, wide spectrum.
:::step $X(0) = A\tau = 5\times0.001$
$0.005$ V·s
:::step First zero at $f = 1/\tau = 1/0.001$
$1000$ Hz
:::answer
$X(0) = 5$ mV·s and the first zero is at 1 kHz. Most of the pulse's content lies below about 1 kHz.
:::more **The length of a flash decides how wide the road must be** for it to pass.

**Wrong turns**
- 5 as X(0): height for area.
- 1/2τ = 500 Hz: that is the minimum bandwidth for pulse **trains**, not the first zero.
- 2π · 1000 given in Hz.

**All zeros:** 1, 2, 3 kHz: multiples of 1/τ.

**90% of the energy** lies below the first zero.

**For data lines:** pulses of 1 µs need about 1 MHz, of 1 ns 1 GHz: faster data, broader line. That is the whole reason for optical fibre.

**The rule of thumb for scopes:** bandwidth × rise time = 0.35: same thought.

**Change one thing:** 5 ms: zeros at 200 Hz steps, X(0) = 25 mV·s: longer, higher, narrower ✓.

**A lightning stroke** of 50 µs has its content below 20 kHz: therefore it crackles in medium wave radio only weakly, and strongly in the low bands.
:::remember **First zero at 1/τ in Hz.**
```

### Pair 2: the one-sided exponential $e^{-at}u(t)$

Let $x(t) = e^{-at}$ for $t > 0$ and 0 before, with $a > 0$ (it decays). Then

$$X(\omega) = \int_0^\infty e^{-at}e^{-j\omega t}dt = \int_0^\infty e^{-(a+j\omega)t}dt = \left[\frac{e^{-(a+j\omega)t}}{-(a+j\omega)}\right]_0^\infty$$

At $t \to \infty$: $e^{-at} \to 0$ (this is why we need $a > 0$), and $|e^{-j\omega t}| = 1$ stays bounded, so the top limit gives 0. At $t = 0$ the top is 1. So

$$X(\omega) = 0 - \frac{1}{-(a + j\omega)} = \frac{1}{a + j\omega}$$

Split it into magnitude and phase. For a fraction $1/(a + j\omega)$ the size is $1/\sqrt{a^2 + \omega^2}$ and the angle is $0 - \tan^{-1}(\omega/a)$.

```formula
$$e^{-at}u(t)\ (a > 0) \quad\leftrightarrow\quad \frac{1}{a + j\omega}, \qquad |X| = \frac{1}{\sqrt{a^2 + \omega^2}}, \qquad \angle X = -\tan^{-1}\frac{\omega}{a}$$
```

![e^(−at)u(t), its magnitude and phase spectrum; below, the two-sided e^(−a|t|) and its real spectrum](fig:ss4-exp-pair)

The magnitude is largest at $\omega = 0$ and falls slowly at high frequency: the jump at $t = 0$ needs some high frequencies. The phase goes from $+90^\circ$ to $-90^\circ$ and is $-45^\circ$ at $\omega = a$.

```example Reading the spectrum of e^(−2t)u(t)
:::given
$x(t) = e^{-2t}u(t)$, so $a = 2$.
:::find
$|X|$ and $\angle X$ at $\omega = 0$ and $\omega = 2$ rad/s.
:::idea Put in ω and take size and angle.
:::step At $\omega = 0$: $|X| = 1/\sqrt{4 + 0}$
$1/2 = 0.5$, phase $0^\circ$
:::step At $\omega = 2$: $a^2 + \omega^2 = 4 + 4$
$8$
:::step $|X| = 1/\sqrt8 = 1/2.828$
$0.354$
:::step Phase $= -\tan^{-1}(2/2) = -\tan^{-1}1$
$-45^\circ$
:::answer
$X(0) = 0.5$ and $X(2) = 0.354\angle{-45^\circ}$. Check: the area under $e^{-2t}$ is $1/2$ ✓. At $\omega = a$ the magnitude is $1/\sqrt2$ of its peak, like the cut-off of an RC circuit (topic 3).
:::more **A bell that dies out:** the quicker it dies, the less one can tell its tone.

**Wrong turns**
- 1/(2 + 2) = 0.25: sizes added without the right angle.
- +45°.
- 0.5 · 45° = 22.5: size and angle multiplied.

**Real and imaginary part:** 1/(2 + j2) = 0.25 − j0.25 ✓ size 0.354.

**General table (ω/a)**

| ω/a | size | angle |
|---|---|---|
| 0 | 1/a | 0° |
| 0.5 | 0.894/a | −26.6° |
| 1 | 0.707/a | −45° |
| 2 | 0.447/a | −63° |
| 10 | 0.1/a | −84° |

The same numbers as RC filter and first-order Bode plot ✓ learn once.

**Condition:** a > 0. For e^(+2t)u(t) no transform; e^(+2t)u(−t) has one: 1/(2 − jω).

**From Laplace:** s = jω in 1/(s + 2): allowed only when the jω axis lies in the region of convergence.

**Even size, odd angle:** as for every real signal.
:::remember **1/√(a² + ω²), −tan⁻¹(ω/a).**
```

### Pair 3: the two-sided exponential $e^{-a|t|}$

Now the signal decays on **both** sides: $e^{-a|t|}$. For $t < 0$, $|t| = -t$, so the signal there is $e^{at}$. Split the integral at 0:

$$X(\omega) = \int_{-\infty}^{0}e^{at}e^{-j\omega t}dt + \int_0^\infty e^{-at}e^{-j\omega t}dt$$

The second part is Pair 2: $\dfrac{1}{a + j\omega}$. The first part is $\displaystyle\int_{-\infty}^0 e^{(a - j\omega)t}dt = \left[\frac{e^{(a-j\omega)t}}{a - j\omega}\right]_{-\infty}^{0} = \frac{1}{a - j\omega}$ (at $-\infty$, $e^{at} \to 0$). Add them over a common bottom, $(a - j\omega)(a + j\omega) = a^2 + \omega^2$:

$$X(\omega) = \frac{(a + j\omega) + (a - j\omega)}{a^2 + \omega^2} = \frac{2a}{a^2 + \omega^2}$$

```formula
$$e^{-a|t|}\ (a > 0) \quad\leftrightarrow\quad \frac{2a}{a^2 + \omega^2}\quad\text{(real, even, never negative)}$$
```

The $j$ parts cancelled and the answer is **real**. That is no accident: the signal is **even** (a mirror image about $t = 0$). Topic 2 shows that every real, even signal has a real, even spectrum.

```example Two-sided exponential
:::given
$x(t) = e^{-3|t|}$.
:::find
$X(0)$ and $X(3)$, and check $X(0)$ against the area.
:::idea Both halves together are symmetric, so the result is real.
:::step $X(0) = \dfrac{2\times3}{9 + 0}$
$\dfrac{6}{9} = 0.667$
:::step $X(3) = \dfrac{6}{9 + 9}$
$\dfrac{6}{18} = 0.333$
:::step Area: each side $\int_0^\infty e^{-3t}dt = 1/3$; two sides
$2\times\dfrac13 = 0.667$
:::answer
$X(0) = 2/3$ = the area ✓, and at $\omega = a = 3$ the spectrum is half its peak.
:::more **A tent with a sharp top:** no left, no right preference, so no angle in the spectrum.

**Wrong turns**
- 1/(3 + jω) twice the same: 2/(3 + jω): the left half has −jω: 1/(3 + jω) + 1/(3 − jω) = 6/(9 + ω²) ✓.
- 3/(9 + ω²).
- X(3) = 0.47: "one over root 2": here it falls with the square: ½.

**How fast does it fall?** With 1/ω²: since the signal has no jump, only a corner. A jump gives 1/ω; a corner 1/ω²; smooth: quicker: a rule for quick guesses in MCQs.

**x(0) back:** (1/2π)∫6/(9 + ω²)dω = (1/2π) · 6 · π/3 = 1 ✓.

**Energy:** ∫e^(−6|t|)dt = ⅓.

**Its partner by duality:** 1/(1 + t²) ↔ π e^(−|ω|).

**In probability** the same curve is the Laplace density.

**Odd relative:** sgn(t)e^(−3|t|) ↔ −2jω/(9 + ω²).
:::remember **2a/(a² + ω²).**
```

### Pair 4: the impulse

The unit impulse $\delta(t)$ is a pulse so short that it has zero width but area 1 (chapter 1). Its key rule is **sifting**: inside an integral, $\delta(t)$ picks out the value of everything else at $t = 0$. So

$$X(\omega) = \int_{-\infty}^{\infty}\delta(t)e^{-j\omega t}dt = e^{-j\omega\cdot0} = 1$$

The spectrum is **flat**: every frequency, equal amount, zero phase. A sharp tap of a hammer on a bell sets **all** its tones ringing at once, for exactly this reason. In the same way, $\delta(t - t_0)$ sifts out $e^{-j\omega t_0}$: magnitude 1, phase $-\omega t_0$.

```formula
$$\delta(t) \leftrightarrow 1, \qquad \delta(t - t_0) \leftrightarrow e^{-j\omega t_0}$$
```

### Duality: a free second pair from every pair

Look at the two integrals of the transform pair. They are almost the same: one has $e^{-j\omega t}$ and integrates over $t$, the other has $e^{+j\omega t}$, integrates over $\omega$, and has a $\dfrac{1}{2\pi}$. This likeness gives us a powerful shortcut. Let us derive it.

1. Start from the inverse and multiply by $2\pi$: $\;2\pi x(t) = \displaystyle\int X(\omega)e^{j\omega t}d\omega$.
2. Replace $t$ by $-t$: $\;2\pi x(-t) = \displaystyle\int X(\omega)e^{-j\omega t}d\omega$.
3. The letters are only names. Swap the names $t$ and $\omega$ everywhere: $\;2\pi x(-\omega) = \displaystyle\int X(t)e^{-j\omega t}dt$.
4. The right side is exactly the Fourier transform of the **time** function $X(t)$ (the old spectrum's shape, now used as a signal).

```formula
**Duality:** if $x(t) \leftrightarrow X(\omega)$, then $X(t) \leftrightarrow 2\pi\,x(-\omega)$.
For an even $x$, $x(-\omega) = x(\omega)$, so the shape simply swaps sides (times $2\pi$).
```

**Transforming twice.** Step 2 says: take a signal, apply the **forward** transform, then apply the forward transform again (that is, with $e^{-j\omega t}$, not the inverse). You get back $2\pi x(-t)$: the original signal, **time-reversed** and scaled by $2\pi$. It equals $2\pi x(t)$ only when $x$ is **even**.

### Pair 5: the constant, by duality

A constant goes on forever, so the integral $\int 1\cdot e^{-j\omega t}dt$ does not settle to a number. Use duality instead. From Pair 4, $\delta(t) \leftrightarrow 1$. Here $x = \delta$ and $X = 1$. Duality says the **time** function $X(t) = 1$ has the transform $2\pi\delta(-\omega) = 2\pi\delta(\omega)$ (the impulse is even).

Check it by the inverse: $\dfrac{1}{2\pi}\displaystyle\int 2\pi\delta(\omega)e^{j\omega t}d\omega = e^{0} = 1$ ✓.

It makes sense: a constant (a pure DC) has **only** zero frequency, so its whole spectrum is piled up at $\omega = 0$ as one impulse.

```formula
$$1 \leftrightarrow 2\pi\delta(\omega)$$
```

### Pair 6: the complex exponential, cosine and sine

A pure spinning phasor $e^{j\omega_0t}$ has only the one frequency $\omega_0$, so its spectrum must be one impulse at $\omega_0$. Try $2\pi\delta(\omega - \omega_0)$ and check by the inverse:

$$\frac{1}{2\pi}\int 2\pi\delta(\omega - \omega_0)e^{j\omega t}d\omega = e^{j\omega_0t}\ \checkmark$$

Now Euler's formula, $\cos\omega_0t = \tfrac12(e^{j\omega_0t} + e^{-j\omega_0t})$ and $\sin\omega_0t = \tfrac{1}{2j}(e^{j\omega_0t} - e^{-j\omega_0t})$, gives the rest at once.

```formula
$$e^{j\omega_0t} \leftrightarrow 2\pi\delta(\omega - \omega_0)$$
$$\cos\omega_0t \leftrightarrow \pi[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)], \qquad \sin\omega_0t \leftrightarrow -j\pi[\delta(\omega - \omega_0) - \delta(\omega + \omega_0)]$$
**Any periodic signal:** $\;\sum C_ne^{jn\omega_0t} \leftrightarrow \sum 2\pi C_n\,\delta(\omega - n\omega_0)$: its Fourier-series lines become impulses of area $2\pi C_n$.
```

![Impulse ↔ flat spectrum; constant ↔ impulse at ω = 0; cosine ↔ two impulses at ±ω0](fig:ss4-impulse-pairs)

```example DC plus a cosine
:::given
$x(t) = 3 + 2\cos5t$.
:::find
$X(\omega)$.
:::idea Steady tones are needles in the spectrum.
:::step The 3: $3\times2\pi\delta(\omega)$
$6\pi\delta(\omega)$
:::step The cosine: $2\times\pi[\delta(\omega - 5) + \delta(\omega + 5)]$
$2\pi\delta(\omega - 5) + 2\pi\delta(\omega + 5)$
:::step Add (linearity)
$\ans{X(\omega) = 6\pi\delta(\omega) + 2\pi\delta(\omega - 5) + 2\pi\delta(\omega + 5)}$
:::answer
Three impulses. Check with the Fourier series: $C_0 = 3$ and $C_{\pm1} = 1$, and $2\pi C_n$ gives $6\pi, 2\pi, 2\pi$ ✓.
:::more **A chord on the piano:** seen as three keys.

**Wrong turns**
- 3δ(ω): 2π forgotten.
- π at ±5: right for amplitude 1; here amplitude 2 gives 2π.
- δ(ω) at 5 only: a real tone always has its mirror at −5.

**Scheme**

| signal | spectrum |
|---|---|
| 1 | 2πδ(ω) |
| cos ω₀t | π at ±ω₀ |
| sin ω₀t | −jπ at +ω₀, +jπ at −ω₀ |
| e^(jω₀t) | 2π at ω₀ |

**In hertz** the 2π vanish: 3δ(f) + δ(f ± 5/2π): easier; many like f for this.

**Check by going back:** (1/2π)[6π + 2πe^(j5t) + 2πe^(−j5t)] = 3 + 2 cos 5t ✓.

**Power:** 9 + 2 = 11.

**After a filter that blocks below 1 rad/s:** 2 cos 5t: capacitor coupling: an amplifier's input does just that.

**For cos²t:** ½ + ½ cos 2t: first change into sums.
:::remember **DC: 2πδ(ω). Cosine: π at ±ω₀.**
```

### Pair 7: the ideal low-pass spectrum gives $\dfrac{\sin Wt}{\pi t}$

Now go the other way. Suppose the spectrum is a flat **box**: $X(\omega) = 1$ for $|\omega| < W$ and 0 outside. This is the spectrum of an ideal low-pass filter (topic 3). Which signal has it? Use the inverse:

$$x(t) = \frac{1}{2\pi}\int_{-W}^{W}e^{j\omega t}d\omega = \frac{1}{2\pi}\cdot\frac{e^{jWt} - e^{-jWt}}{jt} = \frac{1}{2\pi}\cdot\frac{2j\sin Wt}{jt} = \frac{\sin Wt}{\pi t}$$

This is the rect ↔ sinc pair turned around, exactly as duality promised: a box in time gives a sinc in frequency, and a box in frequency gives a sinc in time.

```formula
$$\frac{\sin Wt}{\pi t} \leftrightarrow \begin{cases}1, & |\omega| < W\\ 0, & |\omega| > W\end{cases}$$
Peak $x(0) = \dfrac{W}{\pi}$ (= area of the box $\div 2\pi$); zeros at $t = \pm\dfrac{\pi}{W}, \pm\dfrac{2\pi}{W}, \dots$
```

![A wider box spectrum gives a taller, narrower sin(Wt)/(πt) pulse](fig:ss4-sinc-lpf)

The peak $W/\pi$ comes from the inverse at $t = 0$: $x(0) = \dfrac{1}{2\pi}\int X\,d\omega$, the area of the spectrum over $2\pi$. The wider the box, the **taller and narrower** the pulse. When the box becomes infinitely wide, the spectrum is 1 everywhere, which is the spectrum of $\delta(t)$. So the pulse turns into an impulse.

```example Ideal low-pass spectrum (GATE 2023 type)
:::given
$X(\omega) = 1$ for $|\omega| < W_0$, 0 for $|\omega| > W_0$.
:::find
$x(t)$; $x(0)$; $x$ at $t = \dfrac{\pi}{2W_0}$; what happens as $W_0 \to \infty$.
:::idea The other way round: a box in frequency is a ripple in time.
:::step Inverse of the box (Pair 7)
$x(t) = \dfrac{\sin W_0t}{\pi t}$
:::step $x(0)$: area of box $\div 2\pi = 2W_0/2\pi$
$\dfrac{W_0}{\pi}$, which **grows** with $W_0$
:::step At $t = \dfrac{\pi}{2W_0}$: $W_0t = \pi/2$, so $\sin W_0t$
$1$
:::step Bottom: $\pi t = \pi\cdot\dfrac{\pi}{2W_0}$
$\dfrac{\pi^2}{2W_0}$
:::step Divide
$x = \dfrac{2W_0}{\pi^2}$ (not $\pm\dfrac1\pi$)
:::step As $W_0 \to \infty$ the spectrum → 1 everywhere
the transform of $\delta(t)$
:::answer
$x(t) = \dfrac{\sin W_0t}{\pi t}$ tends to an **impulse** as $W_0 \to \infty$; $x(0) = W_0/\pi$ increases with $W_0$.
:::more **Cut a box out of the tones, and time answers with ripples** before and after.

**Wrong turns**
- x(t) = 2 sin(W₀t)/t: 1/2π of the inverse formula forgotten.
- "W₀ → ∞: x becomes a constant": exchanged with W₀ → 0.
- x(0) = 0/0 = 0.

**Check:** area of x = X(0) = 1 for every W₀ ✓: taller and narrower with the same area: that is just how δ is made.

**First zero:** t = π/W₀. Width × height = constant.

**Not causal:** the ripple begins before t = 0: an ideal filter cannot be built: it would have to answer before the question.

**Statement type:** GATE lists four: "x(0) grows with W₀" true; "at π/2W₀ it is ±1/π" false; "tends to an impulse" true.

**Sampling theorem:** these sinc curves are the bricks with which a signal is put together from its samples: T = π/W₀.

**Energy:** W₀/π (example 20 of the next lesson).
:::remember **sin W₀t/(πt); value at 0: W₀/π.**
```

```example Transform twice (APDCL 2023, GATE 2014)
:::given
$F(\omega) = \displaystyle\int f(t)e^{-j\omega t}dt$, and $g(t) = \displaystyle\int F(u)e^{-jut}du$.
:::find
How $g(t)$ is related to $f(t)$.
:::idea Doing it twice brings the signal back, but turned round.
:::step The inverse would need $e^{+jut}$; write $e^{-jut} = e^{ju(-t)}$
$g(t) = \displaystyle\int F(u)e^{ju(-t)}du$
:::step The inverse formula gives $\int F(u)e^{jus}du = 2\pi f(s)$; here $s = -t$
$g(t) = 2\pi f(-t)$
:::answer
$g(t) = 2\pi f(-t)$. It is proportional to $f(t)$ **only if $f$ is even**. "Always proportional" is the trap.
:::more **A film copied twice in a lazy workshop:** the picture comes back, but it runs backward.

**Wrong turns**
- 2πf(t).
- f(−t) without 2π.
- F(−t).

**Test with an unsymmetrical signal:** f = e^(−t)u(t): F = 1/(1 + jω); transform once more: 2πe^(t)u(−t) ✓: runs backward.

**Four times:** (2π)² f(t): only then it is back.

**In hertz:** g = f(−t) exactly, no 2π.

**Use: duality.** Each pair read in the other direction gives a new one: box ↔ sinc gives sinc ↔ box. Half of the table is thus free.

**If f is even:** 2πf: proportional: so the statement "g ∝ f if f is even" is right, "always" is wrong: exactly the GATE options.

**For an odd f:** −2πf(t): also proportional! A finer point: f(−t) = −f(t).
:::remember **2πf(−t).**
```

### Pair 8: the signum function, with care

The **signum** function is $\text{sgn}(t) = +1$ for $t > 0$ and $-1$ for $t < 0$. Its area does not settle (it is $+\infty$ on one side and $-\infty$ on the other), so we cannot integrate it directly. The trick is to see it as the limit of something we **can** integrate:

$$\text{sgn}(t) = \lim_{a\to0}\left[e^{-at}u(t) - e^{at}u(-t)\right]$$

For any $a > 0$ this is a decaying exponential on the right and its upside-down mirror on the left. As $a$ shrinks, both sides flatten out to $+1$ and $-1$.

The right part transforms to $\dfrac{1}{a + j\omega}$ (Pair 2). The left part, $e^{at}u(-t)$, transforms to $\dfrac{1}{a - j\omega}$ (the left half of Pair 3). So

$$\frac{1}{a + j\omega} - \frac{1}{a - j\omega} = \frac{(a - j\omega) - (a + j\omega)}{a^2 + \omega^2} = \frac{-2j\omega}{a^2 + \omega^2}$$

Now let $a \to 0$: $\dfrac{-2j\omega}{\omega^2} = \dfrac{-2j}{\omega} = \dfrac{2}{j\omega}$ (since $\dfrac{1}{j} = -j$).

What about $\omega = 0$ itself? For every $a$, the expression is 0 at $\omega = 0$. That fits: $\text{sgn}(t)$ has zero average (as much $-1$ as $+1$), so it has **no** DC impulse.

```formula
$$\text{sgn}(t) \leftrightarrow \frac{2}{j\omega}\quad\text{(purely imaginary, odd, no impulse at } \omega = 0)$$
```

### Pair 9: the unit step, with care

The step is half a constant plus half a signum: $u(t) = \tfrac12 + \tfrac12\text{sgn}(t)$. (Check: for $t > 0$, $\tfrac12 + \tfrac12 = 1$; for $t < 0$, $\tfrac12 - \tfrac12 = 0$ ✓.) Transform each part with Pairs 5 and 8:

$$U(\omega) = \tfrac12\cdot2\pi\delta(\omega) + \tfrac12\cdot\frac{2}{j\omega} = \pi\delta(\omega) + \frac{1}{j\omega}$$

![sgn(t) as the limit of two-sided exponentials, and the step as ½ + ½ sgn(t)](fig:ss4-sign-step)

```formula
$$u(t) \leftrightarrow \pi\delta(\omega) + \frac{1}{j\omega}$$
```

**Why not just $1/(j\omega)$ from the Laplace $1/s$?** Because the step has an **average (DC) value of ½**, and DC must appear as an impulse at $\omega = 0$. The Laplace shortcut fails here because the $j\omega$ axis lies on the edge of the ROC, not inside it.

## Narrow in time, wide in frequency

Go back to the rectangular pulse. Its first zero is at $f = 1/\tau$. Halve the width $\tau$, and the first zero moves out to $2/\tau$: the spectrum **doubles** in width. Make the pulse twice as long, and the spectrum shrinks to half the width.

Why must it be so? To build a **short, sharp** event out of sines, you need sines that rise and fall quickly, that is, **high** frequencies, and many of them, so that they add up inside the short pulse and cancel everywhere else. A long, slow pulse needs only slow (low-frequency) sines. Think of a drum hit (sharp, a wide hiss of frequencies) and a long, smooth hum (narrow, nearly one tone).

```remember
- A **narrow pulse** has a **wide spectrum**; a **wide pulse** has a narrow spectrum. For the rectangle, duration $\tau$ × bandwidth (first zero, $1/\tau$ Hz) $= 1$: the product is constant.
- The two extremes: an **impulse** (zero width) has a **flat** spectrum of infinite width; a **constant** (infinite width) has a single impulse at $\omega = 0$.
- Example: a 1 µs pulse needs about 1 MHz of bandwidth; a 1 ms pulse about 1 kHz.
```

Topic 2 proves this for **any** signal (the time-scaling property).

## The table, for revision

Every row below was worked out above.

```formula
| $x(t)$ | $X(\omega)$ |
|---|---|
| $\delta(t)$ | 1 (flat: all frequencies equally) |
| $\delta(t - t_0)$ | $e^{-j\omega t_0}$ |
| 1 (constant) | $2\pi\delta(\omega)$ |
| $e^{-at}u(t)$, $a > 0$ | $\dfrac{1}{a + j\omega}$ |
| $e^{-a\vert t\vert }$, $a > 0$ | $\dfrac{2a}{a^2 + \omega^2}$ |
| rectangular pulse, height $A$, $\vert t\vert  < \tau/2$ | $A\tau\,\dfrac{\sin(\omega\tau/2)}{\omega\tau/2} = A\tau\,\text{sinc}(f\tau)$ |
| $\dfrac{\sin W t}{\pi t}$ | 1 for $\vert \omega\vert  < W$, 0 otherwise (ideal low-pass) |
| $e^{j\omega_0t}$ | $2\pi\delta(\omega - \omega_0)$ |
| $\cos\omega_0t$ | $\pi[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)]$ |
| $\sin\omega_0t$ | $-j\pi[\delta(\omega - \omega_0) - \delta(\omega + \omega_0)]$ |
| $\text{sgn}(t)$ | $\dfrac{2}{j\omega}$ |
| $u(t)$ | $\pi\delta(\omega) + \dfrac{1}{j\omega}$ |
```

## How the exam asks it

Questions on this topic test four things: the definition (sign of the exponent, where the $2\pi$ sits), the standard pairs, the meaning of $X(0)$ and $x(0)$ as areas, and the time-width/bandwidth idea.

```remember
- $X(\omega) = \int x(t)e^{-j\omega t}dt$; the inverse has $\dfrac{1}{2\pi}$ and $e^{+j\omega t}$. In the $f$ form neither integral has a $2\pi$ in front.
- The transform is the limit of the Fourier series as $T_0 \to \infty$: lines $T_0C_n = X(n\omega_0)$ crowd into a continuous spectrum.
- $X(0)$ = area under $x(t)$; $x(0)$ = (area under $X(\omega)$) $\div 2\pi$.
- $\delta \leftrightarrow 1$; $1 \leftrightarrow 2\pi\delta(\omega)$; rect ↔ sinc; $e^{-at}u(t) \leftrightarrow 1/(a + j\omega)$; $e^{-a|t|} \leftrightarrow 2a/(a^2 + \omega^2)$.
- Box spectrum of half-width $W$ ↔ $\dfrac{\sin Wt}{\pi t}$, peak $W/\pi$; it tends to $\delta(t)$ as $W \to \infty$.
- Narrow in time ↔ wide in frequency.
- Duality: $X(t) \leftrightarrow 2\pi x(-\omega)$; forward transform twice → $2\pi x(-t)$ (equals $2\pi x(t)$ only for even $x$).
- $X(\omega) = X(s)|_{s=j\omega}$ only if the $j\omega$ axis is inside the ROC.
```

```watchout
- The $2\pi$ sits in the **inverse** transform (in this ω convention).
- $u(t) \leftrightarrow \pi\delta(\omega) + \dfrac{1}{j\omega}$, **not** just $\dfrac{1}{j\omega}$: the step's DC value of ½ needs the impulse.
- $\text{sgn}(t) \leftrightarrow \dfrac{2}{j\omega}$ has **no** impulse: its average is zero.
- $e^{at}u(t)$ with $a > 0$ grows and has **no** Fourier transform, even though its Laplace transform exists.
- $\text{sinc}(x)$ means $\dfrac{\sin\pi x}{\pi x}$ (zeros at whole numbers), not $\dfrac{\sin x}{x}$.
```

**Typical GATE-style question:** The Fourier transform of a rectangular pulse of height 1 and width τ is (A) τ sinc(fτ) (B) sinc(f) (C) 1/(jω) (D) δ(f). Answer: (A)
