## The idea: a staircase and a ruler

The world is smooth. A temperature can be 20.13 or 20.1374 degrees. A computer knows only numbers with a fixed count of bits. So at the door between the two we need a translator.

- A **DAC** makes a voltage from a number. It is a **staircase**: number 5 means step 5.
- An **ADC** makes a number from a voltage. It is a **ruler**: which mark is nearest?

A staircase with more steps is finer. With $n$ bits there are $2^n$ steps. That is all the theory. The rest is how to build it, and how fast it is.

## Digital-to-analog converter (DAC)

![A 3-bit DAC is a staircase with 8 levels](fig:ad4-stairs)

**How high is one step?** Two ways of speaking are used, so read the question.

- Reference $V_{ref}$: the staircase would reach $V_{ref}$ at the number $2^n$, which does not exist. So one step is $V_{ref}/2^n$.
- Full scale $V_{FS}$: this is the voltage of the **highest** number, $2^n - 1$. There are $2^n - 1$ steps up to it. So one step is $V_{FS}/(2^n - 1)$.

```formula
$$V_o = \text{step}\times\text{number}$$
$$\text{step} = \frac{V_{ref}}{2^n} = \frac{V_{FS}}{2^n - 1}$$
Resolution in per cent: $\dfrac{100}{2^n - 1}$.
```

### Weighted resistors, and why they were given up

An op-amp can add currents. Give the highest bit a resistor $R$, the next $2R$ (half the current), then $4R$, $8R$. The sum of the currents is just the number. It is simple, but for 12 bits the last resistor is $2048R$, and it must be exact. Nobody can make such different resistors with the same precision on one chip.

### The R-2R ladder

The cure is a ladder with only two values. Look at it from the far end. The last leg $2R$ is parallel to another $2R$: together $R$. Add the $R$ of the rail: $2R$. This is again parallel to the next leg $2R$. And so on. **From every node, looking back, you always see $2R$.** So at each node the current divides into two equal halves. Half, quarter, eighth: exactly the weights of the bits.

![R-2R ladder: at every node the current is halved](fig:ad4-ladder)

```example Worked example 1: output of a DAC
A 4-bit DAC has a step of 0.5 V. The input is 1011. Find the output.
:::given $\given{\text{step} = 0.5\ \text{V}},\ \given{1011}$
:::find $V_o$
:::idea The number says how many steps.
:::step The number.
$8 + 2 + 1 = 11$
:::step Times the step.
$11\times0.5$
:::answer $\ans{V_o = 5.5\ \text{V}}$
:::more **Climbing stairs with a number in the hand.**

**Wrong turns**
- 1011 read as 1101 = 13: 6.5 V.
- 8 V (full scale) · 11/15 = 5.87.
- 0.5/11.

**Parts:** weights 4, 2, 1, 0.5 V: 4 + 0 + 1 + 0.5 = 5.5 ✓ second way.

**Largest output:** 15 · 0.5 = 7.5 V: one step less than 16 · 0.5 = 8 V: "full scale" in books means sometimes 7.5, sometimes 8: read.

**Resolution in per cent:** 1/15 = 6.67% (or 1/16 = 6.25%).

**A good DAC's error** is less than ½ step: 0.25 V.

**Circuit with an R-2R ladder:** V_ref = 8 V gives this step: V_o = V_ref · N/16.

**Test signals:** count 0 to 15 again and again: a staircase, smoothed: saw tooth: the easiest function generator.

**If one switch is stuck at 0** (bit 1): outputs 1010 → 8: e.g. 11 shows 9: 4.5 V.
:::remember **V = number × step.**
```

```example Worked example 2: how many bits? (GATE 2005)
A DAC has a full scale of 3.5 V and a resolution of about 14 mV. How many bits?
:::given $\given{V_{FS} = 3.5\ \text{V}},\ \given{\text{step} = 14\ \text{mV}}$
:::find $n$
:::idea How many steps fit? Then the next power of 2.
:::step Number of steps.
$3.5/0.014 = 250$
:::step Nearest $2^n - 1$.
$255 = 2^8 - 1$
:::answer $\ans{n = 8}$
:::more **How many marks must the ruler have?**

**Wrong turns**
- log₂(3.5/14).
- 250 → 7 bits: 127 is too few.
- 14 V.

**Exactly:** 3.5/255 = 13.7 mV ✓ "about 14"; 7 bits: 27.6; 9 bits: 6.8.

**Ladder to know**

| bits | steps | in 10 V |
|---|---|---|
| 8 | 256 | 39 mV |
| 10 | 1024 | 9.8 |
| 12 | 4096 | 2.4 |
| 16 | 65,536 | 0.15 |

**Temperature example:** 95/0.1 = 950 → 1024 ✓ 10.

**"Resolution better than 0.1%":** 1000 steps: 10 bits.

**Accuracy is not resolution:** a 16-bit converter with a bad reference tells wrong values very finely.

**In audio:** 16 bits: 98 dB; in weighing scales 24 bits.

**Digital meters:** "3½ digits": 2000 counts ≈ 11 bits ✓ measurements link.
:::remember **Range ÷ step, then up to the next power of 2.** GATE 2016: $-40$ to $55$ °C in steps of 0.1: 950 steps, so 10 bits.
```

```example Worked example 3: a wrong staircase (GATE 2006)
A 3-bit down counter feeds a DAC. Expected: 7, 6, 5, 4, 3, 2, 1, 0. Seen: 7, 3, 5, 1, 6, 2, 4, 0. What is wrong?
:::given the two lists
:::find the fault
:::idea Write both in bits, one below the other.
:::step Expected 6 = 110, seen 3 = 011. Expected 4 = 100, seen 1 = 001.
the bits are in reverse order
:::step 7, 5, 2, 0 look the same from both sides, so they are right.
fits
:::answer $\ans{\text{highest and lowest wire are swapped}}$
:::more **A word read in a mirror:** the letters are all there, only backward.

**Wrong turns**
- "Counter counts wrong": no, all values occur once.
- "A bit stuck at 0": then e.g. 7 would never be seen.
- "Middle bit".

**Mirror table**

| in | bits | mirrored |
|---|---|---|
| 6 | 110 | 011 = 3 |
| 5 | 101 | 101 = 5 |
| 4 | 100 | 001 = 1 |
| 3 | 011 | 110 = 6 |
| 1 | 001 | 100 = 4 ✓ |

**Other faults and their faces**
- middle and lowest exchanged: 7, 5, 6, 4, 3, 1, 2, 0.
- highest stuck at 0: 3, 2, 1, 0, 3, 2, 1, 0.
- lowest stuck at 1: 7, 7, 5, 5, 3, 3, 1, 1.

**Method:** never guess; write bits under bits and look at columns: each column of the output is equal to one input column ✓.

**In the lab** the first thing one checks: ribbon cable plugged in turned round.
:::remember **All values appear, only in another order: wires are swapped. A value is missing: a bit is stuck.**
```

## Analog-to-digital converters (ADC)

There are four ways to measure with a staircase or a ruler. Think of guessing a person's weight.

### 1. Flash: ask everybody at once

Put up $2^n - 1$ marks and a comparator at each. All compare at the same moment. The input lies above the first few marks and below the rest, so the outputs look like a thermometer: 1, 1, 1, 0, 0. A priority encoder makes a number of it.

It is the **fastest**. But each further bit doubles the comparators: 8 bits need 255. So it is used for few bits and high speed.

```example Worked example 4: the encoder of a flash ADC (GATE 2016)
A 2-bit flash ADC has comparators $X_2, X_1, X_0$ ($X_0$ the lowest mark). Find the lowest output bit $B_0$.
:::given thermometer code: 000, 001, 011, 111
:::find $B_0$
:::idea Count the ones and write the count in binary.
:::step Counts 0, 1, 2, 3 have the last bit
$0, 1, 0, 1$
:::step So $B_0 = 1$ for 001 and 111: $X_0 = 1$, and $X_2$ and $X_1$ are equal.
$B_0 = X_0(\overline{X_2\oplus X_1})$
:::answer $\ans{B_0 = X_0\,\overline{X_2\oplus X_1}}$
:::more **A thermometer:** the mercury never leaves a gap below.

**Wrong turns**
- B₀ = X₀ ⊕ X₁ ⊕ X₂: gives 1, 0, 1 for 1, 2, 3 marks: also right! ✓ parity of the count: another correct form. Compare with the options.
- B₀ = X₀.
- X₀X₂ only.

**Check of the given form:** 001: X₀ = 1, X₂ = X₁ = 0: equal: 1 ✓; 011: X₁ ≠ X₂: 0 ✓; 111: 1 ✓.

**B₁** = X₁ ✓ simply the middle mark.

**Don't-cares** make several forms equal: therefore GATE accepts only options that match in the four real cases: test each option with four rows: 30 seconds.

**Size:** n bits: 2ⁿ − 1 comparators: 8 bits: 255: fast (GHz) but big and hot: scopes.

**Half-flash:** 4 + 4 bits: 30 comparators, two steps.

**Bubble errors** (010) come in reality from noise: good encoders look at three neighbours.
:::remember **Other patterns, like 010, cannot come: a higher mark is never passed before a lower one.**
```

### 2. Counter type: climb step by step

A counter drives a DAC, and its staircase climbs until it passes the input. Then the counter stops and holds the number. Simple, but slow: up to $2^n$ clocks. **The time depends on the input:** a small voltage is found quickly.

### 3. Successive approximation: weigh with halves

A shopkeeper with weights of 8, 4, 2, 1 kg does not try all from 1 upwards. He puts on the **largest**. Too heavy? Take it off. Not too heavy? Leave it. Then the next half. After four tries he knows the weight. The **SAR** does the same, from the highest bit down: one bit for each clock. So it needs **$n$ clocks, always**, whatever the input.

![SAR: try the largest weight first, keep it if it is not too heavy](fig:ad4-sar)

```example Worked example 5: SAR step by step (GATE 2015)
An 8-bit SAR has $V_{ref} = 5$ V and an input of 3.5 V. What is in the register after 3 clocks?
:::given $\given{V_{ref} = 5\ \text{V}},\ \given{V_{in} = 3.5\ \text{V}}$
:::find the register after 3 clocks
:::idea The weights are 2.5, 1.25, 0.625 V and so on. Keep a weight if the sum is not above the input.
:::step Try 2.5.
below 3.5: keep, 1
:::step Try $2.5 + 1.25 = 3.75$.
above 3.5: off, 0
:::step Try $2.5 + 0.625 = 3.125$.
below 3.5: keep, 1
:::answer $\ans{1010\,0000}$
:::more **Weighing with a set of weights:** the largest first; too heavy: take it off again.

**Wrong turns**
- 11000000: 2.5 + 1.25 kept.
- 101 written at the low end: 00000101.
- 10110011: the final answer: asked is only after three.
- Trial bit still in: 10110000 after the 4th setting.

**To the end:** 3.5/5 · 256 = 179.2: 179 = 10110011 ✓ first three bits 101: second way: calculate the final code, take the first bits.

**Time:** 8 clocks for 8 bits (plus one or two), the same for each input.

**The input must stand still** meanwhile: sample-and-hold in front: otherwise wrong decisions.

**Error:** 179 · 19.53 mV = 3.496: 4 mV short: always from below.

**Guessing game:** find a number from 1 to 256 with 8 yes-no questions: the same plan: "binary search".

**In microcontrollers** (Arduino: 10 bits, 100 µs) it is the standard type.
:::remember **One bit for each clock, highest first.**
```

### 4. Dual slope: the patient one

It lets a capacitor do the work, in two parts.

1. For a **fixed time** $T_1$ (a full count, $2^n$ clocks) it integrates the **input**. The higher the input, the higher the capacitor climbs: up to $V_{in}T_1/RC$.
2. Then it switches to the **reference** with the opposite sign and counts until the capacitor is back at 0. The slope is now fixed, $V_{ref}/RC$, and so the time $T_2$ depends on the height.

$$\frac{V_{in}T_1}{RC} = \frac{V_{ref}T_2}{RC} \quad\Rightarrow\quad V_{in} = V_{ref}\frac{T_2}{T_1}$$

![Dual slope: up for a fixed time, down with a fixed slope](fig:ad4-dual)

**$R$ and $C$ have cancelled.** They may be cheap and change with temperature; it does not matter. And there is a second gift: if $T_1$ is one full period of the mains (20 ms), the 50 Hz hum averages to zero. So it is slow but exact. It sits in every hand multimeter.

```example Worked example 6: how fast may the signal be? (GATE 2003)
A 10-bit dual slope ADC has a 1 MHz clock. What is the highest signal frequency that can be converted?
:::given $\given{n = 10},\ \given{f_{clk} = 1\ \text{MHz}}$
:::find $f_{max}$
:::idea First the time for one conversion in the worst case. Then Nyquist: at least two samples in each cycle.
:::step Up and down, each at most a full count.
$2\times1024\ \mu\text{s} = 2.05$ ms
:::step Conversions in one second.
$1/2.05\ \text{ms} = 488$
:::step Half of it.
$244$ Hz
:::answer $\ans{\approx 250\ \text{Hz}}$
:::more **A slow painter:** a moving model gives only a blur.

**Wrong turns**
- 488: Nyquist forgotten.
- 1024 µs: only one slope: 488 Hz.
- 10 clocks (SAR): 50 kHz.
- 1 MHz/2.

**Compare for 10 bits and 1 MHz**

| type | clocks | signals up to |
|---|---|---|
| flash | 1 | 500 kHz |
| SAR | 10 | 50 kHz |
| counter | up to 1023 | 490 Hz |
| dual slope | up to 2047 | 244 Hz |

**Why is the slowest one loved?** It takes the mean over the up time: choose 20 ms: all 50 Hz hum disappears ✓; and R, C, clock errors cancel. So: digital multimeters.

**Without rush:** a battery voltage does not change in 100 ms.

**"≈ 250 Hz":** 2 · 1000 clocks: rounding by the exam.

**Anti-alias filter** at 244 Hz is needed too.
:::remember **Dual slope: up to $2\times2^n$ clocks. Then divide by 2 for Nyquist.**
```

```remember
| Type | Clocks | Depends on the input? |
|---|---|---|
| **Flash** | 1 | no |
| **SAR** | $n$ | **no** |
| **Counter, single slope** | up to $2^n$ | **yes** |
| **Dual slope** | up to $2\times2^n$ | yes, in the second part |
```

```example Worked example 7: half the input (GATE 2008)
For a 5 V input an 8-bit single-slope ADC needs $T_A$ and an 8-bit SAR $T_B$. The input falls to 2.5 V. Find the new times.
:::given $\given{5 \to 2.5\ \text{V}}$
:::find new times
:::idea One climbs until it meets the input. The other always asks 8 questions.
:::step Slope: half the height, half the time.
$T_A/2$
:::step SAR.
$T_B$
:::answer $\ans{T_A/2\ \text{and}\ T_B}$
:::more **A climber and a guesser:** a lower hill is climbed sooner; the guesser asks his 8 questions anyway.

**Wrong turns**
- Both halved.
- SAR T_B/2.
- Slope T_A/4.

**In numbers:** 8 bits, 1 MHz: slope: 255 → 128 µs; SAR 8 → 8 µs.

**Dual slope:** up time fixed, down time ∝ input: T = T₁(1 + V/V_ref): from 2T₁ to 1.5T₁: falls to three quarters ✓ the third variant.

**Flash:** no change.

**Tracking (up-down) counter:** time depends on the **change** of the input, not its size: good for slow signals; loses contact when the input jumps.

**Worst case counts** when the sampling rate is chosen: so for a slope type always full scale.

**Exam key:** "conversion time independent of the input": flash and SAR.
:::remember **Slope: time follows the input. SAR: fixed.**
```

## Error and noise of a converter

The ruler has marks only every step. A value between two marks is moved to the nearer one. So the error is at most **half a step**, $\pm\frac12$ LSB.

**How much noise is this?** The error can be anything between $-\frac q2$ and $\frac q2$ with equal chance: a uniform distribution. Its mean square is $\frac{q^2}{12}$ (from the probability chapter). A full sine has the peak $2^n\frac q2$ and so the mean square $\frac{(2^nq)^2}{8}$. Divide them: $\frac{12}{8}\,2^{2n} = 1.5\times4^n$. In decibels:

```formula
$$\text{SNR} = 6.02n + 1.76\ \text{dB}$$
Each further bit gives 6 dB.
```

```example Worked example 8: ADC with a filter (GATE 2006)
An 8-bit ADC takes a full-scale sine. Before it stands a first-order RC filter. Find the SNR, and how many decades above the corner the filter attenuates as much.
:::given $\given{n = 8}$, first-order filter: 20 dB per decade
:::find SNR, decades
:::idea Bits to decibels, decibels to decades.
:::step SNR.
$6.02\times8 + 1.76 = 50$ dB
:::step Decades.
$50/20 = 2.5$
:::answer $\ans{50\ \text{dB},\ 2.5\ \text{decades}}$
:::more **Two languages: bits and decibels:** 1 bit = 6 dB, 1 decade of first order = 20 dB.

**Wrong turns**
- 48 dB: 1.76 forgotten: 2.4 decades: also marked near.
- 5 decades: 10 dB per decade.
- 2.5 octaves.

**Why 1.76?** Sine with full swing: power (2ⁿ⁻¹)²/2 steps²; noise 1/12: ratio 1.5 · 2²ⁿ: 10 log 1.5 = 1.76 ✓.

**Meaning of 2.5 decades:** 10^2.5 = 316 = about 2⁸ · 1.22: disturbance falls below the noise of the converter only 316 times above the corner: with a 1 kHz corner at 316 kHz: so sampling at more than 320 kHz: a first-order filter is a poor guard.

**Second order:** 1.25 decades: 18 times. That is why higher filters or oversampling are used.

**Effective number of bits:** measured SNR 44 dB: (44 − 1.76)/6.02 = 7 bits ✓ data sheets.

**Half the amplitude:** −6 dB: one bit lost: use the full range!
:::remember **6 dB for each bit.**
```

A signal that changes during the conversion would confuse the converter. So a **sample-and-hold** circuit (a switch and a capacitor) takes a snapshot and keeps it still.

## The reason behind each result

```remember
- **$2^n - 1$ comparators:** that many marks make $2^n$ parts.
- **Ladder halves the current:** from each node you see $2R$ on both ways.
- **SAR needs $n$ clocks:** one question for each bit.
- **Dual slope is exact:** $R$ and $C$ cancel, hum averages out.
- **6 dB per bit:** each bit halves the step.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Fastest ADC: flash. $n$-bit flash: $2^n - 1$ comparators.
- R-2R ladder: only two resistor values.
- Resolution of an $n$-bit converter.
```

### What GATE asks

```remember
- Register of a SAR after $k$ clocks.
- Conversion time and how it depends on the input.
- Number of bits for a range and a resolution.
- Faults: swapped or stuck wires.
```

**Typical GATE-style question:** The number of comparators needed in an 8-bit flash ADC is (A) 8 (B) 255 (C) 256 (D) 16. Answer: (B)
