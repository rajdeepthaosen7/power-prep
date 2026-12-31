## From coupled coils to a transformer

A **transformer** is just two coupled coils wound on one iron core. The coil connected to the supply is the **primary** (coil 1, $N_1$ turns). The coil connected to the load is the **secondary** (coil 2, $N_2$ turns). In lesson 1 we handled coupled coils with $L_1$, $L_2$ and $M$. That always works, but it is slow.

A good iron-cored transformer is so close to "perfect" that we can make three bold assumptions. They turn the messy coupled-coil equations into two one-line rules. The result is the **ideal transformer**. It changes the voltage up and the current down by the same ratio, so the power stays the same, and it makes a load look bigger or smaller by the square of the turns ratio.

At the end of this lesson we come back to the "not perfect" case, the **linear transformer**, and see how the ideal rules grow out of it.

## The three ideal conditions

```definition
An **ideal transformer** has:
1. **Perfect coupling**, $k = 1$: every line of flux passes through every turn of both coils. No leakage flux.
2. **No losses**: the windings have zero resistance, and the core has no hysteresis or eddy-current loss.
3. **Infinite inductances** ($L_1, L_2 \to \infty$): the core is so easy to magnetise that it needs almost no current to set up its flux. (Their ratio stays fixed: $L_2/L_1 = (N_2/N_1)^2$.)
```

Each condition gives one result:
- Condition 1 gives the **voltage ratio** (the same flux in every turn).
- Condition 2 gives **power in = power out**.
- Condition 3 gives the **current ratio** exactly (no current is "wasted" on magnetising the core).

![A transformer: primary with N1 turns, secondary with N2 turns, and the same flux in every turn of both](fig:ec9-ideal-core)

## The voltage ratio, from Faraday's law

With perfect coupling, one single flux $\phi$ goes round the core and passes through **every** turn of both coils. By Faraday's law, each turn gets a voltage $d\phi/dt$, and the turns of a coil are in series, so their voltages add:

$$v_1 = N_1\frac{d\phi}{dt}, \qquad v_2 = N_2\frac{d\phi}{dt}$$

Divide the second by the first. The $d\phi/dt$ cancels:

$$\frac{v_2}{v_1} = \frac{N_2}{N_1}$$

This holds at every instant, for any waveform (as long as it changes; see the watchout at the end). Another way to say it: **every turn gets the same voltage**, the "volts per turn" $v_1/N_1 = v_2/N_2$. A coil with more turns simply adds up more of them, like a stack of identical batteries in series.

```definition
**Turns ratio** $n = \dfrac{N_2}{N_1}$, written on the diagram as **1 : n** (primary : secondary).
- $n > 1$: step-up transformer (more turns on the secondary).
- $n < 1$: step-down transformer.
Some books use $a = \dfrac{N_1}{N_2} = \dfrac1n$ instead. Both are common; always check which one a question uses.
```

**How big is the voltage? The EMF equation.** Let the flux be $\phi = \phi_m\sin\omega t$ ($\phi_m$ = peak flux, Wb). Then $v = N\dfrac{d\phi}{dt} = N\omega\phi_m\cos\omega t$. The peak is $N\omega\phi_m = 2\pi fN\phi_m$, and the rms value is the peak divided by $\sqrt2$:

$$V_{rms} = \frac{2\pi}{\sqrt2}fN\phi_m = 4.44\,fN\phi_m$$

```example Volts per turn
:::given A 50 Hz transformer core carries a peak flux $\given{\phi_m = 2\ \text{mWb}}$. Primary $\given{N_1 = 500}$ turns, secondary $\given{N_2 = 100}$ turns.
:::find $\find{V_1}$, $\find{V_2}$ (rms)
:::idea The same flux runs through both coils, so every turn, here or there, gives the same voltage.
:::step $V_1 = 4.44\,fN_1\phi_m$
$4.44 \times 50 \times 500 \times 0.002$
:::step $4.44 \times 50$
$222$
:::step $500 \times 0.002$
$1$
:::step So
$V_1 = 222 \times 1 = 222$ V
:::step Volts per turn
$222/500 = 0.444$ V per turn
:::step $V_2$ = volts per turn × $N_2$
$0.444 \times 100 = 44.4$ V
:::answer $\ans{V_1 = 222\ \text{V},\ V_2 = 44.4\ \text{V}}$. Check with the ratio: $n = 100/500 = 0.2$, and $0.2 \times 222 = 44.4$ V ✓.
:::more **A wage per hour, the same for all:** who works 500 hours gets 222, who works 100 gets 44.4.

**Wrong turns**
- 2 mWb taken as rms: ×√2 confusion: 4.44 already holds the peak: 2πf/√2 = 4.44f ✓.
- V₂ = 5 · 222: turned round.
- mWb as Wb.

**Where from:** v = N dφ/dt: peak Nωφ_m; rms ÷ √2 ✓.

**At 60 Hz with the same voltage:** the flux falls to 1.67 mWb: less iron: aircraft use 400 Hz to save weight.

**The flux is ruled by the voltage,** not by the load: V fixed → φ_m fixed: from no load to full load the core works the same: so iron loss is constant ✓ a key fact of the transformer chapter.

**Design rule:** about 1 V per turn for small ones of 1 kVA, 20 to 50 V per turn for large.

**On dc:** f = 0: no voltage against the source: only the winding's resistance: it burns ✓ a well-known MCQ.
:::remember **V = 4.44 f N Φ. Volts per turn are equal.**
```

**The same result from lesson 1.** The inductance of a coil on a core is $L = N^2/\mathcal R$, where $\mathcal R$ is the **reluctance** of the core (its "magnetic resistance", in ampere-turns per weber; flux = ampere-turns ÷ reluctance, just as current = voltage ÷ resistance). With perfect coupling, $M = N_1N_2/\mathcal R$. Then $M/L_1 = N_2/N_1 = n$, and $M = \sqrt{L_1L_2}$ (that is, $k = 1$). With the secondary open, lesson 1 gives $V_2 = j\omega MI_1$ and $V_1 = j\omega L_1I_1$, so $V_2/V_1 = M/L_1 = n$. The same answer from the coupled-coil equations ✓.

## The current ratio, two ways

**Way 1: power balance.** The ideal transformer has no losses and stores no energy (condition 3 means it needs no magnetising current, so nothing is kept in the core). So every watt that goes in at the primary comes out at the secondary:

$$v_1i_1 = v_2i_2 \quad\Rightarrow\quad \frac{i_2}{i_1} = \frac{v_1}{v_2} = \frac{N_1}{N_2} = \frac1n$$

**Way 2: the ampere-turns must balance.** A current $i$ in $N$ turns pushes flux round the core with a "magnetic push" of $Ni$ ampere-turns. In an ideal core (infinite inductance, zero reluctance), any net push at all would make an infinite flux. So the pushes of the two coils must cancel exactly: $N_1i_1 = N_2i_2$, with $i_1$ flowing **into** the primary's dot and $i_2$ flowing **out of** the secondary's dot. This gives $i_2/i_1 = N_1/N_2$, the same answer.

Think of bicycle gears. A small gear driving a big one turns it more slowly but with more force. Speed goes down and force goes up by the same ratio, so the power (force × speed) is unchanged. A transformer does the same with voltage and current.

```formula
**Ideal transformer**, ratio $1 : n$ (with $n = N_2/N_1$), dots at the same ends, $I_1$ into the dot of the primary and $I_2$ out of the dot of the secondary:
$$\frac{V_2}{V_1} = \frac{N_2}{N_1} = n, \qquad \frac{I_2}{I_1} = \frac{N_1}{N_2} = \frac1n, \qquad V_1I_1 = V_2I_2$$
In the other notation ($a = N_1/N_2$): $\;V_1/V_2 = a$, $\;I_1/I_2 = 1/a$.
**Step-up in voltage = step-down in current**, by the same ratio.
```

```example A step-down transformer
:::given $\given{V_1 = 230\ \text{V}}$, $\given{N_1 = 1000}$, $\given{N_2 = 50}$; the secondary feeds a load that takes $\given{I_2 = 2\ \text{A}}$.
:::find $\find{V_2}$, $\find{I_1}$, and the power on each side
:::idea Half the volts, double the amperes: power in equals power out.
:::step $n = N_2/N_1$
$50/1000 = 0.05$
:::step $V_2 = nV_1$
$0.05 \times 230 = 11.5$ V
:::step $I_1 = nI_2$ (the current is stepped by the opposite ratio)
$0.05 \times 2 = 0.1$ A
:::step Power in
$230 \times 0.1 = 23$ W
:::step Power out
$11.5 \times 2 = 23$ W
:::answer $\ans{V_2 = 11.5\ \text{V},\ I_1 = 0.1\ \text{A}}$, 23 W on both sides ✓. The low-voltage side always carries the bigger current, which is why it has the thicker wire.
:::more **Changing a banknote into coins:** more pieces, the same value.

**Wrong turns**
- I₁ = 2/0.05 = 40 A.
- V₂ = 230/0.05 = 4600.
- 23 W and 460 W on two sides: any difference shows a slip ✓.

**Check by ampere-turns:** 1000 · 0.1 = 50 · 2 = 100 ✓: the two always balance: the rule behind I₁ = nI₂.

**The load:** 11.5/2 = 5.75 Ω; seen from the primary 5.75 · 400 = 2300 Ω: 230/2300 = 0.1 A ✓ third way.

**Wire:** the current is 20 times larger, so the copper area too: thick wire and few turns: one can tell the sides by eye.

**What a real one adds:** magnetising current (even without load) and a few per cent of voltage drop.

**Why does the grid use high voltage?** The same power with less current: loss I²R: 20 times the voltage, 400 times less loss.
:::remember **V with N, I against N.**
```

## Dot polarity in the equations

The ratios above have a sign, and the sign comes from the dots, exactly as in lesson 1.

- **Voltages.** Dotted ends rise and fall together (the same flux makes both). So if $V_1$ and $V_2$ are both taken **+ at the dotted ends**, $V_2 = +nV_1$: they are in phase. If one of them is taken + at the undotted end, $V_2 = -nV_1$: 180° out of phase.
- **Currents.** The ampere-turns must cancel. A current **into** the primary dot is cancelled by a current **out of** the secondary dot. So with $I_1$ into a dot and $I_2$ out of a dot, $I_2 = +I_1/n$. If both currents are taken **into** their dots, $I_2 = -I_1/n$.

![(a) Both dots at the top: V2 = nV1 and I2 = I1/n. (b) The secondary dot moved to the bottom, with the same reference directions: both ratios change sign](fig:ec9-xfmr-dots)

```remember
- $V_1$, $V_2$ both + at the dots → $V_2 = nV_1$ (in phase). With the dots at the same ends, primary and secondary voltages are in phase.
- $I_1$ into a dot and $I_2$ out of a dot → $I_2 = I_1/n$. Both into dots → $I_2 = -I_1/n$.
- Moving one dot flips the sign of the voltage ratio **and** of the current ratio, but not of the power: $V_2I_2$ stays $V_1I_1$.
```

```example A dot at the other end
:::given A $\given{1 : 4}$ ideal transformer. $\given{V_1 = 50\angle0^\circ\ \text{V}}$, + at the primary's dot. The secondary dot is at the **bottom**, but $V_2$ is measured + at the **top**.
:::find $\find{V_2}$
:::idea The dots go plus together. Measured from the undotted end the voltage is turned over.
:::step With both + at the dots, it would be $nV_1$
$4 \times 50 = 200$ V
:::step $V_2$ is taken + at the undotted end, so the sign flips
$V_2 = -200$ V
:::step As a phasor
$200\angle180^\circ$ V
:::answer $\ans{V_2 = 200\angle 180^\circ\ \text{V}}$. Same size, opposite phase. The power delivered to a load is unaffected.
:::more **A glove turned inside out:** same size, other hand.

**Wrong turns**
- 200∠0°: dot not looked at.
- 12.5: ratio turned.
- Current sign forgotten: with V₂ + at the undotted end also I₂ = −I₁/n if it leaves the + end.

**Rule in one line:** V₂/V₁ = +n if both + signs lie at dots (or both at undotted ends), else −n. I₂/I₁ = −1/n if both enter the dots, else +1/n ✓.

**When does the sign matter?**
- Two windings in series: 200 + 200 or 0.
- Parallel transformers: wrong polarity = short circuit.
- Autotransformer: adding or bucking.
- Feedback in switching supplies: flyback or forward.
For a single load: not at all.

**In three-phase:** 180° becomes the "clock number": Dy11 and Dy1.

**Mental test:** draw a small wave at both dots rising at the same moment ✓.
:::remember **Wrong end: 180°.**
```

## Impedance reflection: what the primary sees

Connect a load $Z_L$ to the secondary. Then $V_2 = Z_LI_2$ (with $I_2$ out of the dot, into the top of the load). What impedance does the source see at the primary? Step by step:

1. From the voltage ratio: $V_1 = \dfrac{V_2}{n}$.
2. From the current ratio: $I_1 = nI_2$.
3. Divide: $Z_{in} = \dfrac{V_1}{I_1} = \dfrac{V_2/n}{nI_2} = \dfrac{1}{n^2}\cdot\dfrac{V_2}{I_2} = \dfrac{Z_L}{n^2}$.

Why $n^2$ and not $n$? Because the transformer acts **twice**: it divides the voltage by $n$ **and** multiplies the current by $n$. Impedance is voltage ÷ current, so it changes by $n \times n$.

Notice also that the dots do not matter here. Moving a dot flips the sign of both $V_2$ and $I_2$, and the two signs cancel in $V_2/I_2$.

```formula
**Impedance reflection** (ratio $1 : n$, $n = N_2/N_1$):
$$Z_{in} = \frac{Z_L}{n^2} = \left(\frac{N_1}{N_2}\right)^2Z_L \qquad (\text{with } a = N_1/N_2:\ Z_{in} = a^2Z_L)$$
An impedance looks **bigger on the side with more turns**, by the square of the turns ratio. The dots do not affect it.
```

**What happens to each kind of element.**
- A resistor $R$ looks like $R/n^2$.
- An inductor: $j\omega L/n^2 = j\omega(L/n^2)$, so it looks like an inductor of $L/n^2$.
- A capacitor: $\dfrac{1}{n^2\cdot j\omega C} = \dfrac{1}{j\omega(n^2C)}$, so it looks like a capacitor of $n^2C$. **The capacitance goes the other way**, because a capacitor's impedance is $1/C$.

```example Matching a speaker
:::given An $\given{8\ \Omega}$ speaker must look like $\given{800\ \Omega}$ to an amplifier.
:::find The turns ratio $\find{N_1 : N_2}$
:::idea The transformer works like a magnifying glass for ohms: with the square of the ratio.
:::step $Z_{in} = Z_L/n^2$, so $n^2 = Z_L/Z_{in}$
$n^2 = 8/800 = 0.01$
:::step $n = \sqrt{0.01}$
$n = 0.1$, so $N_2/N_1 = 0.1$
:::step Flip to get $N_1 : N_2$
$N_1/N_2 = 1/0.1 = 10$
:::answer $\ans{N_1 : N_2 = 10 : 1}$ (step-down). Check: $8 \times 10^2 = 800\ \Omega$ ✓. The speaker sits on the side with fewer turns, so it looks bigger from the side with more turns. This gives maximum power transfer (impedance matching), as we see below.
:::more **Bicycle gears:** a small push over a long way becomes a strong push over a short one.

**Wrong turns**
- 100 : 1: root forgotten.
- 1 : 10: turned: 0.08 Ω would appear.
- 792 Ω in series: matches, but the speaker gets 1% of the power.

**Which side has more turns?** The side with the higher impedance ✓ always.

**Voltages:** amplifier 100 V, 125 mA ↔ speaker 10 V, 1.25 A: 12.5 W on both.

**Without the formula:** 10 : 1 makes voltage 10 times, current a tenth: V/I 100 times ✓.

**Other places:** antenna 75 Ω ↔ 300 Ω cable: 1 : 2 "balun"; ultrasonic heads; moving-coil record player.

**The limit:** a transformer has a frequency range: below it the magnetising inductance shorts the signal, above it the leakage blocks: hi-fi transformers are therefore large and dear.

**At dc or for batteries** one needs a converter: its duty ratio plays the part of n.
:::remember **Ratio = √(large ÷ small).**
```

```example Step-down transformer, seen from the primary
:::given A $\given{10\ \Omega}$ load on the secondary of an ideal $\given{5 : 1}$ step-down transformer ($N_1 : N_2 = 5 : 1$).
:::find $\find{Z_{in}}$
:::idea Voltage times 5, current a fifth: their ratio, the ohms, is 25 times.
:::step $a = N_1/N_2$
$5$
:::step $Z_{in} = a^2Z_L$
$25 \times 10 = 250\ \Omega$
:::answer $\ans{Z_{in} = 250\ \Omega}$. Sense check: the primary has more turns, so the load must look bigger from there ✓.
:::more **Looking through a telescope from the right end:** things appear larger.

**Wrong turns**
- 50: once 5.
- 0.4: looked from the wrong side.
- 10 + something: an ideal transformer adds nothing itself.

**Check with currents:** 250 V at the primary: 50 V at the secondary, 5 A; primary 1 A: 250/1 = 250 Ω ✓.

**A source resistance the other way:** 25 Ω in the primary appears as 1 Ω at the secondary ✓.

**In pu:** the same number on both sides: this is why power engineers use it: 10 Ω and 250 Ω are both e.g. 0.05 pu.

**R, X, Z all with a²; Y with 1/a²; C with 1/a²** ✓ next example.

**In the exam** "5 : 1 step-down" fixes which side is large; "1 : 5" with a load on the 5-side gives 0.4 Ω. Write N₁ and N₂ at the coils before you calculate.
:::remember **From the side with more turns: larger.**
```

```example A capacitor across the secondary
:::given A $\given{1 : 2}$ ideal transformer with a $\given{10\ \mu\text{F}}$ capacitor on the secondary.
:::find The capacitance seen at the primary
:::idea Impedance becomes a quarter. For a capacitor a smaller impedance means a **larger** capacitance.
:::step $n^2$
$2^2 = 4$
:::step A capacitor reflects as $n^2C$
$4 \times 10 = 40\ \mu$F
:::answer $\ans{40\ \mu\text{F}}$. Check with impedance: the impedance becomes $1/4$, and a capacitor with $1/4$ of the impedance has 4 times the capacitance ✓. (Trap: answering $10/4 = 2.5\ \mu$F.)
:::more **Behind this lens large becomes small,** except for capacitors, which are counted upside down.

**Wrong turns**
- 2.5: rule for ohms used on farads.
- 20: once 2.
- 5.

**Charge view:** 1 V at the primary makes 2 V at the capacitor: charge 20 µC there; the primary current is twice the secondary's: 40 µC per volt ✓.

**Energy view:** ½C′V² = ½C(2V)² → C′ = 4C ✓ the shortest proof; also for L: ½L′I² = ½L(I/2)²: L/4.

**Use:** a small capacitor for high voltage is cheaper than a large one for low voltage: in resonant converters and induction heaters the capacitor is put behind a step-up transformer.

**Resonance with a coil of 2.5 mH at the primary:** C′ = 40 µF: ω₀ = 3162 rad/s ✓ a likely 2-mark extension.

**1 : 2 the other way:** C on the primary seen from the secondary: C/4.
:::remember **C goes the other way: n²C.**
```

## Moving whole circuits across: reflecting sources too

Often the primary has a source with its own impedance (a source $V_s$ with $Z_s$), and the secondary has a load $Z_L$. We can get rid of the transformer by moving everything to **one** side.

**Moving the secondary to the primary.** We have already done it: $Z_L$ becomes $Z_L/n^2$.

**Moving the primary to the secondary.** Let us find the Thevenin equivalent of "source + transformer" as seen from the secondary terminals.
1. **Open-circuit voltage.** With the secondary open, $I_2 = 0$, so $I_1 = nI_2 = 0$. No current, so no drop in $Z_s$: $V_1 = V_s$. Then $V_{oc} = nV_1 = nV_s$.
2. **Short-circuit current.** With the secondary shorted, $V_2 = 0$, so $V_1 = V_2/n = 0$. All of $V_s$ is across $Z_s$: $I_1 = V_s/Z_s$. Then $I_{sc} = I_1/n = \dfrac{V_s}{nZ_s}$.
3. **Thevenin impedance.** $Z_{th} = \dfrac{V_{oc}}{I_{sc}} = \dfrac{nV_s}{V_s/(nZ_s)} = n^2Z_s$.

So, from the secondary, the primary circuit looks like a source $nV_s$ in series with $n^2Z_s$.

![(a) The real circuit. (b) Seen from the primary: the load becomes ZL/n². (c) Seen from the secondary: the source becomes nVs and its impedance n²Zs](fig:ec9-reflect)

```formula
**Reflecting across a 1 : n ideal transformer:**
- Primary → secondary: impedances × $n^2$, voltage sources × $n$, current sources ÷ $n$.
- Secondary → primary: impedances ÷ $n^2$, voltage sources ÷ $n$, current sources × $n$.
- If the dots are at opposite ends, a reflected **source** changes sign; impedances do not.
- Valid only if the two sides have **no other connection** between them (no wire joining primary and secondary).
```

The rule for current sources follows from the current ratio: currents go the opposite way to voltages ($I_2 = I_1/n$).

```example Solve it from both sides
:::given $\given{V_s = 100\angle0^\circ\ \text{V}}$, $\given{R_s = 1\ \Omega}$, ideal $\given{1 : 2}$ transformer, load $\given{Z_L = 20 + j32\ \Omega}$; dots at the same ends.
:::find $\find{I_1}$, $\find{I_2}$, the load power
:::idea Bring the load over to the source side; then there is one simple loop. Afterwards go back with the ratio.
:::step Load seen from the primary: $Z_L/n^2$
$(20 + j32)/4 = 5 + j8\ \Omega$
:::step Total impedance in the primary loop
$1 + 5 + j8 = 6 + j8\ \Omega$
:::step Its size
$\sqrt{36 + 64} = \sqrt{100} = 10\ \Omega$, angle $53.13^\circ$
:::step $I_1 = V_s/Z$
$100/10 = 10$ A at $-53.13^\circ$
:::step $I_2 = I_1/n$
$10/2 = 5$ A at $-53.13^\circ$
:::step Load power $= |I_2|^2R_L$
$25 \times 20 = 500$ W
:::step Check from the secondary side: source $nV_s$
$2 \times 100 = 200$ V
:::step Source impedance $n^2R_s$
$4 \times 1 = 4\ \Omega$
:::step Secondary loop impedance and current
$4 + 20 + j32 = 24 + j32$, size $\sqrt{576 + 1024} = 40\ \Omega$; $\;I_2 = 200/40 = 5$ A ✓
:::answer $\ans{I_1 = 10\angle{-53.1^\circ}\ \text{A},\ I_2 = 5\angle{-53.1^\circ}\ \text{A},\ P_L = 500\ \text{W}}$. A third check: the reflected load's resistance carries $I_1$, and $10^2 \times 5 = 500$ W ✓. The power is the same whichever side you calculate on, because the ideal transformer loses nothing.
:::more **Two languages, one story:** told from the left or from the right it must end the same.

**Wrong turns**
- R_s also divided by 4 while the load is moved too: move only one side.
- I₂ = 20 A.
- P with |Z| = 37.7 Ω.

**When which side?** Bring everything to the side where the question is asked: I₂ or P_L asked: secondary side.

**All powers:** source 100 · 10 · 0.6 = 600 W = 100 (R_s) + 500 ✓.

**Load voltage:** 5 · 37.7 = 188.7 V.

**Best n for this load?** Only the size can be fitted: |Z_L|/n² = R_s: n = √37.7 = 6.1: P = then (100²)(0.53)/((1.53)² + 0.85²) = 1730 W ✓ far more: matching pays.

**With dots opposite:** I₂ turned by 180°, everything else equal ✓.

**In the exam** do the second side only as a check if time is left; the power check is quicker.
:::remember **Z over, solve, then I and V back.**
```

## Maximum power transfer by choosing the turns ratio

A source with internal resistance $R_s$ gives the most power to a resistive load when the load equals $R_s$ (the maximum power theorem). But a real load (a speaker of 8 Ω, an antenna of 75 Ω) is fixed. We cannot change it, but we **can** change how big it looks, with a transformer.

Let the load seen from the primary be $x = R_L/n^2$. The power into it is

$$P = I^2x = \frac{V_s^2\,x}{(R_s + x)^2}.$$

Where is $P$ biggest? Differentiate with respect to $x$ and set it to zero. The top of the derivative is $(R_s + x)^2 - 2x(R_s + x)$. Take out $(R_s + x)$: it becomes $(R_s + x) - 2x = R_s - x$. This is zero when $x = R_s$.

Common sense agrees. If $x$ is tiny, the current is large but the load has hardly any voltage across it. If $x$ is huge, the voltage is large but hardly any current flows. The best is in between, at $x = R_s$, where the power splits equally between the source and the load.

![Load power against the turns ratio for Rs = 800 Ω and RL = 8 Ω. The peak is at n = 0.1, where the reflected load equals Rs](fig:ec9-max-power)

```formula
**Matching with an ideal transformer:** choose $n$ so that $\dfrac{R_L}{n^2} = R_s$:
$$n = \frac{N_2}{N_1} = \sqrt{\frac{R_L}{R_s}}, \qquad P_{max} = \frac{V_s^2}{4R_s}$$
($V_s$ rms). If the load is complex and only $n$ can be chosen, match the sizes: $|Z_L|/n^2 = |Z_s|$.
```

```example Speaker matching, with and without the transformer
:::given Amplifier: $\given{V_s = 20\ \text{V}}$ (rms), $\given{R_s = 800\ \Omega}$. Speaker: $\given{R_L = 8\ \Omega}$.
:::find The best $\find{n}$, $\find{P_{max}}$, and the power without a transformer
:::idea Most power when the load looks like 800 Ω to the amplifier. The transformer makes 8 look like 800.
:::step $n = \sqrt{R_L/R_s}$
$\sqrt{8/800} = \sqrt{0.01} = 0.1$
:::step So $N_1 : N_2$
$1/0.1 = 10$, that is $10 : 1$
:::step $P_{max} = V_s^2/(4R_s)$
$400/(4 \times 800) = 400/3200 = 0.125$ W
:::step Without a transformer: current
$20/(800 + 8) = 20/808 = 0.0248$ A
:::step Power in the speaker
$0.0248^2 \times 8 = 0.000613 \times 8 = 0.0049$ W
:::step Compare
$0.125/0.0049 \approx 25$
:::answer $\ans{n = 0.1\ (N_1 : N_2 = 10 : 1),\ P_{max} = 0.125\ \text{W}}$. Connected directly, the speaker gets only 0.0049 W, about 25 times less. That is why audio amplifiers with valves used an output transformer.
:::more **A hand crank for a strong man and a weak wheel:** without gears he only turns in the air.

**Wrong turns**
- 0.5 W: V²/R_s: the quarter forgotten.
- n = 100.
- 20²/8 = 50 W: source resistance ignored.

**Efficiency at the match:** 50%: 0.125 W are lost in the 800 Ω too.

**In decibels:** 10 log(0.125/0.0049) = 14 dB: clearly louder.

**Values at the match:** I₁ = 12.5 mA, V₁ = 10 V; speaker 1 V, 125 mA ✓ 0.125 W.

**Modern amplifiers** have an output resistance near 0.01 Ω: they need no matching; the speaker then gets V²/8: "voltage drive": there maximum power transfer is **not** wanted. So the theorem is for sources whose R_s cannot be changed: antennas, sensors, valves.

**Off by a factor of 2 in n?** n = 0.05 → 3200 Ω: P = 64%: the maximum is flat: it need not be exact ✓.
:::remember **Without it: 25 times less.**
```

**Making an input look purely resistive.** Sometimes the turns are chosen so that reactances cancel and the resistance comes out right. Reflect each element to the input, one transformer at a time, then set the imaginary part to zero (resonance) and the real part to the required value.

![Two ideal transformers in a chain, with C before the first and L between them, and R at the end](fig:ec9-chain)

```example Purely resistive input (a two-transformer chain)
:::given The chain above: $\given{C = 50\ \mu\text{F}}$, first transformer $\given{1 : b}$, $\given{L = 5\ \text{mH}}$, second transformer $\given{1 : a}$, $\given{R = 8\ \Omega}$; $\given{\omega = 1000\ \text{rad/s}}$.
:::find $\find{a}$ and $\find{b}$ so that $Z_{in}$ is a pure $2\ \Omega$
:::idea Start at the far end and bring each part over to the left. The coil's j must in the end cancel the capacitor's −j.
:::step Reactance of $C$: $X_C = 1/(\omega C)$
$1/(1000 \times 50\times10^{-6}) = 1/0.05 = 20\ \Omega$
:::step Reactance of $L$: $X_L = \omega L$
$1000 \times 5\times10^{-3} = 5\ \Omega$
:::step $R$ seen at the middle (through $1 : a$)
$8/a^2$
:::step The middle impedance
$j5 + 8/a^2$
:::step Seen at the input (through $1 : b$), plus the capacitor
$Z_{in} = -j20 + \dfrac{j5 + 8/a^2}{b^2}$
:::step Imaginary part zero: $5/b^2 = 20$
$b^2 = 5/20 = 0.25$, so $b = 0.5$
:::step Real part $= 2$: $(8/a^2)/0.25 = 2$
$8/a^2 = 2 \times 0.25 = 0.5$
:::step Solve for $a$
$a^2 = 8/0.5 = 16$, so $a = 4$
:::answer $\ans{a = 4,\ b = 0.5}$. Check: $8/16 = 0.5\ \Omega$; middle $= 0.5 + j5$; divided by $0.25$ gives $2 + j20$; add $-j20$: $Z_{in} = 2\ \Omega$ ✓. (This is exactly the method of the GATE 2015 question on this chapter, with different numbers.)
:::more **Peeling an onion from the far end:** each layer changes what lies inside it.

**Wrong turns**
- Started at the left.
- The 5 Ω of the coil not divided by b².
- a² = 8/2: b forgotten.
- j20 and −j20 with equal signs.

**Two unknowns, two conditions** ✓: imaginary part gives b, real part a: always first the imaginary one, since it holds only one unknown.

**Power:** with 10 V at the input: 5 A and 50 W. Follow the current: 5 A, then 5/0.5 = 10 A in the coil, then 10/4 = 2.5 A in the 8 Ω: 2.5² · 8 = 50 W ✓.

**At another frequency** the balance is lost: e.g. 2000 rad/s: −j10 + j40: +j30: a resonant circuit through a transformer: narrow band.

**Meaning:** an impedance-matching network: antenna tuner.

**Exam time:** 3 minutes: write each step as a complex number, not as a formula.

**General:** Z behind 1 : n seen from the left is Z/n² ✓ apply it as often as there are transformers.
:::remember **Real and imaginary part: one equation each.**
```

## The linear (non-ideal) transformer

Now drop the three ideal conditions. Two coupled coils with $k < 1$, winding resistances $R_1$ and $R_2$, and a load $Z_L$: this is a **linear transformer** (air-cored transformers in radio circuits are like this). We cannot use the turns-ratio rules; we use mesh analysis from lesson 1.

![(a) A linear transformer with R1, L1, L2, M, R2 and a load. (b) What the source sees: Z11 in series with the reflected impedance ω²M²/Z22](fig:ec9-linear)

Take $I_1$ into the primary dot and $I_2$ out of the secondary dot (clockwise mesh currents), so the mutual terms are $-j\omega M$. Call the total self impedance of each loop

$$Z_{11} = R_1 + j\omega L_1, \qquad Z_{22} = R_2 + j\omega L_2 + Z_L.$$

1. Primary mesh: $\;V_s = Z_{11}I_1 - j\omega MI_2$
2. Secondary mesh: $\;0 = -j\omega MI_1 + Z_{22}I_2$, so $\;I_2 = \dfrac{j\omega M}{Z_{22}}I_1$
3. Put $I_2$ into the primary: $\;V_s = Z_{11}I_1 - j\omega M\cdot\dfrac{j\omega M}{Z_{22}}I_1 = Z_{11}I_1 - \dfrac{j^2\omega^2M^2}{Z_{22}}I_1$
4. Since $j^2 = -1$: $\;V_s = \left(Z_{11} + \dfrac{\omega^2M^2}{Z_{22}}\right)I_1$

```formula
**Linear transformer:**
$$Z_{in} = Z_{11} + \frac{\omega^2M^2}{Z_{22}}, \qquad Z_R = \frac{\omega^2M^2}{Z_{22}} \ \ (\text{reflected impedance})$$
$Z_{11} = R_1 + j\omega L_1$; $\;Z_{22} = R_2 + j\omega L_2 + Z_L$. The dots do not matter ($M$ appears squared).
```

**What the formula tells us:**
- The whole secondary shows up in the primary as **one extra series impedance** $Z_R$.
- **The reactance flips sign.** If $Z_{22} = R + jX$ (inductive), then $Z_R = \dfrac{\omega^2M^2(R - jX)}{R^2 + X^2}$, which has a **negative** (capacitive) reactance. An inductive secondary makes the primary look less inductive. (We saw this in lesson 1's mesh example: $2 + j5$ became $3 + j4$.)
- **Open secondary** ($Z_L \to \infty$, so $Z_{22} \to \infty$): $Z_R = 0$ and $Z_{in} = Z_{11}$. The primary is just a coil, as it should be.

```example A linear transformer
:::given $\given{V_s = 50\angle0^\circ\ \text{V}}$, $\given{R_1 = R_2 = 0}$, $\given{\omega L_1 = 16\ \Omega}$, $\given{\omega L_2 = 8\ \Omega}$, $\given{\omega M = 10\ \Omega}$, $\given{Z_L = 6\ \Omega}$.
:::find $\find{Z_{in}}$, $\find{I_1}$, $\find{I_2}$, the load power
:::idea The source feels the second loop only as an extra impedance in its own. It is turned over: a coil there looks like a capacitor here.
:::step $Z_{22} = j\omega L_2 + Z_L$
$6 + j8\ \Omega$
:::step $\omega^2M^2$
$10^2 = 100$
:::step $Z_R = 100/(6 + j8)$; multiply top and bottom by $(6 - j8)$
$\dfrac{100(6 - j8)}{36 + 64} = \dfrac{100(6 - j8)}{100} = 6 - j8\ \Omega$
:::step $Z_{in} = Z_{11} + Z_R$
$j16 + 6 - j8 = 6 + j8\ \Omega$
:::step Size of $Z_{in}$
$\sqrt{36 + 64} = 10\ \Omega$ at $53.13^\circ$
:::step $I_1 = V_s/Z_{in}$
$50/10 = 5$ A at $-53.13^\circ$
:::step $I_2 = j\omega M I_1/Z_{22}$: sizes
$10 \times 5/10 = 5$ A
:::step Angles: $90^\circ - 53.13^\circ - 53.13^\circ$
$-16.26^\circ$
:::step Load power $|I_2|^2 Z_L$
$25 \times 6 = 150$ W
:::answer $\ans{Z_{in} = 6 + j8\ \Omega,\ I_1 = 5\angle{-53.1^\circ}\ \text{A},\ I_2 = 5\angle{-16.3^\circ}\ \text{A},\ P_L = 150\ \text{W}}$.
Checks: $k = 10/\sqrt{16 \times 8} = 10/11.3 = 0.88$, below 1 ✓. Power in $= \text{Re}(Z_{in})|I_1|^2 = 6 \times 25 = 150$ W, all of it reaching the load since there is no winding resistance ✓. The inductive secondary reflected as $-j8$, capacitive ✓.
:::more **An echo from the other room:** the first loop hears the second one, but mirrored.

**Wrong turns**
- Z_R = 6 + j8: conjugate forgotten: total 6 + j24.
- ωM added in series with ωL₁.
- I₂ from a turns ratio: this is no ideal transformer.

**Power in:** 50 · 5 · cos 53.13° = 150 W ✓ = power in 6 Ω: the pair is lossless.

**Turned over:** Z_R = (ωM)²/Z₂₂: small Z₂₂ (short) → large Z_R; open secondary → 0 ✓ the opposite of an ideal transformer, where a short gives a short. How do both fit? With the short: Z_in = j16 + 100/j8 = j3.5: small ✓ as it should.

**Limit to the ideal:** k = 1 and L very large: Z_in → Z_L/n² ✓.

**A resonance trick:** a capacitor −j8 in the secondary: Z₂₂ = 6: Z_R = 16.7 Ω real: wireless charging: both sides tuned, so that even at small k much power crosses ✓.
:::remember **Z_R = ω²M²/Z₂₂.**
```

### How the ideal transformer grows out of the linear one

Let us apply the three ideal conditions to the formula, one at a time.

1. **No losses**: $R_1 = R_2 = 0$. Then $Z_{in} = j\omega L_1 + \dfrac{\omega^2M^2}{j\omega L_2 + Z_L}$.
2. **Perfect coupling**: $M^2 = L_1L_2$. Put everything over one denominator:
$$Z_{in} = \frac{j\omega L_1(j\omega L_2 + Z_L) + \omega^2L_1L_2}{j\omega L_2 + Z_L} = \frac{-\omega^2L_1L_2 + j\omega L_1Z_L + \omega^2L_1L_2}{j\omega L_2 + Z_L} = \frac{j\omega L_1Z_L}{j\omega L_2 + Z_L}$$
Since $L_2 = n^2L_1$, divide top and bottom by $n^2$: this is $\dfrac{j\omega L_1\cdot(Z_L/n^2)}{j\omega L_1 + Z_L/n^2}$, which is **$j\omega L_1$ in parallel with $Z_L/n^2$**. The reflected load is already there; the primary's own inductance sits across it and takes a small magnetising current.
3. **Infinite inductances**: $L_1 \to \infty$. A huge $j\omega L_1$ in parallel with $Z_L/n^2$ takes almost no current and drops out:
$$Z_{in} \to \frac{Z_L}{n^2}$$
which is exactly the ideal rule ✓.

So the ideal transformer is not a separate theory. It is the linear transformer with no resistance, no leakage, and a perfect core. Each condition removes one thing: losses, the leakage, and the magnetising current.

## How the exam asks it

```remember
- Ideal: $k = 1$, no losses, $L_1, L_2 \to \infty$ (zero magnetising current).
- $V_2/V_1 = N_2/N_1 = n$ (Faraday, same flux in every turn); $I_2/I_1 = N_1/N_2 = 1/n$ (power balance, or ampere-turn balance).
- An ideal transformer transfers power without loss: $V_1I_1 = V_2I_2$.
- Other notation: $a = N_1/N_2$: $V_1/V_2 = a$; $I_1/I_2 = 1/a$; load seen from the primary $Z' = a^2Z_L$.
- $1 : n$ notation: $Z_{in} = Z_L/n^2$. An impedance looks bigger on the side with more turns. $L \to L/n^2$, $R \to R/n^2$, but $C \to n^2C$.
- Primary → secondary: $V_s \to nV_s$, $Z_s \to n^2Z_s$.
- With the dots at the same ends, primary and secondary voltages are in phase; moving one dot puts a minus sign on $V_2$ and $I_2$, not on impedances.
- Maximum power: $R_L/n^2 = R_s$, so $n = \sqrt{R_L/R_s}$; $P_{max} = V_s^2/4R_s$.
- To make an input look purely resistive at some frequency, reflect each L and C and pick the turns so the reactances cancel (resonance) and the resistance matches.
- Linear transformer: $Z_{in} = Z_{11} + \omega^2M^2/Z_{22}$; the reflected reactance has the opposite sign.
```

```watchout
- Check the notation first: is the ratio $N_1 : N_2$ or $1 : n$? Squaring the wrong ratio gives an answer that is off by a factor of $n^4$.
- Impedance goes with the **square** of the turns ratio; voltage and current go with the ratio itself.
- A capacitance reflects the opposite way to $R$ and $L$ ($n^2C$, not $C/n^2$).
- Reflecting sources only works when the primary and secondary have no other connection between them.
- A transformer does **not** work on steady DC: with no change of flux, $d\phi/dt = 0$ and the secondary gets nothing. (The ideal model is a model of AC behaviour.)
- In $\omega^2M^2/Z_{22}$, $Z_{22}$ includes the load **and** the secondary's own $R_2 + j\omega L_2$.
```

**Typical GATE-style question:** A 10 Ω load is on the secondary of an ideal 5:1 step-down transformer. The impedance seen from the primary is (A) 2 Ω (B) 50 Ω (C) 250 Ω (D) 0.4 Ω. Answer: (C), $25 \times 10 = 250\ \Omega$.
