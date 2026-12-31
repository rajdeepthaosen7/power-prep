## The machine you will work beside

If you join APGCL, this is the machine at the centre of your working day. Every generator in Namrup, Lakwa, Lakwa Waste Heat, Karbi Langpi and Myntriang is a **synchronous generator (alternator)**. Almost all the electrical energy in India is made by one. So this chapter is not just exam theory; it is the heart of the job.

The name says the key fact: it runs at **exactly synchronous speed**, locked to the grid frequency. Turn it faster and the frequency rises; there is no slip as in an induction machine.

This topic is one story in four parts:
1. **How it is built**, and why.
2. **How fast it must turn**, and **how much emf it makes**.
3. **What the load current does back to the field** (armature reaction).
4. **How to turn all that into a simple circuit and a phasor diagram**, so we can calculate.

## Construction: why the field spins and the armature stays still

In a DC machine the field is still and the armature turns. An alternator does it the other way round.

```definition
**Synchronous generator (alternator):** the **field winding (DC)** is on the **rotor**; the **3-phase armature** is on the **stator**. It runs at exactly the synchronous speed
$$\fx{N_s = \frac{120f}{P}}$$
($N_s$ in rpm, $f$ = frequency in Hz, $P$ = number of poles; derived a little later.)
```

Why put the armature on the stator? Think of the two windings as two jobs. The **armature** carries the full output of the machine. The **field** only carries the small DC that makes the magnet. Let us see how different their sizes are.

```example Worked example 1: how big is the armature current?
A $\given{210\ \text{MW}}$, $\given{15.75\ \text{kV}}$, star-connected, 3-phase turbo-alternator works at $\given{0.85}$ power factor. Find the line current.
:::given $P = 210$ MW, $V_L = 15.75$ kV, $\cos\phi = 0.85$
:::find $I_L$
:::idea Three-phase power, turned round for the current. Nine thousand amperes: too much for slip rings.
:::step 3-phase power: $\fx{P = \sqrt3\,V_L I_L\cos\phi}$, so $\fx{I_L = P/(\sqrt3 V_L\cos\phi)}$. First $\sqrt3 \times 15750$
$1.732 \times 15750 = 27279$
:::step Times the power factor
$27279 \times 0.85 = 23187$
:::step Divide the power by it
$210\,000\,000 \div 23187 = 9057$ A
:::answer $\ans{I_L \approx 9060\ \text{A}}$ at 15.75 kV. The field of such a machine needs only a few thousand amperes at a few hundred volts, a tiny share of the output.
:::more **Move the small thing, not the big one:** turn the lamp, not the house.

**Wrong turns**
- √3 forgotten: 15.7 kA.
- pf forgotten: 7.7 kA.
- pf multiplied instead of divided: 6.5 kA.
- The phase voltage 9.09 kV used with √3.

**Second way, per phase:** 70 MW ÷ (9093 V × 0.85) = 9057 A ✓.

**In MVA:** 210/0.85 = 247 MVA: the machine is sold by MVA, the turbine by MW ✓.

**What would slip rings mean?** Three rings with 9 kA at 15.75 kV: sparks and insulation in a spinning part. The field: two rings, about 2.6 kA at 310 V: 0.8 MW: 0.4% of the output ✓.

**Further reasons for a fixed armature:** cooling with water or hydrogen in fixed bars; stronger slots; two rings instead of four.

**Change one thing:** at unity pf 7.7 kA; so a bad power factor costs copper in the stator and also more field.

**Same formula** gives bus-bar and transformer currents on the 400 kV side: 247/(1.732 · 400) = 357 A ✓.
:::remember **So the armature stands still and the field turns.**
```

Now imagine passing **9,000 A at 15.75 kV** through sliding brushes on a spinning shaft. The sparking, wear and insulation problems would be impossible. So:

- The **armature stays still**. Its thick, high-voltage conductors are bolted to fixed terminals, easy to insulate, brace and cool (even with water through hollow conductors).
- The **field spins**. Its small, low-voltage DC goes in through just **two slip rings**, or through a **brushless exciter** (a small alternator plus rotating rectifier on the same shaft) with no slip rings at all.
- A rotating field winding is also **lighter** and sturdier, which matters at high speed.

## Two kinds of rotor: salient pole and cylindrical

![Two rotors in cross-section. (a) Salient pole: six poles stick out from a hub, alternately N and S, with an uneven air gap. (b) Cylindrical rotor: a smooth drum with the field winding in slots and only two poles, N and S, with a uniform air gap.](fig:em8-rotors)

```remember
| Rotor type | Speed | Poles | Prime mover | Shape |
|---|---|---|---|---|
| **Salient pole** | low (100 to 1000 rpm) | many | **hydro turbines**, diesel engines | large diameter, short axial length, projecting poles, uneven air gap |
| **Cylindrical (non-salient, round)** | high (1500 or 3000 rpm) | **2 or 4** | **steam and gas turbines** (turbo-alternators) | small diameter, long rotor, uniform air gap |
```

**Why the hydro machine has many poles.** A water turbine turns slowly, because falling water cannot spin a big runner fast. To make 50 Hz at a low speed, the machine needs **many poles** (the formula comes next). Many poles need room around the rim, so the rotor has a **large diameter**. Because the rim moves slowly, the poles can safely stick out from the hub, held by bolts or dovetails. That is the salient-pole rotor.

**Why the steam machine is a smooth cylinder.** A steam turbine works best at high speed: 3000 rpm for a 2-pole machine at 50 Hz. At that speed the force flinging each part outward is enormous, and it grows with the **square of the rim speed**. Let us compare rim speeds.

```example Worked example 2: rim speed of two rotors
Rim speed $v = \pi D N/60$ ($D$ = rotor diameter in m, $N$ in rpm, $v$ in m/s). Compare a hydro rotor of $\given{D = 10\ \text{m}}$ at $\given{150\ \text{rpm}}$ with a turbo rotor of $\given{D = 1.1\ \text{m}}$ at $\given{3000\ \text{rpm}}$.
:::given Hydro: $D = 10$ m, $N = 150$ rpm. Turbo: $D = 1.1$ m, $N = 3000$ rpm.
:::find $v$ for each
:::idea Way of one turn times turns per second. A small fat rotor at 3000 rpm is as fast at the rim as a huge slow one.
:::step Hydro: distance per turn $= \pi \times 10$
$31.4$ m
:::step Turns per second: $150 \div 60$
$2.5$
:::step Hydro rim speed: $31.4 \times 2.5$
$78.5$ m/s
:::step Turbo: distance per turn $= \pi \times 1.1$
$3.46$ m
:::step Turns per second: $3000 \div 60$
$50$
:::step Turbo rim speed: $3.46 \times 50$
$173$ m/s
:::answer $\ans{78.5\ \text{m/s (hydro)};\ 173\ \text{m/s (turbo)}}$. With one-ninth of the diameter, the turbo rim still moves more than twice as fast, over 600 km/h. Projecting poles would tear off, so the turbo rotor is one solid forged steel drum, kept thin (about 1 m) and made long (several metres) to get enough size without a big diameter.
:::more **A small fast top and a big slow wheel:** what counts is how fast the edge flies.

**Wrong turns**
- Radius in place of diameter: half.
- rpm not divided by 60.
- Conclusion "10 m is bigger, so faster".

**What the rim feels:** v²/r: hydro 78.5²/5 = 1230 m/s² (125 g); turbo 173²/0.55 = 54,400 m/s² (5500 g) ✓: one kilogram of copper pulls with 5.5 tonnes: so solid forged steel, field in slots with wedges: **cylindrical** rotor.

**Why long and thin?** Diameter is limited at about 1.2 m; so power is won by length: up to 7 m.

**Hydro:** many poles need circumference: fat and short, **salient** poles; must also stand runaway speed (about double) when the load is lost.

**Table for MCQ**

| | turbo | hydro |
|---|---|---|
| poles | 2 or 4 | 10 to 60 |
| rotor | smooth | salient |
| axis | lying | standing |
| damper winding | none, solid steel does it | yes |

**60 Hz countries:** 3600 rpm: still thinner.
:::remember **v = πDN/60.** The rim speed limits the diameter.
```

The cylindrical rotor's field winding is **buried in slots** cut along the drum and held in by steel wedges. Because its air gap is the same all round, the flux is shaped into a sine wave by **spreading the field coils** over many slots. In a salient-pole rotor the sine shape comes from **shaping the pole face**, so the gap is shortest at the pole centre.

Large salient-pole machines also carry **damper (amortisseur) bars** in the pole faces: copper bars shorted at both ends, like a squirrel cage. At steady synchronous speed no current flows in them. If the rotor swings (hunts), currents flow and damp the swing, as you will see later.

```remember
**Cooling:** large turbo-alternators are cooled by **hydrogen** inside a gas-tight casing. Hydrogen has about **7 times** the heat-carrying ability of air and about one-fourteenth of its density, so windage loss falls and the machine can be much smaller for its rating. The very largest also pass water through hollow stator conductors.
```

## Speed and frequency: where $N_s = 120f/P$ comes from

Fix your eye on one stator conductor. As the rotor turns, its poles sweep past this conductor one after another.

![Unrolled view of the rotor surface: N and S poles sweep past one fixed stator conductor. Under the picture, the conductor's emf: each N pole gives a positive half cycle, each S pole a negative half cycle, so one N plus one S gives one full cycle.](fig:em8-pole-pass)

1. While an **N pole** passes, the conductor cuts flux in one direction: the emf makes a **positive half cycle**.
2. While the next **S pole** passes, the flux is the other way: a **negative half cycle**.
3. So **one pair of poles (N + S)** gives **one full cycle**.

A machine with $P$ poles has $P/2$ pairs, so one revolution gives $P/2$ cycles. At $N$ rpm the rotor makes $N/60$ revolutions per second. So the cycles per second are

$$f = \frac{P}{2}\times\frac{N}{60} = \frac{PN}{120}$$

```formula
$$\fx{f = \frac{PN_s}{120}} \qquad\Longleftrightarrow\qquad \fx{N_s = \frac{120f}{P}}, \quad P = \frac{120f}{N_s}$$
For 50 Hz: 2 poles → 3000 rpm, 4 → 1500, 6 → 1000, 8 → 750, 20 → 300 rpm.
```

```example Worked example 3: poles of a hydro generator
A hydro generator runs at $\given{300\ \text{rpm}}$ on a $\given{50\ \text{Hz}}$ system. How many poles does it have?
:::given $N_s = 300$ rpm, $f = 50$ Hz
:::find $P$
:::idea A slow turbine must pass many poles to make 50 cycles.
:::step Rearrange $\fx{N_s = 120f/P}$ to $\fx{P = 120f/N_s}$. First $120 \times 50$
$6000$
:::step Divide by the speed
$6000 \div 300 = 20$
:::answer $\ans{20\ \text{poles}}$ (salient pole, as expected at such a low speed). Sense check: 10 pairs × 5 revolutions per second = 50 cycles per second ✓.
:::more **Few steps per second, so many legs.**

**Wrong turns**
- 10: pairs.
- 6000 · 300.
- 60 f/N = 10 as poles.

**Check another way:** 5 turns per second, 50 cycles: 10 cycles per turn: 10 pairs ✓.

**A table worth knowing**

| rpm | poles | plant |
|---|---|---|
| 3000 | 2 | steam, gas |
| 1500 | 4 | nuclear |
| 750 | 8 | diesel |
| 300 | 20 | high-head hydro |
| 100 | 60 | river |

**Only whole even numbers are possible:** 280 rpm would give 21.4: not a synchronous speed at 50 Hz ✓ quick check of options.

**Angle:** electrical degrees = 10 × mechanical: with a load angle of 30° the rotor stands only 3° ahead ✓.

**Field:** 20 coils in series, 200 V: 10 V each.

**Wind turbine:** 15 rpm: 400 poles at 50 Hz: so either a gear or a converter.
:::remember **P = 120f/N. Slow water wheel, many poles.**
```

```watchout
- $P$ must be an **even** whole number (poles come in N-S pairs). A 50 Hz machine cannot run at 1200 rpm: $P = 6000/1200 = 5$ poles is impossible.
- **Phase sequence** is the order in which the poles reach the three phase windings. **Reversing the direction of rotation** reverses it (R-Y-B becomes R-B-Y). **Reversing the field current** does not: every phase just shifts by 180°, and the order stays the same.
```

## The emf equation (recap from chapter 5)

Now **how big** is the emf? Take one turn of the armature that spans one pole pitch.

1. When a pole centre faces the middle of the turn, the whole flux of that pole, $\phi$ (webers), passes through the turn. Half a cycle later the next pole (opposite sign) faces it, so the linkage is $-\phi$. In **half a cycle** the linkage changes by $2\phi$.
2. Half a cycle lasts $\dfrac{1}{2f}$ seconds.
3. Faraday's law: average emf per turn $= \dfrac{\text{change of flux}}{\text{time}} = \dfrac{2\phi}{1/(2f)} = 4f\phi$.
4. For a sine wave, rms $= 1.11 \times$ average (the form factor). So the rms emf per turn is $1.11 \times 4f\phi = 4.44 f\phi$.
5. A phase has $T_{ph}$ turns in series, so multiply by $T_{ph}$. The turns are spread over several slots and are often short-pitched, so their emfs are slightly out of step and do not add perfectly. The **winding factor** $k_w$ (a little below 1) corrects for that.

```formula
$$\fx{E_{ph} = 4.44\,f\,\phi\,T_{ph}\,k_w}$$
$\phi$ = flux per pole (Wb), $T_{ph}$ = turns per phase in series, $k_w = k_p\,k_d$ = winding factor (pitch factor × distribution factor, always a little below 1).
- The **field current** controls $\phi$, so it controls the **emf**.
- The **speed** controls the **frequency** (and, through $f$, the emf too).
```

```example Worked example 4: generated emf
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$, star-connected alternator has flux per pole $\given{0.05\ \text{Wb}}$, $\given{100}$ turns per phase and winding factor $\given{0.95}$. Find the phase and line emf.
:::given $f = 50$ Hz, $\phi = 0.05$ Wb, $T_{ph} = 100$, $k_w = 0.95$
:::find $E_{ph}$ and $E_L$
:::idea The usual emf formula, less the small winding loss.
:::step $\fx{E_{ph} = 4.44 f\phi T_{ph}k_w}$. First $4.44 \times 50$
$222$
:::step Times $\phi = 0.05$
$222 \times 0.05 = 11.1$
:::step Times 100 turns
$11.1 \times 100 = 1110$
:::step Times 0.95
$1110 \times 0.95 = 1054.5$ V
:::step Star connection: $\fx{E_L = \sqrt3 E_{ph}}$
$1.732 \times 1054.5 = 1826$ V
:::answer $\ans{E_{ph} = 1054.5\ \text{V},\ E_L \approx 1826\ \text{V}}$
:::more **Each turn catches the flux twice per cycle,** not all at the same moment.

**Wrong turns**
- 1110: winding factor forgotten.
- 2.22: rms of half.
- Conductors (200) used as turns.
- 1826 as phase value.

**Where does 4.44 come from?** Mean 4fφ, form factor 1.11 ✓.

**Second way, peak:** ωφT k = 314.2 · 0.05 · 95 = 1492 V peak; ÷ √2 = 1055 ✓.

**Winding factor 0.95** = distribution 0.96 × pitch 0.99, for example: 5% of the voltage is given, and in return the 5th and 7th harmonics nearly vanish: a good trade ✓.

**Do poles matter?** No: f and flux per pole say everything; poles only fix the speed (1500).

**Slot data instead:** turns per phase = slots · conductors per slot/(2 · 3): the usual longer form of this question.

**Delta:** 1054.5 is then the line voltage; third harmonics would run around in the delta: alternators are always star ✓.
:::remember **E_ph = 4.44 f φ T k_w; star × √3.**
```

```remember
Since $f = PN/120$, the emf is $E \propto \phi \times N$. **Halve the speed** at the same field current: both $E$ and $f$ **halve**. Every reactance ($X = 2\pi fL$) halves too. Keep this in mind for the short-circuit test in the next topic.
```

## Armature reaction: the load fights back

On no load, only the field mmf exists, and the terminal voltage equals the emf $E$. (**mmf** = magnetomotive force, the "push" that drives flux, in ampere-turns. It is to flux what voltage is to current.)

When the alternator delivers current, the three armature currents make their **own rotating mmf**. Just as in the stator of an induction motor, three currents 120° apart in three windings 120° apart make one mmf of constant size that turns at synchronous speed. So the armature mmf turns **exactly in step with the rotor**. The two mmfs stand still relative to each other, like two runners side by side going round a stadium at the same pace. They add, and the sum, the **resultant mmf**, sets the real air-gap flux.

```definition
**Armature reaction:** the effect of the armature's own mmf on the flux made by the field. Whether it helps, opposes or twists the field depends only on the **power factor of the load**.
```

### The reason: where is the armature mmf when the current peaks?

We need two facts.

- **Fact 1 (emf).** The emf in phase a is largest when a **pole centre is passing its coil sides**, because then the conductors cut the densest flux. At that moment the pole's axis is at 90° to the **axis of coil a**. (A coil's axis is the direction of the field the coil itself makes: at right angles to the plane of the coil.)
- **Fact 2 (mmf).** The 3-phase armature mmf always points along the axis of **whichever phase has its largest current** at that instant.

Now put them together. The picture is a snapshot at the instant the current in phase a is largest, so the armature mmf (blue) points along coil a's axis, straight up.

![Three cross-sections of a 2-pole machine frozen at the instant phase a carries its peak current. Coil a-a' sits on the left and right of the stator, so its axis and the armature mmf (blue) point straight up. Unity pf: the rotor N pole points at the coil side, 90 degrees from the armature mmf. Lagging: the rotor has turned a further quarter, N points down, against the armature mmf. Leading: N points up, along the armature mmf.](fig:em8-armature-reaction)

- **Unity pf.** The current peaks together with the emf. So at the current peak, the pole centre is still at the coil side (Fact 1), while the armature mmf points along the coil axis (Fact 2). The two mmfs are **90° apart**: the armature mmf neither helps nor opposes, it **twists** the field. This is **cross-magnetising**.
- **Zero pf lagging.** The current peaks a quarter cycle (90° electrical) **after** the emf. In that time the rotor has turned a further 90°, so now the pole axis lies **along** the coil axis, pointing **against** the armature mmf. This is **demagnetising**.
- **Zero pf leading.** The current peaks 90° **before** the emf. The rotor is still a quarter turn short of the emf position, and its pole axis points **along** the armature mmf. This is **magnetising**.

There is also a simple feel for the lagging case. A zero-pf lagging load acts like a **coil shorted on itself**. A shorted coil with no resistance resists any change in the flux through it (Lenz's law), so its current always pushes back against the flux the rotor tries to send through it. Pushing back on the field flux is exactly what "demagnetising" means.

The same story, drawn as mmf waves along the unrolled air gap:

![Unrolled air gap with an N pole in the middle and S poles at the ends. Field mmf (orange dashed), armature mmf (blue) and resultant (purple). Unity pf: the armature mmf peaks 90 degrees behind the pole centre, so the trailing pole tip gets stronger and the leading tip weaker. Lagging: the armature mmf peaks under the pole with opposite sign, so the whole pole is weaker. Leading: same sign, so the whole pole is stronger.](fig:em8-ar-waves)

```remember
| Load pf | Armature reaction | Effect on terminal voltage |
|---|---|---|
| Unity | **cross-magnetising** (twists the field) | small drop |
| Zero pf **lagging** | **demagnetising** (opposes the field) | large drop |
| Zero pf **leading** | **magnetising** (aids the field) | voltage **rises** |
| Any pf in between | partly cross, partly de- or magnetising | in between |
```

In a **generator** at unity pf, the cross-magnetising mmf strengthens the **trailing** pole tip and weakens the **leading** tip (top row of the wave picture). If the strengthened tip saturates, it cannot gain as much as the other tip loses, so the total flux falls a little. That is why even unity pf gives a small drop.

A real load lies in between. A current lagging the emf by angle $\psi$ splits into $I\cos\psi$ (in step with $E$, cross-magnetising) and $I\sin\psi$ (90° behind $E$, demagnetising).

```watchout
On a **short circuit**, the current is limited almost only by reactance, so it lags by nearly 90°. Armature reaction is then strongly **demagnetising**, and the **air-gap flux is at its lowest**. That is why the core stays unsaturated during the short-circuit test, a fact used in the next topic.
```

## Synchronous reactance: armature reaction as a voltage drop

Armature reaction is an mmf, but we want a circuit we can calculate with. Here is the trick, step by step.

1. With the iron unsaturated, the armature mmf is **proportional** to the armature current $I_a$, and it is **in step** with $I_a$ (it peaks when the current peaks, Fact 2).
2. So the armature-reaction flux $\phi_a$ is also proportional to $I_a$ and in step with it.
3. Faraday's law: emf $= -\,d\phi/dt$. If a flux is a sine wave, its slope is a cosine; with the minus sign, the emf peaks a quarter cycle **after** the flux. So the emf $E_a$ made by $\phi_a$ is proportional to $I_a$ and **lags it by 90°**:
$$\mathbf E_a = -jX_a\mathbf I_a$$
4. A voltage that is proportional to a current and 90° away from it is **exactly what an inductor gives**. So we can replace armature reaction by a make-believe reactance $X_a$, the **armature-reaction reactance**.

The real air-gap emf is the field emf plus this armature-reaction emf: $\mathbf E_r = \mathbf E_f - jX_a\mathbf I_a$. On the way to the terminals the current also meets the **leakage reactance** $X_l$ (flux that links only the armature, in the slots and end turns) and the small **armature resistance** $R_a$:

$$\mathbf V = \mathbf E_r - jX_l\mathbf I_a - R_a\mathbf I_a = \mathbf E_f - \mathbf I_a\left[R_a + j(X_a + X_l)\right]$$

![Per-phase equivalent circuit: the field emf Ef, then jXa (armature reaction), the air-gap emf node Er, then jXl (leakage) and Ra, then the terminal voltage V across the load. The bracket shows jXs = j(Xa + Xl).](fig:em8-equiv)

```formula
$$\fx{X_s = X_a + X_l}, \qquad Z_s = R_a + jX_s \quad(\text{synchronous impedance})$$
Per-phase equation of a **generator**:
$$\fx{\mathbf E_f = \mathbf V + \mathbf I_a(R_a + jX_s)}$$
$E_f$ (or just $E$) = emf made by the field current alone (the open-circuit emf); $V$ = terminal phase voltage.
```

```remember
- $X_s$ is usually around **1 to 2 per unit** for a turbo-alternator (about 0.6 to 1.2 for hydro). The leakage part $X_l$ is only about 0.1 to 0.2 pu, so **most of $X_s$ is armature reaction**.
- $R_a$ is about 0.01 pu, far below $X_s$, so in most problems $R_a$ is neglected: $\mathbf E = \mathbf V + jX_s\mathbf I$.
- Like any reactance, $X_s \propto f$, so it changes with speed.
```

## Phasor diagrams, built step by step

Now draw $\mathbf E = \mathbf V + \mathbf IR_a + j\mathbf IX_s$ as arrows. Take a lagging load first.

![Generator phasor diagram for a lagging load. (a) Start with V, draw I lagging by phi, add I·Ra parallel to I at the tip of V, then jI·Xs at right angles to I, and close with E at load angle delta ahead of V. (b) The same arrows turned so that I is horizontal: along I the sides add to V cos phi + I·Ra, across I to V sin phi + I·Xs.](fig:em8-phasor-steps)

1. Draw $\mathbf V$ along the reference.
2. Draw $\mathbf I$ at the power-factor angle $\phi$ **behind** $\mathbf V$ (lagging).
3. At the tip of $\mathbf V$, add $\mathbf IR_a$. A resistor's voltage is in step with its current, so this arrow is **parallel to $\mathbf I$**.
4. At its tip, add $j\mathbf IX_s$. "$j$" means "turn 90° forward", so it is **at right angles to $\mathbf I$, ahead of it**.
5. The arrow from the origin to the last tip is $\mathbf E$. The angle between $\mathbf E$ and $\mathbf V$ is the **load angle** $\delta$ (used in the next chapter for power).

**Getting $|E|$ without complex numbers.** Turn the picture so that $\mathbf I$ lies flat (panel b). Now every arrow is easy to split:
- **Along $\mathbf I$:** $V\cos\phi$ (the part of $V$ along $I$) plus $IR_a$.
- **Across $\mathbf I$:** $V\sin\phi$ plus $IX_s$ (it points straight up).

These two sides make a right triangle with $E$ as its long side. For a **leading** load, $\mathbf V$ sits **below** $\mathbf I$, so its across part is $-V\sin\phi$, while $IX_s$ still points up: the two **subtract**.

```formula
$$\fx{E = \sqrt{(V\cos\phi + IR_a)^2 + (V\sin\phi \pm IX_s)^2}}$$
**+** for lagging pf, **−** for leading pf; at unity pf, $\sin\phi = 0$. All per phase.
```

```example Worked example 5: emf of a real machine (lagging)
An $\given{11\ \text{kV}}$, star-connected, 3-phase alternator has $\given{R_a = 0.4\ \Omega}$ and $\given{X_s = 6\ \Omega}$ per phase. It supplies $\given{300\ \text{A}}$ at $\given{0.8\ \text{pf lagging}}$ at rated voltage. Find the emf per phase and line.
:::given $V_L = 11$ kV, $R_a = 0.4\ \Omega$, $X_s = 6\ \Omega$, $I = 300$ A, $\cos\phi = 0.8$, $\sin\phi = 0.6$
:::find $E_{ph}$, $E_L$
:::idea Split everything into "along the current" and "across the current". Drops of R lie along, of X across. Then Pythagoras.
:::step Phase voltage: $11000 \div \sqrt3$
$6351$ V
:::step Along $I$: $V\cos\phi = 6351 \times 0.8$
$5081$ V
:::step $IR_a = 300 \times 0.4$
$120$ V
:::step Along total: $5081 + 120$
$5201$ V
:::step Across $I$: $V\sin\phi = 6351 \times 0.6$
$3811$ V
:::step $IX_s = 300 \times 6$
$1800$ V
:::step Across total (lagging, so add): $3811 + 1800$
$5611$ V
:::step Squares: $5201^2$ and $5611^2$
$27.05 \times 10^6$ and $31.48 \times 10^6$
:::step Add and take the root
$\sqrt{58.53 \times 10^6} = 7650$ V
:::step Line value: $7650 \times 1.732$
$13250$ V
:::answer $\ans{E_{ph} \approx 7650\ \text{V},\ E_L \approx 13.25\ \text{kV}}$. Sense check: the field must make about 20 % more than the terminal voltage to cover the drop at this lagging load.
:::more **Two suitcases to carry:** the voltage itself and the inner drop: along and across are packed separately.

**Wrong turns**
- 11 kV used as phase voltage.
- Plain addition 6351 + 120 + 1800 = 8271.
- Minus at lagging.

**Finish:** √(27.05 + 31.48) = √58.53 · 10³ = 7650 V; line 13.25 kV ✓.

**Quick estimate:** drop roughly IR cos φ + IX sin φ = 96 + 1080 = 1176: E ≈ 7527 ✓ 1.6% low: enough to choose among options.

**Load angle:** tan⁻¹(5611/5201) = 47.2° less φ = 36.9°: δ = 10.3° ✓.

**Power check:** 3 · 7650 · 6351 · sin δ/6 ≈ 4.35 MW; real: √3 · 11 · 0.3 · 0.8 = 4.57 MW: the difference comes from R_a and the angle's rounding ✓.

**Without R_a:** E = 7569: hardly less: large machines: R_a is dropped.

**Full table of signs:** lag +, unity 0, lead − for V sin φ.
:::remember **E² = (V cos φ + IR)² + (V sin φ + IX)².** Lagging +.
```

Next, the same idea in per unit at three power factors. ("Per unit", pu, means "as a fraction of the rated value": $V = 1$ pu is rated voltage.)

![Generator phasors at three power factors. Lagging: jI·Xs points up and to the right, adding almost directly to V, so E is much bigger than V. Unity: jI·Xs is at right angles to V, so E is a little bigger. Leading: jI·Xs leans back to the left, so E can be smaller than V.](fig:em8-phasor-pf)

You can see the whole story of regulation in this picture:
- **Lagging** current: $jX_sI$ points up and to the right, adding almost directly to $V$. $E$ must be **much bigger** than $V$.
- **Unity**: $jX_sI$ is at right angles to $V$. $E$ is only **a little bigger**.
- **Leading**: $jX_sI$ points back to the left. $E$ can be **smaller** than $V$.

This is armature reaction again, seen from outside: a lagging load demagnetises, so the field must work harder; a leading load magnetises, so less field is needed.

```example Worked example 6: emf for a lagging load (per unit)
A generator supplies $\given{V = 1.0\ \text{pu}}$ and $\given{I = 1.0\ \text{pu}}$ at $\given{0.8\ \text{pf lagging}}$, with $\given{X_s = 1.0\ \text{pu}}$ and $R_a = 0$. Find $E$.
:::given $V = 1.0$, $I = 1.0\angle -36.87°$, $X_s = 1.0$
:::find $|E|$
:::idea The inductive load weakens the field, so the machine must be excited more.
:::step Write $I$ in parts: $\cos = 0.8$, $\sin = 0.6$, lagging
$\mathbf I = 0.8 - j0.6$
:::step $\fx{jX_s\mathbf I}$: multiply by $j1.0$ (use $j \times -j = 1$)
$j0.8 + 0.6$
:::step $\fx{\mathbf E = \mathbf V + jX_s\mathbf I}$
$1.0 + 0.6 + j0.8 = 1.6 + j0.8$
:::step Size: $1.6^2 + 0.8^2$
$2.56 + 0.64 = 3.2$
:::step Root
$\sqrt{3.2} = 1.79$ pu
:::answer $\ans{E = 1.79\ \text{pu}}$, far above $V$, because the lagging load demagnetises. Check by the formula: $\sqrt{0.8^2 + (0.6 + 1.0)^2} = \sqrt{0.64 + 2.56} = 1.79$ ✓.
:::more **A tired horse needs a stronger whip:** the lagging current weakens the magnet.

**Wrong turns**
- 1 + 1 = 2: sizes added.
- 1.28 = √(0.8² + 1): sin φ forgotten.
- 0.89: sign of leading.

**Angle:** tan⁻¹(0.8/1.6) = 26.57° = δ ✓.

**Power check:** EV sin δ/X = 1.79 · 0.447 = 0.8 pu ✓ equal to VI cos φ: the best control for each such calculation.

**Reactive check:** (E cos δ − V)V/X = 1.6 − 1 = 0.6 ✓.

**So P is the imaginary part 0.8 and Q the surplus 0.6 of E when X = 1:** a picture: the tip of E stands 0.8 high and 0.6 right of V.

**Half the current:** 1 + 0.3 + j0.4: 1.36.

**When the load is thrown off** the voltage goes to 1.79 (less by saturation, about 1.3): the voltage regulator must bring the field down at once ✓.
:::remember **Lagging: E well above V.**
```

```example Worked example 7: emf for a leading load (per unit)
The same generator supplies $\given{I = 1.0\ \text{pu}}$ at $\given{0.8\ \text{pf leading}}$. Find $E$.
:::given $V = 1.0$, $\mathbf I = 0.8 + j0.6$, $X_s = 1.0$
:::find $|E|$
:::idea The capacitive load helps the field. So E may be below V.
:::step $\fx{jX_s\mathbf I}$: $j \times 0.8 = j0.8$ and $j \times j0.6 = -0.6$
$-0.6 + j0.8$
:::step $\fx{\mathbf E = \mathbf V + jX_s\mathbf I}$
$1.0 - 0.6 + j0.8 = 0.4 + j0.8$
:::step Size: $0.4^2 + 0.8^2$
$0.16 + 0.64 = 0.80$
:::step Root
$\sqrt{0.80} = 0.89$ pu
:::answer $\ans{E = 0.89\ \text{pu}}$, less than $V$: the leading load magnetises, so less field current is needed. By the formula: $\sqrt{0.8^2 + (0.6 - 1.0)^2} = \sqrt{0.64 + 0.16} = 0.89$ ✓.
:::more **A helper pushes from behind:** less field needed.

**Wrong turns**
- 1.79.
- √(0.8² + 0.6²) = 1.
- 0.4 only.

**δ:** tan⁻¹(0.8/0.4) = 63.4° ✓: much larger than with lagging (26.6°): the weakly excited machine hangs on a longer rubber band: nearer to falling out of step.

**Power:** 0.894 · 0.894 = 0.8 ✓ the same power.

**The three cases in one table**

| pf | E | δ |
|---|---|---|
| 0.8 lag | 1.79 | 26.6° |
| 1 | 1.41 | 45° |
| 0.8 lead | 0.89 | 63.4° |

All have the height 0.8 or 1: tip moves on a line ✓.

**Where does a leading load occur?** At night on a long, lightly loaded line: cable and line capacitance: the voltage rises by itself; generators must run under-excited: "leading pf limit" in the capability curve.

**Self-excitation:** with enough capacitance a voltage builds up without any field current ✓.
:::remember **Leading: put −IX. E can be smaller than V.**
```

```watchout
- Use the **phase** voltage with the per-phase impedance. A line voltage with a per-phase $X_s$ gives a $\sqrt3$ error.
- In a **generator**, $\mathbf E = \mathbf V + \mathbf IZ_s$ (the emf is bigger; it has to push current out). In a **motor** (next chapter) the sign flips: $\mathbf E = \mathbf V - \mathbf IZ_s$.
- At zero pf the arrows lie in one line, so the sum is plain arithmetic: lagging $E = V + IX_s$, leading $E = V - IX_s$ (with $R_a = 0$).
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Field on the **rotor** (DC), armature on the **stator** (3-phase): the big current stays on fixed conductors.
- Salient pole: many poles, low speed, **hydro**. Cylindrical: 2 or 4 poles, high speed, **steam/gas turbines**.
- $N_s = 120f/P$; $P = 120f/N_s$; one pair of poles = one cycle.
- Reversing rotation reverses the **phase sequence**; reversing the field current does not.
- $E = 4.44 f\phi T_{ph}k_w$; field current sets $E$, speed sets $f$; $E \propto \phi N$.
- Armature reaction: **unity → cross**, **lagging → demagnetising**, **leading → magnetising**.
- Air-gap flux is **lowest on short circuit** (strongly demagnetising).
- $X_s = X_a + X_l$; generator: $E = V + I(R_a + jX_s)$; $E = \sqrt{(V\cos\phi + IR_a)^2 + (V\sin\phi \pm IX_s)^2}$.
- Hydrogen cooling: better heat transfer, lower windage loss.
```

**Typical GATE-style question:** *"A synchronous generator feeds a zero power factor lagging load at rated current. The armature reaction is…"* The answer is **demagnetising**.
