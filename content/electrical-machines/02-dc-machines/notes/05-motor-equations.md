## How a DC motor turns

Feed DC to both the field and the armature. Each armature conductor now carries current in the field of a pole, so it feels a force $F = BIl$ (Fleming's **left-hand** rule). All the conductors under N poles are pushed one way round, and all those under S poles carry opposite current (thanks to the commutator) in opposite field, so they are pushed the **same** way round. The forces add up to a **torque**, and the armature turns.

## Back emf

Once the armature turns, its conductors cut the flux, so an emf is induced in them, exactly as in a generator. By Lenz's law this emf **opposes** the applied voltage. It is called the **back emf** $E_b$.

```formula
$$E_b = \frac{P\phi ZN}{60A} = K\phi\omega$$
Same formula as the generator emf.
```

The supply must overcome both the back emf and the armature resistance drop:

```formula
$$V = E_b + I_aR_a \quad\Rightarrow\quad I_a = \frac{V - E_b}{R_a}$$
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
$I_a = 40$ A.
```

### Why back emf is a good thing

The back emf makes the motor **self-regulating**:
- More load → motor slows a little → $E_b$ falls → $(V - E_b)$ rises → more current → more torque, until torque matches the load.
- Less load → motor speeds up → $E_b$ rises → less current.

At the instant of **starting**, the armature is still, so $E_b = 0$ and $I_a = V/R_a$, which is huge. In the example above it would be $220/0.5 = 440$ A, eleven times the running current. That is why a **starter** is needed (topic 7).

## Power: the electrical becomes mechanical

Multiply the voltage equation by $I_a$:

```formula
$$VI_a = E_bI_a + I_a^2R_a$$
- $VI_a$ = power given to the armature
- $I_a^2R_a$ = copper loss in the armature
- $E_bI_a$ = **gross mechanical power developed** $= T\omega$
```

## Torque equation

From $E_bI_a = T\omega$ and $E_b = K\phi\omega$:

```formula
$$T = \frac{E_bI_a}{\omega} = K\phi I_a \qquad\text{(N·m)}, \qquad K = \frac{PZ}{2\pi A}$$
So **torque ∝ flux × armature current**.
```

```remember
In SI units the **same** constant $K\phi$ appears in $E_b = K\phi\omega$ (V per rad/s) and in $T = K\phi I_a$ (N·m per A). Find it once, use it for both.
```

```example Torque from no-load speed
:::given
230 V separately excited motor; no-load speed 1400 rpm ($I_aR_a$ neglected); field constant.
:::find
Torque when $I_a = 8$ A.
:::step Speed in rad/s: $1400\times2\pi/60$
$146.6$ rad/s
:::step At no load $E_b = V$, so $K\phi = 230/146.6$
$1.569$ V·s/rad
:::step $T = K\phi I_a = 1.569\times8$
$12.55$ N·m
:::answer
12.55 N·m. Check by power: $E_bI_a/\omega = 230\times8/146.6 = 12.55$ ✓.
```

```example Torque at standstill gives K
:::given
Separately excited motor, $R_a = 0.05\ \Omega$, field constant. At 100 V it gives 500 N·m at zero speed.
:::find
No-load speed at 150 V.
:::step At zero speed $E_b = 0$, so $I_a = 100/0.05$
$2000$ A
:::step $K\phi = T/I_a = 500/2000$
$0.25$
:::step No load: $E_b \approx V = 150$, so $\omega = 150/0.25$
$600$ rad/s
:::answer
600 rad/s.
```

## Speed equation

From $V = E_b + I_aR_a$ and $E_b = K\phi\omega$:

```formula
$$\omega = \frac{V - I_aR_a}{K\phi}, \qquad N \propto \frac{E_b}{\phi} = \frac{V - I_aR_a}{\phi}$$
```

Three handles to change speed: the supply voltage $V$, the armature circuit resistance, and the flux $\phi$. Notice the flux is in the **denominator**: **less flux → higher speed**. (Topic 7 uses this.)

For comparing two operating points of the same motor:

```formula
$$\frac{N_2}{N_1} = \frac{E_{b2}}{E_{b1}}\times\frac{\phi_1}{\phi_2}$$
```

```example Speed after a supply dip (constant torque)
:::given
400 V, 15 A, 1500 rpm; $R_a = 1.2\ \Omega$; supply falls 10 %; field and load torque unchanged.
:::find
New speed.
:::step Same torque and same flux → same current
$I_a = 15$ A
:::step Drop
$15\times1.2 = 18$ V
:::step $E_{b1} = 400 - 18$
$382$ V
:::step $E_{b2} = 360 - 18$
$342$ V
:::step Speed ∝ $E_b$: $1500\times342/382$
$1343$ rpm
:::answer
About 1343 rpm. Scaling speed with voltage (1350 rpm) is wrong, because the 18 V drop does not shrink with the voltage.
```

## Quick revision

```remember
- $V = E_b + I_aR_a$; $E_b = K\phi\omega$; $T = K\phi I_a$; $E_bI_a = T\omega$.
- Speed $\propto (V - I_aR_a)/\phi$: weaker field → faster.
- Starting: $E_b = 0$, so current $= V/R_a$ (very large).
```

```watchout
- Use $\omega$ in rad/s with $K\phi$; convert rpm by × $2\pi/60$.
- For "speed after change", subtract $I_aR_a$ before scaling.
```
