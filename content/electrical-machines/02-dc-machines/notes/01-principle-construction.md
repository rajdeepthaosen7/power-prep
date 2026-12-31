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

Every DC machine stands on two ideas you already met in Chapter 1. Let us see them again, side by side, because the whole chapter is built from them.

![Left: a conductor pushed across the field gets an emf. Right: a conductor carrying current in the field gets a force](fig:em2-two-laws)

**Idea 1: a conductor moving in a magnetic field gets an emf.** Take a straight wire inside a magnetic field. Let us name the quantities first:

- $B$ = **flux density** of the field, in tesla (T). It says how crowded the flux lines are. A DC machine's air gap has about 0.5 to 1 T.
- $l$ = **active length** of the wire, the part that lies inside the field, in metres (m). Say 0.25 m.
- $v$ = **speed** of the wire **across** the field lines, in metres per second (m/s). Say 20 m/s.

Why should an emf appear? Faraday's law says: emf = flux cut per second. Watch the wire for one second. It moves a distance $v$, so it sweeps out a rectangle of length $l$ and width $v$, an area of $l \times v$ square metres. The flux passing through that area is flux density × area $= B \times l \times v$ webers. So in one second the wire cuts $Blv$ webers of flux, and the emf is:

```formula
$$e = B\,l\,v\ \text{volts}$$
$B$ = flux density (T), $l$ = active length (m), $v$ = speed **across** the field (m/s).
```

If the wire moves **along** the field lines instead of across them, it cuts nothing, and $e = 0$. Keep this in mind: it is the reason a DC machine has a "neutral axis".

The direction is found with **Fleming's right-hand rule**: hold the thumb, first finger and second finger of the right hand at right angles to each other. **F**irst finger = **F**ield (N to S), thu**M**b = **M**otion of the wire, se**C**ond finger = **C**urrent (the direction of the induced emf).

**Idea 2: a current-carrying conductor in a magnetic field feels a force.** Pass a current $I$ (amperes, A) through the same wire, kept still in the field. It is pushed sideways:

```formula
$$F = B\,I\,l\ \text{newtons}$$
Direction: **Fleming's left-hand rule** (same fingers, left hand; second finger = current, thumb = force).
```

This is really how the tesla is defined: a field is 1 T if a wire 1 m long carrying 1 A feels 1 N. So you do not need to "prove" $F = BIl$; it is the meaning of $B$.

A generator uses Idea 1. A motor uses Idea 2. And as we will see at the end of this topic, **every running machine uses both at the same time**.

```example Worked example 1: emf in one conductor
A conductor of active length $\given{0.25\ \text{m}}$ moves at $\given{20\ \text{m/s}}$ across a field of $\given{0.8\ \text{T}}$. Find the emf induced in it.
:::given $B = 0.8$ T, $l = 0.25$ m, $v = 20$ m/s
:::find the emf $\find{e}$
:::idea Each conductor sweeps across the field and gets a small voltage. A machine puts hundreds of them in a row.
:::step Multiply $B$ by $l$. $\fx{e = Blv}$
$0.8 \times 0.25 = 0.2$
:::step Multiply by $v$.
$0.2 \times 20 = 4$ V
:::answer $\ans{e = 4\ \text{V}}$ in one conductor. Sense check: flux cut per second $= 0.8\ \text{T} \times (0.25 \times 20)\ \text{m}^2 = 4$ Wb/s, and 1 Wb/s is 1 V ✓. A real armature joins hundreds of such conductors in series to get hundreds of volts.
:::more **A mower on a meadow:** the wider the blade, the faster the walk and the thicker the grass, the more is cut per second.

**Wrong turns**
- Speed put in rpm: only m/s; v = πDN/60.
- Total length instead of the active length: the end connections lie outside the field.
- Conductor moving **along** the lines: nothing is cut: 0 V.

**From one bar to the machine:** 500 bars in 2 paths: 250 in series: 250 × 4 V = 1000 V at the peak; but not all bars stand under a pole: average field about 0.6 to 0.7 of the peak.

**Change one thing:** with an angle of 30° between v and B: 2 V. Speed doubled: 8 V.

**Large machines:** B is limited by iron (about 1 T in the gap), v by the strength of the rotor (about 80 m/s for dc): so only length and number of bars are left: this is why big machines are big.

**Direction:** Fleming's right hand: thumb movement, first finger field, second finger emf.
:::remember **e = Blv.**
```

```example Worked example 2: force on a conductor
The conductor of Worked example 1 ($\given{B = 0.8\ \text{T}}$, $\given{l = 0.25\ \text{m}}$) now carries $\given{50\ \text{A}}$. Find the force on it.
:::given $B = 0.8$ T, $l = 0.25$ m, $I = 50$ A
:::find the force $\find{F}$
:::idea The same conductor with a current is pushed. So the same machine is generator and motor.
:::step Multiply $B$ by $I$. $\fx{F = BIl}$
$0.8 \times 50 = 40$
:::step Multiply by $l$.
$40 \times 0.25 = 10$ N
:::answer $\ans{F = 10\ \text{N}}$ on each conductor (about the weight of 1 kg). Hundreds of conductors, each pushed at some radius from the shaft, add up to the motor's torque.
:::more **A hand pushing on each rung of a wheel:** each push small, together a strong torque.

**Wrong turns**
- F = Bl/I.
- Force along the field: it stands **across** both field and current.
- Fleming's right hand for a motor: here it is the left.

**To a torque:** 300 such bars at radius 0.15 m: 300 × 10 × 0.15 = 450 N·m (if all lay under poles).

**Both at once:** in example 1 the bar moved at 20 m/s and gave 4 V; with 50 A it takes 200 W electrically; mechanically F·v = 10 × 20 = 200 W ✓. **EI = Fv:** the whole energy conversion in one line: neither the voltage nor the force comes alone.

**In a generator** the same force acts **against** the movement: the turbine must push it: so a loaded generator is hard to turn, an unloaded one easy.

**A practical point:** the force acts mainly on the teeth, not on the wire in the slot: so the insulation is not crushed.
:::remember **F = BIl.**
```

## From one wire to a coil: the emf is AC

A real machine cannot move a wire in a straight line for ever. It makes the wire go **round and round** between a N pole and a S pole. Two wires, joined at the far end, make a **coil**. The two straight parts lying in the field are its two **coil sides**; call them **a** and **b**. They always sit on opposite sides of the circle.

Let us follow the coil through one revolution. Measure the angle $\theta$ (theta) from the position where the coil sides are on the **neutral axis** (the line midway between the poles, here the vertical line).

![The coil at 0°, 90°, 180° and 270°: which side is under which pole, and which segment touches which brush](fig:em2-coil-angles)

1. **θ = 0°.** Sides a and b are at the top and the bottom. They are moving sideways, **along** the field lines. They cut no flux, so the emf is **zero**.
2. **θ = 90°.** Side a is under the S pole, side b under the N pole. Now each side moves straight up or down, **across** the field lines, at full speed. The emf is **largest**.
3. **θ = 180°.** The sides are on the neutral axis again: emf zero.
4. **θ = 270°.** Side a is now under the N pole and side b under the S pole. Each side cuts the field the **other way round**, so the emf in the coil is **reversed**.

**How big is the emf at any angle?** At angle $\theta$, a side moves along the circle at speed $v$, but only the part of its velocity **across** the field, $v\sin\theta$, cuts flux. (At $\theta = 0$, $\sin 0 = 0$; at $\theta = 90°$, $\sin 90° = 1$.) So one side has $Blv\sin\theta$. The two sides are joined in series round the loop, and their emfs **add**: one is under N moving one way, the other is under S moving the other way, so both push current the same way round the loop. So:

```formula
$$e_{coil} = 2Blv\sin\theta$$
$v$ = speed of a coil side on its circle $= \omega r$, where $r$ = radius (m) and $\omega$ = speed in radians per second.
```

So the emf **inside every armature coil is alternating (AC)**: it goes $0 \to + \to 0 \to - \to 0$ every revolution. Every rotating machine, AC or DC, makes AC inside. (In a real machine the pole shoes make the field nearly uniform under each pole, so the wave has a flat top instead of a smooth sine. That changes nothing in the argument.)

```example Worked example 3: emf of one coil at different angles
A single-turn coil has sides of active length $\given{0.2\ \text{m}}$, each moving at $\given{15\ \text{m/s}}$ in a uniform field of $\given{0.5\ \text{T}}$. Find the coil emf at $\given{\theta = 30°}$ and at $\given{\theta = 90°}$.
:::given $B = 0.5$ T, $l = 0.2$ m, $v = 15$ m/s
:::find $\find{e}$ at 30° and at 90°
:::idea The coil has two sides, and their voltages add. Only the part of the speed across the lines counts, so it goes up and down like a sine.
:::step One side at full speed across the field. $\fx{Blv}$
$0.5 \times 0.2 = 0.1$
$0.1 \times 15 = 1.5$ V
:::step Two sides in series.
$2 \times 1.5 = 3$ V (this is $2Blv$)
:::step At 30°, $\sin 30° = 0.5$. $\fx{e = 2Blv\sin\theta}$
$3 \times 0.5 = 1.5$ V
:::step At 90°, $\sin 90° = 1$.
$3 \times 1 = 3$ V
:::answer $\ans{1.5\ \text{V at } 30°;\ 3\ \text{V at } 90°}$. At 0° and 180° it is 0 V, and at 270° it is −3 V. That is AC.
:::more **A swing door in the wind:** full wind when it stands along, none when edge-on.

**Wrong turns**
- θ from the lines or from the plane? Here θ is between the **movement** and the field. If a question gives the angle of the coil's plane or its flux, cos may be right. At greatest flux the emf is zero.
- 1.5 V for 90°: one side only.

**By flux:** φ = BA cos ωt, e = ωBA sin ωt: with width w: v = ωw/2: 2Blv ✓.

**Average of half a wave:** 2/π × 3 = 1.91 V: what a commutator with only two segments would give. With many coils side by side the ripple becomes small: with 20 segments per pole under 1%.

**So the commutator** is a rotating rectifier: it turns the connection just when the emf goes through zero. A motor uses the same in reverse: an inverter: the "brushless dc motor" does it with transistors.
:::remember **Inside every DC machine there is AC.**
```

How then does a DC machine give DC at its terminals? With one clever part: the **commutator**.

## The commutator: a mechanical rectifier

Look again at the coil picture. The two ends of the coil are not joined to two full rings (that would give AC out, as in an alternator). Instead they go to the two halves of a **split ring**. Each half is called a **segment**. Segment a (orange) is joined to coil side a; segment b (teal) to side b. Two carbon **brushes** press on the ring, and the brushes **do not move**.

Now watch what happens as the coil turns:

1. At **90°**, side a is under the S pole, and segment a touches the **right** brush.
2. At **180°**, exactly when the coil emf passes through zero, the gap between the segments passes the brushes. The segments **swap brushes**.
3. At **270°**, the coil emf has reversed. But now it is side **b** that is under the S pole, and segment **b** is the one touching the right brush.

So **whichever coil side is under the S pole is always connected to the same (right) brush**. The emf in the coil reverses, and at the same moment the connection to the outside reverses. **Two reversals cancel.** The brush voltage always has one polarity.

![Top: the emf inside the coil is AC. Bottom: at the brushes it is always one way, because the segments swap brushes at every zero](fig:em2-coil-waveform)

With one coil, the brush voltage is a row of bumps: one way only, but far from steady. A real armature has **many coils** spread round its surface, joined through **many segments**. Their bumps are shifted from each other, so they overlap and fill each other's gaps, and the brush voltage becomes almost steady DC.

![One coil, a two-segment commutator, and what the brushes see; many coils give almost steady DC](fig:em2-commutator)

```definition
**Commutator:** a cylinder of hard-drawn copper **segments**, insulated from each other by thin sheets of **mica**, fixed on the shaft. Each coil end is joined to a segment. Fixed **brushes** press on it.

**Job:** in a generator it turns the AC made inside the armature into DC at the brushes (a **mechanical rectifier**). In a motor it does the reverse job: it reverses the current in each conductor as the conductor passes from one pole to the next, so that the torque always acts in the same direction (a **mechanical inverter**).
```

### How fast does the current inside reverse?

One full cycle of AC (+ then −) happens while a conductor passes **one pair of poles** (one N and one S). Let us count the cycles per second:

- A machine with $P$ poles has $P/2$ pairs of poles. So one revolution gives $P/2$ cycles.
- At $N$ revolutions per minute (rpm), the shaft makes $N/60$ revolutions per second.
- Cycles per second = cycles per revolution × revolutions per second $= \dfrac{P}{2}\times\dfrac{N}{60}$.

```formula
$$f = \frac{P}{2}\times\frac{N}{60} = \frac{PN}{120}\ \text{Hz}$$
$P$ = number of poles, $N$ = speed in rpm. This is the frequency of the AC inside each armature conductor.
```

```example Worked example 4: frequency inside the armature
A $\given{6}$-pole DC generator runs at $\given{1000\ \text{rpm}}$. How many times a second does the emf in one armature conductor complete a cycle?
:::given $P = 6$, $N = 1000$ rpm
:::find $\find{f}$
:::idea Passing one pair of poles is one full cycle. Three pairs, three cycles in each turn.
:::step Pairs of poles.
$6 \div 2 = 3$ cycles per revolution
:::step Revolutions per second.
$1000 \div 60 = 16.67$
:::step Multiply. $\fx{f = PN/120}$
$3 \times 16.67 = 50$ Hz
:::answer $\ans{f = 50\ \text{Hz}}$, the same as the mains. Check: $6 \times 1000 / 120 = 50$ ✓. The armature core iron is magnetised back and forth at this frequency too, which is why it must be laminated (below).
:::more **A child on a roundabout passes three pairs of parents (north, south) in each round.**

**Wrong turns**
- $\dfrac{NP}{60}$: 100 Hz: P is the number of poles, not of pairs.
- "It is a dc machine: f = 0": outside yes, inside no.
- Frequency of the poles' iron: they see a standing field: 0 (nearly): so poles need less lamination, only the pole shoes.

**What follows from f?** Iron loss of the armature: hysteresis ∝ f, eddy ∝ f². Thin sheets of 0.35 to 0.5 mm.

**Change one thing:** 4 poles, 1500 rpm: 50 Hz as well; 6 poles, 3000 rpm: 150 Hz: hot iron: fast machines have few poles.

**The same formula** serves alternators and induction motors: $N_s = \dfrac{120f}{P}$. One formula, three chapters.

**In degrees:** one round = 360° mechanical = 1080° electrical here: factor P/2.
:::remember **f = PN/120.**
```

```remember
- Inside the armature, voltage and current are **AC**. At the brushes they are **DC**.
- More coils and segments → smoother DC.
- Frequency of the AC inside: $f = \dfrac{PN}{120}$ Hz.
```

## A tour of the machine

![Cross-section of a two-pole DC machine with its parts and the flux path](fig:em2-machine-section)

Let us walk through the machine from the outside in, using the figure. The machine has a fixed part, the **stator** (yoke, poles, field winding, brushes), and a rotating part, the **rotor**, which in a DC machine is called the **armature** (armature core, winding, commutator, shaft).

**1. Yoke (outer frame).** The heavy outer ring. It has two jobs: it **holds** the poles and protects the inside, and it **carries the flux** from one pole round to the next. Follow the dashed flux path in the figure: from the N pole down through the armature to the S pole, then back up through the yoke on both sides. Notice that each half of the yoke carries only **half** the pole flux. The yoke carries **steady** flux (it never reverses), so it can be made of **solid** cast iron (small machines) or rolled steel (large machines).

**2. Main poles and pole shoes.** The poles stick inward from the yoke. Each has a **pole core**, which carries the field winding, and a wider, curved **pole shoe** at its tip. The shoe does two jobs: it **spreads the flux** evenly over the air gap (this gives the flat-topped emf we saw), and it **supports** the field coil so that the coil cannot slip off. Poles are made of **laminations** (thin sheets), because the passing armature teeth and slots make the flux at the pole face ripple a little, and a rippling flux makes eddy currents.

**3. Field winding.** Copper coils wound on the pole cores and carrying **DC**. This current makes the **main flux** $\phi$ (phi, in webers) of the machine. The coils are joined so that the poles come out **alternately N and S**. (How the field winding is fed, shunt, series or separately, is topic 4.)

**4. Air gap.** The small gap between the pole shoes and the armature, usually a few millimetres. It must be small, because air has a very high reluctance (Chapter 1: the gap needs most of the mmf), and a big gap would need a very big field current.

**5. Armature core.** A cylinder of **laminated silicon steel** with **slots** on its surface to hold the conductors. It gives the flux an easy (low-reluctance) path from pole to pole.

Why laminated? The armature core **rotates** in the field, so each part of it sees N, then S, then N again: its flux reverses at the frequency $f = PN/120$. That causes the two core losses of Chapter 1: **eddy-current loss**, cut by using thin insulated laminations (about 0.35 to 0.5 mm), and **hysteresis loss**, cut by using **silicon steel** (a thin hysteresis loop).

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

Lift one coil out of the armature and look at it. It has two straight **coil sides** lying in slots along the core, and two curved **end connections** (the **overhang**) that join the sides at the two ends of the core. At the front end the leads go to the commutator segments.

![One armature coil: the coil sides lie in the slots under the poles; the end connections stick out beyond the core](fig:em2-coil-sides)

Only the coil sides lie in the air gap, under the pole faces, in the flux. They cut flux and produce emf, $Blv$ each. The overhang sticks out beyond the core, where there is almost no flux, so it produces **no** emf. It only joins the sides, and it adds resistance (and so loss). That is why the "$l$" in $e = Blv$ is the **core length**, not the total length of wire in a turn.

```remember
Only the **coil sides in the slots** (the **active conductors**) take part in emf generation. The end connections (overhang) do not.
```

## Generator action and motor action happen together

Here is an idea that makes the rest of this chapter easy. In **every** running DC machine, both laws act at once:

- The armature **moves** in the field, so an emf is induced in its conductors ($e = Blv$).
- The armature conductors **carry current** in the field, so they feel a force ($F = BIl$).

What differs is which one is the cause and which one is the side effect.

![Generator: the force on the load current opposes the engine. Motor: the emf made by turning opposes the supply](fig:em2-both-actions)

**In a generator** we drive the shaft, so the emf is the cause. When a load is connected, current flows in the armature. These current-carrying conductors now feel a force, and by Lenz's law the force **opposes** the rotation. Check it with the first picture of this lesson: the conductor moving right got an emf into the page; a current into the page in that field is pushed **left**, against the motion. The engine must push against this force, and that push is exactly how mechanical energy turns into electrical energy. (Switch on more lamps: more current, more opposing force. You can hear a small generator slow down.)

**In a motor** we feed current, so the force is the cause, and the armature turns. But now the turning conductors cut flux, and an emf is induced in them. By Lenz's law this emf **opposes** the supply voltage. It is called the **back emf** (topic 5). The supply must push current against it, and that is how electrical energy goes into the machine.

Think of a horse pulling a cart. The horse can only do work because the cart pulls back on it. If nothing pulled back, no energy would be passed on. In the same way, the opposing force (in a generator) and the opposing emf (in a motor) are not a nuisance: **they are the energy conversion**. For every conductor, the electrical power $e \times I$ equals the mechanical power $F \times v$. Check: $e I = (Blv) I$ and $F v = (BIl) v$, the same product ✓.

```remember
- Generator: the armature current makes a force that **opposes rotation** (the prime mover must overcome it).
- Motor: the rotation makes an emf that **opposes the supply** (the back emf).
- Both are Lenz's law, and both are needed for energy conversion: $e\,I = F\,v$ for each conductor.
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
- Emf in an armature conductor is **alternating**; frequency $f = PN/120$. Emf of one coil $= 2Blv\sin\theta$.
- Generator: Fleming's **right**-hand rule. Motor: Fleming's **left**-hand rule.
```

```watchout
- The commutator is not a slip ring. Two full slip rings give **AC** out (as in an alternator); a split ring (commutator) gives **DC**.
- "The armature of a DC generator produces DC" is **false**: the armature produces AC; the commutator rectifies it.
- The air gap is kept **small** to keep the reluctance low (and so the field current small).
- In $e = Blv$, $v$ is the speed **across** the field. A conductor moving along the field lines (on the neutral axis) has zero emf.
```

**Typical GATE-style question:** *"The frequency of the emf induced in the armature conductors of a 4-pole DC generator running at 1500 rpm is…"* One cycle per pair of poles: $f = PN/120 = 4\times1500/120 =$ **50 Hz**. (The output at the brushes is DC; the question asks about the conductors inside.)
