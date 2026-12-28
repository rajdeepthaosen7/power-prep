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
:::remember **C₁ = C₂R₄/R₃, tan δ = ωC₄R₄.** Radians × 57.3 = degrees.
```

## Wien's bridge

**The last job:** so far a good bridge was one that did not care about frequency. Wien built one that cares **very much**, and used it to **measure** frequency.

![Wien's bridge](fig:me2-wien)

One arm has $R_1$ and $C_1$ in series, the next has $R_2$ and $C_2$ in parallel. The series pair makes the current lead, and so does the parallel pair, but by amounts that change with frequency in opposite ways. At only **one** frequency are the two in step, and only there can the bridge balance.

```formula
$$\omega = \frac{1}{\sqrt{R_1R_2C_1C_2}}, \qquad\text{equal parts: } f = \frac{1}{2\pi RC}$$
```

Turn the knobs until it balances and read the frequency. If the frequency is already known, the same bridge gives a **capacitance**. Because it picks out one frequency, it is also used inside audio **oscillators** and harmonic distortion analysers.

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
