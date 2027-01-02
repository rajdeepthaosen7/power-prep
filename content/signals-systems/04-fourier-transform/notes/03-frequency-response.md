## A system as a row of volume knobs

A music system has a graphic equaliser: a row of sliders, one for bass, one for the middle, one for treble. Push the bass slider up and every low note comes out louder; pull the treble down and the hiss goes quiet. The equaliser treats **each frequency on its own**, with its own gain.

Every LTI system (linear, time-invariant, chapter 2) behaves exactly like such an equaliser, with one slider for **every** frequency. The list of all those slider settings is the system's **frequency response**. In this lesson we derive it from convolution, learn to read its magnitude and phase, meet the ideal filters, learn to tell a filter's type from its transfer function, and find the condition for a system to pass a signal **without distortion**.

```definition
- **$h(t)$**: the impulse response of an LTI system (its output when the input is $\delta(t)$). The output for any input is the convolution $y(t) = \displaystyle\int h(\tau)x(t - \tau)d\tau$.
- **Stable** (BIBO): every bounded input gives a bounded output. For an LTI system this means $\displaystyle\int|h(t)|dt < \infty$.
- **$H(j\omega)$**: the Fourier transform of $h(t)$, the **frequency response**. Some books write $H(\omega)$; same thing.
- **$H(s)$**: the transfer function (Laplace transform of $h$). For a stable system, $H(j\omega) = H(s)\big|_{s = j\omega}$.
```

## Step 1: what a system does to $e^{j\omega t}$

Feed the complex exponential $x(t) = e^{j\omega t}$ into the system. Then $x(t - \tau) = e^{j\omega(t - \tau)} = e^{j\omega t}e^{-j\omega\tau}$. Put it into the convolution:

$$y(t) = \int h(\tau)e^{j\omega t}e^{-j\omega\tau}d\tau$$

The factor $e^{j\omega t}$ does not depend on $\tau$, so it comes out of the integral:

$$y(t) = e^{j\omega t}\int h(\tau)e^{-j\omega\tau}d\tau = H(j\omega)\,e^{j\omega t}$$

The integral left over is exactly the Fourier transform of $h$. So the output is **the same exponential, multiplied by one complex number $H(j\omega)$**. The system cannot change the frequency. It can only change the size (by $|H|$) and the angle (by $\angle H$). A signal that comes out of a system as a scaled copy of itself is called an **eigenfunction** of the system; $e^{j\omega t}$ is one for every LTI system.

![e^(jωt) comes out multiplied by H(jω); a cosine comes out with its size times |H| and its phase shifted by the angle of H](fig:ss4-eigen)

## Step 2: what it does to a real cosine

A real input is a cosine, $A\cos(\omega t + \theta)$, where $A$ is the peak value and $\theta$ the starting angle. Euler splits it into two exponentials:

$$A\cos(\omega t + \theta) = \frac{A}{2}e^{j\theta}e^{j\omega t} + \frac{A}{2}e^{-j\theta}e^{-j\omega t}$$

By Step 1 (and linearity), each comes out multiplied by $H$ at its own frequency, $+\omega$ and $-\omega$:

$$y(t) = \frac{A}{2}e^{j\theta}H(j\omega)e^{j\omega t} + \frac{A}{2}e^{-j\theta}H(-j\omega)e^{-j\omega t}$$

For a real $h(t)$, topic 2 showed that $H(-j\omega) = H^*(j\omega)$. Write $H(j\omega) = |H|e^{j\phi}$, where $\phi = \angle H(j\omega)$. Then $H(-j\omega) = |H|e^{-j\phi}$, and

$$y(t) = \frac{A|H|}{2}\left[e^{j(\omega t + \theta + \phi)} + e^{-j(\omega t + \theta + \phi)}\right] = A|H|\cos(\omega t + \theta + \phi)$$

```definition
**Frequency response** $H(j\omega) = \mathcal F\{h(t)\} = H(s)\big|_{s = j\omega}$ (stable system).
For an input $A\cos(\omega t + \theta)$ the steady-state output is
$$A\,|H(j\omega)|\cos\big(\omega t + \theta + \angle H(j\omega)\big)$$
Same frequency; amplitude multiplied by $|H|$ (the **gain**); phase shifted by $\angle H$.
```

**Why "stable"?** For an unstable system $\int|h|dt$ is infinite, the integral for $H(j\omega)$ does not settle, and the system's own response grows instead of dying away. Then there is no steady sine to talk about. In Laplace terms: the $j\omega$ axis must lie inside the ROC, which for a causal system means all poles in the left half of the $s$-plane.

## Step 3: any input at all

Any signal is a sum (an integral) of exponentials $e^{j\omega t}$, with amounts $X(\omega)$. Each one is multiplied by $H(j\omega)$ on the way through. So the output spectrum is the input spectrum multiplied, frequency by frequency, by $H$. The convolution property of topic 2 says the same thing:

```formula
$$y = x * h \quad\Longleftrightarrow\quad Y(j\omega) = H(j\omega)\,X(j\omega)$$
$$|Y| = |H|\,|X| \;\text{(gains multiply)}, \qquad \angle Y = \angle H + \angle X \;\text{(phases add)}$$
```

For a real $h$, $|H|$ is even and $\angle H$ is odd, so we normally draw both only for $\omega \ge 0$.

## Reading magnitude and phase: the RC low-pass

The simplest real filter is a resistor $R$ in series and a capacitor $C$ across the output. Treat it as a voltage divider of impedances. The capacitor's impedance is $\dfrac{1}{j\omega C}$:

$$H(j\omega) = \frac{1/(j\omega C)}{R + 1/(j\omega C)}$$

Multiply top and bottom by $j\omega C$:

$$H(j\omega) = \frac{1}{1 + j\omega RC}$$

Call $\omega_c = \dfrac{1}{RC}$ (the **cut-off** frequency, rad/s). Then

```formula
$$H(j\omega) = \frac{1}{1 + j\omega/\omega_c}, \qquad |H| = \frac{1}{\sqrt{1 + (\omega/\omega_c)^2}}, \qquad \angle H = -\tan^{-1}\frac{\omega}{\omega_c}$$
At $\omega = \omega_c$: $|H| = \dfrac{1}{\sqrt2} = 0.707$ ($-3$ dB, half power) and $\angle H = -45^\circ$.
```

Reason it out at the two ends. At DC ($\omega = 0$) the capacitor is an open circuit, so all of the input appears at the output: gain 1. At very high frequency the capacitor is nearly a short circuit, so the output is pulled to zero. Low frequencies pass, high ones are blocked: a **low-pass** filter. (The decibel gain is $20\log_{10}|H|$, and $20\log_{10}0.707 = -3$ dB. Since power goes with $|H|^2 = \tfrac12$, $\omega_c$ is also called the **half-power frequency**.)

![RC low-pass circuit, its magnitude and its phase against ω/ωc](fig:ss4-rc-response)

```example One tone through an RC filter
:::given
$R = 1$ kΩ, $C = 1$ µF; input $x(t) = 10\cos(1000t)$ V.
:::find
The steady-state output.
:::idea At the corner frequency: 0.707 and 45° late.
:::step $RC = 1000\times10^{-6}$
$0.001$ s, so $\omega_c = 1000$ rad/s
:::step $\omega/\omega_c = 1000/1000$
$1$
:::step $|H| = 1/\sqrt{1 + 1}$
$0.707$
:::step $\angle H = -\tan^{-1}1$
$-45^\circ$
:::step Output amplitude $= 10\times0.707$
$7.07$ V
:::answer
$y(t) = 7.07\cos(1000t - 45^\circ)$ V. Same frequency, smaller and later, exactly as the frequency-response rule says.
:::more **The rule of the corner:** 0.707 and 45°, always together.

**Wrong turns**
- 5 V: "half".
- Phase +45°: that is a high-pass.
- 1000 taken as Hz.
- RC = 10⁶.

**By phasors:** 10 · (−j1000)/(1000 − j1000) = 7.07∠−45° ✓.

**Why is no other frequency born?** Linear and time-invariant: a tone stays a tone. If a circuit gives new frequencies, it is non-linear or switched ✓ often an MCQ.

**Across R:** 7.07∠+45°: both parts add up to 10 at right angles ✓.

**Change one thing**

| ω | size | angle |
|---|---|---|
| 100 | 9.95 | −5.7° |
| 1000 | 7.07 | −45° |
| 10,000 | 0.995 | −84° |

**"Steady state"** matters: at switching on there is also a part e^(−1000t), gone after 5 ms.

**Loaded with 1 kΩ:** corner 2000 rad/s, dc gain ½.
:::remember **ω_c = 1/RC.**
```

```example Smoothing a ripple
:::given
The same filter ($\omega_c = 1000$ rad/s); input $x(t) = 5 + 5\cos(10\,000\,t)$ V (a DC level with a ripple on it).
:::find
The output.
:::idea DC goes through, the ripple hardly.
:::step DC part: $|H(0)| = 1$, phase 0
$5$ V passes unchanged
:::step Ripple: $\omega/\omega_c = 10\,000/1000$
$10$
:::step $|H| = 1/\sqrt{1 + 100} = 1/\sqrt{101}$
$1/10.05 = 0.0995$
:::step $5\times0.0995$
$0.497$ V
:::step $\angle H = -\tan^{-1}10$
$-84.3^\circ$
:::answer
$y(t) = 5 + 0.497\cos(10\,000t - 84.3^\circ)$ V. The DC is kept and the ripple is cut about 10 times: this is how a smoothing filter works.
:::more **A sieve:** the sand (dc) falls through, the stones stay.

**Wrong turns**
- 10 · 0.0995: both added first.
- DC also × 0.707.
- Ripple 0.05: 40 dB.

**20 dB per decade** ✓: ten times above the corner → a tenth.

**Ripple factor:** before 5/√2/5 = 70.7%; after 7%.

**Better:** corner ten times lower: 0.05 V, but then the output needs 50 ms to follow a change: smooth or quick, never both.

**Two stages (buffered):** 0.05 V as well with only 2 ms delay: higher order is better than lower corner.

**L-C filter:** falls with 40 dB per decade and loses no dc voltage: therefore power supplies use L and C; R-C only for signals.

**In PWM:** this is how an Arduino makes an analog voltage: duty 0.5 of 10 V gives 5 V + harmonics.

**Superposition** carries it all: each tone alone, then sum.
:::remember **Ten times above the corner: about a tenth.**
```

## Ideal filters

A **filter** passes some frequencies (the **passband**) and blocks others (the **stopband**). The boundary is the **cut-off** frequency. An **ideal** filter does this perfectly: gain exactly 1 in the passband, exactly 0 in the stopband, and a vertical wall between them, like a sieve with perfect holes.

```definition
**Ideal filters** (magnitude; in the passband they may also have a linear phase $e^{-j\omega t_d}$, a pure delay):
- **Low-pass (LPF):** $|H| = 1$ for $|\omega| < \omega_c$, 0 beyond.
- **High-pass (HPF):** $|H| = 0$ for $|\omega| < \omega_c$, 1 beyond.
- **Band-pass (BPF):** $|H| = 1$ for $\omega_1 < |\omega| < \omega_2$, 0 elsewhere. Bandwidth $= \omega_2 - \omega_1$.
- **Band-stop (BSF), or notch when the band is narrow:** $|H| = 0$ for $\omega_1 < |\omega| < \omega_2$, 1 elsewhere.
```

![The four ideal filters: low-pass, high-pass, band-pass and band-stop](fig:ss4-ideal-filters)

Each one can be built from the ideal low-pass. A high-pass is "everything minus low-pass": $H_{HP} = 1 - H_{LP}$. A band-pass is a low-pass shifted up to $\pm\omega_0$ by modulation (topic 2). A band-stop is $1 - H_{BP}$.

<!-- paper: 2025 -->
```example Impulse response of an ideal LPF (GATE 2023)
:::given
An ideal low-pass filter with gain 1 for $|\omega| \le 200\pi$ rad/s and 0 outside.
:::find
$h(0)$.
:::idea The value at zero is the box's area over 2π.
:::step Box spectrum of half-width $W = 200\pi$ ↔ (topic 1)
$h(t) = \dfrac{\sin(200\pi t)}{\pi t}$
:::step At $t = 0$: $h(0) = W/\pi$ (area of box ÷ $2\pi$)
$\dfrac{200\pi}{\pi}$
:::answer
$h(0) = 200$. Check: the box has area $2\times200\pi = 400\pi$, and $400\pi/2\pi = 200$ ✓.
:::more **The sharpest hit an ideal filter can pass:** its height is its bandwidth.

**Wrong turns**
- 200π = 628.
- 100: half.
- 1: gain.
- 400: both sides without 2π.

**In hertz:** 200π rad/s = 100 Hz; h(0) = 2B = 200 ✓ quick form.

**Zeros of h:** each 1/(2B) = 5 ms.

**With gain 3:** 600. With delay e^(−jω0.01): the peak moves to 10 ms, and h(0) is a sine of −2π: 0 ✓ trap.

**Step answer:** overshoots by 9% whatever B is: Gibbs ✓.

**Real filters** (Butterworth) of high order come near, but with delay.

**Area of h** = H(0) = 1: a dc input stays as it is.

**The question's style:** "h(0) = ?" needs only an area: compare the examples "area under the spectrum" and "h(0) of trig terms": all one rule.
:::remember **h(0) = W/π.**
```

```example Which tones get through a band-pass?
:::given
A filter has $h(t) = \dfrac{2\sin(10\pi t)}{\pi t}\cos(40\pi t)$. Input: $x(t) = \sin(10\pi t) + \sin(36\pi t) + \cos(44\pi t) + \cos(70\pi t)$.
:::find
The output.
:::idea The cosine moves the low-pass box up to its own frequency.
:::step $\dfrac{\sin(10\pi t)}{\pi t}$ ↔ box of height 1 for
$|\omega| < 10\pi$
:::step Times $2\cos(40\pi t)$: modulation gives $2\times\tfrac12$ = height-1 boxes centred at $\pm40\pi$
passband $30\pi < |\omega| < 50\pi$ (15 to 25 Hz)
:::step Input frequencies: $10\pi, 36\pi, 44\pi, 70\pi$ rad/s, that is
$5,\ 18,\ 22,\ 35$ Hz
:::step Inside 15 to 25 Hz
$18$ Hz and $22$ Hz
:::answer
$y(t) = \sin(36\pi t) + \cos(44\pi t)$. The 5 Hz and 35 Hz tones are blocked completely; the two inside pass with gain 1 and no phase shift ($H$ is real and positive there).
:::more **A doorman with a list:** only guests between 15 and 25 Hz.

**Wrong turns**
- Box of 2: gain 2: the cosine brings ½ ✓.
- Passband 40π ± 5π.
- cos(44π t) thought blocked because h contains cos(40π t).
- 36 and 44 read as Hz.

**Recipe:** h = (low-pass) × cos: band-pass with centre from the cosine, half width from the sine ✓.

**If a tone lies on the edge** (30π): gain ½ in the ideal picture.

**Periodic?** Output: 18 and 22 Hz: common 2 Hz: period 0.5 s.

**With h = [sin 10πt/(πt)] only:** nothing passes but the 5 Hz on the edge.

**High-pass from low-pass:** δ(t) − h(t).

**Where?** In a radio's IF stage 455 ± 5 kHz; in an equaliser a row of such boxes.

**Time taken:** 1 minute if you change everything to Hz first.
:::remember **sin Wt/πt · 2cos ω₀t: band ω₀ ± W.**
```

## Why ideal filters cannot be built
<!-- gate: skip -->

Look at the impulse response of the ideal LPF: $h(t) = \dfrac{\sin\omega_ct}{\pi t}$ (topic 1). It is **not zero for $t < 0$**. It has ripples stretching back to $t = -\infty$.

![The ideal LPF's impulse response sin(Wt)/(πt) is non-zero before t = 0: the filter is non-causal](fig:ss4-ideal-lpf-h)

Think about what that means. $h(t)$ is the output when an impulse hits the input **at $t = 0$**. A non-zero $h(t)$ at $t = -1$ s means the output starts moving **one second before** the impulse arrives. No real circuit can know the future. A system whose output depends on future inputs is **non-causal** (chapter 2: causal means $h(t) = 0$ for $t < 0$).

Could we fix it by delaying $h(t)$ by some time $t_d$? That moves most of the sinc to the right, but its ripples go on forever, so some part is always left before $t = 0$. We can only **cut off** the far tails, and then the response is no longer ideal.

The same is true of the other three. $h_{HP} = \delta(t) - \dfrac{\sin\omega_ct}{\pi t}$, and the band-pass $h$ is a sinc times a cosine: all have the sinc's tails before $t = 0$.

**The deeper reason** is the time-width/bandwidth rule of topic 1. A perfectly vertical wall in frequency is "infinitely sharp", so in time it needs something infinitely long, spreading in both directions. (A theorem called the Paley–Wiener criterion makes this exact: a causal filter's gain cannot be exactly zero over a whole band of frequencies. This is beyond GATE; the sinc picture is the idea.)

So real filters only **approximate** the ideal ones. They have a passband that is nearly flat, a stopband that is nearly zero, and a sloping **transition band** in between. **Butterworth** filters have the flattest possible passband; **Chebyshev** filters allow a small ripple in the passband to get a steeper fall.

```remember
- Ideal LPF, HPF, BPF, BSF are all **non-causal** (their $h(t)$ contains a sinc, non-zero for $t < 0$), so they cannot be built in real time.
- Sharp in frequency ↔ long (two-sided) in time.
- Practical filters (Butterworth, Chebyshev) approximate them with a transition band.
```

## Telling a filter's type from $H(s)$: check the two ends

In the exam you are given an $H(s)$ and asked what kind of filter it is. There is no need to plot anything. Just ask two questions:

1. **What is the gain at DC?** Put $s = 0$ (that is, $\omega = 0$).
2. **What is the gain at very high frequency?** As $\omega \to \infty$, only the **highest power** of $s$ in the top and in the bottom matters, because it grows fastest. Keep those two terms and see whether the ratio goes to 0, a constant, or infinity.

Low-pass: finite at DC, zero at ∞. High-pass: zero at DC, finite at ∞. Band-pass: zero at **both** ends (so it must rise and fall somewhere in between). Band-stop: finite at both ends with a dip in between.

**First order.** $\dfrac{K}{s + a}$: DC gain $K/a$; at ∞, $K/s \to 0$: **low-pass**. $\dfrac{Ks}{s + a}$: DC 0; at ∞, $Ks/s = K$: **high-pass**.

**Second order**, with bottom $D(s) = s^2 + bs + c$ ($b, c > 0$). Try each top $N(s)$:

- **$N = K$.** DC: $K/c$. ∞: $K/s^2 \to 0$. **Low-pass.**
- **$N = Ks^2$.** DC: 0. ∞: $Ks^2/s^2 = K$. **High-pass.**
- **$N = Ks$.** DC: 0. ∞: $K/s \to 0$. Both ends zero: **band-pass**. Where is the peak? At $\omega = \sqrt c$ the two real parts of the bottom cancel ($c - \omega^2 = 0$), leaving $H = \dfrac{jK\sqrt c}{jb\sqrt c} = \dfrac{K}{b}$, the largest value.
- **$N = K(s^2 + \omega_0^2)$.** DC: $K\omega_0^2/c$. ∞: $K$. Both finite. But at $s = j\omega_0$ the top is $-\omega_0^2 + \omega_0^2 = 0$: the gain is **zero at exactly $\omega_0$**. **Notch (band-stop).**
- **$N = s^2 - bs + c$** (the bottom with $s \to -s$). At $s = j\omega$: top $= (c - \omega^2) - jb\omega$, bottom $= (c - \omega^2) + jb\omega$. These are **conjugates**, so they have the same size at every $\omega$: $|H| = 1$ everywhere. **All-pass**: it changes only the phase.

![Magnitude of H(s) = N(s)/(s² + s + 1) for five different numerators](fig:ss4-filter-shapes)

```formula
| $H(s)$, bottom $s^2 + bs + c$ | DC ($s = 0$) | High frequency | Type |
|---|---|---|---|
| top constant | finite | 0 | **low-pass** |
| top $s^2$ | 0 | finite | high-pass |
| top $s$ | 0 | 0 | band-pass (peak $K/b$ at $\omega = \sqrt c$) |
| top $s^2 + \omega_0^2$ | finite | finite, zero at $\omega_0$ | **notch** (band-stop) |
| top = bottom with $s \to -s$ | 1 | 1 | all-pass |

First order: $\dfrac{K}{s + a}$ low-pass; $\dfrac{Ks}{s + a}$ high-pass; $\dfrac{s - a}{s + a}$ all-pass. A pure $\dfrac{1}{s}$ is an integrator (gain $1/\omega$, falling: low-pass in shape); $s$ is a differentiator (rising: high-pass in shape).
```

Two quick rules fall out of the test:
- **Top of lower degree than bottom** → gain 0 at ∞ → it can **never** be high-pass or band-stop.
- **Top has a factor $s$** (no constant term) → gain 0 at DC → it can **never** be low-pass or band-stop.

```example Which filter? (GATE 2019)
:::given
$H(s) = \dfrac{a_1s^2 + b_1s + c_1}{a_2s^2 + b_2s + c_2}$ with $a_1 = b_1 = 0$, others positive.
:::find
Type.
:::idea Look only at the two ends, s = 0 and s = ∞.
:::step With $a_1 = b_1 = 0$
$H = \dfrac{c_1}{a_2s^2 + b_2s + c_2}$
:::step At $s = 0$
$c_1/c_2$ (finite)
:::step At $s \to \infty$: keep top $c_1$, bottom $a_2s^2$
$\dfrac{c_1}{a_2s^2} \to 0$
:::answer
**Low-pass.** (Numerator $s^2$ would make it high-pass; $s$ alone band-pass.)
:::more **Ask only at the two ends of the street,** and you know the kind of the house.

**Wrong turns**
- "Second order, so band-pass".
- Poles calculated.
- "a₁ = b₁ = 0: nothing left, so all blocked".

**Table by the numerator** (over a₂s² + b₂s + c₂)

| top | type |
|---|---|
| number | low-pass |
| s | band-pass |
| s² | high-pass |
| s² + ω₀² | notch |
| s² − bs + c | all-pass |

**In a series RLC:** voltage over C: low-pass; R: band-pass; L: high-pass; L and C together: notch ✓ the whole table in one circuit.

**dc gain** c₁/c₂; corner √(c₂/a₂); damping b₂.

**Falls with 40 dB per decade.**

**With only b₁ left:** band-pass; with a₁ only: high-pass; a₁ and c₁, b₁ = 0: notch: GATE changes just these zeros.
:::remember **Only a number on top: low-pass.**
```

```example What it cannot be (GATE 2022)
:::given
$H(s) = \dfrac{As + B}{s^2 + Cs + D}$, $A, B, C, D > 0$.
:::find
Which role is impossible: low-pass, high-pass, band-pass or integrator?
:::idea A high-pass needs the same power on top and below.
:::step At $s \to \infty$: keep $As$ on top and $s^2$ below
$\dfrac{A}{s} \to 0$: high frequencies are always blocked
:::step A high-pass must pass high frequencies
**impossible**
:::step The rest: if $B$ dominates, $H \approx \dfrac{B}{s^2 + Cs + D}$
low-pass possible
:::step If $B$ is tiny, $H \approx \dfrac{As}{s^2 + Cs + D}$
band-pass possible
:::step Well above the poles, $H \approx \dfrac{As}{s^2} = \dfrac{A}{s}$
acts as an integrator over that range
:::answer
It **cannot be a high-pass filter**. Trap: thinking "integrator" is impossible because $H$ is not exactly $1/s$; over a range of frequencies it behaves as $A/s$.
:::more **A team with two talents,** but one it can never have.

**Wrong turns**
- Integrator chosen.
- Low-pass excluded since "s is on top".
- Band-pass excluded because of B.

**Count the powers:** top 1, bottom 2: difference 1: at high frequency always falls with 20 dB/decade → never high-pass ✓ five seconds.

**When a high-pass?** Equal powers: A s²: then H(∞) = A.

**Integrator 1/s:** gain falls with 20 dB per decade, phase −90°: true above the poles ✓.

**Is a differentiator possible?** Below the poles with B tiny: H ≈ As/D: yes, over a range.

**"Can be used as"** means: with a suitable choice of values and in a suitable range: this wording decides.

**Real example:** RC low-pass used as an integrator for square waves: triangle comes out, if RC ≫ T.
:::remember **As/s² → 0: never a high-pass.**
```

```example A notch
:::given
$H(s) = \dfrac{s^2 + 4}{s^2 + 2s + 4}$.
:::find
Type, and the frequency it blocks.
:::idea Gain 1 at both ends and a zero in between.
:::step $s = 0$: $4/4$
$1$
:::step $s \to \infty$: $s^2/s^2$
$1$
:::step Top zero when $s^2 = -4$, $s = j2$
gain 0 at $\omega = 2$ rad/s
:::answer
A **notch** filter at 2 rad/s: gain 1 at both ends, zero at $\omega = 2$.
:::more **One missing tooth in a comb.**

**Wrong turns**
- Band-pass: exchanged.
- 4 rad/s.
- "Zero at s = −2".

**How narrow?** Damping term 2 = bandwidth: 2 rad/s: Q = 1: broad. For a fine 50 Hz notch in an ECG: s² + 314² over s² + 10s + 314²: 1.6 Hz wide ✓.

**Phase:** runs from 0 to −90° just below 2, jumps to +90°, back to 0.

**Test:** input cos 2t + cos 10t: output only the second: |H(j10)| = 96/√(96² + 20²) = 0.979 ✓.

**1 − band-pass:** 1 − 2s/(s² + 2s + 4) ✓ the same: a way to build it.

**Twin-T** network: passive notch with R and C.

**At ω = 2 exactly the steady output is zero,** but at switching on a short dying piece appears.

**Two poles on the left:** stable.
:::remember **s² + ω₀² on top: notch.**
```

## Distortionless transmission

A good amplifier, cable or telephone line should deliver the signal with its **shape** unchanged. It may make it bigger or smaller, and it may make it arrive later (a cable can't be instant), but nothing else. Write that wish down:

$$y(t) = K\,x(t - t_d)$$

where $K$ is a constant gain and $t_d$ a constant delay (s). Take the Fourier transform of both sides. By the time-shift rule,

$$Y(j\omega) = K\,e^{-j\omega t_d}X(j\omega)$$

So the system must have $H = Y/X$:

```formula
**Distortionless system:**
$$H(j\omega) = K\,e^{-j\omega t_d} \quad\Rightarrow\quad |H(j\omega)| = K\ \text{(constant)}, \qquad \angle H(j\omega) = -\omega t_d\ \text{(linear phase, through the origin)}$$
Its impulse response is $h(t) = K\,\delta(t - t_d)$: a scaled, delayed impulse.
```

**Why both conditions are needed.** The input is a mix of many sines. Its shape depends on two things: the **sizes** of the sines compared with each other, and their **timing** compared with each other.

- If $|H|$ is not the same at all frequencies, some sines are boosted more than others. The mix changes. This is **amplitude distortion**.
- A phase shift $\phi$ at frequency $\omega$ means a time shift of $-\phi/\omega$ seconds. For every sine to arrive **the same time** $t_d$ late, we need $-\phi/\omega = t_d$ for all $\omega$, that is $\phi = -\omega t_d$: a straight line through the origin. Any other phase makes some sines arrive earlier than others; they slide against each other and the shape changes. This is **phase (delay) distortion**.

![A two-tone signal through linear phase keeps its shape; through a constant −90° phase it does not](fig:ss4-distortion)

The bottom picture is a trap worth seeing. A **constant** phase of $-90^\circ$ looks "the same for all frequencies", but it is **not** the same time delay: for $\cos t$ it is a delay of $(\pi/2)/1 = 1.57$ s, while for $\cos3t$ it is only $(\pi/2)/3 = 0.52$ s. The parts slip apart and the shape is spoilt. Only a phase **proportional to $\omega$** gives one common delay.

In practice the conditions need to hold only **over the band where the signal has frequencies**. Outside that band nothing is there to distort. (Also, an extra phase of $180^\circ$ only flips the sign, which is still a scaled copy with negative $K$.)

```remember
- Distortionless: $|H|$ constant **and** phase $= -\omega t_d$ (linear in $\omega$), over the signal's band.
- Non-constant magnitude → **amplitude distortion**; non-linear phase → **phase (delay) distortion**.
- Linear phase means every frequency is delayed by the **same time**. A constant (non-zero) phase is **not** distortionless.
```

```example Reading off gain and delay
:::given
$H(j\omega) = 4e^{-j0.005\omega}$ for $|\omega| < 1000$ rad/s. The input $x(t)$ has no frequencies above 800 rad/s.
:::find
The output.
:::idea All in the same size and with the same delay: nothing is bent.
:::step Magnitude
$K = 4$, constant over the signal's band
:::step Phase $= -0.005\omega$: slope
$t_d = 0.005$ s $= 5$ ms
:::answer
$y(t) = 4\,x(t - 0.005)$: four times larger, 5 ms later, no distortion. (A signal with frequencies above 1000 rad/s would lose them and be distorted.)
:::more **A faithful photo, enlarged and sent by post:** size and time changed, nothing else.

**Wrong turns**
- x(t + 0.005).
- 5 s.
- "Phase not zero, so distorted".
- Phase in degrees.

**Two conditions**

| size | phase | result |
|---|---|---|
| constant | straight line through 0 | no distortion |
| constant | bent | phase distortion |
| not constant | line | amplitude distortion |

**Each tone:** 200 rad/s turns by 1 rad, 800 by 4 rad: different angles, **equal time** ✓ the point.

**A line not through 0** (e.g. −0.005ω − 1): the envelope is late by 5 ms, but the carrier is turned: for AM harmless, for pulses not.

**Transmission line:** if R/L = G/C (Heaviside): distortionless ✓ power systems.

**Limit 1000:** a square wave of 300 rad/s would lose its 5th harmonic (1500).

**Ear and eye:** the ear forgives phase, the eye (picture, data) does not.
:::remember **Flat |H|, straight-line phase: slope = delay.**
```

## Phase delay and group delay
<!-- gate: skip -->

When the phase is not a straight line, how late does the signal arrive? There are two answers, and they mean different things.

Take two tones very close in frequency, $\omega_1$ and $\omega_2$, with average $\omega_m$ and difference $\Delta\omega$. Added together they **beat**, like two guitar strings slightly out of tune: a fast wave inside a slow, swelling **envelope**. By the identity $\cos A + \cos B = 2\cos\dfrac{A - B}{2}\cos\dfrac{A + B}{2}$:

$$\cos\omega_1t + \cos\omega_2t = \underbrace{2\cos\frac{\Delta\omega\,t}{2}}_{\text{slow envelope}}\;\underbrace{\cos\omega_mt}_{\text{fast carrier}}$$

Pass this through a system with gain about 1 and phases $\phi_1$, $\phi_2$ at the two tones. Each tone keeps its frequency and gets its own phase, and the same identity gives

$$y(t) = 2\cos\left(\frac{\Delta\omega}{2}\left[t + \frac{\phi_2 - \phi_1}{\Delta\omega}\right]\right)\cos\left(\omega_m\left[t + \frac{\phi_m}{\omega_m}\right]\right)$$

where $\phi_m = (\phi_1 + \phi_2)/2$. Compare with the input:

- The **envelope** is delayed by $-\dfrac{\phi_2 - \phi_1}{\Delta\omega}$. As the two tones come together, this becomes $-\dfrac{d\phi}{d\omega}$: the **group delay**.
- The **carrier** is delayed by $-\dfrac{\phi_m}{\omega_m}$: the **phase delay**.

The envelope is what carries the information (the shape of a pulse, the speech riding on a radio carrier). So the group delay is the delay of the message.

```formula
**Phase delay** $\;\tau_p(\omega) = -\dfrac{\angle H(j\omega)}{\omega}$ $\qquad$ **Group delay** $\;\tau_g(\omega) = -\dfrac{d\,\angle H(j\omega)}{d\omega}$
For linear phase $\angle H = -\omega t_d$: $\;\tau_p = \tau_g = t_d$, the same for all frequencies.
A group delay that changes with $\omega$ means phase distortion.
```

```example Group delay of the RC filter
:::given
$H = \dfrac{1}{1 + j\omega RC}$ with $RC = 1$ ms, so $\angle H = -\tan^{-1}(\omega RC)$.
:::find
$\tau_g$ at $\omega = 0$, 1000 and 3000 rad/s.
:::idea How long does each group of tones need?
:::step Derivative of $\tan^{-1}u$ is $\dfrac{1}{1 + u^2}$; with $u = \omega RC$ (chain rule, factor $RC$)
$\tau_g = \dfrac{RC}{1 + (\omega RC)^2}$
:::step $\omega = 0$
$1$ ms
:::step $\omega = 1000$: $\omega RC = 1$, so $\dfrac{1}{1 + 1}$ ms
$0.5$ ms
:::step $\omega = 3000$: $\omega RC = 3$, so $\dfrac{1}{1 + 9}$ ms
$0.1$ ms
:::answer
The delay changes with frequency (1 → 0.5 → 0.1 ms), so the RC filter causes phase distortion, as well as amplitude distortion. Well below $\omega_c$ the delay is nearly constant at $RC$: there it is almost distortionless.
:::more **Slow tones are stopped longer at the gate than quick ones.**

**Wrong turns**
- −φ/ω: that is the **phase** delay: at 1000: 0.785 ms.
- RC for all.
- Unit rad.

**Two delays**

| ω | phase delay | group delay |
|---|---|---|
| 0 | 1 ms | 1 ms |
| 1000 | 0.785 | 0.5 |
| 3000 | 0.416 | 0.1 |

Equal only at low frequency ✓. Group delay belongs to the envelope (the message), phase delay to the single wave.

**When is the RC harmless?** Signal below 0.1ω_c: size −0.5%, delay −1% ✓: so take the corner ten times above the signal.

**Compensation:** an all-pass behind it evens the delays: used in old telephone lines.

**For linear phase in all:** FIR filter with symmetrical h: the reason for digital filters.

**In control:** delay = lost phase margin.
:::remember **τ_g = −dφ/dω. Not constant → distortion.**
```

```example An all-pass is not distortionless
:::given
$H(s) = \dfrac{s - 1}{s + 1}$.
:::find
$|H(j\omega)|$ and the group delay at $\omega = 0$ and $\omega = 1$.
:::idea It treats all sizes alike, but not all times.
:::step $|j\omega - 1| = \sqrt{1 + \omega^2} = |j\omega + 1|$
$|H| = 1$ at every frequency
:::step Phase: top $-1 + j\omega$ has angle $180^\circ - \tan^{-1}\omega$; bottom has $\tan^{-1}\omega$
$\angle H = \pi - 2\tan^{-1}\omega$
:::step Differentiate and change sign
$\tau_g = \dfrac{2}{1 + \omega^2}$
:::step $\omega = 0$; $\omega = 1$
$2$ s; $1$ s
:::answer
Flat magnitude, but the group delay changes (2 s → 1 s), so an all-pass still causes **phase distortion**. A flat $|H|$ alone is not enough.
:::more **All guests get in, but some wait longer in the hall:** the party begins mixed up.

**Wrong turns**
- "Flat gain, so distortionless".
- High-pass because of −1 at dc: size 1 there too.
- Unstable because of the zero at +1: zeros do not decide stability ✓.

**Phase:** 180° at 0 (gain −1), 90° at 1, 0° at ∞.

**Step answer:** starts at +1, ends at −1: goes first the "wrong" way: non-minimum phase: like a car's rear when reversing ✓ control.

**y(t) for a step:** −1 + 2e^(−t).

**Energy:** output energy = input energy, always.

**With (1 − s)/(1 + s):** starts at 0°, ends at −180°: the same up to sign: model for a delay of 2 s (Padé): e^(−2s) ≈ (1 − s)/(1 + s) ✓ group delay 2 at ω = 0.

**Lattice network** makes it with L and C.

**Pattern:** zeros are the mirror images of the poles.
:::remember **Flat size alone is not enough.**
```

**Linear phase from a symmetric impulse response.** A moving-average filter averages the input over the last $T$ seconds: $h(t) = \dfrac1T$ for $0 < t < T$. This is a pulse of width $T$ centred at $T/2$. By topic 1 (pulse) and topic 2 (time shift):

$$H(j\omega) = e^{-j\omega T/2}\,\frac{\sin(\omega T/2)}{\omega T/2}$$

The second factor is **real**, so the phase is just $-\omega T/2$ (wherever that real factor is positive, which includes the whole main lobe $|\omega| < 2\pi/T$; where it turns negative the phase only jumps by $180^\circ$, a sign flip). Linear phase, delay $T/2$: the moving average **smooths without phase distortion**. But its magnitude falls with frequency, so it does cause amplitude distortion; that is what smoothing is. The same reasoning works for **any** $h(t)$ that is symmetric about its middle: such a filter always has linear phase.

## How the exam asks it

Expect: the output of a system for a given sinusoid; filter type from $H(s)$ (or which type it cannot be); why ideal filters are not realisable; the conditions for distortionless transmission; and simple group-delay or $h(0)$ calculations for ideal filters.

```remember
- Input $e^{j\omega t}$ → output $H(j\omega)e^{j\omega t}$; input $A\cos(\omega t + \theta)$ → output $A|H|\cos(\omega t + \theta + \angle H)$. Same frequency.
- $H(j\omega) = H(s)|_{s=j\omega}$ for a stable system; $Y = HX$.
- RC low-pass: $\dfrac{1}{1 + j\omega RC}$, $\omega_c = 1/RC$, $|H| = 0.707$ ($-3$ dB) and $-45^\circ$ at $\omega_c$.
- Filter type: check gain at $s = 0$ and as $s \to \infty$. LPF: finite/0. HPF: 0/finite. BPF: 0/0. Notch: finite/finite with a zero at $\omega_0$. All-pass: $|H| = 1$.
- Top of lower degree than bottom → can't be high-pass; top with factor $s$ → can't be low-pass.
- Ideal filters are non-causal ($h$ is a sinc, non-zero for $t < 0$).
- Distortionless: $H = Ke^{-j\omega t_d}$: constant $|H|$, linear phase $-\omega t_d$; $h(t) = K\delta(t - t_d)$.
- Group delay $\tau_g = -d\angle H/d\omega$ (delay of the envelope); constant $\tau_g$ ↔ no phase distortion.
- Ideal LPF of cut-off $W$: $h(0) = W/\pi$.
```

```watchout
- A band-pass has gain zero at **both** ends; a notch has gain at both ends and zero in the middle.
- A **constant** phase shift (other than 0 or 180°) is **not** distortionless; the phase must be **proportional to ω**.
- An all-pass filter has flat $|H|$ but still distorts the phase.
- $H(s) \to H(j\omega)$ is valid only for a **stable** system.
- A pure integrator $1/s$ has infinite gain at DC; do not call it a band-pass.
```

**Typical GATE-style question:** For distortionless transmission, a system's phase response must be (A) zero (B) constant (C) a linear function of frequency (D) proportional to the square of frequency. Answer: (C)
