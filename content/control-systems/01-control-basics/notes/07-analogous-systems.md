## One mathematics for many systems

A spring-mass-damper, a series RLC circuit and a water tank obey differential equations of the same form. So an electrical circuit can stand in for a mechanical, hydraulic or thermal system: we can study it on paper (or build it in a lab) and the results carry over. Systems with equations of the same form are called **analogous**.

## Mechanical elements

```definition
**Translational (straight-line) motion**, force $F$ (newton), displacement $x$ (metre), velocity $v = dx/dt$:
- **Mass** $M$ (kg): $F = M\dfrac{d^2x}{dt^2} = M\dfrac{dv}{dt}$ (stores kinetic energy).
- **Viscous damper** (dashpot), friction coefficient $B$ (N·s/m): $F = B\dfrac{dx}{dt} = Bv$ (wastes energy as heat).
- **Spring**, stiffness $K$ (N/m): $F = Kx = K\int v\,dt$ (stores potential energy).

**Rotational motion**, torque $T$ (N·m), angle $\theta$, speed $\omega$: moment of inertia $J$, rotational friction $B$, torsional stiffness $K$ play the same three roles.
```

A mass on a spring with a damper, pushed by a force $F$:
$$M\frac{d^2x}{dt^2} + B\frac{dx}{dt} + Kx = F \quad\Rightarrow\quad \frac{X(s)}{F(s)} = \frac{1}{Ms^2 + Bs + K}$$

## The two electrical analogies

Compare with a **series RLC** circuit driven by a voltage $v$ (charge $q$, current $i = dq/dt$):
$$L\frac{d^2q}{dt^2} + R\frac{dq}{dt} + \frac{1}{C}q = v$$
and a **parallel RLC** circuit driven by a current $i$ (node voltage $e$, flux linkage $\psi$ with $e = d\psi/dt$):
$$C\frac{d^2\psi}{dt^2} + \frac{1}{R}\frac{d\psi}{dt} + \frac{1}{L}\psi = i$$

```remember
| Mechanical (translational) | Force–voltage analogy (series RLC) | Force–current analogy (parallel RLC) |
|---|---|---|
| Force $F$ | Voltage $v$ | Current $i$ |
| Mass $M$ | Inductance $L$ | Capacitance $C$ |
| Damper $B$ | Resistance $R$ | Conductance $1/R$ |
| Spring $K$ | Elastance $1/C$ | Reciprocal inductance $1/L$ |
| Displacement $x$ | Charge $q$ | Flux linkage $\psi$ |
| Velocity $v$ | Current $i$ | Voltage $e$ |

In **both** analogies the **damper** is the resistive (energy-wasting) element: resistance $R$ in one, conductance $1/R$ in the other. So "resistance is analogous to the viscous damper (friction)".

**Force–voltage** is also called the **loop** (mesh) analogy; **force–current** the **node** analogy. In force–current, mechanical elements joined at the same velocity become elements in **parallel**.
```

```example Worked example 1: writing the analogous circuit
A mass $M = 2$ kg, damper $B = 4$ N·s/m and spring $K = 8$ N/m are acted on by a force $F$. Write the analogous series RLC values in the force–voltage analogy and check that both have the same characteristic equation.
:::given $M = 2$, $B = 4$, $K = 8$
:::find $L$, $R$, $C$
:::step Mass → inductance.
$L = 2$ H
:::step Damper → resistance.
$R = 4\ \Omega$
:::step Spring → elastance $1/C$.
$1/C = 8 \Rightarrow C = 0.125$ F
:::step Characteristic equations.
mechanical: $2s^2 + 4s + 8 = 0$
electrical: $Ls^2 + Rs + 1/C = 2s^2 + 4s + 8 = 0$ ✓
:::answer $\ans{L = 2\ \text{H},\ R = 4\ \Omega,\ C = 0.125\ \text{F}}$
```

## Liquid-level and thermal systems

```remember
| System | "Resistance" | "Capacitance" | "Potential" | "Flow" |
|---|---|---|---|---|
| Liquid level | valve or pipe: $R = \dfrac{\Delta h}{\Delta q}$ | tank area: $C = \dfrac{\Delta V}{\Delta h}$ | head $h$ | flow rate $q$ |
| Thermal | insulation: $R = \dfrac{\Delta\theta}{q}$ | heat capacity $C = mc$ | temperature $\theta$ | heat flow $q$ |
| Electrical | resistor | capacitor | voltage | current |

**Tanks store** (capacitance, drawn from the node to ground); **pipes and valves restrict flow** (resistance, drawn in series between nodes). Two tanks joined by a pipe become: source → (C₁ to ground) → R between the tanks → (C₂ to ground) → R of the outlet.
```

A single tank fed with $q_{in}$ and draining through a valve $R$: $C\dfrac{dh}{dt} + \dfrac{h}{R} = q_{in}$, so $\dfrac{H(s)}{Q_{in}(s)} = \dfrac{R}{RCs + 1}$, a first-order system with time constant $RC$, exactly like an RC circuit.

## How the exam asks it

- $M \leftrightarrow L$ (F–V) or $C$ (F–I); damper $B \leftrightarrow R$ (F–V) or $1/R$ (F–I); spring $K \leftrightarrow 1/C$ (F–V) or $1/L$ (F–I).
- Force ↔ voltage (loop) or current (node); velocity ↔ current or voltage.
- Tank = capacitance, pipe/valve = resistance; a tank with a valve is a first-order system $\frac{R}{RCs + 1}$.

**Typical GATE-style question:** In the force–voltage analogy, mass corresponds to (A) capacitance (B) inductance (C) resistance (D) conductance. Answer: (B).
