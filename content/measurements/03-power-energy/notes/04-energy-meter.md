## Power vs energy

A wattmeter shows **power** at this moment (watts). The electricity bill is for **energy**: power × time. The unit used is the **kilowatt-hour (kWh)**, also called one "unit":

```formula
$$\text{Energy (kWh)} = P\text{ (kW)}\times t\text{ (h)}, \qquad 1\ \text{kWh} = 1000\ \text{W}\times3600\ \text{s} = 3.6\times10^6\ \text{J}$$
```

An **energy meter** is an **integrating** instrument: it adds up power over time. The classic one is the **single-phase induction-type energy meter**.

## Construction

```definition
- **Shunt magnet** (pressure coil): many turns of fine wire, connected **across** the supply. Its flux $\phi_p$ is proportional to $V$ and lags $V$ by almost 90° (the coil is highly inductive).
- **Series magnet** (current coil): a few turns of thick wire, in **series** with the load. Its flux $\phi_c$ is proportional to $I$ and in phase with $I$.
- **Aluminium disc**: mounted on a spindle between the two magnets. It is non-magnetic but conducting.
- **Brake magnet**: a permanent magnet near the edge of the disc.
- **Register** (counting mechanism): gears from the spindle that count revolutions and show kWh.
```

## How it works

1. The two alternating fluxes $\phi_p$ and $\phi_c$ cut the disc and induce **eddy currents** in it.
2. Each flux reacts with the eddy currents of the other, producing a **driving torque**. Because the two fluxes are displaced in phase (by $90^\circ - \phi$) and in space, the torque is
$$T_d \propto \phi_p\phi_c\sin(90^\circ - \phi) \propto VI\cos\phi = P$$
So the driving torque is proportional to **power**. This needs the shunt flux to lag $V$ by **exactly 90°** (adjusted by the "lag adjustment").
3. As the disc turns through the field of the **brake magnet**, eddy currents are induced that oppose the motion. This **braking torque is proportional to the speed** $N$.
4. The disc settles at the speed where the two torques balance:
$$N \propto P$$
5. So the number of revolutions in a time $t$ is $\int N\,dt \propto \int P\,dt$ = **energy**. The register counts revolutions.

```formula
$$\text{Meter constant } K = \frac{\text{revolutions}}{\text{energy in kWh}}\ \ (\text{rev/kWh}), \qquad \text{revolutions} = K\times P(\text{kW})\times t(\text{h})$$
```

## Meter constant problems

The recipe is always the same: **convert to kW and hours**, then use rev = $K \times$ kWh.

```example Meter constant
:::given
10 revolutions in 100 s with a 450 W load.
:::find
$K$ (rev/kWh).
:::step kW
$0.45$
:::step Hours: $100/3600$
$0.02778$ h
:::step Energy: $0.45\times0.02778$
$0.0125$ kWh
:::step $K = 10/0.0125$
$800$
:::answer
800 rev/kWh. Without a calculator: in 1 hour (36 × 100 s) it would make 360 rev for 0.45 kWh; $360/0.45 = 800$ ✓.
```

```example Load power from disc speed
:::given
$K = 1200$ rev/kWh; 5 revolutions in 75 s.
:::find
Load power.
:::step Energy for 5 revs: $5/1200$
$0.004167$ kWh
:::step Hours: $75/3600$
$0.02083$ h
:::step Power = energy ÷ time
$0.004167/0.02083 = 0.2$ kW
:::answer
200 W. Without a calculator: revs per hour $= 5\times3600/75 = 240$; $240/1200 = 0.2$ kW ✓.
```

```example Meter constant from current and time
:::given
230 V, 20 A, unity pf; 2300 revolutions in 2 hours.
:::find
$K$.
:::step Power: $230\times20$
$4600$ W $= 4.6$ kW
:::step Energy in 2 h
$4.6\times2 = 9.2$ kWh
:::step $K = 2300/9.2$
$250$
:::answer
250 rev/kWh.
```

## Errors and adjustments

```formula
| Problem / adjustment | What it is | Cure / how |
|---|---|---|
| **Creeping** | the disc keeps turning slowly with **no load** (only the pressure coil energised), due to over-compensated friction, overvoltage or vibration | two small **holes** drilled on opposite sides of the disc (the disc stops when a hole comes under the shunt magnet), or a small iron piece on the spindle |
| **Lag (pf) adjustment** | the shunt flux must lag $V$ by exactly 90° | **shading band / copper loop** on the shunt magnet |
| **Light-load (friction) adjustment** | friction makes the meter slow at light loads | a small extra driving torque (shading vane) |
| **Full-load (speed) adjustment** | sets the correct speed at full load | move the **brake magnet** (in/out from the disc centre) |
```

```remember
- **Creeping** happens only in **energy meters**; indicating instruments (ammeters, voltmeters, wattmeters) have control springs, so they cannot keep turning.
- Energy meters are tested at many loads using **phantom loading** (as for wattmeters).
- Today, most consumer meters are **electronic (static)** meters, but the induction meter is still asked in exams.
```

## How the exam asks it

```remember
- Energy meter = integrating instrument; driving torque ∝ $P$, braking torque ∝ $N$ → $N \propto P$ → revolutions ∝ energy.
- $K$ = rev/kWh; rev $= K\times\text{kW}\times\text{h}$.
- Creeping: no-load rotation; holes in the disc.
- Brake magnet → speed (full-load) adjustment; shading band → lag adjustment.
```

```watchout
- Convert seconds to hours before using kWh.
- Watts to kW: divide by 1000.
```

**Typical GATE-style question:** An energy meter constant is 600 rev/kWh. With a 1 kW load for 1 hour the disc makes (A) 60 (B) 600 (C) 6000 (D) 10 revolutions. Answer: (B)
