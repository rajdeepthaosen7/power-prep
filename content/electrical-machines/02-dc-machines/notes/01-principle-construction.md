## One machine, two jobs

Think of a bicycle dynamo. You pedal, the small wheel turns, and the lamp glows: mechanical energy has become electrical energy. Now think of a toy car motor. You connect a battery, and the wheels turn: electrical energy has become mechanical energy.

A **DC machine** does both jobs. It is a rotating machine that works with direct current:

- As a **generator** (also called a **dynamo**): we turn its shaft with an engine or turbine, and it gives out **DC voltage**.
- As a **motor**: we feed it DC, and its shaft turns a load.

Nothing in the construction changes between the two. Only the **direction of energy flow** changes. So we learn the machine once and use that knowledge both ways.

```definition
**DC machine:** a rotating machine that converts mechanical energy into DC electrical energy (generator) or DC electrical energy into mechanical energy (motor). The same machine can do either job.
```

## Two laws run the whole machine

Every DC machine stands on two ideas you already met in Chapter 1.

**Idea 1: a conductor moving in a magnetic field gets an emf.** Take a straight wire of length $l$ inside a magnetic field of flux density $B$. Move it across the field at speed $v$. The wire "cuts" flux lines, and an emf appears across its ends:

```formula
$$e = B\,l\,v\ \text{volts}$$
$B$ = flux density (tesla, T), $l$ = length of the wire inside the field (metre, m), $v$ = speed of the wire **across** the field (metre per second, m/s).
```

The direction is found with **Fleming's right-hand rule**: hold the thumb, first finger and second finger of the right hand at right angles to each other. **F**irst finger = **F**ield (N to S), thu**M**b = **M**otion of the wire, se**C**ond finger = **C**urrent (the direction of the induced emf).

**Idea 2: a current-carrying conductor in a magnetic field feels a force.** Pass a current $I$ through the same wire, kept still in the field. It is pushed sideways:

```formula
$$F = B\,I\,l\ \text{newtons}$$
Direction: **Fleming's left-hand rule** (same fingers, left hand; second finger = current, thumb = force).
```

A generator uses Idea 1. A motor uses Idea 2. And as we will see at the end of this topic, **every running machine uses both at the same time**.

```example Worked example 1: emf in one conductor
A conductor of active length $\given{0.25\ \text{m}}$ moves at $\given{20\ \text{m/s}}$ across a field of $\given{0.8\ \text{T}}$. Find the emf induced in it.
:::given $B = 0.8$ T, $l = 0.25$ m, $v = 20$ m/s
:::find the emf $e$
:::step Multiply $B$ by $l$. $\fx{e = Blv}$
$0.8 \times 0.25 = 0.2$
:::step Multiply by $v$.
$0.2 \times 20 = 4$ V
:::answer $\ans{e = 4\ \text{V}}$ in one conductor. A real armature joins hundreds of such conductors in series to get hundreds of volts.
```

## From one wire to a machine: the problem of AC

A real machine cannot move a wire in a straight line for ever. It makes the wire go **round and round** between a N pole and a S pole. Follow one conductor through one revolution:

1. Under the **N pole** the conductor cuts the flux coming out of the N pole. The right-hand rule gives an emf in one direction, say **into** the page.
2. On the **neutral axis**, midway between the poles, the conductor moves along the flux lines and cuts none. The emf is **zero**.
3. Under the **S pole** the conductor cuts the flux going into the S pole. The field it cuts now points the opposite way, so the emf comes out **reversed**: out of the page.
4. On the other neutral axis it is zero again, and then the cycle repeats.

So the emf in every armature conductor goes $+ \to 0 \to - \to 0 \to +$ as it turns. **The emf inside the armature is alternating (AC).** Every rotating machine, AC or DC, makes AC inside.

How then does a DC machine give DC at its terminals? With one clever part: the **commutator**.

## The commutator: a mechanical rectifier

![One coil, a two-segment commutator, and what the brushes see](fig:em2-commutator)

Look at the figure. The two ends of the coil are not joined to two full rings (that would give AC out, as in an alternator). Instead they go to the two halves of a **split ring**. Each half is called a **segment**. Two carbon **brushes** press on the ring, and the brushes **do not move**.

Now watch what happens as the coil turns:

1. For the first half turn, coil side 1 is under the N pole, and its segment touches the **left** brush.
2. Exactly when the coil emf reverses (the coil passes the neutral axis), the two segments also **swap brushes**. Coil side 1 is now under the S pole, but its segment now touches the **right** brush.
3. So whichever coil side is under the N pole is always connected to the **same** brush.

The coil emf reverses, and the connection reverses at the same moment. **Two reversals cancel.** The brush voltage always has one polarity.

With one coil, the brush voltage is a row of bumps (middle graph): one way only, but far from steady. A real armature has **many coils** spread round its surface, joined through **many segments**. Their bumps overlap and fill each other's gaps, and the brush voltage becomes almost steady DC (bottom graph).

```definition
**Commutator:** a cylinder of hard-drawn copper **segments**, insulated from each other by thin sheets of **mica**, fixed on the shaft. Each coil end is joined to a segment. Fixed **brushes** press on it.

**Job:** in a generator it turns the AC made inside the armature into DC at the brushes (a **mechanical rectifier**). In a motor it does the reverse job: it reverses the current in each conductor as the conductor passes from one pole to the next, so that the torque always acts in the same direction (a **mechanical inverter**).
```

```remember
- Inside the armature, voltage and current are **AC**. At the brushes they are **DC**.
- More coils and segments → smoother DC.
- Each conductor's current reverses every time it passes from one pole to the next. With $P$ poles and speed $N$ rpm, the frequency of this reversal is $f = \dfrac{PN}{120}$ Hz.
```

## A tour of the machine

![Cross-section of a two-pole DC machine](fig:em2-machine-section)

Let us walk through the machine from the outside in, using the figure. The machine has a fixed part, the **stator** (yoke, poles, field winding, brushes), and a rotating part, the **rotor**, which in a DC machine is called the **armature** (armature core, winding, commutator, shaft).

**1. Yoke (outer frame).** The heavy outer ring. It has two jobs: it **holds** the poles and protects the inside, and it **carries the flux** from one pole round to the next. Follow the dashed flux path in the figure: from the N pole down through the armature to the S pole, then back up through the yoke on both sides. The yoke carries **steady** flux, so it can be made of solid cast iron (small machines) or rolled steel (large machines).

**2. Main poles and pole shoes.** The poles stick inward from the yoke. Each has a **pole core**, which carries the field winding, and a wider, curved **pole shoe** at its tip. The shoe does two jobs: it **spreads the flux** evenly over the air gap, and it **supports** the field coil so that the coil cannot slip off. Poles are made of **laminations** (thin sheets), because the passing armature slots make the flux at the pole face ripple a little.

**3. Field winding.** Copper coils wound on the pole cores and carrying **DC**. This current makes the **main flux** $\phi$ of the machine. The coils are joined so that the poles come out **alternately N and S**. (How the field winding is fed, shunt, series or separately, is topic 4.)

**4. Air gap.** The small gap between the pole shoes and the armature, usually a few millimetres. It must be small, because air has a very high reluctance (Chapter 1), and a big gap would need a very big field current.

**5. Armature core.** A cylinder of **laminated silicon steel** with **slots** on its surface to hold the conductors. It gives the flux an easy (low-reluctance) path between the poles.

Why laminated? The armature core **rotates** in the field, so each part of it sees N, then S, then N again. The flux in it keeps reversing, and that causes the two core losses of Chapter 1: **eddy-current loss**, cut by using thin insulated laminations (about 0.5 mm), and **hysteresis loss**, cut by using **silicon steel**.

**6. Armature winding.** Copper conductors placed in the slots and joined into coils. **This is where the emf is induced and where the load current flows.** (How the coils are joined is topic 2.)

**7. Commutator and brushes.** Explained above. Brushes are made of **carbon or graphite**: soft enough not to wear the copper, self-lubricating, and with a useful contact resistance that helps commutation (topic 3). Springs press them onto the commutator.

**8. Shaft and bearings.** The shaft carries the armature and the commutator and passes the mechanical power in or out.

```formula
| Part | Made of | Main job |
|---|---|---|
| Yoke | cast iron or rolled steel (solid) | mechanical support; carries flux between poles |
| Pole core and shoe | laminated steel | carries field coil; shoe spreads flux over the gap |
| Field winding | copper, carries DC | makes the main flux |
| Armature core | laminated silicon steel, slotted | low-reluctance flux path; holds conductors |
| Armature winding | copper in slots | emf induced here; load current flows here |
| Commutator | hard-drawn copper segments with mica between | AC inside ↔ DC outside |
| Brushes | carbon or graphite | connect the moving commutator to the outside circuit |
```

```remember
- **Laminated** = the parts where flux changes: armature core and pole shoes. **Solid** is fine where flux is steady: the yoke.
- Armature core: laminations against **eddy-current** loss, silicon steel against **hysteresis** loss.
- Commutator segments: copper; insulation between them: **mica**.
- Brushes: **carbon / graphite**.
```

## Which parts of the armature make the emf?

Look at one armature coil. It has two straight **coil sides** lying in slots under the poles, and two curved **end connections** (the **overhang**) that join the sides at the two ends of the core.

Only the coil sides lie in the air gap, in the flux. They cut flux and produce emf. The overhang sticks out beyond the core, where there is almost no flux, so it produces **no** emf. It only joins the sides, and it adds resistance.

```remember
Only the **coil sides in the slots** (the **active conductors**) take part in emf generation. The end connections (overhang) do not.
```

## Generator action and motor action happen together

Here is an idea that makes the rest of this chapter easy. In **every** running DC machine, both laws act at once:

- The armature **moves** in the field, so an emf is induced in its conductors ($e = Blv$).
- The armature conductors **carry current** in the field, so they feel a force ($F = BIl$).

What differs is which one is the cause and which one is the side effect.

**In a generator** we drive the shaft, so the emf is the cause. When a load is connected, current flows in the armature. These current-carrying conductors now feel a force, and by Lenz's law the force **opposes** the rotation. The engine must push against it, and that push is exactly how mechanical energy turns into electrical energy. (Switch on more lamps: more current, more opposing force. You can hear a small generator slow down.)

**In a motor** we feed current, so the force is the cause, and the armature turns. But now the turning conductors cut flux, and an emf is induced in them. By Lenz's law this emf **opposes** the supply voltage. It is called the **back emf** (topic 5). The supply must push current against it, and that is how electrical energy goes into the machine.

```example Worked example 2: force on a conductor
The conductor of Worked example 1 ($\given{B = 0.8\ \text{T}}$, $\given{l = 0.25\ \text{m}}$) now carries $\given{50\ \text{A}}$. Find the force on it.
:::given $B = 0.8$ T, $l = 0.25$ m, $I = 50$ A
:::find the force $F$
:::step Multiply $B$ by $I$. $\fx{F = BIl}$
$0.8 \times 50 = 40$
:::step Multiply by $l$.
$40 \times 0.25 = 10$ N
:::answer $\ans{F = 10\ \text{N}}$ on each conductor. Hundreds of conductors, each pushed at some radius from the shaft, add up to the motor's torque.
```

```remember
- Generator: the armature current makes a force that **opposes rotation** (the prime mover must overcome it).
- Motor: the rotation makes an emf that **opposes the supply** (the back emf).
- Both are Lenz's law, and both are needed for energy conversion.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Function of the commutator in a DC generator: converts the AC induced in the armature into DC at the brushes (mechanical rectifier). In a motor: keeps the torque in one direction.
- Commutator segments are insulated from each other by **mica**.
- Brushes are made of **carbon** (graphite).
- Armature core is **laminated** to reduce **eddy-current loss**, and made of **silicon steel** to reduce **hysteresis loss**.
- Yoke: gives mechanical support **and** carries the flux; it may be solid.
- Pole shoes **spread the flux** in the air gap and support the field coils.
- Parts of the armature that take active part in emf generation: the **coil sides in the slots** (not the overhang).
- Emf in an armature conductor is **alternating**; frequency $f = PN/120$.
- Generator: Fleming's **right**-hand rule. Motor: Fleming's **left**-hand rule.
```

```watchout
- The commutator is not a slip ring. Two full slip rings give **AC** out (as in an alternator); a split ring (commutator) gives **DC**.
- "The armature of a DC generator produces DC" is **false**: the armature produces AC; the commutator rectifies it.
- The air gap is kept **small** to keep the reluctance low (and so the field current small).
```
