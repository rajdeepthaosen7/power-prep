The best PMMC movement is a sensitive little thing. One milliampere swings it to full scale. So how does the same movement read 100 A in a workshop, or 500 V on a panel? We never let the full current or the full voltage touch it. We give it a small, exactly known **share**, and print the big number on the scale.

## The basic meter

A movement is described by two numbers: the current for **full-scale deflection** $I_m$ (say 1 mA) and the coil's resistance $R_m$ (say 100 Ω). At full scale the voltage across it is $1\ \text{mA} \times 100\ \Omega = 0.1$ V. So by itself it is a 1 mA ammeter, or a 0.1 V voltmeter. Not very useful, until we add one resistor.

- Too much **current**? Give the extra current a side road, **in parallel**. The road must be easy, so its resistance is **low**. This is the **shunt**.
- Too much **voltage**? Make something else drop the extra volts, **in series**. Its resistance is **high**. This is the **multiplier**.

## Ammeter: the shunt

![Ammeter with a shunt: the line current I divides into the meter current Im (through Rm) and the shunt current Ish (through Rsh)](fig:me1-shunt)

Think of a river in flood and a narrow canal beside it. Most of the water takes the river, and a fixed small part takes the canal, where we measure it. Here the river is the shunt and the canal is the meter.

You need only one idea to get every formula: the two are in **parallel**, so they have the **same voltage**.

```formula
Meter and shunt are in parallel, so they have the same voltage:
$$I_mR_m = I_{sh}R_{sh} = (I - I_m)R_{sh}$$
$$R_{sh} = \frac{I_mR_m}{I - I_m} = \frac{R_m}{m - 1},\qquad m = \frac{I}{I_m}\ \text{(multiplying power)}$$
- **Multiplying power** $m = 1 + \dfrac{R_m}{R_{sh}}$.
- Shunts are made of **manganin** (resistance almost independent of temperature).
- Combined resistance of the ammeter $= R_m \parallel R_{sh} = \dfrac{I_mR_m}{I}$ = (full-scale voltage)/(new full-scale current).
```

```example Worked example 1: extending an ammeter
An ammeter has a range 0–5 A and internal resistance 0.2 Ω. What must be added to extend the range to 0–25 A?
:::given $\given{I_m = 5}$ A, $\given{R_m = 0.2\ \Omega}$, $\given{I = 25}$ A
:::find $R_{sh}$
:::idea The meter can only bear 5 A. The other 20 A need a side road next to it.
:::step Multiplying power.
$m = 25/5 = 5$
:::step Shunt. $\fx{R_{sh} = R_m/(m - 1)}$
$0.2/(5 - 1) = 0.2/4 = 0.05\ \Omega$
:::answer $\ans{0.05\ \Omega\ \text{in parallel}}$
Check: at 25 A the shunt takes 20 A; $20 \times 0.05 = 1$ V $= 5 \times 0.2$ V across the meter. ✓
:::more **A bypass road:** the town (meter) can take 5 cars a minute; 25 come: 20 must go round.

**Wrong turns**
- $\dfrac{0.2}{5} = 0.04$: 1 forgotten.
- In series: that makes a voltmeter.
- $0.2\times5 = 1\ \Omega$.

**By voltage:** 5 × 0.2 = 1 V; 20 A: 1/20 = 0.05 ✓: often quicker than the formula.

**Loss in the shunt:** 20 W: so shunts are built open, of manganin (resistance does not change with heat).

**Temperature trouble:** the copper coil warms and changes, the manganin shunt not: the division shifts. Cure: a manganin resistor in series with the coil (swamping).

**New total resistance:** 0.04 Ω: m times less than before: an ammeter should disturb as little as possible.
:::remember **R_sh = R_m/(m − 1).**
```

```example Worked example 2: shunt from the full-scale voltage drop
A 0–50 A moving-coil ammeter has a voltage drop of 0.1 V at full scale. Find the external shunt for 0–500 A, in milliohms.
:::given $\given{I_m = 50}$ A at $\given{0.1}$ V, new range $\given{500}$ A
:::find $R_{sh}$
:::idea The full-scale drop is the same for meter and shunt. So divide it by what the shunt must carry.
:::step Meter resistance.
$R_m = 0.1/50 = 0.002\ \Omega = 2$ mΩ
:::step Multiplying power.
$m = 500/50 = 10$
:::step Shunt.
$R_{sh} = 2/(10 - 1) = 2/9 \approx 0.222$ mΩ
:::answer $\ans{\approx 0.22\ \text{m}\Omega}$
Quick way: the shunt carries $500 - 50 = 450$ A at 0.1 V, so $R_{sh} = 0.1/450$.
:::more **75 mV and 100 mV:** shunts are sold with a standard drop: "500 A / 75 mV": the instrument is then just a millivoltmeter. The question uses this language.

**Wrong turns**
- 0.1/500 = 0.2 mΩ: it carries 450, not 500: a small but typical slip.
- mΩ and µΩ: 0.22 mΩ = 222 µΩ.

**Power:** 450 × 0.1 = 45 W.

**Why four terminals?** With 0.2 mΩ the contact of the bolts would count as much as the shunt itself. So the current goes in at the big outer bolts, the voltage is taken at two inner points.

**On ac** one does not use shunts for large currents but current transformers: they separate from the high voltage and lose less.
:::remember **R_sh = drop/(I − I_m).**
```

```example Worked example 3: two ammeters in parallel
Two ammeters are in parallel: one 10 A full scale with 0.01 Ω, the other 15 A full scale with 0.005 Ω. What is the largest total current without either going off scale?
:::given A: $\given{10}$ A, $\given{0.01\ \Omega}$; B: $\given{15}$ A, $\given{0.005\ \Omega}$
:::find maximum total current
:::idea Both have the same voltage. The one that is full first sets the limit.
:::step Full-scale voltage of A.
$10 \times 0.01 = 0.1$ V
:::step Full-scale voltage of B.
$15 \times 0.005 = 0.075$ V
:::step Same voltage across both, so the smaller one (0.075 V) is the limit. Current in A at 0.075 V.
$0.075/0.01 = 7.5$ A
:::step Current in B (full scale).
$15$ A
:::step Total.
$7.5 + 15 = 22.5$ A
:::answer $\ans{22.5\ \text{A}}$
:::more **Two buckets filled from one pipe:** both levels rise together; the lower one spills first.

**Wrong turns**
- 25 A: both full.
- Limit from A: at 0.1 V B would carry 20 A: over its scale.

**Without voltages:** currents in inverse ratio of the resistances: B : A = 2 : 1. B full at 15: A 7.5 ✓.

**How could one use both fully?** They must have the same full-scale voltage: put 0.00167 Ω more in series with B: total 25 A.

**The same with transformers in parallel:** the one with the smaller per-unit impedance is full first and sets the limit: exactly this calculation. And with cables, batteries, generators: a pattern worth keeping.
:::remember **Take the smaller full-scale voltage.**
```

### Shunt for ac (moving-iron ammeters)

A moving-iron coil has inductance as well as resistance. If the shunt were a plain resistor, the coil's reactance would grow with frequency, the coil would take a smaller share, and the meter would read low. For the current to divide in the **same ratio at every frequency**, the shunt must have the **same time constant** as the meter: $\dfrac{L_{sh}}{R_{sh}} = \dfrac{L_m}{R_m}$.

```example Worked example 4: shunt coil for a moving-iron ammeter
A 0–1 A MI ammeter has 50 mΩ and 0.1 mH. A shunt coil extends it to 0–10 A at all frequencies. Find the shunt's time constant and resistance.
:::given $\given{R_m = 0.05\ \Omega}$, $\given{L_m = 0.1}$ mH, $\given{m = 10}$
:::find $L_{sh}/R_{sh}$ and $R_{sh}$
:::idea For the split to stay the same at every frequency, coil and shunt must have the same L/R.
:::step Meter time constant.
$L_m/R_m = 0.1 \times 10^{-3}/0.05 = 2 \times 10^{-3}$ s $= 2$ ms
:::step Shunt resistance.
$R_{sh} = 50/(10 - 1) = 50/9 \approx 5.55$ mΩ
:::answer $\ans{2\ \text{ms},\ 5.55\ \text{m}\Omega}$
:::more **Why does the frequency matter?** At high frequency the coil's inductance blocks: more current takes the shunt: the meter reads low. If both have the same $L/R$, both block alike: the share stays 1 : 9.

**Wrong turns**
- Time constant "larger, since it is outside": must be **equal**.
- L of the shunt: $5.55\times10^{-3}\times2\times10^{-3} = 11$ µH: also $L_m/9$ ✓.

**Check at 50 Hz:** meter: $0.05 + j0.0314$; shunt: $0.00555 + j0.0035$: ratio 9 for both parts ✓.

**The same trick** is found in the oscilloscope probe (equal RC), in the compensated divider, in meters for several frequencies: "equal time constants → the division does not depend on frequency."

**In practice** MI ammeters are rather extended by current transformers.
:::remember **Equal time constants.**
```

## Voltmeter: the multiplier

A PMMC of 0.1 V cannot be put across 100 V. So we let a big resistor in series take the other 99.9 V. The current is the same in both, and the needle still needs exactly $I_m$ for full scale.

![Voltmeter: a high series resistance (multiplier) in series with the meter](fig:me1-multiplier)

```formula
For full scale at voltage $V$ the meter current must be $I_m$:
$$V = I_m(R_m + R_{se})\quad\Rightarrow\quad R_{se} = \frac{V}{I_m} - R_m$$
- Multiplying factor $m = \dfrac{V}{v}$ ($v = I_mR_m$, the meter's own full-scale voltage): $R_{se} = (m - 1)R_m$.
- The multiplier is a **high resistance in series**.
```

```example Worked example 5: series resistance for a voltmeter
A moving-coil instrument of 10 Ω gives full scale at 10 mA. Find the series resistance to read up to 100 V.
:::given $\given{R_m = 10\ \Omega}$, $\given{I_m = 0.01}$ A, $\given{V = 100}$ V
:::find $R_{se}$
:::idea At full scale only 10 mA may flow. So make the total large enough.
:::step Total resistance needed.
$100/0.01 = 10\,000\ \Omega$
:::step Subtract the coil.
$10\,000 - 10 = 9990\ \Omega$
:::answer $\ans{9990\ \Omega}$
:::more **From ammeter to voltmeter:** 10 mA is the only thing that the coil understands. A resistor turns 100 V into 10 mA.

**Wrong turns**
- 10 000: the coil's 10 Ω forgotten (0.1% error: unimportant here, important on low ranges: for 1 V: 90, not 100).
- In parallel.

**Several ranges:** 10 V: 990 Ω; 50 V: 4990; 100 V: 9990: or a chain: 990 + 4000 + 5000.

**Sensitivity:** $\dfrac{1}{0.01} = 100\ \Omega$/V: poor: a good multimeter has 20 000 (50 µA movement).

**Power taken:** 100 V × 10 mA = 1 W: from a weak circuit too much: the voltage would break down. So: the smaller the full-scale current, the better the voltmeter.
:::remember **R_se = V/I_m − R_m.**
```

## Sensitivity of a voltmeter: ohms per volt

A 100 µA movement needs 10 kΩ in total for a 1 V range, 100 kΩ for 10 V and 1 MΩ for 100 V. Do you see the pattern? It is always **10 kΩ for each volt** of the range. This number belongs to the movement, not to the range, so makers print it on the dial. More ohms per volt means less current taken, so the meter disturbs the circuit less.

```formula
- **Sensitivity** $S = \dfrac{1}{I_m}$ ohms per volt (Ω/V). A 100 μA movement: $S = 1/(100 \times 10^{-6}) = 10\,000$ Ω/V $= 10$ kΩ/V, **on every range**.
- Total resistance of the voltmeter on a range $V_{range}$: $R_V = S \times V_{range}$.
- Current through the voltmeter at any reading: $I = \dfrac{\text{reading}}{R_V}$; at full scale it is always $I_m = 1/S$.
```

```example Worked example 6: current at half scale
A dc voltmeter has a sensitivity of 1000 Ω/V. It measures half full scale on the 100 V range. Find its current.
:::given $\given{S = 1000}$ Ω/V, range $\given{100}$ V, reading $\given{50}$ V
:::find current
:::idea Ω per volt times the range gives the resistance. Then Ohm.
:::step Resistance on this range.
$1000 \times 100 = 100\,000\ \Omega$
:::step Current at 50 V.
$50/100\,000 = 0.5 \times 10^{-3}$ A
:::answer $\ans{0.5\ \text{mA}}$
Full scale would be $1/1000$ A $= 1$ mA; half scale is half of it.
:::more **What does "1000 Ω/V" say?** It is a disguise for the full-scale current: 1 V over 1000 Ω = 1 mA.

**Wrong turns**
- R = 1000 × 50: the resistance belongs to the **range**, not to the reading: it stays 100 kΩ wherever the needle stands.
- 1 mA.

**At a quarter of the scale:** 0.25 mA.

**On the 10 V range:** 10 kΩ: it loads a circuit ten times more than on 100 V. So if you measure the same point on two ranges and get different values, the meter disturbs the circuit: a practical test.

**Digital meters:** always about 10 MΩ on every range: therefore no Ω/V in their data.
:::remember **Full-scale current = 1/(Ω/V).**
```

### Voltmeters in series

Two voltmeters in series share the voltage in proportion to their **resistances** (not their ranges).

```example Worked example 7: 500 V voltmeters in series
Two 500 V full-scale voltmeters, $V_1$ of 200 kΩ/V and $V_2$ of 250 kΩ/V, are in series across 900 V. Find their readings.
:::given $\given{S_1 = 200}$ kΩ/V, $\given{S_2 = 250}$ kΩ/V, range $\given{500}$ V, total $\given{900}$ V
:::find readings
:::idea In series the voltage splits like the resistances.
:::step Resistances.
$R_1 = 200 \times 500 = 100\,000$ kΩ; $R_2 = 250 \times 500 = 125\,000$ kΩ
:::step Total.
$100\,000 + 125\,000 = 225\,000$ kΩ
:::step $V_1$ share.
$900 \times 100/225 = 400$ V
:::step $V_2$ share.
$900 \times 125/225 = 500$ V
:::answer $\ans{V_1 = 400\ \text{V},\ V_2 = 500\ \text{V}}$
$V_2$ is just at full scale. The largest safe total is when the higher-resistance meter reaches full scale.
:::more **Both carry the same current:** each is full at $\dfrac{1}{S}$: V₁ at 5 µA, V₂ at 4 µA. So V₂ is full first: at 4 µA: 400 + 500 = 900 V ✓: just the question's number.

**Wrong turns**
- 450 V each.
- 1000 V as the largest allowed voltage: at 1000 V, V₂ would have 556: off the scale.

**The rule:** in series the meter with the **higher** Ω/V gets more voltage: it is the more delicate one.

**Compare with capacitors** in series with different ratings: smallest charge decides; here the smallest full-scale current decides.

**How to use both fully:** a resistor of 500 MΩ beside V₂: it then takes 1 µA: V₂ has 500 V at 5 µA in all: total 1000 V.
:::remember **V₁ : V₂ = R₁ : R₂. Watch the full scale of each.**
```

## Loading effect of a voltmeter

Lesson 1 told the story of the thermometer that cools the tea. Here are the numbers. A voltmeter across a high-resistance part of a circuit takes current and lowers the voltage there. The rule: the voltmeter's resistance must be **much larger** than the resistance it is connected across (as seen from its terminals).

```example Worked example 8: voltmeter loading
Two 100 kΩ resistors are in series across 100 V. A 10 kΩ/V voltmeter on its 50 V range is connected across one of them. What does it read?
:::given $\given{100\ \text{k}\Omega}$ + $\given{100\ \text{k}\Omega}$ on $\given{100}$ V; meter $\given{10 \times 50 = 500\ \text{k}\Omega}$
:::find reading
:::idea The meter is itself a resistor beside the one it measures, and pulls the voltage down.
:::step True voltage (no meter).
$100/2 = 50$ V
:::step Meter in parallel with the lower 100 kΩ. $\fx{R_p = R_1R_2/(R_1 + R_2)}$
$\dfrac{100 \times 500}{600} = 83.3\ \text{k}\Omega$
:::step Divider with the upper 100 kΩ.
$100 \times \dfrac{83.3}{100 + 83.3} = 100 \times \dfrac{83.3}{183.3}$
:::step Work out ($83.3/183.3 \approx 0.4545$).
$\approx 45.5$ V
:::answer $\ans{45.5\ \text{V instead of 50 V (9 \% low)}}$
A higher Ω/V meter (or an electronic voltmeter) loads the circuit less.
:::more **The curious guest:** by looking he changes what he looks at: he takes a little current himself.

**Thevenin makes it short:** seen from the measuring point: 50 V behind 50 kΩ (100 ∥ 100). Meter 500 kΩ: $50\times\dfrac{500}{550} = 45.45$ ✓: one line. Error = $-\dfrac{R_{th}}{R_{th} + R_m} = -\dfrac{1}{11} = -9\%$.

**Wrong turns**
- Resistance of the meter from the reading.
- Forgetting that the upper resistor now carries more current.

**With the 100 V range:** 1 MΩ: 47.6 V: better, although the needle moves less.

**With 1 kΩ/V:** 50 kΩ: 25 V: half! With a digital meter (10 MΩ): 49.75.

**Rule of thumb:** meter 100 times larger than $R_{th}$: error below 1%.
:::remember **Loading: always reads low. The meter must be ≫ R.**
```

## How the exam asks it

- Shunt (low R, parallel): $R_{sh} = \dfrac{R_m}{m - 1}$; multiplying power $1 + R_m/R_{sh}$; manganin.
- Multiplier (high R, series): $R_{se} = \dfrac{V}{I_m} - R_m = (m - 1)R_m$.
- Ω/V $= 1/I_{fs}$, the same on every range; $R_V = S \times$ range.
- Meters in parallel: same voltage; meters in series: same current, voltage shared by resistance.
- MI shunt: same $L/R$ as the meter.

**Typical GATE-style question:** A 1 mA, 100 Ω meter is to read 1 A full scale. The shunt needed is about (A) 0.1 Ω (B) 1 Ω (C) 0.01 Ω (D) 10 Ω. Answer: (A), because R_sh = 100 / 999 ≈ 0.1 Ω.
