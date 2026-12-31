The names in this lesson look like a list to be learnt by heart: Maxwell, Hay, Anderson, Schering, Wien. They are not. They are one bridge, the Wheatstone bridge, changed a little each time because the last version could not do some job. Follow the jobs in order and the names will stay with you.

## The general AC bridge

Someone wants to measure a coil's inductance. A dc bridge sees only its resistance, because steady current makes no voltage in an inductance. So feed the bridge with **ac**, replace the galvanometer by an ac detector (headphones, a vibration galvanometer or an electronic one), and let the arms be impedances.

The balance rule is the same: opposite arms multiply to the same value. But an impedance has a **size and an angle**, so two things must match at once.

```formula
$$Z_1Z_4 = Z_2Z_3 \quad\Rightarrow\quad |Z_1||Z_4| = |Z_2||Z_3| \ \text{ and } \ \theta_1 + \theta_4 = \theta_2 + \theta_3$$
```

This has a practical meaning. Two conditions need **two adjustments**, turned one after the other until the sound in the headphones disappears. If they disturb each other, you go round and round. A good ac bridge has two adjustments that are **independent**, and a balance that does not depend on **frequency**.

The angle rule also tells you which bridges are possible. Say arms 2 and 3 are plain resistors, with angle zero. Then $\theta_1 + \theta_4 = 0$. If arm 1 is a coil (angle positive), arm 4 must be a **capacitor** (angle negative). That one line is the whole idea of Maxwell's bridge.

## Maxwell's inductance–capacitance bridge

**The job:** measure the inductance of an ordinary coil. **The first try** compared it with a standard inductor. But a standard inductor is big, costly, and picks up stray fields. A standard **capacitor** is small, cheap and nearly perfect. So Maxwell let a capacitor balance the coil.

![Maxwell's bridge](fig:me2-maxwell)

The unknown coil ($R_1$, $L_1$) faces the arm where $R_4$ and $C_4$ are in **parallel**. Let us get the formula instead of learning it. For a parallel arm it is easier to use $1/Z_4 = 1/R_4 + j\omega C_4$. Balance gives $Z_1 = Z_2Z_3 \times \dfrac{1}{Z_4}$:

$$R_1 + j\omega L_1 = R_2R_3\left(\frac{1}{R_4} + j\omega C_4\right)$$

Match the plain parts, then match the $j$ parts. In the second, $\omega$ cancels on both sides.

```formula
$$R_1 = \frac{R_2R_3}{R_4}, \qquad L_1 = R_2R_3C_4, \qquad Q = \frac{\omega L_1}{R_1} = \omega C_4R_4$$
The balance does **not** depend on frequency.
```

```example Maxwell bridge
:::given
$R_2 = 1000\ \Omega$, $R_3 = 500\ \Omega$, $C_4 = 0.5\ \mu$F, $R_4 = 1000\ \Omega$.
:::find
$L_1$ and $R_1$.
:::idea The capacitor stands **across** the coil in the bridge and wipes out its lag. The two balances do not disturb each other and need no frequency.
:::step $L_1 = 1000\times500\times0.5\times10^{-6}$
$0.25$ H
:::step $R_1 = \dfrac{1000\times500}{1000}$
$500\ \Omega$
:::answer
$L_1 = 0.25$ H, $R_1 = 500\ \Omega$.
:::more **Two knobs that do not disturb each other:** one for L, one for R: the dream of everyone at a bench.

**Wrong turns**
- $L_1 = \dfrac{R_2R_3}{C_4}$.
- Frequency searched: it cancels.
- Q used from the wrong pair: $Q = \dfrac{\omega L_1}{R_1} = \omega C_4R_4$: at 1 kHz: 3.14 ✓ both ways.

**Which bridge when?**

| bridge | for |
|---|---|
| Maxwell | medium Q: 1 to 10 |
| Hay | Q above 10 |
| Anderson | small L, exact |
| Owen | L over C |
| Schering | C and loss |
| Wien | frequency |

**Why not Maxwell at Q = 100?** $R_4 = \dfrac{Q}{\omega C_4}$ would be huge: 32 kΩ and more: not in the box. At Q < 1 the two balances begin to disturb each other ("sliding balance").

**One line to derive:** $Z_1 = \dfrac{Z_2Z_3}{Z_4} = R_2R_3\left(\dfrac{1}{R_4} + j\omega C_4\right)$ ✓: real and imaginary part give both formulas: no learning by heart.
:::remember **L₁ = R₂R₃C₄, R₁ = R₂R₃/R₄.**
```

## Hay's bridge: for high-Q coils

**Where Maxwell fails.** The quality factor $Q = \omega L/R$ tells how nearly pure a coil is. Look at $Q = \omega C_4R_4$. For a very good coil, $Q = 100$, the resistor $R_4$ must be huge, often more than a megohm. Such a variable resistor is costly and inaccurate. So Maxwell's bridge is good only for low and medium $Q$, about 1 to 10.

**Hay's change** is tiny: put $R_4$ in **series** with $C_4$ instead of parallel.

![Hay's bridge](fig:me2-hay)

Now the coil is nearly pure, so its opposite arm must be nearly a pure capacitor. In a series arm that means a **small** $R_4$. Here $Q = \dfrac{1}{\omega C_4R_4}$: high $Q$, small resistor, easy to make.

```formula
Hay: $Q = \dfrac{1}{\omega C_4R_4}$, and for $Q > 10$: $L_1 \approx R_2R_3C_4$. (Exact: divide by $1 + 1/Q^2$, so the balance depends a little on frequency.)
```

### Where Hay's formula comes from
<!-- exam: gate -->

Now $Z_4 = R_4 + \dfrac{1}{j\omega C_4}$, in series. Balance is $(R_1 + j\omega L_1)\left(R_4 + \dfrac{1}{j\omega C_4}\right) = R_2R_3$.

- Plain part: $R_1R_4 + \dfrac{L_1}{C_4} = R_2R_3$.
- $j$ part: $\omega L_1R_4 = \dfrac{R_1}{\omega C_4}$, so $Q = \dfrac{\omega L_1}{R_1} = \dfrac{1}{\omega C_4R_4}$.

From the second, $R_1R_4 = \omega^2L_1C_4R_4^2 = \dfrac{L_1}{C_4}\cdot\dfrac{1}{Q^2}$. Put it into the first:

$$L_1 = \frac{R_2R_3C_4}{1 + 1/Q^2}$$

For $Q = 10$ the bottom is $1.01$. So above $Q = 10$ we may forget it, and with it the frequency.

A coil with a high $Q$ is also a coil with a large **time constant** $L/R$. The exam uses both names.

**Anderson's bridge** is a Maxwell bridge with one more resistor. It needs only a **fixed** capacitor, and it gives a precise result over a wide range of $Q$, low values too. **Owen's bridge** is used for the incremental inductance of iron-cored coils. For **mutual inductance** between two coils, the bridge is **Heaviside–Campbell**.

## Schering bridge and tan δ

**The next job:** capacitors. If a capacitor is perfect, a very simple bridge of two resistors and a standard capacitor is enough: **De Sauty's bridge**. But real insulation is not perfect, and De Sauty's has no knob to balance the loss.

And the loss is exactly what a power engineer wants to know. Think of a transformer bushing or a cable. When its insulation is dry and healthy, it is almost a pure capacitor. When it gets damp or old, it starts to leak and heat up.

![Loss angle of a real capacitor](fig:me2-loss)

The current of a perfect capacitor leads the voltage by exactly 90°. In real insulation it leads by a little less. The missing angle is the **loss angle** $\delta$, and $\tan\delta$ is called the **dissipation factor**. Healthy insulation has $\tan\delta$ of about 0.001 to 0.01. A rising $\tan\delta$ warns you before the insulation fails.

The **Schering bridge** measures both, the capacitance and the loss.

![Schering bridge](fig:me2-schering)

The two capacitors have a very high impedance, so almost all the high voltage falls across the two **top** arms. The operator adjusts $C_4$ and $R_3$ at the bottom, near earth voltage, in safety. That is why it can test insulation at many kilovolts.

```formula
$$C_1 = C_2\,\frac{R_4}{R_3}, \qquad \tan\delta = \omega C_4R_4$$
```

### Where the two formulas come from
<!-- exam: gate -->

Draw the bad capacitor as a perfect $C_1$ in series with a small resistance $r_1$. Arm 2 is the perfect $C_2$, arm 3 is $R_3$, and arm 4 is $R_4$ parallel to $C_4$. Balance: $Z_1 = Z_2Z_3\times\dfrac{1}{Z_4}$.

$$r_1 + \frac{1}{j\omega C_1} = \frac{R_3}{j\omega C_2}\left(\frac{1}{R_4} + j\omega C_4\right) = \frac{R_3C_4}{C_2} + \frac{1}{j\omega}\cdot\frac{R_3}{C_2R_4}$$

Match the plain parts: $r_1 = R_3C_4/C_2$. Match the $1/j\omega$ parts: $C_1 = C_2R_4/R_3$. For a series $r_1$ and $C_1$ we know $\tan\delta = \omega C_1r_1$. Multiply the two results: $R_3$ and $C_2$ cancel, and $\tan\delta = \omega C_4R_4$. So the dial of $C_4$ can be marked directly in $\tan\delta$.

```example Schering bridge readings
At balance $C_2 = 100$ µF, $R_3 = 100$ Ω, $R_4 = 300$ Ω, $C_4 = 0.5$ µF and $f = 50$ Hz. Find $C_1$ and $\delta$.
:::given $\given{C_2 = 100}$ µF, $\given{R_3 = 100}$ Ω, $\given{R_4 = 300}$ Ω, $\given{C_4 = 0.5}$ µF, $\given{50}$ Hz
:::find $C_1$ and the loss angle
:::idea The Schering bridge weighs one capacitor against a good one. Its loss shows as a small angle.
:::step Capacitance.
$C_1 = 100 \times 300/100 = 300$ µF
:::step $\omega$ at 50 Hz.
$2\pi \times 50 \approx 314$
:::step $\tan\delta = \omega C_4R_4$.
$314 \times 0.5\times10^{-6} \times 300 = 0.0471$
:::step For a small angle, radians to degrees: multiply by 57.3.
$0.0471 \times 57.3 \approx 2.7°$
:::answer $\ans{300\ \mu\text{F},\ 2.7°}$
:::more **Weighing a leaking bucket against a tight one.**

**Wrong turns**
- $C_1 = 100\times\dfrac{100}{300} = 33$ µF.
- tan δ in degrees read as 0.047°.
- $\dfrac{1}{\omega C_4R_4}$ = 21: that is the angle of the current (87.3°).

**Series resistance of $C_1$:** $r_1 = \dfrac{R_3C_4}{C_2} = 0.5$ Ω: check: $\omega C_1r_1 = 314\times300\mu\times0.5 = 0.0471$ ✓.

**What does the number tell?** 0.047 is bad: good cable insulation has 0.0005 to 0.003. The insulation is old or wet.

**Why is it built for high voltage?** $C_1$ and $C_2$ take nearly all volts; $R_3$, $R_4$, $C_4$ stand near earth: the operator turns the knobs safely at 100 kV: exam sentence.

**Loss power:** $V^2\omega C\tan\delta$: from the cable chapter.

**On the instrument:** $R_4$ is fixed at $\dfrac{1000}{\pi} = 318.3$ Ω: then tan δ = $C_4$ in µF ÷ 10: read directly.
:::remember **C₁ = C₂R₄/R₃, tan δ = ωC₄R₄.** Radians × 57.3 = degrees.
```

## Wien's bridge

**The last job:** so far a good bridge was one that did not care about frequency. Wien built one that cares **very much**, and used it to **measure** frequency.

![Wien's bridge](fig:me2-wien)

One arm has $R_1$ and $C_1$ in series, the next has $R_2$ and $C_2$ in parallel. The series pair makes the current lead, and so does the parallel pair, but by amounts that change with frequency in opposite ways. At only **one** frequency are the two in step, and only there can the bridge balance.

```formula
$$\omega = \frac{1}{\sqrt{R_1R_2C_1C_2}}, \qquad\text{equal parts: } f = \frac{1}{2\pi RC}$$
```

### Where the frequency comes from
<!-- exam: gate -->

The series arm is $R_1 + \dfrac{1}{j\omega C_1}$, the parallel arm has $\dfrac{1}{Z_2} = \dfrac{1}{R_2} + j\omega C_2$. The other two arms are resistors $R_3$ and $R_4$, so $Z_1\times\dfrac{1}{Z_2}$ must be a plain number, $\dfrac{R_3}{R_4}$. Multiply out:

$$\left(R_1 + \frac{1}{j\omega C_1}\right)\left(\frac{1}{R_2} + j\omega C_2\right) = \underbrace{\frac{R_1}{R_2} + \frac{C_2}{C_1}}_{\text{plain}} + j\underbrace{\left(\omega C_2R_1 - \frac{1}{\omega C_1R_2}\right)}_{\text{must be zero}}$$

The $j$ part is zero only when $\omega^2 = \dfrac{1}{R_1R_2C_1C_2}$. The plain part gives the second condition: $\dfrac{R_3}{R_4} = \dfrac{R_1}{R_2} + \dfrac{C_2}{C_1}$. With equal parts it is $1 + 1 = 2$. (In the op-amp chapter the same 2 returns: a Wien oscillator needs a gain of $1 + 2 = 3$.)

Turn the knobs until it balances and read the frequency. If the frequency is already known, the same bridge gives a **capacitance**. Because it picks out one frequency, it is also used inside audio **oscillators** and harmonic distortion analysers.

## Any bridge by the general rule: the GATE problems
<!-- exam: gate -->

GATE often draws a bridge that has no name. Don't search for a name. Find which arms are **opposite** (they do not touch each other), and multiply.

```example Worked example 3: a bridge without a name (GATE 2008)
Arm AB is 500 Ω. BC is 0.398 µF in series with 300 Ω. AD is 15.91 mH in series with 300 Ω. DC is the unknown $Z$. The bridge balances at 2 kHz. Find $Z$.
:::given $\given{AB = 500},\ \given{BC = 300 - j/\omega C},\ \given{AD = 300 + j\omega L},\ \given{f = 2\ \text{kHz}}$
:::find $Z$
:::idea AB touches B and A. DC touches D and C. They have no corner in common, so they are opposite. BC and AD are the other pair.
:::step The two reactances.
$\omega L = 12566\times0.01591 = 200\ \Omega$ and $1/\omega C = 1/(12566\times0.398\times10^{-6}) = 200\ \Omega$
:::step Opposite arms.
$500\times Z = (300 - j200)(300 + j200)$
:::step The product of a number and its mirror image is a plain number.
$300^2 + 200^2 = 130000$
:::step Divide.
$Z = 130000/500$
:::answer $\ans{Z = 260\ \Omega}$, a pure resistance
:::more **Two mirror images meet and become plain:** one arm leads by 33.7°, the other lags by the same.

**Wrong turns**
- AB opposite to BC: they share B: neighbours.
- 300 × 300 / 500 = 180.
- (300 − j200)/(300 + j200): that is for other pairing.

**By angles:** opposite arms must have equal **sums of angles**: 0 + θ = −33.7 + 33.7 = 0 ✓: so Z is a resistor: this can be said before calculating. This angle rule rejects impossible bridges: a question type: "which of these can be balanced?" Two coils opposite each other and two pure resistors: never.

**Size:** 360.6²/500 = 260 ✓.

**At another frequency** (1 kHz: 100 and 400 Ω): (300 − j400)(300 + j100) = 130 000 − j90 000: Z = 260 − j180: so the balance here **does** depend on the frequency: only when $\omega^2LC = 1$ (resonance) the imaginary part vanishes ✓.
:::remember **$(a - jb)(a + jb) = a^2 + b^2$.** When you see it, half of the work is gone.
```

```example Worked example 4: resistors and capacitors (GATE 2014)
The left side has 35 kΩ on top and 105 kΩ below. The right side has $C_1$ on top and 0.1 µF below. The bridge is balanced. Find $C_1$.
:::given $\given{35\ \text{k}\Omega,\ 105\ \text{k}\Omega},\ \given{C_2 = 0.1\ \mu\text{F}}$
:::find $C_1$
:::idea Both sides must divide the voltage alike. Remember that a capacitor has **more** ohms when it is **smaller**.
:::step The top part is one third of the lower part.
$X_{C1}/X_{C2} = 35/105 = 1/3$
:::step One third of the ohms means three times the capacitance.
$C_1 = 3\times0.1$
:::answer $\ans{C_1 = 0.3\ \mu\text{F}}$
:::more **Two ladders with the same rung heights:** 25% and 75% on both sides.

**Wrong turns**
- 0.033 µF: ratio as for resistors.
- Frequency needed: no: it cancels.

**By the rule for opposite arms:** $35\times X_2 = 105\times X_1$ ✓.

**Alternatively by capacitor divider:** top voltage share = $\dfrac{C_2}{C_1 + C_2} = 0.25$: $C_1 = 3C_2$ ✓.

**De Sauty's bridge** is its name: the simplest for capacitors; only for loss-free ones (air). With loss: Schering or modified de Sauty.

**Question behind it:** "does the balance hold for dc?" With dc, the capacitors charge and the middle point is left to their leakage: no.

**Sensitivity** is highest when all four impedances are about equal: at 50 Hz: X₂ = 31.8 kΩ, X₁ = 10.6 kΩ: near to 35 and 105 ✓: so somebody thought about the values.

**Change one thing:** 35 kΩ → 105: $C_1 = 0.1$ µF: equal arms.
:::remember **For capacitors the ratio turns over.**
```

## Which bridge measures what

Now the list, with its reasons.

```remember
| Bridge | Measures | The one idea |
|---|---|---|
| **Maxwell** | inductance, **low and medium Q** | $R_4 \parallel C_4$ faces the coil |
| **Hay** | inductance, **high Q** (large time constant) | $R_4$ in series with $C_4$ |
| **Anderson** | inductance, precise, wide range | Maxwell with a fixed capacitor |
| **Owen** | incremental inductance | |
| **Heaviside–Campbell** (Campbell) | **mutual** inductance | |
| **De Sauty** | capacitance, perfect capacitor only | no loss knob |
| **Schering** | **capacitance and tan δ**; tests capacitors, cables, bushings | high voltage on the top arms |
| **Wien** | **frequency** (also capacitance) | balances at one frequency |
```

```watchout
- The arm beside a resistor tells you the use. $C \parallel R$ in one arm, resistors in the two arms next to it: the opposite arm is a **low-Q inductor** (GATE 2011).
- "Self-inductance having resistance" balances against another coil with resistance placed next to it (APDCL 2023): like faces like across the ratio arms.
- Wien: frequency, never inductance. Kelvin: resistance, never inductance.
```

## The Q-meter

A radio engineer wants the $Q$ of a coil in one step, without balancing. The **Q-meter** puts the coil in series with a variable capacitor and a small ac voltage $E$, and tunes it to **series resonance**. At resonance the capacitor's voltage is $Q$ times the applied voltage. So a voltmeter across the capacitor can be marked directly in $Q$.

If an unknown capacitor is added in parallel, you must turn the variable one **down** by the same amount to get resonance back. From 300 pF to 200 pF means the unknown is 100 pF.

```remember
**Q-meter**: works on **series resonance**; $V_C = QE$. Unknown parallel capacitor $= C_{before} - C_{after}$.
```

## How the exam asks it

- Balance needs size and angle: $Z_1Z_4 = Z_2Z_3$.
- Frequency: Wien. Capacitor testing, tan δ: Schering. Mutual inductance: Heaviside–Campbell.
- Medium Q: Maxwell. High Q: Hay.
- Maxwell: $L_1 = R_2R_3C_4$, $R_1 = R_2R_3/R_4$.

**Typical GATE-style question:** The Schering bridge is used to measure (A) inductance and Q (B) capacitance and dielectric loss (tan δ) (C) frequency (D) mutual inductance. Answer: (B)
