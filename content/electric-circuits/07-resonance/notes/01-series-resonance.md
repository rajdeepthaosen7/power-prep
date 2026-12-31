## The idea: a circuit with a rhythm of its own

Think of a child on a swing. If you push at any odd moment, sometimes you push while the swing is coming towards you, and you fight it. But if you push **once every swing, at just the right moment**, every push adds to the last one, and the swing goes higher and higher. Only the friction of the air and the rope stops it from going on rising for ever.

A circuit with an inductor $L$ and a capacitor $C$ also has a natural rhythm. Energy likes to swing back and forth between the two. If the supply pushes at exactly that rhythm, the current becomes as large as it can be, and only the resistance $R$ (the "friction") limits it. This is **resonance**. A radio uses it to pick one station out of hundreds, and a power engineer must watch for it, because it can build up dangerous voltages.

In this lesson we take the **series** circuit: $R$, $L$ and $C$ one after another. We will find the rhythm, see what happens to the impedance, the current and the voltages, and then measure how "sharp" the resonance is.

## First, how L and C behave as the frequency changes

We need three quantities, so let us define them before using them.

- **Angular frequency** $\omega$ (omega), in radians per second (rad/s): $\omega = 2\pi f$, where $f$ is the ordinary frequency in hertz. For our 50 Hz mains, $\omega = 2\pi\times50 \approx 314$ rad/s.
- **Inductive reactance** $X_L = \omega L$, in ohms. It is how strongly an inductor opposes an alternating current. For $L = 0.1$ H at $\omega = 1000$ rad/s, $X_L = 100\ \Omega$.
- **Capacitive reactance** $X_C = \dfrac{1}{\omega C}$, in ohms. For $C = 10\ \mu$F at $\omega = 1000$ rad/s, $X_C = \dfrac{1}{1000\times10^{-5}} = 100\ \Omega$.

Why does one rise with frequency and the other fall?

**The inductor ($X_L$ rises).** An inductor obeys $v = L\,\dfrac{di}{dt}$: it pushes back against any **change** of current. At a high frequency the current has to change direction very quickly, so the push-back is large. Think of a heavy flywheel: you can turn it slowly back and forth easily, but try to rock it back and forth fast and it resists hard. So $X_L = \omega L$ grows in step with $\omega$.

**The capacitor ($X_C$ falls).** A capacitor is like a rubber sheet stretched across a water pipe. Water can push the sheet one way, then the other, but cannot pass straight through. At a **low** frequency the water pushes the sheet a long way in one direction, the sheet stretches tight and pushes back strongly: little flow. At a **high** frequency the water turns round long before the sheet is stretched, so the sheet hardly resists at all. So $X_C = 1/(\omega C)$ is huge at low $\omega$ and small at high $\omega$. (At DC, $\omega = 0$, a capacitor is an open circuit.)

```remember
- $X_L = \omega L$ **rises** with frequency (an inductor blocks fast changes; at DC it is a short circuit).
- $X_C = \dfrac{1}{\omega C}$ **falls** with frequency (a capacitor blocks slow changes; at DC it is an open circuit).
- In the $j$-notation, an inductor is $+jX_L$ and a capacitor is $-jX_C$: they point in **opposite** directions.
```

That last line is the heart of resonance. The inductor's voltage is 90° **ahead** of the current; the capacitor's voltage is 90° **behind** it. So in a series circuit they work **against each other**.

## The series RLC circuit and its impedance

![A series RLC circuit: the same current I flows through R, L and C, and the three voltages V_R, V_L, V_C add up to the supply V](fig:ec7-series-circuit)

There is only one path, so **one current $I$ flows through all three parts**, just as water in one pipe has the same flow everywhere. Kirchhoff's voltage law says the supply voltage $V$ is the (phasor) sum of the three voltages. Each part's voltage is $I$ times its impedance:

- resistor: $V_R = I R$ (in phase with $I$),
- inductor: $V_L = I(jX_L)$ (90° ahead of $I$),
- capacitor: $V_C = I(-jX_C)$ (90° behind $I$).

Add them: $V = I\,[R + j(X_L - X_C)]$. The bracket is the **impedance** $Z$ of the whole circuit (impedance = total opposition to AC, in ohms).

```formula
$$Z = R + j\left(\omega L - \frac{1}{\omega C}\right) = R + j(X_L - X_C)$$
$$|Z| = \sqrt{R^2 + (X_L - X_C)^2}, \qquad \text{phase angle of } Z:\ \phi = \tan^{-1}\frac{X_L - X_C}{R}$$
```

The net reactance $X = X_L - X_C$ decides the character of the circuit:
- $X_L > X_C$: $X$ is positive, the circuit acts like an inductor (**inductive**), current lags voltage.
- $X_C > X_L$: $X$ is negative, the circuit acts like a capacitor (**capacitive**), current leads voltage.

Now let the frequency slide from very low to very high and watch the picture below.

![X_L rises as a straight line, X_C falls as a curve; they cross at ω0, where |Z| touches its lowest value R](fig:ec7-reactance)

At low frequency $X_C$ is huge, so $|Z|$ is huge. At high frequency $X_L$ is huge, so $|Z|$ is huge again. In between, the rising line and the falling curve **must cross**. At the crossing, $X_L - X_C = 0$, and $|Z|$ drops to its lowest possible value: just $R$.

## The resonance condition: finding the rhythm

```definition
**Series resonance** is the condition in which the inductive and capacitive reactances are equal, $X_L = X_C$, so they cancel and the circuit's impedance is purely resistive. The frequency at which this happens is the **resonant frequency** $\omega_0$ (rad/s) or $f_0$ (Hz).
```

Let us find $\omega_0$ step by step. Set the two reactances equal:

$$\omega_0 L = \frac{1}{\omega_0 C}$$

Multiply both sides by $\omega_0 C$:

$$\omega_0^2\,LC = 1 \quad\Rightarrow\quad \omega_0^2 = \frac{1}{LC}$$

Take the square root (only the positive root is a real frequency):

```formula
$$\omega_0 = \frac{1}{\sqrt{LC}}\ \text{rad/s}, \qquad f_0 = \frac{\omega_0}{2\pi} = \frac{1}{2\pi\sqrt{LC}}\ \text{Hz}$$
$R$ does **not** appear: the rhythm is set by $L$ and $C$ alone, just as a swing's rhythm is set by the length of its rope, not by the air friction.
```

Notice: a bigger $L$ or a bigger $C$ gives a **lower** resonant frequency, like a longer rope gives a slower swing.

```example Resonant frequency of a series circuit
:::given $\given{R = 10\ \Omega,\ L = 0.1\ \text{H},\ C = 10\ \mu\text{F}}$
:::find $\find{\omega_0}$ and $\find{f_0}$
:::idea A coil likes slow changes, a capacitor fast ones. At one frequency their oppositions are equal and cancel: like a swing pushed in its own rhythm.
:::step Multiply $L$ and $C$: $0.1\times10\times10^{-6}$
$LC = 10^{-6}\ \text{s}^2$
:::step Square root
$\sqrt{LC} = 10^{-3}$ s
:::step $\omega_0 = 1/\sqrt{LC}$
$\omega_0 = 1/10^{-3} = 1000$ rad/s
:::step $f_0 = \omega_0/2\pi = 1000/6.283$
$f_0 = 159.2$ Hz
:::answer $\ans{\omega_0 = 1000\ \text{rad/s},\ f_0 \approx 159\ \text{Hz}}$. Sense check: at 1000 rad/s, $X_L = 1000\times0.1 = 100\ \Omega$ and $X_C = 1/(1000\times10^{-5}) = 100\ \Omega$, equal ✓. $R = 10\ \Omega$ played no part.
:::more **A child on a swing:** the swing itself decides the rhythm, not how hard the air brakes it.

**Wrong turns**
- R put into the formula: R changes only how high the peak is.
- 1/LC = 10⁶ given as ω₀: the root is missing.
- 1000 Hz: rad/s and Hz mixed up.
- 10 µF typed as 10 × 10⁻³: 5 Hz.

**Second way, by equal reactances:** ωL = 1/(ωC). Put in 1000: 100 Ω and 100 Ω ✓. This is also the quickest test of a finished answer.

**Change one thing**
- C four times: ω₀ half (root!).
- L and C both doubled: ω₀ half.
- R doubled: no change of ω₀; Q goes from 10 to 5.

**Quick form for the exam:** f₀ = 159/√(LC) with L in mH and C in mF, or f₀ = 5033/√(LC) with mH and µF: √(100 × 10) = 31.6, 5033/31.6 = 159 ✓.

**Where it is met:** a radio is tuned by turning C; a filter for the 5th harmonic is an L and a C chosen for 250 Hz.
:::remember **ω₀ = 1/√(LC).** R does not matter for it.
```

```example Choosing C for resonance at 50 Hz
:::given $\given{L = 0.1\ \text{H}}$, supply $\given{50\ \text{Hz}}$
:::find The capacitance $\find{C}$ that makes the circuit resonate at 50 Hz
:::idea The rhythm is given, 50 Hz, and the coil too. So choose the capacitor whose opposition just equals that of the coil.
:::step $\omega_0 = 2\pi\times50$
$314.16$ rad/s
:::step From $\omega_0^2 LC = 1$, rearrange
$C = \dfrac{1}{\omega_0^2\,L}$
:::step $\omega_0^2 = 314.16\times314.16$
$98\,696$
:::step $\omega_0^2 L = 98\,696\times0.1$
$9869.6$
:::step $C = 1/9869.6$
$1.013\times10^{-4}$ F
:::answer $\ans{C \approx 101\ \mu\text{F}}$. Sense check: $X_L = 314.16\times0.1 = 31.4\ \Omega$ and $X_C = 1/(314.16\times101.3\times10^{-6}) = 31.4\ \Omega$ ✓.
:::more **Tuning a guitar string:** the note is given, so you turn the peg until it fits.

**Wrong turns**
- ω = 50 put in: C = 4000 µF. Always 2πf first.
- C = 1/(ωL) = 31.8 mF: the square is forgotten.
- 101 mF: the power of ten in 10⁻⁴ read wrongly: 1.013 × 10⁻⁴ = 101 µF.

**Second way:** X_L = 31.4 Ω. The capacitor needs the same: C = 1/(314 × 31.4) = 101 µF ✓. Many find this easier, since each step has a meaning.

**A number worth keeping:** at 50 Hz, LC = 1/98,696 = 10.13 × 10⁻⁶. So L in henry times C in µF is always about 10.13. For 0.1 H: 101 µF; for 1 H: 10.1 µF. One line in the exam.

**Change one thing:** at 60 Hz C falls to 70 µF (÷ 1.44). At 100 Hz to 25 µF.

**Where it is met:** series compensation of long lines must stay far away from this value; otherwise the line resonates with the generator.
:::remember **C = 1/(ω²L).**
```

## What happens at resonance

Put $X_L = X_C$ into the results above, one at a time.

**1. Impedance is minimum and purely resistive.** $Z = R + j\cdot0 = R$. Away from resonance $|Z| = \sqrt{R^2 + X^2}$ is bigger than $R$, so $R$ is the smallest value $|Z|$ can ever take.

**2. Current is maximum.** With the supply voltage $V$ fixed, the current $I = V/|Z|$ is largest when $|Z|$ is smallest. We call this largest current $I_0$:
$$I_0 = \frac{V}{R}$$

**3. Current is in phase with voltage, so the power factor is 1.** $Z = R$ has zero angle, so $\phi = 0$ and $\cos\phi = 1$. The supply sees what looks like a plain resistor.

**4. $V_L$ and $V_C$ are equal and opposite.** $|V_L| = I_0X_L$ and $|V_C| = I_0X_C$, and $X_L = X_C$, so they are equal in size. One is 90° ahead of the current, the other 90° behind, so they are 180° apart and cancel. The whole supply voltage appears across $R$: $V_R = V$.

**5. Below $\omega_0$ capacitive, above $\omega_0$ inductive.** Below $\omega_0$, $X_C > X_L$ (the capacitor's curve is above the inductor's line in the figure). Above $\omega_0$, $X_L > X_C$.

The phasor diagrams show all of this at a glance. Since the current is common to all parts, we draw $I$ as the reference arrow.

![Phasor diagrams of the series circuit below, at and above resonance. At resonance V_L and V_C cancel, V equals V_R and is in phase with I](fig:ec7-series-phasors)

Look at the middle panel carefully. $V_L$ and $V_C$ are each **longer than the supply voltage $V$**. Is that possible? Yes. They cancel each other, so the supply never has to provide them. We look at this surprising fact next, but first let us see where the energy goes.

## Where does the energy go? The swing again

At resonance the supply sees only $R$. So the supply gives power only to the resistor. What, then, are $L$ and $C$ doing with those big voltages?

Let the current be $i = I_m\sin\omega_0 t$ ($I_m$ = peak current). The capacitor voltage lags the current by 90° and has peak $I_m X_C = I_m/(\omega_0C)$, so $v_C = -\dfrac{I_m}{\omega_0C}\cos\omega_0 t$.

- Energy in the inductor: $w_L = \tfrac12 L i^2 = \tfrac12 L I_m^2\sin^2\omega_0t$.
- Energy in the capacitor: $w_C = \tfrac12 C v_C^2 = \tfrac12 C\cdot\dfrac{I_m^2}{\omega_0^2C^2}\cos^2\omega_0t = \tfrac12\cdot\dfrac{I_m^2}{\omega_0^2C}\cos^2\omega_0t$.

At resonance $\omega_0^2 = 1/(LC)$, so $\dfrac{1}{\omega_0^2C} = L$. Then $w_C = \tfrac12 L I_m^2\cos^2\omega_0t$. Add the two, and use $\sin^2 + \cos^2 = 1$:

$$w_L + w_C = \tfrac12 L I_m^2\,(\sin^2\omega_0t + \cos^2\omega_0t) = \tfrac12 L I_m^2 \quad(\text{a constant})$$

![At resonance the energy in L and the energy in C rise and fall in turn, while their total stays flat](fig:ec7-energy-swap)

This is the swing exactly. At the bottom of a swing all the energy is **speed** (like the current at its peak: all the energy in $L$, the capacitor empty). At the top all the energy is **height** (like the capacitor fully charged: current zero, all the energy in $C$). The energy just changes form, back and forth, twice every cycle. **The total stays the same, so the supply does not have to feed it.** The supply only pays for what $R$ burns as heat, exactly as your pushes only make up for friction.

Away from resonance the two energies do not balance. The extra energy has to flow back and forth between the circuit and the supply every cycle, which shows up as a current out of phase with the voltage (reactive power).

## Voltage magnification and the quality factor Q

How big are $V_L$ and $V_C$ at resonance? Work it out:

$$|V_L| = I_0\,X_L = \frac{V}{R}\cdot\omega_0L = \frac{\omega_0L}{R}\,V$$

The ratio $\omega_0L/R$ tells us how many times bigger than the supply the coil's voltage is. It is so useful that it gets a name.

```definition
**Quality factor** $Q$ of a series resonant circuit: $Q = \dfrac{\omega_0L}{R}$ (a pure number, no unit). It compares the reactance of $L$ (or $C$) at resonance with the resistance. A small $R$ (little friction) gives a large $Q$. Example: $\omega_0L = 100\ \Omega$ and $R = 10\ \Omega$ give $Q = 10$.
```

So $|V_L| = QV$, and since $X_C = X_L$ at resonance, $|V_C| = QV$ too. This is called **voltage magnification**.

Now get $Q$ in two more forms that the exam likes.
- Since $\omega_0L = \dfrac{1}{\omega_0C}$ at resonance, $Q = \dfrac{1}{\omega_0CR}$.
- Put $\omega_0 = \dfrac{1}{\sqrt{LC}}$ into $\omega_0 L$: $\omega_0L = \dfrac{L}{\sqrt{LC}} = \dfrac{\sqrt L\sqrt L}{\sqrt L\sqrt C} = \sqrt{\dfrac{L}{C}}$. So $Q = \dfrac1R\sqrt{\dfrac LC}$.

**The energy meaning of Q.** A deeper definition, true for every resonant circuit, is
$$Q = 2\pi\times\frac{\text{energy stored}}{\text{energy lost in one cycle}}$$
Check it for our circuit. Stored energy $= \tfrac12LI_m^2$ (found above). Power lost in $R$ $= I_{rms}^2R = \tfrac12I_m^2R$; one cycle lasts $T = 2\pi/\omega_0$; so the energy lost per cycle $= \tfrac12I_m^2R\cdot\dfrac{2\pi}{\omega_0}$. Then
$$Q = 2\pi\cdot\frac{\tfrac12LI_m^2}{\tfrac12I_m^2R\cdot\frac{2\pi}{\omega_0}} = \frac{\omega_0L}{R}$$
This matches $Q = \omega_0L/R$ ✓. So a high $Q$ means a lot of energy swinging and very little lost per swing: a well-oiled swing.

```formula
$$Q = \frac{\omega_0L}{R} = \frac{1}{\omega_0CR} = \frac{1}{R}\sqrt{\frac{L}{C}}$$
**Voltage magnification** at series resonance: $|V_L| = |V_C| = Q\,V$.
$V_L$ and $V_C$ are each 90° out of phase with the supply (which is in phase with $I$), and 180° from each other.
```

```example Current and element voltages at resonance
:::given $\given{R = 10\ \Omega,\ L = 0.1\ \text{H},\ C = 10\ \mu\text{F}}$ (so $\omega_0 = 1000$ rad/s), supply $\given{V = 10\ \text{V}}$ at resonance
:::find $\find{I_0}$, $\find{V_L}$, $\find{V_C}$ and $\find{Q}$
:::idea At resonance only R holds the current back, so it is large. This large current makes large voltages on L and C, which hide each other.
:::step $I_0 = V/R = 10/10$
$1$ A
:::step $X_L = \omega_0L = 1000\times0.1$
$100\ \Omega$
:::step $V_L = I_0X_L = 1\times100$
$100$ V
:::step $X_C = 1/(\omega_0C) = 1/(1000\times10^{-5})$
$100\ \Omega$, so $V_C = 1\times100 = 100$ V
:::step $Q = \omega_0L/R = 100/10$
$10$
:::step Check with $Q = \frac1R\sqrt{L/C}$: $L/C = 0.1/10^{-5}$
$10^4$, $\sqrt{10^4} = 100$, $100/10 = 10$ ✓
:::answer $\ans{I_0 = 1\ \text{A},\ V_L = V_C = 100\ \text{V},\ Q = 10}$. A 10 V supply puts 100 V across the coil and 100 V across the capacitor, ten times the supply, and still $V_R = 1\times10 = 10$ V $= V$ ✓.
:::more **Two strong men pulling a rope against each other:** the rope hardly moves, but the pull in it is huge.

**Wrong turns**
- 10 V shared: V_L = 3.3 V. In ac the parts need not be smaller than the whole.
- V_L + V_C = 200 V: they are opposite, so the sum is 0.
- Z = 10 + 100 + 100 = 210 Ω.

**Second way:** V_L = Q · V = 10 × 10 = 100 V: once Q is known, one step.

**Energy view:** the coil stores ½ · 0.1 · (1.414)² = 0.1 J at most; per period the resistor takes 1² · 10 · 6.28 ms = 0.063 J. 2π · 0.1/0.063 = 10 = Q ✓. This is the meaning of Q: stored against lost.

**Change one thing:** R = 5 Ω: I = 2 A, both voltages 200 V. The better the circuit, the more dangerous.

**On 230 V:** the capacitor would see 2300 V. A meter reads across L and C together 0 V, and a hand on the middle point gets the 2300 V. Therefore the voltage rating is chosen with Q, not with the supply.
:::remember **V_L = V_C = Q·V.** Dangerous for the capacitor.
```

```example Away from resonance the current falls fast
:::given Same circuit, $\given{V = 10\ \text{V}}$, but now $\given{\omega = 500\ \text{rad/s}}$ (half of $\omega_0$)
:::find The current $\find{I}$ and the character of the circuit
:::idea Off the rhythm the two no longer cancel, and the rest is far larger than R. Below resonance the capacitor wins.
:::step $X_L = 500\times0.1$
$50\ \Omega$
:::step $X_C = 1/(500\times10^{-5}) = 1/0.005$
$200\ \Omega$
:::step $X = X_L - X_C = 50 - 200$
$-150\ \Omega$ (negative: capacitive)
:::step $|Z|^2 = 10^2 + 150^2 = 100 + 22\,500$
$22\,600$, so $|Z| = 150.3\ \Omega$
:::step $I = V/|Z| = 10/150.3$
$0.0665$ A
:::answer $\ans{I \approx 0.067\ \text{A, capacitive}}$, about one fifteenth of the 1 A at resonance. Halving the frequency cut the current by a factor of 15: that is how sharply a $Q = 10$ circuit picks its own rhythm.
:::more **Pushing a swing at the wrong moments:** much effort, little movement.

**Wrong turns**
- I = 0.5 A: "half the frequency, half the current".
- |Z| = 10 + 150 = 160 Ω: must be added at right angles.
- X_C = 50 Ω too: when f falls, X_C **grows**.

**Second way, by Q:** |Z|/R = √(1 + Q²(ω/ω₀ − ω₀/ω)²) = √(1 + 100 · 1.5²) = 15.03 ✓. This one formula gives every point of the curve.

**The mirror point:** at ω = 2000 (double) X = 200 − 50 = +150 Ω: the same current, but inductive. The curve is symmetrical in ratios (½ and 2), not in distances (500 and 1500).

**The angle:** tan⁻¹(150/10) = 86°, current leads.

**A lower Q:** with R = 100 Ω the current would fall only from 0.1 A to 0.055 A: a flat hill picks badly.

**In a radio:** this fall is what silences the neighbouring station.
:::remember **Below: capacitive. Above: inductive.**
```

```watchout
- "No part can have more voltage than the supply" is **false** in a resonant circuit. With $Q = 50$ on a 230 V supply, the capacitor would see 11.5 kV.
- In power systems, a series capacitor together with the line or transformer inductance can accidentally resonate, putting dangerous over-voltages across components even though the supply voltage is normal.
- $V_C$ at resonance is **not** in phase with the supply. Only $V_R$ is. $V_C$ is 90° behind the supply, $V_L$ 90° ahead.
```

## The resonance curve

Plot the current against frequency, keeping $V$ fixed. It is small at both ends (where $|Z|$ is large) and peaks at $I_0 = V/R$ at $\omega_0$.

![Series resonance curve: the current peaks at ω0 at V/R; ω1 and ω2 are where it falls to 0.707 of the peak, and the band between them is the bandwidth](fig:ec7-curve)

A neat way to write the curve shows that **$Q$ alone decides its shape**. Write the net reactance using $\omega_0$:

$$\omega L - \frac{1}{\omega C} = \omega_0L\cdot\frac{\omega}{\omega_0} - \frac{1}{\omega_0C}\cdot\frac{\omega_0}{\omega}$$

At resonance $\omega_0L = \dfrac{1}{\omega_0C} = QR$. So the reactance is $QR\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)$, and

```formula
$$Z = R\left[1 + jQ\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)\right], \qquad \frac{I}{I_0} = \frac{1}{\sqrt{1 + Q^2\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)^2}}$$
```

The phase angle of $Z$ follows the same bracket: $\phi = \tan^{-1}\left[Q\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)\right]$. It goes from $-90°$ (purely capacitive, far below $\omega_0$) through $0°$ at $\omega_0$ to $+90°$ (purely inductive, far above).

![Phase angle of Z against ω: −90° far below resonance, 0° at ω0, +90° far above, and exactly ±45° at the half-power frequencies](fig:ec7-phase)

## Half-power frequencies and bandwidth

How wide is the peak? We need a fair place to measure its width. The standard choice is where the **power** has fallen to half its peak value.

**Why half power means $I_0/\sqrt2$.** The power taken is $P = I^2R$. At the peak $P_0 = I_0^2R$. For $P = P_0/2$ we need $I^2 = I_0^2/2$, so $I = I_0/\sqrt2 = 0.707\,I_0$. In decibels, half power is $10\log_{10}(1/2) = -3$ dB, which is why these are also called the **3-dB points**.

**When is the current $I_0/\sqrt2$?** $I = V/|Z|$, so the current is $1/\sqrt2$ of $V/R$ when $|Z| = \sqrt2\,R$. Then
$$R^2 + X^2 = 2R^2 \ \Rightarrow\ X^2 = R^2 \ \Rightarrow\ X = \pm R$$
So at the half-power points **the net reactance equals the resistance**. That also tells us the phase angle there: $\tan\phi = X/R = \pm1$, so $\phi = \pm45°$ (as the figure above shows).

**Solve for the two frequencies.** Take the upper point $\omega_2$, where $X = +R$:
$$\omega L - \frac{1}{\omega C} = R$$
Multiply by $\omega/L$: $\ \omega^2 - \dfrac{R}{L}\omega - \dfrac{1}{LC} = 0$. Use the quadratic formula and keep the positive root:
$$\omega_2 = \frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}}$$
The lower point $\omega_1$ has $X = -R$; the same steps flip the sign of the $R/L$ term:
$$\omega_1 = -\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}}$$

Two beautiful results drop out.

**Subtract** (the square roots cancel): $\omega_2 - \omega_1 = \dfrac{R}{2L} + \dfrac{R}{2L} = \dfrac{R}{L}$. This width is the **bandwidth**.

**Multiply** (it has the form $(a + b)(a - b) = a^2 - b^2$ with $a$ the square root and $b = R/2L$):
$$\omega_1\omega_2 = \left(\frac{R}{2L}\right)^2 + \frac{1}{LC} - \left(\frac{R}{2L}\right)^2 = \frac{1}{LC} = \omega_0^2$$
So $\omega_0 = \sqrt{\omega_1\omega_2}$ **exactly**: the resonant frequency is the **geometric mean** of the two half-power frequencies. The curve is not symmetric on an ordinary frequency scale ($\omega_0$ sits a little nearer to $\omega_1$), but for a high $Q$ the difference is tiny and $\omega_0 \approx \dfrac{\omega_1 + \omega_2}{2}$.

**Link to Q.** Divide $\omega_0$ by the bandwidth: $\dfrac{\omega_0}{R/L} = \dfrac{\omega_0L}{R} = Q$. In hertz, divide everything by $2\pi$; the ratio does not change.

```definition
**Half-power frequencies** $\omega_1$ (lower) and $\omega_2$ (upper): where the current is $I_0/\sqrt2$ and the power is half its peak. There the net reactance equals $\pm R$ and the phase angle is $\pm45°$.
**Bandwidth** (BW): $\omega_2 - \omega_1$ in rad/s, or $f_2 - f_1$ in Hz.
```

```formula
$$BW = \omega_2 - \omega_1 = \frac{R}{L}\ \text{rad/s}, \qquad f_2 - f_1 = \frac{R}{2\pi L}\ \text{Hz}$$
$$Q = \frac{\omega_0}{BW} = \frac{f_0}{f_2 - f_1}$$
$$\omega_0 = \sqrt{\omega_1\omega_2}\ \ (\text{exact}), \qquad \omega_0 \approx \frac{\omega_1 + \omega_2}{2}\ \ (\text{high } Q)$$
$$\omega_{1,2} = \mp\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \omega_0^2}\ ;\ \text{for high } Q:\ \omega_{1,2} \approx \omega_0 \mp \frac{R}{2L}$$
```

```example Half-power frequencies and bandwidth
:::given $\given{R = 10\ \Omega,\ L = 0.1\ \text{H},\ C = 10\ \mu\text{F}}$ ($\omega_0 = 1000$ rad/s, $Q = 10$)
:::find $\find{\omega_1}$, $\find{\omega_2}$, the bandwidth in rad/s and Hz
:::idea The band is where the power is still at least half. The sharper the peak (large Q), the narrower the band.
:::step $R/2L = 10/0.2$
$50$ rad/s
:::step $(R/2L)^2 + \omega_0^2 = 2500 + 1\,000\,000$
$1\,002\,500$
:::step Square root
$\sqrt{1\,002\,500} \approx 1001.25$
:::step $\omega_1 = -50 + 1001.25$
$951.25$ rad/s
:::step $\omega_2 = +50 + 1001.25$
$1051.25$ rad/s
:::step $BW = \omega_2 - \omega_1 = 1051.25 - 951.25$
$100$ rad/s $= R/L$ ✓
:::step In Hz: $100/2\pi$
$15.9$ Hz
:::step Check the geometric mean: $\omega_1\omega_2 = (a - b)(a + b) = a^2 - b^2$
$1\,002\,500 - 2500 = 1\,000\,000 = \omega_0^2$ ✓
:::answer $\ans{\omega_1 = 951\ \text{rad/s},\ \omega_2 = 1051\ \text{rad/s},\ BW = 100\ \text{rad/s} = 15.9\ \text{Hz}}$. Also $Q = \omega_0/BW = 1000/100 = 10$, the same as $\omega_0L/R$ ✓. The arithmetic mean $(951.25 + 1051.25)/2 = 1001.25$ is within 0.13 % of $\omega_0$, because $Q$ is high.
:::more **The width of a mountain, measured where the power is half:** 70.7% of the current.

**Wrong turns**
- Measured at half of the **current**: wider: 173 rad/s.
- BW = 100 Hz: it is rad/s; divide by 2π.
- ω₁ = 950, ω₂ = 1050 exactly: good enough for Q = 10, but wrong for Q = 1.

**Second way:** at the edges |X| = R. At 951: X = 95.1 − 105.1 = −10 Ω ✓. So "half-power" simply means "reactance equals resistance", the angle there is 45°, the pf 0.707.

**For low Q (R = 100 Ω, Q = 1):** edges at 618 and 1618: far from symmetrical, but their product is still 10⁶ ✓.

**Change one thing:** only C changed: BW stays R/L, though ω₀ moves. GATE asks this in words.

**Energy view:** a circuit that loses little takes long to build up its swing and is choosy about the rhythm: long time and narrow band go together. The time constant of the swing is 2L/R = 20 ms.
:::remember **BW = ω₀/Q = R/L.**
```

```example Voltage across L from the bandwidth (GATE 1999)
:::given Series RLC, $\given{10\ \text{V}}$ supply of variable frequency, resonance at $\given{100\ \text{Hz}}$, 3-dB bandwidth $\given{5\ \text{Hz}}$
:::find Voltage across $L$ at resonance, $\find{V_L}$
:::idea A narrow band means a high Q, and Q says how many times the supply appears on the coil.
:::step $Q = f_0/BW = 100/5$
$20$
:::step $V_L = QV = 20\times10$
$200$ V
:::answer $\ans{V_L = 200\ \text{V}}$, twenty times the supply. Sense check: a narrow 5 Hz band out of 100 Hz means a sharp, high-Q circuit, so a large magnification is expected ✓.
:::more **From the slimness of the peak to its height.**

**Wrong turns**
- Q = 5/100.
- V_L = 200/√2: the 10 V is already rms and so is the answer.
- V_L = 10 V, "at resonance L and C cancel": they cancel each other, not themselves.

**Do we need L, R, C?** No. The question gives only the two things that make Q. Whoever starts looking for L loses two minutes.

**The edges:** about 97.5 and 102.5 Hz.

**Change one thing:** the same coil with R doubled: band 10 Hz, Q = 10, V_L = 100 V.

**If the question gave** V_L = 200 V and 10 V, f₀ = 100 Hz and asked the band: 100/20 = 5 Hz: the same line backwards.

**How are such data measured?** With a signal generator and a voltmeter over R: find the top, go down on both sides to 0.707, read two frequencies. This is the "Q-meter" of the measurements paper: its voltmeter over C is marked directly in Q.
:::remember **Q = f₀/BW, V_L = Q·V.**
```

## Selectivity: how sharply the circuit chooses

The formula $I/I_0 = 1/\sqrt{1 + Q^2(\omega/\omega_0 - \omega_0/\omega)^2}$ has only $Q$ in it. So two circuits with the same $Q$ have curves of the same shape, and a **higher $Q$ gives a narrower, sharper peak**.

![Three resonance curves with the same ω0: Q = 10 is narrow and sharp, Q = 1 is broad and flat](fig:ec7-selectivity)

**Selectivity** is the ability of a circuit to pass a narrow band of frequencies near $\omega_0$ and reject the rest. A radio tuner needs high selectivity: your station is wanted, the station 10 kHz away is not. Since $BW = \omega_0/Q$, a high-$Q$ circuit is a selective circuit.

```remember
- High $Q$ ⟺ small $R$ ⟺ narrow bandwidth ⟺ sharp peak ⟺ high selectivity ⟺ large voltage magnification.
- For a series circuit, $Q = \dfrac1R\sqrt{\dfrac LC}$: raise $Q$ by **lowering $R$**, or by raising the ratio $L/C$ (keeping $LC$, and so $\omega_0$, the same).
- A series resonant circuit is called an **acceptor circuit**: it accepts (lets through a large current at) its resonant frequency.
```

## Real L and C both have losses: combining their Q

A real coil has some winding resistance; a real capacitor has some loss too. Each part is then described by its own quality factor at the working frequency $\omega$:

- coil: $Q_L = \dfrac{\omega L}{R_L}$, where $R_L$ is the coil's own series resistance;
- capacitor: $Q_C = \dfrac{1}{\omega C R_C}$, where $R_C$ is the capacitor's loss shown as a series resistance.

Put them in series and resonate at $\omega_0$. Call the common reactance $X = \omega_0L = \dfrac{1}{\omega_0C}$. The total resistance is $R = R_L + R_C$ (losses simply add, like two leaks in a bucket). So

$$\frac{1}{Q} = \frac{R}{X} = \frac{R_L + R_C}{X} = \frac{R_L}{X} + \frac{R_C}{X} = \frac{1}{Q_L} + \frac{1}{Q_C}$$

```formula
$$\frac{1}{Q} = \frac{1}{Q_L} + \frac{1}{Q_C}$$
The overall $Q$ is always **smaller than the smaller** of the two (the same rule as resistors in parallel).
```

```example Inductor and capacitor with finite Q (GATE 2022)
:::given An inductor with $\given{Q_L = 60}$ in series with a capacitor with $\given{Q_C = 240}$
:::find The overall quality factor $\find{Q}$
:::idea Both parts have losses. Losses add, and 1/Q measures the loss.
:::step $\dfrac1Q = \dfrac1{60} + \dfrac1{240}$; common denominator 240
$\dfrac{4}{240} + \dfrac{1}{240}$
:::step Add
$\dfrac{5}{240}$
:::step Invert: $Q = 240/5$
$48$
:::answer $\ans{Q = 48}$. Sense check: 48 is below the smaller value 60 ✓. Adding the Q values (300) or averaging them (150) is the trap.
:::more **Two leaks in one bucket:** the water runs out faster than through either alone.

**Wrong turns**
- 300: added.
- 150: the mean.
- 60: "the coil decides": nearly, but not the answer.
- 120: root of the product.

**Second way:** as parallel resistors: 60 · 240/300 = 48 ✓: the product over the sum.

**Why do the losses add?** Same current I in both. Coil: R_L = X/60, capacitor: R_C = X/240, with the same X at resonance. Total R = X(1/60 + 1/240), so Q = X/R = 48 ✓.

**In numbers:** X = 240 Ω: 4 Ω + 1 Ω = 5 Ω: 240/5 = 48.

**What improves most?** A better coil: Q_L = 120 gives 80; a perfect capacitor gives only 60. Coils are nearly always the weak part: copper resistance and core losses.

**With a load on top:** a third term, the "loaded Q": 1/Q = 1/48 + 1/Q_load.

**In parallel circuits** the same rule holds.
:::remember **1/Q = 1/Q_L + 1/Q_C: less than the smaller.**
```

## Where exactly are $V_C$ and $V_L$ largest?

At resonance $V_C = V_L = QV$. But is that their highest value? Not quite. The current peaks at $\omega_0$, but $V_C = I\cdot\dfrac{1}{\omega C}$ also has a $\dfrac1\omega$ in it, which favours lower frequencies. So $V_C$ peaks **slightly below** $\omega_0$. By the same reasoning $V_L = I\cdot\omega L$ peaks **slightly above** $\omega_0$.

![V_R, V_L and V_C against frequency for Q = 2: V_C peaks just below ω0, V_L just above, and they cross at ω0 at the value QV](fig:ec7-element-voltages)

**Finding the peak of $V_C$.** $V_C = \dfrac{V}{\omega C\,|Z|}$, so $V_C$ is largest when $(\omega C|Z|)^2$ is smallest. Expand it:
$$(\omega C)^2\left[R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2\right] = \omega^2C^2R^2 + (\omega^2LC - 1)^2$$
Let $u = \omega^2$. We must minimise $f(u) = uC^2R^2 + (uLC - 1)^2$. Set the slope to zero:
$$f'(u) = C^2R^2 + 2LC(uLC - 1) = 0 \ \Rightarrow\ uLC = 1 - \frac{CR^2}{2L}$$
Now $\dfrac{CR^2}{L} = \dfrac{1}{Q^2}$ (because $Q^2 = \dfrac{L}{CR^2}$), and $LC = 1/\omega_0^2$. So $u = \omega_0^2\left(1 - \dfrac{1}{2Q^2}\right)$.

Put this back to get the peak value: with $a = \dfrac{1}{2Q^2}$, $uC^2R^2 = (1 - a)\cdot\dfrac{CR^2}{L} = (1 - a)\,2a$ and $(uLC - 1)^2 = a^2$, so $f = 2a - 2a^2 + a^2 = a(2 - a) = \dfrac{1}{Q^2}\left(1 - \dfrac{1}{4Q^2}\right)$, and $V_{C,\max} = V/\sqrt f$.

For $V_L$ the algebra is the mirror image (swap the roles of $\omega$ and $1/\omega$), giving the same peak value at $\omega_0/\sqrt{1 - 1/(2Q^2)}$.

```formula
$$\omega_C = \omega_0\sqrt{1 - \frac{1}{2Q^2}}\ (\text{just below } \omega_0), \qquad \omega_L = \frac{\omega_0}{\sqrt{1 - \dfrac{1}{2Q^2}}}\ (\text{just above } \omega_0)$$
$$V_{C,\max} = V_{L,\max} = \frac{QV}{\sqrt{1 - \dfrac{1}{4Q^2}}}\ \ (\text{slightly more than } QV)$$
Also $\omega_C\,\omega_L = \omega_0^2$. For high $Q$ (say above 5), $\omega_C \approx \omega_L \approx \omega_0$ and the peaks $\approx QV$.
```

```example Peak capacitor voltage in a low-Q circuit
:::given $\given{R = 50\ \Omega,\ L = 0.1\ \text{H},\ C = 10\ \mu\text{F},\ V = 10\ \text{V}}$
:::find The frequency of maximum $V_C$, and $\find{V_{C,\max}}$
:::idea The capacitor's own voltage peaks a little **before** resonance, since at lower frequency its opposition is larger. With small Q one can see it.
:::step $\omega_0 = 1/\sqrt{LC}$ (as before)
$1000$ rad/s
:::step $Q = \omega_0L/R = 100/50$
$2$
:::step $1 - \dfrac{1}{2Q^2} = 1 - \dfrac18$
$0.875$, and $\sqrt{0.875} = 0.9354$
:::step $\omega_C = 1000\times0.9354$
$935.4$ rad/s
:::step $1 - \dfrac{1}{4Q^2} = 1 - \dfrac{1}{16}$
$0.9375$, and $\sqrt{0.9375} = 0.9682$
:::step $V_{C,\max} = QV/0.9682 = 20/0.9682$
$20.66$ V
:::answer $\ans{\omega_C \approx 935\ \text{rad/s},\ V_{C,\max} \approx 20.7\ \text{V}}$, against $QV = 20$ V at $\omega_0$. Also $\omega_L = 1000/0.9354 = 1069$ rad/s. With $Q = 2$ the shift is visible; with $Q = 10$ it would be only about 0.25 %.
:::more **The echo is loudest slightly before the note itself:** two effects compete.

**Wrong turns**
- V_C max at ω₀: 20 V.
- ω_C above ω₀: that is the coil's voltage.
- 1/(2Q²) = 0.25: Q not squared.

**Why below?** V_C = I/(ωC). At ω₀ the current is at its flat top: a small step down costs almost no current, but 1/ω grows at once. So the product still rises a little. For the coil, V_L = IωL, the same thought goes upwards.

**Check:** ω_C · ω_L = 935.4 · 1069 = 10⁶ = ω₀² ✓.

**When does the peak vanish?** 1 − 1/(2Q²) = 0: Q = 0.707. Below this V_C falls right from dc: the flat "Butterworth" filter.

**The control system twin:** ζ = 1/(2Q) = 0.25: resonant peak at ω_n√(1 − 2ζ²) = 935 and height 1/(2ζ√(1 − ζ²)) = 2.066 ✓: the very same formulas in the frequency-response chapter. Learn them once.

**In practice** Q > 10: ignore the shift.
:::remember **V_C peaks below ω₀, V_L above.**
```

## How the exam asks it

```remember
- Resonance: $X_L = X_C$; $\omega_0 = \dfrac{1}{\sqrt{LC}}$, $f_0 = \dfrac{1}{2\pi\sqrt{LC}}$; $R$ does not affect $\omega_0$.
- At series resonance: $Z = R$ (**minimum**, purely resistive), $I_0 = V/R$ (**maximum**), current in phase with $V$, **pf = 1**.
- $V_L$ and $V_C$ are equal, 180° apart (they cancel), each 90° from the supply, each $= QV$ (can be far above $V$).
- Below $f_0$: capacitive. Above $f_0$: inductive.
- $Q = \dfrac{\omega_0L}{R} = \dfrac{1}{\omega_0CR} = \dfrac1R\sqrt{\dfrac LC} = \dfrac{f_0}{BW}$.
- $BW = \dfrac RL$ rad/s $= \dfrac{R}{2\pi L}$ Hz; at the half-power points $X = \pm R$, $\phi = \pm45°$, $I = 0.707I_0$.
- $\omega_0 = \sqrt{\omega_1\omega_2}$ exactly; $\approx (\omega_1 + \omega_2)/2$ for high $Q$.
- Lossy parts: $\dfrac1Q = \dfrac1{Q_L} + \dfrac1{Q_C}$.
- $V_C$ peaks just below $\omega_0$, $V_L$ just above; both $\approx QV$ for high $Q$.
- Series resonant circuit = **acceptor** circuit.
```

```watchout
- $\omega_0 = 1/\sqrt{LC}$, **not** $\sqrt{LC}$ (a favourite wrong option).
- Bandwidth $R/L$ is in **rad/s**; in Hz it is $R/(2\pi L)$. Do not mix kHz with Hz when taking $f_0/BW$.
- Series resonance: impedance **minimum**, current **maximum**. Parallel resonance (next lesson) is the opposite. Do not swap them.
```

**Typical GATE-style question:** A series RLC circuit has $R = 10\ \Omega$, $L = 0.1$ H, $C = 10\ \mu$F. Its quality factor is (A) 1 (B) 10 (C) 100 (D) 0.1. Answer: **(B)**, since $Q = \frac{1}{10}\sqrt{0.1/10^{-5}} = \frac{1}{10}\times100 = 10$.
