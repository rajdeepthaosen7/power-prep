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
$$V_o = \text{step}\times\text{number}, \qquad \text{step} = \frac{V_{ref}}{2^n} = \frac{V_{FS}}{2^n - 1}$$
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
