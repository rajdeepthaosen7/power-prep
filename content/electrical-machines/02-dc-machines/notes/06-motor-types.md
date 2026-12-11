## Three kinds of motor, three personalities

A shunt motor, a series motor and a compound motor are built almost the same way. Yet one runs at a steady speed like a clock, another pulls like an ox at start but races away when unloaded. Why?

The whole answer lies in **one question: what happens to the flux $\phi$ when the load increases?** Keep the two equations from topic 5 in front of you:

$$T = K\phi I_a\qquad\qquad N \propto \frac{V - I_aR_a}{\phi}$$

More load always means more armature current $I_a$ (the motor draws what it needs). Now just ask what $\phi$ does.

![Torque and speed against armature current for the three motors](fig:em2-motor-curves)

## Shunt motor (and separately excited motor)

The shunt field is connected **straight across the supply**. The supply voltage $V$ is constant, so the field current $V/R_{sh}$ is constant, and so the **flux is constant**, whatever the load.

**Torque.** With $\phi$ fixed, $T = K\phi I_a$ gives $T \propto I_a$. On the graph: a **straight line through the origin**.

**Speed.** With $\phi$ fixed, $N \propto V - I_aR_a$. As load rises, only the small $I_aR_a$ drop increases. $R_a$ is tiny, so the speed falls only a little, about 5 to 10 % from no load to full load. (Armature reaction weakens the flux slightly, which pushes the speed up a little and partly cancels the drop.) On the graph: a **nearly flat, slightly drooping line**.

```remember
- Shunt motor: **flux constant** → $T \propto I_a$; speed **nearly constant**.
- Its speed–torque curve is a nearly horizontal, slightly drooping straight line.
- Called a **constant-speed** motor.
- Uses: **lathes and machine tools, fans, centrifugal pumps, conveyors**, i.e. loads that want a steady speed.
```

```example Worked example 1: shunt motor speed on load
A $\given{220\ \text{V}}$ shunt motor has $R_a = \given{0.5\ \Omega}$. On no load it runs at $\given{1000\ \text{rpm}}$ with negligible armature current. At full load the armature current is $\given{40\ \text{A}}$. Flux is constant. Find the full-load speed and the speed regulation.
:::given $V = 220$ V, $R_a = 0.5\ \Omega$, $N_0 = 1000$ rpm, $I_{a,FL} = 40$ A
:::find $N_{FL}$ and % regulation
:::step No-load back emf ($I_a \approx 0$).
$E_{b0} \approx 220$ V
:::step Full-load drop.
$40 \times 0.5 = 20$ V
:::step Full-load back emf.
$220 - 20 = 200$ V
:::step Speed ∝ $E_b$ (flux constant). $\fx{N_{FL} = N_0 \times E_{b,FL}/E_{b0}}$
$1000 \times 200 \div 220 = 909$ rpm
:::step Speed regulation. $\fx{(N_0 - N_{FL})/N_{FL} \times 100}$
$(1000 - 909) \div 909 \times 100 = 10$ %
:::answer $\ans{N_{FL} \approx 909\ \text{rpm; regulation} \approx 10\ \%}$
```

```definition
**Speed regulation** of a motor:
$$\%\ \text{speed regulation} = \frac{N_{NL} - N_{FL}}{N_{FL}}\times 100$$
Small value → steady speed.
```

## Series motor

Now the field is in **series** with the armature, so the field current **is** the armature current. Before the iron saturates, flux is proportional to current: $\phi \propto I_a$. This one fact changes everything.

**Torque.** $T = K\phi I_a \propto I_a \times I_a = I_a^2$. Double the current → **four times** the torque. On the graph: a **parabola** at first. Once the iron saturates, $\phi$ stops rising and the curve straightens out ($T \propto I_a$).

**Speed.** $N \propto \dfrac{E_b}{\phi}$. Since $E_b \approx V$ is nearly constant and $\phi \propto I_a$:

$$N \propto \frac{1}{I_a}\quad\text{roughly}$$

- Heavy load → big current → big flux → **low speed**.
- Light load → small current → tiny flux → **very high speed**.

On the graph: a curve falling steeply, like a **hyperbola**.

```watchout
**Never start or run a series motor on no load** (or with a belt drive that can slip off). With no load, the current is tiny, the flux is nearly zero, and $N \propto 1/\phi$ makes the speed shoot up until the armature can burst. Series motors are always **directly coupled or geared** to their load.
```

```remember
- Series motor: **flux ∝ $I_a$** → $T \propto I_a^2$ (before saturation).
- **Very high starting torque.** Speed falls steeply with load: a **variable-speed** motor.
- $T \times N^2$ is roughly constant, so it naturally gives a big pull when slow and a high speed when lightly loaded.
- Uses: **electric traction** (trains, trams, metros), **cranes, hoists, lifts**, car **starter motors**: loads that need a huge pull at start.
```

```example Worked example 2: series motor torque
An unsaturated series motor gives $\given{50\ \text{N·m}}$ at $\given{20\ \text{A}}$. Find the torque at $\given{40\ \text{A}}$.
:::given $T_1 = 50$ N·m, $I_1 = 20$ A, $I_2 = 40$ A
:::find $T_2$
:::step Unsaturated, so $T \propto I^2$. Current ratio.
$40 \div 20 = 2$
:::step Square the ratio.
$2^2 = 4$
:::step New torque.
$4 \times 50 = 200$ N·m
:::answer $\ans{T_2 = 200\ \text{N·m}}$. (A shunt motor would give only 100 N·m.)
```

```example Worked example 3: series motor speed
A $\given{230\ \text{V}}$ series motor has total resistance ($R_a + R_{se}$) of $\given{0.5\ \Omega}$. It runs at $\given{800\ \text{rpm}}$ taking $\given{40\ \text{A}}$. Find its speed when the load is reduced so that it takes $\given{20\ \text{A}}$. Assume flux ∝ current.
:::given $V = 230$ V, $R = 0.5\ \Omega$, $N_1 = 800$ rpm, $I_1 = 40$ A, $I_2 = 20$ A
:::find $N_2$
:::step Back emf at 40 A.
$230 - 40 \times 0.5 = 210$ V
:::step Back emf at 20 A.
$230 - 20 \times 0.5 = 220$ V
:::step Flux ratio $\phi_1/\phi_2 = I_1/I_2$.
$40 \div 20 = 2$
:::step $\fx{N_2 = N_1 \times (E_{b2}/E_{b1}) \times (\phi_1/\phi_2)}$
$800 \times (220 \div 210) \times 2 = 1676$ rpm
:::answer $\ans{N_2 \approx 1676\ \text{rpm}}$. Half the current, more than double the speed.
```

### A series motor on AC: the universal motor

Connect a series motor to AC. The current reverses every half-cycle. But the field is in series, so it reverses **at the very same moment**. $\phi$ and $I_a$ change sign together, and their product $T \propto \phi I_a$ stays **positive**.

So the torque **pulsates** (at twice the supply frequency) but always acts in **one direction**. With a laminated field (to cut eddy currents), such a motor runs on both AC and DC. It is the **universal motor**, found in mixers, drills, hair dryers and vacuum cleaners, where its high speed is useful.

A **shunt** motor on AC does not work well. Its field has many turns, so it is highly inductive, and its current lags far behind the armature current. The two are out of step, and the torque is poor.

## Compound motors

A compound motor has both fields, so its personality lies **in between**.

**Cumulative compound.** As load rises, the series field adds flux. So the torque rises faster than in a shunt motor (good starting torque), and the speed falls more than a shunt motor's. But thanks to the shunt field, there is always some flux, so it has a **definite, safe no-load speed**. Uses: **presses, shears, punches, rolling mills, elevators**: loads with sudden heavy peaks, often with a flywheel.

**Differential compound.** As load rises, the series field **removes** flux. Less flux pushes the speed **up**, which can exactly make up for the $I_aR_a$ drop. So the speed can stay **flat** from no load to full load: **zero speed regulation**. But it is **unstable**: on overload the flux can collapse and the speed race, and at starting the heavy current in the series field may overpower the shunt field and start the motor the **wrong way**. So it is seldom used.

```remember
The **differential compound motor** is the answer to "which DC motor can give zero (or nearly zero) speed regulation?" Its falling flux makes up for the $I_aR_a$ drop.
```

## All in one table

```formula
| | Shunt | Series | Cumulative compound | Differential compound |
|---|---|---|---|---|
| Flux with load | constant | ∝ $I_a$ | rises | falls |
| $T$ vs $I_a$ | straight line | $\propto I_a^2$, then straight | in between | less than shunt |
| Speed vs load | nearly constant | falls steeply | falls moderately | nearly constant (can rise) |
| Starting torque | medium | **very high** | high | low |
| No load | safe | **dangerous** | safe | — |
| Uses | lathe, fan, pump | traction, crane, hoist | press, shear, rolling mill | rarely used |
```

## Why use a DC motor at all?

AC induction motors are cheaper, tougher and need less upkeep. DC motors are chosen when the load needs:

- **wide and smooth speed control**, above and below base speed (the main reason);
- **high starting torque** (series motor in traction);
- quick starting, reversing and braking.

So DC motors are found in steel and paper mills, traction, cranes and variable-speed drives, though power-electronic AC drives are now replacing many of them.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Shunt: flux constant, $T \propto I_a$, **constant speed**; lathes, fans, pumps.
- Series: $T \propto I_a^2$, **highest starting torque**, speed $\propto 1/I_a$; **never on no load**; traction, cranes, hoists.
- Series motor on AC: **unidirectional pulsating** torque at $2f$ → universal motor.
- Cumulative compound: presses, shears, rolling mills.
- Differential compound: **zero speed regulation**, but unstable.
- DC motor preferred for **wide speed control**.
```

```watchout
- Shunt motor speed–torque: nearly **horizontal** drooping line. Series: steep falling curve (hyperbola-like). Don't swap them.
- A series motor on AC gives pulsating but **one-way** torque, not alternating torque.
- $T \propto I^2$ only **before saturation**.
```
