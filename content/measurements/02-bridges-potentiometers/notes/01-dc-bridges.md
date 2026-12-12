## Null methods

A **bridge** compares an unknown with known standards. We adjust the standards until a sensitive detector (galvanometer) reads **zero**: the bridge is **balanced**. This is a **null method**.

```remember
Null methods are more accurate than deflection methods because the result depends only on the standards (which can be very accurate), not on the calibration of the detector — it only has to show zero.
```

## The Wheatstone bridge

Four arms P, Q, R, S in a diamond; a battery across one diagonal, a galvanometer across the other. Arms P, Q meet at one galvanometer terminal; R, S at the other.

At balance no current flows in the galvanometer, so the two junctions are at the same potential:

```formula
$$\frac PQ = \frac RS \qquad\Rightarrow\qquad R = S\frac PQ \ \ (\text{unknown } R)$$
P and Q are the **ratio arms**, S the **standard (variable) arm**.
```

```example Unknown resistance
:::given
$P = 100\ \Omega$, $Q = 1000\ \Omega$; balance with $S = 4250\ \Omega$.
:::find
Unknown R.
:::step $P/Q$
$0.1$
:::step $R = 4250\times0.1$
$425\ \Omega$
:::answer
425 Ω.
```

![Wheatstone bridge: at balance no current flows in the galvanometer, so P/Q = R/S](fig:me2-wheatstone)

## Bridge sensitivity

When the unknown is a little off balance, a small voltage appears across the detector. For an **equal-arm** bridge (all arms $R$, supply $E$) with one arm changed by $\Delta R$:

```formula
$$\Delta V \approx \frac E4\cdot\frac{\Delta R}{R}, \qquad \text{bridge sensitivity} = \frac{\Delta V}{\Delta R} = \frac{E}{4R}$$
```

```example Sensitivity
:::given
All four arms 1 kΩ, supply 100 V; one arm becomes 1010 Ω.
:::find
Output and sensitivity.
:::step $\Delta R/R = 10/1000$
$0.01$
:::step $\Delta V = \dfrac{100}{4}\times0.01$
$0.25$ V
:::step Per ohm: $0.25/10$
$25$ mV/Ω
:::answer
About 0.25 V; sensitivity 25 mV/Ω.
```

```remember
- Sensitivity is highest when all four arms are about equal.
- Wheatstone bridge suits **medium resistances** (1 Ω to about 100 kΩ).
```

## Low and high resistances

```formula
| Range | Method | Why |
|---|---|---|
| Low (below 1 Ω) | **Kelvin double bridge**, potentiometer method, ammeter–voltmeter | lead and contact resistances would swamp the result; the Kelvin bridge's second set of ratio arms cancels them (four-terminal resistors) |
| Medium (1 Ω – 100 kΩ) | **Wheatstone bridge**, substitution, ohmmeter | |
| High (above 100 kΩ) | **Megger**, loss-of-charge method, direct deflection, **guard ring** | surface leakage would add a parallel path; a guard wire diverts it |
```

```remember
- **Kelvin double bridge**: low resistances (cables, ammeter shunts, contacts).
- **Megger**: insulation resistance, a **deflection** instrument (not a null method), with its own hand- or motor-driven generator.
- The **potentiometer** method is used for **precision** measurement of resistance (compare voltages across R and a standard in series).
```

## How the exam asks it

```remember
- Balance: $P/Q = R/S$.
- Equal-arm sensitivity $E/4R$ per ohm.
- Low R → Kelvin double bridge; medium → Wheatstone; high → Megger / loss of charge.
```

```watchout
- Megger is not a null method.
- Kelvin **double** bridge = low resistance; Kelvin is not an inductance bridge.
```

**Typical GATE-style question:** Kelvin's double bridge is used to measure (A) high resistance (B) medium resistance (C) low resistance below 1 Ω (D) inductance. Answer: (C)
