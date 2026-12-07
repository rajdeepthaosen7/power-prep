## Three kinds of motor, three personalities

The way the field is connected decides how flux changes with load, and so how **torque** and **speed** behave. Use the two equations from topic 5:

$$T = K\phi I_a, \qquad N \propto \frac{V - I_aR_a}{\phi}$$

## Shunt motor (and separately excited motor)

The field is across the constant supply, so its current, and the flux $\phi$, stay **constant**.

- **Torque:** $T \propto I_a$ → a straight line through the origin.
- **Speed:** only the small $I_aR_a$ drop changes with load, so speed falls only a little (about 5–10 % from no load to full load). Armature reaction weakens the flux slightly, which partly cancels the drop.

```remember
- The speed–torque (or torque–speed) graph of a shunt motor is a **nearly horizontal, slightly drooping straight line**.
- It is called a **constant-speed** motor.
- Uses: lathes and machine tools, fans, centrifugal pumps, conveyors — loads that want steady speed.
```

```example Shunt motor speed on load
:::given
Shunt motor, 220 V, $R_a = 0.5\ \Omega$; no-load $I_a \approx 0$ at 1000 rpm; full load $I_a = 40$ A (flux constant).
:::find
Full-load speed.
:::step No-load $E_b$
$\approx 220$ V
:::step Full-load $E_b = 220 - 40\times0.5$
$200$ V
:::step Speed ∝ $E_b$: $1000\times200/220$
$909$ rpm
:::answer
About 909 rpm, a 9 % drop.
```

## Series motor

The field carries the armature current, so (before saturation) $\phi \propto I_a$.

- **Torque:** $T \propto \phi I_a \propto I_a^2$ before saturation; after saturation $\phi$ stops rising and $T \propto I_a$.
- **Speed:** $N \propto \dfrac{E_b}{\phi} \propto \dfrac{1}{I_a}$ roughly. Heavy load → large current → large flux → **low speed**. Light load → small current → tiny flux → **very high speed**.

```remember
- Very high **starting torque** (torque ∝ $I^2$).
- Speed changes a lot with load: a **variable-speed** motor.
- **Never start or run a series motor without load** (or on a belt that can slip off): at no load the flux is almost zero and the speed rises dangerously (runaway).
- Uses: **electric traction** (trains, trams), cranes, hoists, lifts, car starter motors — loads that need a big pull at start.
```

```example Series motor torque
:::given
Series motor (unsaturated) gives 50 N·m at 20 A.
:::find
Torque at 40 A.
:::step $T \propto I^2$: current ratio
$40/20 = 2$
:::step Square it
$2^2 = 4$
:::answer
$4\times50 = 200$ N·m.
```

### Series motor on AC: the universal motor

If a series motor is connected to AC, the current reverses every half-cycle. But the field (in series) reverses **at the same moment**, so $\phi$ and $I_a$ change sign together and $T \propto \phi I_a$ stays **positive**. The torque **pulsates** (at twice the supply frequency) but always in **one direction**. With a laminated field, such a motor works on both AC and DC: the **universal motor** (mixers, drills, vacuum cleaners).

A shunt motor on AC does not work well: its highly inductive field current lags far behind the armature current, so the torque is poor.

## Compound motors

```formula
| Motor | Behaviour | Uses |
|---|---|---|
| **Cumulative compound** | between shunt and series: good starting torque, speed falls more than shunt but has a definite no-load speed (safe) | presses, shears, punches, rolling mills — loads with sudden heavy peaks, often with a flywheel |
| **Differential compound** | series field weakens the flux as load rises, so speed can be held **flat** (even rising) | seldom used: unstable, and at start the series field may overpower the shunt field and reverse it |
```

```remember
The **differential compound motor** is the one that can give **zero speed regulation** (constant speed from no load to full load) without any controller: its falling flux makes up for the $I_aR_a$ drop. But it is unstable, so in practice it is rarely used.
```

## Summary of characteristics

```formula
| | Shunt | Series | Cumulative compound |
|---|---|---|---|
| Flux | constant | ∝ $I_a$ | rises with load |
| $T$ vs $I_a$ | straight line | parabola ($\propto I_a^2$), then straight | in between |
| Speed vs load | nearly constant | falls steeply; very high at light load | falls moderately |
| Starting torque | medium | very high | high |
| No load | safe | **dangerous** | safe |
| Typical use | lathe, fan, pump | traction, crane, hoist | press, shear, rolling mill |
```

## Why use a DC motor at all?

AC induction motors are cheaper and need less upkeep. DC motors are chosen when the load needs:
- **wide and smooth speed control** (above and below base speed) — the main reason;
- **high starting torque** (series motor in traction);
- quick reversing and braking.

So DC motors appear in steel mills, paper mills, traction, cranes and variable-speed drives (though power-electronic AC drives are replacing them).

## Quick revision

```remember
- Shunt: constant speed, $T \propto I_a$; lathes, fans.
- Series: $T \propto I_a^2$, very high starting torque, speed falls steeply; never at no load; traction, cranes.
- Series motor on AC: unidirectional pulsating torque (universal motor).
- Cumulative compound: presses, shears. Differential compound: can give zero regulation, but unstable.
- DC motor preferred mainly for wide, smooth speed control.
```

```watchout
- "Torque–speed of a shunt motor" is a nearly **horizontal** drooping line, not a hyperbola (that is the series motor).
- A series motor on AC does **not** give alternating torque; it is pulsating but one-way.
```
