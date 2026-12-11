## The machine you will work beside

If you join APGCL, this is the machine at the centre of your working day. Every generator in Namrup, Lakwa, Lakwa Waste Heat, Karbi Langpi and Myntriang is a **synchronous generator (alternator)**. Almost all the electrical energy in India is made by one. So this chapter is not just exam theory; it is the heart of the job.

The name says the key fact: it runs at **exactly synchronous speed**, locked to the grid frequency. Turn it faster and the frequency rises; there is no slip as in an induction machine.

## Construction: why the field spins and the armature stays still

In a DC machine the field is still and the armature turns. An alternator does it the other way round.

```definition
**Synchronous generator (alternator):** the **field winding (DC)** is on the **rotor**; the **3-phase armature** is on the **stator**. It runs at exactly the synchronous speed
$$\fx{N_s = \frac{120f}{P}}$$
```

Why put the armature on the stator? A large alternator makes tens or hundreds of megawatts at 11 to 21 kV. That armature current is huge and the voltage high. It is far easier to insulate, cool and connect a winding that **does not move**. The field needs only a few hundred kilowatts of DC at low voltage, which passes easily through **two slip rings**, or through a **brushless exciter** with no slip rings at all.

![Salient-pole and cylindrical rotors](fig:em8-rotors)

```remember
| Rotor type | Speed | Poles | Prime mover | Shape |
|---|---|---|---|---|
| **Salient pole** | low (100 to 1000 rpm) | many | **hydro turbines**, diesel engines | large diameter, short axial length, projecting poles, uneven air gap |
| **Cylindrical (non-salient, round)** | high (1500 or 3000 rpm) | **2 or 4** | **steam and gas turbines** (turbo-alternators) | small diameter, long rotor, uniform air gap |
```

Why the different shapes? A hydro turbine turns slowly, so it needs **many poles** to make 50 Hz, and many poles need a large circumference. A steam turbine turns at 3000 rpm; at that speed the centrifugal force would tear projecting poles off, so the rotor is a smooth, solid steel cylinder with the field winding buried in slots. Large salient-pole machines also carry **damper (amortisseur) bars** in the pole faces, which damp oscillations, as you will see later.

```example Worked example 1: poles of a hydro generator
A hydro generator runs at $\given{300\ \text{rpm}}$ on a $\given{50\ \text{Hz}}$ system. How many poles does it have?
:::given $N_s = 300$ rpm, $f = 50$ Hz
:::find $P$
:::step Rearrange $\fx{N_s = 120f/P}$ to $\fx{P = 120f/N_s}$
$P = 6000 \div 300$
:::step Work it out
$20$ poles
:::answer $\ans{20\ \text{poles}}$ (salient pole, as expected at such a low speed)
```

```remember
**Cooling:** large turbo-alternators are cooled by **hydrogen** inside a gas-tight casing. Hydrogen has about **7 times** the heat-carrying ability of air and about one-fourteenth of its density, so windage loss falls and the machine can be much smaller for its rating. The very largest also pass water through hollow stator conductors.
```

## The emf equation

```formula
$$\fx{E_{ph} = 4.44\,f\,\phi\,T_{ph}\,k_w}$$
$\phi$ = flux per pole, $T_{ph}$ = turns per phase in series, $k_w = k_p\,k_d$ = winding factor (pitch factor × distribution factor, always a little below 1).
- The **field current** controls $\phi$, so it controls the **emf**.
- The **speed** controls the **frequency**.
```

The winding factor comes from the fact that the coils are spread over several slots and are often short-pitched, so their emfs do not add up perfectly in phase. The windings chapter works these factors out.

```example Worked example 2: generated emf
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$, star-connected alternator has flux per pole $\given{0.05\ \text{Wb}}$, $\given{100}$ turns per phase and winding factor $\given{0.95}$. Find the phase and line emf.
:::given $f = 50$ Hz, $\phi = 0.05$ Wb, $T_{ph} = 100$, $k_w = 0.95$
:::find $E_{ph}$ and $E_L$
:::step $\fx{E_{ph} = 4.44 f\phi T_{ph}k_w}$. First $4.44 \times 50$
$222$
:::step Times $\phi = 0.05$
$11.1$
:::step Times 100 turns, times 0.95
$11.1 \times 100 \times 0.95 = 1054.5$ V
:::step Star connection: $\fx{E_L = \sqrt3 E_{ph}}$
$1.732 \times 1054.5 = 1826$ V
:::answer $\ans{E_{ph} = 1054.5\ \text{V},\ E_L \approx 1826\ \text{V}}$
```

## Armature reaction: the load fights back

On no load, only the field mmf exists, and the terminal voltage equals the emf $E$. When the alternator delivers current, the 3-phase armature currents make their **own rotating mmf**, turning at synchronous speed, exactly in step with the rotor. This armature mmf adds to or subtracts from the field. The result depends on the **power factor of the load**.

![Armature reaction at three power factors](fig:em8-armature-reaction)

```remember
| Load pf | Armature reaction | Effect on terminal voltage |
|---|---|---|
| Unity | **cross-magnetising** (twists the field) | small drop |
| Zero pf **lagging** | **demagnetising** (opposes the field) | large drop |
| Zero pf **leading** | **magnetising** (aids the field) | voltage **rises** |
```

Here is the intuition for the lagging case. With a lagging current, the current peaks *after* the emf. By that time the rotor has turned a further 90° electrical, so the armature mmf lines up directly **against** the field pole. A leading current peaks *before* the emf, and its mmf lines up **with** the pole.

```watchout
On a **short circuit**, the current is limited almost only by reactance, so it lags by nearly 90°. Armature reaction is then strongly **demagnetising**, and the **air-gap flux is at its lowest**. That is why the core stays unsaturated during the short-circuit test, a fact used in the next topic.
```

## Synchronous reactance: armature reaction as a voltage drop

Armature reaction produces a voltage that is proportional to the armature current and 90° from it, exactly like the drop across a reactance. So we model it as a reactance $X_a$. Add the ordinary leakage reactance $X_l$ and the small armature resistance $R_a$:

```formula
$$\fx{X_s = X_a + X_l}, \qquad Z_s = R_a + jX_s$$
Per-phase equation of a **generator**:
$$\fx{\mathbf E = \mathbf V + \mathbf I(R_a + jX_s)}$$
```

![Per-phase equivalent circuit](fig:em8-equiv)

$X_s$ is usually around **1 to 2 per unit** for a turbo-alternator, much larger than $R_a$. So in most problems $R_a$ is neglected and $\mathbf E = \mathbf V + jX_s\mathbf I$.

## Phasor diagrams at three power factors

Draw $V$ along the reference. Draw $I$ at the load power factor angle. Add $jX_s I$ at the tip of $V$: it is $I$ turned forward by 90°. The closing side is $E$.

![Generator phasors for lagging, unity and leading loads](fig:em8-phasor-pf)

You can see the whole story of regulation in this picture:
- **Lagging** current: $jX_sI$ points up and to the right, adding almost directly to $V$. $E$ must be **much bigger** than $V$.
- **Unity**: $jX_sI$ is at right angles to $V$. $E$ is only **a little bigger**.
- **Leading**: $jX_sI$ points back to the left. $E$ can be **smaller** than $V$.

```example Worked example 3: emf for a lagging load
A generator supplies $\given{V = 1.0\ \text{pu}}$ and $\given{I = 1.0\ \text{pu}}$ at $\given{0.8\ \text{pf lagging}}$, with $\given{X_s = 1.0\ \text{pu}}$ and $R_a = 0$. Find $E$.
:::given $V = 1.0$, $I = 1.0\angle -36.87°$, $X_s = 1.0$
:::find $|E|$
:::step Write $I$ in parts: $\cos = 0.8$, $\sin = 0.6$, lagging
$\mathbf I = 0.8 - j0.6$
:::step $\fx{jX_s\mathbf I}$: multiply by $j1.0$ (use $j \times -j = 1$)
$j0.8 + 0.6$
:::step $\fx{\mathbf E = \mathbf V + jX_s\mathbf I}$
$1.0 + 0.6 + j0.8 = 1.6 + j0.8$
:::step Size
$\sqrt{1.6^2 + 0.8^2} = \sqrt{3.2} = 1.79$ pu
:::answer $\ans{E = 1.79\ \text{pu}}$, far above $V$, because the lagging load demagnetises.
```

```example Worked example 4: emf for a leading load
The same generator supplies $\given{I = 1.0\ \text{pu}}$ at $\given{0.8\ \text{pf leading}}$. Find $E$.
:::given $V = 1.0$, $I = 0.8 + j0.6$, $X_s = 1.0$
:::find $|E|$
:::step $\fx{jX_s\mathbf I}$
$j0.8 - 0.6$
:::step $\fx{\mathbf E = \mathbf V + jX_s\mathbf I}$
$1.0 - 0.6 + j0.8 = 0.4 + j0.8$
:::step Size
$\sqrt{0.16 + 0.64} = 0.89$ pu
:::answer $\ans{E = 0.89\ \text{pu}}$, less than $V$: the leading load magnetises, so less field current is needed.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Field on the **rotor** (DC), armature on the **stator** (3-phase).
- Salient pole: many poles, low speed, **hydro**. Cylindrical: 2 or 4 poles, high speed, **steam/gas turbines**.
- $N_s = 120f/P$; $P = 120f/N_s$.
- $E = 4.44 f\phi T_{ph}k_w$; field current sets $E$, speed sets $f$.
- Armature reaction: **unity → cross**, **lagging → demagnetising**, **leading → magnetising**.
- Air-gap flux is **lowest on short circuit** (strongly demagnetising).
- $X_s = X_a + X_l$; generator: $E = V + jX_sI$.
- Hydrogen cooling: better heat transfer, lower windage loss.
```

**Typical GATE-style question:** *"A synchronous generator feeds a zero power factor lagging load at rated current. The armature reaction is…"* The answer is **demagnetising**.
