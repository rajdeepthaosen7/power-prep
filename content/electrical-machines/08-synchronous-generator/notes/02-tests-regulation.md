## Voltage regulation

```definition
$$\text{Regulation} = \frac{E - V}{V}\times100\%$$
$E$ = no-load voltage (same field current and speed), $V$ = rated full-load terminal voltage.
```

```remember
- Lagging pf: $E > V$ always → **positive** regulation (large).
- Unity pf: small positive.
- Leading pf: can be **negative** ($V > E$) only when the current leads enough; for slightly leading loads E is still above V.
```

## Open-circuit and short-circuit tests

- **Open-circuit (OC) test:** run at rated speed, no load; record $E$ against field current $I_f$. The curve (OCC) bends because of **saturation**.
- **Short-circuit (SC) test:** terminals shorted through ammeters, run at rated speed; record $I_{sc}$ against $I_f$. A **straight line** (the core is unsaturated because armature reaction is demagnetizing).

```formula
Synchronous impedance (per phase), at the **same field current**:
$$Z_s = \frac{E_{oc,ph}}{I_{sc}}$$
$X_s = \sqrt{Z_s^2 - R_a^2}$.
```

```example Internal drop
:::given
Field current 20 A gives 400 A on short circuit and 2000 V on open circuit.
:::find
Internal voltage drop at 200 A load current.
:::step $Z_s = 2000/400$
$5$ Ω
:::step Drop $= 200\times5$
$1000$ V
:::answer
**1000 V.**
```

```example Scaling the SC current
:::given
Star, 400 V machine. OC: 400 V (line) at $I_f = 2.3$ A. SC: 10 A at $I_f = 1.5$ A.
:::find
$Z_s$ per phase at rated voltage.
:::step SC line is straight: at 2.3 A, $I_{sc} = 10\times2.3/1.5$
$15.33$ A
:::step Phase voltage $= 400/\sqrt3$
$230.9$ V
:::step $Z_s = 230.9/15.33$
$15.06$ Ω
:::answer
**$Z_s = 15.06$ Ω per phase.**
```

```formula
**Short-circuit ratio:**
$$SCR = \frac{I_f\ \text{for rated voltage on OC}}{I_f\ \text{for rated current on SC}} \approx \frac{1}{X_{s,pu}}$$
High SCR → small $X_s$ → better regulation and stability, but larger, costlier machine.
```

## Methods of finding regulation

| Method | Assumption | Result |
|---|---|---|
| **EMF (synchronous impedance)** | unsaturated $Z_s$ | **pessimistic** (too high) |
| **MMF (ampere-turn)** | treats leakage as armature reaction | **optimistic** (too low) |
| **ZPF (Potier triangle)** | separates leakage ($X_l$) and armature reaction | most accurate |
| **ASA** | modified MMF with saturation | accurate |

## Salient-pole machines: two-reaction theory

The air gap is not uniform, so the armature mmf is split into a **d-axis** (along the poles) part and a **q-axis** (between the poles) part, with reactances $X_d > X_q$.

```formula
**Slip test** gives them: $X_d = \dfrac{V_{max}}{I_{min}}$, $X_q = \dfrac{V_{min}}{I_{max}}$.
```
