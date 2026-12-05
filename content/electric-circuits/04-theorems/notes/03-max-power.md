## Maximum power transfer

A source with internal resistance $R_s$ feeds a load $R_L$. The load current is $I = V/(R_s + R_L)$ and the load power is

```formula
$$P_L = \frac{V^2R_L}{(R_s+R_L)^2}$$
```

Small $R_L$: big current but little voltage. Large $R_L$: big voltage but little current. In between there is a best value.

```formula
| Source / load | Load for maximum power | Maximum power |
|---|---|---|
| DC: $R_s$, load $R_L$ | $R_L = R_s$ | $P_{max} = \dfrac{V^2}{4R_s}$ |
| AC: $Z_s = R_s + jX_s$, **any** load $Z_L$ | $Z_L = Z_s^* = R_s - jX_s$ (conjugate) | $\dfrac{V_{rms}^2}{4R_s}$ |
| AC: $Z_s$, **purely resistive** load | $R_L = \lvert Z_s\rvert = \sqrt{R_s^2+X_s^2}$ | |
```

```example Resistive load on a complex source
:::given
Internal impedance $4 + j3\ \Omega$; purely resistive load.
:::find
Best $R_L$.
:::step $|Z_s|^2$
$4^2 + 3^2 = 25$
:::step Square root
$R_L = 5\ \Omega$
:::answer
5 Ω (a 3-4-5 triangle).
```

## Efficiency at maximum power

```remember
- At $R_L = R_s$, the same power is lost inside the source as is delivered: **efficiency = 50 %**.
- So if the load gets 30 W, the source **generates 60 W**.
- Power systems do **not** run at maximum power transfer (they want high efficiency); communication and electronics circuits do (they want maximum signal).
```

## When the source resistance is the variable

```remember
- The rule $R_L = R_s$ is for a **variable load** with a fixed source. If the **source** (or a series resistor) is the thing you can change, power in a fixed load is largest when that series resistance is as **small as possible** (zero).
- Example: 10 V source, 6 Ω series, 3 Ω load, $R$ across the 6 Ω. Making $R = 0$ shorts the 6 Ω, so the load gets all 10 V: $P = 100/3 = 33.3$ W, the most possible.
```

## Variable $R$ with fixed $X$

```remember
- With $V$, a variable $R$ and fixed $X$ in series, $P = \dfrac{V^2R}{R^2+X^2}$ is maximum at $R = |X|$; $P_{max} = \dfrac{V^2}{2|X|}$.
- As $R$ varies from 0 to ∞, the tip of the current phasor moves on a **semicircle** (diameter $V/X$).
```

```watchout
- Purely resistive load on a complex source: use $|Z_s|$, not $R_s$.
- 50 % efficiency means power **generated** is twice the load power.
```
