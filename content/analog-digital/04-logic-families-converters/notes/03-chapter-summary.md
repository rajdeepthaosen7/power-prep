## The whole chapter on one page

### The chain of ideas

1. A gate output is a rope with two hands. Switches **side by side** to ground: NOR. **One behind the other**: NAND.
2. A resistor as the upper hand is slow and wastes power. **TTL** uses a transistor. **ECL** never saturates. **CMOS** uses two networks of which only one conducts.
3. A **DAC** is a staircase, an **ADC** a ruler with $2^n$ parts.
4. Four ways to measure: ask all at once (**flash**), climb (**counter**), weigh with halves (**SAR**), fill and empty a capacitor (**dual slope**).

![The chapter as one map](fig:ad4-map)

### Formulas

```formula
- $NM_H = V_{OH} - V_{IH}$, $NM_L = V_{IL} - V_{OL}$; fan-out = smaller of the two current ratios.
- CMOS: $P = CV_{DD}^2f$.
- Step $= \dfrac{V_{ref}}{2^n} = \dfrac{V_{FS}}{2^n - 1}$; $V_o$ = number × step.
- Flash: $2^n - 1$ comparators. SAR: $n$ clocks. Counter: up to $2^n$. Dual slope: up to $2\times2^n$, $V_{in} = V_{ref}T_2/T_1$.
- Error $\pm\tfrac12$ LSB; SNR $= 6.02n + 1.76$ dB.
```

### Traps

```watchout
- $V_{ref}/2^n$ or $V_{FS}/(2^n - 1)$: read which voltage is given.
- An open TTL input is 1.
- Joined outputs are allowed only for open-collector and tri-state.
- Count all inverters in a chain of stages.
- SAR time does not depend on the input. Slope time does.
```
