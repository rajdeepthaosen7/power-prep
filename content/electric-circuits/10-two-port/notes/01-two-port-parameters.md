Often we don't care what is inside a box, only how it behaves at its two pairs of terminals: an amplifier, a filter, a transmission line. A two-port model describes the box with four numbers that link the two voltages and two currents. Different parameter sets just pick different pairs as the inputs.

## Two-port network

A box with an input port ($V_1$, $I_1$) and an output port ($V_2$, $I_2$), both currents entering. Four variables, two equations — six ways to choose which two are "outputs".

![The two-port conventions: both currents flow into the box](fig:ec10-box)

## The parameter sets

```formula
| Name | Equations | How to find |
|---|---|---|
| **Z (open-circuit impedance)** | $V_1 = Z_{11}I_1 + Z_{12}I_2$, $V_2 = Z_{21}I_1 + Z_{22}I_2$ | open the other port ($I = 0$) |
| **Y (short-circuit admittance)** | $I_1 = Y_{11}V_1 + Y_{12}V_2$, $I_2 = Y_{21}V_1 + Y_{22}V_2$ | short the other port ($V = 0$) |
| **h (hybrid)** | $V_1 = h_{11}I_1 + h_{12}V_2$, $I_2 = h_{21}I_1 + h_{22}V_2$ | $h_{11}, h_{21}$: output shorted; $h_{12}, h_{22}$: input open |
| **ABCD (transmission)** | $V_1 = AV_2 - BI_2$, $I_1 = CV_2 - DI_2$ | used for cascades and power lines |
$Y = Z^{-1}$.
```

```example Z-parameters of a T network
:::given
T network: series arms 10 Ω (input) and 5 Ω (output), shunt arm 50 Ω.
:::find
$Z_{11}$, $Z_{12}$, $Z_{22}$.
:::step $Z_{11}$: output open, input sees series + shunt
$10 + 50 = 60$ Ω
:::step $Z_{21}$: output open, $V_2$ = voltage on the shunt $= 50I_1$
$50$ Ω
:::step $Z_{22}$: input open
$5 + 50 = 55$ Ω
:::answer
**$Z_{11} = 60$, $Z_{12} = Z_{21} = 50$, $Z_{22} = 55$ Ω.**
```

## Reciprocity and symmetry

```remember
| Condition | Z | Y | h | ABCD |
|---|---|---|---|---|
| **Reciprocal** (R, L, C, transformers; no dependent sources) | $Z_{12} = Z_{21}$ | $Y_{12} = Y_{21}$ | $h_{12} = -h_{21}$ | $AD - BC = 1$ |
| **Symmetrical** (ports can be swapped) | $Z_{11} = Z_{22}$ | $Y_{11} = Y_{22}$ | $h_{11}h_{22} - h_{12}h_{21} = 1$ | $A = D$ |
```

## Interconnections

```remember
- **Series–series:** add Z matrices.
- **Parallel–parallel:** add Y matrices.
- **Series–parallel:** add h matrices.
- **Cascade:** multiply ABCD matrices (in order).
```

```formula
Transmission line ABCD: short line $A = D = 1$, $B = Z$, $C = 0$; at no load ($I_2 = 0$) the receiving voltage is $V_S/A$.
```

## Uses

- h-parameters model **transistors** ($h_{ie}$, $h_{fe}$…).
- ABCD models **transmission lines** and cascaded filters.
- Z and Y model passive networks and filters.

## How the exam asks it

```remember
- Reciprocal: $z_{12} = z_{21}$, $y_{12} = y_{21}$, $h_{12} = -h_{21}$, $AD - BC = 1$.
- Symmetric: $z_{11} = z_{22}$, $A = D$.
- Cascade: multiply ABCD; series: add Z; parallel: add Y.
```

**Typical GATE-style question:** For a reciprocal two-port, $AD - BC$ equals (A) 0 (B) 1 (C) −1 (D) $A + D$. Answer: (B).
