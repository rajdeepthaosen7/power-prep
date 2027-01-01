A lift goes up, slows down and stops level with the floor. A train starts gently, runs fast, then brakes into the station. A fan runs at whatever speed you set. In each case a motor is being told what to do, moment by moment. The motor, the power converter that feeds it and the controller that decides how much to feed together make an **electric drive**. This note starts from one simple balance: the motor pushes the shaft one way, the load pushes it back, and whatever is left over speeds the shaft up or slows it down. Everything else in the chapter (how fast a drive starts, which loads it can carry, why it needs to brake) grows out of that balance.

## What an electric drive is
<!-- exam: apsc -->

Think of riding a bicycle up and down hills. Your legs are the motor. Your brain decides how hard to push, using what your eyes tell you about the speed and the road. The gears change how your effort reaches the wheel. An electric drive has the same parts.

![Block diagram of an electric drive: the supply feeds a power converter, the converter feeds the motor, the motor turns the load; a sensor measures speed and current and the controller sets the converter](fig:pe7-drive-block)

```definition
An **electric drive** is a system that controls the motion of a machine (its speed, torque or position) with an electric motor. Its parts:
- the **power source** (ac mains or a dc supply such as a battery);
- the **power converter** (a controlled rectifier, chopper, inverter, ac voltage controller or cycloconverter: Chapters 3 to 6), which changes the fixed supply into the voltage, current and frequency the motor needs at each moment;
- the **motor** (dc, induction or synchronous);
- the **load** (fan, pump, hoist, conveyor, train wheels), often through gears;
- the **controller** and **sensors**, which compare the actual speed and current with the wanted ones and tell the converter what to do.
```

Why use a converter at all? A motor connected straight to the mains runs at one speed only (nearly its full speed) and takes a huge current when started. The converter lets us start it gently, run it at any speed, and brake it. Before power electronics this needed rotating machines (a motor-generator set, the Ward-Leonard system) or wasteful resistors. A converter does the same job with no moving parts and very little loss.

Drives are grouped by how the motors are shared:
- **Group drive:** one motor turns a long shaft (a line shaft) that drives many machines through belts. Cheap, but if the motor fails, every machine stops, and it is hard to control each machine.
- **Individual drive:** each machine has its own motor.
- **Multi-motor drive:** one machine has several motors, each for one motion (a crane: one motor to hoist, one to move the trolley, one to travel). Modern factories use individual and multi-motor drives.

## Speed, torque and power of a shaft

A shaft turning at $N$ revolutions per minute (rpm) turns through $2\pi N$ radians per minute, so its **angular speed** in radians per second is
$$\omega = \frac{2\pi N}{60}$$
For example, 1500 rpm is $2\pi \times 1500 / 60 = 157.1$ rad/s. A quick memory: 1000 rpm $\approx$ 104.7 rad/s.

**Torque** $T$ (in newton metres, N m) is the turning effect of a force: a force $F$ at radius $r$ gives $T = Fr$.

**Power** is the rate of doing work. A force $F$ moving a point at speed $v$ does work at the rate $Fv$. On a shaft, the rim moves at $v = \omega r$, so the power is $F \times \omega r = (Fr)\omega$:

```formula
$$P = T\omega \qquad \omega = \frac{2\pi N}{60}$$
$P$ in watts, $T$ in N m, $\omega$ in rad/s. Power is positive when torque and speed have the **same** sign (the motor pushes the way the shaft turns).
```

```example Worked example 1: torque from power and speed
:::given
A motor delivers 15 kW at 1500 rpm.
:::find
Its torque.
:::idea Power is torque times how fast it turns.
:::step Speed in rad/s
$\omega = 2\pi \times 1500 / 60 = 157.1$ rad/s
:::step $T = P/\omega$
$15000 / 157.1 = 95.5$ N m
:::answer
**About 95.5 N m.** Sense check: halve the speed at the same torque and the power halves to 7.5 kW.
:::more **Pedalling uphill or on the flat:** the same power can be a hard slow push or an easy quick one.

**Wrong turns**
- 15,000/1500 = 10: rpm used as rad/s.
- 2π forgotten: 600.
- Input power in place of output ✓.

**Shortcut:** T = 9.55 P/N: 9.55 · 15,000/1500 = 95.5 ✓: or 9550 · kW/rpm.

**Numbers to keep:** 1000 rpm = 104.7 rad/s; 1500 = 157; 3000 = 314 ✓.

**On a pulley of 0.2 m radius:** 478 N: like 49 kg hanging.

**Through a 5 : 1 gear:** 300 rpm, 477 N m (ideal) ✓: power stays, torque grows.

**Why are slow motors big?** Size follows torque, not power ✓: 15 kW at 750 rpm needs twice the iron: MCQ.

**Current follows torque** as well: heat is a matter of torque: a motor held still at full torque gets as hot as at full speed, without its fan.
:::remember **T = P/ω, ω = 2πN/60.**
```

## The torque balance

**Start from Newton's law.** For a body moving in a straight line, net force = mass × acceleration: $F - F_{opp} = m\dfrac{dv}{dt}$. If the push is bigger than the opposing force, the body speeds up.

For a turning body the same law reads: **net torque = moment of inertia × angular acceleration**. The moment of inertia $J$ (kg m²) plays the part of mass: it says how hard the body is to speed up or slow down. A heavy flywheel has a large $J$; a thin spindle has a small $J$. For a solid disc of mass $m$ and radius $r$, $J = \tfrac12 mr^2$: the mass far from the centre counts most.

On a drive shaft two torques act:
- the **motor torque** $T$ (also written $T_m$ or $T_e$), pushing in the direction the motor drives;
- the **load torque** $T_L$, which includes friction and the useful load, pushing back.

```formula
**Fundamental torque equation of a drive:**
$$T - T_L = J\frac{d\omega}{dt}$$
- $T > T_L$: the left side is positive, so $d\omega/dt > 0$: the drive **accelerates**.
- $T < T_L$: it **decelerates**.
- $T = T_L$: $d\omega/dt = 0$: it runs at **steady speed**. This is the operating point.
$T - T_L$ is called the **accelerating torque** (or dynamic torque).
```

Notice what this means: in steady running the motor gives exactly the torque the load asks for, no more. To change speed, the motor must give more (to speed up) or less (to slow down) for a while.

```example Worked example 2: inertia from the starting acceleration
:::given
An electric motor, developing a starting torque of 15 N m, starts with a load torque of 7 N m on its shaft. The acceleration at start is 2 rad/s². Friction is neglected.
:::find
The moment of inertia of the system.
:::idea The load eats part of the torque; only the rest gets the mass going.
:::step Accelerating torque
$T - T_L = 15 - 7 = 8$ N m
:::step $J = (T - T_L) \div (d\omega/dt)$
$8 \div 2 = 4$
:::answer
**$J = 4$ kg m².** Using 15 N m alone would give 7.5 kg m²: the load torque does not help to accelerate, it fights it.
:::more **A bus with passengers holding the brake a little:** only what is left pushes.

**Wrong turns**
- 15/2 = 7.5.
- 22/2: added.
- rpm/s and rad/s².

**Time to 1000 rpm at this rate:** 104.7/2 = 52 s ✓: slow: a starting torque of twice the load is not generous.

**After the start** the torques change with speed: then acceleration changes: integral ✓.

**With 23 N m motor torque:** 16/4 = 4 rad/s²: 53% more torque, double acceleration ✓: surplus counts.

**When the motor is switched off:** −7/4 = −1.75 rad/s²: run-out test: measures J if the load torque is known ✓.

**GD² in old books** (kg m²): J = GD²/4 ✓.

**Like F = ma:** each quantity has its twin: J ↔ m, T ↔ F, ω ↔ v.
:::remember **J = (T − T_L)/(dω/dt).**
```

```example Worked example 3: inertia of a reversing drive
:::given
A variable speed drive rated for 1500 rpm, 40 N m is reversing under no load. A constant reversing torque of +20 N m is applied for 0.5 s, and in that time the speed changes in a straight line from −1500 rpm to +500 rpm.
:::find
The moment of inertia of the drive.
:::idea From −1500 to +500 the speed changes by 2000.
:::step No load, so the whole motor torque accelerates
$T - 0 = J\,d\omega/dt$
:::step Change of speed (from −1500 to +500 is a change of 2000 rpm, not 1500)
$500 - (-1500) = 2000$ rpm
:::step In rad/s
$2000 \times 2\pi / 60 = 209.4$ rad/s
:::step Rate of change
$209.4 \div 0.5 = 418.9$ rad/s²
:::step $J = 20 \div 418.9$
$0.0477$
:::answer
**$J \approx 0.048$ kg m².** The trap: taking only 1500 rpm as the change gives 0.064 kg m². The speed passes through zero and keeps going, and all of it counts.
:::more **A ship that must first stop before it can go back:** the way from −1500 to +500 is 2000 long.

**Wrong turns**
- 1500 or 1000 as the change.
- 40 N m: the rated value: unneeded ✓.
- rpm uncorrected: 0.005.

**Finish:** Δω = 209.4; 20 · 0.5/209.4 = 0.0477 ✓.

**Time to the zero crossing:** 0.375 s; until +1500: 0.75 s.

**Energy:** first the motor brakes: ½ · 0.0477 · 157² = 588 J come back (or burn in a resistor) ✓, then it must give new energy.

**Load torque present?** It helps to brake and hinders afterwards ✓: two different slopes: likely harder version.

**Quadrants:** II (or IV) while slowing, then I ✓.

**Constant torque = straight speed line:** the converter holds the current at its limit: this is the use of the inner current loop.
:::remember **Reversing: add both speeds.**
```

### Time to change speed

If $T$ and $T_L$ stay constant, the acceleration is constant, so the speed changes in a straight line with time. Rearranging $T - T_L = J\,\Delta\omega/\Delta t$:
$$\Delta t = \frac{J\,\Delta\omega}{T - T_L}$$
If the torques change with speed, add up small steps: $t = J\displaystyle\int \frac{d\omega}{T - T_L}$. The bigger the gap between the two torques at every speed, the shorter the time.

```example Worked example 4: how long a start takes
:::given
A drive with $J = 2$ kg m² is started against a constant load torque of 40 N m. The converter holds the motor torque at 100 N m until the speed reaches 1000 rpm.
:::find
The starting time.
:::idea The spare torque gives the time.
:::step Accelerating torque
$100 - 40 = 60$ N m
:::step Final speed in rad/s
$1000 \times 2\pi/60 = 104.7$ rad/s
:::step $\Delta t = J\Delta\omega/(T - T_L)$
$2 \times 104.7 \div 60 = 3.49$ s
:::answer
**About 3.5 s.** Sense check: with a bigger torque limit (say 160 N m) the accelerating torque doubles to 120 N m and the time halves.
:::more **A tank filled by 100 and drained by 40.**

**Wrong turns**
- 2 · 104.7/100 = 2.1.
- 1000 in the formula: 33 s.
- 140.

**Speed at each moment:** 30 rad/s²: after 1 s 286 rpm ✓.

**Energy:** kinetic 10.97 kJ; load 40 · mean 52.4 · 3.49 = 7.3 kJ ✓; motor gives 18.3 kJ = 100 · 182.8 rad ✓.

**Then the torque drops** to 40: speed stays.

**With 60 N m limit:** 10.5 s: three times ✓: overload ability of the converter (150% for 60 s) is bought for this.

**Fan load** (0 to 40 rising): quicker: mean surplus larger.

**Braking with −100:** 140 together: 1.5 s ✓: loads help to stop.

**Turns during the start:** 182.8/2π = 29.

**Current limit** in place of torque: the same at full field.
:::remember **t = JΔω/(T − T_L).**
```

This gives the rule for the **fastest** speed change: keep the motor torque at the largest value the drive allows (its current limit) all the way, then drop it to the load torque just as the final speed is reached.

<!-- paper: 2025 -->
```example Worked example 5: the fastest path on a torque-speed map
:::given
An induction motor drive can give any torque inside the rectangle O-Q-R-E (O the origin, Q the maximum torque at zero speed, R the maximum torque at the final speed, E zero torque at the final speed). The load torque line starts at F (a small torque at standstill) and rises to S, at the final speed just below R. P is a lower torque level on the torque axis. The drive must go from O (rest) to S (final speed, carrying the load).
:::find
Which path takes the shortest time: O-Q-R-S, O-P-S, O-E-S or O-F-S?
:::idea At every speed one wants the widest gap between motor and load.
:::step Acceleration at each speed
$(T - T_L)/J$: the larger the motor torque, the larger the acceleration
:::step O-Q-R-S
jump at once to maximum torque Q, accelerate at maximum torque along Q-R, then at the final speed drop to the load torque S: the gap $T - T_L$ is the largest possible at every speed
:::step The others
O-P-S uses a smaller torque; O-E-S needs speed with zero torque (impossible: it cannot accelerate at all); O-F-S follows the load line, where $T = T_L$ and the acceleration is zero
:::answer
**O-Q-R-S.** The time is $J\int d\omega/(T - T_L)$: a large gap everywhere means a short time.
:::more **The shortest way through town is where you may always drive at the limit.**

**Wrong turns**
- O-P-S: straight line looks shorter on paper ✓: but this is no map of places.
- O-E-S: speed without torque: impossible.
- O-F-S: exact balance: never moves.

**Time as area:** plot 1/(T − T_L) over ω: the area is the time ✓: small gaps cost most.

**Near S** the gap gets small (R just above S): the last part takes long ✓: real start-up curves end in a slow creep.

**What limits Q-R?** The current of the converter; the rectangle's right edge is the voltage.

**Beyond base speed:** the ceiling falls like 1/ω.

**Optimal control:** "bang-bang": full on, then full brake: the same thought for positioning: lifts, disc drives ✓.

**Comfort** says otherwise: lifts limit the jerk: S-curve.
:::remember **Largest T all the way = quickest.**
```

### Energy during a speed change

Where does the motor's energy go while the drive speeds up? Multiply the torque equation by $\omega$ and you get a power balance:
$$T\omega = T_L\omega + J\omega\frac{d\omega}{dt}$$
The last term is the rate of increase of the **kinetic energy** $\tfrac12 J\omega^2$ (its derivative with time is $J\omega\,d\omega/dt$). So:

```formula
Energy given by the motor during a speed change (losses neglected):
$$W_{motor} = \underbrace{\tfrac12 J(\omega_2^2 - \omega_1^2)}_{\text{stored in the rotating parts}} + \underbrace{\int T_L\,\omega\,dt}_{\text{work done on the load}}$$
For a constant load torque the second part is $T_L \times$ (angle turned) $= T_L \times \omega_{avg} \times t$.
```

<!-- paper: 2022 -->
```example Worked example 6: energy taken during a speed ramp
:::given
A 4-pole induction motor with inertia 0.1 kg m² drives a constant load torque of 2 N m. Its speed is raised in a straight line from 1000 rpm to 1500 rpm in 4 s. Losses in the motor are neglected.
:::find
The energy consumed by the motor during the speed change, to the nearest joule.
:::idea Two bills: speeding up the mass, and moving the load meanwhile.
:::step Speeds in rad/s
$\omega_1 = 1000 \times 2\pi/60 = 104.72$; $\omega_2 = 1500 \times 2\pi/60 = 157.08$
:::step Squares
$\omega_2^2 = 24674$; $\omega_1^2 = 10966$
:::step Kinetic energy gained, $\tfrac12 J(\omega_2^2 - \omega_1^2)$
$0.05 \times 13708 = 685.4$ J
:::step Average speed (a straight-line ramp)
$(104.72 + 157.08)/2 = 130.9$ rad/s
:::step Angle turned in 4 s
$130.9 \times 4 = 523.6$ rad
:::step Work on the load, $T_L \times$ angle
$2 \times 523.6 = 1047.2$ J
:::step Total
$685.4 + 1047.2 = 1732.6$ J
:::answer
**About 1733 J.** The number of poles is not needed: the speeds are given in rpm already. Forgetting the load work gives only 685 J.
:::more **Two bills:** one for getting faster, one for carrying the load all the way.

**Wrong turns**
- 685: only kinetic.
- 1048: only load.
- ½J(ω₂ − ω₁)²: difference squared: wrong ✓: 137 J.

**Finish:** ½ · 0.1 · (157.1² − 104.7²) = 685.4; 2 · 130.9 · 4 = 1047.2; sum 1732.6 → 1733 ✓.

**Mean speed** is right for a straight ramp and constant torque ✓.

**Motor torque:** 0.1 · 13.09 + 2 = 3.31 N m; power from 347 to 520 W: mean 433 · 4 = 1733 ✓ second way.

**What comes back when braking?** 685 minus what the load eats.

**In kWh:** 0.00048: nothing; but a lift or metro with thousands of starts: regeneration saves 30% ✓.

**Given "losses neglected":** else add I²R.
:::remember **E = ½J(ω₂² − ω₁²) + T_L·ω_avg·t.**
```

### Referring a load through gears

A motor usually runs fast and the load slow, so a gearbox sits between them. To use $T - T_L = J\,d\omega/dt$ on the motor shaft, we must replace the load's torque and inertia by **equivalent values on the motor shaft**. Let the gear ratio be $n = \omega_m/\omega_L$ (the motor turns $n$ times faster than the load) and the gear efficiency $\eta$.

- **Torque.** The load needs power $T_L\omega_L$. With efficiency $\eta$, the motor must give $T_L\omega_L/\eta$. Dividing by $\omega_m$: $T_{L,eq} = \dfrac{T_L\omega_L}{\eta\,\omega_m} = \dfrac{T_L}{n\eta}$.
- **Inertia.** The kinetic energy must be the same. $\tfrac12 J_L\omega_L^2 = \tfrac12 J_{L,eq}\omega_m^2$, so $J_{L,eq} = J_L(\omega_L/\omega_m)^2 = J_L/n^2$.

```formula
Load referred to the motor shaft (gear ratio $n = \omega_m/\omega_L$, efficiency $\eta$):
$$J_{eq} = J_m + \frac{J_L}{n^2} \qquad T_{L,eq} = \frac{T_L}{n\eta}$$
A big, heavy load behind a large gear ratio looks small to the motor.
```

```example Worked example 7: a load behind a gearbox
:::given
A motor ($J_m = 0.2$ kg m²) drives a load ($J_L = 10$ kg m², $T_L = 50$ N m) through a 10 : 1 reduction gear of efficiency 0.9 (the motor turns 10 times faster).
:::find
The total inertia and load torque seen by the motor.
:::idea Behind a gear the slow load looks light to the motor.
:::step Load inertia referred, $J_L/n^2$
$10 \div 100 = 0.1$ kg m²
:::step Total inertia
$0.2 + 0.1 = 0.3$ kg m²
:::step Load torque referred, $T_L/(n\eta)$
$50 \div (10 \times 0.9) = 5.56$ N m
:::answer
**$J_{eq} = 0.3$ kg m², $T_{L,eq} \approx 5.6$ N m.** Sense check: the 10 kg m² load counts only as 0.1 kg m², because inertia falls as the **square** of the ratio.
:::more **A long lever makes the stone light:** ten turns of the motor for one of the load.

**Wrong turns**
- J/n: 1.0: energy goes with the square ✓.
- 50/10 · 0.9 = 4.5: efficiency on the wrong side: the motor must give **more** ✓.
- J_m also divided.

**Proof:** ½J_L ω_L² = ½J_eq ω_m² ✓.

**Finish:** 0.1 + 0.2 = 0.3; 50/(10 · 0.9) = 5.56 ✓.

**When the load drives the motor (braking):** 50 · 0.9/10 = 4.5 ✓: losses then help.

**Best gear ratio for quickest acceleration:** n = √(J_L/J_m) = √50 = 7.07 ✓: both inertias equal at the motor: famous result.

**Straight moving mass m at speed v:** J_eq = m(v/ω)² ✓: lift, train.

**Effect:** behind gears mostly the motor's own inertia counts.
:::remember **J/n², T/(nη).**
```

## What the load asks for: load torque types

Different machines resist motion in different ways. Plot load torque against speed and four shapes appear. Each comes from a simple physical reason.

![Load torque against speed: constant (hoist, conveyor), proportional to speed (viscous friction), proportional to speed squared (fan, pump) and inversely proportional to speed (constant power: winder, lathe)](fig:pe7-loads)

| Load | Torque vs speed | Why | Power $P = T\omega$ |
|---|---|---|---|
| Hoist, crane, conveyor | constant | the weight (or the work per turn) does not depend on speed | $\propto \omega$ |
| Viscous friction; a dc generator feeding a fixed resistor | $T \propto \omega$ | the drag (or the generated current) grows with speed | $\propto \omega^2$ |
| Fan, blower, centrifugal pump, ship propeller | $T \propto \omega^2$ | each blade throws air or water: the mass moved per second $\propto \omega$, and the speed given to it $\propto \omega$ | $\propto \omega^3$ |
| Coiler, winder, lathe, paper reel | $T \propto 1/\omega$ | the material must be wound at a fixed surface speed and tension: the power is fixed | constant |

Two more effects add to every load: **Coulomb friction** (a constant dry friction once moving) and **stiction** (a little extra friction at standstill, which the motor must beat to start).

**Active and passive loads.** A **passive** load always opposes motion (friction, a fan, a lathe cut): its torque reverses when the direction reverses. An **active** load comes from gravity or a spring: a hoist's load pulls downwards whichever way the hook moves. An active load can **drive the motor**, for example while lowering. That is why a hoist drive must be able to brake.

```example Worked example 8: the constant-power curve
:::given
An electric motor with constant output power.
:::find
The shape of its torque-speed characteristic.
:::idea The product stays the same, so one falls as the other rises.
:::step Constant power
$T\omega = P$, a constant
:::step So
$T = P/\omega$: torque falls as speed rises, and torque × speed stays fixed
:::answer
**A rectangular hyperbola.** (A dc series motor, and a dc motor with field weakening, come close to it.)
:::more **A fixed salary:** more hours or higher hourly pay, never both.

**Wrong turns**
- Straight falling line.
- Parabola: a fan.
- Constant: hoist.

**Four typical loads**

| load | torque | power |
|---|---|---|
| hoist, conveyor | constant | ~ ω |
| fan, pump | ω² | ω³ |
| friction (viscous) | ω | ω² |
| winder, lathe, traction at speed | 1/ω | constant |

✓ the table to know.

**Example:** car gears try to follow this hyperbola with five steps ✓; electric motor above base speed does it by itself.

**Winder:** paper with constant pull and speed: roll grows, turns slower, torque grows ✓.

**At ω → 0** torque would be endless: so all real curves are cut by a torque limit.

**dc series motor:** T ~ 1/ω²: a bit steeper.
:::remember **T = P/ω: hyperbola.**
```

```example Worked example 9: fan power at reduced speed
:::given
A fan takes 8 kW at its full speed.
:::find
Its power at half speed.
:::idea A fan at half speed needs a quarter of the torque, and at half the speed.
:::step Torque of a fan
$T \propto \omega^2$, so at half speed the torque is $\tfrac14$
:::step Power $= T\omega$
$\tfrac14 \times \tfrac12 = \tfrac18$ of full power
:::answer
**1 kW.** This cube law is why slowing fans and pumps with a drive (instead of throttling them with a valve) saves so much energy.
:::more **Walk at half pace against the wind:** the wind is only a quarter as strong, and you meet half as much of it.

**Wrong turns**
- 4 kW, 2 kW.
- Cube of 2 wrongly: 8/6.

**At 80% speed:** 51% of the power ✓: the realistic number: 20% less air, half the bill.

**Saving in a year:** 8 kW, 6000 h, 80% speed: 23,400 kWh: about 1.6 lakh rupees at ₹7 ✓: pays a drive in one to two years.

**With a throttle valve** instead: power falls only to about 85 to 90% ✓: that is the comparison.

**Affinity laws:** flow ~ N, pressure ~ N², power ~ N³ ✓ asked in power plants as well.

**Limit:** pump that must lift water to a height: below some speed no flow at all: law fails ✓.

**Drive's own loss** 3 to 5%.
:::remember **P ∝ N³: ⅛.**
```

## The four quadrants of operation

Draw motor torque $T$ on the horizontal axis and speed $\omega$ on the vertical axis. Take "forward" (for example, hoisting up) as positive speed. A drive can work in any of the four quarters (quadrants) of this plane.

![The four quadrants on the speed-torque plane: I forward motoring, II forward braking, III reverse motoring, IV reverse braking; a hoist raises in I and lowers a heavy load in IV](fig:pe7-quad)

The power out of the motor is $P = T\omega$:
- If $T$ and $\omega$ have the **same** sign, $P > 0$: the motor pushes the way it turns. It takes electrical power in and gives mechanical power out. This is **motoring**.
- If they have **opposite** signs, $P < 0$: the motor pushes against the way it turns. Mechanical power comes in from the load (its stored energy, or gravity) and the motor works as a generator. This is **braking**.

```remember
| Quadrant | Speed | Torque | Power | Mode | Example |
|---|---|---|---|---|---|
| I | + | + | + | forward motoring | hoist raising a load; train driving forward |
| II | + | − | − | forward braking | train braking while moving forward |
| III | − | − | + | reverse motoring | hoist driving an empty hook down against friction |
| IV | − | + | − | reverse braking | hoist **lowering** a heavy load: the load pulls down, the motor holds back upwards |
```

The hoist is the classic case. Raising: the motor turns forward and pushes up (quadrant I). Lowering a heavy load slowly: the motor turns backward (down) but still pushes upward to hold the load back, so it works as a generator (quadrant IV). A converter for such a drive must allow power to flow back from the motor.

```example Worked example 10: which quadrant
:::given
(a) A crane lowers a heavy load at a steady speed. (b) An electric train coasts down a slope while its motors hold the speed down.
:::find
The quadrant of each, taking hoisting up and forward travel as positive speed.
:::idea Ask two things: which way does it turn, and which way does the motor push?
:::step (a)
speed downward (−); motor torque upward to hold the load (+); signs opposite, so braking
:::step (b)
speed forward (+); motor torque backward (−); braking
:::answer
**(a) Quadrant IV (reverse braking); (b) quadrant II (forward braking).** In both, the energy can be sent back to the supply (regenerative braking) if the converter allows it.
:::more **Holding a heavy bucket on the way down:** the arm pulls up, the hand goes down.

**Wrong turns**
- (a) quadrant III: motor pushes down: only for an empty light hook ✓.
- "Crane lowering: motor off."

**The map**

| | ω + | ω − |
|---|---|---|
| T + | I motoring forward | IV braking backward |
| T − | II braking forward | III motoring backward |

✓ (with torque up and speed to the right the numbers II and IV change places: read the axes ✓).

**Power = T · ω:** minus = back to the supply.

**Lift with counterweight:** full car up: I; empty car up: II ✓ surprising: the counterweight pulls.

**Which converters?** One full bridge: I and IV; dual: all.

**Electric car downhill:** II: charges the battery.
:::remember **I drives, II brakes forward, III drives back, IV brakes backward.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC takes the torque balance as a quick numerical and the rest as one-liners:
- $J$ from the starting torque, the load torque and the acceleration (APGCL 2023, the same as GATE 2005);
- which converter gives four-quadrant operation (Converter-fed dc drives note);
- the load types: fan and pump torque $\propto$ speed², constant power = rectangular hyperbola; and which quadrant is braking.

```remember
- $T - T_L = J\,d\omega/dt$; $P = T\omega$; $\omega = 2\pi N/60$.
- Fan/pump: $T \propto \omega^2$, $P \propto \omega^3$. Hoist: constant $T$. Winder: constant $P$ (hyperbola).
- Quadrants I and III motoring, II and IV braking. Hoist lowering a heavy load: IV.
- Referred to the motor: $J_L/n^2$ and $T_L/(n\eta)$.
```

### What GATE asks
<!-- exam: gate -->

GATE asks the dynamics as numericals:
- the inertia from a speed reversal (2004): count the whole speed change through zero;
- the energy taken while speeding up against a load (2022): kinetic energy plus load work;
- the fastest path on a torque-speed map (2025): keep the torque at its limit;
- the constant-power curve (2001).

```watchout
- Convert rpm to rad/s before using $J$, energy or power.
- A reversal from $-N_1$ to $+N_2$ is a change of $N_1 + N_2$.
- The load torque opposes acceleration: use $T - T_L$, not $T$.
- Energy during a ramp has two parts: the change in $\tfrac12J\omega^2$ and the work on the load.
```
