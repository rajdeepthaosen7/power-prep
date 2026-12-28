A transistor is a valve where a small current at the base controls a much bigger current at the collector. To use it as an amplifier we park it in the middle of its range (the Q point) so the signal can swing both ways. To use it as a switch we push it fully on (saturation) or fully off (cut-off). Most questions are about finding that Q point.

## BJT basics

```formula
$$I_E = I_C + I_B, \qquad I_C = \beta I_B, \qquad \alpha = \frac{I_C}{I_E} = \frac{\beta}{1 + \beta}$$
```

## Regions of operation

| Region | BE junction | CB junction | Use |
|---|---|---|---|
| **Cut-off** | reverse | reverse | switch OFF |
| **Active** | forward | reverse | **amplifier** |
| **Saturation** | forward | **forward** | switch ON ($V_{CE,sat} \approx 0.2$ V) |
| Reverse active | reverse | forward | rarely used |

```remember
**Test for saturation:** find $I_B$, then $\beta I_B$. If this is more than the largest possible collector current $\dfrac{V_{CC} - V_{CE,sat}}{R_C}$, the transistor is **saturated**.
```

```example Active or saturated?
:::given
$V_{CC} = 10$ V, $R_B = 100$ kΩ from 10 V, $R_C = 2$ kΩ, $\beta = 100$, $V_{BE} = 0.7$ V.
:::find
Region.
:::idea The base asks for 9.3 mA, but the collector resistor can only let 4.9 mA through.
:::step $I_B = (10 - 0.7)/100\text{ k}$
$93$ µA
:::step $\beta I_B$
$9.3$ mA
:::step Maximum $I_C = (10 - 0.2)/2\text{ k}$
$4.9$ mA < 9.3 mA
:::answer
**Saturated** ($I_C = 4.9$ mA, $V_{CE} = 0.2$ V).
:::remember **βI_B > I_C,max → saturated.**
```

![BJT output characteristics with the dc load line and the Q point](fig:ad6-bjt)

## Biasing

The **voltage-divider bias** with an emitter resistor is the most stable: $V_B = V_{CC}\dfrac{R_2}{R_1 + R_2}$, $V_E = V_B - 0.7$, $I_E = V_E/R_E$. The emitter resistor gives negative feedback that keeps $I_C$ steady against changes in $\beta$ and temperature.

```formula
Stability factor $S = \dfrac{\partial I_C}{\partial I_{CO}}$: fixed bias $S = 1 + \beta$ (poor); voltage-divider bias $S$ small (good).
```

## Small-signal amplifier

```formula
$$g_m = \frac{I_C}{V_T}, \qquad r_\pi = \frac{\beta}{g_m}$$
Common emitter (no $R_E$ bypass issues): $$A_v = -g_mR_C = -\frac{\beta R_C}{r_\pi}$$
With an unbypassed $R_E$: $A_v \approx -\dfrac{R_C}{R_E}$.
```

| Configuration | Voltage gain | Current gain | $Z_{in}$ | $Z_{out}$ | Phase |
|---|---|---|---|---|---|
| **CE** | high | high | medium | medium-high | **180°** |
| **CB** | high | ≈ 1 | low | high | 0° |
| **CC (emitter follower)** | ≈ 1 | high | high | low | 0° |

## Gain in decibels

```formula
Power: $G_{dB} = 10\log\dfrac{P_2}{P_1}$; voltage (same impedance): $G_{dB} = 20\log\dfrac{V_2}{V_1}$.
Cascade: total dB gain = sum of stage gains.
```

```example From dB to volts
:::given
Voltage gain 15 dB, input 0.8 V.
:::find
Output.
:::idea dB is a way to count factors; go back with ten to the power.
:::step $10^{15/20}$
$5.62$
:::step $0.8\times5.62$
$4.5$ V
:::answer
**4.5 V.**
:::remember **Voltage: 10^(dB/20). 6 dB ≈ × 2.**
```

```example Cable loss
:::given
Only 5 % of the input power reaches the end of a cable.
:::find
Loss in dB.
:::idea A twentieth arrives. For power the logarithm is taken ten times.
:::step $10\log(1/0.05) = 10\log20$
$13.0$
:::answer
**13 dB.**
:::remember **Power: 10 log. Half = 3 dB, a tenth = 10 dB.**
```

## How the exam asks it

```remember
- $I_C = \beta I_B$, $I_E = I_B + I_C$, $\alpha = \beta/(1+\beta)$.
- Active region: BE forward, BC reverse. Saturation: both forward. Cut-off: both reverse.
- Voltage-divider bias gives the most stable Q point.
- CE: high voltage gain with 180° phase shift; CC (emitter follower): gain about 1, high input and low output resistance.
```

**Typical GATE-style question:** A transistor has β = 99. Its α is (A) 0.99 (B) 0.9 (C) 1.01 (D) 0.5. Answer: (A)
