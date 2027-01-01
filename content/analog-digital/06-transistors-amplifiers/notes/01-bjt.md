## The idea: a small stream opens a big gate

Think of a canal with a big gate. The gate is moved by a small side stream: a little more water there, and the gate opens wide. The energy of the big flow does not come from the small stream. It comes from the canal. The small stream only **commands**.

A transistor is this gate for current. A small base current commands a large collector current. The energy comes from the supply $V_{CC}$. Two uses follow:

- **Amplifier:** hold the gate half open and wiggle it.
- **Switch:** fully open or fully shut.

## BJT basics

### How it is built

Take two p-n junctions back to back: n-p-n. Three parts with three sizes, and the sizes are the whole secret.

- **Emitter:** very heavily doped. It has plenty of electrons to send.
- **Base:** very **thin** and lightly doped. Few holes live there.
- **Collector:** large, to get rid of the heat.

### What happens inside

Two batteries: base-emitter **forward**, collector-base **reverse**.

1. The forward bias lowers the wall between emitter and base. A crowd of electrons walks into the base.
2. In the base they should meet holes and vanish. But the base is thin and holes are few. Only about 1 in 100 meets one.
3. The other 99 reach the border of the collector. There the field of the reverse-biased junction pulls them over, as water falls over the edge of a waterfall.
4. The few holes that were used up must be delivered again from outside. **That is the base current.**

![Inside an npn transistor: 99 of 100 electrons fall through to the collector](fig:ad6-inside)

So the share that arrives is $\alpha\approx0.99$. The collector current is 99 parts, the base current 1 part, and the ratio of the two is $\beta = 99$.

```formula
$$I_E = I_C + I_B$$
$$\alpha = \frac{I_C}{I_E}$$
$$\beta = \frac{I_C}{I_B} = \frac{\alpha}{1 - \alpha}$$
$$\alpha = \frac{\beta}{1 + \beta}$$
$$I_E = (\beta + 1)I_B$$
```

**Why does $I_C$ hardly depend on the collector voltage?** Once the electrons reach the edge they fall over it, whether the waterfall is 2 m or 10 m high. So the collector acts as a **current source**. (A small dependence remains: more reverse voltage widens the depletion layer, the base gets thinner, and a few more electrons arrive. This is the **Early effect**.)

**Can two diodes soldered back to back do the same?** No. Between them is a long wire full of electrons. Nobody would get across as in the thin base.

```example Worked example 1: a small change in α, a large one in β
A transistor has $\alpha = 0.98$. Another has $\alpha = 0.99$. Find both $\beta$.
:::given $\given{\alpha = 0.98,\ 0.99}$
:::find $\beta$
:::idea $1 - \alpha$ is the part that gets lost. It halves.
:::step First.
$0.98/0.02 = 49$
:::step Second.
$0.99/0.01 = 99$
:::answer $\ans{49\ \text{and}\ 99}$
:::more **A postman who loses 2 letters in 100, and one who loses 1:** hardly different, unless you count the lost ones.

**Wrong turns**
- 0.98/0.99: difference of 1% believed.
- 1/0.02 = 50: this is β + 1.
- α = β/(β − 1).

**Three partners:** I_E : I_C : I_B = 1 : α : (1 − α) = (β + 1) : β : 1 ✓: with β = 49: 50 : 49 : 1.

**Backward:** α = β/(β + 1): β = 200: 0.995.

**What decides the loss?** Thin base, weakly doped: few electrons meet a hole on the way ✓. Emitter strongly doped: the current is made nearly only of electrons.

**Real spread:** a BC547 is sold with β from 110 to 800; and β grows by about 0.7% per °C ✓: so bias by a divider and R_E, where β falls out of the formula.

**I_CEO = (β + 1) I_CBO:** the small leakage is multiplied as well ✓ another use of the same number.
:::remember **This is why β differs so much from piece to piece.** A good circuit must not depend on it.
```

**The leakage.** The reverse junction leaks a little: $I_{CBO}$. It enters the base and is amplified like any base current. So

$$I_C = \beta I_B + (1 + \beta)I_{CBO}$$

It doubles for every 10 °C, and so a transistor can heat itself up: more heat, more leakage, more current, more heat. This is **thermal runaway**, and it is one reason why we need good biasing.

## Regions of operation

There are two junctions, each forward or reverse. That gives four cases.

| Region | BE junction | CB junction | Use |
|---|---|---|---|
| **Cut-off** | reverse | reverse | switch off |
| **Active** | forward | reverse | **amplifier** |
| **Saturation** | forward | **forward** | switch on, $V_{CE}\approx0.2$ V |
| Reverse active | reverse | forward | rare |

### What is saturation?

The base commands $\beta I_B$. But the current comes through $R_C$ from the supply, and the supply can push at most $(V_{CC} - 0.2)/R_C$ through it. If the base asks for more than this, it doesn't get it. The gate is wide open, but the canal has no more water. That is saturation.

```remember
**Test:** compute what the base **asks for**, $\beta I_B$, and what the collector circuit **can give**, $\dfrac{V_{CC} - 0.2}{R_C}$. **The smaller of the two is the real current.** If "can give" is smaller: saturated.
```

![BJT output characteristics with the dc load line and the Q point](fig:ad6-bjt)

**The load line.** $V_{CE} = V_{CC} - I_CR_C$ is a straight line in the picture of the curves. The transistor must obey its own curve and this line. So it sits where they cross: the **Q point**. More base current moves it up the line, until it hits the left wall (saturation).

```example Worked example 2: active or saturated?
$V_{CC} = 10$ V, $R_B = 100$ kΩ from 10 V, $R_C = 2$ kΩ, $\beta = 100$, $V_{BE} = 0.7$ V. Which region?
:::given $\given{10\ \text{V}},\ \given{100\ \text{k}\Omega},\ \given{2\ \text{k}\Omega},\ \given{\beta = 100}$
:::find region, $I_C$
:::idea Asks for, can give.
:::step Base current.
$9.3/100 = 93$ µA
:::step It asks for
$100\times93\ \mu\text{A} = 9.3$ mA
:::step The circuit can give
$9.8/2 = 4.9$ mA
:::answer $\ans{\text{saturated},\ I_C = 4.9\ \text{mA}}$
:::more **A customer orders 9 loaves, the baker has 5.**

**Wrong turns**
- 9.3 mA: then R_C would drop 18.6 V of 10: impossible ✓ the alarm bell.
- 10/2 = 5: V_CE,sat forgotten: small error.
- R_B current from 10 V without 0.7.

**In saturation:** I_C/I_B = 4.9/0.093 = 53: "forced β" ✓; V_BE about 0.8, V_CE 0.2: both junctions forward.

**Border:** R_B for just active: I_B = 49 µA: 190 kΩ; or R_C at most 1.05 kΩ ✓.

**Overdrive:** 9.3/4.9 = 1.9: for switches one wants 2 to 10: surely closed; but then it opens slowly (stored charge).

**Two uses:** amplifier: active, middle of the load line; switch: jumps between cut-off and saturation ✓.

**Heat:** 4.9 mA · 0.2 V = 1 mW: cool; in the middle (5 V, 2.5 mA) 12.5 mW.

**Fixed bias** like this depends fully on β.
:::remember **The smaller one wins.**
```

```example Worked example 3: with a Zener in the base (GATE 2011)
A 5 V Zener feeds the base through 1 kΩ and a diode. $R_C = 2.2$ kΩ on 12 V, $\beta = 30$. Drops 0.7 V each, $V_{CE,sat} = 0.2$ V. Find $I_C$.
:::given $\given{5\ \text{V}},\ \given{1\ \text{k}\Omega},\ \given{2.2\ \text{k}\Omega},\ \given{12\ \text{V}},\ \given{\beta = 30}$
:::find $I_C$
:::idea Base loop first, then the test.
:::step Base current: 5 V minus two drops.
$3.6/1 = 3.6$ mA
:::step Asks for.
$30\times3.6 = 108$ mA
:::step Can give.
$11.8/2.2 = 5.36$ mA
:::answer $\ans{I_C = 5.36\ \text{mA (saturated)}}$
:::more **The order 108, the stock 5.36.**

**Wrong turns**
- 108 mA.
- (5 − 0.7)/1 = 4.3: only one drop: the diode counts too.
- 12/2.2 = 5.45: V_CE,sat forgotten: option next door.
- 12 V in the base loop.

**Is the Zener alive?** It needs its own current from the series resistor: assumed "5 V" ✓.

**Overdrive:** 108/5.36 = 20: deeply saturated: with β = 30 one would need only 0.18 mA.

**Which R_C would leave it active?** (12 − 0.2)/108 mA = 109 Ω.

**Meaning:** a switch for a 12 V lamp or relay driven by 5 V logic ✓: then a diode across the relay coil must not be missing.

**The way to be safe:** always calculate both numbers, write the smaller. Ten seconds more, one mark saved.
:::remember **108 mA is the trap: β times without the test.**
```

```example Worked example 4: the largest collector resistor (GATE 2014)
5 V drives the base through 2 kΩ. The collector goes through $R_C$ to 5 V. $\beta = 100$. The transistor must stay active. Find the largest $R_C$.
:::given $\given{5\ \text{V}},\ \given{2\ \text{k}\Omega},\ \given{\beta = 100}$
:::find $R_{C,max}$
:::idea At the border both numbers are equal.
:::step Base current and collector current.
$4.3/2 = 2.15$ mA, $215$ mA
:::step The drop may be at most $5 - 0.2$.
$R_C = 4.8/0.215$
:::answer $\ans{R_C = 22.3\ \Omega}$
:::more **How far may the table be pushed until it touches the wall?**

**Wrong turns**
- 5/0.215 = 23.3: V_CE,sat neglected: look at the options.
- (5 − 0.7)/215 = 20 Ω: "V_CB = 0" as the border: used in some books ✓ (V_CE = 0.7): read what is given.
- 2.15 mA in place of 215.

**R_C = 22.3:** V_CE = 0.2: border; with 10 Ω: V_CE = 2.85 V: active ✓.

**Power then:** 2.85 · 0.215 = 0.61 W: a warm part.

**Smallest R_B for R_C = 1 kΩ:** I_C max 4.8 mA; I_B < 48 µA; R_B > 90 kΩ ✓ the twin question.

**Picture:** load lines through (5 V, 0) with different steepness; the point moves left along the curve I_B = 2.15 mA until the knee ✓.

**At high temperature** β grows: 22.3 Ω is then too much: leave a reserve.
:::remember **A large R_C drives it into saturation.**
```

```example Worked example 5: a second path at the base (GATE 2006)
$V_i = 5$ V goes through 15 kΩ to the base. From the base 100 kΩ lead to $-12$ V. $R_C = 2.2$ kΩ on 12 V, $\beta = 30$. Which region?
:::given $\given{5\ \text{V}},\ \given{15,\ 100\ \text{k}\Omega},\ \given{-12\ \text{V}},\ \given{\beta = 30}$
:::find region
:::idea The base sits at 0.7 V. Add up the currents at this node.
:::step In through 15 kΩ.
$4.3/15 = 0.287$ mA
:::step Away through 100 kΩ.
$12.7/100 = 0.127$ mA
:::step Left for the base; asks for.
$0.16$ mA, $4.8$ mA
:::step Can give.
$11.8/2.2 = 5.4$ mA: more than 4.8
:::answer $\ans{\text{active}}$
:::more **A bucket with an inlet and a leak:** only the difference fills the base.

**Wrong turns**
- 0.287 · 30 = 8.6 mA: "saturated": leak forgotten: the trap.
- 12/100 = 0.12.
- 11.3/100: sign of −12 V.

**Collector voltage:** 12 − 4.8 · 2.2 = 1.44 V: above 0.2 ✓ just active.

**What is the −12 V path for?** At V_i = 0 it pulls the base below zero: surely off, and it pulls the stored charge out: faster ✓: old RTL/DTL logic.

**With V_i = 0:** base at −12 · 15/115 = −1.57 V ✓ cut-off.

**Smallest V_i for saturation:** I_B = 5.36/30 = 0.179: input 0.306 mA: 4.59 + 0.7 = 5.3 V ✓: so 5 V is just short.

**By Thevenin:** 5 V and −12 V behind 13.04 kΩ: 2.78 V: (2.78 − 0.7)/13.04 = 0.16 ✓ second way.
:::remember **Kirchhoff at the base first.**
```

## Biasing

Biasing means: choose the resistors so that the Q point sits in the middle, and **stays there**. The enemies are $\beta$ (different in each piece) and heat.

### One tool for all: the emitter resistor seen from the base

The base loop contains $R_E$. But through $R_E$ flows $I_E = (\beta + 1)I_B$, not $I_B$. So its drop is $I_B(\beta + 1)R_E$. **Seen from the base, $R_E$ looks $(\beta + 1)$ times larger.**

```formula
$$I_B = \frac{V_{BB} - V_{BE}}{R_B + (\beta + 1)R_E}$$
```

And the other way round: **seen from the emitter, a base resistor looks $(\beta + 1)$ times smaller.** These two sentences solve half of all GATE questions on transistors.

### Fixed bias, and why it is bad

$R_B$ from the supply to the base, no $R_E$. $I_B$ is fixed, so $I_C = \beta I_B$ changes exactly as $\beta$ does. Replace the transistor and the Q point runs away.

### The cure: an emitter resistor

Suppose $I_C$ rises for some reason. Then the drop over $R_E$ rises and lifts the emitter. The base voltage is held. So $V_{BE}$ gets smaller, and the transistor closes a little. **The circuit corrects itself.** This is negative feedback.

To hold the base voltage, use a **voltage divider**. If the divider current is much larger than $I_B$:

$$V_B = V_{CC}\frac{R_2}{R_1 + R_2}$$
$$V_E = V_B - 0.7$$
$$I_E = \frac{V_E}{R_E}$$

$\beta$ does not appear at all! If the divider is weak, use its Thevenin source and the formula above.

![Voltage-divider bias: the base is held, the emitter resistor corrects](fig:ad6-bias)

**Stability factor.** Differentiate $I_C = \beta I_B + (1 + \beta)I_{CO}$ with respect to $I_C$: $1 = \beta\dfrac{dI_B}{dI_C} + \dfrac{1 + \beta}{S}$. In the divider circuit the base loop gives $\dfrac{dI_B}{dI_C} = -\dfrac{R_E}{R_B + R_E}$. So

```formula
$$S = \frac{dI_C}{dI_{CO}} = \frac{1 + \beta}{1 + \beta\dfrac{R_E}{R_B + R_E}}$$
Fixed bias ($R_E = 0$): $S = 1 + \beta$, bad. Large $R_E$, small $R_B$: $S\to1$, best.
```

```example Worked example 6: base resistor and emitter resistor (GATE 2003)
4 V feeds the base through 33 kΩ. $R_E = 3.3$ kΩ, $h_{FE} = 99$, $V_{BE} = 0.7$ V. Find $I_C$.
:::given $\given{4\ \text{V}},\ \given{33\ \text{k}\Omega},\ \given{3.3\ \text{k}\Omega},\ \given{\beta + 1 = 100}$
:::find $I_C$
:::idea Look from the emitter: 33 kΩ looks like 0.33 kΩ.
:::step Loop from the emitter's point of view.
$I_E = 3.3/(3.3 + 0.33)$
:::step $I_C$ is almost the same.
$\approx I_E$
:::answer $\ans{I_C\approx\dfrac{3.3}{3.63} = 0.91\ \text{mA}}$
:::more **A strong man holds a rope; at the other end one feels only a hundredth of his arm.**

**Wrong turns**
- 3.3/36.3 = 0.091: added without ÷ 100.
- 4/3.63.
- 99 · 0.1 = 9.9.

**The other view:** from the base R_E looks like 330 kΩ: I_B = 3.3/363 = 9.09 µA; × 99 = 0.90 ✓ the same.

**How good is the bias?** β from 99 to 200: 0.33 → 0.16: I = 0.95 mA: +5% for double β ✓: rule: R_B/(β + 1) ≪ R_E.

**h_FE** = dc current gain β; h_fe for small signals: nearly equal.

**Is it active?** Needs V_CC and R_C: V_E = 3 V: collector must be above 3.2.

**Temperature:** V_BE falls 2 mV per °C: 50 °C: 0.1 V: 3% ✓: so V_E should be 2 to 3 V: just as here.
:::remember **Base to emitter: divide by β + 1.**
```

```example Worked example 7: a weak divider (GATE 2024)
$R_1 = 100$ kΩ, $R_2 = 50$ kΩ, $R_C = 2$ kΩ, $R_E = 1$ kΩ, 12 V, $\beta = 100$. Find $I_C$ and $V_{CE}$.
:::given $\given{100,\ 50\ \text{k}\Omega},\ \given{2,\ 1\ \text{k}\Omega},\ \given{12\ \text{V}}$
:::find $I_C$, $V_{CE}$
:::idea The divider is weak, so take Thevenin.
:::step Thevenin source.
$4$ V behind $100\parallel50 = 33.3$ kΩ
:::step Base current.
$3.3/(33.3 + 101) = 24.6$ µA
:::step Collector current.
$2.46$ mA
:::step Voltage left over.
$12 - 2.46\times2 - 2.48\times1$
:::answer $\ans{I_C = 2.46\ \text{mA},\ V_{CE} = 4.6\ \text{V}}$
:::more **A shop window price that falls as soon as you buy:** the divider gives in when the base takes current.

**Wrong turns**
- 4 − 0.7 = 3.3 V → 3.3 mA: V_CE = 2.1.
- 150 kΩ as source resistance.
- V_CE = 12 − 2.46 · 2.
- 100 in place of 101 for R_E: 24.76: fine.

**The base really stands at** 4 − 0.82 = 3.18 V ✓.

**Rule for a stiff divider:** R_Th < 0.1(β + 1)R_E = 10 kΩ: here 33: weak.

**With 10 and 5 kΩ:** I_B = 3.3/104.3 = 31.6 µA: 3.16 mA ✓ near 3.3.

**β = 200:** 3.3/234.3: 14.1 µA: 2.82 mA: +15%.

**Check of the region:** V_C = 7.08, V_B = 3.18: collector junction reversed ✓.

**dc load line:** 12 V and 4 mA: point 4.6 V, 2.46 mA: a bit left of the middle.

**Gain with C_E:** 2.46/25 · 2000 = 197.
:::remember **Without Thevenin you get 3.3 mA: wrong.**
```

```example Worked example 8: collector feedback (GATE 2015)
$R_C$ goes from 15 V to the collector, $R_B$ from the collector to the base. The emitter is grounded. $\beta = 75$, $V_C = 9$ V. Find $R_B/R_C$.
:::given $\given{15\ \text{V}},\ \given{V_C = 9\ \text{V}},\ \given{\beta = 75}$
:::find $R_B/R_C$
:::idea Through $R_C$ flow both currents, $76I_B$. Through $R_B$ only $I_B$.
:::step Drop over $R_C$.
$6 = 76I_BR_C$
:::step Drop over $R_B$.
$9 - 0.7 = 8.3 = I_BR_B$
:::step Divide.
$R_B/R_C = 8.3\times76/6$
:::answer $\ans{105}$
:::more **A thermostat made of one resistor.**

**Wrong turns**
- 75 in place of 76: 103.75.
- R_B gets 9 V: 114.
- I_C through R_C only.

**Numbers for feeling:** R_C = 2 kΩ: 3 mA; I_B = 39.5 µA; R_B = 210 kΩ ✓.

**Always active?** Yes: V_C = V_B + something: never saturated ✓ MCQ: "collector feedback cannot saturate".

**β = 150 with the same resistors:** 14.3 = I_B(151 · 2 + 210): 27.9 µA; I_C = 4.2 mA; V_C = 6.6 V: +42% for double β; fixed bias would give +100% ✓.

**For signals** the same resistor lowers gain and input resistance (Miller): 210 kΩ/A_v.

**Remedy:** split R_B and ground the middle with a capacitor: dc feedback stays, ac disappears ✓.

**Formula:** I_B = (V_CC − V_BE)/(R_B + (β + 1)R_C).
:::remember **R_C carries β + 1 parts here.** It corrects itself too: more $I_C$, lower $V_C$, less $I_B$.
```

```example Worked example 9: a pnp from the top (GATE 2021)
A pnp has $R_E = 1.2$ kΩ from 12 V to the emitter and $R_C = 3.3$ kΩ from the collector to ground. $R_1 = 4.7$ kΩ from 12 V to the base, $R_2$ from the base to ground. $\beta = 100$. $R_C$ shall drop 5 V. Find $R_2$.
:::given $\given{V_{RC} = 5\ \text{V}},\ \given{\beta = 100}$, a pnp: all currents turned round
:::find $R_2$
:::idea Start where you know something, and climb: collector, emitter, base.
:::step Collector and emitter current.
$5/3.3 = 1.515$ mA, $1.53$ mA
:::step Emitter and base voltage.
$12 - 1.84 = 10.16$ V, $10.16 - 0.7 = 9.46$ V
:::step Current of $R_1$; the base of a pnp gives its current **out**.
$2.54/4.7 = 0.540$ mA, $+0.015$ mA
:::step Ohm for $R_2$.
$9.46/0.555$
:::answer $\ans{R_2 = 17.06\ \text{k}\Omega}$
:::more **The same house seen upside down:** the emitter lives in the attic.

**Wrong turns**
- Base 0.7 V **above** the emitter.
- Base current subtracted from R₁'s: 0.525.
- 12 · R₂/(R₁ + R₂) without base current: 17.5: near.
- I_E = I_C: fine here.

**Finish:** R₂ = 9.46/0.555 = 17.0 kΩ ✓.

**V_EC** = 10.16 − 5 = 5.16 V: active ✓: always check.

**Sign rule for pnp:** arrow into the base; currents: in at E, out at B and C ✓.

**A mirror trick:** turn all voltages: measure from +12 downward: base 2.54, emitter 1.84: then it is an ordinary npn circuit with R₂ as the "upper" resistor ✓.

**Where pnp?** As a high-side switch: car lamps; second half of push-pull.

**Accuracy:** answer range 16.5 to 17.5 or so: 0.7 V and β matter little.
:::remember **pnp: the same with everything upside down.**
```

## Current mirror

Two equal transistors with their bases joined and their emitters joined have the same $V_{BE}$. Same transistor, same $V_{BE}$: **same current**. Now let a resistor set the current in the first one (collector joined to base, so that it works as a diode). The second one copies it, whatever is connected to its collector.

![Current mirror: the left side sets the current, the right side copies it](fig:ad6-mirror)

```example Worked example 10: count the junctions (GATE 2004 and 2008)
Emitters at $-5$ V. The left collector, joined to its base, goes through 1 kΩ to ground. (a) Find the current on the right. (b) Now a diode is added in series with the 1 kΩ.
:::given $\given{5\ \text{V}},\ \given{1\ \text{k}\Omega}$, drops 0.7 V
:::find $I$
:::idea Only the left side decides.
:::step (a) One junction in the path.
$(5 - 0.7)/1 = 4.3$ mA
:::step (b) Two junctions.
$(5 - 1.4)/1 = 3.6$ mA
:::answer $\ans{4.3\ \text{mA},\ 3.6\ \text{mA}}$
:::more **Twins:** what one does, the other copies, because they feel the same push.

**Wrong turns**
- 5 mA: no drop.
- Right side calculated with its own resistor.
- In (b) the diode thought to change only the left side: right copies: both 3.6 ✓.

**Why equal?** Same V_BE, same transistor: I = I_S e^(V_BE/V_T) ✓.

**With base currents counted:** I_right = I/(1 + 2/β): β = 100: 4.22 mA: 2% less.

**Where is the limit?** Right collector must stay 0.2 V above −5 V: then it is a current source ✓ with high resistance.

**Different sizes:** double area: double current: how chips make all their currents from one resistor.

**Temperature:** the twins must have the same: on one chip; two loose transistors would run away from each other ✓.

**Next step:** example 11: a resistor under the right one.
:::remember **The voltage at the right collector does not matter.**
```

```example Worked example 11: a very small current (GATE 2017)
The left transistor carries 1 mA. The right one has a resistor $R$ in its emitter and shall carry 1 µA. $V_T = 25$ mV. Find $R$.
:::given $\given{1\ \text{mA}},\ \given{1\ \mu\text{A}},\ \given{V_T = 25\ \text{mV}}$
:::find $R$
:::idea $R$ takes the difference of the two $V_{BE}$. From $I = I_Se^{V/V_T}$ this is $V_T\ln(I_1/I_2)$.
:::step Difference.
$25\ln1000 = 172.7$ mV
:::step Ohm with 1 µA.
$172.7\ \text{mV}/1\ \mu\text{A}$
:::answer $\ans{R = 172.7\ \text{k}\Omega}$
:::more **A thousandth of the current for only 173 mV less.**

**Wrong turns**
- log to base 10: 75 mV: 75 kΩ.
- ln(1/1000) negative.
- 1 mA used in Ohm's law.

**Rule:** factor 10 in current ↔ 57.6 mV (V_T = 25) or 60 mV ✓: 3 decades: 173.

**Without this trick:** 1 µA from 10 V needs 9.3 MΩ: too large for a chip; now a few kΩ for the 1 mA side and 173 kΩ ✓.

**Bonus:** the resistor in the emitter gives feedback: very high output resistance.

**For 10 µA:** 25 ln 100/10 µ = 11.5 kΩ ✓.

**Backward (R given, current sought):** cannot be solved directly: try: guess, put in, repeat.

**Same logarithm:** thermometers: two different currents: ΔV_BE = (kT/q) ln n: proportional to absolute temperature ✓ sensor in every processor.
:::remember **This is the Widlar source: small currents without giant resistors.**
```

## Small-signal amplifier

The full lesson is the next one, "How a transistor amplifies". In short:

```formula
$$g_m = \frac{I_C}{V_T}, \qquad r_\pi = \frac{\beta}{g_m}, \qquad A_v = -g_mR_C$$
With $R_E$ not bypassed: $A_v\approx-\dfrac{R_C}{R_E}$.
```

## Gain in decibels

Also in the next lesson. Power: $10\log(P_2/P_1)$. Voltage: $20\log(V_2/V_1)$. Stages in a row: add the decibels.

## The reason behind each result

```remember
- **$\beta$ is large:** the base is thin and has few holes.
- **Collector = current source:** whoever reaches the edge falls over it.
- **Saturation:** the base asks for more than $R_C$ lets through.
- **$R_E$ stabilises:** more current lifts the emitter and closes the transistor a little.
- **Mirror:** same $V_{BE}$, same current.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $\alpha$ and $\beta$, and one from the other.
- Bias of the two junctions in each region.
- The most stable bias: voltage divider.
```

### What GATE asks

```remember
- Region of operation, with the test.
- Q point, or a resistor for a wanted Q point.
- Current mirrors.
```

**Typical GATE-style question:** A transistor has β = 99. Its α is (A) 0.99 (B) 0.9 (C) 1.01 (D) 0.5. Answer: (A)
