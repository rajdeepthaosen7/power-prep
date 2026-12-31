## Magnetism makes motion

The last topic showed that motion in a magnetic field makes a voltage (generator action). The reverse is also true: a current in a magnetic field feels a **force** (motor action). With these two facts, a machine can turn electrical energy into mechanical energy and back again. This is called **electromechanical energy conversion**.

In this topic we find that force in two ways: first from the field acting on a current, then, more powerfully, from the **energy stored** in the field. The energy method is the one that explains why an electromagnet can lift a car and why the air gap of a machine matters so much.

## Force on a current-carrying conductor

Place a straight conductor of length $l$ carrying a current $I$ in a uniform field $B$.

Why should it feel a force at all? The wire makes its own circular field (lesson 1). On one side of the wire its circles point the same way as the outside field, so the two add and the lines are crowded. On the other side they point opposite ways, so they partly cancel and the lines are thin. Field lines behave like stretched rubber bands that also push sideways on each other, so the crowded side pushes the wire towards the thin side. This is often called the **catapult field**.

![The catapult field: the wire's own field adds on one side and cancels on the other](fig:em1-catapult)

How big is the push? Use the generator of the last topic, the rod sliding on rails, together with conservation of energy. Let a current $I$ flow in the rod while it moves at speed $v$ at right angles to $B$. The rod has an EMF $e = Blv$, so the electrical power at the rod is $e \times I = BlvI$. This power must come from (or go into) mechanical power, force × speed, $F \times v$. Setting them equal:

$F \times v = B\,l\,v\,I$

$F = B\,I\,l$

If the conductor makes an angle $\theta$ with the field, only the part of its length across the field counts, $l\sin\theta$.

```formula
$$\fx{F = B\,I\,l\,\sin\theta}$$

- $\theta$ = angle between the conductor (direction of current) and the field.
- Largest force, $F = BIl$, when the conductor is **at right angles** to the field ($\theta = 90°$).
- **No force** when the conductor lies **along** the field ($\theta = 0$).
- $B$ in tesla, $I$ in ampere, $l$ in metre, $F$ in newton.
```

This also gives a neat meaning to the tesla: **1 T is the field that pushes 1 N on each metre of wire carrying 1 A** at right angles to it.

**Direction: Fleming's left-hand rule** (for motors). Stretch the thumb, first finger and second finger of the **left** hand at right angles. **F**irst finger = **F**ield, se**C**ond finger = **C**urrent, thu**M**b = **M**otion (force).

```remember
Right hand = generator (motion given, find the current). Left hand = motor (current given, find the motion). A way to remember: we usually "write" with the right hand, and a generator "writes" (makes) electricity.
```

```example Worked example 1: force on a conductor
A conductor $\given{0.4\ \text{m}}$ long carries $\given{50\ \text{A}}$ at right angles to a field of $\given{0.6\ \text{T}}$. Find the force. What is the force if the conductor is turned to make $\given{30°}$ with the field?
:::given $l = 0.4\ \text{m}$, $I = 50\ \text{A}$, $B = 0.6\ \text{T}$
:::find $F$ at 90° and at 30°
:::idea A wire with current is pushed sideways out of the field. Only the part of it across the field feels this.
:::step At right angles, $\sin 90° = 1$. $\fx{F = BIl}$
$F = 0.6 \times 50 \times 0.4$
$0.6 \times 50 = 30$
$30 \times 0.4 = 12\ \text{N}$
:::step At 30°, multiply by $\sin 30° = 0.5$.
$F = 12 \times 0.5 = 6\ \text{N}$
:::answer $\ans{12\ \text{N}}$ at right angles, $\ans{6\ \text{N}}$ at 30°.
:::more **Which way?** Left hand: first finger = field, second = current, thumb = force. For a **motor** the left, for a generator the right.

**Wrong turns**
- cos 30°: 10.4 N. Test: along the field (0°) the force must vanish: sine ✓.
- Weighing up angle "between the wire and the pole face": ask what the angle is measured from.

**How strong are 12 N?** The weight of 1.2 kg. In a motor hundreds of conductors work together at a radius: 100 conductors × 12 N × 0.1 m = 120 N·m.

**Newton's third law:** the magnet feels the same 12 N the other way: in a motor the frame wants to turn backwards: so it is bolted down.

**Two wires with current** push each other for the same reason: same direction: they attract.
:::remember **F = BIl sin θ.**
```

```remember
**Two parallel wires:** each sits in the field of the other. Currents in the **same** direction **attract**; currents in **opposite** directions **repel**. (Check with the catapult picture: between two same-direction wires their circles point opposite ways and cancel, so the lines are thin between them and they are pushed together.) This is why the windings of a transformer are pushed apart by huge forces during a short circuit and must be braced.
```

### Torque on a coil: the principle of a motor

A rectangular coil of $N$ turns, length $l$ and width $b$ (area $A = l\,b$) carries current $I$ in a field $B$, with its two long sides at right angles to the field. Each long side has a force $NBIl$, one up and one down. The two forces are a distance $b$ apart, so they make a **torque** (turning effect):

$T = (NBIl) \times b = N\,B\,I\,(l\,b) = N\,B\,I\,A$ (when the plane of the coil is along the field).

![Torque on a coil: two equal and opposite forces b apart make a couple](fig:em1-coil-torque)

As the coil turns, the forces stay vertical but the arm between their lines shrinks. When the coil's plane makes an angle $\alpha$ with the field, the arm is $b\cos\alpha$, so $T = NBIA\cos\alpha$. When the coil faces the field ($\alpha = 90°$) the two forces pull along one line and the torque is zero. To keep turning, a DC motor uses a commutator to reverse the current at that moment; a moving-coil meter uses a radial field so that the coil's plane is always along the field.

This is how a DC motor and a moving-coil (PMMC) meter turn.

```example Torque on a meter coil
The moving coil of a meter has $\given{40}$ turns and measures $\given{3\ \text{cm} \times 2\ \text{cm}}$. It sits in a radial field of $\given{0.25\ \text{T}}$ and carries $\given{10\ \text{mA}}$. Find the torque.
:::given $N = 40$; coil $3\ \text{cm} \times 2\ \text{cm}$; $B = 0.25\ \text{T}$ (radial, so the plane is always along the field); $I = 10\ \text{mA}$
:::find torque $T$
:::idea Each side of the coil is pushed, one up and one down: it turns. In a radial field the push is the same at every angle.
:::step Area in m².
$A = 0.03 \times 0.02 = 6 \times 10^{-4}\ \text{m}^2$
:::step Current in amperes.
$I = 10\ \text{mA} = 0.01\ \text{A}$
:::step $\fx{T = NBIA}$
$T = 40 \times 0.25 \times 0.01 \times 6 \times 10^{-4}$
$40 \times 0.25 = 10$
$10 \times 0.01 = 0.1$
$0.1 \times 6 \times 10^{-4} = 6 \times 10^{-5}\ \text{N·m}$
:::answer $\ans{T = 6 \times 10^{-5}\ \text{N·m}}$
**Sense check:** a tiny torque, which is why meter coils turn on jewelled bearings against a fine hair-spring. ✓
:::more **Through the forces:** one side, 3 cm long: $F = NBIl = 40\times0.25\times0.01\times0.03 = 3$ mN. Two such sides at 1 cm from the axis: $2\times3\times10^{-3}\times0.01 = 6\times10^{-5}$ ✓.

**Wrong turns**
- cm² → m² with 100.
- Multiplying by 2 once more: the formula already contains both sides.

**From torque to a pointer:** spring: $k\theta = NBAI$: with $k = 6\times10^{-7}$ per degree: 100°. The deflection grows in proportion to the current: an **even scale**: the pride of the PMMC instrument.

**On AC** the torque changes sign 100 times a second: the pointer cannot follow and stays at zero. So PMMC: only DC.

**More sensitive?** More turns, stronger magnet, weaker spring.
:::remember **T = NBIA.**
```

## Electromechanical energy conversion

In every rotating machine there are two magnetic fields: one made by the **stator** (the still part) and one made by the **rotor** (the turning part). Like two bar magnets, the two fields try to line up with each other. The torque they produce depends on three things.

![Stator and rotor fields: the torque depends on both strengths and on the angle δ between them](fig:em1-two-fields)

Think of two bar magnets on pivots, one held still. If they already point the same way, nothing happens. If one is turned a little, it is pulled back; turned through 90°, it is pulled hardest; turned through 180°, the pulls balance again (unstably). The pull grows like $\sin\delta$, and it is stronger if either magnet is stronger.

```remember
The torque developed in an electromechanical energy conversion device depends on:

1. the **stator field strength**,
2. the **rotor field strength**, and
3. the **angle between the two fields** (the torque angle, δ): $T$ is proportional to $F_s\,F_r\,\sin\delta$.

No angle (fields lined up), no torque; largest torque when they are at 90°. Also, **the two fields must be stationary with respect to each other** to give a steady (non-zero average) torque.
```

Why must the two fields stand still relative to each other? If one slides past the other, δ keeps growing, and $\sin\delta$ swings positive, then negative, then positive again. The torque pushes one way, then the other, and averages to zero: the machine just shakes.

**Motor and generator action happen together.** In a motor, the turning conductors also cut flux, so an EMF is induced in them that opposes the supply (the **back EMF**). In a generator, the current in the conductors feels a force that opposes the turning (the driving engine must supply this torque). The magnetic field is the go-between that passes energy from one side to the other.

## Energy stored in a magnetic field

We saw $W = \tfrac12 L I^2$ for an inductor. Put $L = N^2/S$ and $\Phi = NI/S$:

$W = \tfrac12 \times \dfrac{N^2}{S} \times I^2 = \tfrac12 \times (NI) \times \dfrac{NI}{S} = \tfrac12 F \Phi$

This is like the energy in a stretched spring, $\tfrac12 \times$ force $\times$ stretch: here MMF is the "force" and flux is the "stretch".

Now find how much is stored in each cubic metre. Take a uniform piece of the field with length $l$ and area $A$, so its volume is $A\,l$. Its MMF is $F = Hl$ and its flux is $\Phi = BA$:

$W = \tfrac12 (Hl)(BA) = \tfrac12 B H \times (A\,l)$

$w = \dfrac{W}{A\,l} = \tfrac12 BH$

and putting $H = B/\mu$:

$w = \tfrac12 B \times \dfrac{B}{\mu} = \dfrac{B^2}{2\mu}$

```formula
$$\fx{w = \tfrac12 B H = \dfrac{B^2}{2\mu}} \qquad \text{(energy density, J/m}^3\text{)}$$

In air, $\mu = \mu_0$ is small, so $B^2/(2\mu_0)$ is **large**: for the same B, an air gap stores about $\mu_r$ times more energy per m³ than iron. **In a machine with an air gap, most of the magnetic energy sits in the gap.**
```

```example Where the energy sits in a gapped core
A core has $\given{0.3\ \text{m}}$ of iron ($\mu_r = \given{2000}$) and a gap of $\given{0.5\ \text{mm}}$, both of area $\given{20\ \text{cm}^2}$. The flux density is $\given{1.2\ \text{T}}$ throughout. Find the energy stored in the iron and in the gap.
:::given $l_i = 0.3\ \text{m}$, $\mu_r = 2000$, $l_g = 0.5\ \text{mm}$, $A = 20\ \text{cm}^2$, $B = 1.2\ \text{T}$
:::find energy in the iron and in the gap
:::idea Energy sits where it was hard to push the flux through. Air is 2000 times harder, so the tiny gap holds more than all the iron.
:::step Energy density in air. $\fx{w_g = B^2 \div (2\mu_0)}$
$B^2 = 1.44$
$2\mu_0 = 25.13 \times 10^{-7}$
$w_g = 1.44 \div (25.13 \times 10^{-7}) = 0.0573 \times 10^{7} = 5.73 \times 10^{5}\ \text{J/m}^3$
:::step Energy density in iron: $\mu_r$ times smaller.
$w_i = 5.73 \times 10^{5} \div 2000 = 286.5\ \text{J/m}^3$
:::step Volumes ($A = 20 \times 10^{-4} = 2 \times 10^{-3}\ \text{m}^2$).
$V_g = 2 \times 10^{-3} \times 0.5 \times 10^{-3} = 10^{-6}\ \text{m}^3$
$V_i = 2 \times 10^{-3} \times 0.3 = 6 \times 10^{-4}\ \text{m}^3$
:::step Energies. $\fx{W = w \times V}$
$W_g = 5.73 \times 10^{5} \times 10^{-6} = 0.573\ \text{J}$
$W_i = 286.5 \times 6 \times 10^{-4} = 0.172\ \text{J}$
:::answer $\ans{W_{iron} \approx 0.17\ \text{J};\ W_{gap} \approx 0.57\ \text{J}}$
**Sense check:** the gap is 600 times shorter than the iron, yet it holds over three-quarters of the energy. ✓
:::more **In lengths of air:** iron: $300/2000 = 0.15$ mm; gap 0.5 mm. The energy divides just so: $0.15 : 0.5 = 0.172 : 0.573$ ✓. So no powers of ten are needed for the ratio.

**Wrong turns**
- "Iron is full of flux, so it holds the energy": at the same B the energy per m³ is smaller where µ is larger.
- Taking H as the same in both.

**Compare with a spring:** pulling on a steel rod and a rubber band in series: the same force, but the rubber stretches and stores the energy.

**Use:** in the transformer of a flyback charger one wants to store energy: so its core **has** a gap. A normal transformer wants to pass energy on and not store it: no gap.
:::remember **w = B²/2μ.**
```

## The pull of an electromagnet

An electromagnet pulls a piece of iron across an air gap. Think of the gap as a "spring" of stored energy: if the gap closes by a small distance $dx$, the volume of the gap falls by $A\,dx$ and the energy $\dfrac{B^2}{2\mu_0} \times A\,dx$ is released as work $F \times dx$. So:

![The pull of an electromagnet: closing each gap by dx releases the energy that was in the volume A dx](fig:em1-electromagnet-pull)

Writing the energy balance as a line of working:

$F \times dx = \dfrac{B^2}{2\mu_0} \times (A \times dx)$

Cancel $dx$ from both sides:

$F = \dfrac{B^2 A}{2\mu_0}$

(This assumes B in the gap stays the same as the gap closes by the tiny $dx$, which is true for a tiny movement. We also ignore the much smaller energy in the iron.)

```formula
$$\fx{F = \dfrac{B^2 A}{2\mu_0}} \quad \text{(newton)} \qquad \text{force per m}^2\text{ (pressure)} = \dfrac{B^2}{2\mu_0}\ \ \text{N/m}^2$$

- $A$ = area of the pole face (each face, if there are two gaps, add the forces).
- With **AC**, $B = B_m\sin\omega t$ and the average of $\sin^2$ over a cycle is ½. So the **average** force is $\dfrac{B_m^2 A}{4\mu_0}$ (half the force at the peak).
```

Why does the force go as $B^2$ and not $B$? Doubling B doubles the flux leaving the pole **and** doubles the "grip" on the iron, just as $F = BIl$ has the field acting on a current that the field itself has set up. It also means the pull never changes sign: on AC the force pulses between zero and its peak twice per cycle (100 times a second on 50 Hz), which is why AC relays chatter unless fitted with a "shading ring".

```example Worked example 2: force density on an iron face
The flux density at the face of an iron pole is $\given{1\ \text{T}}$. Find the force per square metre on the face. Take $\mu_0 = 4\pi \times 10^{-7}$ H/m.
:::given $B = 1\ \text{T}$
:::find force density $\find{F/A}$
:::idea The field in the gap is like stretched rubber: it pulls the faces together.
:::step Square B.
$B^2 = 1 \times 1 = 1$
:::step Bottom of the formula. $\fx{2\mu_0}$
$2\mu_0 = 2 \times 12.566 \times 10^{-7} = 25.13 \times 10^{-7}$
:::step Divide. $\fx{F/A = B^2 \div (2\mu_0)}$
$F/A = 1 \div (25.13 \times 10^{-7})$
$= (1 \div 25.13) \times 10^{7}$
$1 \div 25 = 0.04$, so $1 \div 25.13 \approx 0.0398$
$= 0.0398 \times 10^{7} = 3.98 \times 10^{5}\ \text{N/m}^2$
:::answer $\ans{F/A \approx 3.98 \times 10^{5}\ \text{N/m}^2}$ (about 40 newton per square centimetre).
**Quick scaling:** force density goes as $B^2$. At 1.6 T it is $1.6^2 = 2.56$ times bigger: $2.56 \times 3.98 \times 10^5 \approx 1.02 \times 10^6$ N/m².
:::more **Another picture:** pull the faces apart by 1 mm at constant B: new field space of 1 m² × 1 mm must be filled with energy $\dfrac{B^2}{2\mu_0}$ per m³. This energy is your work: force × 1 mm. So force per m² = energy per m³ ✓: the same formula.

**Wrong turns**
- $2\mu_0$ → $\mu_0$: twice.
- B not squared.

**A number to keep:** 1 T → 4 bar (40 N/cm² = 4 kg on each cm²). 1.5 T → 9 bar. 2 T → 16 bar.

**Compare:** current-carrying conductors in the same field give a much smaller sideways push per m². So the pull across the gap is always larger than the turning force: a rotor that is not in the middle is drawn to one side ("unbalanced magnetic pull").
:::remember **40 N per cm² at 1 T, with B².**
```

```example Lifting force of a U-shaped magnet
A U-shaped electromagnet has two pole faces, each $\given{5\ \text{cm} \times 4\ \text{cm}}$, touching an iron bar. The flux density at each face is $\given{0.9\ \text{T}}$ (DC). What mass can it hold? Take $g = 9.81\ \text{m/s}^2$.
:::given two faces, each $A = 5\ \text{cm} \times 4\ \text{cm}$; $B = 0.9\ \text{T}$; DC
:::find the total pull and the mass it can hold
:::idea Each face pulls by itself, so take one and double.
:::step Area of one face.
$A = 0.05 \times 0.04 = 2 \times 10^{-3}\ \text{m}^2$
:::step Force on one face. $\fx{F = B^2 A \div (2\mu_0)}$
$B^2 = 0.81$
$B^2 A = 0.81 \times 2 \times 10^{-3} = 1.62 \times 10^{-3}$
$F_1 = 1.62 \times 10^{-3} \div (25.13 \times 10^{-7})$
$= (1.62 \div 25.13) \times 10^{4} = 0.0645 \times 10^{4} = 645\ \text{N}$
:::step Two faces, so add.
$F = 2 \times 645 = 1290\ \text{N}$
:::step Mass. $\fx{m = F \div g}$
$m = 1290 \div 9.81 = 131\ \text{kg}$
:::answer $\ans{F \approx 1290\ \text{N};\ m \approx 130\ \text{kg}}$
**Sense check:** two faces the size of a matchbox hold about two grown-ups. That is why lifting magnets in scrap yards can lift cars. ✓
:::more **With the number 40:** 0.81 × 40 = 32 N per cm²; × 20 cm² × 2 = 1290 N ✓.

**Wrong turns**
- One face only: 65 kg.
- Dividing by $\mu_0$ instead of $2\mu_0$.

**And with a gap?** 1 mm of rust or paint on both sides: the flux falls sharply, the pull with its square: half the B, a quarter of the load. So lifting magnets need clean faces, and one calculates with a safety factor.

**Power needed to hold?** In principle none: only the copper loss. No work is done while the load hangs still. A permanent magnet holds for years without any energy.

**Safety:** if the current fails, the load falls: so lifting magnets have a battery in reserve.
:::remember **F = B²A/2μ₀ per face.**
```

```example Average pull of an AC magnet
The same magnet is fed from AC so that the **peak** flux density at each face is $\given{0.9\ \text{T}}$. Find the average pull.
:::given as before, but $B = 0.9\sin\omega t$ T
:::find average pull
:::idea The pull follows B², so it never pushes. On average over the sine it is half of the peak.
:::step The pull follows $B^2$, and the average of $\sin^2$ over a cycle is ½.
average pull $= \tfrac12 \times$ (pull at the peak)
:::step Pull at the peak is the DC answer.
$= \tfrac12 \times 1290 = 645\ \text{N}$
:::answer $\ans{\text{about}\ 645\ \text{N}}$ on average, pulsing between 0 and 1290 N at 100 Hz.
**Watch out:** if an AC question gives the **RMS** flux density instead, use $B_{rms}^2 A/(2\mu_0)$ directly, since $B_m^2/2 = B_{rms}^2$.
:::more **Rattling:** the pull goes to zero 100 times a second. A spring would then pull the armature off for a moment: it hammers and buzzes.

**The cure:** a **shading ring**: a copper ring round a part of the pole. Its current delays the flux in this part. When the main flux passes zero, the delayed one still pulls. So the sum never becomes zero.

**Wrong turns**
- Average of B is zero, so force zero: B² counts.
- Taking 0.707 × 1290 = 912 N: the 0.707 belongs to B itself; for B² it is ½.

**Another difference from DC:** on AC the flux is fixed by the voltage: a gap does not weaken the pull much, but the current becomes large. So an AC contactor that cannot close (stuck) burns its coil; a DC one does not.
:::remember **AC: half, pulsing at 2f.** So AC magnets need a shading ring.
```

## Energy and co-energy

For a coil, draw its **flux linkage λ** against its **current i**. For an air-cored coil this is a straight line ($\lambda = Li$); for an iron-cored coil it bends over as the iron saturates.

Why is the energy an area on this graph? In the topic *Induced EMF* we saw that the source delivers energy $dW = e\,i\,dt$, and $e = d\lambda/dt$, so $dW = i\,d\lambda$. Adding up these thin strips as λ grows gives the area between the curve and the **λ-axis**.

![Energy and co-energy on the λ-i graph: (a) linear, the two areas are equal; (b) saturating, co-energy is larger](fig:em1-lambda-i)

```definition
**Field energy** $W = \displaystyle\int_0^{\lambda} i\,d\lambda$: the area between the λ-i curve and the **λ-axis**.

**Co-energy** $W' = \displaystyle\int_0^{i} \lambda\,di$: the area between the λ-i curve and the **i-axis**.

Together they fill the rectangle: $W + W' = \lambda\,i$.
```

Co-energy has no simple physical meaning by itself; it is a handy book-keeping quantity, because it is written in terms of **current**, the thing we usually know and control.

```remember
- **Linear** magnetic circuit (constant permeability, e.g. an air core, or iron used well below saturation): the λ-i graph is a straight line, the two areas are equal triangles, so **energy = co-energy** $= \tfrac12 L i^2$.
- **Saturating** iron: the curve bends towards the i-axis, so the area under it is bigger: **co-energy > energy**.
```

### Force from co-energy

When the moving part (say, an armature that closes an air gap $x$) moves, the force on it can be found from the co-energy.

Here is the reason in short. Hold the current fixed and let the armature move by $dx$. The source puts in electrical energy $i\,d\lambda$. Part of it goes to raise the stored energy, $dW$, and the rest is mechanical work, $F\,dx$. So $F\,dx = i\,d\lambda - dW$. Since $W' = \lambda i - W$, at constant $i$ we have $dW' = i\,d\lambda - dW$. Therefore $F\,dx = dW'$, and:

```formula
$$\fx{F = \dfrac{\partial W'(i, x)}{\partial x}} \quad \text{(current kept constant)}$$

1. Write λ as a function of $i$ and $x$.
2. Integrate λ with respect to $i$ (treat $x$ as a constant) to get $W'(i, x)$.
3. Differentiate $W'$ with respect to $x$ (treat $i$ as a constant).
4. Put in the numbers. A negative sign means the force acts to **reduce** $x$ (to close the gap).

For a linear system $W' = \tfrac12 L(x)\,i^2$, so $F = \tfrac12\,i^2\,\dfrac{dL}{dx}$.
```

(The symbol ∂, "partial d", means "the rate of change with respect to one quantity while the others are held fixed".)

```example Worked example 3: force from co-energy
For an electromagnet, $\lambda = \dfrac{0.02\,i}{x}$ Wb-turn, where $x$ is the air gap in metre. Find the force on the armature when $\given{i = 5\ \text{A}}$ and $\given{x = 4\ \text{mm}}$.
:::given $\lambda = 0.02\,i/x$, $i = 5\ \text{A}$, $x = 4\ \text{mm}$
:::find the force $F$
:::idea If λ is known as a function of i and x, first sum up over the current (co-energy), then ask how it changes with the gap.
:::step Integrate λ with respect to i to get the co-energy ($x$ is a constant here).
$W' = \int_0^{i} \dfrac{0.02\,i}{x}\,di$
$= \dfrac{0.02}{x} \times \dfrac{i^2}{2}$
$= \dfrac{0.01\,i^2}{x}$
:::step Differentiate with respect to $x$ ($i$ is a constant here). $\fx{F = \partial W'/\partial x}$
$F = 0.01\,i^2 \times \dfrac{d}{dx}\left(\dfrac{1}{x}\right)$
$= 0.01\,i^2 \times \left(-\dfrac{1}{x^2}\right)$
$= -\dfrac{0.01\,i^2}{x^2}$
:::step Put in the numbers.
$i^2 = 25$
$x = 0.004\ \text{m}$, so $x^2 = 0.000016 = 1.6 \times 10^{-5}$
$0.01 \times 25 = 0.25$
$F = -0.25 \div (1.6 \times 10^{-5})$
$= -(0.25 \div 1.6) \times 10^{5}$
$0.25 \div 1.6 = 0.15625$
$= -0.15625 \times 10^{5} = -15\,625\ \text{N}$
:::answer $\ans{|F| \approx 15\,600\ \text{N}}$; the minus sign says the force acts to close the gap.
:::more **Two steps, two letters:** first sum over **i** (x stands still), then differentiate by **x** (i stands still). Who mixes the letters is lost.

**Wrong turns**
- Differentiating λ itself by x without integrating.
- Taking the field energy with i fixed and the plus sign: for a straight-line system both energies are equal, so the size is right; for saturated iron it would be wrong.
- mm not changed: x = 4.

**Read off L:** $\lambda = L\,i$: $L = \dfrac{0.02}{x}$; $F = \frac12i^2\dfrac{dL}{dx}$: $\frac12\times25\times\left(-\dfrac{0.02}{x^2}\right)$: the same 15 625 ✓: the shorter way.

**How does it grow?** Half the gap: four times the pull. So a relay closes with a bang, and holds with much less current: used in "economy" circuits.
:::remember **F = ∂W′/∂x at fixed i. Minus: closes the gap.**
```

```example Force from a changing inductance
A relay coil's inductance depends on the armature gap as $L = \dfrac{6 \times 10^{-4}}{x}$ H ($x$ in metre). Find the force when the coil carries $\given{2\ \text{A}}$ and the gap is $\given{2\ \text{mm}}$.
:::given $L(x) = 6 \times 10^{-4}/x$, $i = 2\ \text{A}$, $x = 2\ \text{mm}$
:::find force $F$
:::idea The force always tries to make L larger, so to close the gap.
:::step The system is linear, so use $\fx{F = \tfrac12 i^2\,dL/dx}$. First find $dL/dx$.
$dL/dx = 6 \times 10^{-4} \times (-1/x^2) = -6 \times 10^{-4}/x^2$
:::step Put in $x = 0.002\ \text{m}$.
$x^2 = 4 \times 10^{-6}$
$dL/dx = -6 \times 10^{-4} \div (4 \times 10^{-6}) = -150\ \text{H/m}$
:::step Force.
$\tfrac12 i^2 = \tfrac12 \times 4 = 2$
$F = 2 \times (-150) = -300\ \text{N}$
:::answer $\ans{|F| = 300\ \text{N}}$, acting to close the gap.
**Sense check:** L grows as the gap closes, and the force always acts to **increase** L (pull the iron in to make the flux path easier). ✓
:::more **The rule behind it:** iron always moves so that L grows: into the coil, towards the pole, parallel to the field.

**Wrong turns**
- ½ forgotten: 600 N.
- $L = 0.3$ H put into the formula in the place of dL/dx.

**Short cut for L = k/x:** $F = \frac12i^2\dfrac{L}{x}$: L at 2 mm = 0.3 H: $2\times\dfrac{0.3}{0.002} = 300$ ✓.

**Where you meet it:** reluctance motor: L changes with the **angle**: torque $T = \frac12i^2\dfrac{dL}{d\theta}$: the same formula, turning instead of pulling. And the moving-iron instrument: deflection goes with $i^2$: works on AC and DC, but has an uneven scale.

**Energy in it:** $\frac12\times0.3\times4 = 0.6$ J.
:::remember **F = ½i² · dL/dx.**
```

## Summary of this topic

- $F = BIl\sin\theta$ (from $e = Blv$ and energy balance; left-hand rule); torque on a coil $T = NBIA$.
- Torque of a machine is proportional to $F_s F_r \sin\delta$: stator field, rotor field and the angle between them; the two fields must be stationary relative to each other.
- Motor and generator actions always occur together (back EMF; opposing torque).
- Stored energy $\tfrac12 LI^2 = \tfrac12 F\Phi$; energy density $\tfrac12 BH = B^2/(2\mu)$: most of the stored energy is in the air gap.
- Pull across a gap $F = B^2A/(2\mu_0)$ per face; with AC the average is half the peak.
- Energy $= \int i\,d\lambda$, co-energy $= \int \lambda\,di$; equal for a linear system, co-energy larger when the iron saturates. $F = \partial W'/\partial x$ at constant current; linear: $F = \tfrac12 i^2\,dL/dx$.

## How the exam asks it

```remember
Most of the stored energy sits in the **air gap**. Pull of a magnet $F = B^2A/(2\mu_0)$; with AC the average pull is half the peak.
```

```watchout
- Two pole faces: work out the pull on **each** face and add.
- The force always acts to **shorten the gap** (increase L), whatever the direction of the current.
```

**Typical GATE-style question:** *"In an electromagnet with an air gap, most of the magnetic energy is stored in…"* **The air gap.**
