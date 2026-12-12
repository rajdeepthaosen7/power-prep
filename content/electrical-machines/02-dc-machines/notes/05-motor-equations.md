## Same machine, reverse job

A DC motor is built exactly like a DC generator. The only difference is what goes in and what comes out.

- A **generator** takes in mechanical power (something turns its shaft) and gives out electrical power.
- A **motor** takes in electrical power (we connect it to a supply) and gives out mechanical power.

So everything you learned in topics 1 to 4 still holds. Let us see what happens when we connect a still motor to a DC supply.

## Why the armature turns

Feed DC to the field: the poles become magnets. Feed DC to the armature: its conductors carry current. Now we have **current-carrying conductors sitting in a magnetic field**, and such a conductor feels a force (topic 1):

$$F = BIl$$

The direction is given by Fleming's **left-hand** rule.

Now look at all the conductors together. Those under the N poles are pushed one way round the shaft. Those under the S poles sit in the opposite field, but thanks to the commutator they also carry the opposite current. Opposite field and opposite current means the force is in the **same** direction round the shaft. So every active conductor pushes the armature the same way. Their forces add up to a **torque**, and the armature turns.

## The back emf: the motor is also a generator

Here is the key idea of this whole topic. Once the armature turns, its conductors are **cutting flux**. So, exactly as in a generator, an emf is induced in them, $E = P\phi ZN/60A$.

Which way does this emf point? By Lenz's law, it **opposes** what is causing it. What is causing it is the current pushed in by the supply. So this emf pushes **against** the supply voltage. We call it the **back emf**, $E_b$.

```definition
**Back emf $E_b$:** the emf induced in the armature of a running motor. It opposes the applied voltage.
$$E_b = \frac{P\phi ZN}{60A} = K\phi\omega,\qquad K = \frac{PZ}{2\pi A}$$
$\omega$ = speed in rad/s $= 2\pi N/60$.
```

The supply voltage $V$ has two jobs: overcome the back emf, and push the current through the armature resistance. So:

```formula
$$V = E_b + I_aR_a\qquad\Rightarrow\qquad I_a = \frac{V - E_b}{R_a}$$
(Compare with the generator: $V = E - I_aR_a$. The sign of $I_aR_a$ flips because the current flows the other way.)
```

Read the second form carefully. The current is set by the **difference** between $V$ and $E_b$, not by $V$ alone. Because $R_a$ is tiny, a small difference gives a healthy current.

```example Worked example 1: armature current
A $\given{220\ \text{V}}$ DC motor has $R_a = \given{0.5\ \Omega}$. When running, its back emf is $\given{200\ \text{V}}$. Find the armature current. What would the current be at the moment of starting?
:::given $V = 220$ V, $R_a = 0.5\ \Omega$, $E_b = 200$ V
:::find $I_a$ running, and at start
:::step Voltage left to push current through $R_a$. $\fx{V - E_b}$
$220 - 200 = 20$ V
:::step Running current. $\fx{I_a = (V - E_b)/R_a}$
$20 \div 0.5 = 40$ A
:::step At start the armature is still, so $E_b = 0$.
$220 \div 0.5 = 440$ A
:::answer $\ans{40\ \text{A running; 440 A at start}}$, eleven times the running current.
```

### Why the back emf is a blessing

**1. It makes the motor self-regulating.** Suppose the load on the shaft increases.

- The motor slows down a little.
- Slower speed → smaller $E_b$ (since $E_b \propto N$).
- Smaller $E_b$ → bigger $(V - E_b)$ → bigger current.
- Bigger current → bigger torque. The motor settles where its torque again equals the load torque.

Take the load off and the reverse happens: it speeds up, $E_b$ rises, current falls. The motor draws just the current the load needs.

**2. It explains why a starter is needed.** At start, $E_b = 0$, so $I_a = V/R_a$, which is huge (440 A in the example). This would burn the armature and the commutator. So we add resistance at start, and cut it out as the back emf builds up. That is the **starter** (topic 7).

## Power flow: where the electrical power goes

Multiply the voltage equation by $I_a$:

$$VI_a = E_bI_a + I_a^2R_a$$

Each term has a meaning:

- $VI_a$ is the electrical power **put into** the armature;
- $I_a^2R_a$ is the power **wasted** as heat in the armature resistance (copper loss);
- $E_bI_a$ is what is left: the power **converted** to mechanical form. This is the **gross mechanical power developed**, $P_m$.

![Power flow in a DC motor](fig:em2-power-flow)

```formula
$$P_m = E_bI_a = T\,\omega$$
Not all of $P_m$ reaches the shaft: iron loss and friction-windage loss are taken from it first. What reaches the shaft is the **output** (shaft) power.
$$\text{Shaft power} = P_m - (\text{iron} + \text{mechanical losses})$$
```

```remember
**Maximum mechanical power** is developed when $E_b = V/2$, i.e. $I_aR_a = V/2$. At that point half the input is lost in $R_a$, so efficiency is below 50 %. A real motor never runs there; it is a theory question only.
```

## The torque equation

Put the two expressions for $P_m$ together: $E_bI_a = T\omega$. Now substitute $E_b = K\phi\omega$:

$$K\phi\omega \times I_a = T\omega$$

The $\omega$ cancels:

```formula
$$T = K\phi I_a\qquad(\text{N·m}),\qquad K = \frac{PZ}{2\pi A}$$
**Torque ∝ flux × armature current.**
In practical form: $T = 0.159\,\dfrac{P\phi Z I_a}{A}$ N·m.
```

```remember
In SI units, the **same** number $K\phi$ appears in $E_b = K\phi\omega$ (volts per rad/s) and in $T = K\phi I_a$ (newton-metres per ampere). Find it once from one equation and use it in the other. This trick solves most 1-mark torque questions.
```

```example Worked example 2: torque from the no-load speed
A $\given{230\ \text{V}}$ separately excited motor runs at $\given{1400\ \text{rpm}}$ on no load (neglect $I_aR_a$ at no load). The field is constant. Find the torque when the armature current is $\given{8\ \text{A}}$.
:::given $V = 230$ V, $N_0 = 1400$ rpm, $I_a = 8$ A
:::find $T$
:::step Convert speed to rad/s. $\fx{\omega = 2\pi N/60}$
$2 \times 3.1416 \times 1400 \div 60 = 146.6$ rad/s
:::step At no load $E_b \approx V$. Find $K\phi$. $\fx{K\phi = E_b/\omega}$
$230 \div 146.6 = 1.569$ V·s/rad
:::step Torque. $\fx{T = K\phi I_a}$
$1.569 \times 8 = 12.55$ N·m
:::answer $\ans{T = 12.55\ \text{N·m}}$. Check by power: $230 \times 8 / 146.6 = 12.55$ ✓
```

```example Worked example 3: torque at standstill gives K
A separately excited motor has $R_a = \given{0.05\ \Omega}$ and constant field. With $\given{100\ \text{V}}$ applied and the rotor held still, it gives $\given{500\ \text{N·m}}$. Find its no-load speed at $\given{150\ \text{V}}$.
:::given $R_a = 0.05\ \Omega$, $V_1 = 100$ V, $T = 500$ N·m at $\omega = 0$, $V_2 = 150$ V
:::find $\omega_0$ at 150 V
:::step At standstill $E_b = 0$, so $I_a = V/R_a$.
$100 \div 0.05 = 2000$ A
:::step $K\phi$ from torque. $\fx{K\phi = T/I_a}$
$500 \div 2000 = 0.25$
:::step At no load $E_b \approx V$. $\fx{\omega = E_b/K\phi}$
$150 \div 0.25 = 600$ rad/s
:::answer $\ans{\omega_0 = 600\ \text{rad/s}}$ (about 5730 rpm)
```

## The speed equation

Turn $V = E_b + I_aR_a$ round, and put $E_b = K\phi\omega$:

```formula
$$\omega = \frac{V - I_aR_a}{K\phi}\qquad\text{or}\qquad N \propto \frac{V - I_aR_a}{\phi} = \frac{E_b}{\phi}$$
```

This little equation is the most important one for motors. It shows the **three handles** you have on speed:

1. **Supply voltage $V$:** more voltage → more speed.
2. **Armature circuit resistance:** more resistance → bigger drop → less speed.
3. **Flux $\phi$:** it is in the **denominator**. **Less flux → MORE speed.** This surprises everyone the first time. Think of it this way: with weaker flux, the motor has to spin faster to make the same back emf to balance $V$.

```watchout
**Never open the field of a running shunt motor.** $\phi$ falls to the small residual value, and $N \propto 1/\phi$ shoots up. The motor races to a dangerous speed. (This is why starters have a no-volt coil in the field circuit, topic 7.)
```

To compare two operating points of the same motor:

```formula
$$\frac{N_2}{N_1} = \frac{E_{b2}}{E_{b1}}\times\frac{\phi_1}{\phi_2}$$
For a shunt motor with constant field, $\phi_1 = \phi_2$, so $N_2/N_1 = E_{b2}/E_{b1}$.
```

```example Worked example 4: speed after a supply dip (constant torque)
A motor runs at $\given{1500\ \text{rpm}}$ taking $\given{15\ \text{A}}$ from $\given{400\ \text{V}}$. $R_a = \given{1.2\ \Omega}$. The supply falls by $\given{10\ \%}$. The field and the load torque do not change. Find the new speed.
:::given $V_1 = 400$ V, $I_a = 15$ A, $N_1 = 1500$ rpm, $R_a = 1.2\ \Omega$, $V_2 = 360$ V
:::find $N_2$
:::step Same torque and same flux, so same current ($T = K\phi I_a$).
$I_a = 15$ A
:::step Armature drop.
$15 \times 1.2 = 18$ V
:::step Old back emf.
$400 - 18 = 382$ V
:::step New back emf.
$360 - 18 = 342$ V
:::step Speed ∝ $E_b$. $\fx{N_2 = N_1 \times E_{b2}/E_{b1}}$
$1500 \times 342 \div 382 = 1343$ rpm
:::answer $\ans{N_2 \approx 1343\ \text{rpm}}$. The trap answer 1350 rpm scales speed with $V$; it forgets that the 18 V drop does not shrink.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Back emf opposes the supply (Lenz); $E_b = K\phi\omega$; $V = E_b + I_aR_a$.
- At start $E_b = 0$ → current $V/R_a$ is very large → starter needed.
- $T = K\phi I_a$; same $K\phi$ in V·s/rad and N·m/A.
- Gross mechanical power $= E_bI_a = T\omega$.
- $N \propto E_b/\phi$: weaker field → higher speed. Open field → runaway.
- Maximum power developed when $E_b = V/2$.
- Back emf makes the motor self-regulating.
```

```watchout
- Convert rpm to rad/s before using $K\phi$: multiply by $2\pi/60$.
- Subtract $I_aR_a$ **before** scaling speed with voltage.
- Motor: $V = E_b + I_aR_a$. Generator: $V = E - I_aR_a$. Don't mix the signs.
```
