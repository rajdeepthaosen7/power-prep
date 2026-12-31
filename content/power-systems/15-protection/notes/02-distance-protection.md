## The idea of distance protection

**Why overcurrent is not enough on a line.** The fault current at a relay is $I = E/(Z_s + zx)$, where $Z_s$ is the source impedance behind the relay and $zx$ is the line impedance up to the fault. $Z_s$ changes all day as generators and lines are switched in and out. So the same current can come from a far fault with a strong source or a near fault with a weak one, and an overcurrent relay cannot tell them apart.

```example Same current, different places
A line has impedance $\given{0.4\ \text{pu}}$, and $\given{E = 1\ \text{pu}}$. Compare (a) a strong source, $\given{Z_s = 0.1}$, with a fault at the far end, and (b) a weak source, $\given{Z_s = 0.4}$, with a fault one quarter of the way along.
:::given line 0.4 pu, $E = 1$; (a) $Z_s = 0.1$, fault at 100 %; (b) $Z_s = 0.4$, fault at 25 %
:::find the fault current in each case
:::idea Current alone cannot tell where the fault is; it depends on the source as well.
:::step (a) $1/(0.1 + 0.4)$
$2$ pu
:::step (b) $1/(0.4 + 0.1)$
$2$ pu
:::answer $\ans{\text{both } 2\ \text{pu}}$. An overcurrent relay sees the same current for faults 75 % of a line apart.
:::more **Two callers sound equally loud:** one stands near and whispers, the other shouts from afar.

**Wrong turns**
- "Far fault, smaller current: always."
- Z_s left out.

**What the distance relay sees:** (a) V = 1 − 2 · 0.1 = 0.8: 0.8/2 = 0.4 ✓ end of the line; (b) V = 1 − 2 · 0.4 = 0.2: 0.1 ✓ a quarter: clearly apart.

**So two measured values (V and I) beat one** ✓.

**When does the source change?** At night few generators run: Z_s doubles: an overcurrent relay set for the day becomes blind ✓.

**SIR** = Z_s/Z_line: (a) 0.25, (b) 1: above 4 voltage at the relay gets small: difficult ✓ expert word.

**Beyond the end of the line** a fault gives > 0.4: relay does not trip: natural selectivity ✓.

**Fault at the bus itself:** V = 0: memory voltage used.
:::remember **V/I shows the distance, I does not.**
```

A **distance relay** measures the **impedance** from the relay to the fault. At the relay, the voltage is the drop along the line up to the fault: $V = I\cdot zx$ (for a solid fault). Divide by $I$ and the source disappears:

```formula
$$Z_{seen} = \frac{V_{relay}}{I_{relay}}$$
For a solid fault at a distance $x$ along a line of impedance $z$ per km: $Z_{seen} = zx$. So the relay really measures **distance to the fault**.
```

In the example above, the relay would see 0.4 pu in case (a) and 0.1 pu in case (b): two clearly different answers.

The relay operates when the measured impedance is **less** than its setting:

```definition
**Distance relay operates when** $\dfrac{V}{I} < Z_{set}$. The setting is called the **reach** of the relay.
```

Because $Z = V/I$ does not depend on source strength, the reach stays fixed. Normal load gives a large $V/I$ (full voltage, modest current), so load never looks like a fault.

```example Threshold current of a distance relay
A lossless line has reactance $\given{0.2\ \text{pu}}$. The relay at the generator bus is set to cover $\given{80\ \%}$ of the line. The generator voltage is $\given{1\ \text{pu}}$, with no source at the far end. Find the smallest fault current (solid 3-phase fault) for which the relay operates.
:::given $X = 0.2$ pu, reach 80 %, $V = 1$ pu
:::find threshold fault current
:::idea At the edge of its reach the relay sees V/I = 0.16. More current means nearer.
:::step Reach of the relay
$0.8\times0.2 = 0.16$ pu
:::step Fault exactly at the reach point: current
$I = \dfrac{V}{X_{reach}} = \dfrac{1}{0.16} = 6.25$ pu
:::answer $\ans{6.25\ \text{pu}}$. A fault inside the reach gives more current and the relay operates; a fault beyond gives less.
:::more **A tape measure of 0.16:** what lies within trips.

**Wrong turns**
- 1/0.2 = 5: whole line ✓: next door option.
- 0.8/0.2 = 4.
- Source reactance: not given: "voltage at the bus is 1".

**Fault at the far end:** 5 pu: no instant trip ✓: zone 2.

**Middle:** 10 pu.

**Why only 80%?** Errors of CT, VT, line data: ±10 to 15%: never reach over the next bus ✓.

**With a source reactance of 0.1:** the relay still measures V/I = 0.16, but the current is 1/0.26 = 3.85 ✓: threshold current depends on the source, reach does not: this is the sense of the thing.

**In-feed from the other side:** relay sees too far (under-reach) ✓: MCQ: in-feed → under-reach.

**Series capacitor** in the line: reach seems shorter: over-reach ✓.
:::remember **I = V/(0.8X).**
```

## The R–X diagram

Every distance relay is drawn as a region on the **R–X plane** (resistance on the x-axis, reactance on the y-axis). The measured $Z = V/I$ is a point on this plane. If the point falls **inside** the region, the relay operates. A line's impedance is a straight segment from the origin at the line angle (about 70° to 85°), and faults along it fall on that segment.

**1. Impedance relay (plain):** a circle centred at the origin. It operates for any $|Z| < Z_{set}$ in **any** direction, so it is **non-directional** and needs a separate directional unit. A fault behind the relay gives a $Z$ in the third quadrant, still inside the circle.

**2. Reactance relay:** a horizontal straight line $X = X_{set}$. It measures only reactance, so **fault (arc) resistance does not affect its reach**. It is non-directional, so it needs a mho starter.

**3. Mho (admittance) relay:** a circle that **passes through the origin**, with its diameter along the line angle. It lies only in the first quadrant direction, so it is **inherently directional**.

**Why the mho is a circle through the origin.** The relay compares two phasors: the voltage $V$ and a "replica" drop $IZ_{set}$. It trips when the angle between $V$ and $(IZ_{set} - V)$ is less than 90°. Divide both by $I$: the angle between $Z$ and $(Z_{set} - Z)$ must be under 90°. By the geometry of a circle (the angle in a semicircle is 90°), the points where it is exactly 90° form a circle with the segment from $0$ to $Z_{set}$ as its diameter. Inside that circle the angle is larger than 90° at $Z$ itself, which means the two phasors point less than 90° apart: trip. Since the origin is on the circle, a fault behind the relay (third quadrant) is outside it.

```remember
| Relay | Shape on R–X | Directional? | Best for |
|---|---|---|---|
| Impedance | circle centred at origin | no | medium lines |
| Reactance | horizontal line | no | **short lines**, **earth faults** (unaffected by arc resistance) |
| Mho | circle through origin | **yes** | **long lines** (least affected by power swings) |
```

## Arc resistance and under-reach

A real fault often has an arc, or a path through a tower and its footing to earth. That adds a resistance $R_f$ in series, so the relay sees $Z_{seen} = zx + R_f$: the point moves straight to the **right** on the R–X plane. Moving right can take it out of the mho circle even though the fault is inside the line section. The relay then behaves as if the fault were farther away: **under-reach**. The reactance relay's boundary is horizontal, so a sideways move does not change its decision.

![Arc resistance pushes the seen impedance to the right](fig:c-ps15-reach)

```example Arc resistance on a mho relay
A mho relay has reach $\given{8\ \Omega}$ at $\given{75^\circ}$. A fault occurs at $\given{5\ \Omega}$ along the line (same angle), through an arc of $\given{4\ \Omega}$. Does the mho relay operate? Would a reactance relay set to the same reactance operate?
:::given $Z_{set} = 8\angle75^\circ\ \Omega$, fault at $5\angle75^\circ\ \Omega$, $R_f = 4\ \Omega$
:::find mho and reactance decisions
:::idea The arc adds resistance and pushes the point sideways, out of the mho's circle. The reactance relay looks only at the height.
:::step Fault impedance: $5\cos75^\circ + j5\sin75^\circ$
$1.29 + j4.83\ \Omega$
:::step Add arc resistance
$5.29 + j4.83\ \Omega$
:::step Mho centre $4\angle75^\circ = 1.04 + j3.86$, radius 4. Distance from centre
$\sqrt{4.25^2 + 0.97^2} = 4.37 > 4$: outside
:::step Reactance setting $8\sin75^\circ$
$7.73\ \Omega > 4.83$: inside
:::answer $\ans{\text{mho does not operate; reactance relay operates}}$
:::more **A round window and a horizontal fence:** the arc pushes the point sideways: out of the round window, but still below the fence.

**Wrong turns**
- |Z| = 7.16 < 8: so trips ✓: the trap: 8 holds only in the direction of 75°.
- Arc added at 75°.

**Formula test for mho:** |Z| < Z_set cos(75° − φ): φ = 42.4°: 8 · cos 32.6° = 6.74 < 7.16: outside ✓ quick way without a centre.

**Largest arc it bears at 5 Ω:** about 3.6 Ω ✓: just missed.

**Three shapes**

| | good for | weakness |
|---|---|---|
| reactance | short lines, arcs | no direction; trips on load swings |
| mho | long lines | arcs |
| impedance | medium | no direction |

✓ the MCQ of the topic.

**Quadrilateral** in digital relays: takes both.

**Warrington:** arc resistance grows with length and wind, falls with current ✓.
:::remember **Short line, much arc: reactance relay. Long line: mho.**
```

```watchout
- Arc or tower-footing resistance adds $R$ to the measured impedance. An impedance or mho relay may then see the fault as "farther" and **under-reach**. A reactance relay is not affected.
- During a **power swing**, the measured impedance moves across the R–X plane. The mho relay occupies the smallest area, so it is least likely to trip wrongly on swings.
```

**Why swings matter.** In chapter 12's swing, the angle between the two ends of a line grows and shrinks. When the angle is large, the voltage at the middle of the line dips while current is high, so $V/I$ falls and the seen impedance wanders towards the origin even though there is no fault. A relay with a large area (the plain impedance circle) is easy to wander into; the mho, a narrow circle along the line, is harder to enter by mistake.

## Zones of a distance relay (step distance protection)

A distance relay is never set to 100 % of the line. CT and PT errors, and errors in the line data, could make a fault just past the far bus look like it is inside, and the relay would trip instantly for a fault that belongs to the next line (**over-reach**). So three zones are used:

```remember
- **Zone 1:** about **80–90 %** of the protected line. **Instantaneous** trip.
- **Zone 2:** 100 % of the protected line + about **20–50 %** of the next line. Time delay about 0.3–0.5 s. Covers the end of its own line and backs up the next line.
- **Zone 3:** 100 % of own line + 100 % of next line + part of the third line. Longer delay (about 1 s). Full back-up.
```

Zone 2's delay is the same idea as grading in note 01: it reaches into the next line, so it must give that line's own zone 1 time to act first.

```example Setting the three zones
Line AB is $\given{10\ \Omega}$, the next line BC is $\given{8\ \Omega}$, and the line after that, CD, is $\given{8\ \Omega}$. Set the zones of the relay at A using 80 % for zone 1, AB + 50 % of BC for zone 2, and AB + BC + 25 % of CD for zone 3.
:::given AB 10 Ω, BC 8 Ω, CD 8 Ω
:::find reach of zones 1, 2, 3
:::idea Zone 1 stops short of the end, to be sure it is on its own line. The later zones reach farther and wait.
:::step Zone 1: $0.8\times10$
$8\ \Omega$, instant
:::step Zone 2: $10 + 0.5\times8$
$14\ \Omega$, about 0.3 s
:::step Zone 3: $10 + 8 + 0.25\times8$
$20\ \Omega$, about 1 s
:::answer $\ans{8\ \Omega,\ 14\ \Omega,\ 20\ \Omega}$
:::more **Three watch circles:** my house, my street, my quarter; the wider, the more patient.

**Wrong turns**
- Zone 2: 50% of (AB + BC).
- Zone 3 = 26: all.
- Zone 1 = 100%.

**Why must zone 2 reach over B?** To cover the last 20% of AB and the bus B ✓: at least 120% of AB.

**Why not over the end of BC's zone 1?** BC's relay covers 6.4 of 8: zone 2 ends at 4: no conflict ✓.

**Fault at 9 Ω:** A trips after 0.3 s, but B's end sees it in zone 1 at once: carrier signal ("transfer trip") makes both instant ✓.

**If BC were only 3 Ω:** zone 2 at 11.5: 115%: too little: compromise: short next line is a known trouble.

**Load must stay outside:** zone 3 is the widest circle: heavy load at low voltage may enter: blackouts (2003 USA; 2012 India) ✓.
:::remember **80 %, then + 50 % of the next, then beyond it.**
```

Zone 1 at the two ends overlap in the middle of the line, so the middle of every line gets instant tripping from both ends. The ends (last 10–20 %) are cleared by zone 2 of the far relay, unless a **carrier (pilot) scheme** is used to speed it up.

![Zones of a mho distance relay on the R–X diagram](fig:c-ps15-mho)

## Earth faults: what does the relay really read?

A distance relay knows nothing about the line. It gets one voltage and one current, and it divides them. For a three-phase fault in front of it that gives $xZ_1$, the positive-sequence impedance up to the fault, just as we want.

For an **earth fault** on phase $a$ this is no longer true. The current goes out on the wire and comes back through the **earth** and the tower tops, and that way back has its own, larger impedance. So $V_a$ also holds the drop on the way back. Chapter 14 gives it in sequence parts. With $I_a = I_1 + I_2 + I_0$ and $Z_2 = Z_1$ for a line:

$$V_a = x(I_1Z_1 + I_2Z_1 + I_0Z_0) = xZ_1I_a + x(Z_0 - Z_1)I_0$$

The plain reading $V_a/I_a$ is therefore **more** than $xZ_1$: the fault looks farther away than it is, and the relay **under-reaches**. The cure is to give the relay a little extra current, in proportion to $I_0$, so that the division comes out right:

```formula
$$\frac{V_a}{I_a + kI_0} = xZ_1, \qquad k = \frac{Z_0 - Z_1}{Z_1}$$
This is called **residual (zero-sequence) compensation** of a ground distance relay.
```

```example What an earth fault looks like to the relay
A line has $\given{Z_1 = j20\ \Omega}$ and $\given{Z_0 = j60\ \Omega}$. A solid earth fault on phase $a$ is at the middle of the line, and only this end feeds it, so $\given{I_1 = I_2 = I_0 = I_a/3}$. What does the relay read (a) plain, (b) with compensation?
:::given $x = 0.5$, $Z_1 = j20$, $Z_0 = j60$, $I_0 = I_a/3$
:::find both readings
:::idea The way back through the earth adds its own drop. The extra current $kI_0$ cancels it.
:::step True distance: $xZ_1$
$0.5\times j20 = j10\ \Omega$
:::step Extra drop per ampere of $I_a$: $x(Z_0 - Z_1)/3$
$0.5\times j40/3 = j6.67\ \Omega$
:::step (a) Plain reading $V_a/I_a$
$j10 + j6.67 = j16.67\ \Omega$: looks like 83 % of the line
:::step $k = (60 - 20)/20$
$2$
:::step (b) Divide by $I_a + 2I_a/3 = 1.667I_a$
$j16.67/1.667 = j10\ \Omega$
:::answer $\ans{\text{(a) } j16.67\ \Omega,\ \text{(b) } j10\ \Omega}$. Only the compensated relay finds the middle of the line.
:::more **A road with a toll for the way back:** the relay must know the toll to know the distance.

**Wrong turns**
- 16.67 believed: zone 1 (80%) would not trip for a fault in the middle ✓: that is the danger.
- k = 60/20.
- k · I_a.

**Check:** V_a = I₁xZ₁ + I₂xZ₁ + I₀xZ₀ = (I_a/3) · 0.5 · (20 + 20 + 60) = 16.67 I_a ✓.

**Phase-to-phase faults:** V_ab/(I_a − I_b) = xZ₁ directly ✓: no toll: three such elements + three for earth: six in all ✓ MCQ.

**In practice** one writes K = (Z₀ − Z₁)/(3Z₁) = 0.667 with the residual current 3I₀ ✓: same thing.

**Two lines on one tower:** mutual zero sequence: further error of 10 to 15%.

**With fault resistance:** compensated reading has + R_f/1.667.
:::remember **Plain relay: always V/I, whatever that is. To get the distance for an earth fault, add $kI_0$.**
```

## Pilot (carrier) protection

For instant tripping over 100 % of the line, the two ends talk to each other via power line carrier, microwave or fibre. Example: **carrier current protection** (directional comparison). Each end decides "is the fault in front of me?". If both ends say yes, the fault must be on this line, and both trip at once. It is used on important EHV lines.

There is a second way to use the same channel. **Phase comparison** sends only the *timing* of the current wave to the other end. If the current goes in at one end and out at the other, the two waves fit together: the line is healthy, or the fault is outside. If both ends feed current **into** the line, the waves are opposite: the fault is inside, trip.

This has one great gift. In a power swing, current still goes in at one end and out at the other, however low the voltage falls. So phase comparison **stays quiet during a swing**, while mho relays, overcurrent relays and directional comparison can all be fooled: they use the voltage or the size of the current.

## How the exam asks it

```remember
- Distance relay measures $Z = V/I$ up to the fault; independent of source strength.
- Zone 1 ≈ 80 to 90 % of the line, instant; zone 2 ≈ 120 %, delayed; zone 3 back-up.
- **Mho**: directional by itself, least affected by power swings; used on long lines.
- **Reactance** relay: not affected by arc resistance; used on short lines.
- Impedance relay: non-directional circle at the origin.
```

**Typical GATE-style question:** *"For long transmission lines, the distance relay most suitable is…"* **Mho relay.**
