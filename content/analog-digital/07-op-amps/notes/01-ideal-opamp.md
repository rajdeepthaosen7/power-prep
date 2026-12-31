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
