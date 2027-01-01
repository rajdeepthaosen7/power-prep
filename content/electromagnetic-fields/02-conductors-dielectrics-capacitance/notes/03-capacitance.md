## The idea: a tank for charge

Pour the same litre of water into a narrow glass and into a wide tub. In the glass the level rises high, in the tub hardly at all. The tub has more **room**.

Charge behaves in the same way. Put a charge $Q$ on a conductor and its potential $V$ rises. $V$ is the level. A conductor that takes a lot of charge for a small rise has a large **capacitance**.

A single conductor has little room, because its own charges push each other away. But bring a second, earthed conductor near it. Opposite charge is pulled to the facing side, and it holds the first charge in place. Now the level drops, and there is room for much more. **Two conductors close to each other, with an insulator between them: this is a capacitor.**

## Capacitance

```definition
**Capacitance** of two conductors with charges $+Q$ and $-Q$ and voltage $V$ between them:
$$C = \frac QV\qquad\text{unit: farad (F)} = \text{coulomb per volt}$$
```

**Why does $C$ not depend on $Q$?** Double the charge. Every bit of field doubles, so the voltage doubles too. The ratio stays. So $C$ depends only on the shape, the size and the insulator.

This also gives the method. $Q$ will cancel at the end, so we may assume any $Q$:

![Four steps for every capacitor: assume Q, find E, find V, divide](fig:em2-cap-steps)

## Standard capacitors

### Parallel plates

Area $A$, gap $d$, charge $\pm Q$.

1. The charge per area is $\rho_s = Q/A$, and $D = \rho_s$.
2. $E = D/\varepsilon = Q/(\varepsilon A)$, the same everywhere in the gap.
3. $V = Ed = Qd/(\varepsilon A)$.
4. Divide: $C = \dfrac{\varepsilon A}{d}$.

**Read it:** a larger plate has more room. A smaller gap means that the two charges hold each other better. A better insulator hides more of the charge.

### Coaxial cable

Inner radius $a$, outer radius $b$, length $L$, charge $\rho_L$ on each metre.

1. Gauss on a cylinder: $E = \dfrac{\rho_L}{2\pi\varepsilon r}$.
2. $V = \displaystyle\int_a^bE\,dr = \frac{\rho_L}{2\pi\varepsilon}\ln\frac ba$.
3. $Q = \rho_LL$, so $C = \dfrac{2\pi\varepsilon L}{\ln(b/a)}$.

The field is not the same everywhere. It is **strongest at the inner conductor**, because there the lines are most crowded: $E_{\max} = \dfrac{V}{a\ln(b/a)}$. The insulation fails there first.

![In a coaxial cable the lines are most crowded at the inner conductor](fig:em2-coax)

### Two spheres, and a sphere alone

1. $E = \dfrac{Q}{4\pi\varepsilon r^2}$ between the spheres.
2. $V = \dfrac{Q}{4\pi\varepsilon}\left(\dfrac1a - \dfrac1b\right)$.
3. $C = \dfrac{4\pi\varepsilon ab}{b - a}$.

For a sphere alone, let $b$ go to infinity: $1/b = 0$, so $C = 4\pi\varepsilon a$. The capacitance of a ball is just its radius times a constant. Even the whole earth ($a = 6370$ km) has only about 0.7 mF. A farad is a very large unit.

### Two wires of a line

Two wires of radius $a$ at spacing $d$, with $+\rho_L$ and $-\rho_L$. Between them both fields point the same way. Each gives $\dfrac{\rho_L}{2\pi\varepsilon}\ln\dfrac da$ (from its own skin to the other wire). Together $V = \dfrac{\rho_L}{\pi\varepsilon}\ln\dfrac da$, so $C = \dfrac{\pi\varepsilon}{\ln(d/a)}$ per metre.

One wire at height $h$ above the earth has its image at distance $2h$. The voltage to earth is **half** the voltage to the image. So $C = \dfrac{2\pi\varepsilon}{\ln(2h/a)}$ per metre.

```formula
| Shape | Capacitance |
|---|---|
| Parallel plates | $C = \dfrac{\varepsilon A}{d}$ |
| Coaxial, $a < b$, length $L$ | $C = \dfrac{2\pi\varepsilon L}{\ln(b/a)}$ |
| Two spheres, $a < b$ | $C = \dfrac{4\pi\varepsilon ab}{b - a}$ |
| One sphere alone | $C = 4\pi\varepsilon a$ |
| Two wires, per metre | $C = \dfrac{\pi\varepsilon}{\ln(d/a)}$ |
| Wire above earth, per metre | $C = \dfrac{2\pi\varepsilon}{\ln(2h/a)}$ |
```

```example Worked example 1: a foil capacitor (APSC type)
Plates of 20 cm² are separated by glass 0.4 cm thick with $\varepsilon_r = 6$. Find $C$.
:::given $\given{A = 20\ \text{cm}^2},\ \given{d = 0.4\ \text{cm}},\ \given{\varepsilon_r = 6}$
:::find $C$
:::idea One formula. The only danger is the units, so go to metres first.
:::step Metres.
$A = 20\times10^{-4}$ m², $d = 4\times10^{-3}$ m
:::step Put in.
$C = 8.85\times10^{-12}\times6\times20\times10^{-4}/(4\times10^{-3})$
:::answer $\ans{C = 26.6\ \text{pF}}$
:::more **In easy units:** $C = 0.0885\,\dfrac{\varepsilon_rA}{d}$ pF with A in cm² and d in **cm**: 0.0885 × 6 × 20/0.4 = 26.6 ✓: learn this form for quick checks.

**Wrong turns**
- $20\times10^{-2}$ for cm²: 2.66 nF.
- Both plates' areas added.

**How large would 1 farad be?** With air and 1 mm: 113 km²: a small town. So real large capacitors use very thin layers (electrolytic: nm), rough surfaces, and high ε.

**n plates stacked:** (n − 1) capacitors in parallel: 11 plates: 266 pF.

**Voltage it stands:** glass 30 kV/mm × 4 mm = 120 kV.

**Edge effect:** field bulges at the rim: real C a few per cent larger.

**Moving plates apart** to double distance: C halves; with the battery off: V doubles; energy doubles: you do work against the attraction. With it on: V stays, Q and energy halve: the energy flows back to the battery.
:::remember **1 cm² = $10^{-4}$ m². 1 mm² = $10^{-6}$ m².**
```

```example Worked example 2: a soap bubble bursts (GATE type)
A charged soap bubble of radius $R$ and very thin wall $t$ is at potential $V$. It collapses into one round drop and loses no charge. Find the potential of the drop.
:::given bubble $\given{R},\ \given{t \ll R},\ \given{V}$
:::find $V'$ of the drop
:::idea Two things stay the same: the charge and the volume of the liquid. A smaller ball has a smaller $C$, so the level must rise.
:::step Charge of the bubble.
$Q = CV = 4\pi\varepsilon_0RV$
:::step Same liquid: thin shell = solid drop of radius $r$.
$4\pi R^2t = \tfrac43\pi r^3$, so $r = (3R^2t)^{1/3}$
:::step Potential of the drop.
$V' = Q/(4\pi\varepsilon_0r) = VR/r$
:::step Put in $r$.
$V' = V\left(\dfrac{R^3}{3R^2t}\right)^{1/3}$
:::answer $\ans{V' = V\left(\dfrac{R}{3t}\right)^{1/3}}$
:::more **A crowd from a big hall pressed into a small room:** the pressure rises.

**Wrong turns**
- Energy or potential taken as constant.
- $4\pi R^2t = 4\pi r^2t$.
- Cube root forgotten.

**Energy:** $\frac12QV$: rises by the same factor: 19 times: where does it come from? From the surface tension of the bubble which pulls it together.

**The usual sister question:** n equal small drops at V join into one: radius × $n^{1/3}$, charge × n: $V' = n^{2/3}V$: 27 drops: 9 times; field × $n^{1/3}$: 3 times; energy × $n^{5/3}$. Ask it to yourself: the thinking is the same: two things are kept: charge and volume.

**Numbers here:** $\left(\dfrac{0.02}{3\times10^{-6}}\right)^{1/3} = 6667^{1/3} = 18.8$ ✓.

**Can the drop hold it?** Radius 1.06 mm: at 1 kV before: 18.8 kV: field 17 MV/m: above 3: it would spray.
:::remember **Same charge, smaller ball, higher potential.** For $R = 2$ cm and $t = 1\ \mu$m the potential rises about 19 times.
```

## Energy stored

Charging is work. The first bit of charge moves to an empty plate and costs nothing. The next bit is pushed back by what is already there. The last bit has to climb the full voltage $V$. So on average a charge climbs $V/2$, and the work is $Q\times V/2$.

![The voltage grows with the charge, so the work is the triangle under the line](fig:em2-energy)

```formula
$$W = \tfrac12QV = \tfrac12CV^2 = \frac{Q^2}{2C}$$
Energy in each m³ of field: $w = \tfrac12\varepsilon E^2 = \tfrac12DE$ (J/m³)
```

**Where is this energy?** Put $C = \varepsilon A/d$ and $V = Ed$ into $\frac12CV^2$. It becomes $\frac12\varepsilon E^2\times Ad$. And $Ad$ is just the volume of the gap. So the energy sits in the **field**, $\frac12\varepsilon E^2$ in each cubic metre.

```example Worked example 3: energy in a small capacitor (APGCL 2023)
Plates of 100 mm² are 0.1 mm apart in air, with 100 V. Find the stored energy.
:::given $\given{A = 100\ \text{mm}^2},\ \given{d = 0.1\ \text{mm}},\ \given{V = 100\ \text{V}}$
:::find $W$
:::idea First $C$, then $\frac12CV^2$. Metres first.
:::step Metres.
$A = 10^{-4}$ m², $d = 10^{-4}$ m
:::step Capacitance. The two $10^{-4}$ cancel.
$C = 8.85\times10^{-12}$ F
:::step Energy.
$W = \tfrac12\times8.85\times10^{-12}\times100^2$
:::answer $\ans{W = 4.425\times10^{-8}\ \text{J} = 44.25\ \text{nJ}}$
:::more **Make the numbers kind:** $10^{-4}/10^{-4}$: C is just ε₀: examiners choose it so.

**Wrong turns**
- mm² → $10^{-3}$ m².
- ½ forgotten: 88.5 nJ.
- V instead of V².

**By energy density:** $\frac12\varepsilon_0E^2$ with E = 10⁶ V/m: 4.425 J/m³ × volume $10^{-8}$ m³ ✓ the same.

**Force between the plates:** energy ÷ distance: 44.25 nJ/0.1 mm = 0.44 mN: attraction: also asked: $F = \dfrac{\varepsilon_0AE^2}{2}$ ✓.

**How little is it?** A phone battery holds $4\times10^4$ J: a million million times more. The largest energy per volume that air allows (3 MV/m): 40 J/m³; the magnetic field at 1 T: 400 000 J/m³: that is why motors are built magnetic and not electric: a beautiful exam and interview answer.

**With a slab ε_r = 5 and the battery on:** 221 nJ.
:::remember **C = εA/d, then W = ½CV².**
```

### Pull the plates apart: two different stories

This is asked often, and it is easy if you first ask one question: **is the battery still connected?**

| | Battery removed: $Q$ stays | Battery connected: $V$ stays |
|---|---|---|
| gap $d$ becomes $2d$ | $C$ is half | $C$ is half |
| voltage | $V = Q/C$ **doubles** | same |
| charge | same | $Q = CV$ is **half** |
| field $E$ | same ($Q/\varepsilon A$) | half ($V/d$) |
| energy | $Q^2/2C$ **doubles** | $\frac12CV^2$ is **half** |

In the first case you pull against the attraction, and your work goes into the field. In the second case charge flows back into the battery.

**The pull between the plates.** Pull one plate a small distance $x$ with the charge fixed. The new space $Ax$ is filled with field, so your work is $\frac12\varepsilon E^2\times Ax$. Work is force times distance, so

$$F = \tfrac12\varepsilon E^2A = \frac{Q^2}{2\varepsilon A}$$

It always pulls the plates together, for AC and DC, because $E$ is squared. This force moves the pointer of an electrostatic voltmeter.

```example Worked example 4: sliding in a slab
An air capacitor of 100 pF is charged to 200 V and the battery is removed. A slab with $\varepsilon_r = 4$ is pushed in and fills the gap. Find the new voltage and energy.
:::given $\given{C_0 = 100\ \text{pF}},\ \given{V_0 = 200\ \text{V}},\ \given{\varepsilon_r = 4}$, battery removed
:::find $V$, $W$
:::idea No battery, so $Q$ cannot change. Begin with $Q$.
:::step The charge.
$Q = 100\times10^{-12}\times200 = 20$ nC
:::step New capacitance and voltage.
$C = 400$ pF, $V = 20\times10^{-9}/400\times10^{-12} = 50$ V
:::step Energy before and after.
$2\ \mu$J before, $\tfrac12\times20\times10^{-9}\times50 = 0.5\ \mu$J after
:::answer $\ans{V = 50\ \text{V},\ W = 0.5\ \mu\text{J}}$
:::more **A gummy band pulls the slab in:** the field wants to be where it has it easier.

**Wrong turns**
- V stays 200: battery on.
- Energy × 4: also battery on: 8 µJ.

**Both cases side by side** (ε_r = 4)

| | battery off | battery on |
|---|---|---|
| Q | same | × 4 |
| V | ÷ 4 | same |
| E | ÷ 4 | same |
| C | × 4 | × 4 |
| W | ÷ 4 | × 4 |

Learn the two fixed ones; the others follow from Q = CV.

**With the battery on:** it gives ΔQ·V = 60 nC × 200 = 12 µJ; 6 stay in the field, 6 do the work of pulling in ✓: again half and half.

**Pulling it out again** with the battery off: you do 1.5 µJ of work.

**A metal slab of half the gap:** C doubles: V = 100 V.

**In both cases the slab is pulled in:** a favourite true/false item.
:::remember **Battery off: Q stays. Battery on: V stays.** The lost 1.5 µJ pulled the slab in.
```

## Capacitors with more than one dielectric

Only one question matters: **does a field line pass through both materials, or only one?**

![Layers one behind the other are in series; blocks side by side are in parallel](fig:em2-series-parallel)

**One behind the other: series.** A line leaves the plate, crosses material 1 and then material 2. No charge sits at the border, so $D$ is the same in both. The voltages add. So these are two capacitors in series, and $E$ is larger where $\varepsilon$ is smaller.

$$\frac1C = \frac{1}{C_1} + \frac{1}{C_2} \quad\Rightarrow\quad C = \frac{\varepsilon_0A}{\dfrac{d_1}{\varepsilon_{r1}} + \dfrac{d_2}{\varepsilon_{r2}}}$$

A useful way to see it: a layer of thickness $d_1$ with $\varepsilon_{r1}$ counts like $d_1/\varepsilon_{r1}$ of air. Add these "air thicknesses".

**Side by side: parallel.** Each material touches both plates. Both have the same $V$ and the same $E$. The charges add, so $C = C_1 + C_2$.

```remember
- **Across the gap, layers:** series, same $D$. $C = \dfrac{\varepsilon_0A}{\sum d_i/\varepsilon_{ri}}$
- **Side by side:** parallel, same $E$. $C = \dfrac{\varepsilon_0}{d}\sum A_i\varepsilon_{ri}$
- **Slab of thickness $t$ in an air gap $d$:** $C = \dfrac{\varepsilon_0A}{d - t + t/\varepsilon_r}$. A **metal** slab: $C = \dfrac{\varepsilon_0A}{d - t}$ (metal has no field in it, so the gap is simply shorter).
- **Round capacitors:** rings are series, slices of cake are parallel.
```

```example Worked example 5: half the gap filled (GATE 2014)
An air capacitor has $C_0$. Half of its gap thickness is filled with a dielectric $\varepsilon_r$. Find the new capacitance.
:::given $\given{C_0 = \varepsilon_0A/d},\ \given{\text{half the thickness filled}}$
:::find $C$
:::idea A line passes first the air, then the slab. Series. Use air thickness.
:::step Air thickness of the two halves.
$\dfrac d2 + \dfrac{d}{2\varepsilon_r} = \dfrac d2\cdot\dfrac{\varepsilon_r + 1}{\varepsilon_r}$
:::step $C$ goes with one over this thickness.
$C = C_0\times d\div\left(\dfrac d2\cdot\dfrac{\varepsilon_r + 1}{\varepsilon_r}\right)$
:::answer $\ans{C = \dfrac{2\varepsilon_r}{1 + \varepsilon_r}C_0}$
:::more **Air counts fully, glass only a part:** 1 mm of ε_r = 5 is as good as 0.2 mm of air: "air thickness". With this one idea all layer questions are one line.

**Wrong turns**
- $\dfrac{1 + \varepsilon_r}{2}C_0$: half of the **area** filled: parallel: the twin question: always in the options. Compare for ε_r = 4: 1.6 (thickness) and 2.5 (area).
- $2C_0 + 2\varepsilon_rC_0$.

**Does the place matter?** In the middle or at a plate: the same: only the thickness counts.

**A thin slab of thickness t:** $C = \dfrac{\varepsilon_0A}{d - t + t/\varepsilon_r}$. Metal: $\dfrac{\varepsilon_0A}{d - t}$.

**Fields:** in the air ε_r times that of the slab: voltage share: air $\dfrac{\varepsilon_r}{\varepsilon_r + 1}$: with 4: 80% in the air: so a half-filled gap is more dangerous than an empty one: 1.6 times the old field in the air: a practical surprise.
:::remember **Check with a very large $\varepsilon_r$: the slab is like metal, half the gap is left, so $C = 2C_0$. The formula gives 2. Good.**
```

```example Worked example 6: three layers (GATE 2014)
The outer layers ($\varepsilon_1$) are $d/4$ thick each, the middle slab ($\varepsilon_2$) is $d/2$. With 10 V applied, each outer layer has 2 V. Find $\varepsilon_1 : \varepsilon_2$.
:::given $\given{V = 10},\ \given{2\ \text{V in each outer layer}}$
:::find $\varepsilon_1 : \varepsilon_2$
:::idea Layers, so $D$ is the same: $\varepsilon_1E_1 = \varepsilon_2E_2$. Find each $E$ from voltage over thickness.
:::step Voltage left for the middle.
$10 - 2 - 2 = 6$ V
:::step The fields.
$E_1 = 2/(d/4) = 8/d$ and $E_2 = 6/(d/2) = 12/d$
:::step Same $D$.
$\varepsilon_1/\varepsilon_2 = E_2/E_1 = 12/8$
:::answer $\ans{\varepsilon_1 : \varepsilon_2 = 3 : 2}$
:::more **Volts per metre, then volts per metre times ε.**

**Wrong turns**
- 2 : 6 = 1 : 3: thickness forgotten.
- 2 : 3: turned round: high ε ↔ low field.
- 10 − 2 = 8 V in the middle: two outer layers.

**By capacitors:** series: same Q: $C_1V_1 = C_2V_2$: $\dfrac{\varepsilon_1}{d/4}\cdot2 = \dfrac{\varepsilon_2}{d/2}\cdot6$: $8\varepsilon_1 = 12\varepsilon_2$ ✓.

**If the order were changed** (both outer layers together): nothing changes: only total thickness of each material counts: outer material d/2 with 4 V, inner d/2 with 6 V: ε₁ : ε₂ = 6 : 4 ✓: shortest way!

**Charge without knowing A?** Not possible; ratio only.

**With dc for a long time** the conductivities decide, not ε: voltage shares then follow $\dfrac{d}{\sigma}$: a known trap with "steady dc" in the text: with leakage: $\sigma_1E_1 = \sigma_2E_2$, and free charge gathers at the borders.
:::remember **E is volts divided by thickness. Then ε₁E₁ = ε₂E₂.**
```

```example Worked example 7: a slice of the cake (GATE 2019)
In a coaxial capacitor with $\varepsilon_{r1} = 2$ a quarter (a 90° slice, full length) is replaced by $\varepsilon_{r2}$. The capacitance doubles. Find $\varepsilon_{r2}$.
:::given $\given{\varepsilon_{r1} = 2},\ \given{\text{90° of 360°}},\ \given{C' = 2C}$
:::find $\varepsilon_{r2}$
:::idea A line goes straight from the inner to the outer wall and stays in its slice. So slices are parallel, and we may take the average $\varepsilon_r$ by angle.
:::step Average $\varepsilon_r$.
$\tfrac34\times2 + \tfrac14\varepsilon_{r2} = 1.5 + \varepsilon_{r2}/4$
:::step It must be twice the old one.
$1.5 + \varepsilon_{r2}/4 = 4$
:::answer $\ans{\varepsilon_{r2} = 10}$
:::more **Slices of cake stand side by side,** onion rings one behind the other.

**Wrong turns**
- $\frac14\varepsilon_2 = 2$: 8: the ¾ that stays forgotten.
- Series formula.
- Doubling only the slice: 4.

**Check:** (3 × 2 + 10)/4 = 4 ✓ = 2 × 2.

**When rings?** If the material changes with **radius**: series: $\dfrac{1}{C} = \sum\dfrac{\ln(r_{k+1}/r_k)}{2\pi\varepsilon_kl}$. When slices or lengths? parallel.

**In a slice border the field is along the border:** E the same on both sides ✓: so the potential is still $\ln r$: nothing else changes. D is larger in the slice: more charge sits there: density 5 : 1.

**Half filled with oil** (tank level meter): a coaxial tube standing in a tank: length h in oil: $C = \dfrac{2\pi\varepsilon_0}{\ln(b/a)}[\varepsilon_rh + (H - h)]$: linear in h: a real transducer, asked in the measurements part.
:::remember **Follow one field line. It tells you series or parallel.**
```

```example Worked example 8: three plates, two gaps (APSC 2025 type)
Three plates of area $A$ stand in a row with gaps $d_1$ (filled with $K_1$) and $d_2$ (filled with $K_2$). Find the capacitance between the two outer plates.
:::given $\given{A},\ \given{d_1, K_1},\ \given{d_2, K_2}$
:::find $C$
:::idea A line goes from plate 1 to plate 2, and a new one from plate 2 to plate 3. The middle plate only joins them. So it is series, and a thin middle plate changes nothing.
:::step Add the air thicknesses.
$d_1/K_1 + d_2/K_2$
:::step Put in.
$C = \varepsilon_0A/(d_1/K_1 + d_2/K_2)$
:::answer $\ans{C = \dfrac{\varepsilon_0A}{d_1/K_1 + d_2/K_2}}$
:::more **Middle plate as a railway station between two lines:** you change trains, but the way is one after the other.

**Wrong turns**
- Parallel, since there are three plates.
- A thick middle plate: then subtract its thickness.

**With numbers:** A = 100 cm², d₁ = d₂ = 1 mm, K = 2 and 4: air thickness 0.5 + 0.25 = 0.75 mm: 118 pF.

**Voltage shares:** as the air thicknesses: 2 : 1: with 90 V: 60 and 30 V.

**If the middle plate is earthed** and both outer ones carry a voltage: two separate capacitors.

**If the outer plates are joined:** C₁ + C₂ = 177 + 354 = 531 pF: from the middle plate lines go to both sides: this is how multilayer capacitors get their size.

**General way for any plate puzzle:** give a letter to each plate; write the pairs that face each other; then draw them as capacitors between the letters. With five plates and wires crossing, this is the only safe way.
:::remember **If instead the two outer plates are joined together, the two gaps are parallel and you add $C_1 + C_2$.**
```

## Capacitance and breakdown

How much charge can a capacitor hold? As much as the insulator allows. The field may reach the dielectric strength $E_b$ and no more. With $Q = DA = \varepsilon EA$:

$$Q_{\max} = \varepsilon E_bA, \qquad V_{\max} = E_bd$$

**The gap is not in $Q_{\max}$.** A thinner gap gives more $C$ but stands less voltage, and the two effects cancel. More charge needs more **area**. The largest energy is $\frac12\varepsilon E_b^2$ for each m³ of insulator.

```example Worked example 9: the largest charge (GATE 2008, APGCL 2023)
A polymer has $\varepsilon_r = 2.26$ and a strength of 50 kV/cm. The plates are 20 cm by 40 cm. Find the largest charge.
:::given $\given{\varepsilon_r = 2.26},\ \given{E_b = 50\ \text{kV/cm}},\ \given{A = 0.2\times0.4\ \text{m}^2}$
:::find $Q_{\max}$
:::idea The gap is not given, and it is not needed. $Q = \varepsilon E_bA$.
:::step Strength in V/m.
$50\times10^3/10^{-2} = 5\times10^6$ V/m
:::step Multiply.
$8.85\times10^{-12}\times2.26\times5\times10^6\times0.08$
:::answer $\ans{Q_{\max} = 8\times10^{-6}\ \text{C} = 8\ \mu\text{C}}$
:::more **How many people fit in front of a wall?** Depends only on its length, not on how far the opposite wall is.

**Wrong turns**
- V = E·d with a guessed d.
- 50 kV/cm = 50 000 V/m.
- ε_r forgotten: 3.5 µC.

**Why does the gap cancel?** $Q = CV = \dfrac{\varepsilon A}{d}\cdot Ed$ ✓.

**Largest energy:** $\frac12\varepsilon E^2$ × volume: here d counts: with 1 mm: 80 cm³: $\frac12\times2\times10^{-11}\times2.5\times10^{13}\times8\times10^{-5} = 0.02$ J.

**Charge density:** 100 µC/m²: for air at 3 MV/m only 26.6 µC/m²: no surface in normal air can hold more: useful for Van de Graaff and all static questions.

**For a ball in air:** $Q_{max} = 4\pi\varepsilon_0R^2E$: R = 10 cm: 3.3 µC.

**With a safety factor of 2:** 4 µC.

**The number** $\varepsilon_0\varepsilon_r = 2\times10^{-11}$: chosen on purpose: all else are powers of ten.
:::remember **Q = εEA. The gap cancels.** 1 kV/cm = $10^5$ V/m.
```

```example Worked example 10: which layer fails first?
Two layers of 5 mm each: A has $\varepsilon_r = 2$ and strength 10 kV/mm, B has $\varepsilon_r = 5$ and strength 6 kV/mm. What is the largest voltage?
:::given $\given{d_A = d_B = 5\ \text{mm}},\ \given{\varepsilon_{rA} = 2, E_{bA} = 10},\ \given{\varepsilon_{rB} = 5, E_{bB} = 6}$
:::find $V_{\max}$
:::idea $D$ is the same, so $2E_A = 5E_B$. Raise the voltage in your mind and see which layer reaches its limit first.
:::step Suppose A is at its limit.
$E_A = 10$, so $E_B = 2\times10/5 = 4$ kV/mm, below 6. B is safe.
:::step So A decides. Add the voltages.
$V = 10\times5 + 4\times5 = 70$ kV
:::answer $\ans{V_{\max} = 70\ \text{kV}}$
:::more **Two rowers in one boat:** the race is over when the first one gives up.

**Wrong turns**
- 10 × 5 + 6 × 5 = 80: both at their limit at the same time.
- B is weaker (6 < 10), so B decides: the load is shared unevenly: A gets 2.5 times the field.

**Rule:** $\varepsilon_rE_b$: 20 and 30: A first ✓. The largest D is 20ε₀.

**After A has broken:** all 70 kV stand on B: 14 kV/mm: it breaks too: at once. So one weak layer means the end of all.

**Compare with A alone, 10 mm:** 100 kV; B alone: 60 kV. The mixture 70: adding "better" ε does not help the voltage.

**How should one mix?** So that $\varepsilon_rE_b$ is equal for both: then each is used fully. The same condition as grading in cables ✓.

**With air as one layer:** ε_rE_b = 3: always the weakest: remove every air film: varnish and oil in transformers do just this.
:::remember **Compare $\varepsilon_rE_b$ of the layers. The smallest one fails first.** Here 20 for A, 30 for B.
```

## The reason behind each result

```remember
- **$C = \varepsilon A/d$:** more area is more room; a near plate and a leaning insulator hold the charge back.
- **ln in round capacitors:** the field falls as $1/r$, and the sum of $1/r$ is a logarithm.
- **½ in the energy:** the voltage grows from 0 to $V$, so the average is half.
- **Series or parallel:** follow one field line.
- **Battery off:** $Q$ stays. **Battery on:** $V$ stays.
- **Gap not in $Q_{\max}$:** $Q = \varepsilon EA$, and $E$ is the limit.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $C$ goes with area, with $\varepsilon_r$, and with one over the gap.
- $W = \tfrac12CV^2$; energy density $\tfrac12\varepsilon E^2$.
- Isolated sphere $4\pi\varepsilon_0R$; coaxial $2\pi\varepsilon L/\ln(b/a)$.
- Layers in series: $C = \varepsilon_0A/(d_1/K_1 + d_2/K_2)$.
```

### What GATE asks

```remember
- Partly filled plates and coaxial capacitors: series or parallel?
- Voltage or field in each layer.
- Largest charge or voltage before breakdown.
- What changes when the gap or the slab changes, with and without battery.
- Same charge on a new shape (bubble and drop).
```

**Typical GATE-style question:** If the plate separation of a parallel-plate capacitor is halved and its area doubled, its capacitance becomes (A) the same (B) double (C) four times (D) half. Answer: (C)
