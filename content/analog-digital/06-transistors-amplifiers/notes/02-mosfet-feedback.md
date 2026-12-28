A MOSFET is controlled by voltage, not current: the gate is insulated, so it draws almost nothing. That makes it the switch inside every chip and power supply. The second half of the note is negative feedback, the trick of feeding part of the output back to the input to make an amplifier steady and predictable at the cost of some gain.

## MOSFET

```definition
**Enhancement NMOS:** no channel at $V_{GS} = 0$; a channel forms when $V_{GS} > V_{TH}$. The gate is insulated (oxide), so the **gate current is zero**.
```

```formula
| Region | Condition | Drain current |
|---|---|---|
| Cut-off | $V_{GS} < V_{TH}$ | $0$ |
| Triode (linear) | $V_{GS} > V_{TH}$, $V_{DS} < V_{GS} - V_{TH}$ | $k\left[(V_{GS} - V_{TH})V_{DS} - \frac12V_{DS}^2\right]$ |
| **Saturation** (amplifier) | $V_{GS} > V_{TH}$, $V_{DS} \ge V_{GS} - V_{TH}$ | $\frac12k(V_{GS} - V_{TH})^2$ |
Transconductance: $g_m = k(V_{GS} - V_{TH}) = \sqrt{2kI_D}$.
```

## MOSFET amplifiers

| Configuration | Input / output | Voltage gain | Notes |
|---|---|---|---|
| **Common source** | gate / drain | $-g_mR_D$ (**inverting**) | main gain stage |
| **Common gate** | source / drain | $+g_mR_D$ (**non-inverting**) | low input impedance |
| **Common drain** (source follower) | gate / source | ≈ 1 | buffer; current gain **infinite** (ideal, no gate current) |

```example Common-source gain
:::given
$R_D = 4.7$ kΩ, $g_m = 520$ µA/V.
:::find
Voltage gain.
:::idea The gate voltage makes a current, the current a voltage on R_D. More current pulls the output down.
:::step $A_v = -g_mR_D = -520\times10^{-6}\times4700$
$-2.44$
:::answer
**−2.44.**
:::remember **A = −g_mR_D.**
```

## Negative feedback

```formula
$$A_f = \frac{A}{1 + A\beta}$$
$A\beta$ = **loop gain**. If $A\beta \gg 1$: $A_f \approx 1/\beta$ (set by the passive feedback network).
```

```remember
**Benefits:** stable gain, wider bandwidth (gain × bandwidth constant), less distortion and noise, controlled impedances. **Cost:** lower gain.
**Effect on impedances** (factor $1 + A\beta$):
| Feedback type (sampling–mixing) | $Z_{in}$ | $Z_{out}$ | Ideal amplifier |
|---|---|---|---|
| Voltage–series (series–shunt) | ↑ | ↓ | voltage amplifier |
| Current–series (series–series) | ↑ | ↑ | transconductance |
| Voltage–shunt (shunt–shunt) | ↓ | ↓ | transresistance |
| Current–shunt (shunt–series) | ↓ | ↑ | **current amplifier** |
Rule: **series** connection raises impedance; **shunt** lowers it.
```

```example Current amplifier with feedback
:::given
CCCS: $Z_{in} = 10$ Ω, $Z_{out} = 100$ kΩ; negative feedback with loop gain 9.
:::find
Closed-loop output impedance.
:::idea Feedback that looks at the output **current** makes it stiffer: a higher output impedance.
:::step Current sampling (series at output) multiplies $Z_{out}$ by $1 + 9$
$100\text{ k}\times10$
:::answer
**1000 kΩ** (and $Z_{in}$ falls to 1 Ω).
:::remember **Series × (1 + Aβ), shunt ÷ (1 + Aβ).**
```

## How the exam asks it

```remember
- MOSFET in saturation: $I_D = k(V_{GS} - V_T)^2$; transconductance $g_m = 2k(V_{GS} - V_T)$.
- Enhancement type: no channel until $V_{GS} > V_T$.
- Negative feedback: gain falls to $A/(1+A\beta)$; bandwidth rises by $(1+A\beta)$; distortion and noise fall.
- Voltage-series feedback raises input resistance and lowers output resistance.
```

**Typical GATE-style question:** An amplifier with open-loop gain 1000 has negative feedback with β = 0.01. The closed-loop gain is about (A) 1000 (B) 100 (C) 91 (D) 10. Answer: (C), because 1000 / (1 + 10) ≈ 91.
