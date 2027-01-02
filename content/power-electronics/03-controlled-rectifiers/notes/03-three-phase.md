Big loads (dc motors of rolling mills, traction, HVDC links) use **three-phase** converters. The idea is the same as the diode rectifiers of Chapter 2: the output is made of pieces of the phase or line voltages. The only change is that each SCR now waits $\alpha$ degrees after its diode would have started. More pieces per cycle means a smoother dc and a cleaner supply current.

Notation: $V_{mp}$ = peak **phase** voltage, $V_{ml} = \sqrt3V_{mp}$ = peak **line** voltage, $V_L$ = rms line voltage, $V_{ph}$ = rms phase voltage. The firing angle $\alpha$ is counted from the **natural commutation point**: the instant where a diode would take over (where two phase voltages cross), not from the zero crossing.

## Three-phase half-wave converter

Three SCRs, one in each phase, with their cathodes joined to the load. With diodes, each phase would conduct from $30°$ to $150°$ of its own sine. With SCRs, each conducts from $30° + \alpha$ to $150° + \alpha$ (continuous current). Three pieces per cycle: a **3-pulse** converter.

$$V_{dc} = \frac{3}{2\pi}\int_{30°+\alpha}^{150°+\alpha}V_{mp}\sin\theta\,d\theta = \frac{3V_{mp}}{2\pi}\big[\cos(30° + \alpha) - \cos(150° + \alpha)\big] = \frac{3V_{mp}}{2\pi}\cdot2\cos30°\cos\alpha$$

```formula
$$V_{dc} = \frac{3\sqrt3}{2\pi}V_{mp}\cos\alpha = 0.827V_{mp}\cos\alpha = 1.17V_{ph}\cos\alpha$$
Ripple frequency $3f$ (150 Hz). With a resistive load the current stays continuous only up to $\alpha = 30°$.
```

## Three-phase full converter

Six SCRs in a bridge: T1, T3, T5 on top (one per phase), T4, T6, T2 at the bottom. They fire in the order T1, T2, T3, T4, T5, T6, one every $60°$. At every moment one top SCR and one bottom SCR conduct, so the load sees one **line voltage**. With diodes, each line voltage would be used for $60°$ around its peak (from $60°$ to $120°$ of its own sine). With SCRs, each line voltage is kept $\alpha$ longer: from $60° + \alpha$ to $120° + \alpha$.

![3-phase full converter at α = 30°: the output is a 60° slice of a line voltage, six slices per cycle](fig:pe3-3ph)

### Average output voltage
<!-- exam: apsc -->

Six equal slices per cycle, so average one slice over $60° = \pi/3$:

$$V_{dc} = \frac{3}{\pi}\int_{60°+\alpha}^{120°+\alpha}V_{ml}\sin\theta\,d\theta = \frac{3V_{ml}}{\pi}\big[\cos(60° + \alpha) - \cos(120° + \alpha)\big]$$

Using $\cos A - \cos B = 2\sin\frac{A+B}{2}\sin\frac{B-A}{2}$ with $A = 60° + \alpha$, $B = 120° + \alpha$: the bracket is $2\sin(90° + \alpha)\sin30° = \cos\alpha$.

```formula
$$V_{dc} = \frac{3V_{ml}}{\pi}\cos\alpha = \frac{3\sqrt2}{\pi}V_L\cos\alpha = 1.35V_L\cos\alpha$$
At $\alpha = 0$: $1.35V_L$ (the diode bridge). For $\alpha > 90°$ it is negative: inverter mode, as in the single-phase full converter.
```

### Ripple in the output

Each slice runs from $60° + \alpha$ to $120° + \alpha$ of its line voltage. Its highest and lowest points give the ripple:

- For $\alpha \le 30°$ the slice still contains the peak at $90°$: maximum $= V_{ml}$.
- The lowest point is at the end of the slice, $V_{ml}\sin(120° + \alpha)$ (or at its start, whichever is lower).

```example Worked example 1: peak-to-peak ripple at 30°
:::given
Fully controlled 3-phase bridge, $\alpha = 30°$.
:::find
Peak-to-peak output ripple as a ratio of the peak output voltage.
:::idea At α = 0 one sees only the top of each hump. Firing later takes a slice farther down the slope.
:::step The slice runs from $90°$ to $150°$ of the line voltage
start: $V_{ml}\sin90° = V_{ml}$ (the peak); end: $V_{ml}\sin150° = 0.5V_{ml}$
:::step Peak-to-peak
$V_{ml} - 0.5V_{ml} = 0.5V_{ml}$
:::answer
**0.5.** At $\alpha = 0$ the ratio would be $1 - \sqrt3/2 = 0.134$: the ripple grows with $\alpha$.
:::more **From the hill's top down its slope:** a later slice has a greater difference in height.

**Wrong turns**
- 0.134.
- 1 − cos 30° = 0.134: the same.
- Ratio to the average (0.866 · 0.955).

**General:** for α ≤ 30°: the peak is still inside: max = 1; min = cos(30° + α): α = 30°: 0.5 ✓. For α > 30°: start sin(60 + α): e.g. 60°: 0.866 to 0: ripple 0.866; 90°: 0.5 to −0.5: 1: greatest.

**Single-phase bridge** at 0°: 1.

**Consequence for the choke:** size for α = 90°.

**Frequency stays** 300 Hz.

**When does the output first go below zero?** α > 60° ✓ as the slice then passes 180°.

**With resistive load:** from 60° on the current has gaps; formula changes: V_ml·(3/π)(1 + cos(60° + α)).
:::remember **Slice of 60°, from 60° + α to 120° + α.**
```

### Thyristor and line currents

Take a constant load current $I_d$ (large inductor). Each SCR conducts for $120°$ out of $360°$, one third of the time. Each line current is $+I_d$ for $120°$ (its top SCR on), zero for $60°$, $-I_d$ for $120°$ (its bottom SCR on), zero for $60°$. Firing late only **shifts** these blocks by $\alpha$; their sizes do not change.

```formula
- SCR: average $\dfrac{I_d}{3}$, rms $\sqrt{\tfrac13I_d^2} = \dfrac{I_d}{\sqrt3} = 0.577I_d$, peak $I_d$.
- Line current: peak $I_d$, average 0, rms $\sqrt{\tfrac23I_d^2} = \sqrt{\tfrac23}\,I_d = 0.816I_d$.
- Fundamental of the line current: rms $\dfrac{\sqrt6}{\pi}I_d = 0.78I_d$.
```

```example Worked example 2: SCR rms current of a line-commutated inverter
:::given
3-phase full bridge working as a line-commutated inverter; 50 kW at 420 V dc into 415 V, 50 Hz mains; constant dc current.
:::find
rms current of each thyristor.
:::idea Each SCR carries the full current for a third of the time.
:::step dc link current
$I_d = 50000/420 = 119.05$ A
:::step SCR rms
$I_d/\sqrt3 = 119.05/1.732 = 68.73$ A
:::answer
**68.73 A.** 39.68 A is the average ($I_d/3$); 97.2 A would be the line rms.
:::more **Three shifts of guards.**

**Wrong turns**
- 39.7; 97.2; 119.
- 50 kW/(√3 · 415).
- Voltage 415 used.

**Check the angle:** −420 = 560 cos α: 138.6° ✓ possible.

**Losses:** 39.7 × 1.2 V = 48 W each (+ r·68.7²): about 0.7% in all.

**Choice of SCR:** average current rating given for half sine 180°: for 120° blocks a bit derated: catalogue.

**Voltage:** 415√2 = 587: with reserve 2 to 2.5: 1400 V type.

**Grid current:** fundamental 0.78 × 119 = 92.8 A: S₁ = 66.7 kVA; P 50; Q 44.2 kVAr drawn ✓ inverter still needs Q.

**In MCQ:** all three numbers 39.7, 68.7, 97.2 stand there: "each thyristor, rms" → middle.
:::remember **SCR: I/√3. Line: 0.816I.**
```

```example Worked example 3: what equals the dc current?
:::given
3-phase full converter, constant dc load current $I_d$.
:::find
Which property of the ac line current equals $I_d$?
:::idea The line current jumps between +I, 0 and −I.
:::step The line current is blocks of $+I_d$ and $-I_d$
its **peak** is $I_d$
:::step The others
average 0; rms $0.816I_d$; fundamental rms $0.78I_d$
:::answer
**Its peak value.**
:::more **A block of wood has its height, whatever its length.**

**Wrong turns**
- rms: "as for dc".
- Fundamental's peak: 1.10I_d: higher than the block!
- Average.

**Numbers of the 120° block:** peak 1; rms 0.816; fundamental rms 0.780, peak 1.103; average of one half 0.667.

**With star-delta transformer:** steps: other values.

**Single-phase full converter:** peak **and** rms equal I_d: there both would be right: difference between the two circuits: that is why the question says "3-phase".

**Overlap** rounds the edges: rms a little smaller.

**Clamp meter in the workshop:** shows 0.816I_d (true rms) or 0.78·something for a cheap one: helps to find I_d without opening the dc side.
:::remember **Peak = I_d, rms = 0.816I_d.**
```

```example Worked example 4: rms line current of a 3-phase converter
:::given
Fully controlled 3-phase bridge on 415 V, 50 Hz, supplying a constant 100 A at 400 V dc. Large smoothing inductor, no overlap.
:::find
rms value of the ac line current.
:::idea Two thirds of the time a line carries current, either way.
:::step Line rms $= \sqrt{2/3}\,I_d$
$0.8165\times100$
:::answer
**81.65 A.** The 415 V and 400 V only fix $\alpha$ ($\cos\alpha = 400/560.3$); they do not change the current blocks.
:::more **The road does not care why the trucks run on it.**

**Wrong turns**
- 100/√3; 78; 100.
- P = √3VI: 40,000/(719) = 55.6: that would be at pf 1.

**From power:** pf = 40,000/(√3 · 415 · 81.65) = 0.682 = 0.955 cos α = 0.955 × 0.714 ✓: a beautiful cross-check.

**α** = 44.4°.

**kVA** = 58.7: transformer size.

**At a lower dc voltage** with the same 100 A: same line current, lower pf: a slow motor with full torque loads the mains as much as a fast one: only as Q.

**Cable size:** by 81.65 A plus skin effect of harmonics.

**Two such bridges** (12-pulse): 5th and 7th vanish: rms sum less than double: 1.577 × 100 A for equal ratios.
:::remember **√(2/3) = 0.816. Voltage does not matter.**
```

### Inverter mode in a three-phase bridge

For $\alpha > 90°$, $V_{dc} = 1.35V_L\cos\alpha$ is negative, and a dc source on the load side (connected with its minus end at the bridge's + terminal) pushes $I_d$ and power into the ac mains. Two things matter:

1. **The dc loop:** $1.35V_L\cos\alpha = I_dR - E$ (with $E$ the source helping the current).
2. **Turn-off time:** after an outgoing SCR hands over its current, it is reverse biased only until its own anode voltage rises above the cathode again, which happens $180°$ after its natural commutation point. So each SCR is reverse biased for $180° - \alpha$. If $\alpha$ is taken too close to $180°$ the SCR has no time to turn off and the inverter fails (**commutation failure**). In practice $\alpha$ is kept below about $150°$-$160°$.

```formula
Reverse-bias (turn-off) time of each SCR in inverter mode $= 180° - \alpha$ (ignoring overlap). This angle is the **margin angle** (extinction angle) $\gamma$.
```

```example Worked example 5: how long each thyristor is reverse biased
:::given
A 350 V solar cell (internal resistance 0.5 Ω) feeds 440 V, 50 Hz mains through a 3-phase full bridge; a large inductor holds the dc current at 20 A.
:::find
Period for which each thyristor is reverse biased.
:::idea From firing to the end of the reverse time there are 180° in all.
:::step Voltage the bridge must take
solar cell minus its drop: $350 - 20\times0.5 = 340$ V, so $V_{dc} = -340$ V
:::step Firing angle
$\cos\alpha = -340/(1.35\times440) = -0.572$, so $\alpha = 124.9°$
:::step Reverse-bias period
$180° - 124.9° = 55.1°$
:::answer
**About 55°.** 125° is $\alpha$ itself.
:::more **A door that needs a moment to fall into its lock before the wind returns.**

**Wrong turns**
- 125.
- V_dc = +340: α = 55.1: by chance the same number as the answer!
- Drop added: 360.

**In time:** 55.1/18 = 3.06 ms: far more than t_q of 100 µs ✓ safe.

**Margin rule:** γ = 180° − α − μ ≥ 5 to 15°: with overlap the time is shorter: here none.

**When the sun is weaker** (300 V): α = 119°.

**If the grid voltage dips** by half: 297 V max: |V_dc| can no longer hold 340: current runs away: "commutation failure": the weakness of line-commutated inverters: HVDC too.

**Power fed:** 340 × 20 = 6.8 kW.

**pf:** 0.955 × 0.572 = 0.546: poor: today IGBT inverters with pf 1.
:::remember **Reverse bias = 180° − α.**
```

```example Worked example 6: solar battery feeding the grid
:::given
A 400 V battery bank feeds a 400 V/400 V transformer and the power system through a 3-phase bridge; filter choke resistance 10 Ω (large inductance).
:::find
(i) Maximum current through the battery; (ii) kVA rating of the transformer.
:::idea As an inverter the bridge can at the least give zero. Then only the resistor holds the battery's current.
:::step Bridge voltage
$V_{dc} = 1.35\times400\cos\alpha = 540\cos\alpha$
:::step To send energy into the power system the bridge must invert, $\alpha \ge 90°$
$I = \dfrac{400 + 540\cos\alpha}{10}$, largest at $\alpha = 90°$ (bridge voltage zero): $I = 40$ A
:::step Transformer current
line rms $= 0.816\times40 = 32.66$ A
:::step kVA
$\sqrt3\times400\times32.66 = 22.6$ kVA
:::answer
**(i) 40 A; (ii) 22.6 kVA.** If you let the bridge rectify at $\alpha = 0$ you get 94 A and 53.2 kVA, but then the bridge is **taking** energy from the grid, not feeding it.
:::more **A dam gate as brake:** the least it can do is nothing (0 V).

**Wrong turns**
- 94 A: rectifying helps the battery's current, but takes from the grid.
- 0.78 for kVA.
- α = 90° said to feed energy: at 90° just zero power: limit case.

**Where is the most power given?** P = V(400 − V)/10: V = 200: 4 kW at 20 A: α = 111.7° ✓: at 40 A nothing arrives: all 16 kW burn in the choke.

**Thinking:** "maximum current" and "maximum power" are different points: as in Thevenin.

**Efficiency at the best:** 50%.

**Transformer:** rated for the largest rms current, whatever the power ✓ 22.6 kVA for 4 kW: a bad design: choke with 10 Ω is unrealistic: exam circuit.

**At α = 130°:** V = 347: I = 5.3 A: 1.84 kW: η 87%.
:::remember **α ≥ 90°; kVA = √3·V·0.816I.**
```

### Pulse number and ripple frequency

```remember
| Converter | Pulse number $p$ | Ripple on 50 Hz |
|---|---|---|
| 1-ph half-wave | 1 | 50 Hz |
| 1-ph bridge (full or semi) | 2 | 100 Hz |
| 3-ph half-wave | 3 | 150 Hz |
| 3-ph full converter | 6 | 300 Hz |
| 3-ph semi-converter | 6 below $\alpha = 60°$, 3 above | 300 Hz or 150 Hz |

Ripple frequency $= p\times f$. The supply voltage level does not matter.
```

```example Worked example 7: ripple of a 3-phase half-wave rectifier on 400 Hz
:::given
3-phase half-wave rectifier on a symmetrical 3-phase, 4-wire supply, line voltage 100 V, 400 Hz.
:::find
Ripple frequency at the output.
:::idea Three humps per cycle of the supply.
:::step Pulse number
3-phase half-wave: $p = 3$
:::step Ripple
$3\times400 = 1200$ Hz
:::answer
**1200 Hz.** The 100 V is extra data. (400 Hz supplies are used in aircraft.)
:::more **Three horses galloping in turn around 400 times a second.**

**Wrong turns**
- 2400: bridge.
- 150: mains 50 taken by habit.
- 1200/√3.

**Average:** 1.17 × 57.7 = 67.5 V.

**In a plane:** bridge on 115/200 V, 400 Hz: 270 V dc, 2400 Hz ripple: tiny filters: weight is all there.

**Input harmonics for 3-pulse:** 2, 4, 5, 7: also even ones and dc in the winding: a zigzag secondary cures the dc.

**The neutral** is needed: carries the full I_d.

**PIV** = line peak 141 V: 2.09 times V_dc.

**Table p·f:** 1, 2, 3, 6, 12: nothing else to learn.

**At 50 Hz:** 150.
:::remember **3 × 400.**
```

## Converter feeding a battery or a dc motor

With a large inductor, the steady state is fixed by the **averages**: the inductor has no average voltage, so

```formula
$$V_{dc} = E + I_dR, \qquad P_R = I_d^2R, \qquad P_E = EI_d$$
For a dc motor, $E$ is the back emf.
```

<!-- paper: 2025 -->
```example Worked example 8: firing angle from the resistor's power
:::given
A 3-phase source feeds a thyristor converter with $V_o = 400\left(1 + \dfrac{\cos\alpha}{3}\right)$ V; load 1 Ω, 100 mH and a 500 V battery. Power in the resistor 64 W.
:::find
Firing angle $\alpha$.
:::idea The resistor's power gives the current, the loop the voltage, the voltage the angle.
:::step Current from the resistor's power
$I^2\times1 = 64$, so $I = 8$ A
:::step Average output needed
$V_o = 500 + 8\times1 = 508$ V
:::step Solve
$1 + \dfrac{\cos\alpha}{3} = 1.27$, so $\cos\alpha = 0.81$
:::answer
**$\alpha \approx 35.9°$.** The 100 mH has no average voltage, so it does not enter.
:::more **Follow the money backwards.**

**Wrong turns**
- 64/500.
- 100 mH drop.
- 1.27 taken as cos.

**Which converter is it?** A part without control (400) and a part with cos α: V_o between 267 and 533 V: a bridge with a mix (like examples 10 to 12 for single phase).

**With α = 0:** 533: 33 A.

**Sensitivity:** 500 V against 508: 8 V of difference make the whole current: 1% error in V_o changes I by 64%: therefore battery chargers are current-controlled, never voltage set by α alone.

**Power:** battery 4000 W, R 64 W: 98.4%.

**Check:** 400(1 + 0.27) = 508 ✓ cos⁻¹0.81 = 35.9°.

**If the current is discontinuous** the formula fails: 100 mH is large enough.
:::remember **P → I → V_o → α.**
```

### Discontinuous current and the back emf

With a light load (or a small inductor), the armature current of a converter-fed motor can fall to zero for part of the cycle. During that gap no SCR (or diode) conducts. With zero current there is no $IR$ drop and no $L\,di/dt$ (the current is not changing). So the voltage across the armature is just its **induced voltage, the back emf $E$**. This lifts the average output above the continuous-current formula.

```example Worked example 9: armature voltage when the current is zero
:::given
A 3-phase semi-converter feeding a separately excited dc motor; at some instants the armature current drops to zero.
:::find
Voltage across the armature at those instants.
:::idea No current, no drops. What remains is what the motor itself makes.
:::step No current
no $IR$ drop, no $L\,di/dt$
:::step What is left
only the induced voltage of the rotating armature
:::answer
**The instantaneous value of the motor back emf.** "Zero" would be a free-wheeling interval, when current does flow through the diode.
:::more **When nobody pushes, the wheel's own speed is felt.**

**Wrong turns**
- 0; supply voltage; average.

**On the oscilloscope:** flat piece at E between the humps: from its height one reads the speed: used as "sensorless" speed measuring.

**Effect on control:** average voltage **higher** than the formula: V_o's formula assumes continuous current: at light load the motor speeds up at the same α: speed-torque curve bends upward steeply near no load.

**Remedy:** more inductance (choke), more pulses, or controller that knows it.

**When does it happen?** Small torque, large α, small L: GATE asks "minimum L for continuous conduction".

**R-L-E load in general:** three states: source, zero (freewheel), E (gap) ✓ know which.
:::remember **i = 0: v = back emf.**
```

## Three-phase semi-converter

Three SCRs on top and three diodes at the bottom. The diode group always picks the most negative phase, as in a diode bridge; only the top group is delayed by $\alpha$. The output is half a diode bridge plus half a controlled one, so

$$V_{dc} = \frac{1}{2}\cdot\frac{3V_{ml}}{\pi}\cos\alpha + \frac{1}{2}\cdot\frac{3V_{ml}}{\pi} \quad\Rightarrow$$

```formula
$$V_{dc} = \frac{3V_{ml}}{2\pi}(1 + \cos\alpha) = 0.675V_L(1 + \cos\alpha)$$
- $\alpha < 60°$: six pieces per cycle, a **6-pulse** output, never zero.
- $\alpha > 60°$: the output would go negative, so the load free-wheels through an SCR and a diode of the same phase (or a free-wheeling diode). The output has zero gaps and three humps per cycle: a **3-pulse** output.
- No inverter mode (output never negative).
```

```example Worked example 10: the converter that is both 3-pulse and 6-pulse
:::given
A converter that can work in both 3-pulse and 6-pulse mode.
:::find
Which converter is it?
:::idea Firing late, the semi-converter loses every second hump to the diode.
:::step A full converter
always 6 pulses (and 3-phase half-wave is always 3)
:::step Three SCRs and three diodes
6-pulse below $\alpha = 60°$, 3-pulse above it
:::answer
**3-phase semi-converter.** Its ripple frequency drops from 300 Hz to 150 Hz when $\alpha$ passes $60°$.
:::more **A chameleon:** below 60° six humps, above it three.

**Wrong turns**
- Full converter: "with FWD".
- Half-wave.

**Why?** V_o = upper group (controlled) + lower group (diodes): below 60° the humps of both still follow each other; above, the freewheeling makes three gaps.

**Formula for both ranges:** (3V_ml/2π)(1 + cos α): one formula ✓.

**Ripple:** 300 → 150 Hz; input current: even harmonics (2, 4) for α ≠ 0: a drawback: hardly used for large powers.

**Freewheeling diode works** only above 60° ✓.

**At α = 90°:** 0.5V₀: three humps of 90°.

**Compare full with FWD:** six humps always; gaps above 60°.

**So the word "both 3 and 6"** has just one answer ✓.
:::remember **Semi: 6 pulses below 60°, 3 above.**
```

```watchout
- Use **line** voltage with the bridge: $1.35V_L\cos\alpha$. Use **phase** voltage with the half-wave: $1.17V_{ph}\cos\alpha$.
- $\alpha$ is measured from the natural commutation point ($30°$ after the phase zero crossing), not from the zero crossing.
- SCR rms $= I_d/\sqrt3$; line rms $= 0.816I_d$; SCR average $= I_d/3$. Do not swap them.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

```remember
- 3-phase full converter: $V_{dc} = 1.35V_L\cos\alpha$; ripple $6f = 300$ Hz on 50 Hz.
- 3-phase half-wave: $1.17V_{ph}\cos\alpha$; ripple 150 Hz.
- 3-phase semi-converter: 6-pulse below $60°$, 3-pulse above.
```

### What GATE asks
<!-- exam: gate -->

```remember
- Currents with constant $I_d$: SCR rms $I_d/\sqrt3$, line rms $0.816I_d$, line peak $I_d$.
- Inverter: $1.35V_L\cos\alpha = I_dR - E$; each SCR reverse biased for $180° - \alpha$.
- Battery or motor: $V_{dc} = E + I_dR$; zero-current gaps show the back emf.
- Ripple peak-to-peak at $\alpha = 30°$: half the peak.
```
