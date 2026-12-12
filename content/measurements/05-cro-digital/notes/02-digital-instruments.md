Digital meters turn a voltage into a number, so there is nothing to misread: no pointer, no parallax. Most exam questions here are really about counting: how many digits a display has, what the smallest step (resolution) is, and how long the converter takes. Get the counting rule right and these are some of the easiest marks in the paper.

## Digital voltmeter (DVM)

A DVM converts the analog voltage into a number with an **analog-to-digital converter (ADC)** and displays it on digits.

```remember
Advantages over analog meters: no reading (parallax) error, high accuracy, very high input impedance (about 10 MΩ), automatic polarity and ranging, output can go to a computer.
```

## Number of digits and resolution

```definition
- A **full digit** can show 0 to 9.
- A **half digit** is a leading digit that can show only **0 or 1**.
- An **$n\frac12$-digit** display has $n$ full digits plus one half digit. A $3\frac12$-digit meter reads up to **1999**.
- **Resolution** $= \dfrac{1}{10^n}$ (as a fraction of full-scale), $n$ = number of **full** digits.
```

```example Resolution of a 3½-digit DVM
:::given
$3\frac12$-digit DVM on its 1 V range.
:::find
Resolution and smallest step it can show.
:::step Full digits
$n = 3$
:::step Resolution $= 1/10^3$
$0.001$
:::step On 1 V range: $1\times0.001$
$0.001$ V = 1 mV
:::answer
**Resolution 0.001 (1 mV on the 1 V range).** It can show 0.000 to 1.999 V.
```

## Types of DVM (by ADC)

| Type | How it works | Notes |
|---|---|---|
| **Ramp** | counts clock pulses while a ramp rises to the input | simple, noise sensitive |
| **Dual-slope (integrating)** | integrates the input for a fixed time, then de-integrates with a reference; time ∝ average input | **accurate, rejects noise and hum**, slow |
| **Successive approximation** | binary search with a DAC | fast, medium accuracy |
| **Flash (parallel)** | $2^n - 1$ comparators at once | **fastest**, expensive |

```remember
- **Fastest ADC:** flash. **Slowest:** dual-slope / ramp (counting) types.
- A dual-slope ADC reads the **average** of the input over its integration time. If the integration time is a whole number of mains cycles (20 ms at 50 Hz), 50 Hz noise averages to **zero** (normal-mode rejection).
```

```example Dual-slope ADC with ripple
:::given
3-digit, 2 V full-scale dual-slope ADC; integration time 300 ms; input $(1 + \sin314t)$ V.
:::find
ADC output.
:::step Frequency of the sine
$314/2\pi = 50$ Hz (period 20 ms)
:::step Cycles in 300 ms
$300/20 = 15$ whole cycles → sine averages to 0
:::step Average input
$1$ V
:::answer
**1.000.**
```

## Digital storage oscilloscope (DSO)

A DSO samples the signal with an ADC and stores the samples in memory, then displays them. It can freeze single events and show what happened **before** the trigger.

```formula
$$\text{Samples per cycle} = \frac{\text{sampling rate}}{\text{signal frequency}}$$
The ADC bit count sets the **vertical resolution** ($2^n$ levels), not the number of samples.
```

```example Samples per cycle
:::given
DSO with a 10-bit, $10^7$ samples/s ADC; input 100 kHz sine.
:::find
Samples per cycle.
:::step $10^7/10^5$
$100$
:::answer
**$10^2$ samples per cycle.**
```

## Digital frequency meter

A gate is opened for a known time (e.g. 1 s) and the input pulses are counted: count = frequency. For low frequencies, **period measurement** (counting a fast clock during one input period) is more accurate.

## How the exam asks it

```remember
- A **3½-digit** display counts 0 to 1999; resolution = 1 / 2000 of the range (about 0.05%).
- Resolution of an n-digit meter = $1/10^n$ of full scale.
- Dual-slope ADC: slow but very accurate, **rejects mains noise**; successive approximation: fast; flash: fastest.
- Frequency counter: count pulses in a fixed gate time; for low frequency measure the **period** instead.
```

**Typical GATE-style question:** A 3½-digit DVM on its 2 V range has a resolution of (A) 1 mV (B) 0.1 mV (C) 10 mV (D) 0.01 mV. Answer: (A)
