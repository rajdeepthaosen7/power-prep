## Back emf and current

A motor's armature also cuts flux while it turns, so it generates an emf that **opposes** the supply: the **back emf** $E_b$.

```formula
$$V = E_b + I_aR_a \quad\Rightarrow\quad I_a = \frac{V - E_b}{R_a}, \qquad E_b = K\phi\omega$$
```

```example Armature current
:::given
220 V motor, $R_a = 0.5\ \Omega$, $E_b = 200$ V.
:::find
$I_a$.
:::step Voltage left for the resistance
$220 - 200 = 20$ V
:::step Divide by $R_a$
$20/0.5 = 40$ A
:::answer
$I_a = 40$ A. At standstill ($E_b = 0$) it would be $220/0.5 = 440$ A, which is why a starter is needed.
```

## Torque and speed

```formula
$$T = K\phi I_a, \qquad \omega = \frac{V - I_aR_a}{K\phi}, \qquad N \propto \frac{E_b}{\phi}$$
In SI units the **same** $K\phi$ (V·s/rad) links both: $E_b = K\phi\omega$ and $T = K\phi I_a$, so $E_bI_a = T\omega$ (power).
```

```example Torque from no-load speed
:::given
230 V separately excited motor, no-load speed 1400 rpm ($I_aR_a$ neglected), field constant.
:::find
Torque at $I_a = 8$ A.
:::step Speed in rad/s
$\omega = 1400\times2\pi/60 = 146.6$ rad/s
:::step Motor constant
$K\phi = 230/146.6 = 1.569$ V·s/rad
:::step Torque
$T = 1.569\times8 = 12.55$ N·m
:::answer
12.55 N·m. Check by power: $230\times8/146.6 = 12.55$ ✓.
```

```example Speed after a supply dip (constant torque)
:::given
400 V, 15 A, 1500 rpm, $R_a = 1.2\ \Omega$; supply falls 10 %, field and load torque unchanged.
:::find
New speed.
:::step Same torque, same field → same current
$I_a = 15$ A
:::step Back emf before
$400 - 15\times1.2 = 400 - 18 = 382$ V
:::step Back emf after
$360 - 18 = 342$ V
:::step Speed ∝ back emf
$1500\times342/382 = 1343$ rpm
:::answer
About 1343 rpm (not 1350: the $I_aR_a$ drop does not scale with voltage).
```

## Characteristics and uses

```formula
| Motor | $T$ vs $I_a$ | Speed vs load | Uses |
|---|---|---|---|
| **Shunt** (or separately excited) | $T \propto I_a$ | nearly constant, drooping straight line (5–10 % drop) | lathes, fans, pumps, constant speed |
| **Series** | $T \propto I_a^2$ (before saturation), $\propto I_a$ after | speed falls steeply with load; **dangerous at no load** | traction, cranes, hoists, car starters (high starting torque) |
| **Cumulative compound** | between the two | falls more than shunt | presses, shears, rolling mills (flywheel loads) |
| **Differential compound** | | can be made flat (zero regulation) but unstable | rarely used |
```

```remember
- A DC motor is chosen over an AC motor mainly for **wide, smooth speed control** (variable-speed drives).
- A series motor on AC still runs (field and armature reverse together): torque is **pulsating but unidirectional**; this is the **universal motor**.
- A series motor must **never be started or run without load** (speed runs away). A shunt motor's field must **never open** while running (flux → residual only, speed shoots up).
```

```watchout
- Use rad/s, not rpm, when you equate $E = K\omega$ and $T = KI$.
- "Speed ∝ voltage" is only roughly true; subtract $I_aR_a$ first.
```
