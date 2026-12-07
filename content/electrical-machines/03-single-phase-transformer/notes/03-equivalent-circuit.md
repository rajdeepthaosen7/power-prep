## Why a practical transformer is not ideal

A real transformer differs from the ideal one in four ways:

```formula
| Imperfection | Effect | Shown in the circuit as |
|---|---|---|
| Winding resistance | $I^2R$ copper loss, voltage drop | $R_1$, $R_2$ in series |
| **Leakage flux**: a little flux links only its own winding | voltage drop (reactive) | leakage reactances $X_1$, $X_2$ in series |
| Core loss | power loss even at no load | $R_0$ in shunt |
| Finite permeability | magnetising current | $X_0$ in shunt |
```

## Referring quantities to one side

To draw one circuit for both windings, we move ("refer") all secondary quantities to the primary side (or the other way). The rule keeps the power and the mmf unchanged:

```formula
$$R_2' = R_2\left(\frac{N_1}{N_2}\right)^2, \qquad X_2' = X_2\left(\frac{N_1}{N_2}\right)^2, \qquad Z_L' = Z_L\left(\frac{N_1}{N_2}\right)^2$$
$$V_2' = V_2\frac{N_1}{N_2}, \qquad I_2' = I_2\frac{N_2}{N_1}$$
```

In words: impedances are referred by the **square** of the turns ratio; voltages by the ratio; currents by the inverse ratio.

```example Referring the secondary resistance
:::given
A 2000/200 V transformer has $R_2 = 0.02\ \Omega$.
:::find
$R_2$ referred to the HV side.
:::step $(N_1/N_2)^2 = (2000/200)^2$
$100$
:::step Multiply
$0.02\times100 = 2\ \Omega$
:::answer
$R_2' = 2\ \Omega$.
```

## The equivalent circuit

The **exact equivalent circuit** (referred to the primary): $R_1 + jX_1$ in series, then the shunt branch $R_0 \parallel X_0$, then $R_2' + jX_2'$ in series, then the load $Z_L'$.

Since $I_0$ is tiny, the shunt branch can be moved to the supply terminals with little error. Then the series parts combine:

```formula
$$R_{01} = R_1 + R_2', \qquad X_{01} = X_1 + X_2', \qquad Z_{01} = \sqrt{R_{01}^2 + X_{01}^2} \quad\text{(equivalent, referred to primary)}$$
```

This **approximate equivalent circuit** is what we use for regulation and efficiency.

## Per-unit / percentage drops

```definition
- $\varepsilon_r = \dfrac{I_{1,FL}R_{01}}{V_1}$ — per-unit resistance drop (also = full-load copper loss ÷ rating).
- $\varepsilon_x = \dfrac{I_{1,FL}X_{01}}{V_1}$ — per-unit reactance drop.
- $\varepsilon_z = \sqrt{\varepsilon_r^2 + \varepsilon_x^2}$ — per-unit impedance drop (the "% impedance" on the nameplate).
```

## The transformer as coupled coils

Leakage can also be described by self and mutual inductances. With the secondary **shorted** ($V_2 = 0$):

$$0 = j\omega L_2I_2 + j\omega MI_1 \Rightarrow I_2 = -\frac{M}{L_2}I_1$$
$$V_1 = j\omega L_1I_1 + j\omega MI_2 = j\omega\left(L_1 - \frac{M^2}{L_2}\right)I_1$$

```formula
$$L_{eff} = L_1 - \frac{M^2}{L_2} = L_1(1 - k^2), \qquad k = \frac{M}{\sqrt{L_1L_2}}$$
This is the leakage inductance seen from the primary during an SC test.
```

```example Effective inductance with the secondary shorted
:::given
$L_1 = 800$ mH, $L_2 = 600$ mH, $M = 480$ mH.
:::find
Inductance seen by the source.
:::step $M^2 = 480^2$
$230\,400$
:::step $\div L_2 = 600$
$384$ mH
:::step $800 - 384$
$416$ mH
:::answer
416 mH. Check: $k = 480/\sqrt{800\times600} = 480/692.8 = 0.693$; $800(1 - 0.48) = 416$ ✓.
```

## Why the flux falls slightly with load

In the exact circuit, $E_1 = V_1 - I_1(R_1 + jX_1)$. More load → more $I_1$ → bigger drop → $E_1$ falls a little → flux ($\propto E_1$) **decreases slightly** with load. In an ideal transformer it would be strictly constant.

## Quick revision

```remember
- Series: $R_1, X_1, R_2, X_2$ (copper loss and leakage). Shunt: $R_0, X_0$ (core loss, magnetising).
- Refer impedances by $(N_1/N_2)^2$.
- Approximate circuit: $R_{01} = R_1 + R_2'$, $X_{01} = X_1 + X_2'$.
- Secondary shorted: $L_{eff} = L_1 - M^2/L_2$.
- Flux decreases slightly as load rises (practical transformer).
```

```watchout
- Impedances use the **square** of the turns ratio.
- Referring to the HV side makes impedances **bigger**.
```
