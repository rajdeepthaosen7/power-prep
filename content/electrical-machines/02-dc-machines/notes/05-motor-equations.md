## Same machine, reverse job

A DC motor is built exactly like a DC generator. The only difference is what goes in and what comes out.

- A **generator** takes in mechanical power (something turns its shaft) and gives out electrical power.
- A **motor** takes in electrical power (we connect it to a supply) and gives out mechanical power.

So everything you learned in topics 1 to 4 still holds. Let us see what happens when we connect a still motor to a DC supply.

## Why the armature turns

Feed DC to the field: the poles become magnets. Feed DC to the armature: its conductors carry current. Now we have **current-carrying conductors sitting in a magnetic field**, and such a conductor feels a force (topic 1):

$$F = BIl$$

Here $B$ is the flux density in tesla (e.g. 0.8 T), $I$ the current in the conductor in amperes, and $l$ its active length in metres. The direction is given by Fleming's **left-hand** rule.

![Forces on the armature conductors: under N they are pushed one way, under S (with reversed current) the same way round](fig:em2-motor-torque)

Now look at all the conductors together. Those under the N poles are pushed one way round the shaft. Those under the S poles sit in the opposite field, but thanks to the commutator they also carry the opposite current. Opposite field and opposite current means the force is in the **same** direction round the shaft. So every active conductor pushes the armature the same way. Their forces add up to a **torque**, and the armature turns. Without the commutator, the forces under S would push back and the armature would just rock to and fro.

## The back emf: the motor is also a generator

Here is the key idea of this whole topic. Once the armature turns, its conductors are **cutting flux**. So, exactly as in a generator, an emf is induced in them, $E = P\phi ZN/60A$.

Which way does this emf point? By Lenz's law, it **opposes** what is causing it. What is causing it is the current pushed in by the supply. So this emf pushes **against** the supply voltage. We call it the **back emf**, $E_b$.

```definition
**Back emf $E_b$ (volts):** the emf induced in the armature of a running motor. It opposes the applied voltage.
$$E_b = \frac{P\phi ZN}{60A} = K\phi\omega,\qquad K = \frac{PZ}{2\pi A}$$
$\omega$ = speed in rad/s $= 2\pi N/60$ (1500 rpm is 157 rad/s).
```

The supply voltage $V$ has two jobs: overcome the back emf, and push the current through the armature resistance. Kirchhoff's voltage law round the armature circuit gives:

```formula
$$V = E_b + I_aR_a\qquad\Rightarrow\qquad I_a = \frac{V - E_b}{R_a}$$
(Compare with the generator: $V = E - I_aR_a$. The sign of $I_aR_a$ flips because the current flows the other way.)
```

![At the first instant Eb = 0 and only Ra limits the current; running, only the small difference V − Eb drives it](fig:em2-motor-circuit)

Read the second form carefully. The current is set by the **difference** between $V$ and $E_b$, not by $V$ alone. Because $R_a$ is tiny, a small difference gives a healthy current.

```example Worked example 1: armature current
A $\given{230\ \text{V}}$ DC motor has $R_a = \given{0.4\ \Omega}$. When running, its back emf is $\given{218\ \text{V}}$. Find the armature current. What would the current be at the moment of starting?
:::given $V = 230$ V, $R_a = 0.4\ \Omega$, $E_b = 218$ V
:::find $\find{I_a}$ running, and at start
:::idea The turning armature makes its own voltage against the supply. Only the small rest drives the current. At standstill there is no such brake.
:::step Voltage left to push current through $R_a$. $\fx{V - E_b}$
$230 - 218 = 12$ V
:::step Running current. $\fx{I_a = (V - E_b)/R_a}$
$12 \div 0.4 = 30$ A
:::step At start the armature is still, so $E_b = 0$.
$230 \div 0.4 = 575$ A
:::answer $\ans{30\ \text{A running; 575 A at start}}$, about nineteen times the running current.
:::remember **I_a = (V − E_b)/R_a.** That is why a starter is needed.
```

### Why the back emf is a blessing

**1. It makes the motor self-regulating.** Suppose the load on the shaft increases.

![The self-regulating loop: more load → lower speed → lower Eb → more current → more torque](fig:em2-self-regulation)

- The motor slows down a little.
- Slower speed → smaller $E_b$ (since $E_b$ goes with $N$).
- Smaller $E_b$ → bigger $(V - E_b)$ → bigger current.
- Bigger current → bigger torque. The motor settles where its torque again equals the load torque.

Take the load off and the reverse happens: it speeds up, $E_b$ rises, current falls. The motor draws just the current the load needs, a bit like a cyclist who pedals harder going uphill without being told to.

**2. It explains why a starter is needed.** At start, $E_b = 0$, so $I_a = V/R_a$, which is huge (575 A in the example). This would burn the armature and the commutator. So we add resistance at start, and cut it out as the back emf builds up. That is the **starter** (topic 7).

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

### Maximum mechanical power: derived

How large can $P_m$ get? Write it in terms of $I_a$ alone, using $E_b = V - I_aR_a$:

$$P_m = E_bI_a = (V - I_aR_a)\,I_a = VI_a - I_a^2R_a$$

This is a hill-shaped curve (a parabola turned upside down): zero at $I_a = 0$ and again at $I_a = V/R_a$ (standstill, $E_b = 0$). The top of a hill is where its slope is zero. Differentiate with respect to $I_a$ and set to zero:

$$\frac{dP_m}{dI_a} = V - 2I_aR_a = 0\quad\Rightarrow\quad I_aR_a = \frac{V}{2}$$

Then $E_b = V - I_aR_a = V/2$ as well.

![Pm against Ia: a hill with its top at Ia = V/2Ra, where Eb = V/2](fig:em2-pm-curve)

```formula
Maximum mechanical power is developed when
$$E_b = \frac{V}{2}\quad\text{i.e.}\quad I_a = \frac{V}{2R_a},\qquad P_{m,max} = \frac{V^2}{4R_a}$$
```

```remember
At maximum power, half the input is lost in $R_a$, so efficiency is **below 50 %**. A real motor never runs there (the current would be enormous); it works far down the left side of the hill, with $E_b$ about 90 to 95 % of $V$. It is a theory question only.
```

```example Worked example 2: maximum mechanical power
A $\given{240\ \text{V}}$ motor has $R_a = \given{0.5\ \Omega}$. Find the armature current and the power developed when $P_m$ is at its largest.
:::given $V = 240$ V, $R_a = 0.5\ \Omega$
:::find $\find{I_a}$ and $\find{P_{m,max}}$
:::idea Maximum power comes when half the voltage is lost in the armature. Only half the input is useful, so nobody runs a motor like this.
:::step Back emf at the peak.
$E_b = 240 \div 2 = 120$ V
:::step Current at the peak. $\fx{I_a = V/(2R_a)}$
$240 \div 1 = 240$ A
:::step Power. $\fx{P_m = E_bI_a}$
$120 \times 240 = 28{,}800$ W
:::answer $\ans{I_a = 240\ \text{A},\ P_{m,max} = 28.8\ \text{kW}}$. Check: $V^2/(4R_a) = 57{,}600/2 = 28{,}800$ W ✓. Input is $240 \times 240 = 57.6$ kW, so half is wasted.
:::remember **E_b = V/2 for the most power, 50 % efficiency.**
```

## The torque equation

### Way 1: from power

Put the two expressions for $P_m$ together: $E_bI_a = T\omega$. Now substitute $E_b = K\phi\omega$:

$$K\phi\omega \times I_a = T\omega$$

The $\omega$ cancels:

```formula
$$T = K\phi I_a\qquad(\text{N·m}),\qquad K = \frac{PZ}{2\pi A}$$
**Torque is proportional to flux × armature current.**
In practical form: $T = 0.159\,\dfrac{P\phi Z I_a}{A}$ N·m (since $1/2\pi = 0.159$).
```

### Way 2: from the force on each conductor

It is good to see that the force picture gives the same answer.

**Step 1. Average flux density in the gap.** The total flux leaving all the poles is $P\phi$. It crosses the armature surface, whose area is circumference × length $= 2\pi r l$ ($r$ = armature radius, $l$ = length). So the average flux density is

$$B_{av} = \frac{P\phi}{2\pi r l}$$

**Step 2. Force on one conductor.** It carries $I_c = I_a/A$: $\;F = B_{av}\,\dfrac{I_a}{A}\,l$.

**Step 3. Torque from one conductor** = force × radius: $\;F r$.

**Step 4. All $Z$ conductors:**

$$T = Z \times \frac{P\phi}{2\pi r l}\times\frac{I_a}{A}\times l \times r = \frac{P\phi Z I_a}{2\pi A}$$

The $r$ and the $l$ cancel. Same result as Way 1. Good: energy and force agree.

```remember
In SI units, the **same** number $K\phi$ appears in $E_b = K\phi\omega$ (volts per rad/s) and in $T = K\phi I_a$ (newton-metres per ampere). Find it once from one equation and use it in the other. This trick solves most 1-mark torque questions.
```

```example Worked example 3: torque from the no-load speed
A $\given{220\ \text{V}}$ separately excited motor runs at $\given{1500\ \text{rpm}}$ on no load (neglect $I_aR_a$ at no load). The field is constant. Find the torque when the armature current is $\given{10\ \text{A}}$.
:::given $V = 220$ V, $N_0 = 1500$ rpm, $I_a = 10$ A
:::find $\find{T}$
:::idea One constant Kφ links both sides: volts per rad/s and torque per ampere. Get it from the no-load speed.
:::step Convert speed to rad/s. $\fx{\omega = 2\pi N/60}$
$2 \times 3.1416 \times 1500 = 9424.8$
$9424.8 \div 60 = 157.08$ rad/s
:::step At no load $E_b \approx V$. Find $K\phi$. $\fx{K\phi = E_b/\omega}$
$220 \div 157.08 = 1.4006$ V·s/rad
:::step Torque. $\fx{T = K\phi I_a}$
$1.4006 \times 10 = 14.0$ N·m
:::answer $\ans{T \approx 14.0\ \text{N·m}}$. Check by power: $220 \times 10 \div 157.08 = 14.0$ ✓
:::remember **E = Kφω, T = KφI.** Speed in rad/s.
```

```example Worked example 4: torque at standstill gives Kφ
A separately excited motor has $R_a = \given{0.1\ \Omega}$ and constant field. With $\given{50\ \text{V}}$ applied and the rotor held still, it gives $\given{400\ \text{N·m}}$. Find its no-load speed at $\given{200\ \text{V}}$.
:::given $R_a = 0.1\ \Omega$, $V_1 = 50$ V, $T = 400$ N·m at $\omega = 0$, $V_2 = 200$ V
:::find $\find{\omega_0}$ at 200 V
:::idea Held still, there is no back emf, so the current is simply V/R. The torque then gives Kφ, and Kφ gives the speed.
:::step At standstill $E_b = 0$, so $I_a = V/R_a$.
$50 \div 0.1 = 500$ A
:::step $K\phi$ from torque. $\fx{K\phi = T/I_a}$
$400 \div 500 = 0.8$
:::step At no load $E_b \approx V$. $\fx{\omega = E_b/K\phi}$
$200 \div 0.8 = 250$ rad/s
:::answer $\ans{\omega_0 = 250\ \text{rad/s}}$ (about 2390 rpm). The torque test at standstill and the no-load speed share the same $K\phi$.
:::remember **Standstill gives Kφ, Kφ gives ω₀.**
```

## The speed equation

Turn $V = E_b + I_aR_a$ round, and put $E_b = K\phi\omega$:

```formula
$$\omega = \frac{V - I_aR_a}{K\phi}\qquad\text{or}\qquad N \text{ is proportional to } \frac{V - I_aR_a}{\phi} = \frac{E_b}{\phi}$$
```

This little equation is the most important one for motors. It shows the **three handles** you have on speed:

1. **Supply voltage $V$:** more voltage → more speed.
2. **Armature circuit resistance:** more resistance → bigger drop → less speed.
3. **Flux $\phi$:** it is in the **denominator**. **Less flux → MORE speed.** This surprises everyone the first time. Think of it this way: with weaker flux, the motor has to spin faster to make the same back emf to balance $V$.

```watchout
**Never open the field of a running shunt motor.** $\phi$ falls to the small residual value, and with $\phi$ on the bottom of the speed equation the speed shoots up. The motor races to a dangerous speed. (This is why starters have a no-volt coil in the field circuit, topic 7.)
```

### Speed against torque: a straight line

Loads are described by the torque they need, so let us write speed in terms of torque. From $T = K\phi I_a$, the current is $I_a = T/K\phi$. Put this into the speed equation:

$$\omega = \frac{V - R_a T/K\phi}{K\phi} = \frac{V}{K\phi} - \frac{R_a}{(K\phi)^2}\,T$$

With $V$ and $\phi$ fixed, this is a **straight line**: it starts at the no-load speed $\omega_0 = V/K\phi$ and drops gently as torque rises. The slope $R_a/(K\phi)^2$ is small, because $R_a$ is small.

![Speed against torque for a constant-flux motor: a straight, gently falling line](fig:em2-nt-line)

```formula
$$\omega = \frac{V}{K\phi} - \frac{R_a}{(K\phi)^2}\,T\qquad(\text{constant }\phi)$$
No-load speed $\omega_0 = V/K\phi$; speed drop at torque $T$ is $R_aT/(K\phi)^2$.
```

```example Worked example 5: speed on load from the ω-T line
The motor of Worked example 3 ($K\phi = \given{1.4006}$, $V = \given{220\ \text{V}}$) has $R_a = \given{0.5\ \Omega}$. Find its speed when it delivers $\given{14\ \text{N·m}}$.
:::given $K\phi = 1.4006$, $V = 220$ V, $R_a = 0.5\ \Omega$, $T = 14$ N·m
:::find $\find{\omega}$ and $\find{N}$
:::idea Start from the no-load speed and take off a little for the armature drop.
:::step No-load speed. $\fx{\omega_0 = V/K\phi}$
$220 \div 1.4006 = 157.08$ rad/s
:::step $(K\phi)^2$.
$1.4006 \times 1.4006 = 1.9617$
:::step Speed drop. $\fx{R_aT/(K\phi)^2}$
$0.5 \times 14 = 7$
$7 \div 1.9617 = 3.57$ rad/s
:::step Speed on load.
$157.08 - 3.57 = 153.5$ rad/s
:::step In rpm. $\fx{N = 60\omega/2\pi}$
$153.5 \times 9.549 = 1466$ rpm
:::answer $\ans{N \approx 1466\ \text{rpm}}$. Check another way: $I_a = 10$ A, $E_b = 220 - 5 = 215$ V, $\omega = 215/1.4006 = 153.5$ ✓. The speed fell only about 2 %.
:::remember **ω = V/Kφ − R_aT/(Kφ)².**
```

To compare two operating points of the same motor:

```formula
$$\frac{N_2}{N_1} = \frac{E_{b2}}{E_{b1}}\times\frac{\phi_1}{\phi_2}$$
For a shunt motor with constant field, $\phi_1 = \phi_2$, so $N_2/N_1 = E_{b2}/E_{b1}$.
```

```example Worked example 6: speed after a supply dip (constant torque)
A separately excited motor runs at $\given{1200\ \text{rpm}}$ taking $\given{20\ \text{A}}$ from $\given{250\ \text{V}}$. $R_a = \given{0.5\ \Omega}$. The supply falls to $\given{200\ \text{V}}$. The field and the load torque do not change. Find the new speed.
:::given $V_1 = 250$ V, $I_a = 20$ A, $N_1 = 1200$ rpm, $R_a = 0.5\ \Omega$, $V_2 = 200$ V
:::find $\find{N_2}$
:::idea The same torque needs the same current, so the same drop. Speed follows the **back emf**, not the supply.
:::step Same torque and same flux, so same current ($T = K\phi I_a$).
$I_a = 20$ A
:::step Armature drop.
$20 \times 0.5 = 10$ V
:::step Old back emf.
$250 - 10 = 240$ V
:::step New back emf.
$200 - 10 = 190$ V
:::step Speed goes with $E_b$. $\fx{N_2 = N_1 \times E_{b2}/E_{b1}}$
$1200 \times 190 = 228{,}000$
$228{,}000 \div 240 = 950$ rpm
:::answer $\ans{N_2 = 950\ \text{rpm}}$. The trap answer 960 rpm scales speed with $V$ ($1200 \times 200/250$); it forgets that the 10 V drop does not shrink.
:::remember **N ∝ E_b at fixed flux.**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Back emf opposes the supply (Lenz); $E_b = K\phi\omega$; $V = E_b + I_aR_a$.
- At start $E_b = 0$ → current $V/R_a$ is very large → starter needed.
- $T = K\phi I_a = 0.159\,P\phi ZI_a/A$; same $K\phi$ in V·s/rad and N·m/A.
- Gross mechanical power $= E_bI_a = T\omega$.
- Speed goes with $E_b/\phi$: weaker field → higher speed. Open field → runaway.
- Maximum power developed when $E_b = V/2$ ($I_a = V/2R_a$, $P_m = V^2/4R_a$), efficiency then below 50 %.
- Constant-flux motor: $\omega = V/K\phi - R_aT/(K\phi)^2$, a straight, gently falling line.
- Back emf makes the motor self-regulating.
```

```watchout
- Convert rpm to rad/s before using $K\phi$: multiply by $2\pi/60$.
- Subtract $I_aR_a$ **before** scaling speed with voltage.
- Motor: $V = E_b + I_aR_a$. Generator: $V = E - I_aR_a$. Don't mix the signs.
```

**Typical GATE-style question:** *"A 200 V DC shunt motor with constant field has an armature resistance of 0.2 Ω. At a certain load it draws 50 A and runs at 1000 rpm. If the supply is raised to 220 V at the same load torque, the speed becomes…"* $E_{b1} = 190$ V, $E_{b2} = 210$ V, so $N_2 = 1000 \times 210/190 \approx$ **1105 rpm**.
