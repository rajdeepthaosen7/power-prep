## Why study an "ideal" transformer

A real transformer has small imperfections: its windings have resistance, a little flux leaks, the core needs some magnetising current and has core loss. These are all small (efficiency is about 98 %). So we first study a transformer **without** them. The ideal transformer gives the main rules (voltage, current and impedance ratios) that we use in every question; the imperfections are added in Chapter 3 (*Single-phase transformer*).

This is how physics usually works: first the frictionless slope, then the friction. The ideal results are not rough guesses; for a well-made power transformer they are correct to within one or two per cent.

```definition
An **ideal transformer** is an imaginary transformer with:

1. **zero winding resistance** (no copper loss, no resistive drop);
2. **no leakage flux** (all the flux links both windings; coupling $k = 1$);
3. a core of **infinite permeability** (zero reluctance, so **zero magnetising current**), with a **linear** magnetisation characteristic;
4. **no core loss** (no hysteresis or eddy current loss).

It therefore has 100 % efficiency and no voltage drop.
```

![The ideal transformer: its symbol, its ratios and the directions of the currents](fig:em1-ideal-symbol)

## Voltage ratio

Both windings link the same flux, so the EMF per turn is the same in both (topic *EMF equation*). With no resistance and no leakage, the terminal voltages equal the EMFs. Step by step:

$E_1 = 4.44 f N_1 \Phi_m, \qquad E_2 = 4.44 f N_2 \Phi_m$

$\dfrac{E_1}{E_2} = \dfrac{4.44 f N_1 \Phi_m}{4.44 f N_2 \Phi_m} = \dfrac{N_1}{N_2}$

No resistance means no drop between EMF and terminal, so $V_1 = E_1$ and $V_2 = E_2$. (This holds at every instant, not just for rms values, because $e = N\,d\phi/dt$ with the same $d\phi/dt$ in both windings.)

```formula
$$\fx{\dfrac{V_1}{V_2} = \dfrac{E_1}{E_2} = \dfrac{N_1}{N_2} = a}$$

- $a = N_1/N_2$ is the **turns ratio**. $a > 1$: step-down; $a < 1$: step-up.
```

```watchout
Books use two different ratios. Some define the **transformation ratio** $K = \dfrac{N_2}{N_1} = \dfrac{V_2}{V_1}$ (secondary over primary), others the turns ratio $a = \dfrac{N_1}{N_2}$ (primary over secondary). Always read which one a question uses. A ratio written "1 : 100" usually means $N_1 : N_2$.
```

## Current ratio: the ampere-turn balance

In an ideal core the reluctance is zero, so the net MMF on the core must be zero (otherwise an infinite flux would appear). When the secondary carries a current $I_2$, its ampere-turns $N_2 I_2$ try to change the core flux; the primary at once draws a current $I_1$ whose ampere-turns cancel them:

![The chain of cause and effect when a load is connected](fig:em1-amp-turn-chain)

Follow the chain in the picture, because it explains how a transformer "knows" how much power to take from the supply:

1. The supply fixes the flux: $\Phi_m = V_1/(4.44 f N_1)$ (topic *EMF equation*).
2. A load is connected, and the secondary current $I_2$ flows. By Lenz's law its ampere-turns $N_2 I_2$ oppose the flux and try to reduce it.
3. If the flux fell, $E_1$ would fall below $V_1$, and the difference would drive extra current into the primary.
4. That extra primary current flows the way that restores the flux; it settles when its ampere-turns exactly cancel $N_2 I_2$.

In a real transformer a small net MMF is needed to keep the flux going (the magnetising current, Chapter 3). In the ideal one the core needs **no** MMF, so the cancellation is exact. With MMF $= N_1 I_1 - N_2 I_2 = \Phi \times S$ and $S = 0$:

```formula
$$\fx{N_1 I_1 = N_2 I_2} \qquad \Rightarrow \qquad \dfrac{I_1}{I_2} = \dfrac{N_2}{N_1} = \dfrac{1}{a}$$

The current ratio is the **inverse** of the voltage ratio. The high-voltage winding carries the smaller current.
```

Multiply the two ratios: $V_1 I_1 = V_2 I_2$. **Volt-amperes in = volt-amperes out.** The ideal transformer passes the power through unchanged, at the **same power factor** (it adds no resistance and no reactance of its own).

This is why the HV winding is wound with many turns of **thin** wire and the LV winding with few turns of **thick** wire: the LV side carries the larger current.

```example Worked example 1: voltages, currents and power
An ideal transformer has $\given{200}$ primary turns and $\given{800}$ secondary turns. The primary is connected to $\given{230\ \text{V}}$, 50 Hz. The secondary feeds a load that draws $\given{2\ \text{A}}$ at a power factor of $\given{0.8}$ lagging. Find the secondary voltage, the primary current and the power to the load.
:::given $N_1 = 200$, $N_2 = 800$, $V_1 = 230\ \text{V}$, $I_2 = 2\ \text{A}$, pf $= 0.8$ lagging
:::find $V_2$, $I_1$ and the power $P$
:::idea Four times the turns: four times the voltage, a quarter of the current. The power does not change.
:::step Secondary voltage. $\fx{V_2 = V_1 \times N_2 / N_1}$
$N_2 \div N_1 = 800 \div 200 = 4$
$V_2 = 230 \times 4 = 920\ \text{V}$
:::step Primary current. $\fx{I_1 = I_2 \times N_2 / N_1}$
$I_1 = 2 \times 4 = 8\ \text{A}$
:::step Power to the load. $\fx{P = V_2 I_2 \cos\phi}$
$V_2 I_2 = 920 \times 2 = 1840\ \text{VA}$
$P = 1840 \times 0.8 = 1472\ \text{W}$
:::answer $\ans{V_2 = 920\ \text{V},\ I_1 = 8\ \text{A},\ P = 1472\ \text{W}}$
**Sense check:** $V_1 I_1 = 230 \times 8 = 1840$ VA $= V_2 I_2$ ✓. Step-up in voltage, step-down in current.
:::more **A gear box:** more speed, less torque, the same power. Here: more voltage, less current.

**Wrong turns**
- $I_1 = 2/4 = 0.5$ A: both down? Then power would be lost. Check always with VA: must be the same on both sides.
- Power factor different on the two sides: the ideal transformer does not change the angle.

**Ampere-turns:** $200\times8 = 1600$, $800\times2 = 1600$ ✓: the two windings hold each other in balance; the net push is zero (ideal core).

**What does the source see?** $Z = 230/8 = 28.75\ \Omega$; the load is $920/2 = 460$: ÷ 16 ✓.

**Real transformer:** a small no-load current is added, and the voltage at the load falls by a few per cent.
:::remember **V with turns, I against turns.**
```

### Load impedance from the rating

A transformer rated $S$ volt-amperes at secondary voltage $V_2$ is "fully loaded" when it delivers rated current $I_2 = S/V_2$. The load impedance that draws exactly this current is $Z = V_2 / I_2 = V_2^2 / S$ (whatever the power factor).

Step by step: $Z = \dfrac{V_2}{I_2} = \dfrac{V_2}{S/V_2} = \dfrac{V_2^2}{S}$.

```example Rated-load impedance
A $\given{25\ \text{kVA}}$, $\given{2400/240\ \text{V}}$ transformer is fully loaded on its 240 V side. Find the load impedance and the rated currents on both sides.
:::given $S = 25\ \text{kVA} = 25\,000\ \text{VA}$, $V_1 = 2400\ \text{V}$, $V_2 = 240\ \text{V}$
:::find load impedance $Z$, rated $I_1$ and $I_2$
:::idea The rated load is the one that just draws the rated current. So voltage squared over VA.
:::step Square the secondary voltage.
$240^2 = 57\,600$
:::step $\fx{Z = V_2^2 \div S}$
$Z = 57\,600 \div 25\,000 = 2.304\ \Omega$
:::step Rated secondary current. $\fx{I_2 = S \div V_2}$
$I_2 = 25\,000 \div 240 = 104.2\ \text{A}$
:::step Rated primary current.
$I_1 = 25\,000 \div 2400 = 10.42\ \text{A}$
:::answer $\ans{Z = 2.304\ \Omega;\ I_2 \approx 104\ \text{A};\ I_1 \approx 10.4\ \text{A}}$
**Sense check:** $240 \div 2.304 = 104.2$ A, the rated current. ✓
:::more **This number has a name:** $\dfrac{V^2}{S}$ is the **base impedance** of per unit: 2.304 Ω on the low side, 230.4 Ω on the high side (× 100 ✓). Once you know it, you can say "0.04 per unit" instead of 0.092 Ω or 9.2 Ω: the same on both sides.

**Wrong turns**
- 2400 V used with the secondary current.
- kVA not changed: Z = 2304.

**What if the load has only 1.15 Ω?** Twice the current: overloaded.

**Fuses:** for this transformer about 16 A on the high side, 125 A on the low side: this is how the numbers are used in practice.

**Does the power factor matter?** Not for Z's size and the current: the kVA sets the heat; the kW may be less.
:::remember **Z = V²/S. I = S/V on each side.**
```

## The phasor diagram of the ideal transformer

A **phasor** is an arrow that stands for a sine wave. Its length is the rms value of the wave and its angle shows how far the wave is ahead of (anticlockwise) or behind (clockwise) a chosen reference wave. A diagram of phasors shows at a glance how big each quantity is and how they are timed against each other.

![Phasor diagram of an ideal step-down transformer (a = 2) with a lagging load](fig:em1-ideal-phasor)

Build it in four steps:

1. **Flux Φ** is common to both windings, so draw it first, along the reference (horizontal) line.
2. **Voltages.** $v = N\,d\phi/dt$, so each voltage is 90° **ahead** of the flux (topic *Induced EMF*). Draw $V_1$ straight up. $V_2$ is in the same direction, $1/a$ as long (half as long for $a = 2$).
3. **Secondary current.** The load decides it: for a lagging power factor $\cos\phi$, draw $I_2$ at an angle $\phi$ behind $V_2$.
4. **Primary current.** From $N_1 I_1 = N_2 I_2$, $I_1$ is $I_2/a$, in the same direction (with the dot convention below).

```remember
In the ideal transformer: $V_1$ and $V_2$ are in phase; $I_1$ and $I_2$ are in phase; both voltages lead the flux by 90°. The angle between $V_1$ and $I_1$ equals the angle between $V_2$ and $I_2$, so **the supply sees exactly the load's power factor**.
```

## Referring an impedance to the other side

An impedance $Z_2$ connected across the secondary: what does it "look like" from the primary?

1. $V_2 = I_2 Z_2$ (Ohm's law on the secondary side).
2. $V_1 = a V_2$ and $I_1 = I_2 / a$.
3. Impedance seen at the primary: $Z_1' = \dfrac{V_1}{I_1} = \dfrac{a V_2}{I_2 / a} = a^2 \dfrac{V_2}{I_2} = a^2 Z_2$.

![Referring the load to the primary: the transformer and Z2 together behave like a²Z2](fig:em1-referral)

Why the **square**? The transformer raises the voltage by $a$ **and** lowers the current by $a$ (seen from the primary side, the other way round). Impedance is voltage ÷ current, so both changes push it the same way, and the effect is $a \times a$.

```formula
$$\fx{Z' = a^2 Z = \left(\dfrac{N_1}{N_2}\right)^2 Z} \qquad \text{(secondary impedance seen from the primary)}$$

- Going from the secondary to the primary side: **multiply** by $a^2$. Going the other way: **divide** by $a^2$.
- A resistor $R$ looks like $a^2 R$; an inductor $L$ like $a^2 L$; a **capacitor $C$ looks like $C / a^2$** (because a capacitor's impedance is $1/(\omega C)$).
- Sources move the other way: a voltage source moves across with the **voltage ratio** (×1/a going to the secondary side), a current source with the current ratio.
```

```example Referring an R-L load
An ideal $\given{2000/250\ \text{V}}$ transformer feeds a load of $\given{3\ \Omega}$ resistance in series with $\given{4\ \Omega}$ reactance on its 250 V side. Find the load as seen from the 2000 V side, and the primary current.
:::given $V_1 = 2000\ \text{V}$, $V_2 = 250\ \text{V}$; load $R = 3\ \Omega$, $X = 4\ \Omega$ on the secondary
:::find the referred $R'$, $X'$ and $I_1$
:::idea Seen from the high side the load looks larger, by the ratio squared. R and X alike.
:::step Turns ratio. $\fx{a = V_1 \div V_2}$
$a = 2000 \div 250 = 8$
$a^2 = 64$
:::step Refer each part. $\fx{Z' = a^2 Z}$
$R' = 64 \times 3 = 192\ \Omega$
$X' = 64 \times 4 = 256\ \Omega$
:::step Size of the referred impedance.
$Z' = \sqrt{192^2 + 256^2} = \sqrt{36\,864 + 65\,536} = \sqrt{102\,400} = 320\ \Omega$
:::step Primary current.
$I_1 = 2000 \div 320 = 6.25\ \text{A}$
:::answer $\ans{R' = 192\ \Omega,\ X' = 256\ \Omega,\ I_1 = 6.25\ \text{A}}$
**Sense check (other side):** $Z_2 = 5\ \Omega$, so $I_2 = 250 \div 5 = 50$ A, and $I_1 = 50 \div 8 = 6.25$ A. ✓ The power factor is $3/5 = 0.6$ on both sides.
:::more **Carry the load over the bridge:** crossing from low to high voltage it grows by $a^2$. Which way does it grow? The high side has little current, so it must look like a **large** impedance. Never learn "multiply" or "divide": think of this.

**Wrong turns**
- × 8 instead of 64.
- Only R referred, not X.
- ÷ 64: 0.078 Ω: then 25 600 A would flow.

**Power check:** $6.25^2\times192 = 7500$ W; secondary: $50^2\times3 = 7500$ ✓.

**What may be carried over:** series impedance × $a^2$, voltage × a, current ÷ a, admittance ÷ $a^2$. The power stays as it is.
:::remember **Z′ = a²Z.** 3-4-5 again.
```

```example Referring a capacitor
A capacitor of $\given{40\ \mu\text{F}}$ is connected across the secondary of an ideal transformer with $N_1 : N_2 = \given{1 : 5}$. What capacitance does the primary supply see?
:::given $C = 40\ \mu\text{F}$ on the secondary; $a = N_1/N_2 = 1/5$
:::find the capacitance seen from the primary
:::idea A capacitor's impedance is 1/ωC. If the impedance shrinks 25 times, C must grow 25 times.
:::step Impedance is multiplied by $a^2$.
$a^2 = (1/5)^2 = 1/25$
:::step A capacitor's impedance is $1/(\omega C)$; multiplying it by $1/25$ is the same as multiplying C by 25. $\fx{C' = C \div a^2}$
$C' = 40 \div (1/25) = 40 \times 25 = 1000\ \mu\text{F}$
:::answer $\ans{C' = 1000\ \mu\text{F}}$
**Sense check:** seen from the low-voltage side, the load looks like a smaller impedance, and a smaller capacitive impedance means a **bigger** capacitor. ✓
:::more **Read the letters carefully:** C stands **below** the line in $\dfrac{1}{\omega C}$: so all is turned round for C. R and L: × $a^2$. C: ÷ $a^2$.

**Wrong turns**
- $40/25 = 1.6\ \mu$F.
- × 5 only.

**By energy:** the capacitor at five times the voltage holds $\frac12\times40\times25V^2 = \frac12\times1000V^2$ ✓: seen from the low side it must be 1000 µF to hold the same.

**What is it good for?** For power factor capacitors: at low voltage one needs many µF, at high voltage few: 25 times fewer at 5 times the voltage. So for 11 kV one buys small capacitors with thick insulation. The kVAr is the same.
:::remember **Capacitor: C goes the other way.**
```

```example Worked example 2: impedance matching
An amplifier has an internal resistance of $\given{800\ \Omega}$. It must drive an $\given{8\ \Omega}$ loudspeaker. Find the turns ratio of the matching transformer for maximum power transfer.
:::given $R_s = 800\ \Omega$, $R_L = 8\ \Omega$
:::find turns ratio $a = N_1/N_2$
:::idea The amplifier wants to see 800 Ω. The transformer works like a lens that makes 8 look like 800.
:::step For maximum power, the speaker seen from the amplifier must equal the amplifier's resistance.
$a^2 \times 8 = 800$
:::step Solve for $a^2$.
$a^2 = 800 \div 8 = 100$
:::step Take the square root.
$a = \sqrt{100} = 10$
:::answer $\ans{N_1 : N_2 = 10 : 1}$
:::more **Why does it matter?** Directly: $\left(\dfrac{V}{808}\right)^2\times8$: about 1% of the voltage reaches the speaker. With the transformer: half of the voltage goes to the "800 Ω": the most that is possible: 25 times more power.

**Wrong turns**
- a = 100: the root forgotten.
- 1 : 10: which side has more turns? The one with the larger resistance.

**No magic:** the transformer makes no power. It only lets the source work under the best condition.

**Efficiency:** 50%, since half stays in the source. For sound or radio signals that is fine; for power supply not.

**Today** amplifiers with transistors have a tiny inner resistance, so no transformer is needed; but in antennas and radio circuits this trick lives on.
:::remember **a = √(R_s/R_L).**
```

```example Worked example 3: Thevenin equivalent through an ideal transformer
A $\given{10\ \text{V}}$ source with a series resistance of $\given{5\ \Omega}$ feeds the primary of an ideal $\given{1 : 3}$ transformer. Find the Thevenin equivalent seen at the secondary terminals.
:::given $V_s = 10\ \text{V}$, $R_s = 5\ \Omega$, $N_1 : N_2 = 1 : 3$ (so $a = 1/3$)
:::find $V_{th}$ and $R_{th}$ at the secondary
:::idea Look from the secondary: the voltage is raised three times, the resistance nine times.
:::step Open-circuit voltage: no current, so no drop in $R_s$; the full 10 V is on the primary.
$V_1 = 10\ \text{V}$
$V_{th} = V_1 \times N_2 / N_1 = 10 \times 3 = 30\ \text{V}$
:::step Resistance seen from the secondary: move $R_s$ across, multiplying by $(N_2/N_1)^2$.
$(N_2/N_1)^2 = 3^2 = 9$
$R_{th} = 5 \times 9 = 45\ \Omega$
:::answer $\ans{V_{th} = 30\ \text{V},\ R_{th} = 45\ \Omega}$
**Sense check:** short-circuit current at the secondary $= 30 \div 45 = 0.667$ A. On the primary that is $0.667 \times 3 = 2$ A, which is exactly $10\ \text{V} \div 5\ \Omega$ with the primary shorted. ✓
:::more **The bridge crossed from the other side:** now the **source** is carried over to the secondary: voltage × 3, resistance × 9, current ÷ 3.

**Wrong turns**
- $R_{th} = 5/9$: in the direction to higher voltage impedances grow.
- $R_{th} = 15$: × 3.

**Best load at the secondary:** 45 Ω; power $\dfrac{30^2}{4\times45} = 5$ W. On the primary: $\dfrac{10^2}{4\times5} = 5$ W ✓: the transformer neither adds nor takes.

**With a load of 90 Ω:** $V = 30\times\dfrac{90}{135} = 20$ V.

**Where you meet it:** GATE likes circuits with an ideal transformer in the middle. The first move is always: carry one side over, then the transformer has disappeared.
:::remember **V × n, R × n².**
```

## Polarity and the dot convention

Each winding has two ends. At any instant, one end of each winding is positive with respect to its other end. The ends that are positive **at the same instant** are marked with a **dot**.

Which ends these are depends on **which way round each coil is wound** on the core, something you cannot see from a circuit diagram. The dot puts that hidden information on the diagram.

![Dots: a current into a dot sends flux the same way round the core in either winding](fig:em1-dots)

Why does current entering one dot **leave** the other? Current into a dotted end makes flux one way round the core in either winding (that is what the dots mean). The secondary current must **oppose** the flux change (Lenz), so inside the secondary it flows the opposite way to "into the dot": it comes **out** of the dotted end.

```remember
- **Voltages:** the dotted ends of both windings have the same polarity at every instant. If $V_1$ is "+ at the dot", then $V_2$ is also "+ at the dot".
- **Currents (ideal transformer):** if current **enters** the dotted end of the primary, it **leaves** the dotted end of the secondary (so the two ampere-turns cancel).
- In a loop equation for coupled coils: if both currents enter (or both leave) the dotted ends, the mutual terms have the **same sign** as the self terms; if one enters and the other leaves, they have the **opposite** sign.
- In a transformer the induced EMF $E_1$ in the primary is a "back EMF": it opposes the applied voltage $V_1$ round the primary loop, and in an ideal transformer it is equal to it in size. The secondary EMF $E_2$ drives the load current, so $V_2 = E_2$.
```

```example Two windings joined in series
A transformer has a $\given{230\ \text{V}}$ primary and a $\given{110\ \text{V}}$ secondary. The secondary's undotted end is joined to the primary's dotted end, and a voltmeter is put across the two free ends. What does it read? What if the secondary's dotted end is joined to the primary's dotted end instead?
:::given $V_1 = 230\ \text{V}$, $V_2 = 110\ \text{V}$ (in phase, + at the dots)
:::find the voltmeter reading for the two connections
:::idea The dots go plus together. Undotted to dotted: they stand on top of each other. Dot to dot: one works against the other.
:::step First connection: undotted end of the secondary to the dotted (+) end of the primary. Going from the primary's undotted end: up 230 V to its dot, then on through the secondary from its undotted end to its dot, up another 110 V.
$230 + 110 = 340\ \text{V}$ (additive)
:::step Second connection: dot joined to dot. Going from the primary's undotted end up 230 V to the dot, then through the secondary from its dot down to its undotted end, down 110 V.
$230 - 110 = 120\ \text{V}$ (subtractive)
:::answer $\ans{340\ \text{V (additive)};\ 120\ \text{V (subtractive)}}$
**Sense check:** this is the polarity test done on real transformers: a reading of $V_1 + V_2$ or $V_1 - V_2$ tells you which ends match. ✓
:::more **Like two batteries:** nose to tail: they add. Nose to nose: they fight. The dots are the noses.

**Wrong turns**
- $\sqrt{230^2 + 110^2} = 255$: this would be for a shift of 90°: here both are in phase.
- Trying on full voltage: 340 V may be more than the voltmeter bears: in the laboratory one tests with **low** voltage.

**An old friend:** this connection **is** an autotransformer: 340 V output from a 230 V winding with 110 V on top. Its power is much larger than that of the two-winding transformer: for 1 kVA: $\dfrac{340}{110}\times1 = 3.1$ kVA.

**In a three-phase bank** one coil joined the wrong way gives in an open delta twice the voltage instead of zero: test before closing!
:::remember **Polarity test: additive or subtractive.**
```

## Summary of this topic

- Ideal: no resistance, no leakage, infinite permeability (no magnetising current), no core loss, linear.
- $V_1/V_2 = N_1/N_2 = a$ (same volts per turn); $I_1/I_2 = N_2/N_1$ (ampere-turn balance, zero-reluctance core); $V_1 I_1 = V_2 I_2$; the power factor passes through unchanged.
- Phasors: $V_1$, $V_2$ in phase, 90° ahead of Φ; $I_1$, $I_2$ in phase.
- Rated-load impedance $= V^2/S$ on that side.
- Impedance seen from the primary $= a^2 Z_2$ (L × $a^2$, C ÷ $a^2$). Matching: $a = \sqrt{R_s/R_L}$.
- Thevenin through a transformer: voltage × turns ratio, impedance × (turns ratio)².
- Dots: same polarity at the same instant; current in at one dot, out at the other.

## How the exam asks it

```remember
Impedance moves across a transformer by the **square** of the turns ratio. Matching ratio $a = \sqrt{R_s/R_L}$.
```

```watchout
- A capacitor moves the **opposite** way to R and L: $C' = C/a^2$.
- Check whether the question's ratio is $N_1/N_2$ or $N_2/N_1$ before squaring.
```

**Typical GATE-style question:** *"An 8 Ω loudspeaker is to be matched to an 800 Ω amplifier. The turns ratio is…"* $\sqrt{100} =$ **10 : 1**.
