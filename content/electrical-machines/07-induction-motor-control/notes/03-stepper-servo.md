## A motor that counts

Open an old printer. One small motor moves the paper forward by exactly one line, stops, waits, and moves it again. Nobody measures the paper. Nobody checks the position. The electronics just send a number of pulses, and the motor turns by that number of small steps.

Try this with an ordinary motor. Switch it on for a short moment and it turns *some* angle: more if the load is light, less if it is heavy, and it rolls on after you switch off. To stop it at an exact place you need a sensor, a controller and a brake.

So the first need was a motor that turns by a **fixed angle for each pulse**. That is the **stepper motor**. Its limit (it can lose a step without knowing it) brings the **servomotor**. And the wish to get rid of carbon brushes brings the **brushless DC motor**. This lesson takes them in this order.

## How one step happens

Hold an iron nail near a magnet. The nail turns until it points at the magnet, and then it stays. It wants the shortest, easiest path for the flux. This is called the least **reluctance** (reluctance is the opposition of a path to flux, from Chapter 1). A stepper motor uses only this.

Take a stator with 6 poles. Opposite poles carry one coil together, so there are 3 coils: A, B and C. These are the **phases**. The rotor is plain iron with 4 teeth: no winding, no magnet.

![Phase A, then B, then C is switched on. The red dot marks one rotor tooth. Each time the nearest teeth pull in line, and the rotor turns by 30 degrees.](fig:em7-step-vr)

1. **A on.** Two rotor teeth stand in line with the poles A. The rotor rests there. Now look at the other two teeth: the poles B are **not** opposite any tooth.
2. **A off, B on.** The teeth nearest to the poles B are only 30° away. They are pulled in line. The rotor turns by 30° and stops.
3. **B off, C on.** Again the nearest teeth are 30° away. Another 30°.
4. Then A again, and so on.

Look at the red dot and at the glowing poles: the poles are switched on **clockwise**, but the rotor turns **anticlockwise**. That is normal for this rotor, because the nearest tooth lies on the other side. To reverse the motor, reverse the order: A, C, B.

> The whole trick is that the number of stator poles and the number of rotor teeth are **different**. If both had 6, then with A on, all teeth would be in line with all poles. Switch on B: it is already in line, and nothing moves.

## The step angle

Let $m$ be the number of phases and $N_r$ the number of rotor teeth.

The angle from one rotor tooth to the next is the **tooth pitch**:

$$\text{tooth pitch} = \frac{360°}{N_r}$$

Now switch on A, B, C and then A once more. That is $m$ steps. After them A is on again, and a tooth stands in line with A again. But it is the **next** tooth. So in $m$ steps the rotor has moved by exactly one tooth pitch. One step is the $m$-th part of it:

$$\beta = \frac{360°}{m\,N_r}$$

Check with the picture: $m = 3$ and $N_r = 4$, so $\beta = 360 \div 12 = 30°$ ✓.

```formula
$$\fx{\beta = \frac{360°}{m\,N_r}}\qquad \text{steps in one turn} = \frac{360°}{\beta} = m\,N_r$$
$\beta$ is the step angle, $m$ the number of phases (or stacks), $N_r$ the number of rotor teeth.
```

**More stacks instead of more poles.** In a **multi-stack** motor, several short motors sit on one shaft, one for each phase. Stator and rotor of each stack have the **same** number of teeth, but the stacks are turned against each other by $1/m$ of a tooth pitch. The step is the same formula, with $m$ = number of stacks.

**Speed.** If $f$ pulses come in one second, the rotor turns $f\beta$ degrees in one second. One turn is 360°, one minute is 60 s:

$$N = \frac{f\,\beta}{360}\times60 = \frac{f\,\beta}{6}\ \text{rpm}$$

Only the pulse rate sets the speed. The voltage and the load do not, as long as the motor can follow.

```example Worked example 1: teeth and speed
A 4-phase stepper motor has a step of $\given{1.8°}$. (a) How many rotor teeth does it have? (b) It gets $\given{500\ \text{pulses/s}}$. What is its speed?
:::given $\beta = 1.8°$, $m = 4$, $f = 500$ pulses/s
:::find $\find{N_r}$, $\find{N}$
:::idea Four steps carry the rotor on by one tooth. And the speed is only counting: how many steps in one second, how many steps in one turn.
:::step One tooth pitch $= m\beta$
$4 \times 1.8 = 7.2°$
:::step Teeth $= 360° \div$ tooth pitch
$360 \div 7.2 = 50$
:::step Steps in one turn $= 360° \div \beta$
$360 \div 1.8 = 200$
:::step Turns in one second
$500 \div 200 = 2.5$
:::step Turns in one minute
$2.5 \times 60 = 150$ rpm
:::answer $\ans{N_r = 50\ \text{teeth},\ N = 150\ \text{rpm}}$. Sense check: $f\beta/6 = 500\times1.8\div6 = 150$ ✓.
:::more **A clock that ticks:** 200 ticks make one round.

**Wrong turns**
- 360/1.8 = 200 teeth: these are steps.
- 500 · 1.8 = 900 rpm: degrees per second.
- 4 phases counted twice.

**From teeth to step:** β = 360/(m · N_r) ✓.

**Half stepping:** 0.9°, 400 per turn: at 500 pulses 75 rpm; **microstepping** 1/16: 3200 ✓ 3D printers.

**A printer example:** belt pulley 40 mm per turn: 0.2 mm per full step ✓ position without a sensor: that is the whole charm: open loop.

**What can go wrong?** Too fast or too heavily loaded: loses steps and nobody notices. "Pull-in" rate: can start at once; "pull-out" rate: can be reached by ramping ✓ definitions asked.

**Reversal:** order of the phases turned round.

**At rest** it holds with current: holding torque; permanent magnet types hold a little even without: detent torque ✓.
:::remember **1.8° = 200 steps for one turn.** The most common stepper of all.
```

```example Worked example 2: a multi-stack motor
A stepper motor has $\given{4\ \text{stacks}}$ with $\given{18\ \text{teeth}}$ on each stator and rotor. Find the step angle, and the number of pulses for a quarter turn.
:::given $m = 4$, $N_r = 18$
:::find $\find{\beta}$, pulses for 90°
:::idea Each stack is shifted by a quarter of a tooth pitch. One pulse moves the rotor by this quarter.
:::step Tooth pitch
$360 \div 18 = 20°$
:::step One step
$20 \div 4 = 5°$
:::step Pulses for a quarter turn
$90 \div 5 = 18$
:::answer $\ans{\beta = 5°,\ 18\ \text{pulses}}$. The trap is to stop at 20°, which is the whole pitch.
:::more **Four combs, each shifted a little:** the rotor clicks from one to the next.

**Wrong turns**
- 20°.
- 360/(4 + 18).
- 90/20.

**Whole turn:** 72 pulses ✓; at 300 pulses per second 4.17 turns/s = 250 rpm.

**Single-stack type instead:** stator and rotor with different tooth numbers: β = |N_s − N_r|/(N_s N_r) · 360: e.g. 8 and 6: 15° ✓ second formula of the topic.

**Multi-stack** needs equal teeth on stator and rotor ✓ recognise it by that.

**More stacks:** finer: 5 stacks: 4°.

**Direction:** order of the stacks A-B-C-D or D-C-B-A.

**Compare with a servo:** servo = motor + sensor + controller: never loses its place, quicker, dearer. AC servo: two-phase with thin drag-cup rotor and high resistance (straight torque-speed line) ✓ MCQ: "why high rotor resistance?" → negative slope everywhere, no single phasing.
:::remember **Pitch first, then divide by the stacks.**
```

## Three kinds of stepper motor

The iron-tooth rotor has a weak point: switch off the current and nothing holds it. A push on the shaft and the position is gone. Put a **magnet** in the rotor and it is held even without current. But a small rotor has no room for many magnet poles, so its steps are large. The third kind joins both ideas: a magnet inside, with toothed iron caps on its two ends. It has fine steps **and** it holds.

| Kind | Rotor | Step | Without current |
|---|---|---|---|
| **Variable reluctance** (VR) | plain iron teeth, no magnet | small to medium | turns freely |
| **Permanent magnet** (PM) | magnet poles | large (such as 90°, 45°, 7.5°) | held a little |
| **Hybrid** | magnet with toothed iron caps | very small (1.8°) | held a little |

With a magnet rotor the **direction** of the current matters as well, because N pulls S but pushes N. So in a **bipolar** motor each coil is used in both directions. Two coils then give four different states: A+, B+, A−, B−. That is why a **2-phase bipolar** motor with 50 teeth makes $4 \times 50 = 200$ steps in a turn, the same 1.8° as a 4-phase one.

**Finer steps.** Switch on A, then A **and** B together, then B: the rotor stops in between too. This is **half-stepping**. If the two currents are changed in many small parts, it is called **microstepping**: the motion gets smooth and quiet.

## Four torques with strange names

Think of a man with a heavy bag.

- He stands still and holds it with all his strength: **holding torque**. The current is on, the rotor stands. It is the largest load torque that the standing motor can bear before it slips away from its position.
- He sleeps, and the bag only hangs on his arm: **detent torque**. No current. Only the magnet of the rotor holds a little. You feel it as small clicks when you turn the shaft by hand. (A VR motor has no magnet, so it has practically none.)

![Torque against the rotor angle: large with current, small without. At the step position the torque is zero; push the rotor away and it is pulled back.](fig:em7-step-static)

- He walks steadily. How heavy may the bag be, so that he does not fall behind? **Pull-out torque**: the largest load that the *running* motor can carry without losing a step.
- He must start from rest and be in the right rhythm at once. Part of his strength goes into getting himself moving. **Pull-in torque**: the largest load with which the motor can *start* in step with the pulses. So it is smaller than the pull-out torque.

![Pull-in and pull-out torque fall as the pulses come faster](fig:em7-step-speed)

Why do both fall at high speed? A coil has inductance, so its current needs time to rise. When the pulses come very fast, the next one arrives before the current is full. Less current, less torque.

In the green area the motor can start, stop and reverse at once without losing a step. In the orange area it can run, but one must first start slowly and then raise the pulse rate step by step (this is called **ramping**).

```remember
**Holding > pull-out > pull-in > detent.**
Holding: standing, **with** current. Detent: standing, **without** current. Both are **maximum** values of the static torque.
```

```watchout
A stepper runs **open loop**: nobody looks whether the step was really made. If the load is too heavy for one moment, a step is lost, and every position after it is wrong. That is the price for needing no sensor.
```

## The two-phase servomotor

Turning an antenna, a valve or the rudder of a ship needs more: the motor must follow a changing order, correct itself when the wind pushes, and not swing round the target. Here a sensor measures the position, and an amplifier gives a voltage that depends on the **error** (wanted position minus real position). A motor for such a loop is called a **servomotor**.

The AC servomotor is a small induction motor with two windings 90° apart. One (the **reference** winding) has a fixed voltage. The other (the **control** winding) gets the error voltage. No error, no control voltage, no torque.

What must its torque curve look like? Two wishes:

1. **Large torque at standstill**, so that it moves at once.
2. **Torque that falls steadily as the speed rises.** Then more speed means less push, which works like friction. This calms the loop.

An ordinary induction motor fails in the second wish. From lesson 3 of Chapter 6: the maximum torque comes at the slip

$$s_{max} = \frac{R}{X}$$

where $R$ is the rotor resistance and $X$ the rotor reactance at standstill. With a small $R$ the peak lies near synchronous speed. Up to the peak, more speed gives **more** torque: the motor pushes itself on, and the loop starts to swing.

The cure: make $R$ so large that $s_{max}$ is 1 or more. Then the peak lies at standstill or even beyond it, and over the whole range the curve only falls, nearly in a straight line.

![A normal rotor has its peak near synchronous speed; the servomotor's curve only falls](fig:em7-servo)

```formula
Servomotor: $R \ge X$, so $\fx{\dfrac{X}{R}}$ is **small** (an ordinary induction motor has a large $X/R$).
```

The rotor is also made thin and light (small inertia), so that it can start and stop quickly. In the **drag-cup** type only a thin aluminium cup turns, while the iron core inside it stands still.

The price is a large rotor loss, so the efficiency is poor. But these motors are tiny, a few watts, and nobody minds.

## The brushless DC motor

A DC motor has a pleasant, easy control: more voltage, more speed. But its brushes wear, spark and make dust. What do brushes really do? They switch the current from coil to coil, so that the torque always pushes the same way.

So: turn the motor inside out. Put the **coils on the stator** and a **permanent magnet on the rotor**. Now the coils stand still and need no brushes. A small sensor (a **Hall sensor**, or a measurement of the back emf) tells where the magnet is, and transistors switch on the right coils. The electronics do the work of the commutator.

![A brushless DC motor: the sensor tells the switches where the magnet is](fig:em7-bldc)

- No brushes: long life, no sparks, little noise. It can be used where a spark would be dangerous.
- The copper loss is in the stator, at the outside, where it is easily cooled.
- In use: computer fans, ceiling fans of the 28 W kind, drones, electric scooters.

```watchout
"Which motor **definitely** has a permanent magnet on the rotor?" The brushless DC motor. A stepper **may** have one (PM, hybrid) or may not (VR). A reluctance motor has bare iron. A DC commutator motor has a wound rotor.
```

It is also not the same as a stepper. The stepper is told *go to the next position* and nobody checks. In the brushless motor the rotor itself says when the next coil is to be switched, so it can never fall out of step.

## Which motor for which job

| Job | Motor | Why |
|---|---|---|
| Printer, plotter, 3-D printer, disc drive head | stepper | exact position by counting pulses, no sensor |
| Antenna, robot arm, valve in a control loop | servomotor | fast, no overshoot, corrects itself |
| Computer fan, drone, e-scooter | brushless DC | long life, high efficiency, easy speed control |
| Electric clock, timer | reluctance or hysteresis motor | exactly synchronous speed |
| Small table fan, hair dryer blower | shaded pole | cheapest, no capacitor (lesson 4 of Chapter 6) |

## How the exam asks it

```remember
- Step angle $= 360° \div (m N_r)$; steps per turn $= m N_r$; **1.8° → 200 steps, 50 teeth** (4 phases).
- Multi-stack: tooth pitch ÷ number of stacks.
- Speed in rpm $=$ pulses per second × step angle ÷ 6.
- Holding (current on) is the largest torque; detent (current off) the smallest.
- Servomotor: high $R$, low $X/R$, falling torque line.
- Permanent-magnet rotor for sure: brushless DC motor.
```

**Typical question:** *"A 1.8° stepper gets 100 steps per second. Its speed is…"* 200 steps make one turn, so 100 steps are half a turn in one second: **30 rpm**. The quick way in the head: the pulses for one turn first, then count.
