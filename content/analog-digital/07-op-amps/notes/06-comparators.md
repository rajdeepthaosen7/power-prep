## The idea: a switch that makes up its mind

A light should go on at dusk. A comparator compares the light sensor with a set value. But at dusk a cloud passes, the value trembles around the limit, and the lamp flickers. What would a sensible person do? Switch **on** when it is clearly dark, and **off** only when it is clearly bright again. Two limits, not one. This is the **Schmitt trigger**, and it is made by positive feedback.

In this whole lesson the output is always at $+V_{sat}$ or $-V_{sat}$. **The virtual short doesn't hold.**

## Schmitt trigger

The signal goes to −. A divider leads a part $\beta = \dfrac{R_1}{R_1 + R_2}$ of the **output** to +. So the limit depends on the output itself:

- Output high: the limit is $+\beta V_{sat}$. The input must climb above it. Then the output falls, and at once the limit jumps **down** to $-\beta V_{sat}$.
- Now the input must go all the way down to $-\beta V_{sat}$ before the output changes back.

![Schmitt trigger: two limits, so a trembling input can't make it flicker](fig:ad7-schmitt)

```formula
Limits $\pm\beta V_{sat}$. **Hysteresis** = distance of the limits $= 2\beta V_{sat}$.
```

And it switches **fast**: as soon as the output begins to move, the + input moves the same way and pushes further.

```example Worked example 1: unequal supplies (GATE 2009)
An op-amp on $+6$ V and $-3$ V. The divider is 2 kΩ and 1 kΩ to ground, its tap at +. A sine of 3 V peak goes to −. When does the output switch?
:::given $\given{\beta = 1/3},\ \given{+6,\ -3\ \text{V}}$
:::find the limits
:::idea A third of the present output.
:::step Output at +6.
limit $+2$ V
:::step Output at −3.
limit $-1$ V
:::answer $\ans{\text{falls to } -3\ \text{V when the input rises past } 2\ \text{V},\ \text{returns to } 6\ \text{V below } -1\ \text{V}}$
:::more **A door with a heavy spring latch:** opens at a stronger push than it closes with.

**Wrong turns**
- ±2 V: equal supplies assumed ✓.
- Upper limit used for both.
- Non-inverting picture.

**Times on the 3 V sine:** falls at sin = ⅔: 41.8°; returns at sin = −⅓: 199.5° ✓: so −3 V for 157.7°, +6 V for 202.3°: average output 2.06 V ✓ nice extension.

**Hysteresis** 3 V: noise below 3 V does no harm.

**Input of 1.5 V peak:** never reaches +2: output stays at +6 ✓.

**With a reference V_R under the divider:** both limits move by V_R · R₁/(R₁ + R₂) ✓.

**Loop direction:** draw arrows for the inverting type: right on top, down, left below, up ✓.

**Thermostat, light switch at dusk, debouncing** ✓.
:::remember **The upper limit counts on the way up, the lower one on the way down.**
```

## Square wave from one op-amp: the astable

Let the Schmitt trigger watch a capacitor, and let the **output** charge this capacitor through $R$.

1. Output $+V_{sat}$: the capacitor charges towards $+V_{sat}$.
2. When it reaches $+\beta V_{sat}$, the trigger flips: output $-V_{sat}$.
3. Now it charges the other way, until $-\beta V_{sat}$. Flip. And so on for ever.

![The capacitor runs between the two limits, the output jumps](fig:ad7-astable)

**The period.** For every exponential: time $= \tau\ln\dfrac{\text{distance to the goal at the start}}{\text{distance to the goal at the end}}$. Start $-\beta V$, end $+\beta V$, goal $V$:

```formula
$$T = 2RC\ln\frac{1 + \beta}{1 - \beta}$$
$\beta = \tfrac12$: $T = 2RC\ln3 = 2.2RC$.
```

The formula in words, "distance at the start over distance at the end", solves every question of this kind. Keep it.

```example Worked example 2: period (GATE 2015)
$V_{sat} = \pm10$ V, $R = 1$ kΩ, $C = 0.25$ µF, divider of two 2 kΩ. Describe the output.
:::given $\given{RC = 0.25\ \text{ms}},\ \given{\beta = 0.5}$
:::find wave, period
:::idea The capacitor runs between ±5 V.
:::step Half period: distance 15, then 5.
$0.25\ln3 = 0.275$ ms
:::answer $\ans{\text{square wave } \pm10\ \text{V},\ T = 0.55\ \text{ms}}$
:::more **A ball between two walls that gets slower toward each wall.**

**Wrong turns**
- T = 0.275.
- 2RC ln 2.
- ±5 as rails.

**Formula:** T = 2RC ln((1 + β)/(1 − β)) = 0.5 ln 3 = 0.549 ms ✓: f = 1.82 kHz.

**Rails do not matter** (if equal) ✓: MCQ: frequency independent of the supply: distances scale together.

**Capacitor wave:** ±5 V, curved triangle.

**β = 0.462:** ln = 1: T = 2RC ✓ handy.

**Unequal charging resistors** (with diodes): duty changes.

**Small β:** nearly a straight triangle: T ≈ 4βRC.

**Top frequency** limited by slew rate: 20 V at 0.5 V/µs = 40 µs: so up to some kHz ✓.

**Name:** astable multivibrator, relaxation oscillator.
:::remember **15 over 5: ln 3.**
```

```example Worked example 3: a Schmitt inverter (GATE 2021)
A CMOS Schmitt inverter (0 V and 5 V, limits 1.6 and 2.4 V) has 10 kΩ from output to input and 47 nF from input to ground. Find the frequency.
:::given $\given{\tau = 0.47\ \text{ms}},\ \given{1.6,\ 2.4\ \text{V}},\ \given{0,\ 5\ \text{V}}$
:::find $f$
:::idea Up towards 5, down towards 0. Distances at start and end.
:::step Up: from 1.6 to 2.4, goal 5.
$\ln(3.4/2.6) = 0.268$
:::step Down: from 2.4 to 1.6, goal 0.
$\ln(2.4/1.6) = 0.405$
:::step Period.
$0.47\times0.674 = 0.317$ ms
:::answer $\ans{f = 3158\ \text{Hz}}$
:::more **Filling is quick, emptying slow:** because the goals lie at different distances.

**Wrong turns**
- Goal 2.4 in the logarithm.
- 2 · one half.
- log₁₀.

**Finish:** 0.47 · (0.268 + 0.405) = 0.3166 ms: 3158 Hz ✓.

**Duty (output high = charging):** 0.268/0.673 = 39.8% ✓: likely second part.

**One formula:** τ ln[(V_DD − V_L)V_H/((V_DD − V_H)V_L)] ✓.

**For 50% duty** the limits must lie evenly around 2.5 V: e.g. 1.6 and 3.4.

**R changed to 1 kΩ:** ten times faster.

**Why no input current?** CMOS; with TTL it flows and spoils it ✓ (next example ignores it).

**General law:** t = τ ln(distance at start/distance at end) to the **goal** ✓: this sentence solves all eight examples of the lesson.
:::remember **Up and down are not equal when the limits are not in the middle.**
```

```example Worked example 4: only the low time (GATE 2014)
A TTL Schmitt inverter has limits 0.9 and 1.7 V, 10 kΩ and 0.1 µF. For how long is the output low (0 V) in each period?
:::given $\given{\tau = 1\ \text{ms}},\ \given{0.9,\ 1.7\ \text{V}}$
:::find low time
:::idea Output low: the capacitor empties from 1.7 to 0.9 towards 0.
:::step Logarithm.
$\ln(1.7/0.9)$
:::answer $\ans{0.64\ \text{ms}}$
:::more **Only the way down is asked.**

**Wrong turns**
- High time: ln((V_OH − 0.9)/(V_OH − 1.7)): other goal.
- Whole period.
- ln(0.9/1.7) negative.

**Finish:** 1 ms · ln 1.889 = 0.636 ms ✓.

**High time with 5 V:** ln(4.1/3.3) = 0.217 ms: period 0.85: f = 1.17 kHz ✓; duty 25%.

**Why was only the low time asked?** TTL's high level is uncertain (3.4 to 5 V); the low way depends only on the limits ✓.

**Reading the inverter:** input high (above 1.7) → output low → capacitor empties → at 0.9 output high ✓: tell yourself this story each time.

**R too large for TTL:** input current lifts the input: may never fall below 0.9: in practice R < 500 Ω ✓: real life differs from the exam.
:::remember **Output low = input falling.**
```

```example Worked example 5: two different limits (GATE 2014)
Supply ±5 V. When the output is positive, + gets it through 3 kΩ, when negative through 1 kΩ (diodes), with 1 kΩ to ground. $R$ and $C$ at −. Find $e^{(\Delta t_1 - \Delta t_2)/RC}$ for the positive and negative times.
:::given limits $\given{5\cdot\tfrac14 = 1.25\ \text{V}}$ and $\given{-5\cdot\tfrac12 = -2.5\ \text{V}}$
:::find the ratio
:::idea $e^{\Delta t/RC}$ is just the ratio of the distances.
:::step Positive: from −2.5 to 1.25, goal 5.
$7.5/3.75 = 2$
:::step Negative: from 1.25 to −2.5, goal −5.
$6.25/2.5 = 2.5$
:::step Divide.
$2/2.5$
:::answer $\ans{0.8}$
:::more **A road with different speed limits for going and coming back.**

**Wrong turns**
- Same limits.
- Diodes with 0.7: ideal here.
- Difference of times before forming ratios ✓: e^(a − b) = e^a/e^b.

**Finish:** negative: from 1.25 to −2.5, goal −5: 6.25/2.5 = 2.5; ratio 2/2.5 = 0.8 ✓.

**Times:** 0.693 and 0.916 RC: T = 1.609 RC = RC ln 5 ✓: product 2 · 2.5 = 5.

**Duty:** 43%.

**Limits:** + side ¼ of 5, − side ½ of −5 ✓: smaller resistor → larger share.

**Why ask in this strange form?** So that no logarithm is needed: an exact number ✓: recognise: "e to the power" = just divide the distances.

**If both were 1 kΩ:** ratio 1.

**Capacitor's mean** is negative.
:::remember **No logarithm needed.**
```

## Triangle wave: Schmitt trigger and integrator

An integrator turns the square wave into a ramp. The Schmitt trigger watches the ramp and turns it round at each limit. **The trigger sets the peaks, the integrator sets the slopes.**

If a dc voltage is added at the integrator, the peaks stay where they are, but one slope gets steeper and the other flatter: a sawtooth (GATE 2008).

## The 555 timer

Inside: three equal resistors divide the supply into $\tfrac13V_{CC}$ and $\tfrac23V_{CC}$. Two comparators watch these marks, a flip-flop remembers, and a transistor can empty the capacitor.

- Charging through $R_A + R_B$ from $\tfrac13$ to $\tfrac23$. Goal $V_{CC}$: distance $\tfrac23$, then $\tfrac13$: $\ln2$.
- At $\tfrac23$ the transistor closes: discharging through $R_B$ alone from $\tfrac23$ to $\tfrac13$, goal 0: again $\ln2$.

```formula
$$t_{high} = 0.693(R_A + R_B)C$$
$$t_{low} = 0.693R_BC$$
$$f = \frac{1.44}{(R_A + 2R_B)C}, \qquad D = \frac{R_A + R_B}{R_A + 2R_B}$$
```

**The supply voltage does not appear:** both marks and the goal grow with it. That is the beauty of the 555. Since the charging path is always longer, $D$ is above 50 %, unless a diode bypasses $R_B$ while charging.

As a **monostable** (one pulse) it charges from 0 to $\tfrac23$: $t = RC\ln3 = 1.1RC$.

```example Worked example 6: design a 555 (GATE 2003)
$C = 10$ nF, 10 kHz, duty cycle 0.75. Find $R_A$ and $R_B$.
:::given $\given{10\ \text{nF}},\ \given{T = 0.1\ \text{ms}},\ \given{D = 0.75}$
:::find $R_A$, $R_B$
:::idea Low time is a quarter.
:::step Low time.
$25\ \mu\text{s} = 0.693R_BC$
:::step Solve.
$R_B = 3.6$ kΩ
:::step High time is three times as long.
$R_A + R_B = 3R_B$
:::answer $\ans{R_B = 3.6\ \text{k}\Omega,\ R_A = 7.2\ \text{k}\Omega}$
:::more **An hourglass with two necks:** sand comes in through A and B, goes out through B alone.

**Wrong turns**
- D = R_B/(R_A + 2R_B).
- R_A = 3.6.
- 1.1 RC: one-shot formula ✓.

**Finish:** 0.693 · R_B · 10 n = 25 µs: 3.6 kΩ; R_A = 7.2 ✓.

**Check:** f = 1.44/((7.2 + 7.2) k · 10 n) = 10 kHz ✓.

**D always above 50%** in the standard circuit ✓: with a diode across R_B: any value: MCQ.

**D = ⅔:** R_A = R_B.

**Where does ln 2 come from?** Between ⅓ and ⅔: distances 2 : 1 ✓: independent of the supply: 5 to 15 V.

**Inside:** three resistors of 5 kΩ (hence the name, so they say), two comparators, a flip-flop, a transistor ✓.

**R_A not below 1 kΩ:** the transistor's current.
:::remember **D = 0.75: R_A = 2R_B.**
```

```example Worked example 7: a comparator with a delay (GATE 2007)
A comparator with Zeners at the output (±5 V). A divider 10 kΩ and 100 kΩ gives $\tfrac{100}{110}$ of it to +. At − a capacitor starts at −10 V and charges towards +10 V with $\tau = 10\ \mu$s. When does the output switch?
:::given $\given{-10 \to +10\ \text{V}},\ \given{\tau = 10\ \mu\text{s}}$
:::find $t$
:::idea First the limit, then the distances.
:::step At the start − is lowest, so the output is +5. The limit is
$4.55$ V
:::step Distances to the goal +10.
$20$ and $5.45$
:::step Time.
$10\ln(20/5.45)$
:::answer $\ans{t = 13\ \mu\text{s},\ \text{from } +5\ \text{to } -5\ \text{V}}$
:::more **A race with a known start, a known goal and a flag on the way.**

**Wrong turns**
- Limit −4.55 ✓: output +5 at first since − is at −10.
- 5 V: divider forgotten: 13.9 µs.
- Start 0.

**Finish:** 20/5.45 = 3.67; ln = 1.299: 13 µs ✓.

**100/110:** the larger share: the 10 kΩ lies at the output side ✓: read which resistor is where.

**After the switch** the limit is −4.55: hysteresis: no way back until discharged ✓: a one-time delay.

**Reaches zero volts at:** 6.93 µs.

**Zeners back to back:** 4.3 + 0.7 = 5 ✓: exact levels, independent of the supply.

**Use:** power-on reset, delay timer.

**Change:** τ doubled: 26 µs; goal 15 V: ln(25/10.45) = 0.87 ✓.
:::remember **Time = τ ln(start distance / end distance).**
```

## Precision rectifiers

A diode needs 0.7 V. A signal of 0.1 V never opens it. The cure: put the diode **inside** the feedback loop. Then the op-amp simply gives 0.7 V more, and the output is exact.

**Half wave:** signal at +, diode from the op-amp to the output, output led back to −, $R$ to ground. Positive input: a follower, $v_o = v_i$. Negative input: the diode is shut, the loop is open, and $R$ pulls the output to 0.

![The diode sits inside the loop, so the op-amp makes up for its drop](fig:ad7-prec)

```example Worked example 8: one way for each sign (GATE 2023)
An inverting amplifier with 1 kΩ at the input. For positive inputs the feedback is 1 kΩ (through a diode). For negative inputs it is a 5 V Zener (through a diode). The input is a sine of 10 V peak. Find the limits of the output.
:::given two feedback ways, ideal diodes
:::find highest and lowest output
:::idea Which way is open for each sign?
:::step Input positive: gain −1.
down to $-10$ V
:::step Input negative: only the Zener carries the current. It holds 5 V.
$+5$ V
:::answer $\ans{+5\ \text{V and}\ -10\ \text{V}}$
:::more **A crossroad with one-way streets:** the sign of the current chooses the street.

**Wrong turns**
- ±10.
- ±5.
- 5.7: ideal diodes.

**Finish:** from −10 V to +5 V ✓.

**Negative input in detail:** −1 V: current 1 mA: Zener at once 5 V: output +5 as soon as v_i < 0 ✓: a jump at zero: square on top, sine below.

**Average output:** ½ · 5 − 10/π = 2.5 − 3.18 = −0.68 V ✓: possible second part.

**Other relatives:** precision rectifier: diode in the loop: 0.7 V divided by A ✓: rectifies millivolts; clamp; log amplifier.

**Without any path for one sign:** output runs to the rail ✓: look for this.

**Zener current:** up to 10 mA: 50 mW.

**Method:** for each sign draw the circuit anew with only the open way ✓.
:::remember **Treat each sign as a circuit of its own.**
```

## The reason behind each result

```remember
- **Two limits:** the output moves the limit away from the signal.
- **Period:** ratio of the distances to the goal.
- **555 does not depend on the supply:** all its voltages are parts of it.
- **Precision rectifier:** the drop is inside the loop, so it is divided by the huge gain.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Use of a Schmitt trigger: sine to square, without flicker.
- 555 as astable and monostable.
```

### What GATE asks

```remember
- Limits, period, duty cycle, always by the distance rule.
- Transfer curves of rectifiers and limiters.
```

**Typical GATE-style question:** A Schmitt trigger has limits of +2 V and −2 V. The input is at 0 V and the output is high (inverting type). The output will go low when the input (A) rises above 0 V (B) rises above +2 V (C) falls below −2 V (D) falls below 0 V. Answer: (B)
