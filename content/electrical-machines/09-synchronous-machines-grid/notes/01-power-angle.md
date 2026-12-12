## Connected to the grid: the infinite bus

A generator in a power station never works alone. It is tied to the grid, where hundreds of other generators hold the voltage and frequency. Compared with one machine, the grid is so big that nothing the machine does can change its voltage or frequency. We call such a supply an **infinite bus**: fixed $V$, fixed $f$.

This changes how you must think. On its own, an alternator's speed sets the frequency. On the grid, the **frequency is fixed** and the machine is held at synchronous speed by the grid itself. So what happens when the turbine pushes harder? The machine cannot speed up. Instead, its rotor **moves a little ahead** of where it was, and power flows out. That small shift is the **load angle**.

## The load angle

```definition
**Load (torque, power) angle $\delta$:** the angle between the excitation emf $E$ (which belongs to the rotor poles) and the terminal voltage $V$ (which belongs to the stator field, locked to the grid).
- In a **generator**, the rotor runs **ahead**: $E$ **leads** $V$.
- In a **motor**, the rotor falls **behind**: $E$ **lags** $V$.
Electrical angle $= \dfrac{P}{2}\times$ mechanical angle.
```

![Phasors of a generator and a motor on the grid](fig:em9-gen-motor)

Think of the rotor and the stator field as two magnets joined by a rubber band. Pull the rotor ahead (turbine torque) and the band stretches: power flows to the grid. Hold the rotor back (shaft load) and the band stretches the other way: power flows in from the grid. The stretch is $\delta$.

## The power–angle equation

From the phasor diagram (with $R_a = 0$), the real power is

```formula
Cylindrical rotor, per phase:
$$\fx{P = \frac{EV}{X_s}\sin\delta}$$
For the whole 3-phase machine: multiply by 3, or use line values directly: $P = \dfrac{E_LV_L}{X_s}\sin\delta$.
$$P_{max} = \frac{EV}{X_s}\quad\text{at}\ \delta = 90°$$
```

![Power against load angle](fig:em9-power-angle)

Up to $\delta = 90°$, more turbine power gives a bigger $\delta$ and more electrical output: **stable**. Beyond 90°, a bigger $\delta$ gives *less* output, so the extra turbine power has nowhere to go, the rotor runs further ahead, and the machine **falls out of step** (loses synchronism). $P_{max}$ is the **steady-state stability limit**. Real machines run at about $\delta$ = 20° to 35° to keep a safe margin.

```remember
To raise $P_{max}$ (more stability margin): raise $E$ (more field current), raise $V$, or reduce $X$. This is why a machine is less stable when **under-excited**, and why high-SCR (low $X_s$) machines are more stable.
```

```example Worked example 1: maximum output of an alternator
An $\given{11\ \text{kV}}$, $\given{5\ \text{MVA}}$ alternator on an infinite bus has $\given{X_s = 10\ \Omega}$ per phase. Its excitation gives $\given{E = 14\ \text{kV}}$ (line). Find the maximum power it can deliver at this excitation.
:::given $V_L = 11$ kV, $E_L = 14$ kV, $X_s = 10\ \Omega$
:::find $P_{max}$
:::step With line values: $\fx{P_{max} = E_LV_L/X_s}$
$14 \times 11 \div 10$
:::step Units: kV × kV ÷ Ω gives MW
$15.4$ MW
:::answer $\ans{15.4\ \text{MW}}$ at $\delta = 90°$
```

```example Worked example 2: load angle for a given output
A generator delivers $\given{0.5\ \text{pu}}$ power with $\given{E = 1.5\ \text{pu}}$, $\given{V = 1.0\ \text{pu}}$ and $\given{X_s = 1.5\ \text{pu}}$. Find $\delta$ and the margin to the stability limit.
:::given $P = 0.5$, $E = 1.5$, $V = 1$, $X_s = 1.5$
:::find $\delta$, $P_{max}$
:::step $\fx{P_{max} = EV/X_s}$
$1.5 \times 1 \div 1.5 = 1.0$ pu
:::step $\fx{\sin\delta = P/P_{max}}$
$0.5 \div 1.0 = 0.5$
:::step $\delta$
$30°$
:::answer $\ans{\delta = 30°}$; the machine can take twice its present load before it pulls out.
```

## Salient-pole machines: the reluctance power

```formula
$$P = \frac{EV}{X_d}\sin\delta + \frac{V^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin2\delta$$
- First term: the **field (excitation)** power, as before.
- Second term: the **reluctance** power. It exists **even with no field current**, because the salient poles like to line up with the stator field. It peaks at $\delta = 45°$.
- Total power peaks **below 90°**.
```

```watchout
The reluctance term needs $X_d \ne X_q$. In a **cylindrical** rotor, $X_d = X_q$, so the reluctance power is zero. A salient-pole motor can keep running at light load even if its field fails, using reluctance torque alone. This is the idea behind the **reluctance motor**.
```

## The synchronous motor

Feed the stator of the same machine from the grid, excite the rotor with DC, and it runs as a **synchronous motor**. The power equation is the same; only the direction of power flow changes.

```formula
Per-phase equation of a **motor**:
$$\fx{\mathbf V = \mathbf E + jX_s\mathbf I}\quad\text{or}\quad \mathbf E = \mathbf V - jX_s\mathbf I$$
```

```example Worked example 3: motor at unity power factor (GATE type)
A star-connected motor works from a $\given{6.6\ \text{kV}}$ grid with $\given{X_s = 30\ \Omega}$ per phase. It draws current at unity power factor with load angle $\given{30°}$. Find the power input.
:::given $V_L = 6.6$ kV, $X_s = 30\ \Omega$, upf, $\delta = 30°$
:::find $P$
:::step Phase voltage
$6600 \div \sqrt3 = 3810.5$ V
:::step At unity pf, $I$ is along $V$, so the drop $IX_s$ is at right angles to $V$. In the right triangle: $\fx{IX_s = V\tan\delta}$
$3810.5 \times 0.5774 = 2200$ V
:::step Current
$2200 \div 30 = 73.33$ A
:::step $\fx{P = 3V_{ph}I\cos\phi}$ with $\cos\phi = 1$
$3 \times 3810.5 \times 73.33 = 838\,300$ W
:::answer $\ans{838.3\ \text{kW}}$
```

```example Worked example 4: load angle in mechanical degrees (GATE type)
A $\given{3.3\ \text{kV}}$, $\given{4\text{-pole}}$, star-connected synchronous motor has $E = V$ and in phase at no load. Under load the rotor swings back by $\given{2°\ \text{mechanical}}$. With $\given{X_s = 2\ \Omega}$ per phase, find the armature current.
:::given $V_L = 3.3$ kV, $P = 4$, swing 2° mech, $X_s = 2\ \Omega$
:::find $I$
:::step Electrical angle $\fx{= (P/2) \times \text{mechanical}}$
$2 \times 2° = 4°$
:::step Phase voltage
$3300 \div \sqrt3 = 1905.3$ V
:::step $E$ and $V$ are equal, $4°$ apart. The gap between their tips: $\fx{|V - E| = 2V\sin(\delta/2)}$
$2 \times 1905.3 \times \sin2° = 132.98$ V
:::step $\fx{I = |V - E|/X_s}$
$132.98 \div 2 = 66.49$ A
:::answer $\ans{\approx 66.5\ \text{A}}$. The trap is forgetting to turn mechanical degrees into electrical.
```

```remember
**Synchronous motor facts:**
- Runs **only at synchronous speed**. The speed does not change with load, right up to pull-out.
- **Not self-starting.** At standstill the stator field sweeps past the poles at full speed; the torque swings forward and back 50 times a second and averages zero.
- **Starting methods:** the **damper (amortisseur) winding** in the pole faces starts it as an **induction motor**, then the field is switched on near full speed to pull it into step. Or a small **pony motor**, or a **VFD** that raises the frequency from zero.
- If the load exceeds $P_{max}$, the motor **pulls out of step** and stops.
- Its power factor can be **controlled by the field current**, which is its big advantage (next topic).
```

## Hunting

![A sudden load change makes the rotor swing about its new angle](fig:em9-hunting)

When the load on a synchronous machine changes suddenly, the rotor must move to a new load angle. But the rotor has inertia, so it **overshoots**, swings back, overshoots again, and oscillates about the new angle. This is **hunting**. It also happens with a fluctuating load, such as a compressor.

```remember
- **Hunting** = oscillation of the rotor about its steady load angle after a disturbance.
- It is damped mainly by the **damper (amortisseur) bars**. When the rotor swings, it moves relative to the stator field, so currents are induced in the damper bars. Those currents make an induction-motor-like torque that **opposes the swing**.
- The same damper bars are used for **starting** a synchronous motor.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Infinite bus: $V$ and $f$ fixed.
- Generator: $E$ **leads** $V$. Motor: $E$ **lags** $V$. Angle between them = load (torque) angle.
- $P = (EV/X_s)\sin\delta$; $P_{max}$ at $\delta = 90°$ (cylindrical).
- Electrical angle = $(P/2)$ × mechanical angle.
- Salient pole: reluctance power $\propto \sin2\delta$, peaks at **45°**; total peak below 90°.
- Synchronous motor: constant speed, **not self-starting**, started by **damper windings** as an induction motor.
- Hunting is damped by **damper bars**.
```

**Typical GATE-style question:** *"In a salient pole synchronous motor, the reluctance torque is maximum when the load angle is…"* The answer is **45° electrical**.
