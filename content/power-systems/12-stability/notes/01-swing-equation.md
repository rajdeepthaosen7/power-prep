## A tug of war on every rotor

Every generator's rotor is pulled two ways at once: the turbine pushes it forward with mechanical power $P_m$, and the grid holds it back with electrical power $P_e$. In steady running the two balance and the rotor turns at exactly synchronous speed. A fault, a sudden load change or a line tripping upsets the balance for a moment. The rotor then speeds up or slows down, its angle $\delta$ swings, and the question is simple: does it swing back and settle, or swing so far that it slips out of step? That is what stability is about.

## What is stability?

```definition
**Power system stability:** the ability of the synchronous machines in a system to stay **in step (synchronism)** with each other after a disturbance.
- **Steady-state stability:** for small, slow changes of load. Limit: $P_{max} = EV/X$ at $\delta = 90^\circ$.
- **Transient stability:** for large sudden disturbances — faults, loss of a line, sudden load change.
- **Dynamic (small-signal) stability:** small oscillations over a longer time, with controls acting.
```

![Rotor angle after a disturbance: stable and unstable swings](fig:c-ps12-swing)

## Inertia constant H

```definition
$$H = \frac{\text{kinetic energy stored at synchronous speed (MJ)}}{\text{machine rating (MVA)}}$$
Units: MJ/MVA (= kW-s/kVA = seconds). Typical: 2–9 s (turbo-generators higher, hydro lower).
```

```example Stored kinetic energy
:::given
20 MVA generator, $H = 9$ kW-s/kVA.
:::find
Kinetic energy at synchronous speed.
:::step $KE = HS$
$9\times20$
:::answer
**180 MJ.**
```

```formula
Changing the base: $H_{new} = H_{old}\dfrac{S_{machine}}{S_{base}}$.
Machines swinging together (same plant): $$H_{eq} = \frac{H_1S_1 + H_2S_2}{S_{base}}$$
```

```example Equivalent H of two units
:::given
Unit 1: 500 MVA, $H = 5$; unit 2: 200 MVA, $H = 5$. Base 100 MVA.
:::find
$H_{eq}$.
:::step Total stored energy $5\times500 + 5\times200$
$3500$ MJ
:::step Divide by the base
$3500/100 = 35$
:::answer
**$H_{eq} = 35$ MJ/MVA** on 100 MVA.
```

## The swing equation

The rotor angle $\delta$ is measured from an axis rotating at **synchronous speed**. If mechanical input and electrical output are unequal, the difference accelerates the rotor:

```formula
$$M\frac{d^2\delta}{dt^2} = P_m - P_e = P_a$$
In per unit: $$\frac{2H}{\omega_s}\frac{d^2\delta}{dt^2} = P_m - P_e$$ ($\delta$ in electrical radians)
or $\dfrac{H}{180f}\dfrac{d^2\delta}{dt^2} = P_m - P_e$ ($\delta$ in electrical degrees).
$M = \dfrac{HS}{180f}$ MJ-s/elec. degree (inertia "angular momentum" at synchronous speed).
For a machine on an infinite bus: $P_e = P_{max}\sin\delta$.
```

```remember
- $P_m > P_e$ → rotor **accelerates**, $\delta$ grows.
- $P_m < P_e$ → rotor **decelerates**.
- $d\delta/dt$ = speed deviation from synchronous speed.
- Without damping, the rotor angle **oscillates** about the new operating point after a disturbance; in a stable case the swing stays bounded.
```

```example Initial acceleration
:::given
$H = 5$ s, 50 Hz machine. A fault reduces $P_e$ from 1.0 pu to 0.4 pu while $P_m = 1.0$ pu.
:::find
Initial rotor acceleration in elec. degrees/s².
:::step $P_a = 1.0 - 0.4$
$0.6$ pu
:::step $\dfrac{d^2\delta}{dt^2} = \dfrac{180f}{H}P_a = \dfrac{180\times50}{5}\times0.6$
$1080$ deg/s²
:::answer
**1080 electrical degrees per second².**
```

## How the exam asks it

```remember
- Swing equation: $\dfrac{2H}{\omega_s}\dfrac{d^2\delta}{dt^2} = P_m - P_e$ (pu).
- $H$ = stored kinetic energy ÷ machine rating (MJ/MVA), typically 2 to 9 s.
- Changing the MVA base: $H_{new} = H_{old} \times S_{machine}/S_{base}$.
- Machines swinging together: equivalent $H = H_1 + H_2$ (on a common base).
- Steady-state stability: small, slow changes, limit $\delta = 90°$. Transient stability: large sudden disturbances.
```

**Typical GATE-style question:** *"A 100 MVA machine has $H = 5$ MJ/MVA. On a 200 MVA base its H is…"* $5 \times 100/200 =$ **2.5 MJ/MVA**.
