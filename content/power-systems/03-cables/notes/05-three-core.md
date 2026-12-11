## Capacitances in a three-core cable

In a three-core cable there are two kinds of capacitance:
- $C_s$: between **each core and the earthed sheath** (three of them);
- $C_c$: between **each pair of cores** (three of them, in delta).

![Three-core cable: core-to-core capacitance Cc between each pair of cores and core-to-sheath capacitance Cs from each core to the sheath](fig:c-ps3-three-core)

```formula
- The delta of $C_c$ changes to an equivalent star of $3C_c$ (for capacitors, star value = 3 × delta value).
- So each core sees, to the neutral: $C_N = C_s + 3C_c$
- Charging current per phase: $I_c = \omega C_N V_{\text{ph}}$, with $V_{\text{ph}} = V_L/\sqrt3$.
```

```example Worked example 1: charging current of a three-core cable
An 11 kV, 50 Hz three-core cable has $C_c = 0.25\ \mu$F between cores and $C_s = 0.5\ \mu$F from each core to the sheath. Find the charging current per phase.
:::given $\given{V_L = 11\ \text{kV}},\ \given{C_c = 0.25\ \mu\text{F}},\ \given{C_s = 0.5\ \mu\text{F}}$
:::find $I_c$
:::step Capacitance to neutral.
$C_N = 0.5 + 3 \times 0.25 = 1.25\ \mu\text{F}$
:::step Phase voltage.
$V_{\text{ph}} = 11\,000/\sqrt3 = 6351\ \text{V}$
:::step $I_c = \omega C_N V_{\text{ph}}$.
$314.16 \times 1.25 \times 10^{-6} \times 6351 = 2.49\ \text{A}$
:::answer $\ans{I_c \approx 2.5\ \text{A per phase}}$
```

## Measuring Cc and Cs

```formula
Two tests with a capacitance bridge:
1. All three cores bunched together, measured against the sheath: the $C_c$ are shorted out, so $C_1 = 3C_s$.
2. Two cores joined to the sheath, measured between the third core and the sheath: $C_2 = C_s + 2C_c$.

From these: $C_s = \dfrac{C_1}{3}$, $C_c = \dfrac{C_2 - C_s}{2}$, and $C_N = C_s + 3C_c = \dfrac{3}{2}C_2 - \dfrac{C_1}{6}$.
```

```example Worked example 2: from test readings to C_N
Test 1 (three cores bunched to sheath) gives 1.8 μF; test 2 (two cores joined to the sheath, third core to sheath) gives 1.0 μF. Find $C_s$, $C_c$ and $C_N$.
:::given $\given{C_1 = 1.8\ \mu\text{F}},\ \given{C_2 = 1.0\ \mu\text{F}}$
:::find $C_s$, $C_c$, $C_N$
:::step First test.
$C_s = 1.8/3 = 0.6\ \mu\text{F}$
:::step Second test: $C_2 = C_s + 2C_c$.
$C_c = (1.0 - 0.6)/2 = 0.2\ \mu\text{F}$
:::step Capacitance to neutral.
$C_N = 0.6 + 3 \times 0.2 = 1.2\ \mu\text{F}$ (check: $1.5 \times 1.0 - 1.8/6 = 1.2$ ✓)
:::answer $\ans{C_s = 0.6,\ C_c = 0.2,\ C_N = 1.2\ \mu\text{F}}$
```

```watchout
- Use $C_s + 3C_c$, not $C_s + C_c$ or $C_s + 2C_c$, for the capacitance to neutral.
- Use the **phase** voltage for the per-phase charging current.
```

## Summary of this topic

- $C_N = C_s + 3C_c$; $I_c = \omega C_N V_L/\sqrt3$.
- Tests: bunched cores give $3C_s$; two cores to sheath give $C_s + 2C_c$.

## How the exam asks it

```remember
- Per-phase capacitance to neutral $C_N = C_s + 3C_c$.
- Charging current $I_c = V_{ph}\,\omega C_N$.
- Two tests (all cores bunched; two cores bunched with the sheath) give $C_s$ and $C_c$.
```

**Typical GATE-style question:** *"In a 3-core cable, the effective capacitance per phase is…"* $C_s + 3C_c$.
