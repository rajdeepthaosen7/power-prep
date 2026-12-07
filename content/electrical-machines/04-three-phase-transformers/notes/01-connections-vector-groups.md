## Three-phase transformation

Three-phase power can be transformed in two ways:
- a **bank of three single-phase transformers**, or
- one **three-phase transformer** (three limbs on one core).

A 3-phase unit is cheaper, lighter and smaller (about 15 % less iron), but if one phase fails the whole unit must be replaced. A bank allows one spare unit.

## The four basic connections

Each side (primary and secondary) can be connected in **star (Y)** or **delta (Δ)**.

```formula
Line and phase relations:
- **Star:** $V_L = \sqrt3V_{ph}$, $I_L = I_{ph}$
- **Delta:** $V_L = V_{ph}$, $I_L = \sqrt3I_{ph}$
Each winding sees its **phase** values; the turns ratio $a = N_1/N_2$ relates phase voltages.
```

| Connection | Line voltage ratio $V_{L1}/V_{L2}$ | Phase shift | Typical use |
|---|---|---|---|
| Y–Y | $a$ | 0° | rarely; problems with unbalance and 3rd harmonics |
| Δ–Δ | $a$ | 0° | LV, large currents; allows open-delta |
| Y–Δ | $\sqrt3a$ | ±30° | **step-down** at the receiving end of a line |
| Δ–Y | $a/\sqrt3$ | ±30° | **step-up** at generating stations; **distribution** (gives a neutral for 4-wire supply) |

```example Line voltage of a Δ–Y transformer
:::given
Three single-phase transformers, each 11 kV / 400 V, connected Δ–Y. Primary line voltage 11 kV.
:::find
Secondary line voltage.
:::step Primary is delta: phase voltage = line voltage
$11$ kV
:::step Secondary phase voltage from the turns ratio
$400$ V
:::step Secondary is star: $V_L = \sqrt3V_{ph}$
$\sqrt3\times400 = 693$ V
:::answer
**693 V** line to line.
```

## Why the 30° shift?

```remember
- In **Y–Y** and **Δ–Δ**, the secondary line voltage is built the same way as the primary line voltage, so they are in phase (0°) (or 180° if a winding is reversed).
- In **Y–Δ** (or Δ–Y), one side's **line** voltage equals a **phase** voltage, while the other side's line voltage is the difference of two phase voltages. Line and phase voltages of a 3-phase set are **30° apart**. So there is a **30° shift**.
```

## Vector groups and the clock notation

The phase shift is written like a clock. The **HV line voltage** is the minute hand fixed at **12**; the **LV line voltage** is the hour hand. Each hour = 30°.

```definition
**Vector group** (IS / IEC): capital letter = HV connection, small letter = LV connection, number = clock position of the LV voltage.
- **Yy0, Dd0:** 0° shift (group 1).
- **Yy6, Dd6:** 180° (group 2).
- **Yd1, Dy1:** LV lags HV by 30° (group 3).
- **Yd11, Dy11:** LV **leads** HV by 30° (group 4).
```

```remember
- **Dyn11** is the standard distribution transformer (n = neutral brought out).
- Only transformers of the **same vector group** (or groups 3 and 4 after relabelling) can be paralleled.
- Zigzag (Z) windings are used for **earthing transformers** and to handle unbalanced loads.
```

## Problems with star–star

```watchout
- The magnetising current of a transformer contains a large **third harmonic** (because of the non-linear B–H curve). Third harmonics of the three phases are **in phase** (zero-sequence). In a Y–Y bank with isolated neutral they cannot flow, so the **flux and phase voltages** become distorted (peaky) — especially in a bank of single-phase units or a shell-type core.
- Unbalanced single-phase loads shift the neutral.
- Cures: earth the primary neutral, or add a **tertiary delta winding** (stabilising winding). A delta lets the third-harmonic current circulate.
```

## Open-delta (V–V) connection

If one transformer of a Δ–Δ bank fails, the other two can still supply a 3-phase load.

```formula
$$\frac{\text{Capacity in V–V}}{\text{Capacity in }\Delta\text{–}\Delta} = \frac{1}{\sqrt3} = 57.7\%$$
Utilisation of the two remaining units: $\dfrac{\sqrt3}{2} = 86.6\%$.
```

```example Open-delta capacity
:::given
A Δ–Δ bank of three 100 kVA transformers; one unit is removed.
:::find
Load the V–V bank can supply.
:::step Full bank capacity
$300$ kVA
:::step V–V capacity $= 300/\sqrt3$
$173.2$ kVA
:::answer
**173.2 kVA** (not 200 kVA). Each remaining unit carries 86.6 kVA of useful power at full current.
```

## Scott (T) connection

Two single-phase transformers (a main and a **teaser** with $\frac{\sqrt3}{2}$ of the main's turns, tapped at the centre of the main) convert **3-phase to 2-phase** (or back). Used for electric furnaces and traction supplies.
