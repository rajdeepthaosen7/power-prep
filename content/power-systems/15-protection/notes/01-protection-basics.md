## Why we need protection

Faults (short circuits, earth faults, overloads) will happen on any power system. A fault current can be 10–20 times the normal current. If it is not removed quickly, it melts conductors, burns insulation, damages machines and can make generators lose synchronism.

The **protection system** has one job: **find the faulty part and disconnect only that part, quickly**, so the rest of the system keeps running.

```definition
**Protection system:** three parts working together.
- **Instrument transformers** (CT and PT): bring the large line current and voltage down to small, safe values (5 A or 1 A, 110 V).
- **Relay:** the "brain". It compares the measured values with its setting and decides whether there is a fault. If yes, it closes its contacts and energises the trip coil.
- **Circuit breaker:** the "muscle". It opens the main circuit and breaks the fault current.
```

A relay never breaks the fault current itself. It only sends the trip signal.

## Qualities of a good protection system

```remember
- **Selectivity (discrimination):** trip only the faulty section.
- **Speed:** clear the fault fast (a few cycles) to limit damage and keep stability.
- **Sensitivity:** detect even small fault currents.
- **Reliability:** operate every time it should.
- **Stability:** must **not** operate for faults outside its zone or for normal load and through-faults.
- **Simplicity and economy.**
```

## Protective zones

The power system is divided into **zones**: generator zone, transformer zone, bus zone, line zone, motor zone. Each zone has its own protection.

```definition
**Protective zone:** the part of the system that one protection scheme looks after. Its boundary is set by the **location of the current transformers (CTs)** that feed the relay.
```

Neighbouring zones are made to **overlap**, usually around a circuit breaker. If they did not overlap, a fault in the small gap between two zones would not be seen by anyone.

```watchout
A fault in the overlap region trips the breakers of **both** zones. This is accepted because the overlap is very small.
```

![Overlapping protective zones](fig:c-ps15-zones)

## Primary and back-up protection

- **Primary protection:** the first line of defence. It should clear the fault in its zone.
- **Back-up protection:** a second scheme that operates (after a time delay) if the primary protection or its breaker fails. Usually the relay of the next section upstream acts as back-up.

## Basic relay ideas

**Pick-up value:** the smallest value of the actuating quantity (current) at which the relay just operates.

**Plug setting multiplier (PSM):**

```formula
$$\text{PSM} = \frac{\text{fault current in relay coil}}{\text{relay current setting}} = \frac{I_f/\text{CT ratio}}{\text{rated relay current}\times\text{plug setting}}$$
**Time setting multiplier (TSM):** scales the time from the relay curve: actual time = TSM × time read at that PSM.
```

```example PSM of an overcurrent relay
:::given
Relay rated 5 A, plug setting 125 %, CT ratio 400/5, fault current 4000 A.
:::find
PSM.
:::step Relay current setting
$5\times1.25 = 6.25$ A
:::step Fault current in the relay coil
$4000\times\dfrac{5}{400} = 50$ A
:::step PSM
$\dfrac{50}{6.25} = 8$
:::answer
**PSM = 8.** Read the time at PSM 8 from the relay curve and multiply by the TSM.
```

## Types of relays by operating principle

**1. Electromagnetic attraction relays** (attracted armature, plunger, balanced beam). Instant operation. Work on AC and DC.

**2. Induction relays** (induction disc, induction cup). Work on AC only. Two fluxes, displaced in time and space, induce eddy currents in a disc and make it turn.

```formula
Torque of an induction relay:
$$T \propto \phi_1\phi_2\sin\alpha$$
where $\alpha$ is the phase angle between the two fluxes.
- **Shaded-pole** relay: both fluxes come from the same coil current → $T \propto I^2$.
- **Watt-hour (two-coil)** type: one flux from current, one from voltage → $T \propto VI\cos(\ldots)$.
```

**3. Static (solid-state) and numerical relays:** electronic circuits or microprocessors. Fast, low burden, many functions in one box.

## Overcurrent relays: time characteristics

- **Instantaneous:** operates with no intentional delay once the current exceeds the setting.
- **Definite time:** operates after a fixed time, whatever the current (above pick-up).
- **Inverse time:** the larger the current, the faster it operates.
- **IDMT (Inverse Definite Minimum Time):** inverse at moderate currents, but the time never falls below a **definite minimum** at very large currents.

```remember
In an electromagnetic IDMT relay, the **minimum time** feature comes from **saturation** of the magnetic circuit: once the core saturates, the operating torque stops rising, so the disc speed (and time) levels off.
```

Other forms: very inverse and extremely inverse (for feeders where the fault current depends strongly on distance).

![Inverse-time overcurrent relay characteristics](fig:c-ps15-idmt)

## Directional relay

An ordinary overcurrent relay operates for current in either direction. In ring mains and parallel feeders this causes wrong tripping. A **directional relay** operates only when power (current) flows in a **chosen direction**. It compares the phase of the current with a reference voltage.

```remember
- Fault current is inductive: it **lags** the voltage when measured in the direction from the relay **towards** the fault.
- For a fault **behind** the relay, the measured current reverses (shifts by 180°), so now the voltage **lags** the current. This is how the relay tells "forward" from "reverse".
- **Earth fault relays** are generally non-directional unless a direction is needed.
```

## Relay coordination (grading)

On a radial feeder with relays at several points, the relay nearest the fault must trip first. Upstream relays are set with a time margin (grading margin, about 0.3–0.5 s) so they act only as back-up.

## How the exam asks it

```remember
- Qualities: **selectivity, speed, sensitivity, reliability, stability** (no trip for outside faults).
- Zones overlap at breakers; back-up clears the fault if the main protection fails.
- PSM = fault current ÷ (CT ratio × plug setting); operating time = (time from curve at that PSM) × TMS.
- IDMT standard: $t = 0.14\,TMS/(PSM^{0.02} - 1)$.
- Directional relay needs both current and **voltage** (to know which way the power flows).
```

**Typical GATE-style question:** *"A relay set at 125 % on a 400/5 CT sees a fault current of 4000 A. The PSM is…"* $4000 / (80 \times 6.25) =$ **8**.
