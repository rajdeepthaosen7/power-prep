A buck chopper can only give **less** than its input. To get **more** (a 12 V battery running a 48 V load, a solar panel feeding a higher dc bus), move the inductor to the input side. Now the switch first **stores energy** in the inductor by shorting it across the source, and then **releases** it into the output on top of the source voltage. This is the **step-up (boost) chopper**.

## How the boost chopper works

Look at the second circuit: the inductor $L$ is in series with the source, the switch S goes from the inductor's far end to the bottom rail, and a diode D feeds the output capacitor $C$ and load $R$.

![The buck, boost and buck-boost choppers drawn with the same parts](fig:pe4-circuits)

- **S on** (for $DT$): the inductor is connected straight across the source, $v_L = V_s$, and its current rises. The diode is reverse biased (its anode is at 0, its cathode at $V_o$). The capacitor alone feeds the load.
- **S off** (for $(1 - D)T$): the inductor current cannot stop, so it pushes the diode on and flows into the output. Now $v_L = V_s - V_o$, which is negative (the output is higher than the source), so the current falls.

Volt-second balance on the inductor:

$$V_s\,DT + (V_s - V_o)(1 - D)T = 0 \;\Rightarrow\; V_s = V_o(1 - D) \;\Rightarrow\; V_o = \frac{V_s}{1 - D}$$

Since $1 - D = T_{off}/T$, this is also $V_o = V_s\,T/T_{off}$.

```formula
$$V_o = \frac{V_s}{1 - D} = V_s\frac{T}{T_{off}} \qquad (\text{continuous conduction})$$
- Inductor voltage: $+V_s$ for $DT$, $V_s - V_o$ (negative) for $(1 - D)T$.
- $D = 0$ gives $V_o = V_s$; $D = 0.5$ gives $2V_s$; $D \to 1$ sends $V_o$ very high (in an ideal circuit).
```

Why can the output never be **below** the input? With S always off, the source still reaches the output through L and D, so $V_o \ge V_s$ always.

```watchout
A boost does not scale with the pulse width. Halving $T_{on}$ does **not** halve the output: work out the new $D$ and use $V_s/(1 - D)$ again.
```

```example Worked example 1: the boost ratio
:::given
A boost converter in continuous conduction, duty ratio $D$.
:::find
$V_o/V_s$.
:::idea First the coil is filled from the source, then source and coil push together.
:::step Volt-second balance
$V_sD = (V_o - V_s)(1 - D)$
:::answer
$V_o/V_s = \dfrac{1}{1 - D}$.
:::more **A hammer man:** he lifts the hammer slowly and lets it strike: the blow is stronger than his arm.

**Wrong turns**
- 1/D: on and off time exchanged.
- 1 + D.
- D/(1 − D).

**Second way:** node of the switch: mean voltage must equal V_s (coil has none): node = V_o during the off time: V_o(1 − D) = V_s ✓: so a boost is a buck read backward.

**Table:** D = 0.5: 2; 0.75: 4; 0.9: 10; 1: infinite: in theory.

**In reality** the coil's resistance r stops it: V_o/V_s = (1 − D)/((1 − D)² + r/R): largest at 1 − D = √(r/R); for r/R = 1%: only 5 times. Beyond this the output **falls**: more than 4 to 5 times is hardly built.

**D = 0:** V_o = V_s: it can never give less; and a short at the output cannot be switched off, since source, coil and diode lie in line.

**Where:** solar panel to inverter, LED torch from 1.5 V.
:::remember **V_o = V_s/(1 − D).**
```

```example Worked example 2: switching frequency from the off time
:::given
A step-up chopper feeds 400 V dc from 250 V dc, continuous current, off time 20 µs.
:::find
The switching frequency.
:::idea The off part is V_s/V_o of the period.
:::step $V_o/V_s = T/T_{off}$
$T = 20 \times 400/250 = 32$ µs
:::step Frequency
$f = 1/(32\times10^{-6})$
:::answer
**31.25 kHz.**
:::more **From the length of the pause to the length of the bar.**

**Wrong turns**
- 1/20 µs = 50 kHz: pause taken as the period.
- 20 · 250/400 = 12.5 µs.
- D = 250/400 = 0.625: that is 1 − D.

**By D:** 1 − D = 0.625, D = 0.375; T = 20/0.625 = 32 ✓; T_on = 12 µs.

**Check by the coil:** 250 · 12 = 3000; 150 · 20 = 3000 V·µs ✓ always do this: 5 seconds.

**Coil:** for 10% ripple at 16 A input: 250 · 12 µs/1.6 = 1.9 mH.

**Where such numbers occur:** power factor correction at the input of every large supply: 400 V dc bus from the mains.

**Change one thing:** input 200 V, same pause: T = 40 µs, 25 kHz: with constant off time the frequency moves: "constant off-time control".
:::remember **T = T_off·V_o/V_s.**
```

```example Worked example 3: pulse width from the off time
:::given
A step-up chopper: 100 V in, 300 V out, non-conducting time of the thyristor 100 µs.
:::find
The pulse width (on time).
:::idea The period first, then take off the off time.
:::step $T = T_{off}V_o/V_s$
$100 \times 3 = 300$ µs
:::step On time
$T_{on} = 300 - 100$
:::answer
**200 µs.**
:::more **Pause 1 part, whole 3 parts, so work 2 parts.**

**Wrong turns**
- 300 µs: the period.
- 100 · 100/300 = 33.
- D = ⅓: 50 µs.

**Check:** 100 V · 200 = 20,000 = (300 − 100) · 100 ✓.

**D = ⅔, f = 3.33 kHz.**

**Quick mental rule:** T_on/T_off = (V_o − V_s)/V_s = 2 ✓ straight.

**"Thyristor" in the text** only tells the age of the question: with a thyristor one needs a commutation circuit; the ratio is the same.

**The follow-up** (GATE and Bimbhra): "pulse width halved at constant frequency: new output?" T_on = 100, T = 300: V_o = 100/(1 − ⅓) = 150 V: next example of the same family.

**Units:** the answer has the unit of the given time; no conversion needed.
:::remember **T_on = T − T_off.**
```

```example Worked example 4: halving the pulse width
:::given
A step-up chopper from 200 V gives 600 V with an on time of 200 µs. The frequency stays fixed and the on time is halved.
:::find
The new output voltage.
:::idea Work out D again; the output does not follow in proportion.
:::step First condition
$600 = 200/(1 - D)$, so $D = 2/3$ and $T = 200/(2/3) = 300$ µs
:::step New on time
100 µs, so $D = 1/3$
:::step New output
$200/(1 - 1/3) = 200 \times 1.5$
:::answer
**300 V** (not 400 V, which assumes the output falls in proportion).
:::more **Half the run-up does not give half the jump.**

**Wrong turns**
- 400 V: proportional part (600 − 200 halved, 200 + 200).
- 300 by halving 600: right by accident!
- D = ⅔ kept.

**Why not proportional?** V_o = V_sT/(T − T_on): T_on stands below: a curve that becomes steeper: from D ⅓ to ⅔ +300 V; from ⅔ to 0.83 +600 V.

**Check:** 200 · 100 = 20,000; (300 − 200) · 200 = 20,000 ✓.

**What if the off time was kept instead** (200 → 100 on, 100 off)? T = 200: V_o = 400 V: then the "wrong" option is right. So "frequency fixed" is the key phrase.

**Pattern:** always find T and D from the first state, change what is told, keep what is told, calculate anew.

**Current:** at the same 10 Ω: from 60 A to 30 A output; input from 180 to 45 A.
:::remember **½ the pulse, D ⅔ → ⅓.**
```

```example Worked example 5: duty cycle from the inductor voltage
:::given
A boost converter in steady state with continuous current. The inductor voltage is +15 V for the first part of each period $T_s$ (switch on) and −45 V for the rest.
:::find
The duty cycle.
:::idea Volt-seconds up equal volt-seconds down.
:::step Volt-second balance
$15D = 45(1 - D)$
:::step Solve
$60D = 45$
:::step Check
on: $V_{in} = 15$ V; off: $15 - V_o = -45$, so $V_o = 60$ V $= 15/(1 - 0.75)$
:::answer
$D = $ **0.75**.
:::more **Three steps down cost as much time as one step up is long.**

**Wrong turns**
- 15/60 = 0.25.
- 45/15 = 3.
- V_o = 45: that is V_o − V_s.

**Short:** D = 45/(15 + 45) ✓ off voltage over the sum.

**Which converter fits the same picture?** Buck: V_o = 45, V_s = 60, D = 0.75 ✓ also possible. The statement "boost" gives V_s = 15, V_o = 60.

**Input : output = 1 : 4**, currents 4 : 1.

**Ripple** at 25 kHz, 0.5 mH: 15 · 30 µs/0.5 mH = 0.9 A.

**If the off voltage in the picture is not flat** but falls: capacitor too small: the balance is done with areas.

**A picture with a third part at 0 V:** discontinuous: 15 t₁ = 45 t₂, rest zero: D cannot be found from the ratio alone: one needs times.
:::remember **15D = 45(1 − D).**
```

```example Worked example 6: average inductor and capacitor voltage
:::given
A boost converter from $V_{dc}$ with a self-commutating switch at duty cycle $\delta$, in steady state.
:::find
The average voltage across the inductor and across the capacitor.
:::idea In the steady state a coil has no average voltage, a capacitor no average current.
:::step The inductor
steady state, so its average voltage is **0**
:::step The capacitor
it is across the output: $V_{dc}/(1 - \delta)$
:::answer
$V_L = 0$ and $V_C = \dfrac{V_{dc}}{1 - \delta}$.
:::more **A pendulum has no mean speed, a tank no mean inflow:** otherwise they would run away or overflow.

**Wrong turns**
- V_L = δV_dc.
- V_C = V_dc.
- V_C = 0, "since it is symmetrical to L": for C the **current** has the mean 0.

**Two laws for every converter in steady state**

| part | mean is zero |
|---|---|
| L | voltage |
| C | current |

They solve half of all questions here.

**Why?** V_L average ≠ 0 would mean that the current ends each period higher than it began.

**Consequence:** around a loop only the averages of switch and source remain: mean of v_switch = V_dc ✓; mean diode voltage = V_o − V_dc.

**Consequence for C:** mean diode current = load current ✓ next example.

**In transformers** the same law: no dc voltage on a winding: "volt-second balance", flux reset.
:::remember **V_L = 0, V_C = V_o.**
```

## Currents in a boost chopper

The inductor is in series with the source, so the **source current is the inductor current**, $I_L$. The diode passes $I_L$ to the output only during $(1 - D)T$, and the capacitor has no average current, so the **load current equals the average diode current**:

$$I_o = (1 - D)I_L \;\Rightarrow\; I_L = I_s = \frac{I_o}{1 - D}$$

The same comes from power balance: $V_sI_s = V_oI_o$ with $V_o = V_s/(1 - D)$.

The switch carries $I_L$ during $DT$, so its average is $DI_L$ and its rms (small ripple) is $\sqrt D\,I_L$.

**Resistance seen by the source.** $R_{in} = V_s/I_s$. Put $V_s = (1 - D)V_o$ and $I_s = I_o/(1 - D)$:

$$R_{in} = \frac{(1 - D)V_o}{I_o/(1 - D)} = (1 - D)^2R$$

```formula
$$I_s = I_L = \frac{I_o}{1 - D} \qquad I_{D,avg} = I_o = (1 - D)I_L \qquad I_{sw,avg} = DI_L \qquad R_{in} = (1 - D)^2R$$
- Switch rms $\approx \sqrt D\,I_L$; diode rms $\approx \sqrt{1 - D}\,I_L$.
```

```example Worked example 7: load voltage and diode current
:::given
A boost from 20 V, duty cycle 0.5, inductor current 4 A (continuous), large output capacitor.
:::find
The average load voltage and the average diode current.
:::idea The coil's current goes to the output only while the switch is off.
:::step Output
$V_o = 20/(1 - 0.5) = 40$ V
:::step Diode
it carries 4 A for half of each period: $0.5 \times 4 = 2$ A
:::answer
**40 V and 2 A.**
:::more **A postman who comes only every second day brings double on that day.**

**Wrong turns**
- 4 A: coil.
- D and 1 − D equal here, so a slip stays hidden: with D = 0.4 it would show.
- I_o = 40/R unknown: not needed: I_o = I_D = 2 A, R = 20 Ω.

**Power:** 20 · 4 = 80 = 40 · 2 ✓.

**The switch:** 2 A mean, 2.83 A rms, blocks 40 V.

**Capacitor current:** +2 A in the off time (4 − 2), −2 A in the on time ✓ mean 0; rms 2 A: much: boosts need good capacitors: in the buck the coil sits at the output and the capacitor has an easy life.

**Ripple:** ΔV = I_oDT/C.

**Change one thing:** D = 0.75 with the same coil current: 80 V and 1 A: same power.

**Remember the sides:** buck: smooth output, pulsing input; boost: smooth input, pulsing output; buck-boost: both pulsing.
:::remember **I_o = I_D = (1 − D)I_L.**
```

```example Worked example 8: average source current
:::given
A boost from 12 V: inductor 100 µH, MOSFET switched at 250 kHz with duty ratio 0.4, capacitor 470 µF, load 20 Ω. All ideal.
:::find
The average source current.
:::idea Power in equals power out.
:::step Output
$V_o = 12/0.6 = 20$ V
:::step Power
$20^2/20 = 20$ W
:::step Source current
$20/12$
:::answer
$5/3$ **A**.
:::more **The bill at the entrance equals the meals inside:** no loss.

**Wrong turns**
- I_o = 1 A given.
- 1 · 0.6 = 0.6 A: turned round.
- 100 µH and 470 µF worked in: decoys, but they allow the check that the current is continuous.

**Is it continuous?** ΔI/2 = 0.096 A (example 12) < 1.67 ✓. One should test that when L is small or R large.

**Second way:** R_in = 0.6² · 20 = 7.2 Ω: 12/7.2 = 1.667 ✓.

**Border resistance:** K = D(1 − D)² = 0.144 = 2L/(RT): R = 200 µ/(0.144 · 4 µ) = 347 Ω.

**With efficiency 90%:** 1.85 A.

**Answer form:** "5/3" or 1.67: numerical answers accept a range: give 1.67.
:::remember **I_s = P_o/V_s.**
```

```example Worked example 9: resistance seen by the source
:::given
A boost from 15 V: 1 mH, switch at 25 kHz, duty 0.6, load 10 Ω.
:::find
The average resistance $R_{in}$ seen by the source.
:::idea The boost makes the load look smaller.
:::step $R_{in} = (1 - D)^2R$
$0.4^2 \times 10$
:::step Check
$V_o = 37.5$ V, $P = 140.6$ W, $I_s = 9.375$ A, $15/9.375 = 1.6$
:::answer
$R_{in} = $ **1.6 Ω**.
:::more **A strong man behind a lever seems weaker to the one who pushes:** the lever changes the feeling.

**Wrong turns**
- 10 · 0.4 = 4.
- 10/0.16 = 62.5.
- D² · R = 3.6.

**As a transformer:** ratio n = 1/(1 − D) = 2.5: resistance seen from the input R/n² ✓ the same rule.

**For the others:** buck R/D²; buck-boost R(1 − D)²/D².

**Best use: solar panel:** it gives its maximum power only at one resistance; by moving D the load is "adjusted": MPPT. With a boost one can only make it smaller (0 to R); with a buck only larger: so the choice depends on the panel ✓ a frequent GATE question: "which converter can always track the maximum?": buck-boost.

**Example:** panel best at 1.6 Ω: D = 0.6 here is just right; at 4 Ω: D = 0.37.
:::remember **R_in = (1 − D)²R.**
```

```example Worked example 10: rms switch current
:::given
A boost raises 360 V to 400 V at 4 kW; continuous, nearly flat inductor current.
:::find
The rms current in the switch.
:::idea The switch carries the input current for a small part of the time.
:::step Duty
$1 - D = 360/400 = 0.9$, $D = 0.1$
:::step Input current
$4000/360 = 11.1$ A
:::step Switch rms
$11.1 \times \sqrt{0.1}$
:::answer
About **3.51 A**. (11.1 A is the inductor current, 1.11 A the switch average.)
:::more **A short but strong rain:** the mean says little, the gutter must bear the strength.

**Wrong turns**
- 10 A (output current) · √0.1.
- 11.1 · 0.1 = 1.11.
- √0.9: diode: 10.5 A.

**Check:** 3.51² + 10.54² = 123.4 = 11.11² ✓.

**MOSFET loss** with 0.1 Ω: 1.23 W: tiny; the diode with 1 V: 10 W: here the diode is the hot one. This is typical when V_s is near V_o.

**When V_s = 200 V** (D = 0.5): 20 · 0.707 = 14.1 A: 16 times the loss: low input is the hard case.

**Where the numbers come from:** the front stage of a 4 kW charger.

**Rule for the three quantities**

| | mean | rms |
|---|---|---|
| coil | I | I |
| switch | DI | √D I |
| diode | (1 − D)I | √(1 − D) I |
:::remember **I_rms = I_s√D.**
```

<!-- paper: 2025 -->
```example Worked example 11: a current source switched into a battery
:::given
A constant current source $I = 10$ A. A power MOSFET across it is on for a duty cycle 0.4; when it is off, the current flows through a diode into a battery $V = 15$ V.
:::find
The power delivered by the current source.
:::idea A current source gives power only when there is voltage across it.
:::step Voltage across the source
0 while the MOSFET is on, 15 V while it is off
:::step Average
$(1 - 0.4) \times 15 = 9$ V
:::step Power
$9 \times 10$
:::answer
**90 W**, all of it into the battery. (Using $D$ instead of $1 - D$ gives 60 W.) This is the output half of a boost: the switch shorts the source during $DT$.
:::more **A stubborn stream:** it flows always with 10; work is only done when it falls from a height.

**Wrong turns**
- 10 · 15 = 150: always off.
- 60 W.
- 0: "steady current makes no power".

**Mean current into the battery:** 6 A: 6 · 15 = 90 ✓.

**What is the current source?** The coil of a boost with large L. V_s would then be 9 V: 15/9 = 1/(1 − 0.4) ✓.

**Danger:** with a current source the switch may never stand open without the diode path; with a voltage source a switch may never short it. Two twin laws of power electronics.

**Change one thing:** duty 0.8: 30 W: more "on" gives **less** power here: opposite to the buck.

**Current source inverter** works by the same rule: always two switches closed.
:::remember **P = I·V·(1 − D).**
```

## Ripple and peak current

While S is on, $v_L = V_s$, so the inductor current rises by

$$\Delta I = \frac{V_s\,DT}{L} = \frac{V_sD}{fL}$$

The peak current (in the inductor, the switch, the diode and the source) is $I_L + \Delta I/2$.

While S is on, the capacitor alone feeds the load, so it loses $I_o\,DT$ of charge: $\Delta V_o = I_oD/(fC)$.

```formula
$$\Delta I = \frac{V_sD}{fL} \qquad I_{peak} = I_L + \frac{\Delta I}{2} \qquad \Delta V_o = \frac{I_oD}{fC}$$
```

```example Worked example 12: peak-to-peak source current ripple
:::given
The boost of Worked example 8: 12 V, 100 µH, 250 kHz, $D = 0.4$.
:::find
The peak-to-peak source current ripple.
:::idea While the switch is on the whole source voltage lies on the coil.
:::step On time
$0.4/250\,000 = 1.6$ µs
:::step Ripple
$\Delta I = 12 \times 1.6\times10^{-6}/(100\times10^{-6})$
:::answer
**0.192 A.** (The source current is the inductor current.)
:::more **While the hammer is lifted:** the whole source pulls at the coil.

**Wrong turns**
- V_o = 20 V used.
- Off time: (20 − 12) · 2.4 µs/100 µH = 0.192 ✓ second way.
- 250 Hz.

**Relative:** 0.192/1.667 = 11.5%.

**Peak and valley:** 1.763 and 1.571 A.

**Units:** V · µs/µH = A: 12 · 1.6/100 ✓ no powers of ten.

**Largest ripple at which D?** For fixed V_o: V_oD(1 − D)T/L: at D = ½.

**Why does the source like the boost?** Its current is never cut: small ripple, small input filter: therefore the boost is taken for power factor correction and fuel cells.

**Output ripple:** ΔV = 1 · 1.6 µs/470 µF = 3.4 mV.

**Change one thing:** L halved: 0.384 A.
:::remember **ΔI = V_s·DT/L.**
```

<!-- paper: 2024 -->
```example Worked example 13: peak inductor current
:::given
A boost from 20 V with $L = 2$ mH at 500 Hz, continuous current, ripple-free output of 40 V across a 10 Ω load.
:::find
The peak inductor current.
:::idea Average, plus half of the ripple.
:::step Duty
$40 = 20/(1 - D)$, so $D = 0.5$
:::step Average inductor current
$I_o = 4$ A, $I_L = 4/0.5 = 8$ A
:::step Ripple
$\Delta I = 20 \times 0.5 \times 2\times10^{-3}/(2\times10^{-3}) = 10$ A
:::step Peak
$8 + 10/2$
:::answer
**13 A.**
:::more **High waves on a moderate sea:** here the waves are larger than the sea is deep, almost.

**Wrong turns**
- 8 or 18: whole ripple added.
- 4 + 5 = 9: load current as the mean.
- T = 0.5 ms (2 kHz).

**Lowest:** 8 − 5 = 3 A > 0: continuous ✓ must be checked, since ΔI is so big. At R above 16 Ω it would be discontinuous.

**Does the iron bear it?** Flux follows the peak: L I_p = 26 mWb-turns.

**A better design:** 5 kHz: ΔI = 1 A, peak 8.5 A: the same work with half of the iron.

**rms of the coil:** √(64 + 100/12) = 8.5 A.

**Pattern for all "peak" questions:** (1) D; (2) mean coil current from the load; (3) ripple from the on time; (4) add half.
:::remember **I_L = I_o/(1 − D), peak = I_L + ΔI/2.**
```

## The edge of continuous conduction (boost)
<!-- exam: gate -->

As in the buck, the inductor current is a triangle whose average is $I_L$. It just touches zero when

$$I_L = \frac{\Delta I}{2} = \frac{V_sDT}{2L}$$

and below that the current is discontinuous (and $V_o$ rises above $V_s/(1 - D)$). At the boundary the current rises from 0 to $\Delta I$ during $DT$ and falls back to 0 exactly at the end of the period.

```formula
$$\text{Boundary: } I_L = \frac{I_o}{1 - D} = \frac{V_sDT}{2L} \;\Rightarrow\; L_{crit} = \frac{V_sDT(1 - D)}{2I_o} = \frac{D(1 - D)^2R}{2f}$$
```

```example Worked example 14: inductor at the boundary
:::given
A boost regulates 48 V from 24 V at 120 W, 50 kHz, and works at the boundary of continuous and discontinuous conduction.
:::find
The boost inductor (µH).
:::idea At the border the current falls just to zero, so the ripple is twice the average.
:::step Duty
$48 = 24/(1 - D)$, $D = 0.5$
:::step Input current
$120/24 = 5$ A $= I_L$
:::step Boundary
$\Delta I = 2I_L = 10$ A
:::step $L = V_sDT/\Delta I$
$24 \times 0.5 \times 20\times10^{-6}/10$
:::answer
$L = 24$ **µH**.
:::more **The ball just touches the ground at each jump.**

**Wrong turns**
- I_L = 120/48 = 2.5 A: 48 µH.
- ΔI = 5: 48 µH: half.
- T = 50 µs.

**Peak:** 10 A; the switch closes at zero current and the diode dies out by itself: no reverse recovery loss: "critical conduction mode": popular in small supplies up to 300 W.

**By the K-table:** D(1 − D)² = 0.125 = 2L/(RT); R = 48²/120 = 19.2: L = 0.125 · 19.2 · 20/2 = 24 µH ✓.

**Larger L:** continuous; smaller: discontinuous: V_o would rise if D stayed.

**Half the load (60 W):** border at 48 µH: so light load wants the larger coil: design for the lightest load that should still be continuous.

**Change one thing:** 100 kHz: 12 µH.
:::remember **ΔI = 2I_L, L = V_sDT/ΔI.**
```

<!-- paper: 2026 -->
```example Worked example 15: input voltage from a boundary waveform
:::given
A boost: the inductor current rises from 0 to 6 A in the first 10 µs and falls to 0 in the next 10 µs of each cycle. $R = 10$ Ω, $C = 500$ µF, output ripple negligible.
:::find
$V_{dc}$.
:::idea The triangle's average is half its height. Then power in equals power out.
:::step The current just reaches zero at the end of the period
the formula of continuous conduction still holds: $D = 10/20 = 0.5$, $V_o = 2V_{dc}$
:::step Average inductor (input) current
the triangle's average: $6/2 = 3$ A
:::step Power balance
$V_{dc} \times 3 = (2V_{dc})^2/10$
:::step Solve
$30 = 4V_{dc}$
:::answer
$V_{dc} = $ **7.5 V**.
:::more **A saw blade without gaps:** its mean is half of its tooth.

**Wrong turns**
- 6 A as the mean.
- V_dc · 3 = V_dc²/10.
- D = 10/10 = 1.

**Second way:** I_o = (1 − D) · 3 = 1.5 A: V_o = 15 V; V_dc = 7.5 ✓ faster.

**The coil:** 7.5 · 10 µs/6 = 12.5 µH.

**C = 500 µF** only says "output smooth".

**If there were a gap** (falls to 0 at 15 µs, rest till 20): then V_o = V_dc(1 + 10/5) = 3V_dc; mean current ½ · 6 · 15/20 = 2.25 A; V_dc · 2.25 = 9V_dc²/10: 2.5 V. So look at the time axis exactly.

**What the question tests:** reading: rise time = on; fall time = off; touching zero = border; power balance.
:::remember **At the border: I_s = peak/2, D from the times.**
```

## Discontinuous conduction into a battery
<!-- exam: gate -->

When a boost charges a **fixed-voltage battery** $E$ from a lower source $V_s$, the output cannot rise, so the duty ratio no longer sets the output. Instead, check whether the current reaches zero:
1. On time: $i_L$ rises from 0 by $V_sDT/L$.
2. Off time: $v_L = V_s - E$ (negative), so the current falls at $(E - V_s)/L$ and reaches zero after $t_f = L\,I_{peak}/(E - V_s)$.
3. If $DT + t_f < T$, the current is **discontinuous**: it stays at zero for the rest of the period.

The energy (or power) is then found from the triangle of current.

```example Worked example 16: power from one battery to another
:::given
A boost converter: battery B1 = 50 V, $L = 5$ mH, switch at 5 kHz with duty 0.4, diode to battery B2 = 150 V. Steady state, ideal parts.
:::find
The power transferred from B1 to B2.
:::idea Check first: is the coil empty before the period ends? Then the average is only a part of the triangle.
:::step On time
$T = 200$ µs, $DT = 80$ µs; peak $= 50 \times 80\times10^{-6}/(5\times10^{-3}) = 0.8$ A
:::step Fall time
$v_L = 50 - 150 = -100$ V; $t_f = 5\times10^{-3} \times 0.8/100 = 40$ µs
:::step Conduction mode
$80 + 40 = 120$ µs $< 200$ µs: **discontinuous**
:::step Average inductor (B1) current
$\dfrac12 \times 0.8 \times 120/200 = 0.24$ A
:::step Power
$50 \times 0.24 = 12$ W (check: B2 gets $150 \times \tfrac12 \times 0.8 \times 40/200 = 12$ W)
:::answer
**12 W.**
:::more **Pumping by the bucket:** each bucket is emptied completely, then a rest.

**Wrong turns**
- "V_o = V_s/(1 − D) = 83 V": does not fit with 150: a sign that it is discontinuous ✓ quickest test: for continuous D would have to be ⅔.
- Mean ½ · 0.8 = 0.4 A: 20 W.
- Only the on part: 0.16 A · 50 = 8 W.

**Energy per bucket:** ½ L I² = ½ · 5 mH · 0.64 = 1.6 mJ; at 5 kHz 8 W come **out of the coil**; while it empties B1 pushes along and gives 4 W more ✓ 12 W.

**B2's current:** 0.08 A.

**D ⅔:** then just continuous? 50 · 133 = 100 · 67 ✓: border and any mean current possible: with two batteries D above ⅔ lets the current grow without limit: only r stops it.

**D doubled to 0.8:** beyond. For D < ⅔ power ~ D²: D = 0.2: 3 W.

**Used:** battery balancing in electric cars.
:::remember **Discontinuous: I = ½·I_p·(T_on + T_fall)/T.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks for the boost ratio and simple timing:
- $V_o/V_s = 1/(1 - D)$ (AE PHE 2024);
- the on time (pulse width) from the off time and the voltages (AE PHE 2024: 200 µs);
- what happens when the pulse width is halved at a fixed frequency (AEGCL 2023: 600 V becomes 300 V).

```remember
- Boost: $V_o = V_s/(1 - D) = V_sT/T_{off}$.
- Find $T$ from $T_{off}$ first, then $T_{on} = T - T_{off}$.
```

### What GATE asks
<!-- exam: gate -->

GATE asks for currents and ripple, and sets traps with the boundary and with a battery load:
- source current $= I_L = I_o/(1 - D)$; diode average $= I_o$; $R_{in} = (1 - D)^2R$;
- ripple $V_sDT/L$ and peak $I_L + \Delta I/2$;
- at the boundary the inductor current is a triangle from 0, with average $\Delta I/2$;
- into a fixed battery, check for discontinuous conduction and use the triangle.

```remember
- On: $v_L = V_s$; off: $v_L = V_s - V_o$.
- Boundary: $I_L = V_sDT/(2L)$.
- Power out = power in: the fastest check on any boost answer.
```
