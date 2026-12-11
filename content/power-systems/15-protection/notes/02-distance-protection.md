## The idea of distance protection

On a long line, the fault current changes a lot with source strength, so a plain overcurrent relay cannot judge where the fault is. A **distance relay** measures the **impedance** from the relay to the fault:

```formula
$$Z_{seen} = \frac{V_{relay}}{I_{relay}}$$
For a solid fault at a distance $x$ along a line of impedance $z$ per km: $Z_{seen} = zx$. So the relay really measures **distance to the fault**.
```

The relay operates when the measured impedance is **less** than its setting:

```definition
**Distance relay operates when** $\dfrac{V}{I} < Z_{set}$. The setting is called the **reach** of the relay.
```

Because $Z = V/I$ does not depend much on source strength, the reach stays fixed.

```example Threshold current of a distance relay
:::given
A lossless line of reactance 0.2 pu, relay at the generator bus set to cover 80 % of the line, generator voltage 1 pu, no source at the far end.
:::find
The smallest fault current (solid 3-phase fault) for which the relay operates.
:::step Reach of the relay
$0.8\times0.2 = 0.16$ pu
:::step Fault exactly at the reach point: current
$I = \dfrac{V}{X_{reach}} = \dfrac{1}{0.16} = 6.25$ pu
:::answer
**6.25 pu.** A fault inside the reach gives more current and the relay operates; a fault beyond gives less.
```

## The R–X diagram

Every distance relay is drawn as a region on the **R–X plane** (resistance on the x-axis, reactance on the y-axis). If the measured impedance falls **inside** the region, the relay operates.

**1. Impedance relay (plain):** a circle centred at the origin. It operates for any $|Z| < Z_{set}$ in **any** direction, so it is **non-directional** and needs a separate directional unit.

**2. Reactance relay:** a horizontal straight line $X = X_{set}$. It measures only reactance, so **fault (arc) resistance does not affect its reach**. It is non-directional, so it needs a mho starter.

**3. Mho (admittance) relay:** a circle that **passes through the origin**, with its diameter along the line angle. It lies only in the first quadrant direction, so it is **inherently directional**.

```remember
| Relay | Shape on R–X | Directional? | Best for |
|---|---|---|---|
| Impedance | circle centred at origin | no | medium lines |
| Reactance | horizontal line | no | **short lines**, **earth faults** (unaffected by arc resistance) |
| Mho | circle through origin | **yes** | **long lines** (least affected by power swings) |
```

```watchout
- Arc or tower-footing resistance adds $R$ to the measured impedance. An impedance or mho relay may then see the fault as "farther" and **under-reach**. A reactance relay is not affected.
- During a **power swing**, the measured impedance moves across the R–X plane. The mho relay occupies the smallest area, so it is least likely to trip wrongly on swings.
```

## Zones of a distance relay (step distance protection)

A distance relay is never set to 100 % of the line, because the CT/PT errors and line data errors might make it over-reach into the next line. So three zones are used:

```remember
- **Zone 1:** about **80–90 %** of the protected line. **Instantaneous** trip.
- **Zone 2:** 100 % of the protected line + about **20–50 %** of the next line. Time delay about 0.3–0.5 s. Covers the end of its own line and backs up the next line.
- **Zone 3:** 100 % of own line + 100 % of next line + part of the third line. Longer delay (about 1 s). Full back-up.
```

Zone 1 at the two ends overlap in the middle of the line, so the middle of every line gets instant tripping from both ends. The ends (last 10–20 %) are cleared by zone 2 of the far relay, unless a **carrier (pilot) scheme** is used to speed it up.

![Zones of a mho distance relay on the R–X diagram](fig:c-ps15-mho)

## Pilot (carrier) protection

For instant tripping over 100 % of the line, the two ends talk to each other via power line carrier, microwave or fibre. Example: **carrier current protection** (directional comparison). It is used on important EHV lines.

## Summary

```remember
- Distance relay measures $Z = V/I$; it is the main protection for transmission lines.
- **Mho** = inherently directional, long lines.
- **Reactance** = earth faults, short lines.
- **Zone 1 ≈ 80 %, instantaneous.**
```

## How the exam asks it

```remember
- Distance relay measures $Z = V/I$ up to the fault; independent of source strength.
- Zone 1 ≈ 80 to 90 % of the line, instant; zone 2 ≈ 120 %, delayed; zone 3 back-up.
- **Mho**: directional by itself, least affected by power swings; used on long lines.
- **Reactance** relay: not affected by arc resistance; used on short lines.
- Impedance relay: non-directional circle at the origin.
```

**Typical GATE-style question:** *"For long transmission lines, the distance relay most suitable is…"* **Mho relay.**
