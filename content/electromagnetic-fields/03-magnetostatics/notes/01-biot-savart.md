## The idea: a needle that turned

For centuries electricity and magnetism were two different things. Rubbed amber pulled bits of paper. A lodestone pulled iron. Nobody saw a link.

In 1820 Oersted was giving a lecture. A compass lay by chance near a wire. When he switched on the current, **the needle turned**. And it did something strange: it did not point to the wire or away from it. It stood **across** the wire. When he moved the compass round the wire, the needle showed a **circle**.

So the first lesson of this chapter is in this one experiment: **a current makes a magnetic field, and the field runs in circles round the current.** A charge at rest makes no such field. Only a **moving** charge does.

![Compass needles round a wire show circles](fig:em3-oersted)

## Currents make magnetic fields

Now the current is steady (DC), so its field does not change with time. The study of such fields is **magnetostatics**. Again we need two arrows, just as we needed $\vec E$ and $\vec D$:

```definition
- $\vec H$, the **magnetic field intensity**, in A/m. It tells what the current **does**: it depends only on the currents.
- $\vec B$, the **magnetic flux density**, in tesla (Wb/m²). It tells what comes **out** in the material, and it is $\vec B$ that pushes on moving charges.
- $\vec B = \mu\vec H = \mu_0\mu_r\vec H$, with $\mu_0 = 4\pi\times10^{-7}$ H/m. $\mu_r$ is 1 for air and thousands for iron.
- **Current density** $\vec J$ in A/m²: $I = \int\vec J\cdot d\vec S$.
```

**Why does iron give more $B$ for the same $H$?** Every atom of iron is a tiny magnet, because electrons spin and circle in it. Without a field these little magnets point in all directions and cancel. The field $H$ of our current turns them into line, and then they all add their own field.

| Electric | Magnetic |
|---|---|
| charge makes $\vec D$ | current makes $\vec H$ |
| $\vec D = \varepsilon\vec E$ | $\vec B = \mu\vec H$ |
| $\vec E$ pushes charges | $\vec B$ pushes **moving** charges |
| lines begin and end on charges | lines are closed loops |

## The Biot-Savart law

We want the field of a wire of any shape. We do as with charges: cut it into small pieces $I\,d\vec l$, find the field of one piece, and add. Biot and Savart measured carefully and found three things for one piece:

1. It falls with the square of the distance: $1/R^2$. The influence spreads over a ball, as with Coulomb.
2. It depends on the angle. A point **beside** the piece gets the most. A point straight **ahead**, in line with the current, gets nothing. So there is a factor $\sin\theta$.
3. It points **across**: square to the current and square to the line to the point.

"Size with $\sin\theta$, direction square to both": that is exactly a **cross product**. So all three facts fit into one line:

```formula
$$d\vec H = \frac{I\,d\vec l\times\vec a_R}{4\pi R^2}$$
$\vec a_R$ is the unit vector **from the piece to the point**, $R$ the distance.
```

![A small piece of current gives a field square to the piece and to the line R](fig:em3-biot)

```remember
**Right-hand rule:** hold the wire with the thumb along the current. The curled fingers show the direction of $\vec H$.
```

## Standard results

### A straight wire

A point is at the distance $\rho$ from a straight wire. Take a piece $dz$ of the wire. Let $\alpha$ be the angle between $\rho$ and the line to the piece. Then $R = \rho/\cos\alpha$ and $z = \rho\tan\alpha$, so $dz = \rho\,d\alpha/\cos^2\alpha$. The factor $\sin\theta$ is $\cos\alpha$. Put all in:

$$dH = \frac{I\,dz\cos\alpha}{4\pi R^2} = \frac{I}{4\pi\rho}\cos\alpha\,d\alpha$$

All the squares have cancelled. Add from the lower end $\alpha_1$ to the upper end $\alpha_2$:

$$H = \frac{I}{4\pi\rho}(\sin\alpha_2 - \sin\alpha_1)$$

![The angles are measured from the shortest line to the wire](fig:em3-finite)

**An endless wire:** from $-90^\circ$ to $+90^\circ$ gives $1 - (-1) = 2$, so $H = \dfrac{I}{2\pi\rho}$.

Notice the $1/\rho$ and not $1/\rho^2$: if you go away, each piece gets weaker, but you also see more of the wire "from the side". It is the same story as the line charge.

### A round loop

At the **centre**, every piece is at the same distance $a$ and stands square to the radius, so $\sin\theta = 1$. All pieces push the same way. Adding them only means adding the length: $H = \dfrac{I\times2\pi a}{4\pi a^2} = \dfrac{I}{2a}$.

**On the axis**, at height $h$: the distance is $\sqrt{a^2 + h^2}$. Each piece gives a slanted arrow. The slanted parts cancel in pairs, and only the part along the axis stays, with the factor $\dfrac{a}{\sqrt{a^2 + h^2}}$. So

$$H = \frac{I\,2\pi a}{4\pi(a^2 + h^2)}\cdot\frac{a}{\sqrt{a^2 + h^2}} = \frac{Ia^2}{2(a^2 + h^2)^{3/2}}$$

Put $h = 0$ and you are back at $I/2a$. Good.

```formula
| Current | $H$ |
|---|---|
| Endless straight wire, distance $\rho$ | $\dfrac{I}{2\pi\rho}$ |
| Straight piece, end angles $\alpha_1, \alpha_2$ | $\dfrac{I}{4\pi\rho}(\sin\alpha_2 - \sin\alpha_1)$ |
| Centre of a round loop, radius $a$ | $\dfrac{I}{2a}$ |
| On its axis, height $h$ | $\dfrac{Ia^2}{2(a^2 + h^2)^{3/2}}$ |
| Long solenoid, $n$ turns per metre | $nI$ inside |
| Endless sheet, $K$ A/m | $\dfrac K2$ on each side |
```

(The last two come in one line from Ampère's law, in the next lesson.)

```example Worked example 1: near a long wire
A long wire carries 10 A. Find $H$ and $B$ at 5 cm in air.
:::given $\given{I = 10\ \text{A}},\ \given{\rho = 0.05\ \text{m}}$
:::find $H$, $B$
:::idea The current is spread over the circle round the wire. The bigger the circle, the weaker the field.
:::step Length of the circle.
$2\pi\times0.05 = 0.314$ m
:::step Current divided by circle.
$H = 10/0.314 = 31.8$ A/m
:::step In air multiply by $\mu_0$.
$B = 4\pi\times10^{-7}\times31.8 = 4\times10^{-5}$ T
:::answer $\ans{H = 31.8\ \text{A/m},\quad B = 40\ \mu\text{T}}$, about as strong as the field of the earth
:::more **Butter on a ring of bread:** the same amount, spread over a longer ring, gets thinner.

**Wrong turns**
- Area of the circle: πρ²: 1/ρ² is the law for a **point** charge or a short piece.
- 5 put in for metres.
- H given in tesla.

**Head form:** B in µT = 0.2 × I/ρ: 0.2 × 10/0.05 = 40 ✓. For 1000 A at 10 m: 20 µT: under a big power line: half the earth's field; limit for the public 100 µT.

**Inside the wire** (radius a): grows evenly from 0: H = Iρ/2πa²; greatest at the surface.

**Is direction clear?** Right hand: thumb = current, fingers = field.

**Finite wire** seen under ±45°: 0.707 of it.

**In iron with μ_r = 1000** around the wire: H the same, B a thousand times: 40 mT: current transformer: a ring core around the bar.
:::remember **In air: $B = \dfrac{2\times10^{-7}I}{\rho}$.** No π and no calculator needed.
```

```example Worked example 2: centre of a hexagon (GATE 2017)
A wire is bent into a regular hexagon of side 1 m and carries 1 A. Find $B$ at the centre, in µT.
:::given $\given{\text{side} = 1\ \text{m}},\ \given{I = 1\ \text{A}}$
:::find $B$
:::idea Six equal straight pieces, and all push the same way. Find one and multiply by 6.
:::step Distance from the centre to a side. The triangle is equilateral.
$\rho = \sqrt3/2 = 0.866$ m
:::step The ends of a side are seen at $\pm30^\circ$.
$\sin30^\circ - \sin(-30^\circ) = 1$
:::step One side, in air: $B = \dfrac{\mu_0I}{4\pi\rho}\times1$.
$10^{-7}/0.866 = 1.155\times10^{-7}$ T
:::step Six sides.
$6\times1.155\times10^{-7} = 6.93\times10^{-7}$
:::answer $\ans{B = 0.69\ \mu\text{T}}$
:::more **Six lamps around a table, all shining to the middle:** add six equal shares.

**Wrong turns**
- Distance 1 m (to the corner) instead of 0.866 to the side.
- 1 A long-wire formula six times: 2 × 10⁻⁷/0.866 × 6 = 1.39: double: the sides are finite: factor sin 30° = ½.
- π put in twice.

**Other shapes, side a, I**

| shape | B at the centre |
|---|---|
| square | 2√2 µ₀I/πa |
| triangle | 9µ₀I/2πa |
| hexagon | √3 µ₀I/πa |
| circle radius R | µ₀I/2R |

**Check with a circle:** radius between 0.866 and 1: 0.628 to 0.726 µT: 0.693 lies in between ✓: the best quick test.

**With more and more sides** the formula becomes the circle's: n sin(π/n) → π.

**N turns:** times N: a coil for a compass (tangent galvanometer).
:::remember **For any regular polygon: $n$ sides, half angle $180^\circ/n$, $B = n\cdot\dfrac{\mu_0I}{4\pi\rho}\cdot2\sin\dfrac{180^\circ}{n}$.** For a square the half angle is 45°.
```

## Two parallel wires

Use the right-hand rule on each wire, and look at the point between them.

![Same direction: the fields cancel in the middle. Opposite: they add](fig:em3-two-wires)

- **Same direction:** between them one field points up and the other down. In the middle they **cancel**. Outside they add.
- **Opposite directions** (go and return): between them both point the same way. They **add**. This is why the space between the two wires of a line is full of flux.

**Do they pull or push?** Wire 1 makes $B = \dfrac{\mu_0I_1}{2\pi d}$ at wire 2, and wire 2 feels the force $BI_2l$. With currents in the same direction the force is towards wire 1. A nice way to keep it: field lines behave like rubber bands. Same direction: the lines go round **both** wires and pull them together. Opposite: the lines are crowded **between** the wires and push them apart.

```remember
- **Same direction:** cancel in the middle, wires **attract**.
- **Opposite:** add in the middle, $H = \dfrac{2I}{\pi d}$ (at $d/2$ from each), wires **repel**.
- Force per metre: $\dfrac Fl = \dfrac{\mu_0I_1I_2}{2\pi d} = \dfrac{2\times10^{-7}I_1I_2}{d}$.
```

In electricity equal charges repel. Here equal currents **attract**. Don't mix them.

```example Worked example 3: midway between go and return
Two long wires are 10 cm apart and carry 5 A in opposite directions. Find $H$ in the middle.
:::given $\given{I = 5\ \text{A}},\ \given{d = 0.1\ \text{m}}$
:::find $H$
:::idea Opposite currents: both fields point the same way in the middle. So twice one wire.
:::step One wire at 0.05 m.
$5/(2\pi\times0.05) = 15.9$ A/m
:::step Double it.
$31.8$ A/m
:::answer $\ans{H = 31.8\ \text{A/m}}$. With the same direction it would be 0.
:::more **Two people walk past you on both sides in opposite directions:** you are turned the same way by both.

**Wrong turns**
- 0: this belongs to equal directions.
- d = 0.1 as distance of each.
- 5/(2π × 0.1) × 2 = 15.9.

**Anywhere on the connecting line** at x from the first: I/2π(1/x + 1/(d − x)): smallest just in the middle! Near the wires it grows.

**Outside, on the same line:** the difference: 1/x − 1/(x + d): falls quickly, as 1/x²: therefore go and return wires close together disturb little: twisted pair: the reason for twisting.

**Force between them:** 2 × 10⁻⁷ × 25/0.1 = 50 µN/m: pushes apart.

**If the currents were 5 and 3 A** opposite: (5 + 3)/(2π × 0.05) = 25.5.

**Flux between the wires** gives the inductance: topic 5: same picture.
:::remember **Opposite: add in the middle. Same way: cancel.**
```

```example Worked example 4: outside both wires (GATE 2015)
Two long wires at $y = \pm L/2$ in the plane $z = 0$ both carry $I$ in the $-x$ direction. Find $\vec B$ at $(0, L, 0)$.
:::given $\given{y = \pm L/2},\ \given{I\ \text{along}\ -x}$
:::find $\vec B$ at $y = L$
:::idea The point lies on the same side of both wires, so both fields point the same way. First the direction, then the sizes.
:::step Direction: current × direction to the point.
$(-\vec a_x)\times\vec a_y = -\vec a_z$
:::step The two distances.
$L - \tfrac L2 = \tfrac L2$ and $L + \tfrac L2 = \tfrac{3L}{2}$
:::step Add the sizes.
$\dfrac{\mu_0I}{2\pi}\left(\dfrac2L + \dfrac{2}{3L}\right) = \dfrac{\mu_0I}{2\pi}\cdot\dfrac{8}{3L}$
:::answer $\ans{\vec B = -\dfrac{4\mu_0I}{3\pi L}\,\vec a_z}$
:::more **Two bonfires on the same side:** you feel both from the same direction, the farther one less.

**Wrong turns**
- Difference 2/L − 2/3L: as if between.
- +a_z.
- Distances L and 2L.

**Test of the direction by hand:** current to −x, point above (y larger): thumb to −x, then the fingers at a point above the wire go to −z ✓ (from +x current they would be +z).

**At y = 0:** both cancel. At y = −L: the same size, +z.

**Numbers:** L = 1 m, I = 1 A: 0.533 µT.

**Far away** (y ≫ L): like one wire with 2I: at y = L that would be 2/L against 8/3L: 25% less: the nearer wire counts more than it "loses" by the farther.

**With opposite currents:** 2/L − 2/3L = 4/3L: half of it.

**GATE's four options** differ only in the sign and in 4/3 against 2/3: so direction **and** distance must be right.
:::remember **Direction by $\vec a_{\text{current}}\times\vec a_{\text{to point}}$. It is quicker and safer than turning your hand.**
```

```example Worked example 5: two crossed wires (GATE 2014)
A long wire on the $x$ axis carries 4 A along $+x$. Another on the $y$ axis carries 2 A along $+y$. Find $B$ at $(2, 1, 0)$ m.
:::given $\given{4\ \text{A along}\ x},\ \given{2\ \text{A along}\ y},\ \given{(2, 1, 0)}$
:::find $B$
:::idea For the wire on the $x$ axis the distance is $y$. For the wire on the $y$ axis it is $x$.
:::step Wire 1: distance 1 m, direction $\vec a_x\times\vec a_y = +\vec a_z$.
$2\times10^{-7}\times4/1 = 8\times10^{-7}$, upwards
:::step Wire 2: distance 2 m, direction $\vec a_y\times\vec a_x = -\vec a_z$.
$2\times10^{-7}\times2/2 = 2\times10^{-7}$, downwards
:::step Subtract.
$6\times10^{-7}$ T
:::answer $\ans{B = 0.6\ \mu\text{T along}\ +z}$
:::more **Two streets cross; your distance to a street is measured across it.**

**Wrong turns**
- Distances exchanged: 4/2 and 2/1: 4 − 4 = 0: a striking wrong answer.
- Added: 1.0.
- √5 as distance: that is to the crossing.

**Where is B = 0?** 4/y = 2/x: y = 2x: a whole line through the origin: the point (1, 2) lies on it. In the other quadrants: 2nd and 4th both add.

**For other quadrants:** (−2, 1): wire 1: +8; wire 2: a_y × (−a_x) = +a_z: +2: sum 1.0 µT.

**If the point lay above the plane** (z ≠ 0): then vectors with several parts: B₁ has y and z parts.

**Force between crossed wires:** at right angles total force 0, but a torque wants to turn them parallel.

**Quick:** B = 0.2(4/1 − 2/2) = 0.6 µT ✓ head arithmetic.
:::remember **The distance to the $x$ axis is $y$, not $x$.** The most common slip.
```

## The reason behind each result

```remember
- **Circles:** the cross product makes the field square to the current and to $R$.
- **$1/\rho$ for a long wire:** each piece falls as $1/R^2$, but more pieces help.
- **$I/2a$ at the loop centre:** all pieces at the same distance, all in the same direction, so only the length counts.
- **Equal currents attract:** wire 2 lies in the field of wire 1.
- **Iron multiplies $B$:** its small magnets turn into line.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $\mathbf B = \mu\mathbf H$; $\mu_0 = 4\pi\times10^{-7}$ H/m. Units: $H$ in A/m, $B$ in tesla.
- Long wire $I/2\pi\rho$; loop centre $I/2a$; solenoid $nI$.
- Parallel wires, same direction: attract.
```

### What GATE asks

```remember
- $B$ at a point near two or more wires, with direction.
- Centre of a square, hexagon or half circle.
- Field between and outside go and return conductors.
```

```watchout
- $I/2\pi\rho$ is only for an **endless** wire.
- Loop centre is $I/2a$, without π. A half circle gives $I/4a$.
```

**Typical GATE-style question:** The magnetic flux density at the centre of a circular loop of radius a carrying current I is (A) I/(2a) (B) I/(2πa) (C) μ₀I/(2a) (D) μ₀I/(4πa). Answer: (C)
