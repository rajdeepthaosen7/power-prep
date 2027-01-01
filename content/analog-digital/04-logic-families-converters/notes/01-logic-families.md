## The idea: a gate is two hands on a rope

On paper a gate is a small table. On a chip it is made of transistors, and a transistor here is only a **switch**. How can switches make a gate?

Think of the output wire as a rope with two hands. One hand pulls it **up** to the supply. The other pulls it **down** to ground. If the upper hand wins, the output is 1. If the lower one wins, it is 0. Every logic family in this lesson is the same rope. Only the hands are different: a resistor, a transistor, or two transistors that take turns.

And one rule decides which gate you get:

```remember
Look at the switches **towards ground**.
- **Side by side:** any one can pull down. Output is 0 if A **or** B is on: **NOR**.
- **One behind the other:** all must be on to pull down. Output is 0 only if A **and** B: **NAND**.
```

![Switches side by side give NOR, one behind the other give NAND](fig:ad4-pull)

With this rule you can read almost every such circuit in GATE.

```example Worked example 1: two transistors with one resistor (GATE 2017)
Two npn transistors have grounded emitters and joined collectors. A 1 kΩ resistor pulls the collectors up to 5 V. $V_1$ and $V_2$ drive the bases. Which gate is it?
:::given two transistors side by side, one pull-up resistor
:::find the gate
:::idea Who can pull the output down? Each of the two, alone.
:::step $V_1$ or $V_2$ high: the output goes to 0.
0
:::step Both low: nobody pulls down, the resistor pulls up.
1
:::answer $\ans{\text{NOR}}$
:::more **Two people hold the same door shut:** it opens only when both let go.

**Wrong turns**
- OR: the resistor's work looked at, not the transistor's: a high input makes the output **low**.
- NAND: that needs the two one behind the other.
- "Two outputs shorted": here allowed, since only a resistor pulls up.

**Table**

| V₁ | V₂ | out |
|---|---|---|
| 0 | 0 | 5 V |
| 0 | 1 | 0.2 V |
| 1 | 0 | 0.2 V |
| 1 | 1 | 0.1 V |

**General way for all switch pictures:** write the condition for "path to ground", then put a bar over it: V₁ + V₂ → NOR ✓. Series = AND, parallel = OR, bar at the end.

**Current at output 0:** (5 − 0.2)/1000 = 4.8 mA; so 24 mW burn as long as it is low.

**With resistors at the bases** this is RTL, the family of the Apollo computer: built only of NOR gates.

**Base left open:** counts as 0 here (no base current); in TTL an open input counts as 1.
:::remember **Side by side to ground: NOR.**
```

```example Worked example 2: a chain of NMOS stages (GATE 2005)
$X_1$ drives a first transistor with a load. Its output drives a second transistor. This one and a third one, driven by $X_2$, are side by side from $Q$ to ground. Find $Q$.
:::given stage 1: one switch; stage 2: two switches side by side
:::find $Q$
:::idea Work stage by stage.
:::step One switch to ground: an inverter.
$\bar X_1$
:::step Two side by side: NOR of $\bar X_1$ and $X_2$.
$Q = \overline{\bar X_1 + X_2} = X_1\bar X_2$
:::answer $\ans{Q = X_1\bar X_2}$
:::more **Whispering through a chain:** count how often the message is turned round.

**Wrong turns**
- Q = (X₁ + X₂)′: the first stage overlooked.
- X₁′X₂: bars exchanged.
- X₁ + X₂′: De Morgan half done.

**Test with a row:** X₁ = 1, X₂ = 0: node 0 → second transistor off; third off: nobody pulls: Q = 1 ✓. Any other: X₂ = 1 pulls; X₁ = 0 → node 1 → pulls: 0 ✓. Only one row gives 1: so one product term.

**How to save time:** go from the output backward: "Q is 1 if both transistors are off: X₂ = 0 and the node 0, so X₁ = 1." No algebra.

**Load transistor:** in NMOS the resistor is itself a transistor (depletion type) always on: smaller on the chip than a resistor.

**Name of this function:** inhibition: "X₁ but not X₂": e.g. start button and not stop.

**In CMOS** it would need the double number of transistors but no steady current.
:::remember **Don't overlook the inverter in front.**
```

```example Worked example 3: logic and power (GATE 2026)
From OUT two switches A and B go to ground one behind the other. A third switch also joins OUT to ground. It is driven by a node with a 10 kΩ pull-up and a switch C to ground. OUT has a 5 kΩ pull-up. The supply is 5 V. Find OUT and the largest power.
:::given $\given{5\ \text{k}\Omega,\ 10\ \text{k}\Omega,\ 5\ \text{V}}$
:::find OUT, $P_{max}$
:::idea First the small stage: it inverts C. Then list the ways from OUT to ground.
:::step Ways to ground: A and B together, or the third switch.
$\text{OUT} = \overline{AB + \bar C} = \overline{AB}\cdot C$
:::step Power flows in a branch only when its lower end is pulled down. Both are for A = B = C = 1.
$25/5 + 25/10 = 5 + 2.5$ mW
:::answer $\ans{\text{OUT} = \overline{AB}\,C,\quad P_{max} = 7.5\ \text{mW}}$
:::more **A lamp that burns only while the answer is "no":** power is spent for zeros.

**Wrong turns**
- 25/5 + 25/10 counted for each input: only when the switch pulls.
- C counted as "third switch": it is its inverse.
- AB + C.
- 25/15: resistors in series.

**All states of power**

| state | 5 kΩ | 10 kΩ | sum |
|---|---|---|---|
| C = 0 | 5 mW (third switch on) | 0 | 5 |
| C = 1, AB = 0 | 0 | 2.5 | 2.5 |
| C = 1, AB = 1 | 5 | 2.5 | 7.5 ✓ |

So it is never zero: smallest 2.5 mW.

**Mean, all inputs equally likely:** ½ · 5 + ⅜ · 2.5 + ⅛ · 7.5 = 4.4 mW.

**A million such gates:** 4 kW on one chip: that is why the world went to CMOS: there the pull-up is a switch too, and only one of the two is ever on.

**Speed against power:** smaller resistor charges the wire faster but burns more: the product "power × delay" stays.
:::remember **A resistor pull-up eats power whenever the output is 0.** This is the fault that CMOS cures.
```

```example Worked example 4: a diode as a hand (GATE 2013)
A transistor with input $X$ pulls $Z$ down. A diode with its anode at $Z$ and its cathode at $Y$ is also there. A resistor pulls $Z$ up. Find $Z$.
:::given transistor from $Z$ to ground, diode from $Z$ to $Y$
:::find $Z$
:::idea The diode can pull $Z$ down as well: when $Y$ is at 0 V.
:::step $Z$ is 1 only if nobody pulls: $X = 0$ and $Y = 1$.
$Z = \bar XY$
:::answer $\ans{Z = \bar XY}$
:::more **Two hands can pull the rope down:** one directly, one by a string (the diode).

**Wrong turns**
- Z = X′ + Y.
- Diode read as pulling **up**: with Y = 1 it is reversed and does nothing.
- (XY)′.

**Table**

| X | Y | Z |
|---|---|---|
| 0 | 0 | 0 (0.7 V through the diode) |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

**If the diode were turned round** (anode at Y, cathode at Z): it could pull up: with X = 0 Z is up anyway; with X = 1, Y = 1 a fight: diode against transistor: short circuit: bad circuit.

**Rule for diode logic:** cathodes at the inputs + pull-up = AND; anodes at the inputs + pull-down = OR ✓. Here an AND of X′ (from the transistor) and Y.

**This is DTL,** the parent of TTL: in TTL the diodes became the emitters of one transistor.

**A real 0** here is 0.7 V: still below 0.8 V: just enough for TTL.
:::remember **Diode pointing to the input: a low input pulls.**
```

## Logic families

What do we want from a gate? Four things, and they fight each other.

```definition
- **Speed:** short **propagation delay** $t_{pd}$ from input to output.
- **Low power** for each gate. Delay × power is the **speed-power product** (energy for one switching). Small is good.
- **Fan-out:** how many inputs one output can drive.
- **Noise margin:** how much disturbance an input can bear before it misreads.
```

**Noise margin with a picture.** The sender promises: "my 1 is at least $V_{OH}$". The receiver says: "I accept everything above $V_{IH}$ as a 1". The gap between the promise and the demand is the room for noise. The same for 0.

![The sender promises more than the receiver needs; the gap is the room for noise](fig:ad4-noise)

```formula
$$NM_H = V_{OH} - V_{IH}$$
$$NM_L = V_{IL} - V_{OL}$$
$$\text{fan-out} = \min\left(\frac{I_{OH}}{I_{IH}},\ \frac{I_{OL}}{I_{IL}}\right)$$
```

```example Worked example 5: TTL numbers
$V_{OH} = 2.4$, $V_{IH} = 2.0$, $V_{IL} = 0.8$, $V_{OL} = 0.4$ V. $I_{OL} = 16$ mA, $I_{IL} = 1.6$ mA, $I_{OH} = 400$ µA, $I_{IH} = 40$ µA. Find the margins and the fan-out.
:::given the data sheet above
:::find $NM_H$, $NM_L$, fan-out
:::idea Promise minus demand; and current that can be given over current that is needed.
:::step High and low margin.
$2.4 - 2.0 = 0.4$ V and $0.8 - 0.4 = 0.4$ V
:::step Low and high fan-out.
$16/1.6 = 10$ and $400/40 = 10$
:::answer $\ans{0.4\ \text{V both},\ \text{fan-out } 10}$
:::more **A bridge promised for 10 tons and lorries that weigh 1 ton.**

**Wrong turns**
- 2.4 − 0.4 = 2.0: swing, not margin.
- 0.8 − 2.0.
- 16/0.4 = 40: high and low currents mixed.
- 20: both added.

**What is a margin?** The noise that may add on the way without making an error: a 0.4 V spike is allowed.

**Why is the low current larger?** At a low input the emitter current of the input transistor flows **out** (1.6 mA) and the driver must sink it.

**When the numbers differ:** LS-TTL: I_OL 8 mA, I_IL 0.4: 20; I_OH 400, I_IH 20: 20. A standard gate driving LS: 40.

**CMOS at 5 V:** margins about 1.5 V; fan-out in dc nearly endless, but each input is a 5 to 10 pF capacitor: more inputs, slower.

**TTL to CMOS:** 2.4 V is not high enough for 3.5 V: needs a pull-up resistor ✓ a frequent question. CMOS to TTL: works for one or two.
:::remember **Take the smaller of the two fan-outs.**
```

### The families, one after the other

1. **RTL, DTL:** a resistor pulls up, transistors pull down. Simple, but slow: the resistor is a weak hand and needs time to lift the wire (it must charge the stray capacitance).
2. **TTL:** the resistor is replaced by a second transistor, so both hands are strong. Faster. But in the "on" state the transistors are **saturated**: they are flooded with charge, and this must be swept out before they can turn off. That costs time.
3. **ECL:** never let a transistor saturate. The current is only steered from one side to the other. The fastest of all. But the current flows **always**, so it eats the most power.
4. **CMOS:** the two hands are a PMOS and an NMOS, and only one of them is on at a time. In rest no current flows at all. The least power.

```remember
| Family | Speed | Power | Note |
|---|---|---|---|
| **TTL** | about 10 ns | about 10 mW | 5 V, fan-out 10, basic gate NAND |
| **ECL** | **fastest** (never saturates) | **highest** | small swing, small noise margin, OR/NOR |
| **CMOS** | good | **lowest** at rest | best noise margin, very large fan-out, wide supply |
```

**Schottky TTL** is a clever middle way: a Schottky diode from base to collector takes the surplus current away, so the transistor does not go deep into saturation.

## TTL output stages

```remember
- **Totem-pole:** a transistor pulls up and another pulls down. Fast in both directions. **Never join two such outputs:** if one pulls up and the other down, a large current flows straight through.
- **Open-collector:** only the lower hand exists. You add a resistor outside. Many outputs may share one resistor. The wire is 1 only if **all** let go: **wired-AND**.
- **Tri-state:** a third state in which both hands let go. So many chips can share one bus, and one speaks at a time.
- An input of TTL left open counts as **1**.
```

```example Worked example 6: wired-AND
Two open-collector NAND gates, with inputs P, Q and R, S, share one pull-up resistor. Find the output.
:::given $\given{\overline{PQ}},\ \given{\overline{RS}}$, outputs joined
:::find $Y$
:::idea The wire is high only if both gates let go.
:::step AND of the two outputs.
$Y = \overline{PQ}\cdot\overline{RS}$
:::step De Morgan.
$Y = \overline{PQ + RS}$
:::answer $\ans{Y = \overline{PQ + RS}}$
:::more **One rope, two people who may pull it down.**

**Wrong turns**
- Sum: PQ + RS without the bar.
- "Short circuit": true for totem-pole outputs; forbidden there: one pushes 5 V, the other 0: some 50 mA and an undefined level.
- (PQ)′ + (RS)′: OR.

**Function's name:** AND-OR-INVERT: two product terms in one step, without a third gate: this is why the trick was loved.

**With active-low view:** "any of them may report an alarm": the interrupt line of a computer: many devices on one wire: each can pull it down.

**I²C bus** in sensors and phones: just this: two wires with pull-ups.

**Size of the resistor:** too large: slow rise (RC); too small: the output transistor must sink too much: 5 V/16 mA ≈ 300 Ω at least; usual 1 to 10 kΩ.

**Three-state output:** the modern way for buses: each may switch itself off totally; only one speaks at a time.

**With NOR gates joined:** (P + Q + R + S)′: a bigger NOR.
:::remember **Join the outputs = AND of the outputs.**
```

```example Worked example 7: inside a TTL inverter (GATE 2006)
$Q_1$ has its emitter at the input $V_i = 3$ V, its base through 4 kΩ at +5 V, its collector at the base of $Q_2$. $Q_2$ has its emitter grounded. In which states are they?
:::given $\given{V_i = 3\ \text{V}},\ V_{BE} = 0.7$ V
:::find state of $Q_1$ and $Q_2$
:::idea A transistor has two diodes that begin at the base. Which of them opens first? The one with the lower end.
:::step Way over the collector of $Q_1$ and the base of $Q_2$ to ground needs
$0.7 + 0.7 = 1.4$ V
:::step Way over the emitter needs $3 + 0.7 = 3.7$ V. It stays shut.
base of $Q_1$ at 1.4 V
:::step So in $Q_1$ the base-collector diode conducts and the base-emitter diode blocks: turned round. $Q_2$ gets a strong base current.
$Q_1$ reverse active, $Q_2$ saturated
:::answer $\ans{Q_1\ \text{reverse active},\ Q_2\ \text{saturated}}$
:::more **Water takes the lower of two exits.**

**Wrong turns**
- Q₁ saturated: "since its base is at 5 V".
- Q₁ off: "both its diodes are shut": only one is.
- Q₂ active.

**Numbers:** base of Q₁ at 1.4 V: current (5 − 1.4)/4 kΩ = 0.9 mA: flows out of Q₁'s collector into Q₂'s base; plus a tiny input current β_R · 0.9 from the emitter: therefore I_IH = 40 µA ✓ (made small on purpose).

**With V_i = 0.2 V:** emitter exit at 0.9 V: base at 0.9: Q₁ saturated, its collector at 0.3 V: Q₂ off ✓: output high. In this moment Q₁ sucks the charge out of Q₂'s base: that is why TTL is fast compared to DTL.

**Threshold:** when both exits are equal: V_i ≈ 0.7 V (with the output stage 1.4 V).

**Open input:** like high: Q₂ on. Never leave inputs open in practice: noise.

**Four regions of a transistor:** cut-off, active, saturation, reverse active ✓ this is the only common circuit that uses the last.
:::remember **Input high: Q₁ works backwards and turns Q₂ on.**
```

## CMOS

An NMOS switch closes when its gate is **high**. A PMOS switch closes when its gate is **low**. Put the PMOS on top and the NMOS below, and join both gates. Input 1: the lower one closes, output 0. Input 0: the upper one closes, output 1. It is an inverter, and **never** are both closed, so no current runs from the supply to ground.

For a NAND: below, two NMOS one behind the other. Above, the opposite arrangement: two PMOS side by side. **What is in series below is parallel above.** So exactly one of the two networks conducts.

![A CMOS NAND: series below, parallel above](fig:ad4-cmos)

**Where does the power go?** At each switching the load capacitance $C$ is charged to $V_{DD}$ and emptied again. From the supply comes $QV = CV_{DD}^2$ for each full cycle. So

```formula
$$P = CV_{DD}^2f$$
```

This is why a processor gets hot when it runs fast, and why the supply voltage has gone down from 5 V to about 1 V over the years: half the voltage is a quarter of the power.

```example Worked example 8: lower the voltage
A CMOS chip takes 10 W at 5 V and 100 MHz. What does it take at 3.3 V and 150 MHz?
:::given $\given{P_1 = 10\ \text{W}},\ \given{5 \to 3.3\ \text{V}},\ \given{100 \to 150\ \text{MHz}}$
:::find $P_2$
:::idea Only ratios: voltage squared, frequency once.
:::step Ratios.
$(3.3/5)^2 = 0.436$ and $1.5$
:::step Multiply.
$10\times0.436\times1.5$
:::answer $\ans{P_2 = 6.5\ \text{W}}$
:::more **A smaller bucket lifted less high:** the height counts twice, the number of trips once.

**Wrong turns**
- 10 · 0.66 · 1.5 = 9.9: V not squared.
- 10 · 0.436 = 4.4: frequency forgotten.
- 1/1.5.

**Why V²?** Each cycle fills C with CV² (half burns while filling, half while emptying): P = αCV²f ✓.

**C from the data:** 10/(25 · 10⁸) = 4 nF switched in each cycle.

**Same speed as before (100 MHz):** 4.4 W: more than half saved: this is why voltages went from 5 to 3.3, 1.8, 1.0 V in thirty years.

**The limit:** lower voltage → slower transistors, and leakage current grows: today a third of the power is lost while nothing happens.

**In your phone:** "dynamic voltage and frequency scaling": reading a page: low f and low V: P falls almost with f³.

**Energy per operation** ~ V² only.
:::remember **P ∝ V²f.**
```

## The reason behind each result

```remember
- **Parallel to ground NOR, series NAND:** who can pull the wire down?
- **ECL fastest:** no saturation, no stored charge. **Most power:** its current never stops.
- **CMOS no power at rest:** one of the two networks is always open.
- **$CV^2f$:** fill and empty a capacitor in each cycle.
- **No joined totem-poles:** two strong hands would pull against each other.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Fastest: ECL. Lowest power: CMOS. TTL basic gate: NAND.
- Fan-out, noise margin, propagation delay: the definitions.
- Open collector: wired-AND. Open TTL input: 1.
```

### What GATE asks

```remember
- The Boolean function of a transistor, NMOS or diode circuit.
- States of the transistors in a TTL inverter.
- Power with resistor pull-ups.
```

**Typical GATE-style question:** The fastest logic family, because its transistors never go into saturation, is (A) TTL (B) CMOS (C) ECL (D) RTL. Answer: (C)
