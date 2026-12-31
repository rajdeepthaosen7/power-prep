## Two magnetic fields in one machine

At **no load**, only the field winding makes flux. This **main flux** goes straight across from each N pole to the next S pole, spread evenly under the pole faces (figure below, panel a).

Midway between two poles there is a line where a conductor cuts **no** flux. This is the **magnetic neutral axis (MNA)**. At no load it lies exactly on the **geometrical neutral axis (GNA)**, the line drawn midway between the poles. The brushes are placed on this axis, so that they short-circuit only those coils whose emf is zero at that moment (we will see why this matters under commutation).

```definition
- **GNA (geometrical neutral axis):** the line drawn exactly midway between two adjacent poles. It is fixed by the geometry and never moves.
- **MNA (magnetic neutral axis):** the line along which the armature conductors cut no flux (zero emf). It is always at right angles to the actual (resultant) flux, so it moves when the flux is twisted.
- At no load, MNA = GNA.
```

Now put a load on the machine. Current flows in the armature conductors. But a group of current-carrying conductors is itself an electromagnet. Think of a coil of wire with current in it: it becomes a magnet even with no iron core. So the armature now makes **its own flux**, the **armature flux**.

![Main field, armature field, and the twisted field on load](fig:em2-armature-reaction)

Look at panel (b). With the brushes on the GNA, all the conductors on one side of the brush axis carry current into the page, and all those on the other side carry it out of the page. Together they behave like one big coil whose axis lies along the **brush axis**. So the armature flux points **at 90° (electrical) to the main field**. It is called a **cross field**, because it crosses the main field at right angles.

```definition
**Armature reaction:** the effect of the armature flux on the main (field) flux. It exists only when armature current flows, so it grows with load. At no load there is none.
```

## What the armature flux does to the main field

Add the two fluxes under one pole (panel c). On one half of each pole face the armature flux points the **same** way as the main flux, so the flux there gets **stronger**. On the other half it points the **opposite** way, so the flux there gets **weaker**. Two things follow.

![Flux density round the air gap: the cross field lifts one pole tip and lowers the other, and saturation trims the gain](fig:em2-gap-flux)

**Effect 1: the field is distorted (cross-magnetising effect).** The flux is crowded towards one tip of each pole and thinned at the other. In the picture, the flat-topped wave of the main field has been tilted. The point where the resultant flux crosses zero has moved: the MNA (which is always where the resultant flux is zero) **turns** with it.

- In a **generator**, the MNA moves **forward**, in the direction of rotation.
- In a **motor**, the MNA moves **backward**, against the direction of rotation.

Why opposite? For the same direction of rotation and the same field, a motor's armature current flows the **opposite** way to a generator's (a generator pushes current out against the load; a motor has current pushed in by the supply). Reverse the armature current and you reverse the cross field, so the twist goes the other way.

**Effect 2: the total flux falls a little (demagnetising effect).** If the iron were perfectly linear, the gain under one tip would exactly equal the loss under the other, and the total flux would not change. But the crowded tip is pushed up the B-H curve into **saturation** (Chapter 1): extra mmf there gives less and less extra flux. The thinned tip is in the straight part of the curve and loses flux in full. Gain < loss, so the **total flux per pole falls** a little. The shaded region in the picture is that lost flux.

```remember
- Armature reaction **distorts** the field and **weakens** it.
- MNA moves **forward in a generator**, **backward in a motor**.
- Weaker flux → a generator's voltage falls a little on load; a motor's speed rises a little on load ($N$ goes as $1/\phi$, topic 5).
- With brushes exactly on the GNA, armature reaction is purely **cross-magnetising** (plus the small demagnetising effect from saturation).
```

## Shifting the brushes, and the AT formulas

Since the MNA has moved, an old fix was to **shift the brushes** forward (generator) to the new MNA, so they again short only coils with zero emf. But the armature's own magnet axis is the brush axis. Move the brushes by an angle $\theta$ and the armature mmf turns by $\theta$ too. It is no longer exactly at 90° to the main field, so it now has two parts:

- a part **directly opposite** the main field: this is the **demagnetising** part;
- a part still at 90°: this is the **cross-magnetising** part.

![Brushes shifted by θ: the conductors in the red belts (2θ wide) oppose the main field; the rest still cross it](fig:em2-brush-shift)

### Deriving the ampere-turn formulas

First some symbols:

```definition
- $Z$ = total armature conductors (e.g. 600).
- $I_c$ = current in **one conductor**, in amperes: $I_c = I_a/A$ (e.g. 100 A shared by 2 paths gives 50 A).
- $P$ = number of poles.
- $\theta_m$ = brush shift in **mechanical** degrees, the angle you would measure with a protractor on the shaft (e.g. 6°). Electrical degrees are $P/2$ times larger: $\theta_e = (P/2)\,\theta_m$.
- **AT** = ampere-turns, the mmf. One turn is 2 conductors, so a group of conductors gives AT = (number of conductors × $I_c$) ÷ 2.
```

**Step 1. Total armature AT per pole.** All $Z$ conductors carry $I_c$. That is $Z I_c$ ampere-conductors, or $Z I_c/2$ ampere-turns, for the whole armature. The armature has $P$ poles' worth of mmf, so per pole:

$$AT_{total} = \frac{Z I_c}{2P}$$

**Step 2. The conductors that oppose the main field.** Look at the picture. Round each brush there is a belt of conductors, $\theta_m$ on each side of it, so $2\theta_m$ wide. The current in these belts, taken in pairs across the armature, makes an mmf along the pole axis, pushing against the main field. There are $P$ brushes, so the belts cover $P \times 2\theta_m$ degrees out of 360°.

Conductors in the belts $= Z \times \dfrac{2P\theta_m}{360}$.

**Step 3. Turn them into AT per pole.** Multiply by $I_c$, halve (2 conductors per turn), and share among $P$ poles:

$$AT_d = Z\frac{2P\theta_m}{360}\times I_c \times \frac{1}{2}\times\frac{1}{P} = \frac{Z I_c\,\theta_m}{360}$$

The $2$ and the $P$ cancel neatly.

**Step 4. The rest is cross-magnetising.** Whatever is not demagnetising still crosses the field:

$$AT_c = AT_{total} - AT_d = Z I_c\left(\frac{1}{2P} - \frac{\theta_m}{360}\right)$$

```formula
$$\text{Demagnetising AT per pole} = \fx{Z\,I_c\,\frac{\theta_m}{360}}$$
$$\text{Cross-magnetising AT per pole} = \fx{Z\,I_c\left(\frac{1}{2P} - \frac{\theta_m}{360}\right)}$$
$$\text{Total armature AT per pole} = \frac{Z\,I_c}{2P}$$
$Z$ = total conductors, $I_c$ = current in **one conductor** $= I_a/A$, $P$ = poles, $\theta_m$ = brush shift in **mechanical** degrees.
```

(For a generator, $I_a = I_L + I_{sh}$: the armature carries the load current plus the shunt field current. For a motor, $I_a = I_L - I_{sh}$.)

```example Worked example 1: demagnetising AT
A $\given{6}$-pole, **wave**-wound armature has $\given{600}$ conductors and carries $\given{100\ \text{A}}$. The brushes are shifted $\given{6°}$ (mechanical) from the geometrical axis. Find the demagnetising ampere-turns per pole.
:::given $P = 6$, wave, $Z = 600$, $I_a = 100$ A, $\theta_m = 6°$
:::find demagnetising AT per pole
:::idea When the brushes are shifted, the conductors between the two brush lines push straight against the poles. Count them: twice the angle.
:::step Paths for wave winding.
$A = 2$
:::step Current in one conductor. $\fx{I_c = I_a/A}$
$100 \div 2 = 50$ A
:::step Multiply $Z$ by $I_c$.
$600 \times 50 = 30{,}000$
:::step The angle fraction.
$6 \div 360 = 1/60$
:::step Multiply by the fraction. $\fx{AT_d = Z I_c \theta_m/360}$
$30{,}000 \div 60 = 500$
:::answer $\ans{500\ \text{AT per pole}}$. (Using 100 A instead of the conductor current 50 A would give 1000, twice too big.)
:::more **People pushing a cart:** most push sideways, a few push straight back: these few are counted here.

**Where does the formula come from?** Bars within 2θ on each pole (θ on both sides), there are P such zones: bars Z · 2θ/360 per pole; two bars = one turn: Z · θ/360 turns ✓.

**Wrong turns**
- Electrical instead of mechanical degrees: if 18° electrical is given, first divide by P/2.
- I_a: 1000.
- 2θ used **and** not halved for turns.

**How is it paid?** The field winding gets extra ampere-turns: 500 per pole; with 1000 turns: 0.5 A more field current.

**If the shift is given in segments:** 4 segments of 240: 4/240 = 6° ✓: a frequent form.

**Which way is the shift?** Generator: forward in direction of rotation; motor: backward: this makes the part **de**magnetising in both. A wrong shift would magnetise, but the sparks would be terrible.
:::remember **AT_d = Z·I_c·θ/360, with the conductor current.**
```

```example Worked example 2: cross-magnetising AT, and the shift in electrical degrees
Same machine as Worked example 1. Find the cross-magnetising ampere-turns per pole, and the brush shift in electrical degrees.
:::given $Z I_c = 30{,}000$, $P = 6$, $\theta_m = 6°$
:::find cross AT per pole, and $\find{\theta_e}$
:::idea All other conductors push sideways. So total minus the demagnetising part.
:::step Total armature AT per pole. $\fx{Z I_c/(2P)}$
$30{,}000 \div 12 = 2500$
:::step Subtract the demagnetising part.
$2500 - 500 = 2000$
:::step Electrical angle. $\fx{\theta_e = (P/2)\,\theta_m}$
$3 \times 6 = 18°$
:::answer Cross AT $\ans{= 2000\ \text{per pole}}$; shift $\ans{18°}$ electrical. Check with the bracket form: $30{,}000 \times (1/12 - 1/60) = 30{,}000 \times 0.0667 = 2000$ ✓.
:::more **The rest of the crowd pushes sideways:** the field is pushed to one pole tip.

**Wrong turns**
- 18° in the formula with 360 mechanical.
- Demagnetising + cross = something else than the total: always 2500.
- $\dfrac{ZI_c}{P}$ = 5000: conductors, not turns.

**What does the cross part do?** No loss at first sight: one tip stronger, one weaker. But iron saturates: the strong tip gains less than the weak loses: so the total flux falls by 1 to 5%. That is why even with brushes on the axis there is a small "demagnetising by saturation".

**And it moves the neutral line:** by $\tan^{-1}\dfrac{AT_c}{AT_f}$: with field 6000 AT: 18.4° electrical: just our shift ✓: a plausible example.

**Which tip gets stronger?** Generator: the trailing tip; motor: the leading tip.

**Remedies:** interpoles, compensating winding, larger gap under the tips, special pole shoes.
:::remember **Electrical angle = pole pairs × mechanical.**
```

## Commutation: why brushes spark

Each coil, as it passes under a brush, is **short-circuited** by the brush for a moment (the brush touches two segments at once). During this short time the current in that coil must **reverse**: from $+I_c$ (when the coil was in one path) to $-I_c$ (when it joins the other path).

![Top: the brush shorts coil C while the segments slide past. Bottom: how the current in coil C changes during the time Tc](fig:em2-commutation)

```definition
**Commutation:** the reversal of current in an armature coil while it is short-circuited by a brush. The time it takes is the **commutation period** $T_c$ (seconds), typically a millisecond or less.

$T_c$ = brush width ÷ peripheral speed of the commutator (the time a segment takes to slide under the brush).
```

Ideal commutation is a smooth, straight-line change from $+I_c$ to $-I_c$ in time $T_c$ (the straight line in the graph). But the coil has **self-inductance** $L$, and inductance resists a change of current (Chapter 1), like a heavy flywheel resists a change of speed. A changing current induces in the coil an emf that **opposes** the change:

```formula
$$\text{Reactance voltage} = L\,\frac{2I_c}{T_c}$$
$L$ = self-inductance of the coil (henry), $I_c$ = conductor current (A), $T_c$ = commutation period (s). The current must change by $2I_c$ (from $+I_c$ to $-I_c$) in time $T_c$.
```

Because of this **reactance voltage**, the current is late in reversing (the "late" curve). When the segment leaves the brush, the current has not finished reversing, and the leftover current jumps across the gap as a **spark**. Sparking burns and pits the commutator and the brushes.

```example Worked example 3: reactance voltage
A commutator of diameter $\given{0.3\ \text{m}}$ runs at $\given{1000\ \text{rpm}}$. The brush is $\given{15.7\ \text{mm}}$ wide. Each conductor carries $\given{50\ \text{A}}$, and the coil inductance is $\given{0.1\ \text{mH}}$. Find the commutation period and the reactance voltage (assume straight-line commutation).
:::given $D = 0.3$ m, $N = 1000$ rpm, brush width $= 0.0157$ m, $I_c = 50$ A, $L = 0.1 \times 10^{-3}$ H
:::find $\find{T_c}$ and the reactance voltage
:::idea While the brush covers a coil its current must turn round completely, from +50 to −50, in a millisecond. The coil's inductance fights this.
:::step Commutator circumference. $\fx{\pi D}$
$3.1416 \times 0.3 = 0.9425$ m
:::step Peripheral speed. $\fx{v = \pi D N/60}$
$0.9425 \times 1000 = 942.5$
$942.5 \div 60 = 15.71$ m/s
:::step Commutation period. $\fx{T_c = \text{brush width}/v}$
$0.0157 \div 15.71 = 0.001$ s $= 1$ ms
:::step Change of current.
$2 \times 50 = 100$ A
:::step Reactance voltage. $\fx{L \times 2I_c/T_c}$
$100 \div 0.001 = 100{,}000$ A/s
$0.0001 \times 100{,}000 = 10$ V
:::answer $T_c = \ans{1\ \text{ms}}$, reactance voltage $\ans{= 10\ \text{V}}$. That sounds small, but it acts in a coil that is short-circuited through a brush contact of a few milliohms, so it can drive a large unwanted current and a spark.
:::more **A train must stop and drive off backward at full speed within one millisecond:** the coil resists.

**Wrong turns**
- Change of 50 A only: from +50 to −50 are 100.
- I_a instead of I_c.
- Brush width in mm.
- Mica thickness, if given: subtract it.

**What does 10 V do?** More than the few volts that a carbon brush contact can help with (about 1 V per side): so sparks at the leaving edge.

**Three helps:** carbon brushes (high contact resistance), interpoles (give a counter-emf in just this coil: in series with the armature, so that it grows with the load), fewer turns per coil.

**Polarity of interpoles:** generator: like the **next** main pole ahead; motor: like the pole behind. Asked nearly every year somewhere.

**With sinusoidal commutation** the factor is 1.11 larger: 11.1 V.

**If speed doubles:** T_c half: 20 V: fast machines spark more.
:::remember **Reactance voltage = L · 2I_c/T_c: the cause of sparking.**
```

There is a second cause. Armature reaction has moved the MNA, so the coil being commutated (on the GNA) is no longer in a zero-flux region. It cuts some flux and gets an emf that also disturbs the reversal.

There are two cures:

1. **Resistance commutation.** Use **carbon brushes**. Their high contact resistance forces the current to divide properly between the two segments under the brush. As a segment slides away, its contact area shrinks, its resistance rises, and current is pushed to the other segment. This helps the current reverse in time.
2. **EMF (voltage) commutation.** Induce, in the coil being commutated, a small emf that **cancels** the reactance voltage. The old way was to shift the brushes a little beyond the MNA, so the coil sits under the edge of the next pole. The modern way is **interpoles**.

Too much help is also bad: if the cancelling emf is too strong, the current reverses **too early** (over-commutation, the dashed curve), and sparks appear at the other edge of the brush.

## Interpoles (commutating poles)

```definition
**Interpoles:** small, narrow poles fixed to the yoke **midway between** the main poles (on the GNA). Their winding is in **series with the armature**.
```

![Interpoles (n, s) on the GNA and the compensating winding in the pole faces, generator running clockwise](fig:em2-interpoles)

How they help:

- They act only on the coils under commutation (in the neutral zone), not on the main field, because they are narrow and sit in the gap between the main poles.
- Their flux **cancels the armature reaction in the commutating zone** and, in addition, induces in the commutating coil an emf that cancels the reactance voltage. Result: **sparkless commutation**. So an interpole's mmf is a little **more** than the armature AT per pole: part cancels the cross field, the rest makes the helping flux.
- Because they carry the armature current, their strength rises with load **automatically**, exactly as the reactance voltage and armature reaction rise (both are proportional to $I_a$). No adjustment is needed when the load changes. This is why interpoles are put in **series**, never in parallel.

**Why that polarity?** The coil under the brush is about to leave one path and join the next one. Its current must be pushed towards the value it will have in the **next** path. In a generator, the current in a conductor follows its emf, and the next path lies under the **next main pole ahead**. So give the coil a little flux of that pole's polarity, a bit early: the interpole has the **same polarity as the main pole ahead**. Going round in the direction of rotation, the order is N, s, S, n.

In a motor, the armature current flows **against** the emf (it is pushed in by the supply). So the helping emf must be the other way: the interpole has the polarity of the **main pole just behind** it.

```remember
**Interpole polarity:**
- **Generator:** same polarity as the **next main pole ahead** (in the direction of rotation). Order in the direction of rotation: N s S n.
- **Motor:** same polarity as the **main pole just behind** (the one that has just passed).
```

## Compensating winding

Interpoles fix the neutral zone only. Under the pole faces the field is still distorted. In a large machine with heavy or suddenly changing load, the crowded pole tip has a very high flux density, and the voltage between adjacent commutator segments under it becomes high. An arc can strike from segment to segment and race right round the commutator, from brush to brush. This is **flashover**, and it can wreck the machine.

```definition
**Compensating winding:** a winding placed in slots cut in the **faces of the main poles**, connected in **series with the armature**, with its current flowing **opposite** to the armature conductors facing it. It cancels the armature reaction **under the pole faces**, so the field is no longer distorted.
```

How much mmf does it need? It only has to cancel the armature conductors that lie **under the pole face**, not those in the gap between poles (the interpoles look after those). The fraction of the armature under the poles is the ratio pole arc ÷ pole pitch (usually about 0.6 to 0.7). So:

```formula
$$\text{Compensating AT per pole} = \frac{Z\,I_c}{2P}\times\frac{\text{pole arc}}{\text{pole pitch}}$$
```

```example Worked example 4: compensating winding
The machine of Worked example 1 (brushes now back on the GNA) has pole arcs covering $\given{70\%}$ of the pole pitch. Find the ampere-turns per pole the compensating winding must give.
:::given $Z I_c = 30{,}000$, $P = 6$, pole arc / pole pitch $= 0.7$
:::find compensating AT per pole
:::idea A winding in the pole faces carries the armature current backward and wipes out its field under the poles.
:::step Total armature AT per pole. $\fx{Z I_c/(2P)}$
$30{,}000 \div 12 = 2500$
:::step Keep only the part under the pole face.
$2500 \times 0.7 = 1750$
:::answer $\ans{1750\ \text{AT per pole}}$. The remaining 750 AT act in the gap between poles, where the interpoles deal with them.
:::more **A mirror winding:** opposite to each current in the armature stands an equal current in the pole face: the two fields cancel.

**Wrong turns**
- 2500: also in the gaps.
- 1750 **turns**: AT! Turns = 1750/I_a = 17.5 at 100 A: bars per pole: 35.
- Connected in parallel: no: in series with the armature, so that it always fits.

**Why is it built, if it is dear?** In rolling mills and big cranes the load jumps: the changing cross flux makes high voltages between neighbouring segments: a flash all round the commutator. The compensating winding stops this; interpoles alone cannot, as they work only in the gap between the poles.

**Interpoles need** more than 750: also the AT for their own air gap: for 0.3 T in 5 mm about 1200 AT more.

**Typical exam list:** compensating winding: under the poles; interpoles: between; both in series with I_a.
:::remember **AT_c = total AT per pole × pole arc/pitch.**
```

The compensating winding is costly, so it is used only in **large** machines and in machines with heavy, fluctuating loads (rolling mills, big drives).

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

- the interpole polarity becomes correct for generator action **without** any rewiring (motor needs "pole behind", generator needs "pole ahead": reversing the interpole current does exactly that);
- a **differentially** compounded motor becomes a **cumulatively** compounded generator, and the other way round, because only the series field has reversed while the shunt field has not.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Armature reaction: **cross-magnetising** (distorts, shifts MNA) + **demagnetising** (reduces flux, through saturation or brush shift).
- MNA shifts **forward** in a generator, **backward** in a motor.
- Demagnetising AT/pole $= ZI_c\theta_m/360$; cross AT/pole $= ZI_c(1/2P - \theta_m/360)$; total $= ZI_c/2P$; use $I_c = I_a/A$.
- Sparking at the brushes is due to the **reactance voltage** $L \cdot 2I_c/T_c$ during commutation.
- **Interpoles** → sparkless commutation; in series with the armature; placed between the main poles.
- **Compensating winding** → prevents **flashover**; in the pole faces; in series with the armature; AT $= (ZI_c/2P)\times$ (pole arc/pole pitch).
- Carbon brushes help commutation by their **high contact resistance** (resistance commutation).
- A differential compound motor driven as a generator (same direction, same polarity) becomes a **cumulative** compound generator, and its interpoles stay correct.
```

```watchout
- Use the conductor current $I_c$, not $I_a$, in the AT formulas.
- $\theta_m$ is in **mechanical** degrees in these formulas. If the question gives electrical degrees, divide by $P/2$ first.
- Sparking at brushes → interpoles. Flashover round the commutator → compensating winding.
- Interpole windings are in **series** with the armature, not in parallel.
- Generator interpole = pole **ahead**; motor interpole = pole **behind**. Do not swap them.
```

**Typical GATE-style question:** *"An 8-pole lap-wound armature has 960 conductors and carries 400 A. If the brushes are shifted 5° (mechanical) from the GNA, the demagnetising ampere-turns per pole are…"* $I_c = 400/8 = 50$ A, so $AT_d = 960 \times 50 \times 5/360 =$ **667 AT**.
