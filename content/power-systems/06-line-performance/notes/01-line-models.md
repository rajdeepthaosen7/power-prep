## Short, medium and long lines

A transmission line has series resistance $R$ and inductance $L$, and shunt capacitance $C$ (and a tiny conductance $G$), spread along its whole length. How we model it depends on its length:

```formula
| Line | Length (50 Hz) | Model |
|---|---|---|
| Short | up to about 80 km | series $R + jX$ only; capacitance ignored |
| Medium | 80 to 250 km | nominal-$\pi$ (half the capacitance at each end) or nominal-T |
| Long | above about 250 km | distributed parameters (exact equations, $Z_c$ and $\gamma$) |
```

```remember
- Nominal-$\pi$: series $Z$ in the middle, **$Y/2$ at each end**. So each shunt branch is **half** of the total line admittance $Y$.
- Every line is described by $V_s = AV_r + BI_r$, $I_s = CV_r + DI_r$ with $AD - BC = 1$; for a symmetrical line $A = D$.
- Short line: $A = D = 1$, $B = Z$, $C = 0$.
```

## Voltage regulation

```formula
$$\text{Regulation} = \frac{|V_{r,\,no\,load}| - |V_{r,\,full\,load}|}{|V_{r,\,full\,load}|}\times100\%$$

For a short line: $\quad \text{Regulation} \approx \dfrac{I\,(R\cos\phi \pm X\sin\phi)}{V_r}$ ( **+** lagging load, **−** leading load )
```

```remember
- The drop is **largest** when $\tan\phi = X/R$ (lagging). For a feeder with $R/X = 5$: $\tan\phi = 0.2$, pf $= 0.981$.
- Regulation is **zero** at a **leading** pf with $\tan\phi = R/X$; more leading than that, regulation becomes **negative** (receiving voltage rises above sending).
- For a medium or long line at no load: $V_{r,\,no\,load} = V_s/|A|$ (since $I_r = 0$).
```

## Losses and efficiency

```formula
$$P_{loss} = 3I^2R, \qquad I = \frac{S}{\sqrt3\,V_L} \quad\Rightarrow\quad P_{loss} = \frac{S^2R}{V_L^2}$$

$$\eta = \frac{P_r}{P_r + P_{loss}}$$
```

```example
:::given
150 MVA load at 110 kV, line loss 15 MW.
:::find
Resistance per phase.
:::step
$I = 150\times10^6/(\sqrt3\times110\times10^3) = 787.3$ A
:::step
$R = P_{loss}/(3I^2) = 15\times10^6/(3\times787.3^2)$
:::answer
$R = 8.06\ \Omega$ per phase
```

```remember
- For the same power sent, loss $\propto 1/V^2$: doubling the voltage cuts the loss to one quarter. This is why power is transmitted at high voltage.
- Loss also $\propto 1/\cos^2\phi$: poor power factor means more current and more loss.
```

```watchout
- $1/V$ is how the **current** varies; the **loss** varies as $1/V^2$.
- In 3-phase loss problems, do not forget the factor 3 (or use $S^2R/V_L^2$ directly).
```
