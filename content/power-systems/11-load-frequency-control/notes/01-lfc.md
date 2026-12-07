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

## Primary and secondary control

```remember
- **Primary control** (governor droop): acts in seconds; arrests the fall but leaves a **steady-state frequency error**.
- **Secondary control (supplementary / automatic generation control, AGC):** an **integral** controller resets the governor set points to bring frequency back to 50 Hz (zero steady-state error).
- **Two-area systems:** each area controls its **area control error** $ACE = \Delta P_{tie} + B\Delta f$, so each area absorbs its own load change and tie-line flow returns to schedule.
```
