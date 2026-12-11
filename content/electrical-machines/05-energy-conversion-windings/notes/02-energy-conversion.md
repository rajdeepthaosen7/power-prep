## The one idea behind every machine

A DC motor, a transformer, an alternator and a relay look nothing alike. But every one of them converts energy the same way: through a **magnetic field** that sits between an electrical circuit and a mechanical (or another electrical) system. Energy flows in from one side, is stored for a moment in the field, and flows out the other side.

This topic gives the single rule behind all of them: **the force or torque always acts to increase the inductance**, that is, to make the magnetic path easier. Once you feel that, relays, reluctance motors and the salient-pole reluctance torque all make sense.

## The energy balance

```formula
$$\text{Electrical energy in} = \text{mechanical energy out} + \text{increase in stored field energy} + \text{losses}$$
```

When a part moves, some of the electrical energy goes into mechanical work and some changes the energy stored in the field. Working out how much goes to each gives the force.

## Force and torque from inductance

```formula
From the field energy $W_f$ or the co-energy $W_f'$:
$$F = -\frac{\partial W_f}{\partial x}\Big|_{\lambda\ \text{constant}} = +\frac{\partial W_f'}{\partial x}\Big|_{i\ \text{constant}}$$
For a linear magnetic system with inductance $L(x)$ or $L(\theta)$, both give the same simple result:
$$\fx{F = \frac12 i^2\frac{dL}{dx}}, \qquad \fx{T = \frac12 i^2\frac{dL}{d\theta}}$$
```

Read the torque formula in words: the torque is in the direction that **increases** $L$. A piece of iron near a coil is pulled to where the inductance is largest, which is where the flux has the easiest path. The current can be AC or DC: $i^2$ is always positive, so the pull is always the same way.

```remember
- This pull is **reluctance torque**: it needs a varying reluctance (a **salient**, non-round shape) and works even with only one winding.
- A relay, a solenoid, a lifting magnet and a **reluctance motor** all work on this alone.
```

![Inductance and reluctance torque against rotor angle](fig:em5-reluctance)

```example Worked example 1: reluctance torque
A coil carries $\given{2\ \text{A}}$. The inductance of the magnetic system varies as $\given{L(\theta) = 0.1 + 0.05\cos2\theta}$ H. Find the torque at $\given{\theta = 45°}$.
:::given $i = 2$ A, $L = 0.1 + 0.05\cos2\theta$
:::find $T$ at $45°$
:::step Differentiate: $\fx{dL/d\theta = -0.1\sin2\theta}$
at $45°$: $-0.1\sin90° = -0.1$ H/rad
:::step $\fx{T = \frac12 i^2\, dL/d\theta}$
$\frac12 \times 4 \times (-0.1) = -0.2$ N·m
:::answer $\ans{T = -0.2\ \text{N·m}}$. The minus sign means it pulls $\theta$ **back towards 0°**, where $L$ is largest.
```

```example Worked example 2: force on a plunger
The inductance of a solenoid rises with plunger position as $\given{L = 0.2 + 2x}$ H ($x$ in metres). Find the force when the coil carries $\given{3\ \text{A}}$.
:::given $dL/dx = 2$ H/m, $i = 3$ A
:::find $F$
:::step $\fx{F = \frac12 i^2\, dL/dx}$
$\frac12 \times 9 \times 2$
:::step Work it out
$9$ N
:::answer $\ans{9\ \text{N}}$, pulling the plunger further in (towards higher $L$)
```

## Two windings: alignment torque

Most real machines have two windings, one on the stator and one on the rotor, with self-inductances $L_1$, $L_2$ and mutual inductance $M$.

```formula
$$T = \frac12 i_1^2\frac{dL_1}{d\theta} + \frac12 i_2^2\frac{dL_2}{d\theta} + i_1 i_2\frac{dM}{d\theta}$$
- The first two terms are **reluctance torques**; they vanish if the iron is round (no saliency).
- The last term is the **alignment (mutual) torque**: two magnets trying to line up. It is the main torque in DC, synchronous and induction machines.
```

```definition
- **Singly excited system** (one winding: relay, reluctance motor): only reluctance torque, so it **needs saliency**.
- **Doubly excited system** (two windings: DC, synchronous machines): alignment torque, plus reluctance torque if salient.
```

This is exactly why a salient-pole synchronous machine has an extra $\sin2\delta$ term in its power equation, and a cylindrical one does not.

## How steady torque is made

Two magnetic fields produce torque by trying to line up. For the torque to be **steady**, the two fields must keep a **fixed angle** between them, which means they must be **stationary relative to each other**.

```formula
$$T = k\,\phi_s\,\phi_r\sin\delta$$
$\delta$ = angle between the stator and rotor fields.
```

```remember
Every machine keeps its two fields locked together, each in its own way:
- **DC machine:** the commutator keeps the armature field fixed at **90°** to the main field (maximum torque per ampere).
- **Synchronous machine:** the rotor field turns at **synchronous speed**, exactly with the stator field.
- **Induction machine:** rotor currents at slip frequency make a rotor field that turns at $sN_s$ relative to the rotor, which is **$N_s$ in space**, again locked to the stator field.
If the two fields turn at different speeds, the torque averages **zero**: that is why a synchronous motor is not self-starting.
```

## Generated emf in a rotating coil

```formula
A coil of $N$ turns rotating at $\omega$ in a flux $\phi_m$ gives
$$e = N\phi_m\omega\sin\omega t, \qquad E_{rms} = 4.44 f N\phi_m$$
In a DC machine the commutator rectifies this: $\fx{E = \dfrac{\phi ZNP}{60A}}$.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $T = \frac12 i^2\,dL/d\theta$; $F = \frac12 i^2\,dL/dx$.
- Force and torque always act to **increase inductance** (reduce reluctance).
- Reluctance torque needs **saliency**; works with one winding (relay, reluctance motor).
- With two windings, the main torque is $i_1i_2\,dM/d\theta$ (alignment torque).
- Steady torque needs stator and rotor fields **stationary relative to each other**.
- $T = k\phi_s\phi_r\sin\delta$.
```

**Typical GATE-style question:** *"In a singly excited electromechanical system, the developed torque tends to…"* The answer is: move the rotor to the position of **maximum inductance (minimum reluctance)**.
