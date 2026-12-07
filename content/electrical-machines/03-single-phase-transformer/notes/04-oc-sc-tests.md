## Why tests instead of loading

To find a large transformer's losses, efficiency and regulation, we could load it fully, but that would waste a lot of power and need a huge load. Two simple tests give all the equivalent-circuit values while using very little power.

## Open-circuit (no-load) test

```definition
- **Done on:** the **LV side** (HV side left open).
- **Applied:** **rated voltage** (of the LV side) at rated frequency.
- **Measured:** $V_0$, $I_0$, $W_0$.
- **Gives:** **iron (core) loss** and the shunt branch $R_0$, $X_0$.
```

Why the LV side: rated LV voltage is easy to supply and safe to measure; the current is only a few % of the LV rating.

Why the wattmeter reads core loss: at rated voltage the flux is normal, so the core loss is full; the current is tiny, so copper loss is negligible.

```formula
$$W_0 = \text{iron loss}, \quad \cos\phi_0 = \frac{W_0}{V_0I_0}, \quad I_w = I_0\cos\phi_0, \quad I_m = I_0\sin\phi_0, \quad R_0 = \frac{V_0}{I_w}, \quad X_0 = \frac{V_0}{I_m}$$
(values belong to the side on which the test is done)
```

## Short-circuit test

```definition
- **Done on:** the **HV side** (LV side shorted by a thick link).
- **Applied:** a **small voltage** (5–10 % of rated), raised until **rated current** flows.
- **Measured:** $V_{sc}$, $I_{sc}$, $W_{sc}$.
- **Gives:** **full-load copper loss** and the series values $R_{eq}$, $X_{eq}$, $Z_{eq}$.
```

Why the HV side: its rated current is smaller, so ammeters and wattmeter coils are easier; the needed voltage (a few % of HV) is convenient.

Why iron loss is negligible: the applied voltage is only 5–10 % of rated, so the **flux is a small fraction of normal**; iron loss ($\propto$ about $B^2$) is tiny.

```formula
$$W_{sc} = \text{copper loss at } I_{sc}, \quad Z_{eq} = \frac{V_{sc}}{I_{sc}}, \quad R_{eq} = \frac{W_{sc}}{I_{sc}^2}, \quad X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}$$
If the test is not at rated current: $P_{cu,FL} = W_{sc}\left(\dfrac{I_{rated}}{I_{sc}}\right)^2$.
```

```example SC test at 90 % current
:::given
SC loss measured at 90 % of rated current: 81 W.
:::find
Full-load copper loss.
:::step Copper loss ∝ current²: $81/(0.9)^2$
$81/0.81$
:::answer
100 W.
```

## Choosing the meters

```remember
- OC test: rated voltage, very small current, **very low pf** → a **low power factor (LPF) wattmeter**, small current range.
- SC test: rated current, small voltage, pf moderate → an ordinary (high pf) wattmeter with a current range above rated current.
```

```example Pick the wattmeters
:::given
230/115 V, 2 kVA. Available: W1 250 V 10 A LPF; W2 250 V 5 A LPF; W3 150 V 10 A HPF; W4 150 V 5 A HPF.
:::find
Meters for OC and SC tests.
:::step OC on 115 V side: voltage range ≥ 115 V, LPF, small current
W2
:::step SC on 230 V side: rated current $2000/230$
$8.7$ A → 10 A range, small voltage, ordinary pf → W3
:::answer
W2 for OC, W3 for SC.
```

## Quick revision

```remember
- OC test: LV side, rated V → iron loss, $R_0$, $X_0$.
- SC test: HV side, rated I at 5–10 % V → copper loss, $R_{eq}$, $X_{eq}$; iron loss negligible (low flux).
- Copper loss scales with current²; iron loss is constant.
```

```watchout
- OC on LV, SC on HV — don't swap them.
- In the SC test the HV winding is **energized** and the LV winding is **shorted**.
```
