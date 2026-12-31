## Why we need vectors at all

Tell a friend "the shop is 2 km away". Can they reach it? No. You must also say **which way**. Now tell them "it is 30 °C today". Nobody asks "30 °C in which direction?".

So there are two kinds of quantities, and this whole subject is built on keeping them apart. In electrostatics you will meet two descriptions of the same field: the **electric field** (a push, so it needs a direction) and the **potential** (a height, so it needs no direction). Many exam mistakes are just one of these treated like the other.

## Scalars, vectors and unit vectors

A **scalar** has only a size: charge, potential, energy, temperature. A **vector** has a size and a direction: force, electric field $\vec E$, flux density $\vec D$ and $\vec B$.

**How do we write a direction with numbers?** Fix three roads at right angles, $x$, $y$ and $z$, and say how far to go along each. "3 east and 4 north" is

$$\vec A = 3\vec a_x + 4\vec a_y$$

Here $\vec a_x$ is a **unit vector**: an arrow of length exactly 1 along $x$. It adds no size of its own. It only says "this way".

**How long is the arrow?** Go 3 east and 4 north, and look at the straight line back home. By Pythagoras it is $\sqrt{3^2 + 4^2} = 5$. With a third direction, use Pythagoras once more, and you get

$$|\vec A| = \sqrt{A_x^2 + A_y^2 + A_z^2}$$

**How do we get only the direction of $\vec A$?** Shrink the arrow until its length is 1. An arrow of length 5 must be divided by 5. So

$$\vec a_A = \frac{\vec A}{|\vec A|}$$

**How do we get the arrow from one point to another?** Stand at P and walk to Q. If P is at $x = 1$ and Q at $x = 3$, you walk $3 - 1 = +2$. So it is always **end minus start**.

![The arrow from P to Q is the position of Q minus the position of P](fig:em1-distance)

```definition
- **Scalar**: size only (charge, potential, energy). **Vector**: size and direction ($\vec E$, $\vec D$, $\vec B$, force).
- **Unit vector** $\vec a_A = \dfrac{\vec A}{|\vec A|}$: length 1, only shows the direction.
- **Distance vector** from P to Q: $\vec R_{PQ} = \vec r_Q - \vec r_P$ (end minus start).
```

```example Worked example 1: unit vector from one point to another
Find the unit vector from P(1, 2, 3) towards Q(3, 0, 4).
:::given $\given{P(1, 2, 3)},\ \given{Q(3, 0, 4)}$
:::find $\vec a_{PQ}$
:::idea A unit vector only says "this way". So take end minus start, and divide by the length.
:::step Distance vector = end minus start.
$\vec R = (3 - 1)\vec a_x + (0 - 2)\vec a_y + (4 - 3)\vec a_z$
$\vec R = 2\vec a_x - 2\vec a_y + \vec a_z$
:::step Its length.
$|\vec R| = \sqrt{2^2 + (-2)^2 + 1^2}$
$= \sqrt{4 + 4 + 1} = 3$
:::step Divide the vector by its length.
$\vec a_{PQ} = \dfrac{2\vec a_x - 2\vec a_y + \vec a_z}{3}$
:::answer $\ans{\vec a_{PQ} = \tfrac{2}{3}\vec a_x - \tfrac{2}{3}\vec a_y + \tfrac{1}{3}\vec a_z}$
Check: $\tfrac49 + \tfrac49 + \tfrac19 = 1$, so its length is 1.
:::more **Like giving directions:** "two steps east, two south, one up": that is $\vec R$. The unit vector keeps only the direction and throws away how far.

**Wrong turns**
- Start minus end: $(-2, 2, -1)$: the arrow from Q to P.
- Dividing by $2 - 2 + 1 = 1$ or by the sum of sizes 5: the length needs squares.
- Dividing only one part by 3.

**What is it used for?** A force of 12 N from P towards Q: $12\,\vec a_{PQ} = 8\vec a_x - 8\vec a_y + 4\vec a_z$. Size × unit vector: this is how nearly every field problem begins.

**Numbers that come out whole:** (1, 2, 2) → 3; (2, 3, 6) → 7; (1, 4, 8) → 9; (3, 4) → 5. Examiners love them; if your root is ugly, check the signs once.

**Shortcut in Coulomb's law:** $\dfrac{\vec R}{|\vec R|^3}$ already holds the unit vector and the square.
:::remember **End − start, then ÷ length.**
```

## Dot and cross products

There are two useful ways to multiply two arrows, because we ask two different questions.

### The dot product asks: how much do they agree?

Pull a trolley with a rope held at an angle $\theta$. Only the part of your pull **along the road** moves it. That part is the shadow of your pull on the road, $F\cos\theta$. The work is this shadow times the distance:

$$W = F\,d\cos\theta$$

This pattern, (shadow of one on the other) × (the other), comes so often that it has its own sign, the dot.

![The dot product uses the shadow of B on A; the cross product is the area of the parallelogram](fig:em1-dot-cross)

$$\vec A \cdot \vec B = AB\cos\theta$$

The answer is a plain number, a **scalar**. It is largest when the arrows point the same way ($\cos 0 = 1$), zero when they stand square ($\cos 90° = 0$), and negative when they point against each other.

**Where does $A_xB_x + A_yB_y + A_zB_z$ come from?** Multiply the two brackets as in school algebra:

$$(A_x\vec a_x + A_y\vec a_y + \dots)\cdot(B_x\vec a_x + B_y\vec a_y + \dots)$$

You get nine small products. In each, either the two unit vectors are the same, and $\vec a_x\cdot\vec a_x = 1 \times 1 \times \cos 0 = 1$; or they are at right angles, and $\vec a_x\cdot\vec a_y = \cos 90° = 0$. So six of the nine die and three stay. That is the formula.

### The cross product asks: how much do they turn?

Open a door by pushing at its edge, square to the door. It swings easily. Push along the door towards the hinge, and nothing happens. Turning needs the part of the push that is **across** the arm, $F\sin\theta$. So here we use the sine:

$$|\vec A \times \vec B| = AB\sin\theta$$

This is also the area of the parallelogram with sides $\vec A$ and $\vec B$ (base × height, and the height is $B\sin\theta$).

Turning happens **about an axis**, and the axis is square to both arrows. So the answer is a **vector** along that axis. Curl the fingers of the right hand from $\vec A$ to $\vec B$, and the thumb gives its direction. Turn from $\vec B$ to $\vec A$ instead and the thumb flips over. That is why

$$\vec A \times \vec B = -\,\vec B \times \vec A$$

For the unit vectors, go round the circle $x \to y \to z \to x$. Forward gives plus: $\vec a_x\times\vec a_y = \vec a_z$. Backward gives minus: $\vec a_y\times\vec a_x = -\vec a_z$. And $\vec a_x\times\vec a_x = 0$, since there is no angle to turn through.

```formula
| | Dot product $\vec A \cdot \vec B$ | Cross product $\vec A \times \vec B$ |
|---|---|---|
| Question it answers | how much along? | how much across? |
| Result | a scalar | a vector, perpendicular to both |
| Size | $AB\cos\theta$ | $AB\sin\theta$ |
| Cartesian form | $A_xB_x + A_yB_y + A_zB_z$ | $\vec a_x(A_yB_z - A_zB_y) + \vec a_y(A_zB_x - A_xB_z) + \vec a_z(A_xB_y - A_yB_x)$ |
| Order | does not matter | changing it changes the sign |
| Parallel vectors | $AB$ (largest) | zero |
| Perpendicular vectors | zero | $AB$ (largest) |
```

```example Worked example 2: angle between two vectors
$\vec A = 3\vec a_x + 4\vec a_y$ and $\vec B = 4\vec a_x - 3\vec a_y + 5\vec a_z$. Find the angle between them.
:::given $\given{\vec A = (3, 4, 0)},\ \given{\vec B = (4, -3, 5)}$
:::find $\theta$
:::idea The dot product asks how much two arrows agree. Zero means not at all: they stand square.
:::step Multiply part by part and add.
$\vec A \cdot \vec B = 3 \times 4 + 4 \times (-3) + 0 \times 5$
$= 12 - 12 + 0 = 0$
:::step $AB\cos\theta = 0$, and neither length is zero.
$\cos\theta = 0$
:::answer $\ans{\theta = 90°}$
:::more **The sun at noon:** the dot product is the shadow of one arrow on the other, times the length of the other. A post standing straight up has no shadow on the vertical: zero.

**Wrong turns**
- "Zero, so no angle": it is 90°, not 0°. At 0° the product would be largest: $5\times7.07 = 35.4$.
- Writing the dot product as a vector: it is a plain number.
- Forgetting the minus of −3.

**Change one thing:** $\vec B = (4, 3, 5)$: dot 24: $\cos\theta = \dfrac{24}{5\times7.07} = 0.679$: 47°.

**The sign alone tells much:** positive: less than 90°; negative: more than 90°.

**Where you meet it:** work $\vec F\cdot d\vec l$, flux $\vec D\cdot d\vec S$: always "only the part that goes along counts". And GATE asks: "find k so that the vectors are perpendicular": dot product = 0, one equation.
:::remember **A·B = 0 means square to each other.**
```

```example Worked example 3: a vector square to two others
Find a unit vector perpendicular to both $\vec A = 2\vec a_x + \vec a_y$ and $\vec B = \vec a_y + 2\vec a_z$.
:::given $\given{\vec A = (2, 1, 0)},\ \given{\vec B = (0, 1, 2)}$
:::find a unit vector $\perp$ to both
:::idea The cross product points along the axis of the turn, and that axis is square to both arrows.
:::step $x$-part: $A_yB_z - A_zB_y$.
$1 \times 2 - 0 \times 1 = 2$
:::step $y$-part: $A_zB_x - A_xB_z$.
$0 \times 0 - 2 \times 2 = -4$
:::step $z$-part: $A_xB_y - A_yB_x$.
$2 \times 1 - 1 \times 0 = 2$
:::step Length of $(2, -4, 2)$.
$\sqrt{4 + 16 + 4} = \sqrt{24} = 2\sqrt6$
:::answer $\ans{\dfrac{\vec a_x - 2\vec a_y + \vec a_z}{\sqrt6}}$ (or its opposite)
Check with $\vec A$: $2 \times 1 + 1 \times (-2) = 0$. With $\vec B$: $-2 + 2 = 0$. Both square.
:::more **A screw:** turn from the first arrow to the second: the screw moves along the product.

**Wrong turns**
- Middle part with the wrong sign: +4: the most frequent slip. The order is cyclic: x → y → z → x: for y start with z.
- Stopping at (2, −4, 2): square to both, but its length is 4.9, not 1.
- Taking the dot product: that gives a number.

**Always test:** two dot products of ten seconds each: both must be zero. This finds every sign mistake.

**What does the length 4.9 mean?** The area of the parallelogram between $\vec A$ and $\vec B$; the triangle has half: 2.45.

**Turned round:** $\vec B\times\vec A = -\vec A\times\vec B$: the opposite arrow is also a correct answer to "a unit vector".

**Where used?** Force on a wire $\vec I\times\vec B$, and $\vec E\times\vec H$, the direction in which a wave carries its power.
:::remember **Need a normal? Cross product, then ÷ length.**
```

## Coordinate systems

Would you describe a round water pipe with $x$ and $y$? You could, but its wall would be $x^2 + y^2 = R^2$, which is clumsy. If you use "distance from the centre line" as a coordinate, the wall is just $r = R$. **We choose the coordinates that match the shape.** That is the only reason for having three systems.

![Cartesian, cylindrical and spherical coordinates of a point](fig:em1-coords)

- **Cartesian** $(x, y, z)$: boxes and flat plates.
- **Cylindrical** $(r, \phi, z)$: walk out $r$ from the $z$-axis, turn by $\phi$, climb $z$. For wires, cables and line charges.
- **Spherical** $(R, \theta, \phi)$: straight distance $R$ from the centre, the angle $\theta$ measured down from the $z$-axis, and the turn $\phi$. For point charges and balls.

**The change formulas come from right-angled triangles.** Look at the cylinder from above. The point is at distance $r$ at angle $\phi$, so $x = r\cos\phi$ and $y = r\sin\phi$. In the sphere, the height is $z = R\cos\theta$, and the shadow on the floor is $R\sin\theta$. That shadow plays the part of $r$, so $x = R\sin\theta\cos\phi$ and $y = R\sin\theta\sin\phi$.

### The small box, and why extra factors appear

To add up something over a volume, we cut the volume into tiny boxes. In Cartesian coordinates a box has sides $dx$, $dy$, $dz$, so $dv = dx\,dy\,dz$.

In cylindrical coordinates one side is different. When $\phi$ changes by a small angle $d\phi$, how far do you move? Along an arc, and an arc is **radius × angle**: $r\,d\phi$. A person at the edge of a merry-go-round travels more than one near the centre, for the same turn.

![A small box in cylindrical coordinates: its sides are dr, r dφ and dz](fig:em1-dv)

So the box has sides $dr$, $r\,d\phi$ and $dz$, and $dv = r\,dr\,d\phi\,dz$.

In spherical coordinates there are two arcs. Changing $\theta$ moves you on a circle of radius $R$: the arc is $R\,d\theta$. Changing $\phi$ moves you on a circle whose radius is only the shadow $R\sin\theta$: the arc is $R\sin\theta\,d\phi$. Multiply the three sides: $dv = R^2\sin\theta\,dR\,d\theta\,d\phi$.

**Test it.** Add all the boxes of a ball of radius $a$:

$$\int_0^a R^2dR \times \int_0^\pi \sin\theta\,d\theta \times \int_0^{2\pi}d\phi = \frac{a^3}{3}\times 2\times 2\pi = \frac{4}{3}\pi a^3$$

It is the volume of a sphere that you know from school. The factors are right.

```formula
| System | Small sides | Small volume $dv$ |
|---|---|---|
| Cartesian $x, y, z$ | $dx,\ dy,\ dz$ | $dx\,dy\,dz$ |
| Cylindrical $r, \phi, z$ | $dr,\ r\,d\phi,\ dz$ | $r\,dr\,d\phi\,dz$ |
| Spherical $R, \theta, \phi$ | $dR,\ R\,d\theta,\ R\sin\theta\,d\phi$ | $R^2\sin\theta\,dR\,d\theta\,d\phi$ |

- $x = r\cos\phi,\ y = r\sin\phi$, and $r = \sqrt{x^2 + y^2}$.
- $x = R\sin\theta\cos\phi,\ y = R\sin\theta\sin\phi,\ z = R\cos\theta$.
- For things that depend only on $R$: $dv = 4\pi R^2dR$ (a thin shell: its area times its thickness).
```

```example Worked example 4: total charge from a charge density
A ball of radius 2 m has charge density $\rho_v = 5R$ μC/m³, where $R$ is the distance from the centre. Find its total charge.
:::given $\given{\rho_v = 5R\ \mu\text{C/m}^3},\ \given{a = 2\ \text{m}}$
:::find $Q$
:::idea The density is the same all over one thin shell, so cut the ball like an onion. Charge of a shell = density × area × thickness.
:::step Charge of one shell.
$dQ = 5R \times 4\pi R^2dR$
$= 20\pi R^3dR$
:::step Add the shells from 0 to 2.
$Q = 20\pi\left[\dfrac{R^4}{4}\right]_0^2$
:::step Put in the limits.
$= 20\pi \times \dfrac{16}{4} = 80\pi$
:::answer $\ans{Q = 80\pi\ \mu\text{C} \approx 251\ \mu\text{C}}$
:::more **Why shells and not "density × volume"?** At the centre there is hardly any charge, near the skin much. One cannot multiply by one density. With the mean of 0 and 10 (5 µC/m³): $5\times33.5 = 168$: too small, since most of the volume lies outside, where it is dense.

**Wrong turns**
- $dv = R^2dR$: 4π forgotten: 20.
- $\int R^3dR = \dfrac{R^3}{3}$.
- $5R$ taken as constant 10: 335.

**Check by a mean:** total ÷ volume = $\dfrac{80\pi}{\frac{32}{3}\pi} = 7.5$ µC/m³: between 0 and 10 and nearer to 10 ✓: it is ¾ of the skin's value.

**The three slices to know**

| shape | thin slice |
|---|---|
| ball | $4\pi R^2\,dR$ |
| cylinder, per metre | $2\pi r\,dr$ |
| disc | $2\pi r\,dr$ (area) |

**Next step in GATE:** the field at 2 m: put Q into Gauss.
:::remember **Only R matters? dv = 4πR² dR.**
```

### One trap: the unit vectors turn

$\vec a_x$ points the same way everywhere on earth. But $\vec a_r$ means "away from the axis", and that is a different direction at every angle. Two people on opposite sides of a pillar who both walk "away from the pillar" walk opposite ways. So you may not add $\vec a_r$ parts at two different points as if they were in line. Change them into $\vec a_x$ and $\vec a_y$ first.

```watchout
- $\vec a_x \times \vec a_x = 0$, not 1. It is the **dot** product $\vec a_x \cdot \vec a_x$ that equals 1.
- $\vec a_r$, $\vec a_\phi$, $\vec a_R$, $\vec a_\theta$ turn from point to point. $\vec a_x, \vec a_y, \vec a_z$ do not.
- $\theta$ is measured from the $z$-axis, not from the floor.
```

## The reason behind each result

- **Unit vector = vector ÷ length:** shrink the arrow till it is 1 long.
- **Dot uses cosine:** only the shadow along the other arrow counts. **Cross uses sine:** only the part across it turns.
- **$A_xB_x + A_yB_y + A_zB_z$:** six of the nine products are between arrows at right angles, so they are zero.
- **Order changes the sign of a cross product:** turning the other way flips the axis.
- **$r\,d\phi$ and $R\sin\theta\,d\phi$:** an arc is radius × angle.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Dot product: scalar, zero for perpendicular vectors. Cross product: vector, zero for parallel vectors.
- $\vec a_x\times\vec a_y = \vec a_z$; reversed order gives a minus sign.
- Which system for which shape: cylinder for wires, sphere for points.

### What GATE asks
<!-- exam: gate -->

GATE does not ask this lesson alone. It uses it inside other questions: a vector from a charge to a point, a volume integral of $\rho_v$ with the right $dv$, a field given in cylindrical form.

**Typical GATE-style question:** If A · B = 0 for two non-zero vectors, then A and B are (A) parallel (B) perpendicular (C) equal (D) opposite. Answer: (B)
