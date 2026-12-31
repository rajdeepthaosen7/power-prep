## Coulomb's law

Rub a comb on dry hair and it picks up bits of paper. People knew this for two thousand years, but nobody could say **how strong** the pull was. In 1785 Charles Coulomb hung a light rod on a thin wire, put a charged ball at its end and brought another charged ball near. The push twisted the wire, and the angle of twist told him the force.

He found three things:

1. Double one charge, and the force doubles. So $F \propto Q_1Q_2$.
2. Double the distance, and the force becomes **one fourth**. So $F \propto 1/r^2$.
3. The force acts along the line joining the charges. Like charges push apart, unlike charges pull together.

**Why one fourth, and not half?** Think of a lamp. Its light spreads over a ball. At double the distance the ball has $2^2 = 4$ times the area, so each square metre gets one fourth of the light. The influence of a point charge spreads in the same way over a ball of area $4\pi r^2$. That is also where the $4\pi$ in the formula comes from.

$$F = \frac{Q_1Q_2}{4\pi\varepsilon r^2}$$

The last letter, $\varepsilon$, is the **permittivity**. It tells how much the material between the charges weakens the force. For empty space it is $\varepsilon_0 = 8.854\times10^{-12}$ F/m (air is nearly the same). For a material we write $\varepsilon = \varepsilon_0\varepsilon_r$. In water, $\varepsilon_r \approx 80$, so two charges pull each other 80 times less than in air. This is why salt falls apart in water: the pull that held its ions together has become 80 times weaker. (Chapter 2 shows what the material does inside.)

```formula
- $F = \dfrac{Q_1Q_2}{4\pi\varepsilon r^2}$, along the line joining the charges. $\varepsilon = \varepsilon_0\varepsilon_r$.
- $\dfrac{1}{4\pi\varepsilon_0} \approx 9\times10^9$ m/F. We call it $k$.
- As a vector, the force on $Q_2$ is $\vec F_2 = \dfrac{Q_1Q_2}{4\pi\varepsilon_0R^2}\,\vec a_{12}$, where $\vec a_{12}$ points from $Q_1$ to $Q_2$.
```

**A feeling for the size.** Two charges of 1 C, 1 m apart, would push with $9\times10^9$ N. That is about the weight of 900,000 cars. So real charges are tiny: μC and nC.

```remember
- Unit of $\varepsilon$: **F/m**. One electron carries $1.602\times10^{-19}$ C.
- In a material the force is $1/\varepsilon_r$ of the force in air.
- **Superposition**: with many charges, work out each force alone and add them as vectors.
- **Magnetic poles** follow the same law: $F = \dfrac{m_1m_2}{4\pi\mu_0r^2}$. A **unit pole** repels an equal pole 1 m away in vacuum with $\dfrac{1}{4\pi\mu_0}$ N.
```

### Forces inside a group cancel

By Newton's third law, if $Q_1$ pushes $Q_2$ with some force, $Q_2$ pushes $Q_1$ back with the same force the other way. So, added over the whole group, all the forces between its members come to zero. Three people on ice who only push each other cannot move the group's centre.

```example Worked example 1: forces inside a group
Three point charges Q, 2Q and 3Q act on one another. The force on 3Q is $3\vec F$ and the force on 2Q is $2\vec F$. Find the force on Q.
:::given $\given{\vec F_{3Q} = 3\vec F},\ \given{\vec F_{2Q} = 2\vec F}$
:::find $\vec F_Q$
:::idea Nobody from outside pushes. So the three forces must add to zero.
:::step Add the three forces.
$\vec F_Q + 2\vec F + 3\vec F = 0$
:::step Solve.
$\vec F_Q = -5\vec F$
:::answer $\ans{\vec F_Q = -5\vec F}$. The sizes of the charges were not needed.
:::remember **Inner forces add to zero.**
```

```example Worked example 2: electron, neutron and proton (GATE 2017 idea)
An electron and a proton are released at rest, with a neutron exactly in the middle between them. What happens?
:::given electron $\given{-e}$, light; proton $\given{+e}$, 1836 times heavier; neutron $\given{0}$
:::find who moves, and who gets to the neutron first
:::idea Same pull on both, but one is a feather and the other a stone.
:::step The neutron has no charge.
force on it = 0, so it stays
:::step The electron and the proton pull each other with equal forces.
$F_e = F_p$
:::step Acceleration = force ÷ mass.
$\dfrac{a_e}{a_p} = \dfrac{m_p}{m_e} = 1836$
:::answer $\ans{\text{The electron reaches the neutron first}}$; the proton has hardly moved.
:::remember **Equal forces, but a = F/m.**
```

## Electric field intensity

How can a charge push another one without touching it? Think of it in two steps. The first charge changes the space around it. Then the second charge feels the changed space at the point where it stands. This "changed space" is the **electric field**.

To measure it at a point, put a small positive test charge $q$ there and measure the force. A test charge twice as big would feel twice the force. So the force alone is not a fair measure of the place. **Force per coulomb** is:

$$\vec E = \frac{\vec F}{q}$$

Its unit is N/C, which is the same as V/m (lesson 5 shows why). For a point charge $Q$, put Coulomb's law in and $q$ cancels:

$$E = \frac{Q}{4\pi\varepsilon_0r^2}$$

It points away from a positive charge and towards a negative one, since the test charge is positive.

**The form you really use.** The direction is the unit vector from the charge to the point, $\vec R/|\vec R|$. So

$$\vec E = \frac{Q}{4\pi\varepsilon_0|\vec R|^2}\cdot\frac{\vec R}{|\vec R|} = \frac{Q\,\vec R}{4\pi\varepsilon_0|\vec R|^3}$$

The cube looks strange, but one of its three powers only turns $\vec R$ into a unit vector. The law is still $1/R^2$.

**Field lines** are drawn so that $\vec E$ runs along them. They begin on positive and end on negative charges. Near a charge they are crowded, far away they spread out. So crowded lines mean a **strong** field.

![Field lines of a plus and a minus charge, and of two equal plus charges with a zero-field point in the middle](fig:em1-lines)

```example Worked example 3: field of a point charge in vector form
A charge of $+1\ \mu$C sits at $(-1, 1, 1)$ m. Find $\vec E$ at $(1, 1, 0)$.
:::given $\given{Q = 10^{-6}\ \text{C at } (-1, 1, 1)},\ \given{P(1, 1, 0)}$
:::find $\vec E$
:::idea Draw the arrow from the charge to the point. Its length gives the strength, its direction the direction.
:::step Arrow from the charge to P (end minus start).
$\vec R = (1 - (-1))\vec a_x + (1 - 1)\vec a_y + (0 - 1)\vec a_z$
$= 2\vec a_x - \vec a_z$
:::step Its length, and the cube.
$|\vec R| = \sqrt{4 + 1} = \sqrt 5$
$|\vec R|^3 = 5\sqrt5 = 11.18$
:::step $kQ$.
$9\times10^9\times10^{-6} = 9000$
:::step $\vec E = kQ\vec R/|\vec R|^3$.
$\dfrac{9000}{11.18}(2\vec a_x - \vec a_z) = 805(2\vec a_x - \vec a_z)$
:::answer $\ans{\vec E = 1610\,\vec a_x - 805\,\vec a_z\ \text{V/m}}$
Check the size: $kQ/R^2 = 9000/5 = 1800$, and $805\sqrt5 = 1800$.
:::remember **E = kQ·R/|R|³. The cube, as R is not yet a unit vector.**
```

```example Worked example 4: where is the field zero?
Charges $-5Q$ and $+2Q$ are 50 cm apart. Where on the line through them is the field zero?
:::given $\given{-5Q},\ \given{+2Q},\ \given{d = 0.5\ \text{m}}$
:::find the zero-field point
:::idea First ask WHERE it can be, then calculate. The two fields must point against each other and be equal in size.
:::step Between unlike charges both fields point towards $-5Q$. They help each other.
no zero between them
:::step Outside they oppose. The weak charge can match the strong one only if we stand nearer to the weak one.
the point is $x$ beyond $+2Q$
:::step Set the sizes equal.
$\dfrac{2}{x^2} = \dfrac{5}{(x + 0.5)^2}$
:::step Take the square root of both sides.
$\dfrac{x + 0.5}{x} = \sqrt{2.5} = 1.581$
:::step Solve.
$1 + \dfrac{0.5}{x} = 1.581$, so $x = \dfrac{0.5}{0.581} = 0.86$ m
:::answer $\ans{\text{0.86 m beyond the } +2Q \text{ charge}}$
:::remember **Unlike: outside, beside the weaker. Like: between, nearer the weaker.**
```

```example Worked example 5: zero field from three charges (GATE 2024)
Charges $Q$ at $(-1, 0, 0)$, $Q$ at $(1, 0, 0)$ and $\alpha Q$ at $(0, -1, 0)$. Find $\alpha$ so that $\vec E = 0$ at $(0, 0.5, 0)$.
:::given $\given{Q, Q, \alpha Q}$, point $\given{(0, 0.5, 0)}$
:::find $\alpha$
:::idea The two equal charges are mirror images. Sideways they cancel, upwards they add. The third must pull down by the same amount.
:::step Distance from each $Q$ to the point.
$\sqrt{1^2 + 0.5^2} = \sqrt{1.25} = 1.118$
:::step Upward part of one field: (size) × (0.5 ÷ distance).
$\dfrac{kQ}{1.25}\times\dfrac{0.5}{1.118} = 0.358\,kQ$
:::step Two of them.
$0.716\,kQ$ upwards
:::step The charge $\alpha Q$ is 1.5 m below.
$\dfrac{k\alpha Q}{1.5^2} = 0.444\,\alpha\,kQ$ upwards
:::step The sum is zero.
$0.716 + 0.444\alpha = 0$
:::answer $\ans{\alpha = -1.61}$. Negative, as it must pull the test charge down.
:::remember **Use symmetry first. Then only one direction is left.**
```

## Fields of standard charge shapes

Real charge does not sit in points. It is spread along a wire, over a plate, round a ring. But Coulomb's law speaks only of points. The way out is always the same: **cut the shape into tiny pieces, treat each piece as a point, and add up**. Before adding, use symmetry to throw away the parts that cancel.

Three names for how charge is spread: $\rho_L$ (C/m) along a line, $\rho_s$ (C/m²) over a surface, $\rho_v$ (C/m³) in a volume.

### The ring

A ring of radius $a$ carries charge $Q$. Find the field on its axis, at height $h$.

![Each piece of the ring gives a slanting field; the sideways parts cancel, the parts along the axis add](fig:em1-ring)

1. Every piece $dQ$ is at the same distance $s = \sqrt{a^2 + h^2}$. So each gives a field of size $k\,dQ/s^2$, slanting outwards.
2. The piece exactly opposite slants the other way. The sideways parts cancel. Only the part along the axis stays: size × $\cos\alpha$, with $\cos\alpha = h/s$.
3. $h$ and $s$ are the same for all pieces, so adding only means replacing $dQ$ by $Q$:

$$E = \frac{kQ}{s^2}\cdot\frac hs = \frac{Qh}{4\pi\varepsilon_0(a^2 + h^2)^{3/2}}$$

**Read the formula.** At the centre $h = 0$ and $E = 0$: all pulls cancel in pairs. So a charge kept at the centre feels **no force** (GATE 2026). Very far away, $h$ is much larger than $a$, and $E \to kQ/h^2$: from far off the ring looks like a point. In between the field has a maximum.

```example Worked example 6: where is the ring's field strongest?
On the axis of a ring of radius $a$, at which height is $E$ largest?
:::given $\given{E = \dfrac{kQh}{(a^2 + h^2)^{3/2}}}$
:::find $h$ for the largest $E$
:::idea It is zero at the centre and zero far away, so it must have a top in between. At a top the slope is zero.
:::step Slope of the top part × bottom = top × slope of the bottom.
$(a^2 + h^2)^{3/2} = h\times\tfrac32(a^2 + h^2)^{1/2}\times2h$
:::step Divide both sides by $(a^2 + h^2)^{1/2}$.
$a^2 + h^2 = 3h^2$
:::step Solve.
$h^2 = \dfrac{a^2}{2}$
:::answer $\ans{h = a/\sqrt2 \approx 0.71a}$
:::remember **Zero in the centre, top at a/√2, then like a point.**
```

### The infinite line

A long straight wire carries $\rho_L$ C/m. Find the field at distance $r$.

![A long charged wire: a piece at distance z along it, seen at the angle α](fig:em1-line-charge)

1. A piece $dz$ at distance $z$ along the wire has charge $\rho_Ldz$ and lies at distance $s = \sqrt{r^2 + z^2}$.
2. For each piece above there is one below, so the parts along the wire cancel. The part straight away from the wire stays: $dE = \dfrac{k\rho_Ldz}{s^2}\cos\alpha$.
3. Use the angle $\alpha$ as the variable. From the triangle, $z = r\tan\alpha$, so $dz = \dfrac{r\,d\alpha}{\cos^2\alpha}$, and $s = \dfrac{r}{\cos\alpha}$.
4. Put these in, and nearly everything cancels:

$$dE = k\rho_L\cdot\frac{r\,d\alpha}{\cos^2\alpha}\cdot\frac{\cos^2\alpha}{r^2}\cdot\cos\alpha = \frac{k\rho_L}{r}\cos\alpha\,d\alpha$$

5. An endless wire is seen from $-90°$ to $+90°$. The sum of $\cos\alpha\,d\alpha$ between them is $\sin90° - \sin(-90°) = 2$. So

$$E = \frac{2k\rho_L}{r} = \frac{\rho_L}{2\pi\varepsilon_0r}$$

**Why only $1/r$ and not $1/r^2$?** When you step back from a wire, each piece gets weaker as $1/r^2$, but **more of the wire** comes into good view. That gives back one power of $r$.

### The disc and the infinite sheet

A flat disc is a set of rings, one inside the other. A ring of radius $a$ and width $da$ has area $2\pi a\,da$ and charge $\rho_s2\pi a\,da$. Put it into the ring formula and add from 0 to the disc's radius $b$:

$$E = \int_0^b\frac{\rho_s2\pi a\,h\,da}{4\pi\varepsilon_0(a^2 + h^2)^{3/2}} = \frac{\rho_sh}{2\varepsilon_0}\int_0^b\frac{a\,da}{(a^2 + h^2)^{3/2}} = \frac{\rho_s}{2\varepsilon_0}\left(1 - \frac{h}{\sqrt{b^2 + h^2}}\right)$$

Now make the disc endless, $b\to\infty$. The second part dies, and

$$E = \frac{\rho_s}{2\varepsilon_0}$$

The distance has gone! **Why?** Stand close and you see little of the sheet, but near. Step back and each piece is weaker as $1/h^2$, but the part that you look at squarely has grown as $h^2$. The two balance exactly.

**Two sheets, one plus and one minus.** Between them both fields point from plus to minus, and add: $\rho_s/\varepsilon_0$. Outside they point against each other and cancel: 0. This is the parallel-plate capacitor.

![Two charged sheets: between them the fields add, outside they cancel](fig:em1-plates)

```formula
| Charge shape | Field $E$ | Changes as |
|---|---|---|
| Point $Q$ | $\dfrac{Q}{4\pi\varepsilon_0 r^2}$ | $1/r^2$ |
| Endless line $\rho_L$ | $\dfrac{\rho_L}{2\pi\varepsilon_0 r}$ | $1/r$ |
| Endless sheet $\rho_s$ | $\dfrac{\rho_s}{2\varepsilon_0}$ | not at all |
| Ring $Q$, radius $a$, on the axis at $h$ | $\dfrac{Qh}{4\pi\varepsilon_0(a^2 + h^2)^{3/2}}$ | zero at the centre |
| Disc $\rho_s$, radius $b$, on the axis at $h$ | $\dfrac{\rho_s}{2\varepsilon_0}\left(1 - \dfrac{h}{\sqrt{b^2 + h^2}}\right)$ | near: sheet, far: point |
| Two plates $\pm\rho_s$ | $\dfrac{\rho_s}{\varepsilon_0}$ between, 0 outside | uniform |
```

See the pattern: a point, a line, a plane. Each step spreads the charge over one more direction and takes away one power of $r$.

```example Worked example 7: a line and a sheet together
An endless line with $\rho_L = 20$ nC/m lies along the $z$-axis, and an endless sheet with $\rho_s = 1$ nC/m² fills the plane $x = 5$ m. Find $\vec E$ at $(2, 0, 0)$.
:::given $\given{\rho_L = 20\ \text{nC/m}},\ \given{\rho_s = 1\ \text{nC/m}^2}$
:::find $\vec E$ at (2, 0, 0)
:::idea Superposition: each one alone, then add with directions. Both are positive, so both push away from themselves.
:::step Line: $E = \dfrac{\rho_L}{2\pi\varepsilon_0r} = \dfrac{2k\rho_L}{r}$ at $r = 2$ m.
$\dfrac{2\times9\times10^9\times20\times10^{-9}}{2} = 180$ V/m, along $+x$
:::step Sheet: $E = \dfrac{\rho_s}{2\varepsilon_0}$, the same at any distance.
$\dfrac{10^{-9}}{2\times8.854\times10^{-12}} = 56.5$ V/m
:::step The point is on the left of the sheet, so the sheet pushes it left.
along $-x$
:::step Add.
$180 - 56.5 = 123.5$
:::answer $\ans{\vec E = 123.5\,\vec a_x\ \text{V/m}}$
:::remember **Write each direction in words before you add.** The 3 m to the sheet was a trap: not needed.
```

```watchout
- Crowded field lines mean a **strong** field, not a weak one.
- $2k = \dfrac{1}{2\pi\varepsilon_0} = 18\times10^9$. For a line use $2k$, for a point $k$.
- The field in the centre of a ring is zero, but its potential there is not (lesson 5).
```

## The reason behind each result

- **$1/r^2$ and $4\pi$:** the influence of a point spreads over a ball of area $4\pi r^2$.
- **The cube in the vector form:** one power only makes $\vec R$ a unit vector.
- **Ring:** all pieces at the same distance; the sideways parts cancel.
- **Line $1/r$:** pieces get weaker, but more of the wire comes into view.
- **Sheet constant:** the seen area grows as fast as each piece weakens.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Double the distance, one fourth of the force. Unit of $\varepsilon$: F/m. $k = 9\times10^9$.
- The force in a material is $1/\varepsilon_r$ of that in air.
- Point $1/r^2$, line $1/r$, sheet constant. Unit pole: $\dfrac{1}{4\pi\mu_0}$ N.

### What GATE asks
<!-- exam: gate -->

- Find one charge so that the field at a given point is zero (2024).
- Force on a charge in the centre of a ring: zero (2026).
- What moves first when charges are let go (2017).

**Typical GATE-style question:** If the distance between two point charges is doubled, the force between them becomes (A) double (B) half (C) one-fourth (D) four times. Answer: (C)
