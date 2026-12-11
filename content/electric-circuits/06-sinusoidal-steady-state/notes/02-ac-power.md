With AC, voltage times current does not give the real power. Part of the current just flows into an inductor or a capacitor and back again each cycle, doing no useful work. Power factor tells you how much of the current is really working.

## Power in AC circuits

For $\mathbf V = V\angle\theta_v$ and $\mathbf I = I\angle\theta_i$ (rms), with $\phi = \theta_v - \theta_i$:

```formula
- **Active (real) power:** $P = VI\cos\phi$ (W) — the power actually used.
- **Reactive power:** $Q = VI\sin\phi$ (VAR) — positive for inductive (lagging) loads.
- **Apparent power:** $S = VI$ (VA).
- **Complex power:** $\mathbf S = \mathbf V\mathbf I^* = P + jQ$
- **Power triangle:** $S^2 = P^2 + Q^2$, power factor $\cos\phi = P/S$.
```

```example Current from P and Q
:::given
200 V rms source supplies 600 W and 800 VAR.
:::find
Current and power factor.
:::step $S = \sqrt{600^2 + 800^2}$
$1000$ VA
:::step $I = S/V$
$5$ A
:::step $\cos\phi = P/S$
$0.6$
:::answer
**5 A at power factor 0.6 (lagging, since Q > 0).**
```

```remember
- Only resistors absorb $P$; inductors absorb $Q$ (+), capacitors supply $Q$ (−).
- **Power factor correction:** add a shunt capacitor to supply part of the load's reactive power. Capacitor needed: $Q_C = P(\tan\phi_1 - \tan\phi_2)$.
- Low power factor → more current for the same power → more losses and bigger equipment.
```

![The impedance triangle; scale it by I² and it becomes the power triangle](fig:ec6-triangle)

## Three-phase power (balanced)

```formula
$$P = 3V_{ph}I_{ph}\cos\phi = \sqrt3V_LI_L\cos\phi$$
$$Q = \sqrt3V_LI_L\sin\phi, \qquad S = \sqrt3V_LI_L$$
$\phi$ is the angle between **phase** voltage and **phase** current (the load impedance angle).
- Star: $V_L = \sqrt3V_{ph}$, $I_L = I_{ph}$. Delta: $V_L = V_{ph}$, $I_L = \sqrt3I_{ph}$.
- Same three resistors: power in **delta = 3 ×** power in star (same supply).
```

## Maximum power transfer (AC)

```formula
Load gets maximum power when $Z_L = Z_{th}^*$ (conjugate match): $$P_{max} = \frac{|V_{th}|^2}{4R_{th}}$$
If only a resistive load is allowed: $R_L = |Z_{th}|$.
```

## Lamps in series

```example 40 W and 60 W bulbs in series
:::given
Two bulbs rated 40 W and 60 W (same rated voltage $V$) connected in series across $V$.
:::find
Which is brighter, and the total power.
:::step Resistances $R = V^2/P$
$R_{40} = \dfrac{V^2}{40}$, $R_{60} = \dfrac{V^2}{60}$ → $R_{40}$ is larger
:::step Same current in series: power $I^2R$ is larger in the larger $R$
40 W bulb brighter
:::step Total power $= \dfrac{V^2}{R_{40} + R_{60}} = \dfrac{1}{1/40 + 1/60}$ W
$24$ W
:::answer
**The 40 W bulb glows brighter; together they take only 24 W.**
```

## How the exam asks it

```remember
- $P = VI\cos\phi$, $Q = VI\sin\phi$, $S = VI$; $S^2 = P^2 + Q^2$.
- Only R takes real power; L and C take reactive power.
- Three-phase: $P = \sqrt3 V_LI_L\cos\phi$.
```

**Typical GATE-style question:** A load draws 10 A at 230 V with a power factor of 0.8 lagging. The real power is (A) 2300 W (B) 1840 W (C) 1380 W (D) 2875 W. Answer: (B).
