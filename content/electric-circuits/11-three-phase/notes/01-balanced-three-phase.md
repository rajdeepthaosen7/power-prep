Three-phase supply is three single-phase supplies, each 120° apart, like three people pedalling a bicycle in turn. The power stays smooth instead of pulsing, and fewer wires carry more power. Almost all generation and transmission uses it.

## Balanced three-phase supply

Three voltages of equal magnitude, 120° apart. Sequence **ABC (positive)**: B lags A by 120°, C lags B by 120°.

```formula
**Star (Y):** $V_L = \sqrt3V_{ph}$, $I_L = I_{ph}$; for ABC: $V_{AB} = \sqrt3V_{AN}\angle+30^\circ$.
**Delta (Δ):** $V_L = V_{ph}$, $I_L = \sqrt3I_{ph}$; line current lags the phase current by 30° (ABC).
Power: $P = \sqrt3V_LI_L\cos\phi$, $\phi$ = load (phase) angle.
```

```example Line voltage phasor
:::given
$V_{AN} = 10\angle15^\circ$ V, sequence ABC.
:::find
$V_{BC}$.
:::step $V_{AB} = \sqrt3\times10\angle(15 + 30)^\circ$
$10\sqrt3\angle45^\circ$
:::step $V_{BC}$ lags $V_{AB}$ by 120°
$10\sqrt3\angle-75^\circ$
:::answer
**$V_{BC} = 10\sqrt3\angle-75^\circ$ V.**
```

```example Star load current
:::given
Balanced star load $10\angle36.87^\circ$ Ω per phase on 400 V.
:::find
Line current and power.
:::step $V_{ph} = 400/\sqrt3$
$230.9$ V
:::step $I = 230.9/10$
$23.1$ A
:::step $P = \sqrt3\times400\times23.1\times0.8$
$12.8$ kW
:::answer
**23.1 A, 12.8 kW.**
```

```remember
- Per-phase method: replace every delta by its equivalent star ($Z_Y = Z_\Delta/3$) and solve **one phase**.
- At upf, line current is in phase with the **phase** voltage, so it is **30°** away from the **line** voltage.
- Total instantaneous power of a balanced polyphase system is **constant** ($p = 3V_{ph}I_{ph}\cos\phi$), unlike single-phase power, which pulses at $2f$.
```

![Star connection: the line voltage is √3 times the phase voltage and leads it by 30°](fig:ec11-star)

## Two-wattmeter method

```formula
For a balanced load (sequence ABC), the two wattmeters read
$$W_1 = V_LI_L\cos(30^\circ - \phi), \qquad W_2 = V_LI_L\cos(30^\circ + \phi)$$
$$P = W_1 + W_2, \qquad \tan\phi = \sqrt3\frac{W_1 - W_2}{W_1 + W_2}, \qquad Q = \sqrt3(W_1 - W_2)$$
```

```remember
| pf | Readings |
|---|---|
| 1 ($\phi = 0$) | equal |
| 0.866 | ratio 2 : 1 |
| 0.5 ($\phi = 60^\circ$) | one reads **zero** |
| < 0.5 | one reads **negative** (reverse its coil) |
| 0 | equal and opposite |
```

```example Ratio 2 : 1
:::given
Two-wattmeter readings in the ratio 2 : 1.
:::find
Power factor.
:::step $\tan\phi = \sqrt3\times\dfrac{2 - 1}{2 + 1}$
$0.577$
:::step $\phi$
$30^\circ$
:::answer
**pf = 0.866.**
```

## How the exam asks it

```remember
- Star: $V_L = \sqrt3V_{ph}$, $I_L = I_{ph}$. Delta: $V_L = V_{ph}$, $I_L = \sqrt3I_{ph}$.
- $P = \sqrt3V_LI_L\cos\phi$.
- Two wattmeters: $P = W_1 + W_2$; $\tan\phi = \sqrt3\dfrac{W_1 - W_2}{W_1 + W_2}$; at pf 0.5 one reads zero.
```

**Typical GATE-style question:** In the two-wattmeter method one wattmeter reads zero. The power factor is (A) 1 (B) 0.866 (C) 0.5 (D) 0. Answer: (C).
