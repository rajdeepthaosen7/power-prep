## The idea in one line

Instead of saying "the generator's reactance is 0.6 Ω", say "its reactance is 0.25 of its natural size". That is all per unit means: every quantity is written as a fraction of a chosen **base**. It sounds like extra work, but it removes the most annoying job in power systems, which is carrying impedances through transformers. And it makes numbers easy to judge at a glance: a transformer with 0.08 pu impedance is normal, one with 8 pu is a typing mistake.

## Why per unit?

A power system has many voltage levels (11 kV, 132 kV, 400 kV …). Working in ohms means referring every impedance through every transformer. In the **per-unit (pu) system**, every quantity is expressed as a fraction of a chosen **base**:

```definition
$$\text{Quantity in pu} = \frac{\text{actual value}}{\text{base value (same unit)}}$$
```

```remember
Advantages:
- Transformer impedances in pu are the **same on both sides**, so the ideal transformers disappear from the diagram.
- Machine impedances fall in a narrow range (easy to check data).
- $\sqrt3$ factors vanish from 3-phase calculations.
```

![Each transformer starts a new voltage zone; the MVA base is the same everywhere](fig:c-ps8-zones)

## Choosing bases

Choose two bases freely — usually the **3-phase MVA** ($S_B$) for the whole system and the **line-to-line kV** ($V_B$) in one zone. Voltage bases in the other zones follow the **transformer ratios**. The others are derived:

```formula
$$I_B = \frac{S_B}{\sqrt3V_B}, \qquad Z_B = \frac{V_B^2}{S_B}\ \ (\text{kV}^2/\text{MVA} = \Omega)$$
$$Z_{pu} = \frac{Z_\Omega}{Z_B} = Z_\Omega\frac{S_B}{V_B^2}$$
Per-unit voltage is the same whether line or phase values are used.
```

```example Base current and voltage
:::given
3-phase base 100 MVA, base current 437.38 A. A star load is at 0.9 pu voltage.
:::find
Line-to-line load voltage in kV.
:::step $V_B = \dfrac{S_B}{\sqrt3I_B} = \dfrac{100\times10^6}{\sqrt3\times437.38}$
$132$ kV
:::step $V = 0.9\times132$
$118.8$ kV
:::answer
**118.8 kV.**
```

## Change of base

Nameplate impedances are given on the **equipment's own rating**. To use them in a system study, convert to the common base:

```formula
$$Z_{pu,new} = Z_{pu,old}\times\frac{S_{B,new}}{S_{B,old}}\times\left(\frac{V_{B,old}}{V_{B,new}}\right)^2$$
```

```example New base
:::given
A generator has $X = 0.25$ pu on 50 MVA, 11 kV. System base: 100 MVA, 11 kV.
:::find
$X$ on the system base.
:::step MVA ratio $100/50$
$2$
:::step kV ratio squared $(11/11)^2$
$1$
:::step $X = 0.25\times2\times1$
$0.5$ pu
:::answer
**0.5 pu.**
```

```example Both bases halved
:::given
$Z = 0.30$ pu. Base kV and base MVA are both halved.
:::find
New pu value.
:::step $Z_{pu} \propto S_B/V_B^2$: factor $\dfrac{0.5}{0.5^2}$
$2$
:::step $0.30\times2$
$0.60$ pu
:::answer
**0.60 pu.**
```

```watchout
- Use the **voltage base of the zone** where the element is. A wrong voltage base is the most common error.
- If a transformer's rated voltages do not match the chosen bases (off-nominal), its pu impedance must be converted with the $(V_{old}/V_{new})^2$ factor.
- Per-unit impedance of a transformer referred to either side is the **same**.
```

## How the exam asks it

```remember
- $Z_B = V_B^2/S_B$ (kV²/MVA gives Ω); $I_B = S_B/(\sqrt3 V_B)$.
- Change of base: $Z_{new} = Z_{old}\,(S_{new}/S_{old})\,(V_{old}/V_{new})^2$.
- A transformer's pu impedance is the **same from either side**.
- One MVA base for the whole system; the kV base follows the transformer ratios zone by zone.
```

**Typical GATE-style question:** *"A generator has $X = 0.2$ pu on its own 50 MVA, 11 kV rating. On a 100 MVA, 11 kV base it is…"* $0.2 \times 100/50 =$ **0.4 pu**.
