## Why we need protection

Faults (short circuits, earth faults, overloads) will happen on any power system. Chapter 13 showed why a fault current is so large: the load impedance is bypassed, and only the small source and line impedances are left to limit the current. A fault current can be 10–20 times the normal current. Heat grows as $I^2t$, so 15 times the current means 225 times the heating: conductors melt and insulation burns in seconds. A fault left on also drags the voltage down, and chapter 12 showed that the longer it stays, the closer generators come to losing synchronism.

The **protection system** has one job: **find the faulty part and disconnect only that part, quickly**, so the rest of the system keeps running.

```definition
**Protection system:** three parts working together.
- **Instrument transformers** (CT and PT): bring the large line current and voltage down to small, safe values (5 A or 1 A, 110 V).
- **Relay:** the "brain". It compares the measured values with its setting and decides whether there is a fault. If yes, it closes its contacts and energises the trip coil.
- **Circuit breaker:** the "muscle". It opens the main circuit and breaks the fault current.
```

Think of a smoke alarm wired to a sprinkler valve. The alarm (relay) only senses and decides; the valve (breaker) does the heavy work. A relay never breaks the fault current itself. Its contacts are small and only close a low-power DC circuit, fed from the station battery so that it works even when the AC supply has collapsed because of the fault.

![The protection chain: CT, relay, trip coil and circuit breaker](fig:c-ps15-chain)

## Qualities of a good protection system

Each quality answers one way protection can let the system down:

```remember
- **Selectivity (discrimination):** trip only the faulty section. (Otherwise healthy customers lose supply.)
- **Speed:** clear the fault fast (a few cycles) to limit damage and keep stability. (Damage grows with $I^2t$.)
- **Sensitivity:** detect even small fault currents. (A high-resistance earth fault gives little current.)
- **Reliability:** operate every time it should.
- **Stability:** must **not** operate for faults outside its zone or for normal load and through-faults.
- **Simplicity and economy.**
```

Speed and selectivity pull against each other: to be sure which section is faulty, a relay may have to wait. Time grading (below) is the usual compromise.

## Protective zones

The power system is divided into **zones**: generator zone, transformer zone, bus zone, line zone, motor zone. Each zone has its own protection.

```definition
**Protective zone:** the part of the system that one protection scheme looks after. Its boundary is set by the **location of the current transformers (CTs)** that feed the relay.
```

Why the CTs? A relay knows only what its CTs tell it. A fault between two CTs changes the currents they measure in a way an outside fault cannot, so the CTs mark the edge of what the relay can "see".

Neighbouring zones are made to **overlap**, usually around a circuit breaker. To do this, the CTs of each zone are placed on the far side of the breaker, so each zone reaches a little into the next. If they did not overlap, a fault in the small gap between two zones would not be seen by anyone.

```watchout
A fault in the overlap region trips the breakers of **both** zones. This is accepted because the overlap is very small.
```

![Overlapping protective zones](fig:c-ps15-zones)

## Primary and back-up protection

- **Primary protection:** the first line of defence. It should clear the fault in its zone.
- **Back-up protection:** a second scheme that operates (after a time delay) if the primary protection or its breaker fails. Usually the relay of the next section upstream acts as back-up.

Why the delay? Back-up must give the primary protection a fair chance first. If it tripped at the same moment, it would disconnect a larger part of the system every time.

## Overcurrent relay settings

**Pick-up value:** the smallest value of the actuating quantity (current) at which the relay just operates.

The relay is told its pick-up by a **plug setting**, a percentage of its rated current (for a 5 A relay, 125 % means it picks up at 6.25 A). How hard a fault "pushes" the relay is measured as a multiple of that pick-up current:

```formula
$$\text{PSM} = \frac{\text{fault current in relay coil}}{\text{relay current setting}} = \frac{I_f/\text{CT ratio}}{\text{rated relay current}\times\text{plug setting}}$$
**Time setting multiplier (TSM or TMS):** scales the time from the relay curve: actual time = TSM × time read at that PSM.
```

Using PSM instead of amperes lets one printed curve serve every relay, whatever its CT and plug setting. The TSM then slides the whole curve up or down in time, like turning a timer knob.

```example PSM of an overcurrent relay
A relay rated $\given{5\ \text{A}}$ has a plug setting of $\given{125\ \%}$ on a CT of ratio $\given{400/5}$. The fault current is $\given{4000\ \text{A}}$. Find the PSM.
:::given relay 5 A, plug setting 125 %, CT 400/5, $I_f = 4000$ A
:::find PSM
:::idea How many times its own setting does the relay see?
:::step Relay current setting
$5\times1.25 = 6.25$ A
:::step Fault current in the relay coil
$4000\times\dfrac{5}{400} = 50$ A
:::step PSM
$\dfrac{50}{6.25} = 8$
:::answer $\ans{\text{PSM} = 8}$. Read the time at PSM 8 from the relay curve and multiply by the TSM.
:::more **How many times louder than its hearing threshold does the relay hear the fault?**

**Wrong turns**
- 50/5 = 10: plug setting forgotten.
- 4000/400 = 10: the same slip.
- 6.25/50.

**Primary view:** setting 125% of 400 = 500 A; 4000/500 = 8 ✓: quicker: no 5 A needed.

**What does 125% mean?** The relay starts to turn only above 500 A primary: overload of 25% allowed ✓.

**Why not set lower?** Rule: setting above the largest load, PSM at the smallest fault at least 1.5 ✓.

**CT saturation:** at 20 times rated current the CT gives less: PSM too small: relay slower: choose the ratio so that the fault stays below 20 × rated ✓.

**Earth fault element:** 20 to 80% setting: since no load current flows there ✓: finer.

**Two dials:** plug (current), time multiplier (time): next example.
:::remember **PSM = I_f × CT/(setting).**
```

The standard (normal inverse) IDMT curve is the formula form of that printed curve:

```formula
$$t = \frac{0.14\times\text{TMS}}{\text{PSM}^{0.02} - 1}\ \text{seconds}$$
```

The small power 0.02 makes the curve flatten at high PSM: $8^{0.02}$ is only 1.042, and $20^{0.02}$ is 1.062, so going from PSM 8 to 20 cuts the time only from 3.3 s to 2.3 s (at TMS 1).

```example Operating time from the IDMT formula
Continue the last example: PSM $\given{= 8}$ and TMS $\given{= 0.2}$. Find the operating time.
:::given PSM 8, TMS 0.2
:::find $t$
:::idea The more it is over the limit, the sooner it trips.
:::step $8^{0.02} = e^{0.02\ln8}$
$1.0425$
:::step Time at TMS 1: $0.14/(1.0425 - 1)$
$3.30$ s
:::step Multiply by TMS
$0.2\times3.30 = 0.66$ s
:::answer $\ans{t \approx 0.66\ \text{s}}$
:::more **The more it burns, the quicker one runs,** but nobody runs faster than his legs.

**Wrong turns**
- 0.02 taken as 2.
- 3.30: TMS forgotten.
- ln and log mixed: for the power it does not matter if done right ✓.

**From the curve:** at PSM 10, TMS 1: 3 s ✓: the number to remember for the standard inverse curve.

**Table (TMS 1)**

| PSM | t |
|---|---|
| 2 | 10.0 s |
| 5 | 4.3 |
| 8 | 3.3 |
| 10 | 3.0 |
| 20 | 2.3 |

✓: from 10 on nearly flat: "definite minimum time": hence IDMT.

**Backward:** wanted 0.5 s at PSM 8: TMS = 0.15 ✓ common twin.

**Very inverse:** 13.5/(PSM − 1); **extremely inverse:** 80/(PSM² − 1): goes well with fuses ✓.

**Old exam version:** time read from a printed table × TMS.
:::remember **t = TMS·0.14/(PSM^0.02 − 1).**
```

## Types of relays by operating principle

**1. Electromagnetic attraction relays** (attracted armature, plunger, balanced beam). A coil pulls an iron armature. The pull is proportional to (flux)², so it works the same whether the current is positive or negative: these relays work on AC and DC, and they operate instantly.

**2. Induction relays** (induction disc, induction cup). Work on AC only. Two alternating fluxes, displaced in time and space, induce eddy currents in an aluminium disc and make it turn.

**Why two fluxes, and why the $\sin\alpha$?** Each flux, say $\phi_1$, induces an eddy current $i_1$ in the disc, driven by an emf that is 90° behind $\phi_1$ (it is $-d\phi_1/dt$). A current pushed by one flux feels no net force from that same flux, but it does feel a force from the other flux. So there are two forces: $\phi_2$ acting on $i_1$, and $\phi_1$ acting on $i_2$. They push in opposite directions. If the two fluxes are in phase, the forces are equal and cancel, and the disc does not move. If $\phi_2$ lags $\phi_1$ by $\alpha$, the averages over a cycle come out unequal, and the difference is proportional to $\phi_1\phi_2\sin\alpha$. It is the same trick as a two-phase motor: two fields shifted in time and space make a field that "moves" across the disc and drags it along.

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
- **Inverse time:** the larger the current, the faster it operates. In an induction disc, torque grows like $I^2$, so the disc spins faster and reaches its trip contact sooner.
- **IDMT (Inverse Definite Minimum Time):** inverse at moderate currents, but the time never falls below a **definite minimum** at very large currents.

```remember
In an electromagnetic IDMT relay, the **minimum time** feature comes from **saturation** of the magnetic circuit: once the core saturates, the flux stops rising with current, so the operating torque, the disc speed and the time all level off.
```

Other forms: very inverse and extremely inverse (for feeders where the fault current depends strongly on distance). The steeper the curve, the more the time changes from one end of a feeder to the other, which helps grading.

![Inverse-time overcurrent relay characteristics](fig:c-ps15-idmt)

## Directional relay

An ordinary overcurrent relay operates for current in either direction. In ring mains and parallel feeders, fault current can reach a relay from behind, and the relay would trip a healthy line. A **directional relay** operates only when power (current) flows in a **chosen direction**.

**How it tells direction.** Current alone cannot say which way it flows: an AC current reverses every half cycle anyway. What it can do is compare the current with the **voltage**. A fault circuit is mostly reactance, so for a fault in front of the relay the current lags the voltage by about 60° to 80°. For a fault behind the relay, the current through the relay is reversed, so it is 180° away from that position. The relay is a two-coil induction unit whose torque goes as $VI\cos(\theta - \tau)$, where $\tau$ is its maximum-torque angle. Forward faults give positive torque; reverse faults give negative torque, which only presses the disc against its back stop.

![Directional relay: the same voltage, but a reversed current for a fault behind it](fig:c-ps15-direction)

```remember
- Fault current is inductive: it **lags** the voltage when measured in the direction from the relay **towards** the fault.
- For a fault **behind** the relay, the measured current reverses (shifts by 180°), so now the voltage **lags** the current. This is how the relay tells "forward" from "reverse".
- **Earth fault relays** are generally non-directional unless a direction is needed.
```

## Relay coordination (grading)

On a radial feeder, fault current from the source passes through **every** relay between the source and the fault. All of them see an overcurrent. Only the relay nearest the fault should trip, because opening its breaker disconnects the least. So each upstream relay is set to wait a little longer than the one below it.

The **grading margin** (about 0.3–0.5 s) must cover: the downstream breaker's opening time, the time the relay disc keeps moving after the current stops (overtravel), and errors in relay curves and CTs. If the margin were too small, the upstream relay could trip just before the downstream breaker finished its job.

![Time grading on a radial feeder](fig:c-ps15-grading)

```example Grading three relays
A radial feeder A–B–C–D has relays R1 at A, R2 at B and R3 at C. R3 is set to trip in $\given{0.2\ \text{s}}$ for a fault beyond C. Use a grading margin of $\given{0.4\ \text{s}}$. Find the settings of R2 and R1 for that fault, and say what happens if R3's breaker fails.
:::given R3 time 0.2 s, margin 0.4 s
:::find times of R2 and R1
:::idea The relay nearest the fault goes first; each one nearer the source waits a little longer.
:::step R2 waits one margin longer
$0.2 + 0.4 = 0.6$ s
:::step R1 waits one more margin
$0.6 + 0.4 = 1.0$ s
:::step If C's breaker fails
R2 trips at 0.6 s, losing only section B–C as well
:::answer $\ans{R2 = 0.6\ \text{s},\ R1 = 1.0\ \text{s}}$. Each relay is the back-up of the one below it.
:::more **A queue at the fire exit:** the one nearest the fire goes first; the others wait for a count of 0.4.

**Wrong turns**
- R1 quickest because the current is largest there ✓.
- Margin subtracted.
- 0.8 for R1.

**What is inside 0.4 s?** Breaker 0.1 s, overshoot of the disc 0.05 s, errors of relays and CTs 0.15 s, reserve 0.1 s ✓: with digital relays 0.25 to 0.3.

**The weak side:** near the source the largest currents last the longest ✓: remedies: inverse curves; instantaneous element for near faults; differential or distance protection.

**Ring or parallel lines:** directional relays needed ✓: grading goes round both ways.

**Five stages:** 1.8 s at the source: too long: limits the length of such chains.

**TMS from it:** R2 at its PSM 6 (3.8 s): 0.6/3.8 = 0.16 ✓ 2-mark form.
:::remember **Add 0.4 s per step toward the source.** Drawback: slowest where the current is largest.
```

The price of grading is speed: the relay nearest the source, where fault current is largest, is the slowest. Inverse relays soften this, because the larger current near the source makes them faster.

## How the exam asks it

```remember
- Qualities: **selectivity, speed, sensitivity, reliability, stability** (no trip for outside faults).
- Zones overlap at breakers; back-up clears the fault if the main protection fails.
- PSM = fault current ÷ (CT ratio × plug setting); operating time = (time from curve at that PSM) × TMS.
- IDMT standard: $t = 0.14\,TMS/(PSM^{0.02} - 1)$.
- Directional relay needs both current and **voltage** (to know which way the power flows).
```

**Typical GATE-style question:** *"A relay set at 125 % on a 400/5 CT sees a fault current of 4000 A. The PSM is…"* $4000 / (80 \times 6.25) =$ **8**.
