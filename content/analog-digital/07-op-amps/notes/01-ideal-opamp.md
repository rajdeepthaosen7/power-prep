## The idea: an amplifier so strong that you can forget it

Imagine a servant who is very strong and very quick, but has no idea of measure. If you ask for a glass of water, he empties the well over you. Alone he is useless. But give him one order: "**watch these two marks and do whatever is needed to keep them equal**". Now his strength is a gift, and the marks decide what happens, not he.

This servant is the **op-amp**. Its gain is huge and quite inexact. We never use the gain directly. We use it to keep two voltages equal, and a few resistors around it decide the result.

## What an op-amp is

An **operational amplifier** is a ready-made amplifier on a chip. It has two inputs, **non-inverting (+)** and **inverting (−)**, one output, and two supply pins, for example ±15 V. It amplifies the **difference** of its two inputs:

```formula
$$v_o = A\,(v_+ - v_-)$$
$A$ is the **open-loop gain**: about 200 000 for the old 741.
```

If + is higher, the output goes up. If − is higher, it goes down. The name comes from the analog computers of the 1940s, in which such amplifiers did mathematical operations: add, subtract, integrate. You will build all three in this chapter.

## Ideal vs real values

```remember
| Property | Ideal | 741 | Why we want it |
|---|---|---|---|
| Open-loop gain $A$ | ∞ | 200 000 | then only the resistors count |
| Input resistance | ∞ | 2 MΩ | takes no current from the source |
| Output resistance | 0 | 75 Ω | voltage does not drop under load |
| Bandwidth | ∞ | 1 MHz × gain | works at any frequency |
| CMRR | ∞ | 90 dB | ignores what is common to both inputs |
| Offset voltage | 0 | 1 mV | equal inputs give 0 |
| Slew rate | ∞ | 0.5 V/µs | output can jump |
```

## The output can never go beyond the supply

The op-amp makes no voltage of its own. It only connects the output more to the upper or more to the lower supply. So the output lies between the two **rails**, in real chips 1 to 2 V inside them. We call these ends $+V_{sat}$ and $-V_{sat}$.

```example Worked example 1: how small is too much?
$A = 2\times10^5$ and the output can reach ±13 V. Which input difference drives it to the end?
:::given $\given{A = 2\times10^5},\ \given{V_{sat} = 13\ \text{V}}$
:::find $v_+ - v_-$
:::idea Output over gain.
:::step Divide.
$13/(2\times10^5) = 65\ \mu\text{V}$
:::answer $\ans{65\ \mu\text{V}}$
:::more **A lever 200 kilometres long:** a fly on one end throws the other to the ceiling.

**Wrong turns**
- 13 · 2 · 10⁵.
- 65 mV: powers of ten ✓.
- "So an op-amp can't be used": with feedback it holds itself inside these 65 µV.

**This is the "virtual short":** in normal work v₊ − v₋ is some µV: practically 0 ✓: not because a wire is there, but because A is huge.

**Offset voltage** of a real op-amp: 1 to 5 mV: bigger than 65 µV: so without feedback the output lies at one rail even with both inputs grounded ✓: MCQ.

**With feedback and output 5 V:** difference 25 µV.

**Two golden rules (only with negative feedback and output inside the rails):** v₊ = v₋; no input current ✓.

**A falls with frequency:** 741: at 10 kHz only 100: then 5 V needs 50 mV: the rule gets weak.
:::remember **Without feedback the output is always at one end: a comparator.**
```

```example Worked example 2: no feedback at all (GATE 2005)
A sine goes to the − input of an op-amp without feedback. The + input is at ground. What does the output look like?
:::given no path from the output back
:::find the output wave
:::idea Whichever input is higher wins at once.
:::step Input above 0: the − input is higher.
output at $-V_{sat}$
:::step Input below 0.
output at $+V_{sat}$
:::answer $\ans{\text{a square wave, upside down against the input}}$
:::more **A referee with only two flags:** no "a little".

**Wrong turns**
- An amplified sine.
- In phase: − input turns over ✓.
- 0 V output at times: only for an instant.

**Duty:** 50%; with a reference of half the peak at +: the output is high as long as the sine is below: 240° = 66.7% ✓ frequent follow-up.

**How fast does it flip?** Slew rate: 26 V at 0.5 V/µs: 52 µs: slow: real comparators (LM311) 0.2 µs ✓.

**Noise at the crossing** makes many flips: cure: Schmitt trigger ✓ last lesson.

**Use:** zero crossing detector for thyristor firing, sine to square for counters ✓.

**Output levels:** ±13 V with ±15 supply; Zeners limit to 5 V for logic.

**How to know "no feedback":** search a way from output to an input: none.
:::remember **A comparator only asks: which one is higher?**
```

## The two golden rules (with negative feedback)

Lead a part of the output back to the **−** input. Suppose the − input is a little too low. Then the output rises, and through the feedback it lifts the − input, until the two are equal. If the − input is too high, the output falls and pulls it down. So the output always moves until the difference is nearly zero (it is $v_o/A$, some microvolts).

![The op-amp moves its output until the two inputs are equal](fig:ad7-servo)

```definition
1. **No current flows into the inputs.** (Input resistance infinite.)
2. **Virtual short: $v_+ = v_-$.** If + is at ground, then − is at 0 V too: a **virtual ground**.
```

Why "virtual"? In a real short current could flow from one to the other. Here none does. The two are equal only because the output works for it.

```watchout
Rule 2 holds only if two things are true:
- the feedback goes to the − input (negative feedback),
- the output is not at a rail.

In a comparator or a Schmitt trigger $v_+ \ne v_-$. After each calculation look: is my answer inside the rails?
```

## A circuit that drifts into saturation

An **integrator** has only a **capacitor** in its feedback. For dc a capacitor is a gap. So for dc there is no feedback, and the op-amp runs away.

```example Worked example 3: integrator with dc (GATE 2022)
An inverting integrator gets a constant positive input. The supplies are $+V_{CC}$ and $-V_{EE}$. What is the output after a long time?
:::given a capacitor as the only feedback, dc at the input
:::find final output
:::idea A constant current fills the capacitor without end.
:::step The output is a ramp, downwards because it inverts.
$v_o = -\dfrac{V}{RC}\,t$
:::step It cannot go below the rail.
stops at $-V_{EE}$
:::answer $\ans{-V_{EE}}$
:::more **A bath with a small steady inflow** always ends at the brim.

**Wrong turns**
- 0: "capacitor blocks dc": the input current still flows into it ✓.
- −V: gain −1.
- +V_CC: sign.

**Time:** 1 V, RC = 1 ms, rail 13 V: 13 ms ✓.

**Even without input:** offset 2 mV: 2 V per second: rail in some seconds ✓: therefore a real integrator has a large R_F parallel to C: gain limited to −R_F/R at dc: "lossy integrator" ✓.

**With R_F = 10R:** final value −10V.

**After saturation** the virtual short is dead: v₋ rises to the input ✓.

**Removing the input:** output stays (ideal): memory ✓: sample and hold.

**In control:** exactly the wind-up of the I part ✓.

**A sine input** without dc: fine: 1/(ωRC).
:::remember **Even the small offset of the op-amp does this. So real integrators have a large resistor across the capacitor.**
```

## Common-mode rejection

A sensor on a long cable gives 5 mV. But the house wiring puts 1 V of 50 Hz hum on **both** wires. We want the difference and not what is common.

```definition
- **Differential signal:** $v_d = v_+ - v_-$. **Common-mode signal:** $v_{cm} = \tfrac12(v_+ + v_-)$.
- Output: $v_o = A_dv_d + A_{cm}v_{cm}$.
- **CMRR** $= \dfrac{A_d}{A_{cm}}$, in decibels $20\log\dfrac{A_d}{A_{cm}}$. Large is good.
```

```example Worked example 4: hum
$A_d = 100$, CMRR = 80 dB. The input has 5 mV of signal and 1 V of common hum. Find both parts at the output.
:::given $\given{A_d = 100},\ \given{80\ \text{dB}},\ \given{5\ \text{mV}},\ \given{1\ \text{V}}$
:::find signal and hum at the output
:::idea 80 dB is a factor of 10 000 between the two gains.
:::step Common gain.
$100/10^4 = 0.01$
:::step Outputs.
$0.5$ V and $0.01$ V
:::answer $\ans{0.5\ \text{V signal},\ 10\ \text{mV hum}}$
:::more **A good ear in a noisy hall:** hears the difference, not the common noise.

**Wrong turns**
- 80 dB as factor 100: 20 log ✓: 10⁴.
- Hum · 100.
- CMRR = A_c/A_d.

**Finish:** 0.5 V against 0.01 V: 34 dB apart ✓.

**Where does common hum come from?** Mains couples equally into both wires: ECG on a human body: 1 mV of heart, 1 V of hum ✓: CMRR 100 dB needed: instrumentation amplifier; right-leg drive.

**As an input error:** 1 V/10⁴ = 0.1 mV: 2% of 5 mV ✓: easy way of comparing.

**With 60 dB:** 0.1 V hum: 20%.

**CMRR falls with frequency** and with badly matched resistors (linear circuits, example 6) ✓.

**Definitions:** v_d = v₁ − v₂; v_c = (v₁ + v₂)/2 ✓.

**Ideal:** infinite: A_c = 0.
:::remember **The hum was 200 times larger. Now it is 50 times smaller.**
```

## What a real op-amp cannot do

### Finite gain

With finite $A$ the two inputs are not quite equal. For the inverting amplifier (next but one lesson) the − input sits at $-v_o/A$. Put this into the current equation and you get

```formula
$$\text{gain} = \frac{\text{ideal gain}}{1 + \dfrac{1 + R_f/R_1}{A}}$$
```

```example Worked example 5: a weak op-amp (GATE 2026)
An inverting amplifier has 5 kΩ and 100 kΩ. The op-amp has a gain of only 105. Find the gain.
:::given $\given{R_1 = 5},\ \given{R_f = 100\ \text{k}\Omega},\ \given{A = 105}$
:::find gain
:::idea Ideal value first, then the correction.
:::step Ideal.
$-100/5 = -20$
:::step Correction.
$1 + 21/105 = 1.2$
:::answer $\ans{-16.67}$
:::more **A weak horse in good harness:** pulls a bit less than promised.

**Wrong turns**
- −20: "ideal".
- 1 + 20/105 = 1.19: −16.8: noise gain is 21 ✓: the trap: 1/β = 1 + R_f/R₁ also for the inverting circuit.
- −20 · 105/106.

**Direct derivation:** v₋ = −v_o/105; (v_i − v₋)/5 = (v₋ − v_o)/100 ✓ gives −16.67.

**Input resistance:** 5 + 100/106 = 5.94 kΩ ✓ instead of 5: v₋ is not quite ground.

**General:** A_f = ideal/(1 + 1/(Aβ)) ✓: loop gain 5: error 17%; loop gain 1000: 0.1%.

**When does this matter in life?** At high frequency: an op-amp of 1 MHz at 10 kHz has A = 100: exactly this case ✓ (then with phase).

**Non-inverting with the same resistors:** 21/1.2 = 17.5.
:::remember **With A = 200 000 the correction would be 0.01 %.**
```

### Gain and bandwidth

Inside the chip a small capacitor lets the gain fall with frequency: twice the frequency, half the gain. So (closed-loop gain) × (bandwidth) is a constant, the **gain-bandwidth product**. A 741 has 1 MHz: gain 1 up to 1 MHz, gain 100 up to 10 kHz.

This also explains why the **output impedance** of a follower rises with frequency: it is $\dfrac{Z_o}{1 + A}$, and $A$ fades. In the end it is $Z_o$ itself (GATE 2022).

### Slew rate

The output can change only so many volts in a microsecond. A sine $V_p\sin\omega t$ is steepest at zero, with the slope $\omega V_p$. This must not be more than the slew rate:

```formula
$$f_{max} = \frac{SR}{2\pi V_p}$$
```

```example Worked example 6: full power bandwidth
SR = 0.5 V/µs, output 10 V peak. Find the highest frequency without distortion.
:::given $\given{SR = 0.5\times10^6\ \text{V/s}},\ \given{V_p = 10\ \text{V}}$
:::find $f_{max}$
:::idea The steepest place must still be possible.
:::step Put in.
$\dfrac{0.5\times10^6}{62.8}$
:::answer $\ans{f_{max} = 8\ \text{kHz}}$
:::more **A runner has a top speed;** the steepest part of the sine must not ask more.

**Wrong turns**
- V_pp used: 4 kHz.
- µs forgotten.
- 2π left out: 50 kHz.

**Where from?** Slope of V_p sin ωt at zero: ωV_p ✓.

**Table for 0.5 V/µs**

| output peak | f_max |
|---|---|
| 1 V | 80 kHz |
| 5 V | 16 kHz |
| 10 V | 8 kHz |

✓: small signals may be faster.

**Second limit:** gain-bandwidth 1 MHz/gain: with gain 10: 100 kHz: the smaller limit counts ✓: 2-mark question: check both.

**What does one see?** The sine becomes a triangle with slope 0.5 V/µs; peak shrinks.

**Why is there a limit at all?** An inner capacitor (30 pF) is charged by a constant current (15 µA): 0.5 V/µs ✓.

**Square wave 0 to 10 V:** edge 20 µs.
:::remember **Too fast: the sine becomes a triangle.**
```

## The reason behind each result

```remember
- **Virtual short:** the output works until the difference is almost zero.
- **No feedback, no virtual short:** nobody corrects.
- **Rails:** the op-amp only passes on what the supply gives.
- **Integrator runs away on dc:** for dc its feedback is cut.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Ideal values: gain ∞, input resistance ∞, output resistance 0, CMRR ∞.
- CMRR and slew rate: the definitions.
```

### What GATE asks

```remember
- Is there negative feedback? If not: which rail?
- Integrator with dc. Finite gain. Output impedance with feedback.
```

**Typical GATE-style question:** The CMRR of an ideal op-amp is (A) 0 (B) 1 (C) infinite (D) 100 dB. Answer: (C)
