## Two knobs, two jobs

A generator on the grid has only two things you can change from the control room: the **turbine steam (or water) valve** and the **field current**. Many students think raising the field current makes the generator deliver more power. It does not. This topic is about which knob does what, and it is asked in almost every paper.

```remember
On an infinite bus:
- **Real power (MW)** is set only by the **mechanical** side: the turbine input for a generator, the shaft load for a motor.
- **Field current** changes only the **reactive power (MVAr)**, and with it the current, the power factor and the load angle.
```

## What happens when you change the field current

Hold the turbine power constant and slowly raise the field current. The power $P = \dfrac{EV}{X_s}\sin\delta$ cannot change, so $E\sin\delta$ stays constant. In the phasor diagram, the tip of $E$ slides along a **horizontal line**. Real current $I\cos\phi$ also stays constant, so the tip of $I$ slides along a **vertical line**.

![Changing excitation at constant power](fig:em9-excitation-locus)

Follow the three colours:
- **Under-excited** (blue): small $E$, large $\delta$, current **leads** $V$. The generator **absorbs** reactive power from the grid.
- **Normal excitation** (green): the current is in phase with $V$, **unity pf**, and the current is the smallest it can be.
- **Over-excited** (red): large $E$, small $\delta$, current **lags** $V$. The generator **supplies** reactive power to the grid.

```remember
| | Under-excited ($E\cos\delta < V$) | Normal | Over-excited ($E\cos\delta > V$) |
|---|---|---|---|
| **Generator** | absorbs VAr, **leading** pf | unity pf | supplies VAr, **lagging** pf |
| **Motor** | draws **lagging** current, absorbs VAr | unity pf | draws **leading** current, supplies VAr |
```

A neat way to remember it: **over-excitation always means the machine gives out VArs**, whether it is a generator or a motor. A generator giving out VArs shows a lagging current (like supplying an inductive load); a motor giving out VArs draws a leading current (it looks like a capacitor to the grid).

```example Worked example 1: raising the field of a generator at unity pf (GATE type)
A generator delivers $\given{50\ \text{MW}}$ at $\given{unity\ pf}$ to an infinite bus. The field current is increased, with the turbine power unchanged. What happens to the stator current, power factor and load angle?
:::given $P = 50$ MW constant, upf, field raised
:::find effect on $I$, pf, $\delta$
:::step $P$ constant, so $E\sin\delta$ constant. $E$ rises.
$\delta$ **decreases**
:::step The machine is now over-excited, so it supplies VAr
pf becomes **lagging**
:::step A reactive part is added to the same real current
stator current **increases**
:::answer $\ans{\text{Current rises, pf becomes lagging, load angle falls}}$
```

```example Worked example 2: motor current at 0.5 leading pf (GATE type)
A synchronous motor draws $\given{200\ \text{A}}$ at unity pf at rated load. The excitation is raised until the pf is $\given{0.5\ \text{leading}}$, with the same load and voltage. Find the new line current.
:::given $I_1 = 200$ A, $\cos\phi_1 = 1$, $\cos\phi_2 = 0.5$
:::find $I_2$
:::step Load and voltage are unchanged, so the real power, and $\fx{I\cos\phi}$, stay the same.
$200 \times 1 = I_2 \times 0.5$
:::step Solve
$I_2 = 200 \div 0.5 = 400$ A
:::answer $\ans{400\ \text{A}}$, double the current for the same load.
```

```formula
At constant load and voltage:
$$\fx{I_2 = I_1\,\frac{\cos\phi_1}{\cos\phi_2}}$$
```

## V-curves

Plot the armature current of a synchronous motor against its field current, at constant load. The result looks like a **V**.

![V-curves of a synchronous motor](fig:em9-v-curves)

```definition
**V-curve:** armature current against field current at constant load. The **lowest point** of each V is at **unity power factor**. To the left the motor is under-excited (lagging pf); to the right, over-excited (leading pf).
- Joining the lowest points of curves for different loads gives the **unity-pf line**. It leans to the **right**: a bigger load needs a little more field current for unity pf.
- Plotting **power factor** against field current gives **inverted-V curves**, with the peak (pf = 1) at the same field current.
```

```watchout
**A salient-pole motor at no load** (a GATE question): reduce its field current to zero and then increase it in the **reverse** direction. The motor keeps running on its **reluctance torque**, but it becomes more and more under-excited, so the armature current keeps **increasing**. When the reversed field grows too strong for the reluctance torque, the rotor **slips by one pole** (180° electrical). The reversed field now acts like normal excitation again, so the current **falls steeply**. Answer: **first increases, then decreases steeply**.
```

## The synchronous condenser

An **over-excited synchronous motor running with no mechanical load** draws a **leading current** and behaves like a large, adjustable capacitor. This is a **synchronous condenser** (synchronous compensator).

```remember
- It gives **smooth, continuous** control of reactive power: raise the field to supply more VAr, lower it to absorb VAr (when under-excited it acts like a reactor).
- Used at **receiving-end substations** to hold the voltage and improve the power factor of long lines.
- Unlike a capacitor bank, its output does **not** fall with the square of the voltage, and it adds inertia and short-circuit strength to the system.
```

```example Worked example 3: sizing a synchronous condenser
A factory takes $\given{800\ \text{kW}}$ at $\given{0.8\ \text{pf lagging}}$. A synchronous condenser is to raise the pf to $\given{0.95\ \text{lagging}}$. Find the leading kVAr it must supply (ignore its losses).
:::given $P = 800$ kW, $\cos\phi_1 = 0.8$, $\cos\phi_2 = 0.95$
:::find condenser kVAr
:::step Present reactive power $\fx{Q_1 = P\tan\phi_1}$; $\tan\phi_1 = 0.75$
$800 \times 0.75 = 600$ kVAr
:::step Target $\fx{Q_2 = P\tan\phi_2}$; $\tan\phi_2 = 0.329$
$800 \times 0.329 = 263$ kVAr
:::step Condenser supplies the difference
$600 - 263 = 337$ kVAr
:::answer $\ans{\approx 337\ \text{kVAr}}$ leading
```

## Connecting a generator to the grid: synchronising

Before the breaker closes, the incoming machine must match the grid exactly. Close it out of step and the voltage difference drives a huge current that can twist the shaft.

```remember
**Conditions for synchronising:**
1. Equal **voltage** (rms).
2. Equal **frequency**.
3. Same **phase sequence**.
4. Voltages **in phase** at the instant the breaker closes.
The machine ratings do **not** need to be equal.

**Instruments:** voltmeters, frequency meters and a **synchroscope**, or the older **three-lamp method** (dark-lamp or bright-lamp). In the dark-lamp method, all three lamps go dark together when the voltages are in phase; if they flicker one after another, the **phase sequence is wrong**.
```

In practice the incoming machine is run **very slightly faster** than the grid, so that once connected it picks up a little load instead of motoring.

## Sharing load between parallel machines

```remember
- To change the **real power** a machine carries → change its **prime mover** input (the governor setting).
- To change its **reactive power** share → change its **excitation**.
- Machines share real power according to their **governor droop**: the less droop, the bigger the share of any load change.
```

```example Worked example 4: governor droop
A $\given{100\ \text{MW}}$ generator has a governor droop of $\given{4\ \%}$. The grid frequency falls from $\given{50}$ to $\given{49.8\ \text{Hz}}$. How much extra power does the governor make it pick up?
:::given rating 100 MW, droop 4 %, $\Delta f = 0.2$ Hz
:::find $\Delta P$
:::step Frequency change as a fraction of rated
$0.2 \div 50 = 0.004$
:::step A 4 % droop means full rated power for a 4 % (0.04) fall. Fraction of rated power picked up
$0.004 \div 0.04 = 0.1$
:::step Times rating
$0.1 \times 100 = 10$ MW
:::answer $\ans{10\ \text{MW}}$ more output
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- On an infinite bus, the field current changes **reactive power, current, pf and $\delta$**, but **not real power**.
- Over-excited generator: lagging pf, supplies VAr. Over-excited motor: **leading** pf, $E > V$.
- Raising field at constant load: $\delta$ falls.
- $I\cos\phi$ constant at constant load: $I_2 = I_1\cos\phi_1/\cos\phi_2$.
- V-curve minimum = **unity pf**. Inverted V for pf.
- Synchronous condenser = over-excited motor on no load.
- Synchronising: equal **V**, equal **f**, same **phase sequence**, **in phase**. Rating need not match. Instrument: **synchroscope**.
- Real power share ← governor; reactive share ← excitation.
```

**Typical GATE-style question:** *"If the excitation of an alternator on infinite bus-bars is changed, which quantity alters?"* The answer is the **reactive power (and the power factor and current)**, not the real power.
