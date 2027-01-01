## One mathematics for many systems

Push a child on a swing, press down on a car's bumper, or tune an old radio's coil-and-capacitor circuit. Each one swings back and forth and slowly settles. That is no accident: all three obey a differential equation of **the same form**. Only the letters change.

Systems whose equations have the same form are called **analogous**. This is useful: we can study a car suspension with a cheap circuit on a lab bench, and every result (poles, time constant, overshoot) carries over.

We will do it the honest way. For each system we first draw it, then write its equation from its own law (Newton, KVL, KCL, or "what goes in must stay or go out"). Only then do we lay the equations side by side and read off the analogy table.

## The three mechanical elements

Push a box across a floor. Three things can resist you: the box's own **mass** resists a change of speed (Newton's law); an oil-filled **damper** drags harder the faster you move, like a spoon pulled through honey; a **spring** pulls back harder the further you stretch it (Hooke's law).

```definition
**Translational (straight-line) motion.** Force $F$ in newton (N); displacement $x$ in metre (m), measured from rest; velocity $v = dx/dt$ in m/s.
- **Mass** $M$ (kg): $F = M\dfrac{d^2x}{dt^2} = M\dfrac{dv}{dt}$. It **stores** kinetic energy $\tfrac12 Mv^2$.
- **Viscous damper** (dashpot) with friction coefficient $B$ (N·s/m): $F = B\dfrac{dx}{dt} = Bv$. It **wastes** energy as heat.
- **Spring** with stiffness $K$ (N/m): $F = Kx = K\displaystyle\int v\,dt$. It **stores** potential energy $\tfrac12 Kx^2$.

**Rotational motion.** Torque $T$ (N·m), angle $\theta$ (rad), speed $\omega = d\theta/dt$ (rad/s). The **moment of inertia** $J$ (kg·m²), the **rotational friction** $B$ and the **torsional stiffness** $K$ play the same three roles: $T = J\dfrac{d^2\theta}{dt^2}$, $T = B\dfrac{d\theta}{dt}$, $T = K\theta$.
```

Keep the energy picture in mind: **two elements store energy, one wastes it**. The circuit (L and C store, R wastes) has the same pattern.

## The spring–mass–damper, from Newton's law

![A mass M tied to a wall by a spring K and a damper B, pushed by a force F(t); on the right, the free-body diagram with F to the right and Kx and B dx/dt to the left](fig:ct1-smd)

A mass $M$ sits on a smooth floor, tied to a wall by a spring $K$ and a damper $B$. A force $F(t)$ pushes it, and it moves $x$ from rest.

**Step 1: forces on the mass** (right half of the picture). The push $F$ to the right. The spring, stretched by $x$, pulls back with $Kx$. The damper, moving at $dx/dt$, drags back with $B\,dx/dt$.

**Step 2: Newton's law**, net force = mass × acceleration:
$$F - Kx - B\frac{dx}{dt} = M\frac{d^2x}{dt^2}\quad\Rightarrow\quad M\frac{d^2x}{dt^2} + B\frac{dx}{dt} + Kx = F$$

**Step 3: Laplace transform** from rest (zero initial values; $\frac{d}{dt}$ becomes $s$, topic 2): $(Ms^2 + Bs + K)X(s) = F(s)$.

```formula
**Spring–mass–damper**
$$M\frac{d^2x}{dt^2} + B\frac{dx}{dt} + Kx = F \quad\Longrightarrow\quad \frac{X(s)}{F(s)} = \frac{1}{Ms^2 + Bs + K}$$
Second order: two energy stores (mass and spring) give $s^2$.
```

Two storing elements give two "memories" (where the mass is, and how fast it moves), so the system is second order. One store gives first order, as we will see in the tank.

```example Worked example 1: how far does the mass settle?
A mass $\given{M = 2}$ kg, damper $\given{B = 4}$ N·s/m and spring $\given{K = 8}$ N/m are at rest. A steady force of $\given{16}$ N is switched on at $t = 0$. Find the final displacement and the poles.
:::given
$M = 2$, $B = 4$, $K = 8$; $F(s) = 16/s$.
:::find
$\find{x(\infty)}$ and the poles.
:::idea At rest only the spring holds against the force.
:::step Output transform
$X(s) = \dfrac{16}{s(2s^2 + 4s + 8)}$
:::step Final value theorem: multiply by $s$
$sX(s) = \dfrac{16}{2s^2 + 4s + 8}$
:::step Put $s = 0$
$x(\infty) = \dfrac{16}{8} = 2$ m
:::step Poles: divide $2s^2 + 4s + 8 = 0$ by 2
$s^2 + 2s + 4 = 0$
:::step Quadratic formula
$s = \dfrac{-2 \pm \sqrt{4 - 16}}{2}$
:::step
$s = -1 \pm j\sqrt{3}$
:::answer
$\ans{x(\infty) = 2\ \text{m}}$; poles $\ans{-1 \pm j1.73}$ (left half-plane: it settles, with some swinging).
**Sense check:** once the mass stops, only the spring holds back the push: $Kx = F$, so $x = 16/8 = 2$ m. The FVT was allowed because both poles are in the left half.
:::more **Who decides what?** The spring decides where it ends (2 m). Mass and damper decide how it gets there.

**Wrong turns**
- 16 N taken without the 1/s of the step.
- $x = F/M = 8$: that is the first **acceleration** (m/s²): it starts so, since at first neither spring nor damper act.

**The way in between:** $\omega_n = \sqrt{K/M} = 2$, $\zeta = \dfrac{B}{2\sqrt{KM}} = \dfrac{4}{8} = 0.5$: overshoot 16%: up to 2.33 m, then it settles in about 4 s.

**Change one thing:** a stiffer damper (B = 8): ζ = 1: no overshoot. Without a damper: swings between 0 and 4 m for ever: twice the resting value.

**As a circuit:** charge on a capacitor behind R and L at a dc source: the same curve.
:::remember **x = F/K.** M and B only shape the way.
```

## The rotational twin

![A disc of inertia J on a shaft, held by a torsional spring K from a wall and slowed by friction B, turned by a torque T through angle θ](fig:ct1-rotational)

A motor turning a disc is the same story in a circle: torque for force, inertia for mass, angle for distance. Newton's law for rotation (net torque = $J$ × angular acceleration) gives $T - K\theta - B\,d\theta/dt = J\,d^2\theta/dt^2$.

```formula
**Rotational system**
$$J\frac{d^2\theta}{dt^2} + B\frac{d\theta}{dt} + K\theta = T \quad\Longrightarrow\quad \frac{\Theta(s)}{T(s)} = \frac{1}{Js^2 + Bs + K}$$
Force ↔ torque, $x$ ↔ $\theta$, $v$ ↔ $\omega$, $M$ ↔ $J$, $B$ ↔ $B$, $K$ ↔ $K$.
```

A motor driving a load with no spring has $K = 0$: $\dfrac{\Theta}{T} = \dfrac{1}{s(Js + B)}$. The free $s$ is an integrator (topic 2): a steady torque makes the angle keep growing, while the speed settles at $\omega = T/B$.

## Gear trains: the load as the motor feels it
<!-- gate: skip -->

![A small gear with N₁ teeth on the motor shaft drives a big gear with N₂ teeth on the load shaft](fig:ct1-gear-train)

A small motor usually drives a heavy load through gears, like a bicycle's low gear. The motor gear has $N_1$ teeth (angle $\theta_1$, torque $T_1$); the load gear has $N_2$ teeth ($\theta_2$, $T_2$).

**Teeth keep in step.** The same number of teeth pass the contact point on both gears, so $N_1\theta_1 = N_2\theta_2$. The big gear turns **less**.

**Ideal gears lose no energy.** Work in = work out: $T_1\theta_1 = T_2\theta_2$, so $T_2/T_1 = \theta_1/\theta_2 = N_2/N_1$. The big gear gives **more** torque (that is why the low gear helps on a hill).

**Refer the load to the motor.** Let the load have inertia $J_2$ and friction $B_2$, and write $n = N_1/N_2$. The load needs $T_2 = J_2\ddot\theta_2 + B_2\dot\theta_2$. With $\theta_2 = n\theta_1$ and $T_1 = nT_2$:
$$T_1 = n\left(J_2\,n\ddot\theta_1 + B_2\,n\dot\theta_1\right) = n^2J_2\ddot\theta_1 + n^2B_2\dot\theta_1$$
The $n$ enters **twice**: once because the load turns less, once because its torque is scaled down on the way back.

```formula
**Gear train** ($n = N_1/N_2$, motor side 1, load side 2)
$$\frac{\theta_2}{\theta_1} = \frac{N_1}{N_2},\qquad \frac{T_2}{T_1} = \frac{N_2}{N_1},\qquad J_{eq} = J_1 + \left(\frac{N_1}{N_2}\right)^2 J_2,\qquad B_{eq} = B_1 + \left(\frac{N_1}{N_2}\right)^2 B_2$$
Like referring an impedance through a transformer by the square of the turns ratio.
```

```example Worked example 2: a heavy load behind a 1:5 gearbox
A motor of inertia $\given{J_1 = 0.01}$ kg·m² drives a load of $\given{J_2 = 1}$ kg·m² through gears with $\given{N_1 = 20}$ and $\given{N_2 = 100}$ teeth. Find the inertia seen by the motor.
:::given
$J_1 = 0.01$, $J_2 = 1$, $N_1 = 20$, $N_2 = 100$.
:::find
$\find{J_{eq}}$
:::idea The load turns five times slower, and inertia counts with the square.
:::step Gear ratio
$n = 20/100 = 0.2$
:::step Square it
$n^2 = 0.2\times0.2 = 0.04$
:::step Reflected load. $\fx{n^2J_2}$
$0.04\times1 = 0.04$
:::step Add the motor's own inertia
$J_{eq} = 0.01 + 0.04 = 0.05$ kg·m²
:::answer
$\ans{J_{eq} = 0.05\ \text{kg·m}^2}$.
**Sense check:** without gears the motor would feel 1.01 kg·m², about 20 times more. Gearing down makes a heavy load feel light, at the cost of turning it slowly.
:::more **A bicycle in low gear:** the hill feels easier, but you must pedal more often.

**Wrong turns**
- Ratio 5 instead of 1/5: 25 kg·m²: a load behind a reduction gear can never feel heavier.
- Not squared: 0.2.

**Why squared?** Once because the gear reduces the torque that is needed (÷5), once because the load is accelerated 5 times less (÷5).

**Which way?** The faster shaft always sees the **smaller** inertia: like the transformer, where the side with less voltage sees the smaller impedance.

**The best ratio:** quickest start when the reflected load equals the motor's own inertia: $n^2J_2 = J_1$: n = 0.1: 1:10. With 1:5 the load still dominates (0.04 against 0.01).

**Friction** of the load goes over with $n^2$ too, load **torque** with n.
:::remember **J_eq = J₁ + (N₁/N₂)²J₂.**
```

## The series RLC circuit, from KVL

![Left: a series loop of a voltage source v, resistor R, inductor L and capacitor C with one current i; right: a current source i feeding R, L and C in parallel across one node voltage e](fig:ct1-rlc-circuits)

Left half of the picture: a voltage $v(t)$ drives one loop of $R$, $L$, $C$, with one current $i$. Let $q$ be the charge that has flowed, so $i = dq/dt$. **KVL**: source voltage = sum of drops. The drops are $Ri = R\,dq/dt$ (Ohm), $L\,di/dt = L\,d^2q/dt^2$ (the coil fights a change of current), and $q/C$ (the capacitor). So
$$L\frac{d^2q}{dt^2} + R\frac{dq}{dt} + \frac{1}{C}q = v \quad\Longrightarrow\quad \frac{Q(s)}{V(s)} = \frac{1}{Ls^2 + Rs + 1/C}$$

Set it beside $M\ddot x + B\dot x + Kx = F$ and match term by term:
- $L$ sits where $M$ sits. Both resist a **change** of the flowing thing, and both store "moving" energy: $\tfrac12 Mv^2$, $\tfrac12 Li^2$.
- $R$ sits where $B$ sits. Both waste energy as heat.
- $1/C$ sits where $K$ sits. Both store "stretch" energy: $\tfrac12 Kx^2$, $\tfrac12 q^2/C$.
- $v$ ↔ $F$, $q$ ↔ $x$, so $i$ ↔ velocity.

This is the **force–voltage (F–V) analogy**. It comes from a loop equation, so it is also called the **loop** (mesh) analogy.

## The parallel RLC circuit, from KCL

Right half of the picture: a current $i(t)$ feeds $R$, $L$, $C$ side by side, all at the same voltage $e$. Let $\psi$ be the flux linkage, $e = d\psi/dt$. **KCL**: source current = sum of branch currents, $e/R = \frac1R d\psi/dt$, $C\,de/dt = C\,d^2\psi/dt^2$, and $\frac1L\int e\,dt = \psi/L$. So
$$C\frac{d^2\psi}{dt^2} + \frac{1}{R}\frac{d\psi}{dt} + \frac{1}{L}\psi = i \quad\Longrightarrow\quad \frac{\Psi(s)}{I(s)} = \frac{1}{Cs^2 + s/R + 1/L}$$

The same form again, now with $C$ ↔ $M$, $1/R$ ↔ $B$, $1/L$ ↔ $K$, current ↔ force, voltage ↔ velocity. This is the **force–current (F–I)** or **node** analogy.

## The analogy table

With all three equations derived, the table is just "which term sits in the same place".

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

Why that last line? In F–I, velocity becomes voltage. Elements tied to the same moving point share one velocity, so they share one voltage, so they are in parallel. In F–V, velocity becomes current, so the same elements share one current and go **in series**.

```watchout
- In F–V the **spring** maps to $1/C$, not $C$: a stiff spring means a **small** capacitor.
- In F–I the **damper** maps to $1/R$: a strong damper means a **small** resistor.
- Same velocity → **series** in F–V, but **parallel** in F–I.
```

```example Worked example 3: the analogous circuits, both ways
A mass $\given{M = 2}$ kg, damper $\given{B = 4}$ N·s/m and spring $\given{K = 8}$ N/m are acted on by a force $F$. Write the series RLC values (force–voltage) and the parallel RLC values (force–current), and check the characteristic equations.
:::given
$M = 2$, $B = 4$, $K = 8$
:::find
$\find{L,\ R,\ C}$ in each analogy.
:::idea The same equation in other clothes.
:::step F–V: mass → inductance, damper → resistance
$L = 2$ H, $R = 4\ \Omega$
:::step F–V: spring → elastance $1/C$
$1/C = 8 \Rightarrow C = 0.125$ F
:::step Check $Ls^2 + Rs + 1/C$ against $2s^2 + 4s + 8$
$2s^2 + 4s + 8$ ✓
:::step F–I: mass → capacitance
$C = 2$ F
:::step F–I: damper → conductance $1/R$
$1/R = 4 \Rightarrow R = 0.25\ \Omega$
:::step F–I: spring → $1/L$
$1/L = 8 \Rightarrow L = 0.125$ H
:::step Check $Cs^2 + s/R + 1/L$
$2s^2 + 4s + 8$ ✓
:::answer
F–V: $\ans{L = 2\ \text{H},\ R = 4\ \Omega,\ C = 0.125\ \text{F}}$. F–I: $\ans{C = 2\ \text{F},\ R = 0.25\ \Omega,\ L = 0.125\ \text{H}}$.
**Sense check:** the same equation means the same poles $-1 \pm j1.73$ as in Worked example 1, so both circuits swing and settle exactly like the mass.
:::more **Two dictionaries for one story.** Force-voltage: what pushes ↔ what pushes; velocity ↔ current. Force-current: force ↔ what flows; velocity ↔ voltage.

**Wrong turns**
- C = 8 F: the spring gives **1/C**.
- Mixing rows of both tables.

**Which one is more natural?** In a mechanical drawing parts side by side have the same velocity. In F-I they become parallel elements with the same voltage: the picture keeps its form. In F-V parallel turns into series.

**A help for F-V:** M and L both resist change (inertia), B and R both make heat, K and 1/C both store "elastic" energy.

**Energies:** $\frac12Mv^2\leftrightarrow\frac12Li^2$; $\frac12Kx^2\leftrightarrow\dfrac{q^2}{2C}$ ✓.

**Why does one do this?** Before computers a crane or a bridge was tested as a small circuit: changing a resistor is cheaper than changing a damper.
:::remember **F–V: M→L, B→R, K→1/C. F–I: M→C, B→1/R, K→1/L.**
```

## The liquid-level system: a tank with a valve

![A tank of area A filled by an inflow q_in from the top and drained by an outflow q_out through a valve at the bottom; the water height is the head h](fig:ct1-tank)

Think of a bathtub. Water flows in at $q_{in}$ (m³/s) and drains through a valve at $q_{out}$. The height of water above the outlet is the **head** $h$ (m).

**The valve is a resistance.** A higher head pushes water out faster. Near a working point the extra flow is roughly proportional to the extra head (a real valve's flow grows more like the square root of the head; a straight-line fit works for small changes). So we define $R = \Delta h/\Delta q$ (unit s/m²) and write $q_{out} = h/R$, just like $i = v/R$. A nearly closed valve has a big $R$.

**The tank is a capacitance.** Pour in a volume $\Delta V$ and the level rises by $\Delta h$; a wide tank rises only a little. So $C = \Delta V/\Delta h$ (unit m²), which is simply the floor area $A$ for a straight-sided tank.

**The law: mass balance.** Water cannot appear or vanish, so the stored volume $Ch$ grows at inflow − outflow:
$$C\frac{dh}{dt} = q_{in} - \frac{h}{R}\quad\Rightarrow\quad C\frac{dh}{dt} + \frac{h}{R} = q_{in}$$
Transform (zero initial change) and multiply by $R$: $(RCs + 1)H = RQ_{in}$.

```formula
**Tank with a valve**
$$C\frac{dh}{dt} + \frac{h}{R} = q_{in} \quad\Longrightarrow\quad \frac{H(s)}{Q_{in}(s)} = \frac{R}{RCs + 1}$$
First order, time constant $\tau = RC$, steady head $h = Rq_{in}$; outflow $\dfrac{Q_{out}}{Q_{in}} = \dfrac{1}{RCs + 1}$.
```

This is the equation of an RC circuit fed by a current source, $C\,dv/dt + v/R = i$. Tank = capacitor, valve = resistor, head = voltage, flow = current.

```example Worked example 4: filling a tank
A tank of floor area $\given{2}$ m² drains through a valve with $\given{R = 5}$ s/m². The inflow steps up by $\given{0.1}$ m³/s. Find the time constant, the final rise in level, and the rise after one time constant.
:::given
$C = 2$, $R = 5$, step $\Delta q_{in} = 0.1$.
:::find
$\find{\tau}$, $\find{h(\infty)}$, $\find{h(\tau)}$.
:::idea A tank is a capacitor for water, the valve a resistor.
:::step Time constant. $\fx{\tau = RC}$
$\tau = 5\times2 = 10$ s
:::step Final head. $\fx{h = Rq_{in}}$
$h(\infty) = 5\times0.1 = 0.5$ m
:::step First-order step response
$h(t) = 0.5(1 - e^{-t/10})$
:::step At $t = 10$ s
$h = 0.5\times(1 - e^{-1}) = 0.5\times0.632$
:::step
$h = 0.316$ m
:::answer
$\ans{\tau = 10\ \text{s},\ h(\infty) = 0.5\ \text{m},\ h(10\ \text{s}) \approx 0.32\ \text{m}}$.
**Sense check:** at the end the level stops changing, so outflow = inflow: $h/5 = 0.1$, $h = 0.5$ m. A wider tank would take longer but reach the same level.
:::more **Everyday picture:** a bath with an open drain: the level rises until as much runs out as comes in. Then it stays, although the tap is still open.

**Wrong turns**
- $h = \dfrac{q}{C}t$ for ever: that is without a drain (integrator).
- $\tau = R/C$.

**The dictionary**

| tank | circuit |
|---|---|
| level h | voltage |
| flow q | current |
| floor area | C |
| valve | R |

A tank with a valve is an R-C parallel circuit with a current source: $v = IR(1 - e^{-t/RC})$ ✓.

**Change one thing:** valve half closed (R = 10): twice the final rise (1 m), twice the time (20 s). Wider tank (4 m²): the same rise, 20 s.

**After 5τ = 50 s** it is practically finished.
:::remember **τ = RC, h = R·q.**
```

## Two tanks in a row

![Top: tank 1 fed by q drains through valve R₁ into tank 2, which drains through valve R₂; bottom: the electrical twin, a current source q feeding C₁ to ground, R₁ in series, C₂ to ground and R₂ to ground](fig:ct1-two-tank)

Tank 1 is fed with $q$ and drains through a pipe $R_1$ into tank 2, which drains through $R_2$. The flow in the joining pipe depends on the **difference** of heads, $(h_1 - h_2)/R_1$: water runs from the higher level to the lower. **Mass balance on each tank:**
$$C_1\frac{dh_1}{dt} = q - \frac{h_1 - h_2}{R_1},\qquad C_2\frac{dh_2}{dt} = \frac{h_1 - h_2}{R_1} - \frac{h_2}{R_2}$$

These are exactly the KCL equations at the two top nodes of the circuit in the lower picture. **Each tank is a capacitor from its node to ground** (it stores). **Each pipe is a resistor** (it restricts): $R_1$ sits between the nodes because its flow depends on the head difference; $R_2$ goes to ground because it empties into open air.

**Find $H_2/Q$.** From the second equation (transformed, times $R_1$): $H_1 = H_2\left(R_1C_2s + 1 + R_1/R_2\right)$, so the pipe flow is $(H_1 - H_2)/R_1 = H_2(C_2s + 1/R_2)$. Put both into the first equation, $Q = C_1sH_1 + (H_1 - H_2)/R_1$, and multiply by $R_2$:
$$R_2Q = H_2\left[R_1R_2C_1C_2s^2 + (R_1C_1 + R_2C_2 + R_2C_1)s + 1\right]$$

```formula
**Two interacting tanks**
$$\frac{H_2(s)}{Q(s)} = \frac{R_2}{R_1C_1R_2C_2\,s^2 + (R_1C_1 + R_2C_2 + R_2C_1)\,s + 1}$$
The extra term $R_2C_1$ is tank 2 "pushing back" on tank 1 through the pipe (interaction). If tank 1 poured freely into tank 2, the answer would be the plain product $\dfrac{1}{R_1C_1s + 1}\cdot\dfrac{R_2}{R_2C_2s + 1}$.
```

```example Worked example 5: two equal tanks
Two tanks with $\given{C_1 = C_2 = 1}$ m² and $\given{R_1 = R_2 = 1}$ s/m² are joined as in the picture. Find $H_2/Q$, its poles, and the final $h_2$ for a step inflow of $\given{0.2}$ m³/s.
:::given
$C_1 = C_2 = 1$, $R_1 = R_2 = 1$; $q = 0.2$ step.
:::find
$\find{H_2/Q}$, poles, $\find{h_2(\infty)}$.
:::idea The second tank loads the first, as with two RC circuits.
:::step $s^2$ term: $R_1C_1R_2C_2$
$1\times1\times1\times1 = 1$
:::step $s$ term: $R_1C_1 + R_2C_2 + R_2C_1$
$1 + 1 + 1 = 3$
:::step Transfer function
$\dfrac{H_2}{Q} = \dfrac{1}{s^2 + 3s + 1}$
:::step Poles
$s = \dfrac{-3 \pm \sqrt{9 - 4}}{2} = \dfrac{-3 \pm 2.236}{2}$
:::step
$s = -0.38,\ -2.62$
:::step Final value: $s = 0$ gives gain 1
$h_2(\infty) = 1\times0.2 = 0.2$ m
:::answer
$\ans{H_2/Q = 1/(s^2 + 3s + 1)}$; poles $\ans{-0.38,\ -2.62}$ (both real); $\ans{h_2(\infty) = 0.2\ \text{m}}$.
**Sense check:** in steady state all inflow leaves through $R_2$, so $h_2 = R_2q = 0.2$ m. Real poles mean the level rises smoothly with no overshoot.
:::more **Why not simply $\dfrac{1}{(s + 1)^2}$?** This would be right if the second tank did not act back on the first (a waterfall in between). Here they are joined by a pipe: if tank 2 is high, tank 1 empties more slowly. This "loading" is the additional term $R_2C_1$.

**Wrong turns**
- Middle term 2 instead of 3: the trap of this question.
- Looking for overshoot: with two real poles never.

**The same with circuits:** two RC stages in a row: $\dfrac{1}{(RCs)^2 + 3RCs + 1}$ ✓. With a buffer (op-amp) in between: $\dfrac{1}{(RCs + 1)^2}$.

**Slow and fast:** time constants $\dfrac{1}{0.38} = 2.6$ s and 0.38 s: the slow one rules: settling about 10 s.

**Two water tanks can never swing**, for there is no inertia in the model: as RC circuits without L.
:::remember **Middle term also has R₂C₁.** Never swings.
```

That last point is general. A system made only of resistances and capacitances (tanks, pipes, ovens, walls) has **real poles** and never swings on its own. To swing, a system needs two **different kinds** of energy store that can pass energy back and forth, like mass and spring, or $L$ and $C$.

## Thermal systems

An oven, a room, or the geyser of topic 1 works the same way: heat flows from hot to cold as water flows from high to low.

- **Thermal resistance** $R = \Delta\theta/q$ (K/W): the temperature difference needed to push 1 W through a wall. Good insulation = big $R$.
- **Thermal capacitance** $C = mc$ (J/K): mass × specific heat, the heat needed to warm the body by 1 degree.
- Temperature $\theta$ is the "potential"; heat flow $q$ (W) is the "flow".

**Energy balance:** a body $\theta$ degrees above its surroundings gets $q_{in}$ from a heater and loses $\theta/R$ through its walls, so $C\,d\theta/dt = q_{in} - \theta/R$, giving $\dfrac{\Theta}{Q_{in}} = \dfrac{R}{RCs + 1}$, the same as the tank. A geyser holding 50 kg of water ($C = 50\times4200 = 210\,000$ J/K) with $R = 0.1$ K/W has $\tau = RC = 21\,000$ s, nearly 6 hours. That is why a switched-off geyser stays warm all evening.

```remember
| System | "Resistance" | "Capacitance" | "Potential" | "Flow" |
|---|---|---|---|---|
| Liquid level | valve or pipe: $R = \dfrac{\Delta h}{\Delta q}$ | tank area: $C = \dfrac{\Delta V}{\Delta h}$ | head $h$ | flow rate $q$ |
| Thermal | insulation: $R = \dfrac{\Delta\theta}{q}$ | heat capacity $C = mc$ | temperature $\theta$ | heat flow $q$ |
| Electrical | resistor | capacitor | voltage | current |

**Tanks store** (capacitance, drawn from the node to ground); **pipes and valves restrict flow** (resistance, drawn in series between nodes). Two tanks joined by a pipe become: source → (C₁ to ground) → R between the tanks → (C₂ to ground) → R of the outlet.

A single tank or heated body is first order, $\dfrac{R}{RCs + 1}$ with time constant $RC$, exactly like an RC circuit.
```

```watchout
- Liquid and thermal systems have **no inductance-like element** in the usual GATE models, so they do not oscillate.
- A tank is a capacitor **to ground**, not in series. A pipe between tanks is a resistor **between the two nodes**.
- Liquid resistance $R = \Delta h/\Delta q$ is a straight-line fit near a working point, not a fixed property of the valve.
```

## How the exam asks it

- $M \leftrightarrow L$ (F–V) or $C$ (F–I); damper $B \leftrightarrow R$ (F–V) or $1/R$ (F–I); spring $K \leftrightarrow 1/C$ (F–V) or $1/L$ (F–I).
- Force ↔ voltage (loop) or current (node); velocity ↔ current or voltage; displacement ↔ charge or flux linkage.
- "Which electrical element is analogous to the viscous damper?" Resistance (conductance in F–I).
- $X/F = 1/(Ms^2 + Bs + K)$; a steady force settles at $x = F/K$. Gear trains: load inertia seen by the motor is $(N_1/N_2)^2J_2$.
- Tank = capacitance, pipe/valve = resistance; one tank is first order $\frac{R}{RCs + 1}$; two interacting tanks are second order with real poles.

**Typical GATE-style question:** In the force–voltage analogy, mass corresponds to (A) capacitance (B) inductance (C) resistance (D) conductance. Answer: (B), because the term $M\ddot x$ sits exactly where $L\ddot q$ sits in the series RLC equation.
