## Why a second description of the same field?

The field $\vec E$ is a vector. To add the fields of three charges you must add three parts for each of them. There is an easier way to describe the same thing: a **height map**.

Think of a hill. At each point you could draw an arrow for the direction in which a ball would roll. Or you could just write the **height** at each point. The heights hold the same information: the ball rolls downhill, faster where it is steep. And heights are plain numbers, so they are easy to add.

The electric height is called **potential**, $V$. This works only because the electrostatic field is conservative (lesson 2): the climb between two points is the same by every road. If it were not, a point would have no single height.

![The potential of a plus charge as a hill: a positive charge rolls down, away from it](fig:em1-hill)

## Potential and potential difference

Carry a coulomb of positive charge against the field, from B to A. The field pushes back with force $E$ for each coulomb, so you do work. **Potential difference is the work for each coulomb:**

$$V_{AB} = V_A - V_B = -\int_B^A\vec E\cdot d\vec l$$

The minus sign says that **you** push against the field. One volt is one joule for one coulomb. Since (V) = (V/m) × (m), the field can be given in V/m.

Only differences can be measured, just as height needs a sea level. For charges of limited size we choose "far away" as zero. Then $V$ at a point is the work to bring one coulomb there from infinity.

### Potential of a point charge

Come in from infinity to the distance $r$. At distance $x$ the field is $\dfrac{Q}{4\pi\varepsilon_0x^2}$:

$$V = -\int_\infty^r\frac{Q}{4\pi\varepsilon_0x^2}dx = \frac{Q}{4\pi\varepsilon_0}\left[\frac1x\right]_\infty^r = \frac{Q}{4\pi\varepsilon_0r}$$

So $E$ falls as $1/r^2$ but $V$ only as $1/r$. And a useful shortcut appears: for a point charge, $E = V/r$.

```formula
- Point charge: $V = \dfrac{Q}{4\pi\varepsilon_0r} = \dfrac{kQ}{r}$. Many charges: add the numbers, with their signs.
- Between two distances: $V_{AB} = kQ\left(\dfrac{1}{r_A} - \dfrac{1}{r_B}\right)$.
- Work to move $q$ from A to B: $W = q(V_B - V_A)$. The path does not matter.
- Even field between plates: $V = Ed$, so $E = \dfrac Vd$.
```

```example Worked example 1: potential difference near a point charge (GATE 2003 idea)
A charge of $+1$ nC is in free space. P is 40 mm and Q is 20 mm away from it. Find $V_{PQ}$.
:::given $\given{Q = 10^{-9}\ \text{C}},\ \given{r_P = 0.04\ \text{m}},\ \given{r_Q = 0.02\ \text{m}}$
:::find $V_{PQ} = V_P - V_Q$
:::idea Height on a hill with the charge on top. P is farther down, so the answer must be negative.
:::step $kQ$.
$9\times10^9\times10^{-9} = 9$ V·m
:::step The two heights.
$V_P = \dfrac{9}{0.04} = 225$ V
$V_Q = \dfrac{9}{0.02} = 450$ V
:::step P minus Q.
$225 - 450 = -225$ V
:::answer $\ans{V_{PQ} = -225\ \text{V}}$
:::more **Which one is the hill, which the valley?** Near the plus charge it is high: Q (450 V) lies above P (225 V). From P you look **up** to Q: P minus Q negative.

**Wrong turns**
- +225: the order turned round.
- $\dfrac{9}{0.02}$ taken as the field: with 1/r²: 22 500 V/m.
- Distance PQ = 20 mm used: works only for an even field.

**Angle given in the question?** In GATE 2003 P and Q were not on one line: decoration: all points at 40 mm are at the same height.

**What does it mean for a charge?** +1 µC rolls from Q to P and gains 225 µJ.

**With $-1$ nC:** all signs turn: +225 V.

**General:** $V_{AB} = kQ\left(\dfrac{1}{r_A} - \dfrac{1}{r_B}\right)$; for a long line instead: $\dfrac{\rho_L}{2\pi\varepsilon_0}\ln\dfrac{r_B}{r_A}$: ln, not 1/r.
:::remember **V_PQ = V_P − V_Q. The angle between P and Q does not matter, only the two distances.**
```

```example Worked example 2: work does not depend on the path (GATE 2021 idea)
A 2 μC charge is at the origin. A 5 μC charge is moved from (0, 6, 0) to (3, 3, 3) and then to (3, 0, 0) (metres). Find the total work done.
:::given $\given{Q = 2\ \mu\text{C}},\ \given{q = 5\ \mu\text{C}}$, start $\given{6\ \text{m}}$, end $\given{3\ \text{m}}$
:::find $W$
:::idea Climbing a hill costs the same by any road. Forget the stop on the way.
:::step $kQq$.
$9\times10^9\times2\times10^{-6}\times5\times10^{-6} = 0.09$ J·m
:::step Work = $kQq\left(\dfrac{1}{r_\text{end}} - \dfrac{1}{r_\text{start}}\right)$.
$0.09\left(\dfrac13 - \dfrac16\right)$
:::step Bracket.
$\dfrac13 - \dfrac16 = \dfrac16$
:::answer $\ans{W = 0.09/6 = 0.015\ \text{J} = 15\ \text{mJ}}$
Positive: we pushed two like charges closer.
:::more **Mountain hike:** you may take ten detours: the climb is top minus bottom.

**Wrong turns**
- Calculating two stretches: the stop (3, 3, 3): $\sqrt{27} = 5.2$ m: $0.09\left(\dfrac{1}{5.2} - \dfrac16\right) = 2.3$ mJ and then 12.7 mJ: sum 15 ✓: right, but twice the work.
- Straight distance from start to end: 6.7 m: it plays no role.
- $\dfrac{1}{r^2}$.

**Who does the work?** We, from outside: +15 mJ; the field does −15 mJ. Read the question: "work done **by the field**" turns the sign.

**If the moved charge were −5 µC:** −15 mJ: it falls in by itself.

**Closed walk:** zero. This is what "conservative" means, and also Kirchhoff's voltage law.

**If all ended at 6 m again:** zero, wherever on that ball.
:::remember **Only start and end. Closer to a like charge costs work.**
```

### A line charge has no zero at infinity

For a wire, $E = \dfrac{\rho_L}{2\pi\varepsilon_0r}$. Add this from $r_A$ to $r_B$:

$$V_{AB} = \int_{r_A}^{r_B}\frac{\rho_L}{2\pi\varepsilon_0r}dr = \frac{\rho_L}{2\pi\varepsilon_0}\ln\frac{r_B}{r_A}$$

A logarithm grows without end, so for an endless wire we cannot call infinity zero. We only use differences. You will meet this logarithm again in the capacitance of cables and lines.

### A charged ball, inside and out

**Metal ball**, radius $a$. Outside it is like a point charge: $V = kQ/r$. At the skin $V = kQ/a$. Inside $E = 0$: no force, so no work, so the height does not change. The potential **inside is $kQ/a$ everywhere**, not zero. A flat hilltop is still high up.

**Insulating ball** with even charge. Inside, $E = \dfrac{kQr}{a^3}$, so on the way in we still climb a little. From the skin to the centre:

$$V_\text{centre} - V_\text{skin} = \int_0^a\frac{kQr}{a^3}dr = \frac{kQ}{2a}$$

So the centre is at $\dfrac{kQ}{a} + \dfrac{kQ}{2a} = 1.5\dfrac{kQ}{a}$.

![E and V of a conducting ball: E is zero inside while V stays at its highest value](fig:em1-ev-ball)

```example Worked example 3: a charge moved inside a charged cloud (GATE 2026 idea)
A ball of radius 2 m, centred at the origin, has $\rho_v = \dfrac3\pi$ μC/m³ spread evenly. A small charge is moved from $(-3, 0, -4)$ to $(1, 0, 0)$. Find the potential difference it passes through.
:::given $\given{a = 2\ \text{m}},\ \given{\rho_v = 3/\pi\ \mu\text{C/m}^3}$, start at $\given{\sqrt{9 + 16} = 5\ \text{m}}$, end at $\given{1\ \text{m}}$
:::find $V_\text{end} - V_\text{start}$
:::idea Only the distances from the centre count. The road has two parts: from 5 m to the skin at 2 m, and from the skin inwards to 1 m, where the field is different.
:::step Total charge.
$Q = \dfrac3\pi\times\dfrac43\pi\times2^3 = 4\times8 = 32\ \mu$C
:::step $kQ$.
$9\times10^9\times32\times10^{-6} = 2.88\times10^5$
:::step Outside part, from 5 m to 2 m.
$2.88\times10^5\left(\tfrac12 - \tfrac15\right) = 0.864\times10^5$ V
:::step Inside part: $\displaystyle\int_1^2\frac{kQr}{a^3}dr = \frac{kQ}{8}\times\frac{2^2 - 1^2}{2}$.
$2.88\times10^5\times\dfrac{1.5}{8} = 0.54\times10^5$ V
:::step Add.
$(0.864 + 0.54)\times10^5 = 1.404\times10^5$
:::answer $\ans{\approx 140\ \text{kV}}$. Multiply by the moved charge to get the work.
:::more **Two different roads:** outside the slope gets steeper as you come near; inside it gets flatter again, since fewer shells push.

**Wrong turns**
- $kQ\left(1 - \frac15\right) = 230$ kV: the outer formula used down to 1 m.
- Treating the ball as metal: only 86.4 kV: inside no further climb.
- $\sqrt{9 + 16} = 7$.

**Inside formula to remember:** $V = \dfrac{kQ}{2a^3}(3a^2 - r^2)$. At 1 m: $\dfrac{2.88\times10^5}{16}\times11 = 1.98\times10^5$; at 5 m: $0.576\times10^5$; difference $1.404\times10^5$ ✓.

**At the centre:** $\dfrac32\dfrac{kQ}{a} = 216$ kV.

**Why are the numbers so nice?** $\rho = \dfrac3\pi$ was chosen so that π cancels: a sign that one should first find Q.

**For the skin:** both formulas give 144 kV ✓: always test there.
:::remember **Cross the skin? Split the road there.**
```

## E as the negative gradient of V

You can go from the field to the heights by adding up. The way back is by slopes. For a small step, the climb is $dV = -\vec E\cdot d\vec l$. In lesson 2 we saw $dV = \nabla V\cdot d\vec l$. Both hold for every step, so

$$\vec E = -\nabla V$$

The gradient points uphill. A positive charge is pushed **downhill**. That is the minus sign.

Two things follow at once.

- The size of $\vec E$ is the steepness, in volts per metre. "Potential gradient" is another name for it.
- $\nabla\times\vec E = -\nabla\times\nabla V = 0$. The electrostatic field has no curl. If a question gives only that "the potential is $f(r, z)$" and asks for the curl of $\vec E$, the answer is 0 with no work (GATE 2016).

```example Worked example 4: field from a potential
$V = 3x^2y - 2yz$ volts. Find $\vec E$ at $(1, 1, 1)$, and the charge density there in free space.
:::given $\given{V = 3x^2y - 2yz}$
:::find $\vec E$ and $\rho_v$ at $(1, 1, 1)$
:::idea Slopes with a minus give the field. The outflow of the field gives the charge.
:::step The three slopes.
$6xy,\quad 3x^2 - 2z,\quad -2y$
:::step Values at (1, 1, 1).
$6,\quad 1,\quad -2$
:::step $\vec E = -\nabla V$.
$-6\vec a_x - \vec a_y + 2\vec a_z$
:::step $\nabla\cdot\vec E$: slope of $-6xy$ along $x$, of $-(3x^2 - 2z)$ along $y$, of $2y$ along $z$.
$-6y + 0 + 0 = -6$
:::step $\rho_v = \varepsilon_0\nabla\cdot\vec E$.
$-6\varepsilon_0$
:::answer $\ans{\vec E = -6\vec a_x - \vec a_y + 2\vec a_z\ \text{V/m}},\ \ans{\rho_v = -6\varepsilon_0\ \text{C/m}^3}$
:::more **From the map to the wind, from the wind to the source:** V → E → ρ: two derivatives, two different signs.

**Wrong turns**
- Minus forgotten: (6, 1, −2).
- Divergence taken from the numbers at the point: numbers have no slope: first differentiate, then put in.
- 3x² − 2z differentiated by x instead of y.

**In one step (Poisson):** $\nabla^2V = 6y + 0 + 0 = 6$; $\rho = -\varepsilon_0\nabla^2V = -6\varepsilon_0$ ✓.

**When is a potential possible without charge?** $\nabla^2V = 0$ (Laplace): for example $V = x^2 - y^2$ or 2yz. GATE: "which of these satisfies Laplace?": second derivatives, sum zero.

**Size of the field:** $\sqrt{36 + 1 + 4} = 6.4$ V/m, square to the surface V = 1 through this point.
:::remember **V → E: minus the slopes. E → ρ: ε times the divergence.**
```

## Equipotential surfaces

On a map, a contour line joins points of the same height. In space, an **equipotential surface** joins points of the same potential. Walk along it and you neither climb nor fall, so you do no work.

**Why do field lines cross it at right angles?** If $\vec E$ had a part along the surface, moving along it would take work. It does not. So $\vec E$ has no such part.

- Point charge: balls round it. Line charge: cylinders. Flat plates: parallel planes.
- The skin of a conductor is an equipotential. That is another way to see that the field leaves it squarely.
- Where the surfaces are close together, the hill is steep, so $E$ is large.

![Field lines and equipotentials of a point charge cross at right angles](fig:em1-equip)

```example Worked example 5: where is the potential zero? (GATE 2016)
Charges $q$ at (0, 0) and $-2q$ at (6, 0). Find the curve in the $xy$-plane on which $V = 0$.
:::given $\given{q \text{ at } (0, 0)},\ \given{-2q \text{ at } (6, 0)}$
:::find the zero curve
:::idea Potentials are only numbers. They cancel where the double charge is twice as far away.
:::step $V = 0$.
$\dfrac{kq}{r_1} - \dfrac{2kq}{r_2} = 0$, so $r_2 = 2r_1$
:::step Square it and put in the distances.
$(x - 6)^2 + y^2 = 4(x^2 + y^2)$
:::step Open and collect.
$x^2 - 12x + 36 + y^2 = 4x^2 + 4y^2$
$3x^2 + 3y^2 + 12x = 36$
:::step Divide by 3.
$x^2 + y^2 + 4x = 12$
:::step Complete the square.
$(x + 2)^2 + y^2 = 16$
:::answer $\ans{(x + 2)^2 + y^2 = 16}$, a circle of radius 4 round $(-2, 0)$
Check on the $x$-axis: at $x = 2$, distances 2 and 4. At $x = -6$, distances 6 and 12. Both are 1 : 2.
:::more **A second look:** the zero places are not one point but a closed curve: around the weaker charge, as its hill is lower and is soon used up.

**Find it with two points only:** on the axis: between: $r_1 = 2$ (2 : 4); on the other side: x = −6 (6 : 12). A circle with these two ends: middle −2, radius 4 ✓: no algebra: in the exam the quickest way.

**Wrong turns**
- $r_1 = 2r_2$: circle round the wrong charge.
- $(x-6)^2 + y^2 = 2(\ldots)$: the 2 must be squared as well.

**Is the field zero there?** No: at (2, 0) both push to the right: only the potential is zero.

**Equal and opposite charges:** the circle becomes a straight line: the middle plane.

**This is the image method:** a grounded metal ball of radius 4 would fit exactly on this circle.
:::remember **V = 0 for unequal charges: distances in the ratio of the charges. It is a circle round the smaller one.**
```

![The zero-potential circle around the smaller charge](fig:em1-zero-circle)

## The dipole and the stored energy
<!-- exam: gate -->

**Dipole.** A plus and a minus charge a small distance $d$ apart. From far away the two almost cancel, but not fully, as one is a little nearer. Seen at the angle $\theta$ from the axis, the plus is nearer by about $d\cos\theta$. So

$$V = kQ\left(\frac{1}{r_1} - \frac{1}{r_2}\right) = kQ\,\frac{r_2 - r_1}{r_1r_2} \approx \frac{kQd\cos\theta}{r^2}$$

$p = Qd$ is called the dipole moment. Because of the cancelling, its potential falls as $1/r^2$ (a single charge: $1/r$) and its field as $1/r^3$. On the middle plane, $\theta = 90°$ and $V = 0$, but the field there is **not** zero.

**Energy.** Build a group of charges one by one. The first costs nothing, as there is no field yet. The second costs $Q_2V_{21}$. The third is pushed by both, and so on. So the energy is one term $\dfrac{kQ_iQ_j}{r_{ij}}$ for **each pair**.

```example Worked example 6: energy of three charges
Three charges of 1 μC each sit at the corners of a triangle with sides of 10 cm. How much energy did it take to bring them there?
:::given $\given{Q = 1\ \mu\text{C}},\ \given{d = 0.1\ \text{m}}$
:::find $W$
:::idea Count pairs, not charges.
:::step One pair.
$\dfrac{9\times10^9\times10^{-6}\times10^{-6}}{0.1} = 0.09$ J
:::step Three pairs.
$3\times0.09 = 0.27$ J
:::answer $\ans{0.27\ \text{J}}$
:::more **Bring them one after another:** the first: free. The second against one: 0.09 J. The third against two: 0.18 J. Sum 0.27 ✓.

**Wrong turns**
- For each charge the potential of the two others × q, added over all three: 0.54: each pair counted twice: so the formula has ½: $W = \frac12\sum QV$.
- $r^2$: that is the force: 0.9 N each.

**With a fourth charge** (tetrahedron): 6 pairs: 0.54 J. In a square: 4 sides and 2 diagonals: $4\times0.09 + 2\times\dfrac{0.09}{\sqrt2} = 0.487$ J.

**If one is −1 µC:** pairs: +, −, −: −0.09 J: they hold together: energy must be **given** to part them.

**Let go of one:** it flies away and takes its two pairs with it: 0.18 J as motion.

**Where does the energy sit?** In the field: $\frac12\varepsilon E^2$ per m³.
:::remember **n charges make n(n − 1)/2 pairs.**
```

```watchout
- $\vec E = -\nabla V$, with a **minus**.
- $V_{PQ} = V_P - V_Q$. If P is farther from a positive charge, it is negative.
- $E = 0$ does **not** mean $V = 0$ (inside a charged metal ball, centre of a charged ring: $V = kQ/a$). $V = 0$ does **not** mean $E = 0$ (midpoint between $+q$ and $-q$).
- Potentials add as numbers with signs. Fields add as arrows.
```

## The reason behind each result

- **Path does not matter:** the field has no curl, so a round trip costs nothing.
- **$V \propto 1/r$:** adding up $1/r^2$ gives $1/r$.
- **$V$ constant in a conductor:** no field, no work, no change of height.
- **$\vec E = -\nabla V$:** a positive charge is pushed downhill.
- **Lines square to equipotentials:** no work along them.
- **Dipole falls faster:** two opposite charges nearly cancel.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- $V = \dfrac{Q}{4\pi\varepsilon r}$, a scalar. Volt = joule per coulomb.
- No work along an equipotential. Field lines are perpendicular to it.
- Inside a charged hollow ball the potential is the same as on its surface.
- $\vec E = -\nabla V$. Even field: $E = V/d$.

### What GATE asks
<!-- exam: gate -->

- Work for a move given with extra points on the way (2021, 2026).
- The equation of the zero-potential curve (2016).
- $V_{PQ}$ with the right sign (2003).
- Curl of the field of any charge at rest: 0 (2016).

**Typical GATE-style question:** The potential is V = 2x² + 3y (volts). The electric field at the point (1, 0) is (A) −4ax − 3ay (B) 4ax + 3ay (C) −2ax − 3ay (D) 0. Answer: (A), because E = −∇V.
