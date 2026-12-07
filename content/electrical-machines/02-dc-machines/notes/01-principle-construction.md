## One machine, two jobs

A **DC machine** is a rotating machine that works with direct current. The same machine can do two jobs:

- As a **generator** (dynamo): we turn its shaft with an engine or turbine, and it gives out **electrical** energy (DC voltage).
- As a **motor**: we give it DC electrical energy, and it turns a mechanical load.

Nothing in the construction changes between the two. Only the direction of energy flow changes. So we learn the machine once and use it both ways.

## The basic law: a conductor cutting flux

Remember **Faraday's law** from Chapter 1: when a conductor moves across a magnetic field, an emf is induced in it.

```formula
$$e = B\,l\,v \ \text{volts}$$
$B$ = flux density (tesla, T), $l$ = length of conductor inside the field (m), $v$ = speed of the conductor across the field (m/s).
```

The direction is given by **Fleming's right-hand rule**: First finger = Field, thuMb = Motion, seCond finger = Current (induced emf).

```example EMF in one conductor
:::given
$B = 0.8$ T, active length $l = 0.25$ m, speed $v = 20$ m/s.
:::find
Induced emf.
:::step Multiply $B\times l$
$0.8\times0.25 = 0.2$
:::step Multiply by $v$
$0.2\times20 = 4$ V
:::answer
4 V in one conductor. A real armature joins many such conductors in series to get hundreds of volts.
```

Now look at what happens when a conductor goes round and round between a N pole and a S pole. Under the N pole it moves (say) up across the field; half a turn later, under the S pole, it moves the same way relative to its own path but the field is reversed. So **the emf in each armature conductor reverses every time it passes from one pole to the next**. The emf inside the armature is **alternating**.

How then do we get DC at the terminals? With the **commutator**.

## The commutator: a mechanical rectifier

```definition
The **commutator** is a cylinder made of copper **segments**, insulated from each other by thin mica, fixed on the shaft. Each armature coil end is joined to a segment. Carbon **brushes** press on the segments and are fixed in space.
```

As the armature turns, each brush always touches the coil side that is under the **same pole**. Just when a coil's emf reverses, the commutator also swaps which brush that coil is connected to. Two reversals cancel, so the brush voltage always has **one polarity**: DC.

So the commutator does the job of a rectifier, mechanically. In a motor it does the reverse job: it reverses the current in each conductor as it moves from one pole to the next, so the torque always acts in the same direction.

```remember
- Inside the armature, voltage and current are **AC**. At the brushes they are **DC**.
- Each conductor's current reverses as it passes from one pole to the next. With $P$ poles and speed $N$ rpm, the frequency of this reversal is $f = \dfrac{PN}{120}$.
```

## Main parts of a DC machine

```formula
| Part | Made of | Job |
|---|---|---|
| **Yoke** (outer frame) | cast iron or rolled steel | holds the poles; carries the flux from pole to pole; protects the machine |
| **Field poles** and **pole shoes** | laminated steel | carry the field winding; the shoe spreads the flux over the air gap |
| **Field winding** | copper coils on the poles | carries DC; makes the main flux $\phi$ |
| **Armature core** | **laminated** silicon steel, slotted | holds the armature conductors; laminations cut **eddy-current loss** |
| **Armature winding** | copper conductors in slots | the emf is induced here and the load current flows here |
| **Commutator** | hard-drawn copper segments + mica | AC ↔ DC conversion |
| **Brushes** | carbon or graphite | collect current from the moving commutator |
| **Interpoles, compensating winding** | small poles / pole-face winding | improve commutation (topic 3) |
```

```remember
- The armature core rotates in a magnetic field, so its flux keeps changing. That is why it must be **laminated** (against eddy currents) and of **silicon steel** (against hysteresis loss).
- The poles carry steady DC flux, so the yoke can be solid; pole shoes are still laminated because the passing slots ripple the flux at their surface.
```

## Which parts produce the emf?

Look at one armature coil. It has two **coil sides** lying in slots, under the poles. They cut the flux and produce emf. The parts that join them at the two ends (the **end connections** or **overhang**) stay outside the core, where there is no flux, so they produce no emf.

```remember
Only the **coil sides in the slots** (the active conductors) produce emf. The overhang only joins them and adds resistance.
```

## Generator action and motor action happen together

Whenever current flows in a conductor that sits in a magnetic field, there is a **force** on it: $F = BIl$ (Fleming's **left-hand** rule gives the direction). And whenever a conductor moves in a field, an **emf** is induced.

So in **every** running DC machine both happen at the same time:
- In a **generator**, the load current in the armature produces a force that **opposes** the rotation (the engine must overcome it; this is how mechanical energy becomes electrical).
- In a **motor**, the rotating armature produces an emf that **opposes** the supply voltage (the **back emf**, topic 5).

```example Force on a conductor
:::given
$B = 0.8$ T, $l = 0.25$ m, current 50 A.
:::find
Force on the conductor.
:::step $F = BIl$: first $B\times I$
$0.8\times50 = 40$
:::step Times $l$
$40\times0.25 = 10$ N
:::answer
10 N on each conductor. With hundreds of conductors at some radius, this adds up to the motor's torque.
```

## Quick revision

```remember
- Same machine works as generator or motor; only the energy flow changes.
- $e = Blv$ (right-hand rule); $F = BIl$ (left-hand rule).
- Armature conductors carry AC; the commutator + brushes turn it into DC.
- Armature core is laminated silicon steel (eddy and hysteresis losses).
- Only coil sides in the slots produce emf.
```

```watchout
- The commutator is a **rectifier** in a generator and an **inverter** (current reverser) in a motor. It is not a "slip ring": slip rings (two full rings) give AC out, as in an alternator.
- Right-hand rule for generators, left-hand rule for motors.
```
