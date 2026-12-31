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
