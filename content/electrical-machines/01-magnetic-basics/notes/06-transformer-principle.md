## Why we need transformers

Power is generated at about 11 to 25 kV, sent over long lines at 132, 220 or 400 kV, and used in homes at 230 V. Raising the voltage for transmission cuts the line current (same power, $P = VI$), and the line loss $I^2R$ falls as the **square** of the current. A transformer is the machine that changes the voltage, and it does it with an efficiency of 98 to 99 %.

![From the power station to the home: transformers step the voltage up for the line and down for the user](fig:em1-power-chain)

Think of water pipes. To carry a lot of water through a thin pipe you need high pressure; at low pressure you would need a very thick pipe. Voltage is the "pressure" of electricity and current is the "flow". High voltage lets the same power go through thin wires with little current, and so with little heating.

```example Why we transmit at high voltage
A power of $\given{50\ \text{MW}}$ (at unity power factor) is sent over a two-wire line of total resistance $\given{2\ \Omega}$. Find the line loss when it is sent at (a) $\given{33\ \text{kV}}$ and (b) $\given{132\ \text{kV}}$.
:::given $P = 50\ \text{MW}$, $R = 2\ \Omega$; (a) $V = 33\ \text{kV}$; (b) $V = 132\ \text{kV}$
:::find line loss in each case
:::idea The same power at four times the voltage needs a quarter of the current. The heat goes with its square: a sixteenth.
:::step (a) Current. $\fx{I = P \div V}$
$I = 50 \times 10^{6} \div (33 \times 10^{3}) = 1515\ \text{A}$
:::step (a) Loss. $\fx{P_{loss} = I^2 R}$
$1515^2 = 2.296 \times 10^{6}$
$P_{loss} = 2.296 \times 10^{6} \times 2 = 4.59 \times 10^{6}\ \text{W} = 4.59\ \text{MW}$
:::step (b) Current.
$I = 50 \times 10^{6} \div (132 \times 10^{3}) = 379\ \text{A}$
:::step (b) Loss.
$379^2 = 1.435 \times 10^{5}$
$P_{loss} = 1.435 \times 10^{5} \times 2 = 0.287 \times 10^{6}\ \text{W} = 0.287\ \text{MW}$
:::answer $\ans{(a)\ 4.59\ \text{MW}\ (\text{about}\ 9\ \%);\ (b)\ 0.29\ \text{MW}\ (\text{about}\ 0.6\ \%)}$
**Sense check:** 4 times the voltage gives one-quarter of the current and $4^2 = 16$ times less loss: $4.59 \div 16 = 0.287$. ✓
:::more **Money:** the difference of 4.3 MW, day and night: 37 million units a year. That pays for the transformers.

**Wrong turns**
- $P_{loss} = V^2/R$ with V = 33 kV: that is not the voltage **on the line**, but between the wires. The line itself loses only $IR = 3$ kV.
- "Higher voltage, more loss."

**The other way to use it:** same loss, same length: at 4 times the voltage the wire may be 16 times thinner. So copper goes with $\dfrac{1}{V^2}$.

**Why not 10 000 kV then?** Insulation, taller towers, corona and larger switches cost more and more. Each distance and power has its best voltage.

**With power factor 0.8:** current ÷ 0.8, loss × 1.56. So a bad power factor costs like a lower voltage.
:::remember **Loss ∝ 1/V².**
```

```definition
A **transformer** is a static device (no moving parts) that transfers electrical power from one circuit to another by **mutual induction**, changing the voltage and current but keeping the **frequency the same**.

The winding connected to the supply is the **primary**; the winding connected to the load is the **secondary**.

- **Step-up** transformer: secondary voltage higher than primary ($N_2 > N_1$).
- **Step-down** transformer: secondary voltage lower than primary ($N_2 < N_1$).
```

Primary and secondary are named by **which side the power comes in**, not by which voltage is higher. The same transformer can be used as step-up or step-down by swapping the sides.

## How it works

1. Two coils are wound on one iron core. They are **not** connected electrically.
2. An alternating voltage on the primary drives an alternating current, which sets up an **alternating flux** in the core.
3. The core carries almost all of this flux through the secondary coil as well.
4. The changing flux induces an EMF in the secondary (mutual induction) and also in the primary itself (self-induction).
5. Both windings link the **same** flux, so each turn has the **same** EMF. The winding with more turns has the bigger total voltage: $\dfrac{E_1}{E_2} = \dfrac{N_1}{N_2}$.

The only link between the two circuits is the magnetic flux. That is why a transformer also **isolates** the two circuits electrically.

![A two-winding transformer: one alternating flux links both coils](fig:em1-transformer)

Step 5 is the heart of it, so let us see why it is true. By Faraday's law each turn has an EMF equal to the rate of change of the flux through it, $d\Phi/dt$. Every turn of both windings has the **same** flux through it (the core carries it round), so every turn has the **same** EMF, the "volts per turn". A winding's total EMF is its number of turns × volts per turn. So:

$E_1 = N_1 \times \dfrac{d\Phi}{dt}, \qquad E_2 = N_2 \times \dfrac{d\Phi}{dt}$

Divide one by the other; $d\Phi/dt$ cancels:

$\dfrac{E_1}{E_2} = \dfrac{N_1}{N_2}$

```remember
**Volts per turn is the same for every winding on a core.** It is set by the flux and the frequency (topic *EMF equation*). To get a voltage, choose turns = voltage ÷ volts per turn.
```

```example Turns for a given voltage
A small transformer's primary has $\given{460}$ turns and is fed at $\given{230\ \text{V}}$. How many secondary turns are needed for $\given{12\ \text{V}}$?
:::given $N_1 = 460$, $E_1 = 230\ \text{V}$, $E_2 = 12\ \text{V}$
:::find $N_2$
:::idea Every turn, on either side, gives the same voltage. Find it once, then count turns.
:::step Volts per turn (same on both windings).
$230 \div 460 = 0.5\ \text{V per turn}$
:::step Turns for 12 V. $\fx{N_2 = E_2 \div (\text{volts per turn})}$
$N_2 = 12 \div 0.5 = 24\ \text{turns}$
:::answer $\ans{N_2 = 24\ \text{turns}}$
**Sense check:** $230 \div 12 = 19.2$ and $460 \div 24 = 19.2$: the voltage ratio equals the turns ratio. ✓
:::more **Buying by the turn:** each turn "costs" half a volt. 12 V need 24 turns.

**Wrong turns**
- $460\times\dfrac{230}{12}$: 8817: a step-**down** needs fewer turns.
- Rounding 24.4 to 24 in small transformers is allowed; with few turns the error grows: 2.4 turns are not possible: then one changes the primary.

**In practice** one winds a few turns more on the secondary (about 5%), to make up for the drop under load.

**Which wire is thicker?** The secondary: 19 times more current. So one can tell by looking which winding is the low-voltage one.

**Turn per volt of large machines:** 100 V per turn and more; a mobile charger at 100 kHz: some volts with a tiny core: frequency replaces iron.
:::remember **Turns = V ÷ volts per turn.**
```

![Why a transformer needs AC: with DC the flux is steady after switch-on and induces nothing](fig:em1-dc-vs-ac)

```watchout
**A transformer does not work on DC.** A steady current makes a steady flux, and a steady flux induces no EMF (Faraday). Worse, the primary then has nothing to limit its current except its small resistance: a large current flows and the winding **burns out**.

**A transformer does not change the frequency.** The flux alternates at the supply frequency, so the induced EMF has the same frequency.
```

On AC, what limits the primary current when there is no load? The primary's own self-induced EMF. It almost exactly balances the supply voltage (topic *EMF equation*), so only a small "magnetising" current is needed. On DC that balancing EMF vanishes.

```example A transformer put on DC by mistake
The primary of a 230 V transformer has a resistance of $\given{0.4\ \Omega}$. On 230 V AC with no load it draws $\given{0.5\ \text{A}}$. What current flows if it is connected to $\given{230\ \text{V}}$ DC?
:::given $R_1 = 0.4\ \Omega$, $V = 230\ \text{V}$ DC; no-load AC current $0.5\ \text{A}$
:::find the DC current
:::idea On AC the winding holds the current back by its own induced voltage. On DC the flux stands still, so nothing holds it but the thin wire.
:::step With DC there is no induced EMF after the first instant, so only the resistance limits the current. $\fx{I = V \div R}$
$I = 230 \div 0.4 = 575\ \text{A}$
:::step Compare with the AC no-load current.
$575 \div 0.5 = 1150$ times larger
:::answer $\ans{I = 575\ \text{A}}$: the winding burns out in seconds (or the fuse blows).
**Sense check:** the heating $I^2R = 575^2 \times 0.4 \approx 132$ kW in a winding meant for a few watts. ✓
:::more **Two brakes:** on AC the coil itself pushes back with nearly 230 V; only a small rest drives 0.5 A. On DC this brake is missing.

**Wrong turns**
- "0 A, because a transformer does not work on DC": it does not **transform**, but the winding is still a wire.
- Using the reactance at DC: zero.

**How large is the brake?** $230/0.5 = 460\ \Omega$ impedance on AC against 0.4 Ω.

**And the secondary?** A short kick at switching on, then nothing.

**A related danger:** a little DC on top of AC (from solar inverters or railways) pushes the flux to one side: the core saturates in every second half cycle: noise and heat. So even a few volts of DC harm.
:::remember **Never DC on a transformer: I = V/R.**
```

## Parts of a transformer

![The main parts of an oil-filled transformer](fig:em1-tank-parts)

```remember
1. **Core:** thin sheets (laminations) of silicon steel, about 0.35 to 0.5 mm thick, each coated with varnish or oxide insulation. Large transformers use CRGO steel. The core gives the flux a low-reluctance path.
2. **Windings:** copper (or aluminium) coils, insulated with paper or enamel. The **low-voltage winding is placed next to the core** and the high-voltage winding outside it, because the LV winding needs less insulation from the earthed core.
3. **Tank and transformer oil:** the core and windings sit in a tank of mineral oil. The **oil does two jobs: insulation and cooling.**
4. **Conservator:** a small drum above the tank that lets the oil expand and contract with temperature.
5. **Breather:** lets air in and out of the conservator through silica gel, which dries the air (moisture spoils the oil's insulation).
6. **Bushings:** porcelain insulators that bring the winding leads out through the tank.
7. **Buchholz relay** (in the pipe to the conservator): senses gas from internal faults (studied under Protection).
```

A few "why"s behind this list:

- **Why oil?** Oil is a far better insulator than air, so the windings can sit closer together. It also carries heat away from the windings to the tank walls and radiators by flowing (hot oil rises, cool oil sinks).
- **Why a conservator?** Oil swells when hot. Without a conservator the tank would need a large air space above the oil, and air touching hot oil makes it age and take up moisture. The conservator keeps the main tank always full and limits the oil surface open to air to a small drum.
- **Why LV next to the core?** The core is earthed. The winding next to it must be insulated from it; insulating 400 V from earth needs far less thickness than insulating 11 kV.

## Why the core is laminated

The alternating flux induces EMFs not only in the windings but also **inside the iron itself**. In a solid core these EMFs drive large circulating currents called **eddy currents**, which heat the core and waste power. Cutting the core into thin sheets insulated from each other breaks up the paths of these currents. Their size and loss fall greatly. (Full detail: topic *Core losses*.)

![Eddy currents in a solid core and in a laminated core](fig:em1-laminations)

Look at the picture. In the solid core, one big loop of iron surrounds a lot of flux, so its EMF is large, and its path is wide, so its resistance is low: a large current and a large $I^2R$ loss. In the laminated core, each sheet allows only thin loops. Each encloses little flux (small EMF) and is long and narrow (high resistance). The insulation between the sheets stops current crossing from sheet to sheet. The loss falls roughly as the **square** of the sheet thickness.

```remember
The laminations run **along** the flux, so the flux goes easily along each sheet; the insulation lies **across** the eddy paths, so it blocks the currents. Laminating the other way round would put the insulation in the flux path and leave the eddy paths open.
```

## Core-type and shell-type transformers
<!-- gate: skip -->

| | **Core type** | **Shell type** |
|---|---|---|
| Picture | the **windings surround the core** | the **core surrounds the windings** |
| Limbs | two limbs (single phase); windings split between both | three limbs; both windings on the **central** limb |
| Flux path | one path | two parallel paths; the central limb is twice as wide as each outer limb |
| Leakage | more leakage flux | less leakage (windings are enclosed) |
| Cooling and repair | windings easier to reach, cool and repair | windings harder to reach |
| Used for | high voltages | low voltages, large currents |

![Core-type and shell-type construction](fig:em1-core-types)

Why is the central limb of a shell-type core twice as wide? Its flux splits equally into the two outer limbs (a parallel magnetic circuit, topic *Magnetic circuits*). Each outer limb carries half the flux, so it needs only half the area for the same flux density.

Why does the core type suit high voltage? Its windings are spread over two limbs with plenty of room around them, so there is space for thick insulation and for oil to flow. The shell type wraps iron round the windings, which cuts leakage and suits large currents, but leaves less room.

### Joints in the core

The core is built of L-shaped or E-and-I shaped stampings. Where two stampings meet there is a small joint. The joints of **alternate layers are staggered** (placed one over another in overlapping positions) instead of being lined up. This:

- avoids a **continuous air gap** across the core (so the magnetising current stays small), and
- keeps the core **mechanically strong**.

![Staggered joints: each joint of one layer lies on solid iron of the next layer](fig:em1-joints)

Remember lesson 2: even a fraction of a millimetre of air needs as many ampere-turns as a long iron path. With staggered joints the flux simply steps sideways into the next layer to cross a joint, through iron, instead of jumping an air gap. It is the same trick as laying bricks so that the joints of one row sit over the middle of the bricks below.

### Stepped core

The windings are circular (round coils are strongest against short-circuit forces). A square core inside a round coil wastes the space at the corners. So the core cross-section is built up in **steps** of different widths, to come close to a circle. For the same iron area, the coil can then be smaller in diameter: **the mean length of each turn is shorter, so less copper is needed and the copper loss is smaller.**

![Square, cruciform and three-stepped cores inside the same round coil](fig:em1-stepped-core)

```example Copper saved by a cruciform core
A core must have an iron area of $\given{0.02\ \text{m}^2}$. Compare the diameter of the round coil, and the length of each turn, for (a) a square core (fills $\given{64\ \%}$ of the circle) and (b) a cruciform (two-step) core (fills $\given{79\ \%}$ of the circle).
:::given iron area $= 0.02\ \text{m}^2$; square fills 64 % (exactly half of $d^2$); cruciform fills 79 % of the circle
:::find coil diameter $d$ and mean turn length $\pi d$ in each case
:::idea Coils are round. The better the iron fills the circle, the smaller the circle and the shorter each turn.
:::step (a) A square in a circle of diameter d has side $d/\sqrt2$, so its area is $d^2/2$.
$d^2 \div 2 = 0.02$
$d^2 = 0.04$, $d = 0.2\ \text{m}$
:::step (a) Mean turn length. $\fx{\pi d}$
$\pi \times 0.2 = 0.628\ \text{m}$
:::step (b) Iron area = 0.79 × circle area = $0.79 \times \pi d^2/4$.
$0.79 \times 0.7854 = 0.6205$
$0.6205\,d^2 = 0.02$
$d^2 = 0.02 \div 0.6205 = 0.03223$, $d = 0.1795\ \text{m}$
:::step (b) Mean turn length.
$\pi \times 0.1795 = 0.564\ \text{m}$
:::step Saving.
$0.564 \div 0.628 = 0.898$, so each turn is about $10\ \%$ shorter
:::answer $\ans{(a)\ d = 0.2\ \text{m},\ 0.628\ \text{m per turn};\ (b)\ d \approx 0.18\ \text{m},\ 0.564\ \text{m per turn}}$
**Sense check:** 10 % less copper for the same turns also means 10 % less winding resistance and copper loss. More steps save more, but each step adds cost to cut and stack. ✓
:::more **Pizza in a box, turned round:** here the square (iron) sits in a round box (coil). The corners touch, the four sides leave empty space. With steps one fills this space.

**How good can it be?**

| steps | iron in the circle |
|---|---|
| 1 (square) | 64% |
| 2 (cruciform) | 79% |
| 3 | 84% |
| 4 | 88% |

Each step brings less than the one before: so one stops somewhere.

**Wrong turns**
- Saving of 10% in the diameter = 10% in the **area** of the circle: that is nearly 20%.
- Mixing gross and net area.

**Why round coils at all?** In a short circuit huge forces push the winding outwards: a ring stands this best; a square coil would be bent round.
:::remember **More steps, less copper.**
```

## Air-cored transformers

A transformer can also be wound with **no iron**: the coils share flux through air. Coupling is loose and the magnetising current is large, so this is used only at **high (radio) frequencies**, where iron losses would be too high and a small inductance is enough. Its B-H relation is a straight line, so it never saturates.

## Summary of this topic

- Static device, mutual induction, same frequency, changes V and I; isolates the two circuits. Works only on AC; DC would burn the primary.
- Same flux through every turn gives the same volts per turn, so $E_1/E_2 = N_1/N_2$.
- High-voltage transmission: line loss falls as the square of the voltage.
- Laminated silicon-steel core (eddy currents), LV winding next to the core, oil for insulation and cooling, conservator, breather, bushings.
- Core type: windings surround the core; shell type: core surrounds the windings (less leakage).
- Staggered joints: no continuous air gap, more strength. Stepped core: shorter mean turn, less copper and copper loss.
- Air-cored transformers: high-frequency use only.

## How the exam asks it

```remember
Why laminations (eddy current loss), why silicon steel (hysteresis and resistivity), core vs shell type, and why a transformer cannot work on DC are all one-mark favourites.
```

```watchout
- Laminations reduce **eddy current** loss, not hysteresis loss (silicon content and grain orientation reduce hysteresis loss).
- Staggered joints reduce the **magnetising current** (no continuous gap); the stepped core reduces **copper**.
```

**Typical GATE-style question:** *"The core of a transformer is laminated to reduce…"* **Eddy current loss.**
