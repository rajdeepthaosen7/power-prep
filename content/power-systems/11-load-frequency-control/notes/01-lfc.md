## The story of this chapter

Ride a bicycle on flat road at a steady speed. Now the road starts to climb. If you keep pedalling with the same force, you slow down. To get your speed back, you must push harder.

Every generator in a grid is like that bicycle, and they are all locked together, like the wagons of one train: they turn in step, and their common speed is the **frequency**. The "hill" is the load. When the load rises and nobody adds steam or water to the turbines, the rotors slow down and the frequency falls. When load drops, the frequency rises.

So the frequency is a live meter of the balance between generation and load, read anywhere in the grid from any socket. **Load frequency control (LFC)** watches that meter and adjusts the turbines to keep it at 50 Hz. In this note we will see why the frequency falls, how fast, why governors are built to let it fall a little ("droop"), and why a second, slower controller is needed to bring it all the way back.

## Why frequency falls: the energy in the rotors

Think of the grid as a water tank. Generation is the tap, load is the drain, and the water level is the frequency.

![The power balance as a water tank: the level is the frequency](fig:c-ps11-tank)

When tap and drain match, the level stays put. When the drain opens wider (more load), the extra water comes out of the tank and the level falls. In the grid, the "water in the tank" is the **kinetic energy** stored in all the spinning rotors. It supplies the shortfall for a few seconds, and as it is used up the rotors slow down.

How fast? The stored energy is measured by the **inertia constant** $H$: the stored kinetic energy in MJ per MVA of rating, typically 2 to 9 seconds.
$$KE = H\times S$$
Kinetic energy goes with speed squared, $KE \propto f^2$. So a small change in frequency changes the energy by
$$\frac{d(KE)}{dt} = \frac{2\,KE}{f}\cdot\frac{df}{dt}$$
The energy is drained at the rate of the power shortfall $\Delta P$ (negative for a shortfall). Setting the two equal and putting in $KE = HS$:

```formula
**Rate of change of frequency** just after a power imbalance (before any control acts):
$$\frac{df}{dt} = \frac{\Delta P}{S}\cdot\frac{f}{2H}$$
$\Delta P/S$ is the imbalance in pu of the system rating; $H$ in seconds.
```

```example Worked example 1: how fast the frequency falls
A grid with $\given{H = 5\ \text{s}}$ at $\given{50\ \text{Hz}}$ suddenly loses $\given{10\ \%}$ of its generation. Find the initial rate of fall, and the same with half the inertia.
:::given $\Delta P/S = -0.1$ pu, $f = 50$ Hz
:::find $df/dt$ for $H = 5$ s and $H = 2.5$ s
:::idea The missing power is first taken from the turning rotors, and they slow down. Heavy rotors slow down later.
:::step $\fx{df/dt = (\Delta P/S) \cdot f/(2H)}$ with $H = 5$
$-0.1 \times 50 \div 10 = -0.5$ Hz/s
:::step With $H = 2.5$ s
$-0.1 \times 50 \div 5 = -1.0$ Hz/s
:::answer $\ans{0.5\ \text{Hz/s, and twice as fast (1 Hz/s) with half the inertia}}$
:::more **A cyclist who loses a pedal for a moment:** the bicycle rolls on, a little slower each second: heavy wheels help.

**Wrong turns**
- 0.1 · 50/5 = 1 Hz/s for H = 5: the 2 in 2H forgotten.
- 10% of 50 = 5 Hz.
- H of the lost machines also counted: after the loss only the remaining inertia is there.

**Where does it come from?** Energy HS = ½Jω²; power = dE/dt = 2HS · (df/dt)/f ✓.

**What follows in time**

| after | who helps |
|---|---|
| 0 to 2 s | rotating masses |
| 2 to 30 s | governors (primary) |
| 30 s to 10 min | AGC (secondary) |
| 10 min on | new units (tertiary) |

**At 0.5 Hz/s** the first load-shedding step (49.4 Hz in India) comes after 1.2 s if no governor acts.

**Solar and wind** bring no inertia by themselves: therefore the worry about small H, and "synthetic inertia" from batteries.

**Surplus:** same formula, + sign: a big load trips: frequency up.
:::remember **df/dt = ΔP·f/(2H).**
```

![Less stored energy, faster fall](fig:c-ps11-rocof)

At 1 Hz per second, the frequency would fall by 1.5 Hz in only 1.5 s, deep enough for under-frequency relays to start cutting off load. Inertia **buys time** for the governors to act; it cannot fix the shortfall itself. This is why grids with many solar panels and wind turbines, which add power through electronics and have no spinning mass, need extra care: they have less $H$.

## The load helps a little: load damping

Many loads are motors. When the frequency falls, they turn a little slower and draw a little less power. So a falling frequency **reduces** the load by itself.

```definition
**Load damping** $D$: the fall in load per unit fall in frequency (pu MW per pu Hz, or MW/Hz).
$D = 1$ pu means a 1 % fall in frequency reduces the load by 1 %.
```

## The governor and its droop

The **speed governor** is the turbine's cruise control. It senses the speed and opens the steam or water valve when the speed falls. But it is deliberately **not** made to hold exactly 50 Hz. Instead it follows a **droop line**: the more output the unit gives, the lower the frequency it settles at.

![Governor droop characteristic](fig:c-ps11-droop)

```definition
**Speed regulation (droop) R:** the fall in frequency per unit rise in output:
$$R = \frac{\Delta f}{\Delta P}\ \ (\text{Hz/MW, or pu on the unit's own rating})$$
A 4 % droop means the frequency falls 4 % (2 Hz on 50 Hz) as the unit goes from no load to full load.
In MW per Hz, a unit's stiffness is $\dfrac{1}{R} = \dfrac{\text{rating (MW)}}{R_{pu}\times 50\ \text{Hz}}$.
```

**Why build in droop?** Picture two units in parallel, both with perfect "hold exactly 50 Hz" governors. Their speed sensors can never be exactly equal: one thinks 50 Hz is 50.00, the other thinks it is 50.01. Each keeps opening its valve until **its own** idea of 50 Hz is reached. They fight: one ends up carrying all the load and the other none, or they swing back and forth. With droop, each unit has a definite output for each frequency. When the load rises, the frequency falls a little, and every unit moves down its own line to a definite new output. The sharing is stable and predictable.

```example Worked example 2: reading a droop line
A generator runs at $\given{100\ \text{MW, 50 Hz}}$. A load rise makes it give $\given{+10\ \text{MW}}$ as the frequency falls to $\given{49.75\ \text{Hz}}$. Later the frequency is $\given{49.25\ \text{Hz}}$. Find the output then.
:::given 10 MW per 0.25 Hz
:::find output at 49.25 Hz
:::idea The droop line is straight: so many MW for each hertz.
:::step Droop slope
$10 \div 0.25 = 40$ MW per Hz
:::step Total fall from 50 Hz
$50 - 49.25 = 0.75$ Hz
:::step Extra output $= 0.75\times40$
$30$ MW
:::answer $\ans{130\ \text{MW}}$
:::more **A spring balance:** so many kilos for each centimetre.

**Wrong turns**
- 110 + 30 = 140: counted from the second point with the whole fall.
- 40 · 0.5 = 20 → 120: only from 49.75.  (From there: 110 + 20 = 130 ✓ correct if begun with 110.)
- 0.25/10.

**Second way:** 0.75 is three times 0.25: three times 10 ✓.

**Droop in per cent:** if the unit is rated 200 MW: 0.25 Hz = 0.5% for 5%: full range at 10%: R = 10%. The rating is needed for that.

**No-load frequency:** 50 + 100/40 = 52.5 Hz.

**What if the speed changer is moved?** The whole line shifts in parallel: same slope: at 49.25 Hz another output. So the droop says how it **reacts**, the changer how much it **should** give ✓.

**Limits:** if the unit can give only 120 MW, the line ends there.

**In India** the grid code asks large thermal units to take part with a droop of 3 to 6%.
:::remember **Count from the 50 Hz point.**
```

## Several units: who takes how much?

All units see the same frequency. When the load rises, the frequency falls by $\Delta f$ and each unit moves along its own droop line by $\Delta P_i = -\Delta f/R_i$. A **stiff** unit (small $R$, steep in MW per Hz) gives more.

![One frequency fall, read off each unit's own droop line](fig:c-ps11-share)

Now balance the books. The extra generation must cover the load rise $\Delta P_L$, less the load that disappears by itself through damping ($D\,\Delta f$, negative when $\Delta f$ is negative):
$$\sum_i\left(-\frac{\Delta f}{R_i}\right) = \Delta P_L + D\,\Delta f$$
Collect the $\Delta f$ terms:

```formula
$$\Delta f = -\frac{\Delta P_L}{\dfrac{1}{R_1} + \dfrac{1}{R_2} + \cdots + D} = -\frac{\Delta P_L}{\beta}$$
$\beta = \sum 1/R + D$ is the **area frequency response characteristic** (MW per Hz). Each unit's share: $\Delta P_i = -\Delta f/R_i$, so units share a load change in proportion to $1/R_i$.
```

```example Worked example 3: two units on a common base
$\given{R_1 = 0.1\ \text{pu}}$, $\given{R_2 = 0.08\ \text{pu}}$ (same base), load rise $\given{0.09\ \text{pu}}$, $\given{D = 0}$. Find the frequency change and each unit's share.
:::given $D = 0$; $f = 50$ Hz
:::find $\Delta f$, $\Delta P_1$, $\Delta P_2$
:::idea All units feel the same frequency. The one with the smaller droop answers more.
:::step $\fx{\beta = 1/R_1 + 1/R_2}$
$10 + 12.5 = 22.5$
:::step $\Delta f = -0.09 \div 22.5$
$-0.004$ pu $= -0.2$ Hz
:::step Shares $\Delta P_i = 0.004/R_i$
$0.004 \times 10 = 0.04$ pu; $0.004 \times 12.5 = 0.05$ pu
:::answer $\ans{\Delta f = -0.2\ \text{Hz; unit 1 takes 0.04 pu, unit 2 takes 0.05 pu}}$
:::more **Two men carry a beam;** the one with the stiffer back takes more.

**Wrong turns**
- Share ∝ R: turned round: 0.05 and 0.04.
- R's added: 0.18 · 0.09.
- Δf = −0.004 Hz: pu left.

**As parallel resistors:** ΔP as current, Δf as voltage, R as resistance ✓: R_parallel = 0.0444; 0.09 · 0.0444 = 0.004.

**With different ratings** first change R to the common base: R_new = R_old · S_base/S_unit: a small unit has a large R on the common base.

**If both have equal droop in pu of their own rating** they share by rating: this is the reason for a standard value ✓.

**With D = 1:** −0.09/23.5 = −0.00383: 0.19 Hz.

**R = 0** for one of them (isochronous): it takes everything, f stays; two isochronous units together fight: never.

**After that** the frequency stays low by 0.2 Hz until the secondary control acts.
:::remember **Δf = −ΔP/(D + Σ1/R), share ∝ 1/R.**
```

```example Worked example 4: a whole area, with load damping
An area has $\given{2000\ \text{MW}}$ of running generation, all with $\given{5\ \%}$ droop, and load damping $\given{D = 1\ \text{pu}}$ on 2000 MW. The load rises by $\given{100\ \text{MW}}$. Find the frequency fall and where the 100 MW comes from.
:::given $f = 50$ Hz; ratings 2000 MW
:::find $\Delta f$; generator share and load relief
:::idea When the frequency falls, governors give more and motors take a little less. Both help.
:::step Governors $\fx{1/R = \text{rating}/(R_{pu} \times 50)}$
$2000 \div (0.05 \times 50) = 800$ MW/Hz
:::step Damping $D$ in MW/Hz
$1 \times 2000 \div 50 = 40$ MW/Hz
:::step $\beta = 800 + 40$
$840$ MW/Hz
:::step $\Delta f = -100 \div 840$
$-0.119$ Hz
:::step Generators: $800 \times 0.119$
$95.2$ MW
:::step Load relief: $40 \times 0.119$
$4.8$ MW (95.2 + 4.8 = 100 ✓)
:::answer $\ans{\Delta f = -0.119\ \text{Hz; governors give 95.2 MW, the load drops 4.8 MW}}$
:::more **When the bus is late, the driver presses the pedal, and a few passengers also get out and push:** both help.

**Wrong turns**
- 1/R = 2000/0.05 = 40,000 MW/Hz: divide by 50.
- D = 1 MW/Hz.
- −0.125: damping forgotten: near.
- 95.2 + 4.8 as error.

**In pu:** 1/R = 20, D = 1: β = 21; ΔP = 0.05: Δf = 0.00238 pu = 0.119 Hz ✓ shorter.

**What does D = 1 mean?** 1% lower frequency: 1% less load: motors, pumps, fans turn slower; lamps and heaters do not care.

**If half the units run at their limit** (no reserve): 1/R = 400: β = 440: −0.227 Hz: reserve is what counts, not size ✓ a frequent trap: "only 1000 MW take part".

**In a grid of 200,000 MW** (India) β is above 10,000 MW/Hz: 100 MW move the frequency by less than 0.01 Hz: large grids are stiff.

**Without governors:** 100/40 = 2.5 Hz: shows their worth.
:::remember **β = 1/R + D in MW/Hz.**
```

### Three GATE questions with the same droop lines

```example GATE example: units of different size (GATE 2022)
Two units of $\given{250\ \text{MW, 6 \%}}$ and $\given{400\ \text{MW, 6.4 \%}}$ droop (no load to full load) share $\given{500\ \text{MW}}$. How much does the 250 MW unit give?
:::given both start at the same no-load frequency
:::find $P_1$
:::idea Both fall by the same per cent. So ask: how many MW does each give for 1 %?
:::step MW for each per cent: rating over droop
$250/6 = 41.7$ and $400/6.4 = 62.5$, that is $2:3$
:::step Share of 500 MW
$500\times\tfrac25 = 200$ MW and $300$ MW
:::step Limits?
$200 < 250$ and $300 < 400$ ✓
:::answer $\ans{P_1 = 200\ \text{MW}}$
:::more **Two porters of different strength bend their knees equally deep.**

**Wrong turns**
- 192.3: by rating.
- 6 : 6.4 straight.
- 250.

**The common fall:** 200/41.67 = 4.8% ✓ and 300/62.5 = 4.8%: check.

**Frequency:** if no-load is 50 Hz: 47.6: the numbers are for study; in practice the speed changers lift it back.

**In MW/Hz:** the same ratio.

**Load 600 MW:** 240 and 360 ✓ both below; 650: 260 > 250: unit 1 is full at 250, unit 2 takes 400: also full: just enough. For 640: by droop 256: over: so 250 and 390 ✓ limit case: a likely new variant.

**If the no-load frequencies differ:** write lines: next example.

**What does "6.4%, no load to full load" mean?** f falls by 6.4% of rated.

**Equal per-unit loading** only for equal droop.
:::remember **MW per per cent = rating ÷ droop.** Sharing by rating alone (192 MW) is the trap.
```

```example GATE example: different no-load frequencies (GATE 2014)
Two units have no-load frequencies of $\given{51.5\ \text{Hz}}$ and $\given{51\ \text{Hz}}$, both with $\given{1\ \text{Hz/MW}}$. The load is $\given{2.5\ \text{MW}}$. Find the frequency.
:::given two parallel droop lines that start at different heights
:::find $f$
:::idea Each unit gives 1 MW for every hertz that it has been pulled below its own starting point.
:::step Add both outputs
$(51.5 - f) + (51 - f) = 2.5$
:::step Solve
$2f = 100$
:::answer $\ans{f = 50\ \text{Hz}}$ (1.5 MW and 1 MW)
:::more **Two wells of different depth, one common water level.**

**Wrong turns**
- 1.25 each.
- Mean 51.25 − 2.5 = 48.75: slope of two in parallel is ½: 51.25 − 1.25 = 50 ✓ second way: mean start, half slope.
- 1 Hz/MW read as MW/Hz: same number here: luck.

**Check:** 1.5 + 1.0 = 2.5 ✓.

**When would unit 2 give nothing?** f = 51: unit 1 gives 0.5 MW: for loads below 0.5 MW unit 2 would even be driven as a motor (reverse power relay!).

**How to share equally?** Raise unit 2's speed changer by 0.5 Hz: both 51.5: f = 50.25, 1.25 each.

**Two diesel sets of a hospital** behave just so: the operator turns the "speed" knob and the load moves from one to the other, though the speed hardly changes ✓ the same with the field: moves kVAR.

**Different slopes:** solve the two lines in the same way.
:::remember **Write each output from its own no-load point, then add.**
```

```example GATE example: is there enough power at all? (GATE 2007)
A $\given{15\ \text{MW}}$ unit with $\given{5\ \%}$ droop feeds three loads of $\given{4\ \text{MW}}$ at 50 Hz. One of them trips below $\given{48\ \text{Hz}}$. A further $\given{3.5\ \text{MW}}$ is switched on. Where does the frequency settle?
:::given maximum 15 MW
:::find final $f$
:::idea A droop line ends at the maximum output. Above it nothing holds the frequency.
:::step New load
$12 + 3.5 = 15.5$ MW: more than 15
:::step So the frequency falls on and on, until the 4 MW load trips
$15.5 - 4 = 11.5$ MW
:::step Droop: 5 % of 50 Hz for 15 MW
$2.5/15 = 0.167$ Hz per MW
:::step 0.5 MW less than the 12 MW at 50 Hz
$+0.5\times0.167 = +0.083$ Hz
:::answer $\ans{f = 50.083\ \text{Hz}}$
:::more **First count the chairs, then arrange the seating.**

**Wrong turns**
- 15.5 put into the droop: 49.42 Hz: more than the unit can give.
- 47.5: end of the droop line: no: at 15 MW it is 49.5 Hz (from the 12 MW point 3 · 0.167 lower).
- 50 Hz.

**The course of events:** load on → frequency slides below 48 → relay throws off 4 MW → too much power → up → settles at 50.083 ✓.

**No-load frequency:** 50 + 12 · 0.167 = 52 Hz; full load 49.5 ✓ 5% = 2.5 Hz.

**Load shedding by frequency:** real grids: steps at 49.4, 49.2, 49.0, 48.8 Hz: always some feeders: so that the rest lives. The blackout of July 2012: too little was thrown off, too late.

**If the 3.5 MW load itself had the relay:** back to 12 MW: 50 Hz.

**Exam habit:** compare with the maximum before any formula.
:::remember **First: is there enough power? Then the droop.**
```

## Primary control leaves an error: why

Look at the droop line again. A governor gives **extra** output only when the frequency is **below** 50 Hz, because that is how it knows to give more. If the frequency came back to exactly 50 Hz, the governor would go back to its old output, and the shortfall would return. So the governor alone settles at a frequency a little below 50 Hz: in example 4, at 49.88 Hz. This is the **steady-state frequency error** of primary control.

It is like a spring holding up a weight: the spring gives more force only when it is stretched more. Add weight and it stretches to a new length; it cannot hold the extra weight at the old length.

## Secondary control: bringing the frequency back

To return to 50 Hz, someone must **move the droop line itself**: raise each governor's set point, so that at 50 Hz the unit gives the higher output. That is **secondary control**, also called supplementary control or **automatic generation control (AGC)**.

![Secondary control slides the droop line up until the frequency is back at 50 Hz](fig:c-ps11-shift)

AGC uses an **integral** controller. An integral controller keeps adding to its output as long as the error is not zero: every second the frequency is low, it raises the set points a little more. The only way for it to stop changing is for the error to become **zero**. That is why integral control removes the steady-state error, which a proportional (droop) controller cannot do.

![Frequency after a load increase, with and without secondary control](fig:c-ps11-response)

```remember
Three layers act one after another after a sudden load rise:
- **Inertia** (first seconds): rotor energy supplies the shortfall; the frequency falls at $df/dt = (\Delta P/S)\,f/(2H)$.
- **Primary control** (governors, seconds): stops the fall; leaves a **steady-state error** $\Delta f = -\Delta P_L/\beta$.
- **Secondary control** (AGC, integral, minutes): moves the set points; returns the frequency to **50 Hz** exactly.
Economic dispatch (chapter 10) then re-shares the new load at least cost.
```

## Two areas joined by a tie line

Real grids are made of **areas** (for example, states or regions) joined by **tie lines**, with an agreed power flow on each tie. When the load rises in area 2, the frequency falls in **both** areas, so the governors in **both** areas respond. Area 1 helps area 2, and the extra help flows over the tie. That is good for a few seconds (it shares the shock), but in the end each area should cover its own load and the tie flow should return to the agreed value.

So each area's AGC does not look at frequency alone. It looks at the **area control error**:

```formula
$$ACE = \Delta P_{tie} + B\,\Delta f$$
$\Delta P_{tie}$ = extra power **exported** over the tie; $B$ = frequency bias, usually set equal to the area's $\beta$. Each area's AGC drives its own ACE to zero.
```

Why $B = \beta$? Because then an area whose own load did **not** change sees its export and its frequency term cancel exactly, and does nothing more. Only the area where the load changed sees a non-zero ACE.

![Each area's ACE points to the area that must act](fig:c-ps11-twoarea)

```example Worked example 5: who must act?
Two equal areas, each with $\given{\beta = 840\ \text{MW/Hz}}$ and $\given{B = \beta}$. The load in area 2 rises by $\given{100\ \text{MW}}$. Find $\Delta f$, the tie flow after primary control, and each area's ACE.
:::given total $\beta = 1680$ MW/Hz
:::find $\Delta f$, $\Delta P_{tie}$, $ACE_1$, $ACE_2$
:::idea Both areas help at once, but only the one where the load rose should put it right for good. Its error alone is not zero.
:::step $\Delta f = -100 \div 1680$
$-0.0595$ Hz
:::step Area 1's response $\beta_1 \times 0.0595$
$50$ MW, all exported to area 2
:::step $\fx{ACE_1 = \Delta P_{tie,1} + B\Delta f}$
$50 + 840 \times (-0.0595) = 50 - 50 = 0$
:::step $ACE_2$ (area 2 imports 50 MW)
$-50 - 50 = -100$ MW
:::answer $\ans{ACE_1 = 0:\ \text{area 1 does nothing; } ACE_2 = -100:\ \text{area 2 raises 100 MW}}$
:::more **A neighbour helps to put out the fire,** but whose house it was must rebuild it.

**Wrong turns**
- Both correct 50 MW.
- ACE₁ = 50.
- Sign of the tie flow: export plus.
- β of one area only: −0.119.

**Table**

| | primary | after secondary |
|---|---|---|
| Δf | −0.0595 | 0 |
| area 1 | +50 | 0 |
| area 2 | +50 | +100 |
| tie | 50 to area 2 | 0 ✓ |

**Why B = β?** Only then the innocent area sees exactly zero. B too large: it helps longer; too small: it takes its help back too early.

**Two strategies of old:** flat frequency (one regulates all), flat tie line: both unfair: "tie-line bias" is the answer to them.

**Real life:** India's five regions run as one grid since 2013; the AGC works on such errors every 4 seconds.

**With areas of unequal size:** help in proportion to β.
:::remember **ACE = ΔP_tie + BΔf: tells whose fault it is.**
```

## The two loops: P–f and Q–V

A generator has two controllers that hardly disturb each other:
- **P–f loop:** governor → turbine input → real power and frequency (this chapter).
- **Q–V loop:** automatic voltage regulator (AVR) → excitation → reactive power and voltage.

They are nearly independent for the same reason as in chapter 7: on a line where $X$ is much bigger than $R$, real power depends on **angle** (and the angle moves when the rotor speeds up or slows down), while reactive power depends on **voltage size**. So each can be designed on its own.

```watchout
- Droops given in % are on each unit's **own rating**. To compare units of different sizes, convert to MW per Hz first: a 200 MW unit at 4 % (100 MW/Hz) and a 100 MW unit at 5 % (40 MW/Hz) share in the ratio 5 : 2, not 5 : 4.
- Primary control alone always leaves $\Delta f \ne 0$ after a load change; only integral (secondary) control brings it to zero.
- In $\Delta f = -\Delta P_L/\beta$, include $D$ in β if it is given.
```

## The reason behind each result

- Frequency falls when load rises: the shortfall is drawn from the rotors' kinetic energy, which slows them.
- $df/dt = (\Delta P/S)f/(2H)$: kinetic energy $\propto f^2$, drained at the rate of the shortfall.
- Load damping: motor loads draw less power at lower speed.
- Droop is needed: without it, parallel units with slightly different settings fight over the load.
- Units share in proportion to $1/R$: they all see the same $\Delta f$ and each moves along its own line.
- $\Delta f = -\Delta P_L/\beta$: extra generation plus load relief must equal the load rise.
- Primary control leaves an error: the governor gives extra output only while the frequency is low.
- Integral control removes it: it keeps changing until the error is zero.
- $ACE = \Delta P_{tie} + \beta\Delta f$: for an area whose load did not change, the two terms cancel.

## How the exam asks it

```remember
- Droop $R = \Delta f/\Delta P$; units share a load change in proportion to $1/R$.
- $\Delta f = -\Delta P_L / (\sum 1/R + D)$.
- Primary (governor) control leaves a **steady-state frequency error**; secondary (integral, AGC) control removes it.
- Two areas: each controls its ACE $= \Delta P_{tie} + B\Delta f$.
- P–f loop (governor) and Q–V loop (AVR) are nearly independent.
```

**Typical GATE-style question:** *"Two generators with droops of 4 % and 5 % (same base) share a load increase in the ratio…"* $1/0.04 : 1/0.05 =$ **5 : 4**.
