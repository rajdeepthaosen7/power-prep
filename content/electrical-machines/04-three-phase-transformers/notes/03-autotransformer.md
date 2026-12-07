## What is an autotransformer?

```definition
**Autotransformer:** a transformer with **one** winding, part of which is common to both primary and secondary. The primary and secondary are connected **electrically** as well as magnetically.
```

Part of the power goes from input to output by **conduction** (directly through the copper) and only the rest is **transformed** (by induction). That is why an autotransformer is smaller and cheaper for the same output, especially when the two voltages are close.

## Copper saving

```formula
Let $k = \dfrac{V_{low}}{V_{high}}$ (ratio less than 1).
$$\frac{\text{Copper in autotransformer}}{\text{Copper in two-winding transformer}} = 1 - k$$
$$\text{Saving} = k\times\text{(copper of the two-winding transformer)}$$
Power transformed (inductively) $= (1 - k)\times$ output; power conducted $= k\times$ output.
```

```example Copper saving
:::given
An autotransformer steps 230 V down to 200 V.
:::find
Fraction of copper saved compared with a two-winding transformer.
:::step $k = 200/230$
$0.87$
:::step Saving $= k$
$87\%$
:::answer
**87 % saving** — huge, because the two voltages are close.
```

## Two-winding transformer reconnected as an autotransformer

This is the most asked type. Join the two windings **in series** (additive). Each winding must still carry no more than its **own rated current** and see no more than its **own rated voltage**.

```formula
Method:
1. Rated currents: $I_{HV} = S/V_{HV}$, $I_{LV} = S/V_{LV}$ (the LV winding carries the larger current).
2. The **series** winding (the one not shared with the input) carries the **output line current**.
3. Auto rating $=$ (output voltage) $\times$ (series winding current).
Shortcut: $S_{auto} = S_{2w}\times\dfrac{V_{out}}{V_{series\ winding}}$ when the series winding is on the output side.
```

```example 15 kVA, 1100/220 V as a 1.32 kV/1.1 kV autotransformer
:::given
Two-winding transformer: 15 kVA, 1100 V / 220 V. Reconnected so that 1.1 kV input gives 1.32 kV output.
:::find
kVA rating as an autotransformer.
:::step The 1100 V winding is common (across the input); the 220 V winding is in series
$1100 + 220 = 1320$ V output ✓
:::step Rated current of the 220 V winding
$\dfrac{15000}{220} = 68.18$ A
:::step This current is the output (1320 V side) line current: $S = 1320\times68.18$
$90\,000$ VA
:::answer
**90 kVA** — six times the two-winding rating. Only 15 kVA is transformed; 75 kVA is conducted.
```

```example Supplying 2420 V from 2200 V
:::given
22 kVA, 2200/220 V transformer reconnected as an autotransformer, output 2420 V.
:::find
Maximum kVA.
:::step Series winding = 220 V winding, current
$\dfrac{22000}{220} = 100$ A
:::step $S = 2420\times100$
$242\,000$ VA
:::answer
**242 kVA.**
```

```watchout
- If the series winding is the **HV** winding instead, the gain is much smaller. Always check which winding carries the output current.
- **Disadvantages:** no electrical isolation (a break in the common winding puts full primary voltage on the secondary); larger short-circuit current (lower impedance).
```

## Uses

```remember
- Interconnecting systems of nearly equal voltage (e.g. **220 kV / 400 kV** grid ties).
- **Autotransformer starter** for induction and synchronous motors.
- Variac (continuously variable AC supply) in labs.
- Boosting voltage at the end of a feeder.
```
