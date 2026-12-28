The real world is analog and a processor is digital, so every measuring system has a converter at its door. A DAC turns a number into a voltage; an ADC turns a voltage into a number. The exam mostly checks two ideas: the size of one step (resolution) and how fast each type of converter works.

## Digital-to-analog converter (DAC)

```formula
n-bit DAC with reference $V_{ref}$:
$$\text{Resolution (step)} = \frac{V_{ref}}{2^n}\ \ (\text{or } \frac{V_{FS}}{2^n - 1}), \qquad V_o = \text{step}\times(\text{decimal value of input})$$
Percentage resolution $= \dfrac{1}{2^n - 1}\times100\%$.
```

```remember
- **Weighted-resistor DAC:** resistors $R, 2R, 4R, \ldots$ — needs a wide range of precise values (impractical for many bits).
- **R–2R ladder DAC:** only two values (R and 2R) → easy to make accurately; most common.
```

```example DAC output
:::given
4-bit DAC, step 0.5 V; input 1011.
:::find
Output.
:::idea The bits say how many steps.
:::step Decimal value of 1011
$11$
:::step $V_o = 11\times0.5$
$5.5$ V
:::answer
**5.5 V.**
:::remember **V = number × step.**
```

## Analog-to-digital converters (ADC)

| Type | How | Speed | Conversion time |
|---|---|---|---|
| **Flash (parallel)** | $2^n - 1$ comparators at once | **fastest** | 1 clock |
| **Successive approximation (SAR)** | binary search, one bit per clock with a DAC | fast | **n clocks, fixed** |
| **Counter (single-slope/ramp)** | count until the ramp passes the input | slow | **∝ input** (up to $2^n$ clocks) |
| **Dual-slope (integrating)** | integrate input for fixed time, de-integrate with reference | slowest | ∝ input; rejects noise |

```example SAR conversion step by step
:::given
8-bit SAR, $V_{ref} = 5$ V, input 3.5 V.
:::find
Register after 3 clock pulses.
:::idea Like weighing with halves: put the largest weight on; too heavy, take it off; then the next half.
:::step Clock 1: try MSB (2.5 V); 2.5 ≤ 3.5
keep: 1
:::step Clock 2: try 2.5 + 1.25 = 3.75 V; 3.75 > 3.5
clear: 0
:::step Clock 3: try 2.5 + 0.625 = 3.125 V; ≤ 3.5
keep: 1
:::answer
**1010 0000** after the 3rd clock (5 more clocks to finish).
:::remember **SAR: one bit per clock, MSB first.**
```

```example Effect of input on conversion time
:::given
8-bit single-slope ADC takes $T_A$ and an 8-bit SAR takes $T_B$ for a 5 V input. Input reduced to 2.5 V.
:::find
New times.
:::idea The slope climbs until it meets the input, so a small input is quick. The SAR asks all 8 questions always.
:::step Single-slope: time ∝ input
$T_A/2$
:::step SAR: always 8 clocks
$T_B$
:::answer
**$T_A/2$ and $T_B$.**
:::remember **Slope: time ∝ input. SAR: n clocks. Flash: 1.**
```

```remember
- Comparators in an n-bit flash ADC: $2^n - 1$ (4-bit → 15).
- Quantisation error: ±½ LSB.
- Sample-and-hold circuit keeps the input steady during conversion.
```

## How the exam asks it

```remember
- Resolution (step size) of an n-bit DAC = $V_{FS}/(2^n - 1)$ (or $V_{ref}/2^n$, as the question defines).
- R-2R ladder needs only two resistor values.
- Flash ADC: fastest, needs $2^n - 1$ comparators. Successive approximation: n clock cycles. Dual slope: slow, accurate, rejects noise.
- Counter-type ADC: up to $2^n$ clock cycles.
```

**Typical GATE-style question:** The number of comparators needed in an 8-bit flash ADC is (A) 8 (B) 255 (C) 256 (D) 16. Answer: (B)
