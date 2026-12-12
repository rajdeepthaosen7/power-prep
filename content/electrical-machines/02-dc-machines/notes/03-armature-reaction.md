## Two magnetic fields in one machine

At **no load**, only the field winding makes flux. This **main flux** goes straight across from each N pole to the next S pole, spread evenly under the pole faces (figure, panel a).

Midway between two poles there is a line where a conductor cuts **no** flux. This is the **magnetic neutral axis (MNA)**. At no load it lies exactly on the **geometrical neutral axis (GNA)**, the line drawn midway between the poles. The brushes are placed on this axis, so that they short-circuit only those coils whose emf is zero at that moment (we will see why this matters under commutation).

```definition
- **GNA (geometrical neutral axis):** the line drawn exactly midway between two adjacent poles. It is fixed by the geometry.
- **MNA (magnetic neutral axis):** the line along which the armature conductors cut no flux (zero emf). It is always at right angles to the actual (resultant) flux.
- At no load, MNA = GNA.
```

Now put a load on the machine. Current flows in the armature conductors. But a group of current-carrying conductors is itself an electromagnet. So the armature now makes **its own flux**, the **armature flux**.

![Main field, armature field, and the twisted field on load](fig:em2-armature-reaction)

Look at panel (b). With the brushes on the GNA, all the conductors on one side of the brush axis carry current one way (⊗), and all those on the other side carry it the other way (⊙). Together they behave like a coil whose axis lies along the **brush axis**. So the armature flux points **at 90° (electrical) to the main field**. It is called a **cross field**.

```definition
**Armature reaction:** the effect of the armature flux on the main (field) flux. It exists only when armature current flows, so it grows with load.
```

## What the armature flux does to the main field

Add the two fluxes under one pole (panel c). On one half of each pole face the armature flux points the **same** way as the main flux, so the flux there gets **stronger**. On the other half it points the **opposite** way, so the flux there gets **weaker**. Two things follow.

**Effect 1: the field is distorted (cross-magnetising effect).** The flux is crowded towards one tip of each pole and thinned at the other. The resultant field is twisted, so the MNA (which is always at right angles to the resultant field) **turns** with it:

- in a **generator**, the MNA moves **forward**, in the direction of rotation;
- in a **motor**, the MNA moves **backward**, against the direction of rotation.

**Effect 2: the total flux falls a little (demagnetising effect).** On the crowded half the iron goes into **saturation** (Chapter 1, B-H curve), so it cannot gain as much flux as the other half loses. Gain < loss, so the **total flux per pole falls** a little.

```remember
- Armature reaction **distorts** the field and **weakens** it.
- MNA moves **forward in a generator**, **backward in a motor**.
- Weaker flux → a generator's voltage falls a little on load; a motor's speed rises a little on load ($N \propto 1/\phi$, topic 5).
- With brushes exactly on the GNA, armature reaction is purely **cross-magnetising** (plus the small demagnetising effect from saturation).
```

## Shifting the brushes, and the AT formulas

Since the MNA has moved, an old fix was to **shift the brushes** forward (generator) to the new MNA, so they again short only coils with zero emf. But once the brushes are moved by an angle $\theta$, the armature mmf is no longer exactly at 90° to the field. It now has two parts:

- a part **directly opposite** the main field: this is the **demagnetising** part;
- a part still at 90°: this is the **cross-magnetising** part.

The conductors lying within an angle $2\theta$ round the brush axis make the demagnetising part; all the rest make the cross part. Counting the conductors gives:

```formula
$$\text{Demagnetising AT per pole} = Z\,I_c\,\frac{\theta_m}{360}$$
$$\text{Cross-magnetising AT per pole} = Z\,I_c\left(\frac{1}{2P} - \frac{\theta_m}{360}\right)$$
$Z$ = total conductors, $I_c$ = current in **one conductor** $= I_a/A$, $P$ = poles, $\theta_m$ = brush shift in **mechanical** degrees.
```

(For a generator, $I_a = I_L + I_{sh}$.)

```example Worked example 1: demagnetising AT (APDCL 2023 question)
A $\given{4}$-pole, **wave**-wound armature has $\given{880}$ conductors and delivers $\given{120\ \text{A}}$. The brushes are shifted $\given{3°}$ (mechanical) from the geometrical axis. Find the demagnetising ampere-turns per pole.
:::given $P = 4$, wave, $Z = 880$, $I_a = 120$ A, $\theta_m = 3°$
:::find demagnetising AT per pole
:::step Paths for wave winding.
$A = 2$
:::step Current in one conductor. $\fx{I_c = I_a/A}$
$120 \div 2 = 60$ A
:::step The angle fraction.
$3 \div 360 = 1/120$
:::step Multiply $Z$ by $I_c$.
$880 \times 60 = 52{,}800$
:::step Multiply by the fraction. $\fx{AT_d = Z I_c \theta_m/360}$
$52{,}800 \div 120 = 440$
:::answer $\ans{440\ \text{AT per pole}}$. (Using 120 A instead of the conductor current 60 A gives the wrong option, 880.)
```

```example Worked example 2: cross-magnetising AT
Same machine as Worked example 1. Find the cross-magnetising ampere-turns per pole.
:::given $Z I_c = 52{,}800$, $P = 4$, $\theta_m = 3°$
:::find cross-magnetising AT per pole
:::step First fraction. $\fx{1/(2P)}$
$1 \div 8 = 0.125$
:::step Second fraction.
$3 \div 360 = 0.00833$
:::step Bracket.
$0.125 - 0.00833 = 0.1167$
:::step Multiply by $Z I_c$.
$52{,}800 \times 0.1167 = 6160$
:::answer $\ans{6160\ \text{AT per pole}}$. Sense check: total armature AT per pole is $Z I_c/(2P) = 52{,}800/8 = 6600$, and $6160 + 440 = 6600$ ✓.
```

## Commutation: why brushes spark

Each coil, as it passes under a brush, is **short-circuited** by the brush for a moment (the brush touches two segments at once). During this short time the current in that coil must **reverse**: from $+I_c$ (when the coil was in one path) to $-I_c$ (when it joins the other path).

```definition
**Commutation:** the reversal of current in an armature coil while it is short-circuited by a brush. The time it takes is the **commutation period** $T_c$, typically a millisecond or less.
```

Ideal commutation is a smooth, straight-line change from $+I_c$ to $-I_c$ in time $T_c$. But the coil has **self-inductance** $L$, and inductance hates a change of current (Chapter 1). A changing current induces in the coil an emf that **opposes** the change:

```formula
$$\text{Reactance voltage} = L\,\frac{2I_c}{T_c}$$
The current must change by $2I_c$ (from $+I_c$ to $-I_c$) in time $T_c$.
```

Because of this **reactance voltage**, the current is late in reversing. When the segment leaves the brush, the current has not finished reversing, and the leftover current jumps across the gap as a **spark**. Sparking burns and pits the commutator and the brushes.

There is a second cause. Armature reaction has moved the MNA, so the coil being commutated (on the GNA) is no longer in a zero-flux region. It cuts some flux and gets an emf that also disturbs the reversal.

There are two cures:

1. **Resistance commutation.** Use **carbon brushes**. Their high contact resistance forces the current to divide properly between the two segments under the brush, helping it to reverse in time.
2. **EMF (voltage) commutation.** Induce, in the coil being commutated, a small emf that **cancels** the reactance voltage. The old way was to shift the brushes a little beyond the MNA. The modern way is **interpoles**.

## Interpoles (commutating poles)

```definition
**Interpoles:** small, narrow poles fixed to the yoke **midway between** the main poles (on the GNA). Their winding is in **series with the armature**.
```

How they help:

- They act only on the coils under commutation (in the neutral zone), not on the main field.
- Their flux **cancels the armature reaction in the commutating zone** and, in addition, induces in the commutating coil an emf that cancels the reactance voltage. Result: **sparkless commutation**.
- Because they carry the armature current, their strength rises with load **automatically**, exactly as the reactance voltage and armature reaction rise. No adjustment is needed when the load changes.

```remember
**Interpole polarity:**
- **Generator:** same polarity as the **next main pole ahead** (in the direction of rotation).
- **Motor:** same polarity as the **main pole just behind** (the one that has just passed).
```

## Compensating winding

Interpoles fix the neutral zone only. Under the pole faces the field is still distorted. In a large machine with heavy or suddenly changing load, the crowded pole tip has a very high flux density, and the voltage between adjacent commutator segments under it becomes high. An arc can strike from segment to segment and race right round the commutator, from brush to brush. This is **flashover**, and it can wreck the machine.

```definition
**Compensating winding:** a winding placed in slots cut in the **faces of the main poles**, connected in **series with the armature**, with its current flowing **opposite** to the armature conductors facing it. It cancels the armature reaction **under the pole faces**, so the field is no longer distorted.
```

It is costly, so it is used only in **large** machines and in machines with heavy, fluctuating loads (rolling mills, big drives).

```formula
| | Interpoles | Compensating winding |
|---|---|---|
| Where | between the main poles, on the yoke | in slots in the main pole faces |
| Connected | in series with armature | in series with armature |
| Cancels armature reaction | in the commutating zone only | under the pole faces |
| Main purpose | **sparkless commutation** | prevent **flashover**; keep the field undistorted |
| Used in | almost all modern DC machines | large / heavy-duty machines only |
```

## When a motor becomes a generator

Interpoles, compensating winding and any **series field** all carry the **armature current**. Suppose a machine changes from motor to generator, running in the same direction with the same terminal polarity. Then the armature current **reverses** (it now flows out instead of in). So all three reverse by themselves:

- the interpole polarity becomes correct for generator action **without** any rewiring;
- a **differentially** compounded motor becomes a **cumulatively** compounded generator, and the other way round, because only the series field has reversed while the shunt field has not.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Armature reaction: **cross-magnetising** (distorts, shifts MNA) + **demagnetising** (reduces flux).
- MNA shifts **forward** in a generator, **backward** in a motor.
- Demagnetising AT/pole $= ZI_c\theta_m/360$; cross AT/pole $= ZI_c(1/2P - \theta_m/360)$; use $I_c = I_a/A$.
- Sparking at the brushes is due to the **reactance voltage** during commutation.
- **Interpoles** → sparkless commutation; in series with the armature; placed between the main poles.
- **Compensating winding** → prevents **flashover**; in the pole faces; in series with the armature.
- Carbon brushes help commutation by their **high contact resistance** (resistance commutation).
- A differential compound motor driven as a generator (same direction, same polarity) becomes a **cumulative** compound generator, and its interpoles stay correct.
```

```watchout
- Use the conductor current $I_c$, not $I_a$, in the AT formulas.
- $\theta_m$ is in **mechanical** degrees in these formulas.
- Sparking at brushes → interpoles. Flashover round the commutator → compensating winding.
- Interpole windings are in **series** with the armature, not in parallel.
```
