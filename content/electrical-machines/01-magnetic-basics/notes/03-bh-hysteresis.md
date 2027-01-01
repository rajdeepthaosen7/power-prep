## Iron is not a straight line

In the last two topics we took $\mu_r$ as a fixed number, as if $B$ grew in step with $H$ for ever. That is true for air, but **not for iron**. If we keep increasing the current in a coil on an iron ring and measure $B$, the graph of $B$ against $H$ bends over. This graph is the **B-H curve** (also called the **magnetisation curve**).

To understand why it bends, and why iron "remembers" its past, we must look inside the iron.

## Why iron is magnetic: domains

Every electron spins, and a spinning charge is a tiny current loop, so each electron is a tiny magnet. In most materials these tiny magnets pair off and cancel. In iron, cobalt and nickel they do not all cancel, and, more importantly, neighbouring atoms push their little magnets to point the **same way**. So inside iron there are regions, each containing billions of atoms, in which all the tiny magnets point one way.

```definition
A **domain** is a small region inside a ferromagnetic material (iron, cobalt, nickel and their alloys) in which all the atomic magnets point the same way. Each domain is already **fully magnetised**.

**Size:** typically from a few micrometres to a fraction of a millimetre.

The boundary between two domains is called a **domain wall**.
```

Why, then, is an ordinary iron nail not a magnet? Because the domains point **every which way**. Their effects cancel, so the nail as a whole shows no magnetism. Magnetising the iron does not create magnetism; it only **lines up** the magnetism that is already there. Think of a crowd of people each holding a torch. When they face in all directions, the square is evenly lit and no direction stands out. When they all turn to face north, a strong beam points north. Nobody had to bring new torches.

![Domains: random at H = 0, turning as H grows, all lined up at saturation](fig:em1-domains)

When we apply a magnetising force $H$ and increase it slowly:

1. **At first** (small H), the domains that point roughly along H grow at the expense of the others: their walls move sideways a little. B rises **slowly**.
2. **Then** (medium H), the walls sweep right across, and whole domains swing round to line up with H. B rises **steeply**. This is the useful, nearly straight part of the curve.
3. **Finally** (large H), almost all domains already point along H. There is nothing left to line up, so B rises only **very slowly** however much more H we apply. The iron is **saturated**. Any further rise in B is only the $\mu_0 H$ that empty space itself would give.

## The B-H curve

Put these three stages on a graph and you get the shape every exam asks about.

![The B-H curve of iron, with air for comparison](fig:em1-bh)

```remember
Shape of the B-H curve of iron, starting from unmagnetised iron:

1. **Initial part (foot):** small slope; B rises slowly.
2. **Straight (linear) part:** steep and nearly straight; $\mu_r$ is large and roughly constant here.
3. **Knee:** the curve bends. Machines are designed to work near the knee (about 1.0 to 1.5 T for silicon steel): beyond it, extra flux costs a great deal of extra current.
4. **Saturation:** the curve becomes almost flat. Extra H gives very little extra B.

For **air** (and every non-magnetic material) the B-H graph is a **straight line** through the origin, with slope $\mu_0$. It never saturates.
```

```definition
**Saturation** is the state of a magnetic material in which nearly all its domains are already lined up, so a further increase in magnetising force gives almost no increase in flux density.

**Typical values:** silicon steel saturates at about 1.6 to 2 T. Pushing it from 1.5 T to 1.8 T can need several times the magnetising current.
```

Why do designers work "near the knee" and not lower? Below the knee the iron is used lightly: for the same flux you need a fatter, heavier, dearer core. Above the knee each extra bit of flux costs a lot of magnetising current. The knee is the best bargain, much as a car is most economical at a moderate speed.

```example How much current saturation costs
A ring has a mean length of $\given{0.4\ \text{m}}$ and $\given{200}$ turns. From its B-H curve, $B = \given{1.2\ \text{T}}$ needs $H = \given{300\ \text{A/m}}$, and $B = \given{1.6\ \text{T}}$ needs $H = \given{2000\ \text{A/m}}$. Find the current for each flux density.
:::given $l = 0.4\ \text{m}$, $N = 200$; point 1: $1.2\ \text{T}$ at $300\ \text{A/m}$; point 2: $1.6\ \text{T}$ at $2000\ \text{A/m}$
:::find the current for each point
:::idea Iron is like a sponge. At first it soaks up flux easily, but when nearly full each further bit costs much.
:::step Point 1: MMF. $\fx{F = H \times l}$
$F_1 = 300 \times 0.4 = 120\ \text{AT}$
:::step Point 1: current. $\fx{I = F \div N}$
$I_1 = 120 \div 200 = 0.6\ \text{A}$
:::step Point 2: MMF.
$F_2 = 2000 \times 0.4 = 800\ \text{AT}$
:::step Point 2: current.
$I_2 = 800 \div 200 = 4\ \text{A}$
:::step Compare.
B rises by $1.6 \div 1.2 = 1.33$ times; the current rises by $4 \div 0.6 = 6.7$ times.
:::answer $\ans{0.6\ \text{A at 1.2 T};\ 4\ \text{A at 1.6 T}}$
**Sense check:** one-third more flux for nearly seven times the current: that is what "past the knee" means. ✓
:::more **Inside the iron:** it is made of tiny regions (domains), each a small magnet. A weak push turns the willing ones: B climbs fast. In the end nearly all point one way; what is left is only what air would give.

**Wrong turns**
- "B 1.33 times, so current 1.33 times: 0.8 A": this straight-line thinking is wrong beyond the knee.
- Using $\mu_r$ from point 1 for point 2.

**What follows:** a transformer fed with 10% too much voltage must make 10% more flux, and its no-load current may double. It hums louder and gets hot.

**Good use of saturation:** a dc shunt generator settles at a steady voltage only because its curve bends. With a straight line it would have no fixed point. So the bend is an enemy in transformers and a friend here.
:::remember **A third more B, seven times the current.**
```

### μr is not constant

Because the curve bends, the ratio $\mu_r = \dfrac{B}{\mu_0 H}$ changes along it. Picture a straight line from the origin to a point on the curve: $\mu_r$ is proportional to the slope of that line. At the foot the line is fairly flat; in the straight part it is steepest; in saturation it lies down again. So $\mu_r$ is small at the foot, largest in the straight part, and falls steadily in saturation. When a question gives one value of $\mu_r$, it means "take the iron as working in its straight part".

![How μr changes along the B-H curve](fig:em1-mu-curve)

```example μr at two points of one curve
For the steel of the last example, find $\mu_r$ (a) at $\given{1.2\ \text{T}}$, $\given{300\ \text{A/m}}$ and (b) at $\given{1.6\ \text{T}}$, $\given{2000\ \text{A/m}}$.
:::given (a) $B = 1.2\ \text{T}$, $H = 300\ \text{A/m}$; (b) $B = 1.6\ \text{T}$, $H = 2000\ \text{A/m}$; $\mu_0 = 4\pi \times 10^{-7}$
:::find $\mu_r$ at each point
:::idea μᵣ is not a fixed number of the steel. It falls as the steel fills up.
:::step (a) First find $\mu_0 H$.
$\mu_0 H = 12.566 \times 10^{-7} \times 300 = 3770 \times 10^{-7} = 3.77 \times 10^{-4}$
:::step (a) Divide. $\fx{\mu_r = B \div (\mu_0 H)}$
$\mu_r = 1.2 \div (3.77 \times 10^{-4})$
$= (1.2 \div 3.77) \times 10^{4} = 0.318 \times 10^{4}$
$= 3183$
:::step (b) $\mu_0 H$ at the second point.
$\mu_0 H = 12.566 \times 10^{-7} \times 2000 = 2.513 \times 10^{-3}$
:::step (b) Divide.
$\mu_r = 1.6 \div (2.513 \times 10^{-3}) = 0.637 \times 10^{3} = 637$
:::answer $\ans{(a)\ \mu_r \approx 3200;\ (b)\ \mu_r \approx 640}$
**Sense check:** the same steel has a five times smaller $\mu_r$ in saturation. A single "μr of iron" is only true in the straight part. ✓
:::more **Two kinds of permeability:** the one here is "from the origin to the point" (B/H). For small **changes** around a point the slope counts: between the two points: $\dfrac{0.4}{1700}\div\mu_0 = 187$: still much smaller.

**Wrong turns**
- Forgetting $\mu_0$.
- "The steel is worse at 1.6 T, so it gives less flux": it gives more flux, but at a very high price.

**What does it mean for a coil?** L goes with $\mu_r$: so the coil has five times less inductance in saturation. On AC the current then has sharp peaks: a **third harmonic**. That is why the no-load current of a transformer is not a sine.

**Highest value:** draw the steepest line from the origin that just touches the curve: near the knee.
:::remember **μᵣ is largest near the knee.**
```

## Hysteresis: the iron remembers

Now take the iron to saturation and then **reduce** H back to zero. B does **not** come back down along the same curve. It comes down along a higher path, and when H is zero some flux density is still left in the iron. The domains do not all fall back into their random state.

Why not? Real iron is full of tiny flaws: impurity atoms, grain boundaries, strains. A domain wall moving through the iron catches on these flaws, like a sliding door catching on grit in its track. Once the walls have been pushed across, they stay stuck in their new places when the push is taken away. Pushing them back needs a push the other way, and every jerk of a wall past a flaw turns a little energy into heat. That stickiness and that heat are what hysteresis is.

To remove the left-over flux we must apply H in the **opposite** direction. Carrying on, the iron saturates in the opposite direction; bringing H back again makes B follow yet another path. One full cycle of H traces a closed loop: the **hysteresis loop**. ("Hysteresis" means "lagging behind": B lags behind H.)

![Tracing one hysteresis loop: a to f and back to a](fig:em1-loop-trace)

Follow the letters in the picture:

- **O to a:** first magnetisation of new iron (dashed curve), up to saturation at **a**.
- **a to b:** H falls to zero. B falls only to **b**, the residual flux density $B_r$.
- **b to c:** H is reversed. At **c** ($H = -H_c$) B finally reaches zero.
- **c to d:** more reverse H saturates the iron the other way, at **d**.
- **d to e to f to a:** the same story mirrored: $-B_r$ at **e**, $B = 0$ at **f** ($H = +H_c$), and back to saturation at **a**.

On alternating current this happens once every cycle: 50 times a second on a 50 Hz supply.

```definition
**Residual flux density** (also called **remanence** or **retentivity**, symbol $B_r$): the flux density left in the iron when H is brought back to zero.

**Coercive force** (or **coercivity**, symbol $H_c$): the reverse magnetising force needed to bring B down to zero, that is, to wipe out the residual flux.

**Typical values:** a soft silicon steel may have $H_c$ of only a few tens of A/m; a permanent-magnet alloy may need tens of thousands of A/m.
```

```example Current needed to wipe out the residual flux
A ring of mean length $\given{0.3\ \text{m}}$ has $\given{150}$ turns. Find the reverse current needed to bring B to zero if the ring is made of (a) silicon steel with $H_c = \given{40\ \text{A/m}}$, (b) a magnet alloy with $H_c = \given{50\,000\ \text{A/m}}$.
:::given $l = 0.3\ \text{m}$, $N = 150$; (a) $H_c = 40\ \text{A/m}$; (b) $H_c = 50\,000\ \text{A/m}$
:::find the reverse current in each case
:::idea Soft steel forgets at a touch, a magnet alloy holds on. The coercive force says how hard one must push back.
:::step (a) MMF needed. $\fx{F = H_c \times l}$
$F = 40 \times 0.3 = 12\ \text{AT}$
:::step (a) Current. $\fx{I = F \div N}$
$I = 12 \div 150 = 0.08\ \text{A}$
:::step (b) MMF needed.
$F = 50\,000 \times 0.3 = 15\,000\ \text{AT}$
:::step (b) Current.
$I = 15\,000 \div 150 = 100\ \text{A}$
:::answer $\ans{(a)\ 0.08\ \text{A};\ (b)\ 100\ \text{A}}$
**Sense check:** the steel is wiped clean by a trickle of current; the magnet alloy shrugs off anything less than 100 A. That is exactly why one makes cores and the other makes magnets. ✓
:::more **Read the names:** *remanence* $B_r$: what **remains** when the push is gone. *Coercive force* $H_c$: how hard one must **force** it back.

**Wrong turns**
- Thinking that zero current means zero flux.
- Forgetting the length.

**Which loop for which job?**

| | loop | $H_c$ | use |
|---|---|---|---|
| soft | thin | small | transformer, motor, relay |
| hard | fat | large | loudspeaker, PM motor, compass |

**Another way to wipe it out:** put the thing in a coil on AC and draw it slowly away: the loops become smaller and smaller, down to zero. So one frees CTs from residual flux.

**After (a):** if the current goes back to zero from there, some flux returns: "B = 0" at $-H_c$ does not mean demagnetised.
:::remember **Reverse push = H_c · l.**
```

### The loop area is energy lost

Each time the domain walls are dragged round the loop and back, energy goes in that does not all come out: some is lost as heat in the "friction" of the walls. It can be shown (this is derived in the topic *Core losses*) that the energy put into each cubic metre of iron when B changes is the sum of $H \times$ (small change of B), which on the graph is an area. Over one full cycle the energy given in on the way up is more than the energy given back on the way down, and the difference is exactly the **area of the loop**.

```remember
On the hysteresis loop:

- Point where the loop cuts the **B-axis** (H = 0): residual flux density $B_r$ (retentivity).
- Point where the loop cuts the **H-axis** (B = 0): coercive force $H_c$ (coercivity).
- The **area** inside the loop is the energy lost as heat in each cubic metre of iron in **every cycle** of magnetisation. More on this in the topic *Core losses*.
```

Check the unit: on the graph, H is in A/m and B in T (= Wb/m² = V·s/m²). Their product is A·V·s/m³ = J/m³, energy per cubic metre. ✓

```example Heat from the loop area
The hysteresis loop of a core steel has an area equal to $\given{300\ \text{J/m}^3}$. The core has a volume of $\given{1500\ \text{cm}^3}$ and is magnetised at $\given{50\ \text{Hz}}$. Find the hysteresis loss in watts.
:::given loop area $= 300\ \text{J/m}^3$ per cycle; $V = 1500\ \text{cm}^3$; $f = 50\ \text{Hz}$
:::find hysteresis loss $P_h$
:::idea Each cycle the tiny magnets are turned round and back; the rubbing makes heat. The loop's area is this heat per m³.
:::step Volume in m³ ($1\ \text{cm}^3 = 10^{-6}\ \text{m}^3$).
$V = 1500 \times 10^{-6} = 1.5 \times 10^{-3}\ \text{m}^3$
:::step Energy lost per cycle in the whole core.
$300 \times 1.5 \times 10^{-3} = 0.45\ \text{J}$
:::step Cycles per second = f; joules per second = watts. $\fx{P_h = (\text{area}) \times V \times f}$
$P_h = 0.45 \times 50 = 22.5\ \text{W}$
:::answer $\ans{P_h = 22.5\ \text{W}}$
**Sense check:** a 1.5-litre core losing a couple of tens of watts is about what a small distribution transformer does. ✓
:::more **Why is the area an energy?** $H$ (A/m) × $B$ (V·s/m²) = V·A·s/m³ = J/m³ ✓. The units tell it at once.

**Wrong turns**
- 1500 cm³ = 1.5 m³ or 0.15: it is 1.5 **litres**.
- Dividing by f.

**As water in a tea pot:** 22.5 W would warm a cup of tea in about an hour: not much, but it runs day and night: $22.5\times8760 = 197$ kWh a year. Therefore distribution transformers get especially good steel.

**Change one thing:** grain-oriented silicon steel with a loop of 100 J/m³: 7.5 W. At 400 Hz (aircraft) with the same loop: 180 W: eight times. So for high frequency one takes thin sheets, or ferrite.
:::remember **Area × volume × f.**
```

![Hysteresis loops of a soft and a hard material](fig:em1-hysteresis)

## Soft and hard magnetic materials
<!-- gate: skip -->

The shape of the hysteresis loop decides what a material is good for. A core that is magnetised 50 times a second wants a **thin** loop, because the loop area is lost every cycle. A permanent magnet wants a **fat** loop, because a high $B_r$ means a strong magnet and a high $H_c$ means it is hard to demagnetise by knocks, heat or stray fields.

| | **Soft** magnetic material | **Hard** magnetic material |
|---|---|---|
| Hysteresis loop | **narrow** (thin, small area) | **broad** (fat, large area) |
| Coercivity $H_c$ | low (easy to demagnetise) | high (hard to demagnetise) |
| Permeability | high | low |
| Saturation flux density | high | (not the main concern) |
| Hysteresis loss | small | large |
| Used for | cores of transformers, motors, generators, relays, chokes | **permanent magnets** (meters, loudspeakers, PM motors) |
| Examples | silicon steel, CRGO steel, soft iron, permalloy, soft ferrites | alnico, ferrite magnets (barium/strontium), neodymium-iron-boron, samarium-cobalt |

"Soft" and "hard" are about magnetism, not about how the metal feels: a soft ferrite is as hard as a china cup.

```remember
**What a transformer core material needs:** high permeability, high saturation flux density, low hysteresis loss (narrow loop) and low eddy current loss (high resistivity, thin laminations).

**What a permanent magnet material needs:** high coercive force and high retentivity (a large, broad loop), and a **high Curie temperature** so that it keeps its magnetism when warm. Its permeability is low.

Both metallic and ceramic (ferrite) materials come in soft and hard grades. The grading into soft or hard is by the hysteresis loop: narrow = soft, broad = hard.
```

### Silicon steel and CRGO

Adding about 3 to 4 % silicon to iron does two good things: it **narrows the hysteresis loop** (less hysteresis loss) and **raises the resistivity** (less eddy current loss, see *Core losses*). Too much silicon makes the steel brittle, so it cracks when it is rolled into thin sheets; that is why the amount stops at about 4 %.

**CRGO** (cold-rolled grain-oriented) steel is silicon steel rolled so that its crystal grains line up along the rolling direction. Along that direction it has a very high permeability and low loss. It is used in power transformer cores, with the flux running along the rolling direction. Across the rolling direction it is much worse, which is why the corners of a transformer core need careful joints (topic *The transformer: principle and construction*).

### Ferrites

**Ferrites** are ceramic compounds of iron oxide with other metal oxides (for example of manganese, zinc or nickel). They are **ferrimagnetic**: strongly magnetic, though their saturation flux density is lower than that of iron (roughly 0.3 to 0.5 T). Their great advantage is a very **high resistivity**, so almost no eddy current flows in them. Soft ferrites are therefore used for cores at **high frequency** (SMPS transformers, radio-frequency coils); hard ferrites make cheap permanent magnets.

```watchout
Ferrite is **not** used for 50 Hz power transformers: its low saturation flux density would need a far bigger core. At 50 Hz eddy loss is managed by laminations instead. Ferrite wins only at high frequency, where eddy loss in steel would be huge.
```

## Curie temperature
<!-- gate: skip -->

Heat makes atoms jiggle. Above a certain temperature the jiggling is strong enough to break the "point the same way as your neighbour" rule, the domains fall apart, and the iron stops being strongly magnetic.

```definition
**Curie temperature:** the temperature above which a ferromagnetic material loses its ferromagnetism; the domains break up and it behaves as a **paramagnetic** material ($\mu_r$ just above 1).

**Typical values:** about 770 °C for iron, about 1115 °C for cobalt, about 358 °C for nickel. A permanent magnet heated near its Curie temperature loses its magnetism.
```

When it cools again the domains form again, but pointing every which way: a magnet heated past its Curie temperature comes back as unmagnetised iron. A transformer core works far below its Curie temperature, so this matters mainly for permanent magnets in hot motors.

## Magnetostriction: why transformers hum
<!-- gate: skip -->

```definition
**Magnetostriction** is the small change in the dimensions of a ferromagnetic material when it is magnetised. A piece of iron stretches or shrinks by a few parts in a million as its domains line up.
```

In a transformer on 50 Hz, the flux goes through its cycle 50 times a second. The core stretches twice in every cycle (once for the positive and once for the negative half; the length change does not depend on the direction of B, only on how strongly the domains are lined up). So the core vibrates at **100 Hz** and its harmonics. This is the familiar **humming** sound of a transformer.

![Magnetostriction: B goes through one cycle while the iron stretches twice](fig:em1-magnetostriction)

```example Hum frequency on a 60 Hz supply
A transformer is used in a country with a $\given{60\ \text{Hz}}$ supply. At what frequency does its core mainly hum?
:::given $f = 60\ \text{Hz}$
:::find the main hum frequency
:::idea The iron stretches when magnetised, in either direction. So twice in each cycle.
:::step The iron stretches once in each half-cycle, whatever the sign of B. $\fx{f_{hum} = 2f}$
$f_{hum} = 2 \times 60 = 120\ \text{Hz}$
:::answer $\ans{120\ \text{Hz}}$ (with harmonics at 240 Hz, 360 Hz, and so on)
**Sense check:** on 50 Hz the same reasoning gives 100 Hz, the well-known transformer hum. ✓
:::more **A muscle that contracts twice:** once for north, once for south: the iron does not care for the direction. So two contractions in each cycle.

**Wrong turns**
- 60 Hz: the most common one.
- Mixing with the hum of loose sheets: also 2f.

**The harmonics:** the stretch is not a clean sine, so 4f, 6f … are also heard: a buzzing sound. If the sound changes, look for a loose clamp or DC in the winding.

**The musical check:** 100 Hz lies near a low G. In India every transformer hums this tone; in America a little higher (120 Hz: near B).

**The same factor two** elsewhere: the power of a single-phase circuit, the pull of an AC magnet, the flicker of a lamp.
:::remember **Hum = 2f.**
```

```remember
Ways to reduce transformer hum (noise from magnetostriction):

- work the core at a **lower flux density** (less stretching);
- **tighten the core** firmly with clamps and bolts, so the laminations cannot rattle;
- use better grades of steel (lower magnetostriction) and mount the tank on anti-vibration pads.

Raising the flux density makes the hum **worse**.
```

## Summary of this topic

- Iron is magnetic because of domains, which are already fully magnetised; magnetising only lines them up.
- The B-H curve of iron: slow start, steep straight part, knee, saturation. Air: a straight line ($\mu_r = 1$).
- $\mu_r$ of iron is not constant; it is largest in the straight part and falls in saturation.
- Hysteresis: B lags H because domain walls stick on flaws. $B_r$ = residual flux density (at H = 0); $H_c$ = coercive force (at B = 0). Loop area = energy lost per m³ per cycle.
- Soft materials (narrow loop, low $H_c$, high μ): cores. Hard materials (broad loop, high $H_c$, high $B_r$, high Curie temperature): permanent magnets.
- Silicon steel / CRGO for power transformers; ferrites (high resistivity) for high frequency.
- Above the Curie temperature a ferromagnet becomes paramagnetic. Magnetostriction makes transformers hum at twice the supply frequency.

## How the exam asks it

```remember
Match the material to the job: transformer core needs a **thin loop** (soft); permanent magnet needs **high $B_r$ and high $H_c$** (hard). Loop area = loss per cycle.
```

```watchout
- $B_r$ is read on the **B-axis** (where H = 0); $H_c$ on the **H-axis** (where B = 0). Swapping the two is the usual slip.
- Hum is at **twice** the supply frequency, not at the supply frequency.
```

**Typical GATE-style question:** *"A material for a permanent magnet should have…"* **High retentivity and high coercivity.**
