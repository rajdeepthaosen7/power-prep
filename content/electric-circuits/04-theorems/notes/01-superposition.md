## Linearity: homogeneity and additivity

```definition
A circuit is **linear** when it obeys two rules:
- **Homogeneity (scaling):** double every source → every current and voltage doubles.
- **Additivity:** the response to two sources together = response to the first alone + response to the second alone.
Together they are the **superposition principle**. They hold for circuits made of linear elements ($R$, $L$, $C$, linear dependent sources) and independent sources.
```

```remember
- Superposition applies to **linear** circuits only; it is used when a circuit has **more than one independent source**.
- It works on **voltage and current**, **not on power** ($P = I^2R$ is not linear in $I$).
- In MCQs, "homogeneity and superposition apply to…" expects **linear time-invariant** systems (strictly, linearity alone is enough).
- A diode, a saturating iron core or a lamp with changing resistance makes a circuit **non-linear**.
```

## How to apply it

1. Keep **one** independent source; switch off the others:
   - a voltage source → replace by a **short circuit** (0 V)
   - a current source → replace by an **open circuit** (0 A)
2. Find the wanted current or voltage.
3. Repeat for each source and **add with signs**.

**Dependent sources are never switched off**: they stay in every sub-circuit.

```example Two sources
:::given
A 12 V source and a 3 A source both drive a 4 Ω resistor. With the 12 V source alone the resistor current is 1 A; with the 3 A source alone it is 2 A in the same direction.
:::find
Current with both.
:::step Add (same direction)
$1 + 2 = 3$ A
:::answer
3 A. (If the directions were opposite: $2 - 1 = 1$ A.)
```

## Why power does not superpose

```example Power from each source alone
:::given
A resistor $R$ takes 2 W with $V$ alone and 8 W with $I$ alone. The two currents are in the same direction.
:::find
Power with both.
:::step Currents: $i_1 = \sqrt{2/R}$, $i_2 = \sqrt{8/R}$; note $\sqrt8 = 2\sqrt2$
$i_2 = 2i_1$
:::step Total current
$i = i_1 + 2i_1 = 3i_1$
:::step Power ∝ current squared
$P = 9\times2 = 18$ W
:::answer
18 W, **not** $2 + 8 = 10$ W. If the currents opposed: $i = i_1$, $P = 2$ W. So the answer lies between 2 W and 18 W depending on direction.
```

```formula
$$P = \left(\sqrt{P_1} \pm \sqrt{P_2}\right)^2$$
```

```watchout
- Do not add powers. Add currents (or voltages), then square.
- Switch off a current source by **opening** it, not shorting it.
```
