## The story of this chapter

The supply in your house is AC: the voltage rises, falls, turns negative and comes back, 50 times every second. In Chapter 5 we switched sources on and watched the **transient**, the short "settling down" part. This chapter is about what is left after the settling is over, the **sinusoidal steady state**: the circuit has been running for a long time, and every voltage and current just keeps repeating.

Two questions drive the whole chapter:

1. **Why do engineers love the sine wave so much?** (Answer: it is the only wave that keeps its shape when it passes through R, L and C.)
2. **How can we avoid solving differential equations again and again?** (Answer: phasors. They turn calculus into the ordinary arithmetic of Chapters 2 to 4.)

## Describing a sinusoid

A sinusoidal voltage is written

$$v(t) = V_m\sin(\omega t + \theta)$$

Every symbol, in plain words:
- $V_m$ = **peak value** (amplitude), the highest the wave reaches, in volts. Our 230 V mains has $V_m \approx 325$ V.
- $f$ = **frequency**, the number of full cycles per second, in hertz (Hz). Mains: $f = 50$ Hz.
- $T = 1/f$ = **time period**, the time for one cycle, in seconds. Mains: $T = 1/50 = 20$ ms.
- $\omega = 2\pi f$ = **angular frequency**, in radians per second. One cycle is one full turn ($2\pi$ radians), done $f$ times a second. Mains: $\omega = 2\pi\times50 = 314$ rad/s.
- $\theta$ = **phase angle**, in degrees or radians. It tells where the wave stands at $t = 0$, that is, how far it is shifted along the time axis.

**Lead and lag.** Take two waves of the **same frequency**. The one that reaches its peak **first** is said to **lead**; the other **lags**. In $v = V_m\sin(\omega t + 30^\circ)$ and $i = I_m\sin(\omega t - 20^\circ)$, the voltage is 30° ahead of the zero mark and the current is 20° behind it, so $v$ leads $i$ by $30^\circ - (-20^\circ) = 50^\circ$.

You can compare angles this way **only** when both waves are written as the same function (both sines or both cosines) with a positive amplitude. Use these to convert:

```formula
$$\sin x = \cos(x - 90^\circ), \qquad \cos x = \sin(x + 90^\circ), \qquad -\cos x = \cos(x \pm 180^\circ)$$
```

(Check the first one at $x = 90^\circ$: left side $\sin 90^\circ = 1$, right side $\cos 0^\circ = 1$ ✓.)

## Why the sine wave keeps its shape

Look at what each element does to its current:
- **Resistor:** $v = Ri$. It only multiplies by a number. The shape stays.
- **Inductor:** $v = L\,\dfrac{di}{dt}$. It **differentiates** the current.
- **Capacitor:** $i = C\,\dfrac{dv}{dt}$, so $v = \dfrac1C\displaystyle\int i\,dt$. It **integrates** the current.

Now the special property. The derivative of $\sin\omega t$ is $\omega\cos\omega t$, and $\cos\omega t$ is **the same sine wave, only shifted 90° earlier**. The integral of $\sin\omega t$ is $-\dfrac{1}{\omega}\cos\omega t$, again the same wave, shifted 90° later. So differentiating or integrating a sinusoid gives back a sinusoid of the **same frequency**; only its size and its position change.

No other wave does this. Feed a **triangle** current into an inductor: the slope of a triangle is constant on each side, so the voltage is a **square** wave. The shape is destroyed.

![A sine through an inductor stays a sine (only shifted and scaled); a triangle becomes a square](fig:ec6-shape-keeps)

There is one more piece. KVL and KCL **add** voltages and currents. Is the sum of two sinusoids of the same frequency still a sinusoid? Yes: $A\cos\omega t + B\sin\omega t$ can always be written as $M\cos(\omega t - \alpha)$ with $M = \sqrt{A^2 + B^2}$ and $\tan\alpha = B/A$ (we will see why in one line with arrows below).

```remember
In a circuit of R, L and C driven by one sinusoidal source, after the transient has died, **every voltage and every current is a sinusoid of the source frequency**. Only two things differ from one quantity to the next: its **size** and its **phase angle**.
```

That is the key to the whole chapter. Since the frequency is known and the same everywhere, we only need to carry **two numbers** for each quantity.

## RMS and average values: what "230 V" means

The peak of the mains is 325 V, yet we call it "230 V". Why?

**The idea: equal heating.** A heater does not care whether the current is AC or DC; it cares how much heat it gets. So we ask: **what steady DC current would heat the same resistor just as much?** That DC value is the **rms** (root mean square) value of the AC.

**Derivation.** Let $i = I_m\sin\omega t$ flow in a resistor $R$.

1. Power at each instant: $p = i^2R = I_m^2R\sin^2\omega t$.
2. Use $\sin^2 x = \dfrac{1 - \cos 2x}{2}$: $\;p = \dfrac{I_m^2R}{2} - \dfrac{I_m^2R}{2}\cos 2\omega t$.
3. Over a full cycle, the $\cos 2\omega t$ part is above zero as much as it is below, so its average is zero. Average power $= \dfrac{I_m^2R}{2}$.
4. A DC current $I$ gives $I^2R$. Set equal: $I^2R = \dfrac{I_m^2R}{2}$, so $I = \dfrac{I_m}{\sqrt2}$.

The name tells the recipe: **square** the wave, take the **mean** (average) of the square, then take the square **root**. For a sine, the mean of the square is exactly half the peak squared.

![The square of a sine swings between 0 and Vm²; its mean is Vm²/2, so the rms value is Vm/√2](fig:ec6-rms)

**Average value.** Over a full cycle a sine averages to zero (the negative half cancels the positive half). So for a sine we take the average over **one half cycle**:

$$V_{avg} = \frac{1}{\pi}\int_0^{\pi}V_m\sin x\,dx = \frac{V_m}{\pi}\Big[-\cos x\Big]_0^{\pi} = \frac{V_m}{\pi}\big(1 - (-1)\big) = \frac{2V_m}{\pi}$$

(This is the value a rectifier-type meter responds to.) Two ratios describe the shape of a wave:
- **Form factor** $= \dfrac{V_{rms}}{V_{avg}} = \dfrac{V_m/\sqrt2}{2V_m/\pi} = \dfrac{\pi}{2\sqrt2} = 1.11$
- **Peak (crest) factor** $= \dfrac{V_m}{V_{rms}} = \sqrt2 = 1.414$

```formula
$v(t) = V_m\sin(\omega t + \theta)$, $\omega = 2\pi f$, $T = 1/f$.
- **RMS value:** $V = \dfrac{V_m}{\sqrt2} = 0.707V_m$
- **Average (over a half cycle):** $V_{avg} = \dfrac{2V_m}{\pi} = 0.637V_m$
- **Form factor** $= \dfrac{V_{rms}}{V_{avg}} = 1.11$; **peak (crest) factor** $= \dfrac{V_m}{V_{rms}} = 1.414$
- $\dfrac{V_{avg}}{V_{rms}} = \dfrac{2\sqrt2}{\pi} = 0.9$
```

```example The mains in numbers
230 V, 50 Hz mains.
:::given $\given{V = 230\ \text{V (rms)}},\ \given{f = 50\ \text{Hz}}$
:::find $\find{V_m}$, $\find{V_{avg}}$, $\find{\omega}$
:::idea 230 V is the heating value. The wire really goes up to 325 V, 50 times a second.
:::step Peak $= \sqrt2\times$ rms
$V_m = 1.414\times230 = 325\ \text{V}$
:::step Half-cycle average $= 0.637\times$ peak
$V_{avg} = 0.637\times325 = 207\ \text{V}$
:::step Angular frequency
$\omega = 2\times3.1416\times50 = 314\ \text{rad/s}$
:::answer $\ans{V_m = 325\ \text{V},\ V_{avg} = 207\ \text{V},\ \omega = 314\ \text{rad/s}}$. Sense check: $207/230 = 0.9$, the average-to-rms ratio ✓.
:::more **A swing's highest point, its usual height and its rhythm:** three different numbers for one movement.

**Wrong turns**
- 230 as the peak: insulation and diodes chosen too weak.
- Average of the whole cycle: 0: "average" of ac always means half a cycle.
- ω = 50.

**Peak to peak:** 650 V: the oscilloscope shows this.

**Line values:** 415 V between two phases (240 V per phase) or 400 (231): peak 587 V.

**Why "heating value"?** 230 V dc and 230 V ac make the same lamp equally bright: that is the definition of rms.

**Form factor** 1.11, crest factor 1.414: only for a sine. Square: 1 and 1. Triangle: 1.155 and 1.732.

**Time for one swing:** 20 ms; from zero to the peak 5 ms; to half of the peak (30°): 1.67 ms: conversions between degrees and ms (18° = 1 ms) are needed again and again in power electronics.
:::remember **Peak = 1.414 · rms, mean = 0.9 · rms.**
```

## The rotating arrow: where phasors come from

Picture an arrow of length $V_m$ pinned at the centre of a clock face, turning **anticlockwise** at a steady $\omega$ radians per second. At $t = 0$ it points at angle $\theta$. At time $t$ it points at angle $\omega t + \theta$.

Now shine a light from above and look at the arrow's **shadow on the horizontal axis**. The shadow's length is $V_m\cos(\omega t + \theta)$. As the arrow turns, the shadow grows, shrinks, goes negative and comes back: it traces out exactly our cosine wave.

![A rotating arrow and its shadow: the shadow traces the cosine wave](fig:ec6-rotating)

So **a sinusoid is the shadow of a rotating arrow**. Now use what we found above: in steady state **every** quantity in the circuit has the same $\omega$. So all their arrows turn together, like the spokes of one wheel. The angles **between** the arrows never change. Take a photograph at $t = 0$: the frozen picture shows every arrow's length and angle, which is everything except $\omega$, and $\omega$ we already know. That frozen picture is a **phasor diagram**, and each frozen arrow is a **phasor**.

It also settles the "sum of sinusoids" question. Two arrows turning together add (tip to tail) into a third arrow that turns with them. The shadow of the sum is the sum of the shadows. So the sum of two same-frequency sinusoids is another sinusoid at that frequency, whose phasor is the arrow sum.

### Putting the arrow into numbers: Euler's formula

To calculate with arrows we use **complex numbers**. Engineers write $j = \sqrt{-1}$ (the letter $i$ is taken by current). A complex number $a + jb$ is a point, or an arrow from the origin, in a plane: $a$ is how far it goes **across** (real axis), $b$ how far it goes **up** (imaginary axis).

The same arrow can be given by its **length** $r$ and its **angle** $\phi$, written $r\angle\phi$ (polar form). The right triangle with sides $a$ and $b$ gives

$$r = \sqrt{a^2 + b^2}, \qquad \phi = \tan^{-1}\frac{b}{a}, \qquad a = r\cos\phi, \qquad b = r\sin\phi$$

(For $a < 0$ the arrow is in the left half, so add 180° to the calculator's angle.)

**Euler's formula** joins the two forms: $e^{j\phi} = \cos\phi + j\sin\phi$. It is an arrow of length 1 at angle $\phi$. So $r\angle\phi$ is just short for $re^{j\phi}$. From $e^{j\alpha}e^{j\beta} = e^{j(\alpha + \beta)}$ come the rules we use all the time:
- **Multiply:** multiply the lengths, **add** the angles. **Divide:** divide the lengths, **subtract** the angles.
- **Add or subtract:** use the $a + jb$ form (add the across parts and the up parts separately).
- **Multiplying by $j$** $= 1\angle90^\circ$ turns an arrow **90° forward** (anticlockwise) without changing its length. Multiplying by $-j$ turns it 90° back. And $\dfrac1j = -j$.

Now the rotating arrow is $V_me^{j(\omega t + \theta)} = \big(V_me^{j\theta}\big)\,e^{j\omega t}$, and its shadow is its real part:

$$v(t) = V_m\cos(\omega t + \theta) = \text{Re}\big\{V_me^{j\theta}\cdot e^{j\omega t}\big\}$$

The factor $e^{j\omega t}$ is the turning, the same for everyone. The fixed part $V_me^{j\theta}$ is the photograph. That fixed complex number is the phasor.

```definition
**Phasor:** a complex number that carries the **rms magnitude** and the **phase angle** of a sinusoid of known frequency: $v(t) = V_m\cos(\omega t + \theta) \ \leftrightarrow\ \mathbf V = \dfrac{V_m}{\sqrt2}\angle\theta$.
Always write both quantities as the **same** function (both cosines or both sines) before comparing angles.
```

Two notes on this definition:
- Phasors in this portal (and in power questions) use the **rms** length, because rms is what meters read and what power formulas need. Some books use the peak length. Ratios such as $\mathbf V/\mathbf I$ come out the same either way; only power changes by a factor of 2. Read the question.
- Taking **sine** as the reference instead of cosine also works, as long as **every** quantity in the problem uses the same one.

```formula
Useful conversions: $\sin\theta = \cos(\theta - 90^\circ)$, $\cos\theta = \sin(\theta + 90^\circ)$.
Rectangular ↔ polar: $a + jb = r\angle\phi$, $r = \sqrt{a^2 + b^2}$, $\phi = \tan^{-1}(b/a)$.
Multiply: lengths multiply, angles add. Divide: lengths divide, angles subtract. $j = 1\angle90^\circ$.
```

```example Writing a current phasor (GATE 2011)
:::given $\given{v = 100\sqrt2\cos(100\pi t)}$ V (reference), $\given{i = 10\sqrt2\sin(100\pi t + 45^\circ)}$ A
:::find The current phasor $\find{\mathbf I}$
:::idea Angles can only be compared if both are cosines (or both sines). A sine is a cosine that comes 90° later.
:::step Voltage is a cosine, so turn the current into a cosine: $\sin x = \cos(x - 90^\circ)$
$\sin(100\pi t + 45^\circ) = \cos(100\pi t + 45^\circ - 90^\circ)$
:::step Simplify the angle
$\cos(100\pi t - 45^\circ)$
:::step RMS magnitude $=$ peak $\div\sqrt2$
$10\sqrt2/\sqrt2 = 10\ \text{A}$
:::answer $\ans{\mathbf I = 10\angle-45^\circ\ \text{A}}$. The current lags the voltage by 45°, so the load is R–L. Trap: forgetting the −90° gives $+45^\circ$; forgetting rms gives $10\sqrt2$.
:::more **Two clocks can only be compared if both count from midnight.**

**Wrong turns**
- +45: sine and cosine mixed.
- 10√2.
- "+45° means leading": only relative to the same kind of wave.

**Test in time:** current's maximum: 100πt + 45° = 90°: t = 2.5 ms; voltage's maximum at 0: current later ✓ lags by 45° (2.5 ms × 18).

**What is the load?** Z = 100/10∠45° = 10∠45° = 7.07 + j7.07 Ω; power 1000 × cos 45° = 707 W.

**Rules for turning:** −cos x = cos(x ± 180°); −sin x = cos(x + 90°); sin x = cos(x − 90°).

**Choose either** sine or cosine as the base, but only one per question: GATE 2011 mixed them on purpose.

**With sine as reference:** v = 100√2 sin(ωt + 90°): V = 100∠90°, I = 10∠45°: again 45° behind ✓: the difference is what counts.
:::remember **sin x = cos(x − 90°). Phasor length = rms.**
```

```example Adding two voltages with arrows
Two voltages in series: $v_1 = 100\sqrt2\cos\omega t$ and $v_2 = 100\sqrt2\cos(\omega t - 90^\circ)$.
:::given $\given{\mathbf V_1 = 100\angle0^\circ}$, $\given{\mathbf V_2 = 100\angle-90^\circ}$ (rms)
:::find The total $\find{v = v_1 + v_2}$
:::idea Two swings that are not in step do not add like numbers, but like two walks: 100 m east, then 100 m south.
:::step Rectangular form of each
$\mathbf V_1 = 100 + j0, \quad \mathbf V_2 = 0 - j100$
:::step Add across parts and up parts
$\mathbf V = 100 - j100$
:::step Length
$\sqrt{100^2 + 100^2} = 100\sqrt2 = 141.4\ \text{V}$
:::step Angle
$\tan^{-1}(-100/100) = -45^\circ$
:::step Back to time: peak $= 141.4\times\sqrt2$
$v = 200\cos(\omega t - 45^\circ)\ \text{V}$
:::answer $\ans{\mathbf V = 141.4\angle-45^\circ\ \text{V}}$. A meter on the pair reads 141.4 V, **not** 100 + 100 = 200 V: the two are 90° apart.
:::more **100 m east and 100 m south:** you are 141 m from home, though you walked 200.

**Wrong turns**
- 200 V.
- 0 V: "opposite": only at 180°.
- Peak and rms mixed at the end: 141.4 is rms, 200 is the peak.

**If the angle were something else:** 0°: 200; 60°: 173; 90°: 141; 120°: 100; 180°: 0. The 60° and 120° cases are the three-phase ones: 173 = √3 × 100 (difference of two phases), 100 (sum of two phases = minus the third).

**By trigonometry:** cos A + cos(A − 90°) = 2 cos 45° cos(A − 45°) ✓ 1.414: the same in ten lines: that is why phasors were invented (Steinmetz, 1893).

**The difference** v₁ − v₂ = 100 + j100: 141.4∠+45°: the same length here.

**In a series circuit** R and L with equal voltages: exactly this: supply 141.4 V.
:::remember **Add as arrows, not as numbers.**
```

## Why $d/dt$ becomes $j\omega$

This is the step that removes calculus. Write a current as the shadow of its turning arrow, $i = \text{Re}\{\mathbf I_p e^{j\omega t}\}$, where $\mathbf I_p$ is its (peak) phasor. Differentiate. Only $e^{j\omega t}$ depends on time, and $\dfrac{d}{dt}e^{j\omega t} = j\omega\,e^{j\omega t}$:

$$\frac{di}{dt} = \text{Re}\big\{(j\omega\,\mathbf I_p)\,e^{j\omega t}\big\}$$

So the phasor of $\dfrac{di}{dt}$ is $j\omega$ times the phasor of $i$. In the same way, the phasor of $\displaystyle\int i\,dt$ is the phasor of $i$ **divided by** $j\omega$.

**Check it the slow way.** Take $i = I_m\cos\omega t$ (phasor angle 0°). Then $\dfrac{di}{dt} = -\omega I_m\sin\omega t = \omega I_m\cos(\omega t + 90^\circ)$. The size became $\omega$ times bigger and the angle moved 90° forward. Multiplying by $j\omega = \omega\angle90^\circ$ does exactly that ✓.

```remember
- Differentiating a sinusoid = multiplying its phasor by $j\omega$ (size × ω, angle + 90°).
- Integrating = dividing by $j\omega$ (size ÷ ω, angle − 90°).
- So a differential equation in time becomes an **algebraic** equation in phasors.
```

## Impedance of R, L and C

```definition
**Impedance** $\mathbf Z = \dfrac{\mathbf V}{\mathbf I}$: the ratio of the voltage phasor to the current phasor of an element or a network, in ohms (Ω). It is the AC version of resistance. Its length $|\mathbf Z| = V/I$ tells how much the element opposes current; its angle tells by how much the voltage **leads** the current. Impedance is a complex number but **not** a phasor: it does not stand for any wave.
```

Now apply the $j\omega$ rule to each element.

**Resistor.** $v = Ri$ gives $\mathbf V = R\,\mathbf I$, so $\mathbf Z_R = R$. Angle 0°: voltage and current **in phase**.

**Inductor.** $v = L\,\dfrac{di}{dt}$ gives $\mathbf V = L\cdot j\omega\,\mathbf I$, so

$$\mathbf Z_L = j\omega L = jX_L, \qquad X_L = \omega L = 2\pi fL\ \ (\Omega)$$

The $j$ means the voltage is 90° **ahead** of the current, so the **current lags by 90°**. Physical sense: an inductor fights any change of current, and a faster wave changes faster, so the opposition grows with frequency. At DC ($f = 0$) $X_L = 0$: a plain wire. Number: 0.1 H at 50 Hz gives $X_L = 314\times0.1 = 31.4$ Ω.

**Capacitor.** $i = C\,\dfrac{dv}{dt}$ gives $\mathbf I = j\omega C\,\mathbf V$, so

$$\mathbf Z_C = \frac{1}{j\omega C} = \frac{-j}{\omega C} = -jX_C, \qquad X_C = \frac{1}{\omega C} = \frac{1}{2\pi fC}\ \ (\Omega)$$

The $-j$ means the voltage is 90° **behind** the current, so the **current leads by 90°**. Physical sense: a capacitor passes current only while its voltage is changing; a faster wave changes faster, so more current flows and the opposition **falls** with frequency. At DC it blocks completely (open circuit). Number: 100 µF at 50 Hz gives $X_C = \dfrac{1}{314\times100\times10^{-6}} = 31.8$ Ω.

$X_L$ and $X_C$ are called **reactances**. Like resistance they are in ohms, but they store energy and give it back instead of turning it into heat (lesson 2).

![How current sits against voltage in R, L and C](fig:ec6-phasors)

```formula
| Element | Impedance | Voltage vs current |
|---|---|---|
| R | $R$ | in phase |
| L | $jX_L = j\omega L$ | V **leads** I by 90° |
| C | $-jX_C = \dfrac{1}{j\omega C}$ | V **lags** I by 90° |
Series: $Z = Z_1 + Z_2 + \ldots$; parallel: $\dfrac1Z = \dfrac1{Z_1} + \dfrac1{Z_2} + \ldots$ (admittance $Y = 1/Z = G + jB$).
```

```remember
- $X_L \propto f$ (inductor: short at DC, open at very high $f$).
- $X_C \propto \dfrac1f$ (capacitor: open at DC, short at very high $f$). Halving $f$ **doubles** $X_C$.
- Memory aid: **ELI the ICE man**: in L, voltage (E) comes before current (I); in C, current (I) comes before voltage (E).
- All DC circuit laws (KVL, KCL, Thevenin, superposition) work with phasors and impedances.
```

```example Capacitive reactance when the frequency changes
A capacitor offers 5 Ω at 50 Hz. The frequency is lowered to 25 Hz.
:::given $\given{X_{C1} = 5\ \Omega}$ at $\given{f_1 = 50\ \text{Hz}}$; $\given{f_2 = 25\ \text{Hz}}$
:::find $\find{X_{C2}}$
:::idea A capacitor opposes less the faster things change. Half the frequency: twice the opposition.
:::step $X_C = 1/(2\pi fC)$, so $X_C\times f$ stays the same
$X_{C2} = X_{C1}\times\dfrac{f_1}{f_2}$
:::step Put in numbers
$X_{C2} = 5\times\dfrac{50}{25} = 5\times2$
:::answer $\ans{X_{C2} = 10\ \Omega}$. Lower frequency, slower change, less current, more opposition ✓. Trap: an inductor would go the other way (2.5 Ω).
:::more **A small bucket under a tap that is turned to and fro:** the slower the change, the longer the bucket stands full and lets nothing more in.

**Wrong turns**
- 2.5: coil.
- 5: "reactance is a fixed property".
- 10 with minus sign lost in Z: Z = −j10.

**Limits:** f → 0: X_C → ∞: blocks dc; f → ∞: 0: short circuit. A coil the other way.

**Current at the same voltage:** half. At harmonics: 5th: X_C = 1 Ω: the current of the 5th harmonic is five times as easy: capacitors in a network with rectifiers get hot: reason for detuning coils in series.

**C itself:** 1/(314 × 5) = 637 µF.

**With a coil of 5 Ω at 50 Hz in series:** at 50 Hz resonance; at 25 Hz: 2.5 − 10 = −7.5: capacitive: "below resonance the capacitor rules".

**Product X_L·X_C** = L/C: does not depend on f: a nice GATE trick.
:::remember **X_C ∝ 1/f, X_L ∝ f.**
```

## Series and parallel impedances; admittance

**Series.** The same current $\mathbf I$ flows through every part. By KVL the voltages add: $\mathbf V = \mathbf Z_1\mathbf I + \mathbf Z_2\mathbf I = (\mathbf Z_1 + \mathbf Z_2)\,\mathbf I$. So impedances in series **add**, exactly like resistances. For R, L and C in series:

$$\mathbf Z = R + j\Big(\omega L - \frac{1}{\omega C}\Big) = R + jX, \qquad |\mathbf Z| = \sqrt{R^2 + X^2}, \qquad \phi = \tan^{-1}\frac{X}{R}$$

$X = X_L - X_C$ is the **net reactance**. If $X > 0$ the circuit is **inductive** (current lags); if $X < 0$ it is **capacitive** (current leads); if $X = 0$ the two reactances cancel, which is **resonance** (Chapter 7).

**Parallel.** The same voltage $\mathbf V$ sits across every branch. By KCL the currents add: $\mathbf I = \dfrac{\mathbf V}{\mathbf Z_1} + \dfrac{\mathbf V}{\mathbf Z_2}$. So $\dfrac{1}{\mathbf Z} = \dfrac{1}{\mathbf Z_1} + \dfrac{1}{\mathbf Z_2}$, and for two branches $\mathbf Z = \dfrac{\mathbf Z_1\mathbf Z_2}{\mathbf Z_1 + \mathbf Z_2}$.

Adding the reciprocals gets tiring, so we give the reciprocal its own name.

```definition
**Admittance** $\mathbf Y = \dfrac{1}{\mathbf Z} = \dfrac{\mathbf I}{\mathbf V}$, in siemens (S): how easily the element lets current through. Write $\mathbf Y = G + jB$:
- $G$ = **conductance** (S), the real part;
- $B$ = **susceptance** (S), the imaginary part.
Admittances in **parallel add**: $\mathbf Y = \mathbf Y_1 + \mathbf Y_2 + \ldots$
Single elements: $\mathbf Y_R = \dfrac1R$, $\mathbf Y_L = \dfrac{1}{j\omega L} = -\dfrac{j}{\omega L}$, $\mathbf Y_C = j\omega C$.
```

**Trap: $G$ is not simply $1/R$.** For $\mathbf Z = R + jX$, multiply top and bottom by the conjugate $R - jX$ (this is how we divide by a complex number):

$$\mathbf Y = \frac{1}{R + jX} = \frac{R - jX}{(R + jX)(R - jX)} = \frac{R - jX}{R^2 + X^2} \quad\Rightarrow\quad G = \frac{R}{R^2 + X^2},\ \ B = \frac{-X}{R^2 + X^2}$$

$G = 1/R$ only when $X = 0$.

```example Admittance of a coil
A coil has $\mathbf Z = 3 + j4\ \Omega$.
:::given $\given{R = 3\ \Omega},\ \given{X = 4\ \Omega}$
:::find $\find{\mathbf Y = G + jB}$
:::idea Admittance is "how easily". Turn the complex number over: top and bottom times the conjugate; the sign of j changes.
:::step $R^2 + X^2$
$9 + 16 = 25$
:::step $G = R/25$
$3/25 = 0.12\ \text{S}$
:::step $B = -X/25$
$-4/25 = -0.16\ \text{S}$
:::answer $\ans{\mathbf Y = 0.12 - j0.16\ \text{S}}$. Check: $|\mathbf Y| = \sqrt{0.0144 + 0.0256} = 0.2 = 1/|\mathbf Z| = 1/5$ ✓. Note $G = 0.12 \ne 1/3$.
:::more **Ease instead of resistance:** for parallel circuits one adds ease.

**Wrong turns**
- 1/3 + 1/(j4) = 0.333 − j0.25: this belongs to 3 Ω **parallel** to j4.
- +j0.16.
- 1/5 as G.

**What does it say?** The coil acts like a parallel pair: R_p = 1/0.12 = 8.33 Ω and X_p = 1/0.16 = 6.25 Ω: same behaviour at this frequency: series ↔ parallel conversion: R_p = Z²/R, X_p = Z²/X ✓ 25/3, 25/4.

**Use:** power factor correction: a parallel capacitor with B = +0.16 S makes the whole purely real: Y = 0.12: the line current falls from 0.2 V to 0.12 V: to 60%.

**Resonance of a practical coil with C** is just this calculation: next chapter.

**At another frequency** everything must be calculated anew: X changes, so G changes as well: G is not constant even though R is.
:::remember **Y = (R − jX)/|Z|².** So G is not simply 1/R.
```

```example Total impedance from branch currents (APDCL 2023)
A voltage $(3 + j4)$ V is applied across two parallel impedances. The branch currents are $(1 + j1)$ A and $(0.2 - j0.6)$ A.
:::given $\given{\mathbf V = 3 + j4\ \text{V}}$, $\given{\mathbf I_1 = 1 + j1}$, $\given{\mathbf I_2 = 0.2 - j0.6}$ A
:::find Total impedance $\find{\mathbf Z}$
:::idea Side by side the branch currents add. Then Z is just total voltage over total current, as with DC, only with arrows.
:::step KCL: add the branch currents (across parts, then up parts)
$\mathbf I = (1 + 0.2) + j(1 - 0.6) = 1.2 + j0.4\ \text{A}$
:::step $\mathbf Z = \mathbf V/\mathbf I$: multiply top and bottom by the conjugate $1.2 - j0.4$
$\dfrac{(3 + j4)(1.2 - j0.4)}{(1.2)^2 + (0.4)^2}$
:::step Denominator
$1.44 + 0.16 = 1.6$
:::step Numerator, term by term: $3\times1.2$, $3\times(-j0.4)$, $j4\times1.2$, $j4\times(-j0.4)$
$3.6 - j1.2 + j4.8 + 1.6$
:::step Collect
$5.2 + j3.6$
:::step Divide by 1.6
$3.25 + j2.25\ \Omega$
:::answer $\ans{\mathbf Z = 3.25 + j2.25\ \Omega}$. Sense check: $|\mathbf V| = 5$ V, $|\mathbf I| = 1.265$ A, $5/1.265 = 3.95$, and $\sqrt{3.25^2 + 2.25^2} = 3.95$ ✓. Trap: adding the impedances of the branches instead of their currents.
:::more **Two rivers flow together:** amounts and directions both count.

**Wrong turns**
- 5/1.265 without angle.
- (3 + j4)/(1.2 + j0.4): 3/1.2 + j4/0.4 = 2.5 + j10: division part by part: wrong.
- Conjugate only above.

**In polar form:** 5∠53.1° ÷ 1.265∠18.4° = 3.95∠34.7° ✓ = 3.25 + j2.25. Division: polar is quicker; addition: rectangular.

**Branches one by one:** Z₁ = (3 + j4)/(1 + j) = 3.5 + j0.5; Z₂ = (3 + j4)/(0.2 − j0.6) = −4.5 + j6.5: a negative resistance! Calculated: (3 + j4)(0.2 + j0.6)/0.4 = (0.6 − 2.4 + j(1.8 + 0.8))/0.4 = −4.5 + j6.5: so branch 2 **gives** power: the numbers of the paper are not from a passive circuit; the wanted total is still right. Such a check shows how papers are made.

**Total power:** 1.265² × 3.25 = 5.2 W ✓ (real part of V·I*: 3 × 1.2 + 4 × 0.4 = 5.2).
:::remember **Divide: multiply by the conjugate below.**
```

## Phasor diagrams of RL, RC and RLC circuits

A phasor diagram is the photograph of all the arrows. Start with the quantity that is **common** to all parts: in a series circuit that is the current, so draw $\mathbf I$ along the reference (pointing right). Then draw each part's voltage from the impedance rules:
- $\mathbf V_R = R\mathbf I$ points **along** $\mathbf I$;
- $\mathbf V_L = jX_L\mathbf I$ points **90° ahead** (straight up);
- $\mathbf V_C = -jX_C\mathbf I$ points **90° behind** (straight down).

The supply voltage is their arrow sum (KVL).

![Series RL, RC and RLC: the current is the reference, and the supply voltage is the arrow sum of the part voltages](fig:ec6-series-diagrams)

Read the three pictures:
- **RL:** $\mathbf V_R$ and $\mathbf V_L$ are at right angles, so they form a right triangle with $\mathbf V$ as the long side: $V = \sqrt{V_R^2 + V_L^2}$. The current lags $\mathbf V$ by $\phi = \tan^{-1}(X_L/R)$.
- **RC:** the same triangle drawn downwards. The current **leads** $\mathbf V$ by $\tan^{-1}(X_C/R)$.
- **RLC:** $\mathbf V_L$ and $\mathbf V_C$ point in **opposite** directions, so they partly cancel. Only their difference $V_L - V_C$ adds to $V_R$ at right angles: $V = \sqrt{V_R^2 + (V_L - V_C)^2}$. That is why $V_L$ (or $V_C$) **alone can be bigger than the supply voltage**, which looks impossible until you see the arrows.

Divide every side of the voltage triangle by $I$ and you get the **impedance triangle**: sides $R$, $X$ and $|\mathbf Z|$, with the same angle $\phi$. Lesson 2 multiplies it by $I^2$ to get the power triangle.

**Parallel circuits** are drawn the other way round. Now the **voltage** is common, so $\mathbf V$ is the reference, and each branch current is drawn from it: $\mathbf I_R$ along $\mathbf V$, $\mathbf I_L$ 90° **behind**, $\mathbf I_C$ 90° **ahead**. The supply current is their arrow sum: $I = \sqrt{I_R^2 + (I_C - I_L)^2}$.

![Parallel RLC: the voltage is the reference; the branch currents add as arrows](fig:ec6-parallel-diagram)

```watchout
Voltages across R and C (or L) do **not** add arithmetically: they are 90° apart. Use $V = \sqrt{V_R^2 + (V_L - V_C)^2}$ in a series circuit. In the same way, branch currents in parallel add as arrows: $I = \sqrt{I_R^2 + (I_C - I_L)^2}$.
```

```example Series RLC: the part voltages
A series circuit has $R = 30\ \Omega$, $X_L = 80\ \Omega$, $X_C = 40\ \Omega$ across a 100 V (rms) supply.
:::given $\given{R = 30},\ \given{X_L = 80},\ \given{X_C = 40}\ \Omega$; $\given{V = 100\ \text{V}}$
:::find $\find{I}$, the angle $\find{\phi}$, and the voltage across each part
:::idea Coil and capacitor pull in opposite directions, so only their difference remains. With R it forms a right triangle.
:::step Net reactance $X = X_L - X_C$
$80 - 40 = 40\ \Omega$ (inductive)
:::step $|\mathbf Z| = \sqrt{R^2 + X^2}$
$\sqrt{900 + 1600} = \sqrt{2500} = 50\ \Omega$
:::step $I = V/|\mathbf Z|$
$100/50 = 2\ \text{A}$
:::step $\phi = \tan^{-1}(X/R)$
$\tan^{-1}(40/30) = 53.13^\circ$ (current lags)
:::step $V_R = IR$
$2\times30 = 60\ \text{V}$
:::step $V_L = IX_L$
$2\times80 = 160\ \text{V}$
:::step $V_C = IX_C$
$2\times40 = 80\ \text{V}$
:::answer $\ans{I = 2\ \text{A lagging by } 53.13^\circ;\ V_R = 60,\ V_L = 160,\ V_C = 80\ \text{V}}$. Check with arrows: $\sqrt{60^2 + (160 - 80)^2} = \sqrt{3600 + 6400} = 100$ V ✓. The inductor has 160 V across it on a 100 V supply; adding the readings ($60 + 160 + 80 = 300$ V) is wrong.
:::more **Two strong people pull a rope against each other:** each pulls with 160 and 80, the knot feels only 80.

**Wrong turns**
- Z = 30 + 80 + 40.
- 300 V.
- X_C − X_L: sign and so "leads".

**What if X_L = X_C = 80?** Resonance: I = 3.33 A; V_L = V_C = 267 V: far above the supply: danger for the capacitor's insulation; the difference zero.

**Power:** 2² × 30 = 120 W; Q = 4 × 40 = 160 VAr; S = 200: pf 0.6 ✓ 3-4-5 again.

**A voltmeter across L and C together:** 80 V; across R and L: 2 × √(900 + 6400) = 171 V.

**In the reverse question** the three readings are given and the supply asked: √(V_R² + (V_L − V_C)²): the most frequent AC question in all APSC papers.

**With a coil that has its own resistance** its voltage is not at 90°: then add R_coil to R first.
:::remember **Part voltages may exceed the supply: arrows.**
```

```example Capacitor loading a signal generator (GATE 2021)
A generator with 50 Ω internal resistance gives 10 V peak-to-peak at 1 kHz on open circuit. A capacitor connected across its terminals brings this down to 8 V peak-to-peak. Find $C$.
:::given $\given{R = 50\ \Omega}$, $\given{f = 1\ \text{kHz}}$, open-circuit $\given{10\ \text{V}}$, loaded $\given{8\ \text{V}}$ (both p-p)
:::find $\find{C}$
:::idea R and C stand at right angles, so the share is taken with Pythagoras, not with plain addition.
:::step Picture: the 50 Ω and the capacitor form a divider; the capacitor voltage is the output. Ratio of sizes:
$\dfrac{X_C}{|R - jX_C|} = \dfrac{8}{10} = 0.8$
:::step $|R - jX_C| = \sqrt{50^2 + X_C^2}$ (arrows at right angles), so
$X_C = 0.8\sqrt{2500 + X_C^2}$
:::step Square both sides
$X_C^2 = 0.64(2500 + X_C^2) = 1600 + 0.64X_C^2$
:::step Bring the $X_C^2$ terms together
$0.36X_C^2 = 1600$
:::step Divide and take the root
$X_C^2 = 4444.4,\quad X_C = 66.67\ \Omega$
:::step $C = \dfrac{1}{2\pi fX_C} = \dfrac{1}{2\times3.1416\times1000\times66.67}$
$\dfrac{1}{418\,900} = 2.39\times10^{-6}\ \text{F}$
:::answer $\ans{C = 2.39\ \mu\text{F}}$. Trap: an ordinary divider $X_C/(50 + X_C) = 0.8$ gives $X_C = 200\ \Omega$, which is wrong because R and C are 90° apart. Peak-to-peak or rms does not matter here: only the ratio is used.
:::more **Two legs of a right-angled triangle:** R and X_C; the source sees the long side.

**Wrong turns**
- 200 Ω → 0.8 µF.
- 8/10 taken for the resistor's share.
- p-p turned to rms for only one of them.

**By 3-4-5:** ratio 0.8 → the other side 0.6: R/Z = 0.6 → Z = 83.3, X_C = 66.7 ✓ in five seconds.

**Voltage across the internal 50 Ω:** 6 V p-p: 8² + 6² = 10² ✓.

**By frequency:** H = 1/√(1 + (ωRC)²) = 0.8 → ωRC = 0.75 ✓: C = 0.75/(6283 × 50) = 2.39 µF: the low-pass way.

**Where is it met?** Cable capacitance loads a sensor: with 10 kΩ inside and 1 nF of cable: at 12 kHz already 0.8: that is why high-frequency lines are 50 Ω and probes have ×10.

**At 2 kHz:** ωRC = 1.5: 5.55 V p-p.
:::remember **|V_C|/V = X_C/√(R² + X_C²).**
```

## KCL, KVL, node, mesh and Thevenin with phasors

**Why the DC methods still work.** KCL says $i_1 + i_2 + i_3 = 0$ at a node at **every** instant. Each current is the shadow of its arrow, so the shadow of the arrow sum $(\mathbf I_1 + \mathbf I_2 + \mathbf I_3)e^{j\omega t}$ is zero at every instant. A turning arrow whose shadow is **always** zero must have zero length (otherwise, a quarter turn later, it would cast a shadow). So $\mathbf I_1 + \mathbf I_2 + \mathbf I_3 = 0$: **KCL holds for phasors**. KVL follows the same way, and $\mathbf V = \mathbf Z\mathbf I$ is Ohm's law for each element.

Every method of Chapters 2 to 4 is built from only these three facts. So dividers, node and mesh analysis, source transformation, superposition, Thevenin and Norton all carry over unchanged, with $\mathbf Z$ in place of $R$ and complex arithmetic in place of real arithmetic.

```formula
**Recipe for any AC steady-state problem:**
1. Write every source as a phasor (same function, rms, angle).
2. Replace $R \to R$, $L \to j\omega L$, $C \to \dfrac{1}{j\omega C}$.
3. Solve exactly as a DC circuit (KCL, KVL, node, mesh, Thevenin), with complex numbers.
4. If needed, go back to time: $\mathbf I = I\angle\alpha \ \to\ i(t) = \sqrt2\,I\cos(\omega t + \alpha)$.
```

We now solve **one circuit with two methods**, so you can see they agree. A 10 V (rms, 0°) source feeds node $a$ through a 2 Ω resistor. From node $a$ to the bottom wire there are a capacitor of $-j4\ \Omega$ and a 4 Ω load resistor, in parallel.

![The worked circuit: a 10∠0° V source, 2 Ω in series, and −j4 Ω in parallel with 4 Ω](fig:ec6-node-circuit)

```example Node voltage method
:::given $\given{\mathbf V_s = 10\angle0^\circ\ \text{V}}$; $\given{2\ \Omega}$ series; $\given{-j4\ \Omega}$ and $\given{4\ \Omega}$ from node $a$ to the reference
:::find The node voltage $\find{\mathbf V_a}$
:::idea The same KCL as in DC, only the resistances are complex numbers. Clear the fractions, collect, divide.
:::step KCL at node $a$: currents leaving through the three branches add to zero
$\dfrac{\mathbf V_a - 10}{2} + \dfrac{\mathbf V_a}{-j4} + \dfrac{\mathbf V_a}{4} = 0$
:::step Use $\dfrac{1}{-j} = j$, so $\dfrac{\mathbf V_a}{-j4} = \dfrac{j\mathbf V_a}{4}$; multiply every term by 4
$2(\mathbf V_a - 10) + j\mathbf V_a + \mathbf V_a = 0$
:::step Collect the $\mathbf V_a$ terms
$(3 + j)\mathbf V_a = 20$
:::step Divide: multiply top and bottom by $3 - j$
$\mathbf V_a = \dfrac{20(3 - j)}{9 + 1} = \dfrac{60 - j20}{10}$
:::step Simplify
$\mathbf V_a = 6 - j2\ \text{V}$
:::step Polar form: $\sqrt{36 + 4}$, $\tan^{-1}(-2/6)$
$6.32\angle-18.4^\circ\ \text{V}$
:::answer $\ans{\mathbf V_a = 6 - j2 = 6.32\angle-18.4^\circ\ \text{V}}$. Sense check: smaller than 10 V and lagging a little, as a divider with a capacitor should be ✓.
:::more **The old book-keeping of currents,** now with arrows.

**Wrong turns**
- 1/(−j4) = −j0.25: sign.
- 10∠0 divided with 2 − j4 without the 4 Ω.
- Conjugate forgotten: 20/3 + 20/j.

**Test by currents:** I_s = (10 − 6 + j2)/2 = 2 + j1; I_C = (6 − j2)/(−j4) = 0.5 + j1.5; I_R = 1.5 − j0.5: sum 2 + j1 ✓.

**Power:** source: Re(10 × (2 − j1)) = 20 W; 2 Ω: 5 × 2 = 10; 4 Ω: 2.5 × 4 = 10 ✓. Q: −10 VAr: capacitor 2.5 × 4 = 10 ✓.

**With conductances:** V_a = 5/(0.5 + 0.25 + j0.25): Millman: one line ✓.

**The calculator** of GATE has no complex mode: so practise (a + jb)/(c + jd) by hand: numerator × conjugate ÷ (c² + d²).

**Two nodes:** the same with a 2 × 2 determinant.
:::remember **1/(−j) = +j.**
```

Suppose we want to study the **load** (the 4 Ω) for many values. Thevenin's theorem replaces everything else by one source $\mathbf V_{th}$ in series with one impedance $\mathbf Z_{th}$, exactly as in Chapter 4.

![Thevenin step by step: remove the load, find the open-circuit voltage, kill the source to find Zth, then reconnect](fig:ec6-thevenin-steps)

```example Thevenin equivalent
:::given The node-method circuit; the 4 Ω is the load
:::find $\find{\mathbf V_{th}}$, $\find{\mathbf Z_{th}}$, then $\mathbf V_a$ again
:::idea Cut out the load, find the open voltage and the impedance looking in, then put it back.
:::step Remove the load. Open-circuit voltage = divider of 2 Ω and $-j4$
$\mathbf V_{th} = 10\times\dfrac{-j4}{2 - j4}$
:::step Multiply top and bottom by $2 + j4$; denominator $4 + 16 = 20$
$\dfrac{-j40(2 + j4)}{20} = \dfrac{-j80 + 160}{20}$
:::step Simplify
$\mathbf V_{th} = 8 - j4\ \text{V}$
:::step Kill the source (short it): 2 Ω in parallel with $-j4$
$\mathbf Z_{th} = \dfrac{2\times(-j4)}{2 - j4} = \dfrac{-j8(2 + j4)}{20}$
:::step Multiply out: $-j8\times2 = -j16$, $-j8\times j4 = +32$
$\mathbf Z_{th} = \dfrac{32 - j16}{20} = 1.6 - j0.8\ \Omega$
:::step Reconnect 4 Ω: divider $\mathbf V_a = \mathbf V_{th}\times\dfrac{4}{\mathbf Z_{th} + 4}$
$\dfrac{(8 - j4)\times4}{5.6 - j0.8} = \dfrac{32 - j16}{5.6 - j0.8}$
:::step Multiply top and bottom by $5.6 + j0.8$; denominator $31.36 + 0.64 = 32$
$\text{top} = 179.2 + j25.6 - j89.6 + 12.8 = 192 - j64$
:::step Divide by 32
$\mathbf V_a = 6 - j2\ \text{V}$
:::answer $\ans{\mathbf V_{th} = 8 - j4\ \text{V},\ \ \mathbf Z_{th} = 1.6 - j0.8\ \Omega}$, and $\mathbf V_a = 6 - j2$ V, the same as the node method ✓. Lesson 2 uses this Thevenin circuit for maximum power transfer.
:::more **Look into the black box from the outside:** one source, one impedance.

**Wrong turns**
- Z_th = 2 − j4: series instead of parallel.
- Load left in for V_th.
- 8 − j4 as 8.94 V and then dividing sizes only: 8.94 × 4/5.66 = 6.32 ✓ the size is right, if Z_th + 4 is added as arrows.

**Check by short-circuit current:** 10/2 = 5 A; V_th/Z_th = (8 − j4)/(1.6 − j0.8) = 5 ✓.

**Norton:** 5 A in parallel with 1.6 − j0.8.

**What does the −j0.8 tell?** The box looks capacitive: best load is inductive: example 8 of the next lesson.

**Why worth the effort?** For **several** loads: 4 Ω, 10 Ω, a coil: each takes one line; the node method would start anew each time.

**With dependent sources:** V_oc and I_sc, or a test source: like in dc.
:::remember **AC Thevenin = DC Thevenin with Z.**
```

Now a two-loop circuit for the mesh method. A 10 V source drives mesh 1 through 2 Ω; an inductor of $j2\ \Omega$ is shared by the two meshes; mesh 2 also has a capacitor of $-j2\ \Omega$ and a 2 Ω load.

![Mesh example: two meshes sharing the j2 Ω inductor](fig:ec6-mesh-circuit)

```example Mesh current method
:::given $\given{\mathbf V_s = 10\angle0^\circ}$ V; mesh 1: $\given{2\ \Omega}$ and shared $\given{j2\ \Omega}$; mesh 2: shared $\given{j2}$, $\given{-j2\ \Omega}$, $\given{2\ \Omega}$
:::find Mesh currents $\find{\mathbf I_1}$, $\find{\mathbf I_2}$ (both clockwise)
:::idea Two windows, two currents. The coil in the middle is shared, so its impedance goes with the difference.
:::step KVL mesh 1: own impedances × $\mathbf I_1$, minus shared × $\mathbf I_2$
$(2 + j2)\mathbf I_1 - j2\,\mathbf I_2 = 10$
:::step KVL mesh 2 (no source): own impedances $j2 - j2 + 2 = 2$
$-j2\,\mathbf I_1 + 2\,\mathbf I_2 = 0$
:::step From mesh 2
$\mathbf I_2 = j\,\mathbf I_1$
:::step Put into mesh 1: $-j2\times j\mathbf I_1 = +2\mathbf I_1$
$(2 + j2 + 2)\mathbf I_1 = (4 + j2)\mathbf I_1 = 10$
:::step Divide: multiply top and bottom by $4 - j2$; denominator $16 + 4 = 20$
$\mathbf I_1 = \dfrac{10(4 - j2)}{20} = 2 - j1\ \text{A}$
:::step $\mathbf I_2 = j(2 - j1)$
$\mathbf I_2 = j2 + 1 = 1 + j2\ \text{A}$
:::answer $\ans{\mathbf I_1 = 2 - j1 = 2.24\angle-26.6^\circ\ \text{A},\ \ \mathbf I_2 = 1 + j2 = 2.24\angle63.4^\circ\ \text{A}}$. Check: the shared inductor carries $\mathbf I_1 - \mathbf I_2 = 1 - j3$, so its voltage is $j2(1 - j3) = 6 + j2$ V. The same voltage must push $\mathbf I_2$ through $2 - j2$: $(2 - j2)(1 + j2) = 2 + j4 - j2 + 4 = 6 + j2$ ✓.
:::more **Two rooms share one wall:** what one does, the other feels.

**Wrong turns**
- Shared term with plus sign (if both run clockwise, minus).
- −j2 · j = −2: it is +2: j² = −1 twice.
- Self impedance of mesh 2 as 2 + j2 − (−j2).

**Power check:** source: 10 × 2 = 20 W; 2 Ω: 5 × 2 = 10; right 2 Ω: 5 × 2 = 10 ✓. Q: Im(10 × (2 + j1)) = 10 VAr: coil |1 − j3|² × 2 = 20, capacitor 5 × 2 = −10 ✓.

**By network reduction:** 2 − j2 parallel to j2: (2 − j2)(j2)/2 = 2 + j2; plus 2 = 4 + j2 ✓ = 10/I₁. Quicker here; meshes win with two sources.

**Interesting:** mesh 2 total is purely real: j2 − j2: resonance inside: I₂ is I₁ turned by 90°.

**Number of equations:** b − n + 1 meshes against n − 1 nodes: take the smaller.
:::remember **Own Z plus, shared Z minus.**
```

```watchout
- Phasors of **different frequencies** cannot be added: each has its own $e^{j\omega t}$. With two sources at different frequencies, use superposition: solve each one separately (its own $X_L$ and $X_C$), go back to time functions, and add those.
- A DC source in an AC circuit is a source with $\omega = 0$: there an inductor is a short and a capacitor is an open.
- Keep one reference function (all cosines or all sines) for the whole problem.
```

## How the exam asks it

```remember
- RMS $= 0.707V_m$; average (half cycle) $= 0.637V_m$; form factor 1.11; crest factor 1.414; average/rms $= 0.9$.
- Phasor $=$ rms length and angle of a cosine (convert sines first: $\sin x = \cos(x - 90^\circ)$).
- $d/dt \to j\omega$; $\int dt \to 1/(j\omega)$.
- R: in phase; L: I lags 90°; C: I leads 90°.
- $Z = R + j(X_L - X_C)$, $X_L = \omega L$, $X_C = 1/(\omega C)$; $Y = 1/Z = G + jB$, and $G = R/(R^2 + X^2)$, not $1/R$.
- Series voltages and parallel currents add as arrows: $V = \sqrt{V_R^2 + (V_L - V_C)^2}$.
- KCL, KVL, node, mesh, Thevenin all work with phasors and impedances.
```

**Typical GATE-style question:** A sinusoid has a peak value of 100 V. Its rms value is (A) 63.7 V (B) 70.7 V (C) 100 V (D) 141.4 V. Answer: (B).
