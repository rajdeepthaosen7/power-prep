## What a controlled rectifier does

A thyristor (SCR) conducts only after it gets a gate pulse while forward biased. Delaying that pulse by the **firing angle** $\alpha$ (measured from the point where a diode would start conducting) cuts off part of each half-cycle, so the **average DC output** can be controlled.

Notation: $V_m$ = peak of the phase (or single-phase) supply, $V_{mL}$ = peak line voltage, $V_{rms}$ = rms supply.

## Output voltage formulas

```formula
| Converter | $V_{dc}$ (continuous current) | Pulses $p$ |
|---|---|---|
| 1-ph half-wave, **R load** | $\dfrac{V_m}{2\pi}(1+\cos\alpha)$ | 1 |
| 1-ph full converter (bridge or mid-point) | $\dfrac{2V_m}{\pi}\cos\alpha$ | 2 |
| 1-ph semi (half-controlled) converter | $\dfrac{V_m}{\pi}(1+\cos\alpha)$ | 2 |
| 3-ph half-wave (3-pulse) | $\dfrac{3\sqrt3V_m}{2\pi}\cos\alpha = 1.17V_{ph}\cos\alpha$ | 3 |
| 3-ph full converter (6-pulse) | $\dfrac{3V_{mL}}{\pi}\cos\alpha = 1.35V_L\cos\alpha$ | 6 |
| 3-ph semi converter | $\dfrac{3V_{mL}}{2\pi}(1+\cos\alpha)$ | 6 for $\alpha<60^\circ$, 3 above |
```

```remember
- Maximum DC is at $\alpha = 0$: 1-ph full bridge on 230 V → $0.9\times230 = 207$ V. If $V_{dc}(0) = 300$ V, then $V_{dc}(\alpha) = 300\cos\alpha$.
- A **full converter** can give **negative** average voltage ($\alpha > 90^\circ$) with current still positive: power flows **from DC to AC** = **line-commutated inverter** (e.g. regenerating a motor or feeding solar/battery power back). Practical limit $\alpha \approx 150$–$165^\circ$ (needs margin for turn-off).
- A **semi-converter** and a converter with a **free-wheeling diode** can never give negative voltage: one quadrant only.
- A **3-ph semi converter** works as 6-pulse at small $\alpha$ and 3-pulse at large $\alpha$.
```

```example Inverter mode
:::given
3-ph full converter feeds 50 kW at 420 V DC into a 415 V AC grid (line-commutated inverter).
:::find
Firing angle.
:::step Inverter: the DC side has a source of 420 V pushing power; converter voltage is negative
$V_{dc} = -420$ V
:::step Formula
$1.35\times415\cos\alpha = -420$
:::step $1.35\times415$
$560.3$
:::step $\cos\alpha$
$-420/560.3 = -0.75$
:::answer
$\alpha \approx 138.6^\circ$
```

```example Half-wave on R load
:::given
230 V, 50 Hz, $\alpha = 60^\circ$, R load.
:::find
$V_{dc}$.
:::step Peak
$V_m = 230\sqrt2 = 325.3$ V
:::step $(1+\cos60^\circ)$
$1.5$
:::step $V_{dc} = \dfrac{325.3}{2\pi}\times1.5$
$51.77\times1.5 = 77.7$ V
:::answer
About 77.6 V.
```

## Thyristor and line currents (constant $I_d$)

```formula
| Converter | Each thyristor conducts | Thyristor avg | Thyristor rms | Line (input) rms |
|---|---|---|---|---|
| 1-ph full bridge | 180° | $I_d/2$ | $I_d/\sqrt2$ | $I_d$ |
| 3-ph full bridge | 120° | $I_d/3$ | $I_d/\sqrt3$ | $\sqrt{2/3}\,I_d = 0.816I_d$ |
```

```example Thyristor rms in a 6-pulse bridge
:::given
50 kW at 420 V DC, constant current.
:::find
Thyristor rms current.
:::step DC current
$I_d = 50000/420 = 119.05$ A
:::step Conducts one-third of the time
$I_{rms} = I_d/\sqrt3$
:::step Divide
$119.05/1.732 = 68.7$ A
:::answer
68.7 A (the average would be $119.05/3 = 39.7$ A).
```

## Free-wheeling diode

```remember
- A diode across the load (anti-parallel to the load, cathode to +) carries the inductive load current when the supply voltage goes negative. It **prevents negative output voltage**, improves the **input power factor**, and relieves the thyristors.
- With a free-wheeling diode, a full converter behaves like a semi-converter: $V_{dc} = \dfrac{V_m}{\pi}(1+\cos\alpha)$.
- In a 1-ph semi converter with both SCRs on a common bus, the two diodes do the free-wheeling.
```

## Overlap (commutation) due to source inductance

With source inductance $L_s$, the current cannot transfer instantly from one thyristor to the next. During the **overlap angle** $\mu$ both conduct, and the output follows the **average of the two phases** involved (in a 3-ph full converter: the output during overlap = average of the two incoming and outgoing phase voltages).

```formula
$$\text{1-ph full:}\ \ V_{dc} = \frac{2V_m}{\pi}\cos\alpha - \frac{2\omega L_s}{\pi}I_d = \frac{V_m}{\pi}[\cos\alpha + \cos(\alpha+\mu)]$$

$$\text{3-ph full:}\ \ V_{dc} = \frac{3V_{mL}}{\pi}\cos\alpha - \frac{3\omega L_s}{\pi}I_d$$
```

```remember
- Overlap lowers the DC output; it acts like a **resistance** $\dfrac{p\,\omega L_s}{2\pi}$ that dissipates no power.
- During overlap in a 1-ph bridge the output is **zero** (short across the source).
- Input current is no longer a sharp square wave; its fundamental lags by about $\alpha + \mu/2$, so the displacement factor $\approx \cos(\alpha + \mu/2)$.
```

## Ripple

```remember
- A $p$-pulse converter on 50 Hz has its lowest output ripple at $p\times50$ Hz. 3-ph half-wave on 400 Hz → **1200 Hz** ripple.
- Peak-to-peak ripple of a 6-pulse bridge: each output piece is a 60° slice of a line voltage $V_{mL}\sin\theta$, running from $\theta = 60^\circ + \alpha$ to $120^\circ + \alpha$. At $\alpha = 30^\circ$ the slice is 90° to 150°: max $= V_{mL}\sin90^\circ = V_{mL}$, min $= V_{mL}\sin150^\circ = 0.5V_{mL}$, so ripple $= 0.5V_{mL}$.
```

## Dual converter

```definition
Two full converters connected back-to-back across the same load give **four-quadrant** operation (both polarities of voltage and current). Firing: $\alpha_1 + \alpha_2 = 180^\circ$, so their average voltages are equal and opposite.
```

```remember
- Average voltages match, but **instantaneous** voltages do not, so a **circulating current** flows between the converters. It is limited by a **reactor** placed between them.
- Circulating-current-free mode: only one converter is fired at a time (no reactor, but a dead time when changing over).
```

```watchout
- R-load half-wave uses $(1+\cos\alpha)/2\pi$; do not use $\cos\alpha$.
- Inverter operation needs a **DC source** on the load side, and a **full** converter.
```
