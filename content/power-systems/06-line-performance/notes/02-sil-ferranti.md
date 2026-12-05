## Surge impedance $Z_c$

A long line is not one lumped $R$, $L$, $C$; every metre has a little series inductance $L$ (henry per metre) and a little shunt capacitance $C$ (farad per metre). A wave that runs along such a line "sees" a fixed ratio of voltage to current. This ratio is the **surge (characteristic) impedance**:

```formula
$$Z_c = \sqrt{\frac{z}{y}} = \sqrt{\frac{R + j\omega L}{G + j\omega C}} \quad\xrightarrow{\text{lossless}}\quad Z_c = \sqrt{\frac{L}{C}}\ \ \Omega$$
```

```remember
- $L$ and $C$ are **per unit length**, so $Z_c$ does **not** depend on the length of the line. A 400 km line and 200 km of the same line both have the same $Z_c$.
- Typical values: overhead line $\approx 400\ \Omega$ (300–500); underground cable $\approx 40\ \Omega$ (30–60).
- From a nominal-$\pi$ model: use the **total** shunt admittance $Y$ (each end branch is only $Y/2$): $Z_c = \sqrt{Z/Y}$.
```

```example From nominal-π values
:::given
Series $Z = 100\angle80^\circ\ \Omega$; each shunt branch has reactance $X = 3300\ \Omega$.
:::find
$|Z_c|$.
:::step Admittance of one branch
$Y/2 = 1/3300$ S
:::step Total shunt admittance
$Y = 2/3300$ S
:::step Ratio
$|Z|/|Y| = 100 \times 3300/2 = 165000$
:::step Square root
$\sqrt{165000} = 406.2$
:::answer
$|Z_c| = 406.2\ \Omega$. Sense check: close to the usual 400 Ω.
```

## Propagation constant and wavelength

```formula
$$\gamma = \alpha + j\beta = \sqrt{zy}, \qquad \text{lossless: } \beta = \omega\sqrt{LC}\ \text{rad/m}$$

$$\lambda = \frac{2\pi}{\beta}, \qquad v = \frac{1}{\sqrt{LC}} \approx 3\times10^8\ \text{m/s (overhead line)}$$
```

```remember
- At 50 Hz, $\lambda = v/f \approx 3\times10^8/50 = 6000$ km. A 300 km line is only about 5 % of a wavelength.
- **Distortionless line** (Heaviside condition): $\dfrac{R}{L} = \dfrac{G}{C}$, i.e. $RC = LG$. Then all frequencies travel at the same speed and get the same attenuation $\alpha = \sqrt{RG}$, so a signal keeps its shape.
```

## Surge impedance loading (SIL)

```definition
**SIL** is the power a line delivers when it is terminated in a resistance equal to $Z_c$ (a "natural load"):
$$\text{SIL} = \frac{V_L^2}{Z_c}\quad (V_L = \text{line voltage})$$
```

At SIL, the VARs **made** by the line's capacitance ($\propto V^2$) exactly equal the VARs **used** by its inductance ($\propto I^2$). So:

```remember
- Voltage is the **same** all along the line (flat profile) and the power factor is **unity** at every point.
- SIL does not depend on length. Quick values ($Z_c = 400\ \Omega$): 132 kV → 44 MW; 220 kV → 121 MW; 400 kV → 400 MW; 765 kV → about 1460 MW.
- Load **below SIL** → line makes extra VARs → receiving voltage **rises** → use **shunt reactors** (inductive compensation).
- Load **above SIL** → line uses extra VARs → voltage **falls** → use **shunt capacitors** or series capacitors.
- Long lines are limited by **stability**, not by conductor heating: $P_{max} = V_sV_r/X$, and $X$ grows with length. Short lines are limited by **thermal** rating.
- $P_{max} \propto V^2$: running an 800 kV line at 400 kV gives a quarter of the power. Bundled conductors and series capacitors **reduce $X$** and raise $P_{max}$.
```

## Ferranti effect

```definition
**Ferranti effect:** on a long line at **light load or no load**, the receiving-end voltage is **higher** than the sending-end voltage.
```

Why: with almost no load current, the line's capacitive charging current flows through the series inductance. The drop across an inductor carrying a leading current **adds** to the voltage, so the voltage rises along the line. It grows with the square of the length ($\Delta V \propto \omega^2LC\,l^2$).

```watchout
- Ferranti effect is a **light-load** effect, never a heavy-load one.
- Cure: **shunt reactors** at the receiving end, not capacitors.
- $1/\sqrt{LC}$ is the wave **velocity**, $\sqrt{L/C}$ is the **impedance**: do not mix them up.
```
