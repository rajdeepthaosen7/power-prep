Phase control chops every half cycle. There is a second, gentler way to give a load less power: let a few **whole cycles** through, then block a few whole cycles, and repeat. An electric oven does not care whether its power comes in chopped half cycles or in bursts of whole cycles, because its temperature changes over minutes. This note explains this **integral cycle control**, derives its rms voltage and power factor, shows where it can and cannot be used, and then builds the **three-phase** ac voltage controller from three single-phase ones.

## Switching whole cycles: integral cycle control

**How it works.** The same pair of anti-parallel thyristors (or a TRIAC) is used, but they are fired differently:
- For $n$ cycles they are fired at $\alpha = 0$, right at each zero crossing. The load gets $n$ full, clean sine cycles.
- For the next $m$ cycles they get no gate pulses at all. The load gets nothing.
- Then the pattern repeats. One control period is $N = n + m$ cycles.

This is also called **on-off control**, **burst firing** or **zero-crossing (zero-voltage) switching**. Think of a person pressing a doorbell for 3 seconds out of every 5: the bell rings fully when it rings, and the share of time decides how much it rings in all.

![Integral cycle control: 3 cycles on and 2 cycles off (N = 5, k = 0.6); every cycle that passes is a complete sine wave, switched on and off at a zero crossing](fig:pe6-icc)

**Why switch at the zero crossing?** At a zero crossing the voltage is zero, so the current starts from zero smoothly (with a resistor). There is no sudden jump of current, so there is very little radio interference (EMI) and no stress on the thyristor. Phase control, in contrast, switches the current on suddenly in the middle of each half cycle.

### The rms voltage, power and power factor of on-off control

Call $k = \dfrac{n}{N} = \dfrac{n}{n + m}$ the **duty cycle** (the share of cycles that are on).

**rms voltage.** During the on cycles $v_o^2$ has its full mean value $V_s^2$; during the off cycles it is 0. Averaged over the whole period of $N$ cycles:
$$V_o^2 = \frac{n\,V_s^2 + m \times 0}{n + m} = kV_s^2 \qquad\Rightarrow\qquad V_o = V_s\sqrt{k}$$

**Power** (resistive load): $P = \dfrac{V_o^2}{R} = k\,\dfrac{V_s^2}{R} = k\,P_{full}$. The power is simply proportional to the share of on cycles. That is the attraction: the heater power can be set in neat steps.

**Power factor.** The supply current has rms value $I_o = V_o/R = \sqrt{k}\,V_s/R$, so the supply gives $V_sI_o$ volt-amperes:
$$\text{pf} = \frac{P}{V_sI_o} = \frac{kV_s^2/R}{V_s \cdot \sqrt{k}V_s/R} = \sqrt{k}$$

```formula
Integral cycle control, $n$ cycles on out of $N = n + m$, duty $k = n/N$ (resistive load):
$$V_o = V_s\sqrt{k}, \qquad P = kP_{full}, \qquad \text{pf} = \sqrt{k}$$
```

Notice: the power factor is below 1 even though every cycle that passes is a perfect sine in phase with the voltage. The reason is that the supply current is "lumpy": it flows for some cycles and not others, so its rms value is bigger than the steady current that would carry the same power.

```example Worked example 1: a heater with 3 cycles on and 2 off
:::given
A 230 V, 50 Hz supply feeds a 23 Ω heater through an ac switch with integral cycle control: 3 cycles on, 2 cycles off.
:::find
The rms load voltage, the power and the input power factor.
:::idea Whole cycles on, whole cycles off, like an iron that switches itself on and off.
:::step Duty cycle
$k = \dfrac{3}{3 + 2} = 0.6$
:::step rms voltage
$V_o = 230\sqrt{0.6} = 230 \times 0.775 = 178.2$ V
:::step Full power
$P_{full} = \dfrac{230^2}{23} = \dfrac{52900}{23} = 2300$ W
:::step Power
$P = 0.6 \times 2300 = 1380$ W
:::answer
**178.2 V, 1380 W, power factor $\sqrt{0.6} = 0.775$.**
:::more **An oven that is on for three minutes and off for two:** the cake does not notice.

**Wrong turns**
- 230 · 0.6 = 138.
- pf 0.6.
- 3/2.

**Finish:** 0.6 · 2300 = 1380 W; pf = √0.6 = 0.775 ✓.

**Current while on:** 10 A; rms over all 7.75 A.

**Each SCR:** 10/√2 · √0.6 = 5.48 A rms ✓; average 10√2/π · 0.6 = 2.7 A.

**Finest step:** with 5 cycles: 20%; with 50 cycles (1 s): 2% ✓: more cycles: finer, slower.

**Advantage:** switching at zero: no radio noise, no jump ✓; disadvantage: slow pulses: lamps flicker, network voltage nods.

**Which frequencies appear?** Around 50 Hz: 40, 60 Hz: "sub- and interharmonics" ✓ MCQ: no 3rd, 5th.

**Not for motors:** they would jerk.
:::remember **P = kP_full, V_o = V√k, pf = √k.**
```

```example Worked example 2: choosing the cycles for a quarter of the power
:::given
The same 2300 W heater.
:::find
An on-off pattern that gives 575 W, and the power factor then.
:::idea A quarter of the power is one cycle in four.
:::step Required duty
$k = \dfrac{575}{2300} = 0.25$
:::step A pattern
1 cycle on out of 4 (1 on, 3 off), or 5 on out of 20
:::step Power factor
$\sqrt{0.25} = 0.5$
:::answer
**1 cycle on, 3 off; pf = 0.5.** (Low power settings give a poor power factor.)
:::more **A quarter of the day working = a quarter of the work.**

**Wrong turns**
- √k confusion: V = 115 V (half), power a quarter ✓.
- 1 on, 4 off: 20%.
- pf 0.25.

**Phase control for the same 575 W:** α ≈ 113°: pf also 0.5 ✓ (next example's truth).

**Best pattern:** 1 of 4 rather than 5 of 20: shorter pause: less flicker, smoother temperature ✓: modern controllers spread the "on" cycles evenly (burst firing with distribution).

**Three heaters** switched one after the other: the network sees an almost steady load ✓.

**33%:** 1 on, 2 off.

**Energy per hour:** 0.575 kWh.

**With half cycles instead of whole:** finer, but dc if badly spread: positive and negative must balance ✓.

**k from temperature control:** a PI controller gives k: PWM with a period of 1 s.
:::remember **k = share of the power.**
```

```example Worked example 3: the same power by the two methods
:::given
A resistive load is to get half its full power, (a) by phase control and (b) by integral cycle control.
:::find
The firing angle or duty needed, and the input power factor in each case.
:::idea The source current's rms only depends on the power, not on how one cuts.
:::step Phase control
half the $v^2$ area of each half cycle is needed: $\alpha = 90°$ (previous note, Worked example 3); pf $= V_o/V_s = \sqrt{0.5}$
:::step Integral cycle
$k = 0.5$, e.g. 1 on, 1 off; pf $= \sqrt{0.5}$
:::step Why the same
for any resistive load $P = V_o^2/R$ and pf $= P/(V_sI_o) = V_o/V_s = \sqrt{P/P_{full}}$, whatever the method
:::answer
**Both give pf = 0.707.** The methods differ in their harmonics, not in the power factor: phase control gives harmonics of the supply frequency (150 Hz, 250 Hz ...); on-off control gives none of those, but gives slow, **sub-harmonic** flicker below 50 Hz.
:::more **Two ways to give half a loaf:** each slice cut in two, or every second slice.

**Wrong turns**
- Integral cycle: pf 1 "because sine": no ✓: 0.707.
- α = 45°.

**So where is the difference?**

| | phase control | integral cycle |
|---|---|---|
| pf | √k | √k |
| fundamental lags | yes | no |
| harmonics | 3, 5, 7 | below and beside 50 Hz |
| noise | radio | none |
| speed | 10 ms | seconds |
| for | lamps, motors | ovens |

✓ the comparison is asked as statements.

**Why is pf equal?** pf = P/(V I) = I²R/(V I) = I R/V: only the rms of I counts, and this follows from P ✓: true for every kind of cutting.

**A transformer** (tap) at half power: V = 0.707, pf = 1 ✓: the clean way.
:::remember **pf = √(P/P_full) for a resistor.** Phase control: more harmonics.
```

### Where on-off control can and cannot be used

The output of on-off control is "bursty". Its pattern repeats every $N$ cycles, that is at a frequency of $f/N$, which is **below** the supply frequency. These low frequencies (sub-harmonics) decide where it can be used.
- **Good:** loads with a large **thermal time constant**: ovens, furnaces, water heaters, soldering irons. Their temperature takes minutes to change, so a burst pattern repeating every fraction of a second averages out completely.
- **Bad:** lamps (they would visibly flicker at $f/N$), motors (the torque would pulse; the speed would wobble), and loads that need a smooth voltage. These use phase control.

```example Worked example 4: how fast the pattern repeats
:::given
A 50 Hz supply, integral cycle control with 4 cycles on and 6 off.
:::find
The power share, the repetition frequency of the pattern, and whether it suits a lamp.
:::idea The pattern repeats only after all ten cycles.
:::step Duty
$k = 4/10 = 0.4$, so 40 % power
:::step One period
10 cycles of 20 ms $= 200$ ms
:::step Repetition frequency
$1/0.2 = 5$ Hz
:::answer
**40 % power, repeating at 5 Hz.** A lamp would flicker 5 times a second, which the eye sees clearly: fine for a heater, not for a lamp.
:::more **A blinking of five times a second:** the eye hates it, the iron plate does not mind.

**Wrong turns**
- 50/4 = 12.5 Hz.
- 5 s.
- Power √0.4.

**The eye is most sensitive** near 8 to 10 Hz; above 50 it sees nothing ✓.

**Heater time constant** of minutes: averages easily: rule: pattern time ≪ thermal time ✓.

**2 on, 3 off** gives the same power at 10 Hz: worse for the eye, better for the heater: neither good for lamps.

**Voltage flicker:** a 10 kW oven pulls the house voltage by 1 to 2% in this rhythm: lamps of the neighbour nod ✓: standard sets limits.

**Common divisor:** 4 and 6: could be written 2 and 3 ✓: smallest pattern.

**Phase control for lamps:** 100 Hz: unseen.

**rms** = 0.632.
:::remember **Slow for lamps, fine for heaters.**
```

## Three-phase ac voltage controllers

To control a three-phase load (a heater bank, or an induction motor while it starts), put a pair of anti-parallel thyristors in each line. There are three common ways to connect them.

![Three-phase ac voltage controller: a pair of anti-parallel thyristors in each of the three lines (T1-T4 in line a, T3-T6 in line b, T5-T2 in line c) feeding a star-connected load with no neutral wire](fig:pe6-3ph)

| Connection | How it is made | What happens | Why it is chosen |
|---|---|---|---|
| Star load **with** neutral | three single-phase controllers, each between a line and the neutral | each phase works on its own, exactly as in the first note | simple; but the 3rd harmonic currents of the three phases are in phase and **add up in the neutral** (the neutral may carry more than a line) |
| Star load **without** neutral (three-wire, full-wave, six thyristors) | one pair in each line, load star point not connected | current needs a path in **two** lines at once: at least two thyristors in different lines must conduct together | no neutral, no triplen currents in the lines; the usual circuit, e.g. the induction-motor **soft starter** |
| Thyristor pairs **inside** a delta load | one pair in series with each branch of the delta | each branch is a single-phase controller on the **line** voltage | the triplen harmonic currents **circulate inside the delta** and do not reach the supply lines; this is how a three-phase thyristor-controlled reactor is connected |

### How the six-thyristor controller is fired

In the three-wire controller, current flows out through one line and back through another. So **two** thyristors must be on at once, one passing current out of a line and one passing it back into another line.
- The six thyristors are numbered in the order they are fired (T1 to T6, like a three-phase bridge), and their pulses are **60° apart**.
- Each thyristor gets **two** pulses, 60° apart (or one long pulse), so that a partner in another line is always fired along with it.
- The firing angle $\alpha$ of T1 is measured from the zero crossing of the **phase** voltage $v_a$.

**Why the control range ends at 150° for a resistive load.** T1 (line a) can pass current only together with a thyristor in line b or line c, and only while the line voltage between them pushes current forward.
- The line voltage $v_{ab} = v_a - v_b$ leads $v_a$ by 30°, so it is $\sqrt3V_m\sin(\omega t + 30°)$: it falls to zero at $\omega t = 150°$.
- The line voltage $v_{ac}$ lags $v_a$ by 30°: $\sqrt3V_m\sin(\omega t - 30°)$; it falls to zero at $\omega t = 210°$.
- T1's first pulse at $\alpha$ is paired with line b, and its second pulse, 60° later, with line c. If $\alpha \ge 150°$, at the first pulse $v_{ab}$ is already negative, and at the second pulse ($\alpha + 60° \ge 210°$) $v_{ac}$ is already negative too. Nothing can conduct.

So with a resistive load the output falls to zero at $\alpha = 150°$: the **control range is $0 \le \alpha \le 150°$** (not 180° as in the single-phase controller). With an inductive load it starts at the load angle $\phi$, as before.

```remember
- Three-phase, three-wire (six thyristors), resistive star load: control range $0$ to $150°$, measured from the phase voltage zero; pulses 60° apart, each thyristor fired twice (double pulsing) or with a long pulse.
- Star with neutral: triplen currents flow in the neutral. Thyristors inside a delta: triplen currents circulate in the delta, not in the lines.
- Main use: **soft starting** of induction motors, and lamp, heater and reactor control.
```

### The soft starter

An induction motor switched straight onto the supply takes 5 to 7 times its full-load current while it starts. A three-phase ac voltage controller can start it gently: it begins with a large firing angle (low voltage) and reduces $\alpha$ step by step until the motor gets the full voltage; then a bypass contactor usually shorts out the thyristors so they do not waste power while the motor runs.

Why it works: in an induction motor at standstill the current is proportional to the applied voltage, and the torque is proportional to the **square** of the voltage. So lowering the voltage lowers the current in proportion, and the torque even faster.

```example Worked example 5: starting an induction motor at reduced voltage
:::given
An induction motor started directly on full voltage draws 6 times full-load current and gives 1.8 times full-load torque. A soft starter applies 50 % voltage at the start.
:::find
The starting current and starting torque.
:::idea Less voltage, less current in step, but torque with the square.
:::step Current follows the voltage
$6 \times 0.5 = 3$ times full-load current
:::step Torque follows the square of the voltage
$1.8 \times 0.5^2 = 1.8 \times 0.25 = 0.45$ times full-load torque
:::answer
**3 times full-load current and 0.45 times full-load torque.** The current halves, but the torque falls to a quarter: the motor must have a light load at starting (a fan or a pump, not a loaded conveyor).
:::more **Pressing the pedal half:** the engine pulls only a quarter as strongly.

**Wrong turns**
- 0.9: linear.
- Current 1.5: squared.
- Same as autotransformer: there the **line** current is 1.5 ✓.

**Does it start?** Pump at standstill needs 0.1 to 0.3: yes; loaded conveyor (1.0): no ✓.

**Voltage for 0.8 T_fl:** √(0.8/1.8) = 0.667: current 4 pu ✓.

**Ramp:** from 40% to 100% within 5 to 20 s: soft; also soft stop: against water hammer ✓.

**Harmonics** only during the ramp; afterwards a contactor bypasses: no loss.

**Saves energy?** At low load a little.

**Compare**

| | line current | torque |
|---|---|---|
| direct | 6 | 1.8 |
| soft 50% | 3 | 0.45 |
| star-delta | 2 | 0.6 |

✓: star-delta is better per ampere, but jerky.
:::remember **I ∝ V, T ∝ V².**
```

```example Worked example 6: why the three-phase range ends at 150 degrees
:::given
A three-phase, three-wire ac voltage controller with a resistive star load; T1 in line a is fired at $\alpha$ (from the zero of $v_a$) with a second pulse 60° later.
:::find
The largest firing angle that still gives an output.
:::idea With three wires a current needs two phases at once. Beyond 150° there is no line voltage left that pushes it.
:::step The line voltage T1 can use first
$v_{ab} = \sqrt3V_m\sin(\omega t + 30°)$ is positive only up to $\omega t = 150°$
:::step The line voltage for the second pulse
$v_{ac} = \sqrt3V_m\sin(\omega t - 30°)$ is positive only up to $210°$
:::step Both closed at the same α
at $\alpha = 150°$ the first pulse meets $v_{ab} = 0$ and the second, at $210°$, meets $v_{ac} = 0$
:::answer
**150°.** The full range is $0 \le \alpha \le 150°$ for a resistive load.
:::more **A three-wire bridge needs two people on it at a time:** when no pair is left, it is over.

**Wrong turns**
- 180°: single-phase.
- 120°: bridge rectifier with R: that is counted from another zero ✓: 30° + 120° = 150°: the same instant!
- 210°.

**With neutral (four wires):** each phase alone: 180° ✓.

**Three regions**

| α | conducting |
|---|---|
| 0 to 60° | 3 and 2 in turn |
| 60 to 90° | always 2 |
| 90 to 150° | 2 or none |

✓ known from books: MCQ.

**Why a second pulse?** To close the way for two thyristors that must conduct together ✓: as in the bridge at start.

**With R-L:** φ to 150°.

**In a delta arrangement** (SCRs inside the delta): 180° again and triplens stay inside.

**Output at 150°:** zero.
:::remember **R load: 0 to 150°.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks the uses and the one-line facts:
- integral cycle (on-off) control is used for **heaters and furnaces** (large thermal time constant), not for lamps or motors;
- $V_o = V_s\sqrt{k}$ and power $\propto k$;
- the soft starter of an induction motor is a three-phase ac voltage controller.

```remember
- On-off control: $n$ whole cycles on, $m$ off; switched at zero voltage (little EMI); $V_o = V_s\sqrt{n/(n + m)}$, pf $= \sqrt{k}$.
- Phase control and on-off control give the same pf for the same power with a resistor; they differ in harmonics.
```

### What GATE asks
<!-- exam: gate -->

GATE has not asked integral cycle control or the three-phase controller in recent papers, but the textbook questions are:
- rms voltage, power and power factor for a given on-off pattern ($\sqrt{k}$);
- the range of $\alpha$ of the three-phase controller with a resistive load ($0$ to $150°$);
- where triplen harmonics go (neutral, or inside the delta).

```watchout
- The power is proportional to $k$, but the voltage to $\sqrt{k}$.
- The three-phase controller's range is 150°, not 180°.
```
