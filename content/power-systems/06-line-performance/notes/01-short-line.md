## What "performance of a line" means

A transmission line takes power from a **sending end** (S, the power station side) to a **receiving end** (R, the load side). When we say "performance", we ask three questions:

1. **Voltage:** how much does the voltage change from no load to full load at the receiving end? (voltage regulation)
2. **Losses:** how much power is lost as heat in the line? (efficiency)
3. **Limits:** how much power can the line carry?

To answer them we need a **model** (an equivalent circuit) of the line. Let us first meet the four things a line has.

```definition
Every line has four **line constants**, spread evenly along its whole length (per km):
- **Resistance $R$** (Ω): the conductor's resistance. Causes $I^2R$ loss.
- **Inductance $L$** (H): from the magnetic field around the conductors. Its reactance $X_L = 2\pi fL$ causes most of the voltage drop.
- **Capacitance $C$** (F): the two conductors (or a conductor and earth) with air between them form a capacitor. It draws a **charging current** even at no load.
- **Conductance $G$** (S): leakage over insulators and corona. Very small; almost always neglected.
```

$R$ and $L$ are in **series** with the line (the load current flows through them). $C$ and $G$ are in **shunt** (they sit between the conductor and the neutral).

## Short, medium and long lines

The capacitance matters only when the line is long, because the charging current grows with length (and with voltage). So lines are put in three classes:

```formula
| Class | Length (approx.) | Voltage | Capacitance | Model used |
|---|---|---|---|---|
| **Short** | up to 80 km | up to about 20 kV | neglected | series $R + jX$ only |
| **Medium** | 80 km to 250 km | 20 kV to 100 kV | lumped at one or two points | nominal T or nominal π |
| **Long** | above 250 km | above 100 kV | spread along the line | exact (distributed) equations |
```

These limits are rough; books differ a little (some say 50 km and 150 km). The idea matters more: **the longer the line, the more the capacitance matters.**

## The short line model

In a short line we neglect $C$ and $G$. What remains is just a series impedance:

```formula
$$Z = R + jX_L \quad\text{(for the whole line, per phase)}, \qquad I_S = I_R = I$$
$$V_S = V_R + I\,Z$$
```

$V_S$, $V_R$ = sending- and receiving-end **phase** voltages; $I$ = line current. The same current flows at both ends because there is no shunt branch to take any current away.

Always work **per phase** (phase voltage = line voltage ÷ $\sqrt3$ for a star system), then multiply power by 3 at the end.

## The phasor picture and the approximate drop

Take $V_R$ as the reference (along the real axis). The load draws $I$ lagging $V_R$ by $\phi_R$ (the load power factor angle). Then:
- The drop $IR$ is **in phase with $I$**.
- The drop $IX$ is **90° ahead of $I$**.
- $V_S$ is the phasor sum $V_R + IR + jIX$.

Breaking $I$ into $I\cos\phi_R$ (in phase with $V_R$) and $I\sin\phi_R$ (lagging by 90°), the part of $IZ$ **along** $V_R$ is $IR\cos\phi_R + IX\sin\phi_R$. Since the angle between $V_S$ and $V_R$ is small, $|V_S|$ is almost $V_R$ plus this part:

```formula
$$V_S \approx V_R + I(R\cos\phi_R + X\sin\phi_R) \qquad (\text{lagging pf})$$
$$V_S \approx V_R + I(R\cos\phi_R - X\sin\phi_R) \qquad (\text{leading pf})$$
```

```example Sending-end voltage
:::given
Short line per phase: $R = 3\ \Omega$, $X = 4\ \Omega$. Load: $V_R = 6000$ V (phase), $I = 100$ A at pf 0.8 lagging.
:::find
$V_S$ (approximate).
:::step $\sin\phi_R$ for pf 0.8 (3-4-5 triangle)
$\sin\phi_R = 0.6$
:::step $R\cos\phi_R$
$3\times0.8 = 2.4$
:::step $X\sin\phi_R$
$4\times0.6 = 2.4$
:::step Add
$2.4 + 2.4 = 4.8\ \Omega$
:::step Drop
$100\times4.8 = 480$ V
:::step $V_S$
$6000 + 480 = 6480$ V
:::answer
$V_S \approx 6480$ V. The exact phasor sum is $6480 + j140$, magnitude 6481.5 V, so the shortcut is very good.
```

![Phasor diagram of a short line at lagging power factor](fig:c-ps6-short-phasor)

## Voltage regulation

```definition
**Voltage regulation** is the rise in receiving-end voltage when full load is removed (sending-end voltage kept constant), as a fraction of the full-load voltage:
$$\text{Regulation} = \frac{V_{R,\text{no load}} - V_{R,\text{full load}}}{V_{R,\text{full load}}}\times100\%$$
```

For a short line at no load there is no current, so $V_{R,\text{no load}} = V_S$. Therefore

```formula
$$\text{Regulation (short line)} = \frac{V_S - V_R}{V_R}\times100\% \approx \frac{I(R\cos\phi_R \pm X\sin\phi_R)}{V_R}\times100\%$$
(+ for lagging, − for leading pf)
```

In the example above: regulation $= 480/6000 = 8\%$. A **smaller** regulation is better: the consumer's voltage hardly changes with load.

### How power factor changes regulation

- **Lagging pf:** both terms add → regulation is **positive and large**. The more lagging, the worse (as long as $X > R$).
- **Unity pf:** only $IR$ remains → small positive regulation.
- **Leading pf:** the $X\sin\phi_R$ term subtracts → regulation can become **zero or even negative** (receiving voltage higher than sending voltage).

### Zero regulation

Regulation is zero when the bracket is zero (leading pf):

```formula
$$R\cos\phi_R - X\sin\phi_R = 0 \ \Rightarrow\ \tan\phi_R = \frac{R}{X}\ \text{(leading)}$$
Equivalently the load power factor $\cos\phi_R = \dfrac{X}{\sqrt{R^2+X^2}} = \dfrac{X}{Z}$, and $\phi_R = 90^\circ - \theta$ where $\theta = \tan^{-1}(X/R)$ is the line impedance angle.
```

### Maximum regulation

Regulation is largest when $R\cos\phi + X\sin\phi$ is largest. Differentiate and set to zero: $-R\sin\phi + X\cos\phi = 0$, so

```formula
$$\tan\phi_R = \frac{X}{R}\ \text{(lagging)} \quad\Leftrightarrow\quad \phi_R = \theta \ \ (\text{load angle = line impedance angle})$$
Then the drop is $IZ$ itself (all of $IZ$ lies along $V_R$).
```

```example Feeder with R/X = 5
:::given
A distribution feeder has $R/X = 5$.
:::find
Load pf for the **maximum** voltage drop.
:::step Maximum drop when $\tan\phi = X/R$
$\tan\phi = 1/5 = 0.2$
:::step Small angle: $\cos\phi = 1/\sqrt{1 + 0.2^2}$
$1/\sqrt{1.04}$
:::step $\sqrt{1.04} \approx 1.02$
$\cos\phi \approx 0.98$ lagging
:::answer
pf ≈ 0.98 lagging. Sense check: a feeder that is mostly resistance ($R \gg X$) has its worst drop at a pf close to unity ✓.
```

## Line losses and efficiency

```formula
$$\text{Loss (3-phase)} = 3I^2R, \qquad \eta = \frac{P_R}{P_R + 3I^2R}\times100\%$$
$R$ = resistance per phase; $P_R$ = power delivered at the receiving end.
```

Write the current in terms of the load. For a 3-phase load of $S$ VA at line voltage $V_L$: $I = S/(\sqrt3V_L)$. So

```formula
$$\text{Loss} = 3\left(\frac{S}{\sqrt3V_L}\right)^2R = \frac{S^2R}{V_L^2} = \frac{P^2R}{V_L^2\cos^2\phi}$$
```

This one line explains three exam favourites:
- For fixed **complex power** $S$, loss $\propto 1/V^2$: double the voltage, quarter the loss.
- For fixed real power $P$, loss $\propto 1/\cos^2\phi$: a poor power factor raises loss.
- Loss is the same whether you use per-phase or 3-phase values, as long as you are consistent.

```example Resistance from loss
:::given
110 kV line, load 150 MVA, line loss 15 MW.
:::find
Resistance per phase.
:::step Rearrange $\text{Loss} = S^2R/V_L^2$
$R = \text{Loss}\times V_L^2/S^2$
:::step $V_L^2/S^2$ in easy units: $(110/150)^2$
$(0.7333)^2 = 0.5378$
:::step Units: kV²/MVA² × MW gives Ω
$R = 15\times0.5378$
:::step Multiply
$8.07\ \Omega$
:::answer
About 8.06 Ω. Sense check: current $= 150\text{M}/(1.732\times110\text{k}) = 787$ A; $3\times787^2\times8.07 = 15$ MW ✓.
```

```example Efficiency
:::given
Line delivers 30 MW; current 200 A; $R = 10\ \Omega$ per phase.
:::find
Efficiency.
:::step Loss
$3\times200^2\times10 = 3\times40000\times10 = 1.2$ MW
:::step Input
$30 + 1.2 = 31.2$ MW
:::step Efficiency
$30/31.2 = 0.9615$
:::answer
96.2 %.
```

## How the exam asks it

```remember
- Short line: only series $R + jX$; $I_S = I_R$; regulation $= (V_S - V_R)/V_R$.
- Approximate drop $= I(R\cos\phi \pm X\sin\phi)$; + lagging, − leading.
- Zero regulation: leading pf with $\tan\phi = R/X$. Maximum regulation: lagging pf with $\tan\phi = X/R$ (pf angle = impedance angle).
- Negative regulation only at leading pf.
- Loss $= S^2R/V_L^2$; loss ∝ $1/V^2$ and ∝ $1/\cos^2\phi$.
```

```watchout
- Use **phase** voltage with per-phase impedance. Using line voltage with per-phase $Z$ gives $\sqrt3$ errors.
- Zero regulation needs **leading** pf; maximum regulation needs **lagging** pf. Do not swap $R/X$ and $X/R$.
- Regulation is divided by the **full-load** receiving voltage, not by $V_S$.
```

**Typical GATE-style question:** *"A short line has $R = X$. The load power factor for zero voltage regulation is…"* $\tan\phi = R/X = 1$, so **0.707 leading**.
