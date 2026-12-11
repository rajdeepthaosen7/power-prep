## The workhorse of every power station

Walk through any thermal power station, like APGCL's Namrup or Lakwa plants. The boiler feed pumps, the induced-draft and forced-draft fans, the cooling water pumps, the coal mills and the conveyors are almost all driven by **three-phase induction motors**. A cage induction motor has no brushes, no commutator and no DC supply. You connect three wires and it runs for years. That is why it carries more industrial load than every other motor put together, and why the exam asks about it every year.

The whole machine rests on one beautiful idea: **three stationary coils fed with three-phase current make a magnetic field that spins**. Once you see that, everything else follows.

## Construction

```definition
**Three-phase induction motor:** an AC motor in which the rotor gets its current by **induction** from the stator field. There is no electrical connection to the rotor.
- **Stator:** laminated core with a **3-phase distributed winding**, fed from the supply.
- **Rotor:** one of two kinds:
  - **Squirrel cage:** copper or aluminium bars in the slots, shorted by **end rings**. Simple, rugged, cheap, almost no maintenance.
  - **Wound (slip-ring):** a 3-phase winding (usually star) brought out to **three slip rings**, so external resistance can be added to the rotor.
```

![The two kinds of rotor](fig:em6-construction)

About **90 %** of induction motors are cage motors. The slip-ring motor costs more, but the external resistance lets it start with **high torque and low current**. That is why it is used for cranes, hoists and mills that have to start under load.

```remember
**The air gap is kept as small as possible** (about 0.4 to 1 mm). The magnetising current has to push flux across the air gap. A larger gap needs more magnetising current, and that current is **reactive**, so the motor's **power factor gets worse**. This is a favourite one-mark question.
```

## How three still coils make a spinning field

Put three identical coils on the stator, their axes **120° apart in space**. Feed them with three currents that are **120° apart in time**. Each coil makes an mmf that only pulses up and down along its own axis. None of them moves.

Now add them as vectors at a few instants (see the drawing):

- At $\omega t = 0°$, phase A is at its peak. B and C are each at minus half. Added up, the resultant points along **axis A**.
- At $\omega t = 60°$, the resultant points **60° further round**.
- At $\omega t = 120°$, it points along **axis B**.

![Adding the three phase mmfs at three instants](fig:em6-rotating-field)

The resultant keeps the **same length** at every instant, and it turns through the **same angle as $\omega t$**. So it is a field of constant size, rotating smoothly. For a 2-pole winding it makes one full turn per cycle of the supply.

```formula
Resultant field of a balanced 3-phase winding:
$$B_{net} = \frac{3}{2}B_m \quad\text{(constant)}$$
It rotates at the **synchronous speed**
$$\fx{N_s = \frac{120f}{P}}\ \text{rpm}$$
$f$ = supply frequency, $P$ = number of poles.
```

Why does $P$ come in? With more poles, the field only has to move from one pole pair to the next in each cycle, so it covers a smaller part of the circle per cycle. Twice the poles means half the speed.

```example Worked example 1: synchronous speeds at 50 Hz
Find the synchronous speed of 2, 4, 6 and 8 pole motors on a $\given{50\ \text{Hz}}$ supply.
:::given $f = 50$ Hz
:::find $N_s$ for each pole number
:::step $\fx{N_s = 120f/P}$. First work out $120f$.
$120 \times 50 = 6000$
:::step 2 poles
$6000 \div 2 = 3000$ rpm
:::step 4 poles
$6000 \div 4 = 1500$ rpm
:::step 6 poles
$6000 \div 6 = 1000$ rpm
:::step 8 poles
$6000 \div 8 = 750$ rpm
:::answer $\ans{3000,\ 1500,\ 1000,\ 750\ \text{rpm}}$. Learn these by heart; half the numericals start here.
```

```remember
**Reading a nameplate backwards:** an induction motor always runs a little **below** $N_s$. So a motor marked 1440 rpm on 50 Hz must be a **4-pole** motor ($N_s = 1500$). A motor marked 960 rpm is **6-pole** ($N_s = 1000$). Pick the synchronous speed just above the running speed.
```

## Reversing the direction

The field turns in the order in which the phases reach their peaks: A, then B, then C. Swap **any two** supply lines and the order becomes A, C, B, so the field (and the motor) turns the other way.

```watchout
B-C-A and C-A-B are the **same** sequence as A-B-C (just started at a different point). Only swapping two lines reverses the motor. Shifting all three round by one place changes nothing.
```

## Why the rotor turns

1. The rotating field sweeps past the rotor conductors and **induces an emf** in them (Faraday).
2. The rotor circuit is closed (end rings or external resistance), so **current flows**.
3. A current-carrying conductor in a magnetic field feels a **force**, so there is **torque**.
4. By **Lenz's law**, the rotor tries to reduce the cause, the relative motion. So it **chases the field** in the same direction.

The rotor can never catch the field. At $N_s$ there would be no relative motion, so no emf, no current and no torque. The rotor always lags a little behind. That small difference is called **slip**, and the next topic is all about it.

```remember
**Stator and rotor fields always turn together.** The rotor currents make their own field. Relative to the rotor it turns at $sN_s$, and the rotor itself turns at $(1-s)N_s$. Add them: $sN_s + (1-s)N_s = N_s$. So, seen from the stator, the **rotor field also turns at $N_s$**, locked to the stator field. That is why the torque is steady and not pulsating.
```

```example Worked example 2: rotor flux speed for a stationary observer
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ motor runs at slip $\given{0.02}$. Find the speed of the rotor flux in mechanical rad/s, as seen by someone standing on the stator.
:::given $P = 4$, $f = 50$ Hz, $s = 0.02$
:::find rotor flux speed in space
:::step $\fx{N_s = 120f/P}$
$6000 \div 4 = 1500$ rpm
:::step The rotor flux turns at $N_s$ in space. Convert rpm to rad/s by multiplying by $2\pi/60$.
$1500 \times 2\pi \div 60 = 157.1$ rad/s
:::answer $\ans{157\ \text{rad/s}}$. The trap answer is the rotor's own speed, $1470$ rpm $= 154$ rad/s.
```

## Space harmonics: crawling and cogging

A real winding sits in slots, so its mmf is a stepped wave, not a perfect sine. That stepped wave contains **space harmonics**: 5th, 7th, 11th, 13th and so on. Each harmonic behaves like a small extra field with $n$ times as many poles.

```formula
The $n$-th space harmonic rotates at
$$N_{s,n} = \frac{N_s}{n}$$
- $n = 6k + 1$ (7, 13, 19…): **forward**, the same way as the main field.
- $n = 6k - 1$ (5, 11, 17…): **backward**.
- Triplen harmonics (3, 9, 15…) **cancel** in a balanced 3-phase winding.
```

```example Worked example 3: seventh harmonic speed
An $\given{8\text{-pole}}$, $\given{50\ \text{Hz}}$ induction motor. Find the speed and direction of the 7th space harmonic field.
:::given $P = 8$, $f = 50$ Hz, $n = 7$
:::find $N_{s,7}$ and its direction
:::step $\fx{N_s = 120f/P}$
$6000 \div 8 = 750$ rpm
:::step $\fx{N_{s,n} = N_s/n}$
$750 \div 7 = 107.14$ rpm
:::step Direction: is 7 of the form $6k+1$ or $6k-1$?
$7 = 6(1) + 1$, so forward
:::answer $\ans{107.14\ \text{rpm, forward}}$
```

```definition
- **Crawling:** the motor settles at a **very low speed, about $N_s/7$**, and will not speed up. The forward 7th harmonic makes its own small torque curve, which puts a **dip** in the main torque–speed curve near $N_s/7$. The load torque gets trapped there. **Cause: space harmonics** (mainly the 7th).
- **Cogging (magnetic locking):** the motor **refuses to start at all**, even at full voltage. The stator and rotor teeth line up and lock magnetically. **Cause: the number of stator slots equal to (or a multiple of) the number of rotor slots.**
- **Cure for both:** **skew the rotor slots** (twist them by about one slot pitch) and choose suitable stator and rotor slot numbers. Skewing also makes the motor **quieter**, because it reduces slot harmonics.
```

```watchout
Do not mix the two up. **Crawling = runs, but too slowly** (harmonics). **Cogging = does not start** (slot numbers). Both are cured by **skewing**.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $N_s = 120f/P$. At 50 Hz: 3000, 1500, 1000, 750 rpm for 2, 4, 6, 8 poles.
- Resultant field of a 3-phase winding = $1.5 B_m$, constant, rotating at $N_s$.
- Reverse the motor: swap **any two** lines.
- Rotor field, seen from the stator, turns at $N_s$ (not at rotor speed).
- Air gap kept small → less magnetising current → **better power factor**.
- $n$-th harmonic speed $= N_s/n$; 7th forward, 5th backward, triplens cancel.
- Crawling: 7th harmonic, runs at about $N_s/7$. Cogging: equal slot numbers, will not start. Cure: **skewing**.
- Cage rotor: simple and robust. Slip-ring rotor: external resistance for **high starting torque and low starting current**.
```

**Typical GATE-style question:** *"A 3-phase induction motor runs stably at about one-seventh of its synchronous speed. This is due to…"* The answer is **crawling, caused by the 7th space harmonic.**
