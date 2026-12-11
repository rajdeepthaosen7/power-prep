## Frequency is the grid's speedometer

Every generator in the grid spins in step, and their common speed is the frequency. When load rises and nobody adds fuel, the extra energy comes out of the spinning rotors, they slow down, and the frequency falls. So the frequency is a live measure of the balance between generation and load: falling means "short of power", rising means "too much". Load frequency control is the system that watches the frequency and adjusts the steam or water to every turbine to keep it at 50 Hz.

## Frequency and load balance

When load rises, generators slow down (their kinetic energy supplies the difference), and the frequency falls. **Load frequency control (LFC)** adjusts **turbine input** (steam/water) to match load and hold frequency.

```remember
Two control loops act almost independently:
- **P–f loop:** governor → turbine input → real power and frequency.
- **Q–V loop:** automatic voltage regulator (AVR) → excitation → reactive power and voltage.
```

## Speed governor and droop

```definition
**Speed regulation (droop) R:** the fall in frequency per unit rise in output:
$$R = \frac{\Delta f}{\Delta P}\ \ (\text{Hz/MW or pu})$$
A 4 % droop means the frequency falls 4 % (2 Hz on 50 Hz) when the unit goes from no load to full load.
Without droop (isochronous), parallel units could not share load stably.
```

```example Droop line
:::given
Generator at 100 MW, 50 Hz. Load rises; output +10 MW and frequency falls to 49.75 Hz. Later the frequency is 49.25 Hz.
:::find
Output then.
:::step Droop slope: 10 MW per 0.25 Hz
$40$ MW per Hz
:::step Total fall from 50 Hz
$0.75$ Hz
:::step Extra output $= 0.75\times40$
$30$ MW
:::answer
**130 MW.**
```

![Governor droop characteristic](fig:c-ps11-droop)

## Several units in one area

```formula
Units in parallel share a load change in inverse proportion to their droops:
$$\Delta f = -\frac{\Delta P_L}{\frac{1}{R_1} + \frac{1}{R_2} + \cdots + D}$$
$D$ = load damping (pu MW per pu Hz; load falls with frequency). $\beta = \sum\frac1R + D$ is the **area frequency response characteristic**.
Each unit's share: $\Delta P_i = -\Delta f/R_i$.
```

```example Two units
:::given
$R_1 = 0.1$ pu, $R_2 = 0.08$ pu, load change 0.09 pu, $D = 0$.
:::find
Frequency change and sharing.
:::step $\frac1{R_1} + \frac1{R_2} = 10 + 12.5$
$22.5$
:::step $\Delta f = -0.09/22.5$
$-0.004$ pu (−0.2 Hz)
:::step Shares $0.004\times10$ and $0.004\times12.5$
$0.04$ and $0.05$ pu
:::answer
**Δf = −0.004 pu; unit 1 takes 0.04 pu, unit 2 takes 0.05 pu.**
```

![Frequency after a load increase, with and without secondary control](fig:c-ps11-response)

## Primary and secondary control

```remember
- **Primary control** (governor droop): acts in seconds; arrests the fall but leaves a **steady-state frequency error**.
- **Secondary control (supplementary / automatic generation control, AGC):** an **integral** controller resets the governor set points to bring frequency back to 50 Hz (zero steady-state error).
- **Two-area systems:** each area controls its **area control error** $ACE = \Delta P_{tie} + B\Delta f$, so each area absorbs its own load change and tie-line flow returns to schedule.
```

## How the exam asks it

```remember
- Droop $R = \Delta f/\Delta P$; units share a load change in proportion to $1/R$.
- $\Delta f = -\Delta P_L / (\sum 1/R + D)$.
- Primary (governor) control leaves a **steady-state frequency error**; secondary (integral, AGC) control removes it.
- Two areas: each controls its ACE $= \Delta P_{tie} + B\Delta f$.
- P–f loop (governor) and Q–V loop (AVR) are nearly independent.
```

**Typical GATE-style question:** *"Two generators with droops of 4 % and 5 % (same base) share a load increase in the ratio…"* $1/0.04 : 1/0.05 =$ **5 : 4**.
