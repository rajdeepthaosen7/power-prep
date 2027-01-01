## The idea: an overflow in a water tank

A tank in the bathroom has an overflow pipe near the top. However much water comes in, the level never rises above this pipe. The surplus runs away. A **Zener diode** is such an overflow for voltage. When the voltage reaches $V_Z$, it lets just as much current run away as is needed to hold the level.

And one thing follows at once: if too little water comes in, the overflow is dry and the level falls. The same holds for the Zener, and this is the core of every design question.

## Zener diode

An ordinary diode in reverse blocks. But at some high voltage it gives way. There are two ways in which this happens.

- **Zener breakdown (below about 5 V).** Both sides are doped very heavily, so the depletion layer is very thin. A few volts over a very thin layer make a huge field. It tears electrons straight out of their bonds. When it is warm, they sit looser, so it happens earlier: $V_Z$ **falls** with temperature.
- **Avalanche breakdown (above about 6 V).** Lighter doping, a thicker layer. An electron runs through it, gets fast, hits an atom and knocks out another electron. Now two run, then four. When it is warm, the atoms shake more and the electron is stopped sooner, before it is fast enough. So a higher voltage is needed: $V_Z$ **rises** with temperature.

Near 5 to 6 V both are at work and the two effects cancel. This is why good reference diodes have about 5.6 V.

![Zener V-I characteristic: the reverse voltage stays near Vz over a wide range of current](fig:ad5-zener)

```remember
- Breakdown does not harm the diode. **Heat** does: keep $V_ZI_Z$ below the rated power.
- Below a small knee current $I_{ZK}$ it stops regulating.
- Forward, it is an ordinary diode with 0.7 V.
```

```example Worked example 1: a real Zener (GATE 2004)
A Zener has $V_Z = 3.3$ V and an inner resistance of 0.1 kΩ. The voltage across it is 3.5 V. Find its current.
:::given $\given{V_Z = 3.3\ \text{V}},\ \given{R_Z = 0.1\ \text{k}\Omega},\ \given{3.5\ \text{V}}$
:::find $I_Z$
:::idea A real Zener is a battery of $V_Z$ with a small resistor.
:::step What is left for the resistor.
$3.5 - 3.3 = 0.2$ V
:::step Ohm.
$0.2/0.1$
:::answer $\ans{I_Z = 2\ \text{mA}}$
:::more **A rubber floor:** it holds, but gives a little.

**Wrong turns**
- 3.5/0.1 = 35 mA.
- 0.2/100 Ω typed as 0.1: 2 A.
- Rest of the circuit worked through: time lost.

**Units:** V/kΩ = mA ✓.

**Reverse:** at 10 mA: 3.3 + 1 = 4.3 V: a poor regulator! Real R_Z: 5 to 30 Ω.

**What does R_Z do to regulation?** Ripple of the input is divided by R_s/R_Z: with 1 kΩ and 10 Ω: to 1%.

**Power:** 7 mW.

**3.3 V Zeners** are the true Zener effect (tunnel); above 6 V avalanche; around 5.6 V both, and the temperature drift is zero ✓ a well-known MCQ.

**Data given as "3.3 V at 5 mA":** first find the battery part: 3.3 − 5 · 0.1.
:::remember **Use the voltage across it. The rest of the circuit is not needed.**
```

## Zener shunt regulator

A resistor $R_s$ from the input, the Zener across the load.

![The shunt regulator: the resistor current is shared by Zener and load](fig:ad5-reg)

The voltage over $R_s$ is fixed as soon as the Zener works, so its current is fixed too. This current is **shared**. If the load takes more, the Zener gets less. The sum stays.

```formula
$$I_s = \frac{V_{in} - V_Z}{R_s} = I_Z + I_L$$
```

**The two worst cases.** There is a danger at each end.

1. **The overflow runs dry:** little comes in and much is taken. Lowest $V_{in}$, largest load. Here $I_Z$ must still be at least $I_{ZK}$.
2. **The overflow is flooded:** much comes in and nothing is taken. Highest $V_{in}$, no load. Here $V_ZI_Z$ must stay below the rated power.

```formula
$$R_s \le \frac{V_{in,min} - V_Z}{I_{ZK} + I_{L,max}}$$
$$R_s \ge \frac{V_{in,max} - V_Z}{I_{Z,max} + I_{L,min}}$$
```

**First test whether the Zener works at all.** Take it out in your mind. Would the voltage at its place be above $V_Z$? Only then does it break down.

```example Worked example 2: the series resistor
$V_{in}$ = 20 to 30 V, $I_L$ = 10 to 15 mA, $V_Z = 5$ V, $I_{ZK} = 0$. Find the largest $R_s$ and the Zener power then.
:::given $\given{20\text{ to }30\ \text{V}},\ \given{10\text{ to }15\ \text{mA}},\ \given{5\ \text{V}}$
:::find $R_s$, $P_Z$
:::idea Resistor from the dry end, power from the flooded end.
:::step Dry: 20 V and 15 mA.
$15/15\ \text{mA} = 1$ kΩ
:::step Flooded: 30 V and 10 mA. Resistor current.
$25/1 = 25$ mA
:::step Zener current and power.
$15$ mA, $5\times15$
:::answer $\ans{R_s = 1\ \text{k}\Omega,\ P_Z = 75\ \text{mW}}$
:::more **A canal and a mill:** enough water in the dry month, no flood in the wet one.

**Wrong turns**
- 25/10 = 2.5 kΩ: flood data for R: in the dry month the load gets only 6 mA.
- P = 5 · 25 = 125 mW: load current overlooked: if the load may be taken away, **this** is right: here it never falls below 10.
- 15/10.

**Table**

| V_in | I_L | I_R | I_Z |
|---|---|---|---|
| 20 | 15 | 15 | 0 |
| 20 | 10 | 15 | 5 |
| 30 | 15 | 25 | 10 |
| 30 | 10 | 25 | 15 ✓ |

**Resistor power:** 25 · 25 = 625 mW: far more than the Zener.

**Efficiency** at 30 V: 5 · 15/(30 · 25) = 10%: only for small currents.

**With knee 2 mA:** R = 15/17 = 882 Ω.

**Upper bound here, lower bound in the "save the Zener" example:** each condition gives one side.
:::remember **Two ends, two questions.**
```

```example Worked example 3: smallest load resistance (GATE 2013)
10 V feeds a 5 V Zener through 100 Ω. The knee current is 10 mA. Find the smallest $R_L$ and the power rating of the Zener.
:::given $\given{10\ \text{V}},\ \given{100\ \Omega},\ \given{I_{ZK} = 10\ \text{mA}}$
:::find $R_{L,min}$, $P_Z$
:::idea The resistor always brings the same current. Share it.
:::step Current through the resistor.
$5/100 = 50$ mA
:::step The Zener needs 10, so the load may take 40.
$R_L = 5/0.04 = 125\ \Omega$
:::step No load: all 50 mA go into the Zener.
$5\times50 = 250$ mW
:::answer $\ans{125\ \Omega,\ 250\ \text{mW}}$
:::more **A pocket with 50 rupees each day:** 10 are the Zener's wages, 40 may be spent.

**Wrong turns**
- 5/50 = 100 Ω: wages forgotten.
- 5 · 40 = 200 mW.
- 5 · 10 = 50 mW: that is its smallest.
- 10/100.

**What happens at 100 Ω?** Divider: just 5 V, Zener current 0: below its knee: regulation lost. At 50 Ω: 3.33 V.

**Test always:** voltage without the Zener ≥ V_Z? At 125 Ω: 10 · 125/225 = 5.56 ✓.

**Next standard Zener:** 0.4 or 0.5 W.

**If the input rises to 12 V:** I = 70 mA: no load: 350 mW.

**Load range:** 125 Ω to ∞ ✓: current 0 to 40.

**Same pair of questions** each year: "min R_L" ↔ "min Zener current"; "power" ↔ "no load".
:::remember **Full load for R, no load for the power.**
```

```example Worked example 4: input that changes (GATE 2021)
A 5 V, 2.5 W ideal Zener has $R_s = 6\ \Omega$ and an input of 6 to 8 V. Find the smallest $R_L$.
:::given $\given{6\text{ to }8\ \text{V}},\ \given{6\ \Omega},\ \given{2.5\ \text{W}}$
:::find $R_{L,min}$
:::idea Dry end: the lowest input.
:::step Current at 6 V.
$1/6 = 0.167$ A
:::step All of it to the load.
$5/0.167 = 30\ \Omega$
:::step Check the flooded end: 8 V, no load.
$3/6 = 0.5$ A, $2.5$ W: just allowed
:::answer $\ans{R_{L,min} = 30\ \Omega}$
:::more **The narrowest day decides what the family may spend.**

**Wrong turns**
- 8 V: 0.5 A: 10 Ω.
- 2.5 W used first: that only belongs to the flood end.
- 6/0.167 = 36.

**Second way:** divider at 6 V: 6R/(R + 6) = 5: R = 30 ✓.

**At 8 V with 30 Ω:** load 0.167, Zener 0.333 A: 1.67 W ✓.

**Is R_s well chosen?** Smallest allowed: 3/0.5 = 6 Ω ✓ just.

**Ideal Zener:** knee 0.

**The efficiency** at 6 V: 83%: good since the input is close to the output: the ratio V_o/V_in rules for every linear regulator ✓ example 7.

**If the load might be shorted:** Zener safe, but R_s: 64/6 = 10.7 W: burns.

**Which data are for which question?** Lowest V_in + largest load: R_L; highest V_in + no load: P_Z.
:::remember **R = V_Z over the smallest current that comes in.**
```

```example Worked example 5: saving the Zener (GATE 2014)
A bridge with a capacitor gets $20/\sqrt2$ V rms. $R_s$ feeds a 5 V, 1/4 W Zener and a load that may be anything. Find the smallest $R_s$.
:::given $\given{V_m = 20\ \text{V}},\ \given{5\ \text{V}},\ \given{0.25\ \text{W}}$
:::find $R_{s,min}$
:::idea Flooded end: no load.
:::step Allowed current.
$0.25/5 = 50$ mA
:::step Voltage over $R_s$: from the peak that the capacitor holds.
$20 - 5 = 15$ V
:::step Ohm.
$15/0.05$
:::answer $\ans{R_s = 300\ \Omega}$
:::more **Think of the lonely evening:** all guests are gone, and the host must eat everything.

**Wrong turns**
- 20/√2 = 14.1 V: 9.1/0.05 = 182 Ω: rms used: capacitor holds the **peak**.
- Load current taken off.
- 0.25/20.

**Power of R_s:** 15² /300 = 0.75 W: take 1 W.

**Largest load current** then: 50 mA: R_L ≥ 100 Ω for regulation. "May be anything" concerns the safety, not the regulation.

**With bridge drops 1.4 V:** 13.6/0.05 = 272 Ω.

**With mains +10%:** peak 22: 340 Ω: practice takes 390.

**The word "smallest R_s"** ↔ largest current ↔ flood ✓; "largest R_s" ↔ dry end.

**Better for larger currents:** put a transistor behind the Zener ✓ next example.
:::remember **"All values of R_L" means: think of no load.**
```

```formula
**Line regulation** $= \dfrac{\Delta V_o}{\Delta V_{in}}$

**Load regulation** $= \dfrac{V_{NL} - V_{FL}}{V_{FL}}\times100\ \%$
```

## Series regulator: let a transistor carry the load

The shunt regulator wastes current: at no load everything goes into the Zener. For amperes this is not possible. The new idea: let the Zener hold only the **base** of a transistor, which needs very little current. The emitter follows the base, 0.6 V lower, and delivers the large current.

![Series regulator: the Zener holds the base, the emitter follows](fig:ad5-series)

```formula
$$V_o = V_Z - V_{BE}$$
Power lost in the transistor $= (V_{in} - V_o)I_L$

$$\eta \approx \frac{V_o}{V_{in}}$$
```

The efficiency is just the ratio of the voltages, because the **same current** goes in and out. A linear regulator is like a tap that throttles: the rest becomes heat. This is why switching converters took over for higher power.

```example Worked example 6: heat in the transistor (GATE 2007)
$V_{in} = 10$ V, a 6.6 V Zener at the base, $V_{BE} = 0.6$ V, load 10 Ω. Find the power in the transistor.
:::given $\given{10\ \text{V}},\ \given{6.6\ \text{V}},\ \given{0.6\ \text{V}},\ \given{10\ \Omega}$
:::find $P_T$
:::idea Output, then current, then the voltage that is left over the transistor.
:::step Output and current.
$6$ V, $0.6$ A
:::step Over the transistor.
$10 - 6 = 4$ V
:::step Power.
$4\times0.6$
:::answer $\ans{P_T = 2.4\ \text{W}}$
:::more **A strong servant holds the voltage,** and sweats for it.

**Wrong turns**
- 6.6 V as the output: 0.66 A.
- 10 · 0.6 = 6 W: total from the source.
- 7.2 V.

**Balance:** 6 W in = 3.6 + 2.4 ✓.

**What has been gained?** Zener needs to give only the base current: 0.6/50 = 12 mA instead of 0.6 A.

**V_in = 12 V:** 3.6 W: each volt more is pure heat: 0.6 W.

**Heat sink:** 2.4 W without one: 60 °C/W · 2.4 = 144 °C above the room: dead. With a heat sink of 10 °C/W: 24 °C above it ✓.

**Smallest V_in:** about 6.6 + 1 to 2 V ("drop-out").

**Short circuit of the load:** 10 V and all the current: dies in ms: therefore current limiting: example 8.

**7805** is just this with an amplifier: error divided by thousands.
:::remember **3.6 W is the load. The transistor gets the rest.**
```

```example Worked example 7: efficiency (GATE 2026)
$V_{in} = 10$ V, base held at 5.4 V, $V_{BE} = 0.6$ V. Ignore the small currents. Find the highest efficiency.
:::given $\given{10\ \text{V}},\ \given{5.4\ \text{V}},\ \given{0.6\ \text{V}}$
:::find $\eta$
:::idea Same current: ratio of voltages.
:::step Output.
$5.4 - 0.6 = 4.8$ V
:::answer $\ans{\eta = 48\ \%}$
:::more **Twenty rupees for a ten-rupee meal:** the rest is thrown away.

**Wrong turns**
- 54%.
- 5.4 + 0.6 = 6 V: 60%: sign of V_BE.
- (4.8/10)² = 23%.

**Why just the ratio?** The same current goes in and out: P_o/P_in = V_oI/(V_inI) ✓.

**The rest** 52% is heat in the transistor.

**"Highest":** the base and Zener currents only make it worse.

**How to improve?** V_in nearer to V_o: 6 V: 80%; or a buck converter: 90 to 95% at any ratio ✓ PE chapter.

**When is linear still right?** Small power, quiet supply for sensors and audio: no switching noise.

**A phone's 1.8 V from 3.7:** linear 49%, buck 92%: hours of battery.

**Compare rectifier efficiency** (81.2%): other definition: dc power over ac power.
:::remember **Out over in, in volts.**
```

```example Worked example 8: is the Zener on at all? (GATE 2023)
25 V feeds the collector, and the base through 7 kΩ. The emitter goes through 10 Ω to the output, with 20 Ω to ground. A 5 V Zener lies from the base to the output. $\beta = 99$, $V_{BE} = 0$. Find the current in the 20 Ω.
:::given $\given{25\ \text{V}},\ \given{7\ \text{k}\Omega},\ \given{10\ \Omega},\ \given{20\ \Omega},\ \given{\beta = 99}$
:::find $I$
:::idea This is a current limiter: the Zener would open when the 10 Ω drops 5 V, that is at 500 mA. Test whether we ever get there.
:::step Zener off: base current through 7 kΩ and 30 Ω, the latter seen 100 times larger.
$I_B = 25/(7000 + 3000) = 2.5$ mA
:::step Emitter current.
$100\times2.5 = 250$ mA
:::step Test: drop over 10 Ω.
$2.5$ V, below 5: Zener off, right
:::answer $\ans{250\ \text{mA}}$
:::more **An emergency brake that has not yet been pulled:** test before you calculate with it.

**Wrong turns**
- 0.5 A: brake taken as active.
- 25/30 = 0.83 A: transistor saturated? Test: collector 25, base at 7.5: active ✓.
- 7000 + 30 without the factor 100.

**Finished:** test 2.5 V < 5 V: Zener off ✓: current in 20 Ω: 0.25 A.

**V_CE:** 25 − 7.5 = 17.5 V: active ✓; heat 4.3 W.

**When does the Zener open?** at 500 mA I_B must be 5 mA, but the base resistor could bring only (25 − 0.5 · 30)/7 kΩ = 1.43 mA: too little: with this base resistor the limit is never reached except at a short: load 0: I_B = 25/(7000 + 1000) = 3.1 mA: 0.31 A: still off.

**So the 7 kΩ itself is the limiter.** Lesson: GATE hides a part that does nothing: a test costs 10 seconds.

**Lift of a resistor by (β + 1)** ✓ from emitter to base.
:::remember **Never believe a Zener without a test.**
```

## Other special diodes
<!-- gate: skip -->

Each of them uses one small piece of what you already know about the junction.

- **LED:** when an electron falls into a hole, energy comes free. In silicon it becomes heat, in GaAs or GaN it becomes **light**. Works forward biased, 1.5 to 3.5 V. The larger the energy step, the bluer the light.
- **Photodiode:** the reverse. Light creates pairs in the depletion layer and the field sweeps them out. Works **reverse** biased. The current is proportional to the light.
- **Solar cell:** the same without a battery. It gives power itself.
- **Varactor:** a depletion layer between two conducting pieces is a **capacitor**. More reverse voltage makes the layer wider and the capacitance **smaller**. Used for tuning.
- **Schottky:** metal on n-silicon. Only electrons carry the current, no holes that must be cleared away. So it is **very fast**, and its drop is only about 0.3 V.
- **Tunnel diode:** doping so heavy that electrons slip straight through the thin wall. Between peak and valley the current **falls** while the voltage rises: **negative resistance**. Used in very fast oscillators.

```example Worked example 9: a varactor
A varactor has $C\propto1/\sqrt{V}$ (reverse voltage with the wall included). It has 40 pF at 4 V. What has it at 16 V?
:::given $\given{40\ \text{pF at}\ 4\ \text{V}}$
:::find $C$ at 16 V
:::idea Four times the voltage, twice the width.
:::step Ratio.
$\sqrt{4/16} = 1/2$
:::answer $\ans{C = 20\ \text{pF}}$
:::more **Pulling the plates of a capacitor apart by voltage.**

**Wrong turns**
- 10 pF: C ∝ 1/V.
- 80.
- 16/4 forgotten root.

**Why the root?** Abrupt junction: width ∝ √V; graded junction: cube root: 40/1.587 = 25.2 pF; "hyper-abrupt": even stronger than 1/V: for TV tuners ✓.

**With the wall given apart:** use V + 0.7: V = 3.3 and 15.3 V outside.

**Use:** tunes a radio without moving parts: f ∝ 1/√C ∝ V^¼: C halved → frequency × 1.41 ✓ a typical combined question.

**Always reversed:** no current, only charge.

**Not to be confused:** diffusion capacitance: in forward direction, much larger (nF), proportional to the current.

**It also explains** why each diode is slow: C_j must be charged; and why an SCR fires at high dv/dt.
:::remember **Wider layer, smaller capacitor.**
```

## The reason behind each result

```remember
- **Zener below 5 V: field tears electrons out. Above 6 V: avalanche.** Heat helps the first and hinders the second.
- **$I_s$ is fixed and shared:** its two ends have fixed voltages.
- **Dry end sets $R_s$ or $R_L$, flooded end sets the power.**
- **Linear regulator $\eta = V_o/V_{in}$:** the same current in and out.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- A Zener works in reverse breakdown, as a voltage regulator.
- Temperature sign of Zener and avalanche breakdown.
- Which special diode for what: LED forward, photodiode reverse, varactor as a capacitor, tunnel diode with negative resistance.
```

### What GATE asks

```remember
- Limits of $R_s$ and $R_L$, rating of the Zener.
- Loss and efficiency of a series regulator.
- Test whether the Zener is on.
```

**Typical GATE-style question:** A 10 V Zener is fed from 20 V through 500 Ω and the load draws 10 mA. The Zener current is (A) 20 mA (B) 10 mA (C) 30 mA (D) 0 mA. Answer: (B), because $I_s = 10/500 = 20$ mA and $20 - 10 = 10$ mA.
