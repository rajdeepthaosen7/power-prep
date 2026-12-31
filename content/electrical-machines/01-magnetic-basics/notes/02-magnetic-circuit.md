## The idea: a "circuit" for flux

Wind a coil on an iron ring and pass a current. Flux appears and goes round and round inside the ring. Field lines are closed loops (lesson 1), and the iron gives them an easy road, so nearly all of them stay in the iron. This closed path of flux is called a **magnetic circuit**.

It behaves so much like an electric circuit that we can solve it with the same steps. A battery pushes current round a loop of wire; a coil pushes flux round a loop of iron. The wire offers resistance; the iron offers "reluctance". By the end of this lesson every line of this table will be derived, not just stated:

| Electric circuit | Magnetic circuit |
|---|---|
| A battery pushes current round a wire | A coil (current × turns) pushes flux round the iron |
| EMF, $E$ (volt) | MMF, $F = NI$ (ampere-turn) |
| Current, $I$ (ampere) | Flux, $\Phi$ (weber) |
| Resistance, $R = \dfrac{l}{\sigma A}$ (ohm) | Reluctance, $S = \dfrac{l}{\mu A}$ (AT/Wb) |
| Conductivity, $\sigma$ | Permeability, $\mu$ |
| Ohm's law: $I = \dfrac{E}{R}$ | "Ohm's law of magnetic circuits": $\Phi = \dfrac{F}{S}$ |

(Here $\sigma$, read "sigma", is the conductivity of the wire: how easily it carries current, in siemens per metre.) If you know DC circuits from Electric Circuits Chapters 1 and 2, you already know how to solve magnetic circuits.

![A magnetic circuit and its electric-circuit twin](fig:em1-circuit)

## Ampere's law: where it all starts

In lesson 1 we wrote $H = NI/l$ and said "the push per metre". Here is the law behind it.

```definition
**Ampere's circuital law:** walk once round **any** closed path. At each small step, multiply the length of the step by the part of H that lies along the step, and add all these up. The total equals the **total current that crosses the surface enclosed by the path**:

$$\oint H\,dl = I_{\text{enclosed}}$$

(The ring on the integral sign means "once round a closed path". If many wires cross the path, add their currents.)
```

You do not need calculus to use it in machines, because we always choose a path along which H is the same everywhere. Then "add up H × each step" is just "H × total length".

![Ampere's law: (a) a circle round one wire, (b) the mean path inside a ring wound with N turns](fig:em1-ampere-law)

**(a) One straight wire.** Take a circle of radius $r$ round the wire. By symmetry H is the same at every point of the circle and points along it. So the sum is $H \times 2\pi r$, and the current crossing the circle is $I$:

$$H \times 2\pi r = I \quad\Rightarrow\quad H = \frac{I}{2\pi r}$$

The field weakens as you move away from the wire, just as the spreading circles in lesson 1 showed.

**(b) A ring with N turns.** Take the dashed mean circle, of length $l$, inside the iron. Each of the $N$ turns of wire passes once through the hole of the ring, so the path is crossed by $N$ wires, each carrying $I$. The enclosed current is $NI$. By symmetry H is the same all round, so:

$$H \times l = N I \quad\Rightarrow\quad H = \frac{NI}{l}$$

That is the lesson-1 formula, now derived. It also tells us what to do when the path is made of **different parts** (some iron, some air). H is then different in each part, but the law still holds for the whole loop:

$$H_1 l_1 + H_2 l_2 + H_3 l_3 + \dots = N I$$

Read it like Kirchhoff's voltage law: **the push of the coil is used up part by part round the loop.** Each part "uses up" $H \times l$ of it, just as each resistor uses up $I \times R$ of a battery's voltage.

## Magnetomotive force (MMF)

The right-hand side of Ampere's law, $NI$, is the total push that drives flux round the loop. It plays the part of the battery's EMF.

```definition
**Magnetomotive force** (MMF, symbol **F**) is the "push" that drives flux round a magnetic circuit. It equals the current in the coil multiplied by the number of turns: $F = NI$.

**Unit:** ampere-turn (AT). (A turn is only a count, so some books write simply "A".)
```

```example MMF of two different coils
Coil A has $\given{500}$ turns carrying $\given{2\ \text{A}}$. Coil B has $\given{1000}$ turns carrying $\given{1\ \text{A}}$. Which one pushes harder on the iron?
:::given coil A: $N = 500$, $I = 2\ \text{A}$; coil B: $N = 1000$, $I = 1\ \text{A}$
:::find the MMF of each
:::idea For the iron only turns times current counts. Many turns with little current push just as hard as few with much.
:::step Coil A. $\fx{F = NI}$
$F_A = 500 \times 2 = 1000\ \text{AT}$
:::step Coil B.
$F_B = 1000 \times 1 = 1000\ \text{AT}$
:::answer $\ans{\text{Both give}\ 1000\ \text{AT}}$: the iron cannot tell the difference.
**Sense check:** coil B uses half the current but twice the turns, so the copper loss and the size differ, but the magnetic push is the same. ✓
:::more **So why not always one turn?** One turn with 1000 A would do the same for the iron. But the source, the switch and the leads would have to carry 1000 A. With 1000 turns 1 A is enough. The number of turns fits the coil to the **voltage** you have.

**Wrong turns**
- "More turns, more push": only at the same current. On a fixed voltage more turns even give **less** flux.
- Adding turns and current.

**Which one is hotter?** If both fill the same space with copper: B has twice the turns of half the thickness: four times the resistance, half the current: $I^2R$ the same ✓. So even the heat is equal.

**Where you meet it:** in a transformer: $N_1I_1 = N_2I_2$: 100 turns with 10 A stand against 1000 turns with 1 A.
:::remember **mmf = N · I.**
```

## Reluctance: where the formula comes from

We already have three facts:

1. $H = \dfrac{NI}{l}$ (ampere-turns per metre of path, from Ampere's law)
2. $B = \mu H$, with $\mu = \mu_0 \mu_r$
3. $\Phi = B \times A$

Put them together, one step at a time:

$\Phi = B \times A$

$\quad = (\mu H) \times A$

$\quad = \mu \times \dfrac{NI}{l} \times A$

$\quad = \dfrac{NI}{\;\dfrac{l}{\mu A}\;}$

The bottom part, $\dfrac{l}{\mu A}$, depends only on the shape and material of the path. It is the opposition of the path to flux. We call it **reluctance**. Compare it with the resistance of a wire, $R = l/(\sigma A)$: the same shape, with permeability in place of conductivity. That is no accident: a long thin wire resists current, and a long thin core "resists" flux, for the same geometric reason.

![How the shape and the material change the reluctance of a bar](fig:em1-reluctance-shape)

```definition
**Reluctance** (symbol **S**, some books use $\mathcal{R}$) is the opposition offered by a magnetic path to flux.

**Unit:** ampere-turn per weber (AT/Wb). (This is the same as 1/henry, H⁻¹.)

**It grows** with the length of the path, and **falls** with a bigger cross-section and a higher permeability, exactly like resistance.
```

```formula
$$\fx{S = \dfrac{l}{\mu_0\,\mu_r\,A}} \qquad\qquad \fx{\Phi = \dfrac{F}{S} = \dfrac{NI}{S}}$$

- $l$ = mean length of the path (m), $A$ = cross-section (m²)
- $\mu_0 = 4\pi \times 10^{-7}$ H/m, $\mu_r$ = relative permeability
- **Permeance** $= 1/S$ (Wb/AT): how easily flux passes. It is to reluctance what conductance is to resistance.
```

```example Worked example 1: reluctance of a core
An iron core has a mean length of $\given{80\ \text{cm}}$, a cross-section of $\given{10\ \text{cm}^2}$ and a relative permeability of $\given{1600}$. Find its reluctance.
:::given $l = 80\ \text{cm}$, $A = 10\ \text{cm}^2$, $\mu_r = 1600$
:::find reluctance $S$
:::idea Reluctance is the resistance of a road for flux: long makes it hard, wide and good iron make it easy.
:::step Change to SI units.
$l = 80\ \text{cm} = 0.8\ \text{m}$
$A = 10\ \text{cm}^2 = 10 \times 10^{-4} = 10^{-3}\ \text{m}^2$
:::step Work out the bottom of the formula, $\mu_0 \mu_r A$.
$\mu_0 = 4\pi \times 10^{-7} = 12.566 \times 10^{-7}$
$\mu_0 \times \mu_r = 12.566 \times 10^{-7} \times 1600$
$12.566 \times 1600 = 20\,106$
$\mu_0 \mu_r = 20\,106 \times 10^{-7} = 2.0106 \times 10^{-3}$
$\mu_0 \mu_r A = 2.0106 \times 10^{-3} \times 10^{-3} = 2.0106 \times 10^{-6}$
:::step Divide the length by it. $\fx{S = l \div (\mu_0 \mu_r A)}$
$S = 0.8 \div (2.0106 \times 10^{-6})$
$= (0.8 \div 2.0106) \times 10^{6}$
$0.8 \div 2.0106 = 0.3979$ (because $2 \times 0.4 = 0.8$, a little less than 0.4)
$S = 0.398 \times 10^{6}\ \text{AT/Wb}$
:::answer $\ans{S \approx 3.98 \times 10^{5}\ \text{AT/Wb}}$
**Without a calculator:** $4\pi \times 1600 \approx 12.57 \times 1600 \approx 20\,000$. So the bottom is about $2 \times 10^{-3} \times 10^{-3} = 2 \times 10^{-6}$, and $0.8 \div (2 \times 10^{-6}) = 4 \times 10^{5}$. Pick the option nearest to $4 \times 10^5$.
:::more **With the parallel to electricity:** $R = \dfrac{\rho l}{A}$, and $\dfrac{1}{\mu}$ stands in the place of ρ. So everything you know about wires holds: long = more, thick = less.

**Wrong turns**
- 10 cm² = $10^{-1}$ m² or 0.1: check: 10 000 cm² are one m².
- Forgetting $\mu_0$.

**What does it tell?** $4\times10^5$ AT per Wb: for 1 mWb one needs 400 AT.

**Change one thing:** the core half as long: half. The area double: half. An air gap of 0.5 mm: $\dfrac{5\times10^{-4}}{4\pi\times10^{-7}\times10^{-3}} = 4\times10^5$: just as much as the whole 80 cm of iron! With gap the total is therefore double: L halves.

**Its opposite** ($1/S$) is called permeance.
:::remember **S = l/(μ₀μᵣA), like R = ρl/A.**
```

```example Worked example 2: current needed for a given flux
An iron ring has a mean length of $\given{50\ \text{cm}}$ and a cross-section of $\given{4\ \text{cm}^2}$. Its relative permeability is $\given{1000}$. A coil of $\given{200}$ turns is wound on it. What $\find{\text{current}}$ is needed to set up a flux of $\given{0.5\ \text{mWb}}$?
:::given $l = 50\ \text{cm}$, $A = 4\ \text{cm}^2$, $\mu_r = 1000$, $N = 200$, $\Phi = 0.5\ \text{mWb}$
:::find current $I$
:::idea Work backwards: wanted flux → B → H → ampere-turns → current. Each step is one small formula.
:::step Change every value to SI units.
$l = 50\ \text{cm} = 0.5\ \text{m}$
$A = 4\ \text{cm}^2 = 4 \times 10^{-4}\ \text{m}^2$
$\Phi = 0.5\ \text{mWb} = 0.5 \times 10^{-3}\ \text{Wb}$
:::step Find the flux density. $\fx{B = \Phi \div A}$
$B = (0.5 \times 10^{-3}) \div (4 \times 10^{-4})$
$= (0.5 \div 4) \times 10^{-3+4}$
$= 0.125 \times 10$
$= 1.25\ \text{T}$
:::step Find the permeability of the iron. $\fx{\mu = \mu_0 \mu_r}$
$\mu = 12.566 \times 10^{-7} \times 1000 = 12.566 \times 10^{-4}\ \text{H/m}$
:::step Find H, the ampere-turns needed per metre. $\fx{H = B \div \mu}$
$H = 1.25 \div (12.566 \times 10^{-4})$
$= (1.25 \div 12.566) \times 10^{4}$
$12.566 \times 0.1 = 1.2566$, just above 1.25, so $1.25 \div 12.566 = 0.0995$
$H = 0.0995 \times 10^{4} = 995\ \text{A/m}$
:::step Ampere-turns for the whole ring. $\fx{F = H \times l}$
$F = 995 \times 0.5 = 497.5\ \text{AT}$
:::step Divide by the number of turns. $\fx{I = F \div N}$
$I = 497.5 \div 200$
$= 2.49\ \text{A}$
:::answer $\ans{I \approx 2.49\ \text{A}}$
**Sense check:** 200 turns × 2.49 A = 498 AT, the MMF we needed. ✓
**Second way (reluctance):** $S = l \div (\mu A) = 0.5 \div (12.566 \times 10^{-4} \times 4 \times 10^{-4}) \approx 9.95 \times 10^{5}$ AT/Wb, so $F = \Phi S = 0.5 \times 10^{-3} \times 9.95 \times 10^{5} \approx 497$ AT. Same answer.
:::more **Climb down the ladder:** Φ → (÷A) → B → (÷µ) → H → (×l) → NI → (÷N) → I. If the question goes the other way (current given, flux asked), climb up.

**Wrong turns**
- Mixing the two areas or lengths; write all in SI first.
- Leaving out the last step: 497.5 is not the answer.

**A rough check:** at $\mu_r = 1000$: 1 T needs 800 A/m. So 1.25 T: 1000 A/m ✓; half a metre: 500 AT ✓; 200 turns: 2.5 A ✓. With this one number (800 per tesla at 1000) you can do such questions in the head.

**Change one thing:** 0.6 mWb instead of 0.5: B = 1.5 T: with constant $\mu_r$: 3 A. In real iron more, for it is beyond the knee.
:::remember **Φ, B, H, NI, I: always this order.**
```

## Series magnetic circuit: parts one after another

Often the flux passes through several parts one after the other: iron of one size, iron of another size, an **air gap**. The same flux passes through every part, because field lines are closed loops and have nowhere else to go (like the same current through resistors in series).

Now use Ampere's law for the loop, part by part. In part $k$, $H_k l_k = \dfrac{B_k}{\mu_k} l_k = \dfrac{\Phi}{\mu_k A_k} l_k = \Phi\,S_k$. Adding up all the parts:

$$NI = \Phi S_1 + \Phi S_2 + \Phi S_3 + \dots = \Phi\,(S_1 + S_2 + S_3 + \dots)$$

So the reluctances simply **add**, exactly like resistors in series.

```remember
**Series magnetic circuit**

- Total reluctance = sum of the parts: $S = S_1 + S_2 + S_3 + \dots$
- Total MMF needed = sum of the MMFs of the parts: $NI = H_1 l_1 + H_2 l_2 + \dots$ (this is "KVL" for magnetic circuits).
- The flux $\Phi$ is the same in every part. If the areas differ, $B$ differs from part to part ($B = \Phi / A$).
```

### The air gap needs most of the MMF

Air has $\mu_r = 1$, iron has $\mu_r$ in the thousands. So even a very short air gap can have **more** reluctance than a long iron path. Why do machines have gaps at all? A motor's rotor must turn, so there must be a gap between it and the stator; a relay's armature must move. Designers keep these gaps as small as safely possible, and the next example shows why.

```example Worked example 3: a ring with an air gap
The ring of Example 2 ($\given{l_i = 0.5\ \text{m}}$ of iron, $\given{\mu_r = 1000}$, $\given{A = 4\ \text{cm}^2}$) is cut to make an air gap of $\given{1\ \text{mm}}$. How many ampere-turns are now needed for the same flux of $\given{0.5\ \text{mWb}}$? (Ignore fringing: take the gap area equal to the iron area.)
:::given $l_i = 0.5\ \text{m}$, $\mu_r = 1000$, $l_g = 1\ \text{mm}$, $A = 4 \times 10^{-4}\ \text{m}^2$, $\Phi = 0.5\ \text{mWb}$
:::find total MMF $F$
:::idea Iron and gap lie one after the other, with the same flux. The gap is only 1 mm, but air is 1000 times worse.
:::step The flux density is the same as before (same flux, same area).
$B = 1.25\ \text{T}$ (from Example 2)
:::step Iron part: H and MMF are the same as before (the iron is only 1 mm shorter, which we can ignore).
$F_{iron} = 497.5\ \text{AT}$
:::step Air gap: find H in air. $\fx{H_g = B \div \mu_0}$
$H_g = 1.25 \div (12.566 \times 10^{-7})$
$= (1.25 \div 12.566) \times 10^{7}$
$= 0.0995 \times 10^{7}$
$= 9.95 \times 10^{5}\ \text{A/m}$
:::step MMF for the gap. $\fx{F_g = H_g \times l_g}$
$l_g = 1\ \text{mm} = 10^{-3}\ \text{m}$
$F_g = 9.95 \times 10^{5} \times 10^{-3}$
$= 995\ \text{AT}$
:::step Add the two parts (series circuit). $\fx{F = F_{iron} + F_g}$
$F = 497.5 + 995$
$= 1492.5\ \text{AT}$
:::answer $\ans{F \approx 1490\ \text{AT}}$, three times what the ring needed without the gap.
**What it shows:** 1 mm of air needs twice the ampere-turns of 500 mm of iron. Reason: 1 mm of air is "worth" $1 \times 1000 = 1000$ mm of this iron, and the iron path is only 500 mm.
:::more **Turn iron into air first:** 500 mm ÷ 1000 = 0.5 mm of air. Gap: 1 mm. Together 1.5 mm. At 1.25 T: $800\times1.25\times1.5 = 1500$ AT ✓. One line.

**Wrong turns**
- Taking one H for both: **B** is the same in series, H is not.
- "1 mm is nothing beside 50 cm": it takes two thirds of the push.

**With current:** 200 turns: 7.5 A instead of 2.5 A.

**Why do we accept gaps then?** In motors something must turn. In chokes the gap keeps the iron from filling up: L becomes smaller, but **constant**.

**Compare with a circuit:** a thick cable (iron) and a small resistor (gap) in series: the resistor takes most of the voltage.
:::remember **1 mm of air = 1 m of this iron.** Add the two mmfs.
```

![How the ampere-turns of Worked example 3 are shared: the 1 mm gap takes two-thirds of them](fig:em1-mmf-share)

Where does the "air length" idea come from? Write the total MMF for iron plus gap with the same flux density $B$ in both:

$$NI = \frac{B}{\mu_0\mu_r}l_i + \frac{B}{\mu_0}l_g = \frac{B}{\mu_0}\left(l_g + \frac{l_i}{\mu_r}\right)$$

So the iron behaves like a piece of air only $l_i/\mu_r$ long. The bracket is the whole loop's "air length".

```remember
**Quick rule for gap questions:** an air gap of length $l_g$ in series with iron of length $l_i$ behaves like a total "air length" of

$$l_g + \dfrac{l_i}{\mu_r}$$

If the iron is **ideal** ($\mu_r \to \infty$), the iron needs no MMF at all and **only the air gap counts**: $NI = \dfrac{B\,l_g}{\mu_0}$.
```

```example Worked example 4: what a finite μr does to B in a gapped core
A core has an iron path of $\given{40\ \text{cm}}$ and an air gap of $\given{0.2\ \text{cm}}$. With ideal iron ($\mu_r = \infty$) the coil gives $\given{B = 1\ \text{T}}$ in the gap. What is $\find{B}$ with the same coil current if $\given{\mu_r = 1000}$?
:::given $l_i = 40\ \text{cm}$, $l_g = 0.2\ \text{cm}$, $B_{ideal} = 1\ \text{T}$, $\mu_r = 1000$
:::find the new flux density $B$
:::idea Express the iron as a length of air: 40 cm of iron with μᵣ 1000 is as hard as 0.04 cm of air. Then compare total lengths.
:::step Same MMF both times, and $B$ is MMF divided by the total "air length" (times $\mu_0$). So B falls in the ratio of the air lengths.
$B_{new} \div B_{ideal} = l_g \div (l_g + l_i/\mu_r)$
:::step Find the iron's "air length". $\fx{l_i \div \mu_r}$
$l_i \div \mu_r = 40\ \text{cm} \div 1000 = 0.04\ \text{cm}$
:::step Total air length with real iron.
$l_g + l_i/\mu_r = 0.2 + 0.04 = 0.24\ \text{cm}$
:::step The ratio.
$B_{new} = 1 \times (0.2 \div 0.24)$
$0.2 \div 0.24 = 20 \div 24 = 5 \div 6$
$= 0.833\ \text{T}$
:::answer $\ans{B \approx 0.83\ \text{T}}$
**Sense check:** real iron adds a little reluctance, so B must be a bit less than 1 T, but not much less because the gap still dominates. ✓
:::more **Which data are not needed?** The area, the turns, the current: they cancel, as only the ratio is asked. A question with "missing" data is often a ratio question.

**Wrong turns**
- $\dfrac{0.2}{40.2}$: iron counted like air, without dividing by 1000.
- $1\times\dfrac{0.24}{0.2} = 1.2$ T: real iron cannot be better than ideal iron.

**How good is "ideal" as an assumption?** Here 17% error. With $\mu_r = 5000$: 0.008 cm: 4%. So for motors with a normal gap one may forget the iron as long as it is not saturated.

**Change one thing:** double the gap to 0.4: ideal B = 0.5; real: $\dfrac{0.2}{0.44} = 0.4545$: now only 9% less than ideal: the larger the gap, the less the iron matters.
:::remember **Iron counts as l/μᵣ of air.**
```

```example Ampere-turns for a gap with ideal iron
An electromagnet has ideal iron and two air gaps of $\given{1.5\ \text{mm}}$ each in its flux path. The flux density in the gaps must be $\given{0.8\ \text{T}}$. Find the ampere-turns needed.
:::given two gaps, each $l_g = 1.5\ \text{mm}$; $B = 0.8\ \text{T}$; $\mu_r = \infty$
:::find $NI$
:::idea Perfect iron costs nothing, so all ampere-turns go into the two gaps.
:::step Both gaps are in series, so add their lengths.
$l_g = 2 \times 1.5 = 3\ \text{mm} = 3 \times 10^{-3}\ \text{m}$
:::step H in the air. $\fx{H = B \div \mu_0}$
$H = 0.8 \div (12.566 \times 10^{-7})$
$= (0.8 \div 12.566) \times 10^{7}$
$= 0.06366 \times 10^{7} = 6.366 \times 10^{5}\ \text{A/m}$
:::step Ideal iron needs nothing; the gaps need $\fx{H \times l_g}$.
$NI = 6.366 \times 10^{5} \times 3 \times 10^{-3}$
$= 19.1 \times 10^{2} = 1910\ \text{AT}$
:::answer $\ans{NI \approx 1910\ \text{AT}}$
**Handy number:** in air, every 1 T of flux density needs about $8 \times 10^{5}$ A/m, that is about 800 AT for every millimetre of gap. Here $0.8 \times 800 \times 3 \approx 1920$ ✓.
:::more **The handy number:** 800 AT per millimetre and tesla. $800\times0.8\times3 = 1920$ ✓. Learn it: it answers most gap questions without powers of ten. (Exactly: 796.)

**Wrong turns**
- Only one gap: 955 AT.
- 1.5 mm = $1.5\times10^{-2}$ m.

**With a coil of 1000 turns:** 1.9 A.

**What if both gaps were only 0.75 mm?** Half the ampere-turns: half the current, a quarter of the copper loss. So each tenth of a millimetre is worth money: in induction motors a small gap means a small magnetising current and a good power factor.

**Pull:** at 0.8 T: $\dfrac{0.64}{2\mu_0} = 25$ N per cm² of each face.
:::remember **800 AT per mm and tesla.**
```

## Parallel magnetic circuit

In a **shell-type** core, the flux made by a coil on the central limb splits into two outer limbs and joins again, like current splitting into two parallel branches.

![A shell-type core: the centre-limb flux splits into the two outer limbs; its magnetic circuit has the outer reluctances in parallel](fig:em1-parallel-shell)

Two laws, both borrowed from Kirchhoff, solve every such core:

- **Flux at a junction.** Field lines are closed loops: none can start or end at a junction. So whatever flux arrives must leave: $\Phi = \Phi_1 + \Phi_2$.
- **MMF round each loop.** Apply Ampere's law to the loop through the centre limb and the left limb, and again to the loop through the centre limb and the right limb. The coil's MMF must equal the $H \times l$ used up round **each** loop. So both outer limbs get the **same** MMF, just as two parallel resistors share the same voltage.

```remember
**Kirchhoff's laws hold for magnetic circuits too:**

- **Junction rule ("KCL"):** the flux entering a junction equals the flux leaving it. Central limb flux $\Phi = \Phi_1 + \Phi_2$.
- **Loop rule ("KVL"):** round any closed path, the MMF of the coils equals the sum of $H \times l$ of the parts.
- For two equal outer limbs, each carries half the central flux. The central limb is therefore usually made twice as wide as each outer limb, so that $B$ is the same everywhere.
```

```example MMF for a shell-type core
A shell-type core has a centre limb of length $\given{0.2\ \text{m}}$ and area $\given{8\ \text{cm}^2}$. Each of the two outer paths has length $\given{0.5\ \text{m}}$ and area $\given{4\ \text{cm}^2}$. Take $\given{\mu_r = 1000}$ everywhere. A coil of $\given{400}$ turns on the centre limb must set up $\given{0.8\ \text{mWb}}$ in the centre limb. Find the current.
:::given centre: $l_c = 0.2\ \text{m}$, $A_c = 8 \times 10^{-4}\ \text{m}^2$; each outer: $l_o = 0.5\ \text{m}$, $A_o = 4 \times 10^{-4}\ \text{m}^2$; $\mu_r = 1000$; $N = 400$; $\Phi = 0.8\ \text{mWb}$
:::find the current $I$
:::idea The flux goes up in the middle and splits into two equal streams. Walk along **one** way round, not both.
:::step Flux in each outer limb (equal halves).
$\Phi_o = 0.8 \div 2 = 0.4\ \text{mWb}$
:::step Flux densities.
$B_c = 0.8 \times 10^{-3} \div (8 \times 10^{-4}) = 1\ \text{T}$
$B_o = 0.4 \times 10^{-3} \div (4 \times 10^{-4}) = 1\ \text{T}$
:::step H is the same in both, since B and μ are the same. $\fx{H = B \div (\mu_0 \mu_r)}$
$\mu_0 \mu_r = 12.566 \times 10^{-7} \times 1000 = 1.2566 \times 10^{-3}$
$H = 1 \div (1.2566 \times 10^{-3}) = 796\ \text{A/m}$
:::step MMF for the centre limb.
$796 \times 0.2 = 159\ \text{AT}$
:::step MMF for ONE outer path (the two are in parallel, so they share the same MMF; do not add both).
$796 \times 0.5 = 398\ \text{AT}$
:::step Total MMF round one loop.
$159 + 398 = 557\ \text{AT}$
:::step Current. $\fx{I = F \div N}$
$I = 557 \div 400 = 1.39\ \text{A}$
:::answer $\ans{I \approx 1.39\ \text{A}}$
**Sense check:** adding both outer paths (giving 955 AT) would be the classic mistake, like adding the voltages of two parallel resistors. ✓
:::more **Draw the electric twin:** a battery (NI) in series with one resistor (centre limb), then two equal resistors in parallel. Battery = drop in the centre + drop in **one** of the others.

**Wrong turns**
- 955 AT: both outer limbs counted.
- Full flux in the outer limbs: B = 2 T: impossible, and a good alarm.

**Clever design:** the outer limbs have half the area, as they carry half the flux: so B is the same everywhere and no iron is wasted. In a drawing of a shell-type transformer the middle limb is always twice as wide: now you know why.

**Change one thing:** if one outer limb were missing: all 0.8 mWb must go through the other: 2 T: the iron would be full.
:::remember **Parallel limbs: same mmf, count one only.**
```

## Leakage and fringing

So far all the flux obeyed us and stayed in the iron. Real flux is not so tidy.

![(a) Fringing: flux bulges out at the edges of an air gap. (b) Leakage: some flux closes through the air and misses the second coil](fig:em1-fringing-leakage)

```definition
**Leakage flux** is the part of the flux that does not follow the intended path. For example, in a transformer some flux of the primary coil closes through the air around the coil and never reaches the secondary.

There is no magnetic "insulator" (even air carries flux), so some leakage is always present. Iron cores and coils wound one over the other keep it small.

**Leakage coefficient** = total flux produced ÷ useful flux (always a little more than 1).
```

Why is leakage always there? Air has $\mu_r = 1$, iron has thousands, so the iron path has far less reluctance and takes nearly all the flux. But "far less" is not "zero", and the air path round the coil is short, so a small share always goes that way. Compare with an electric circuit: a copper wire in air carries all the current, because air's conductivity is about $10^{20}$ times smaller. For flux the ratio is only about 1000, so the "insulation" is poor.

```definition
**Fringing** is the bulging outwards of flux lines as they cross an air gap. It makes the effective area of the gap a little **larger** than the iron face, so the gap flux density is a little smaller. Unless told, ignore fringing in calculations.
```

Why does flux bulge? In the gap there is no iron to hold the lines in, and lines push sideways on each other (like a crowd coming out of a narrow door into an open square, they spread). The longer the gap, the more they spread. A common rough rule is to add the gap length to each side of the pole face.

```example Effect of fringing on the gap flux density
A gap of $\given{2\ \text{mm}}$ sits between square pole faces of $\given{4\ \text{cm} \times 4\ \text{cm}}$ that carry $\given{1.6\ \text{mWb}}$. Find B in the gap (a) ignoring fringing, (b) allowing for it by adding the gap length to each side.
:::given $l_g = 2\ \text{mm} = 0.2\ \text{cm}$; face $4\ \text{cm} \times 4\ \text{cm}$; $\Phi = 1.6\ \text{mWb}$
:::find $B$ in the gap, both ways
:::idea At the gap the lines bulge outward: more area for the same flux, so it is thinner.
:::step Face area.
$4 \times 4 = 16\ \text{cm}^2 = 16 \times 10^{-4}\ \text{m}^2$
:::step (a) No fringing. $\fx{B = \Phi \div A}$
$B = 1.6 \times 10^{-3} \div (16 \times 10^{-4}) = 1.0\ \text{T}$
:::step (b) Each side grows by the gap length.
$4 + 0.2 = 4.2\ \text{cm}$
$4.2 \times 4.2 = 17.64\ \text{cm}^2 = 17.64 \times 10^{-4}\ \text{m}^2$
:::step Flux density over the bigger area.
$B = 1.6 \times 10^{-3} \div (17.64 \times 10^{-4})$
$= 1.6 \div 1.764 = 0.907\ \text{T}$
:::answer $\ans{(a)\ 1.0\ \text{T};\ (b)\ \text{about}\ 0.91\ \text{T}}$
**Sense check:** fringing spreads the same flux over about 10 % more area, so B falls by about 10 %. ✓
:::more **Why does it bulge?** Flux lines side by side push each other apart. In iron they stay in, since the iron is so much easier; in the gap nothing holds them.

**Wrong turns**
- Adding the gap length only to one side, or adding it to the **area**.
- 0.2 mm or 2 cm: change 2 mm to **0.2 cm** first.

**What does it change for the ampere-turns?** They fall by 10% too: a wider road is easier. So L becomes a little larger than calculated without fringing.

**When does it matter?** When the gap is not small against the pole: 2 mm at 4 cm: 10%. 0.2 mm: 1%: forget it. 2 cm: the rule itself is no longer good.

**A side effect:** the bulging lines pass across the copper next to the gap and heat it: so windings are kept away from the gap in chokes.
:::remember **Add the gap length to each side.**
```

## How magnetic circuits differ from electric circuits

The analogy is very useful, but it is not perfect. These differences are often asked, and each has a reason:

| Electric circuit | Magnetic circuit |
|---|---|
| Current really flows (electrons move). | Flux does not "flow"; it is only set up. |
| Energy is used all the time a current flows ($I^2R$ loss). | Energy is needed only to **set up** the flux; a steady flux needs no continuous energy (core losses come only when the flux **changes**). |
| Resistance does not depend on the current (at constant temperature). | Reluctance of iron **changes** with the flux (μr changes as iron saturates, lesson 3). |
| Good insulators exist (air, rubber), so current stays in the wire. | No magnetic insulator exists, so leakage flux is always present. |

The second row matters a lot. A coil on an iron core, fed with steady DC, draws power only for the $I^2R$ heat in its **copper**; holding the flux steady in the iron costs nothing. (A permanent magnet holds its flux for years with no supply at all.)

## Summary of this topic

- Ampere's law: $\oint H\,dl = $ current enclosed. For a ring: $Hl = NI$. For parts in series: $\sum H_k l_k = NI$.
- MMF $F = NI$ (AT) drives flux; reluctance $S = \dfrac{l}{\mu_0 \mu_r A}$ (AT/Wb) opposes it; $\Phi = F/S$.
- Series parts: reluctances add; the same flux passes through each. Parallel limbs: fluxes add at a junction, and each parallel branch gets the same MMF.
- A short air gap can need more MMF than a long iron path ("air length" $l_g + l_i/\mu_r$). With ideal iron, only the gap counts.
- Leakage flux is unavoidable (no magnetic insulator); fringing widens the gap area and lowers the gap B a little.

## How the exam asks it

```remember
With ideal iron, the air gap decides everything: double the gap and you need double the MMF for the same flux. Reluctances in series add like resistors. Roughly 800 AT per mm of gap for each tesla.
```

```watchout
- In a parallel (shell) core, take the MMF of the centre limb plus **one** outer path, not both outer paths.
- Use the **same flux** in series parts, but recompute B wherever the area changes.
```

**Typical GATE-style question:** *"In a magnetic circuit with ideal iron and an air gap, if the gap length is doubled, the MMF needed for the same flux…"* **Doubles**.
