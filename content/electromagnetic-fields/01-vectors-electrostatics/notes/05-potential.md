## Potential and potential difference

```definition
- **Potential difference** $V_{AB} = V_A - V_B$ = work done per unit charge in carrying a positive test charge from B to A against the field: $V_{AB} = -\displaystyle\int_B^A \vec E \cdot d\vec l$. Unit: volt (J/C).
- **Absolute potential** $V$ at a point = work per unit charge to bring a test charge from infinity (where $V = 0$) to that point.
- Potential is a **scalar**, so the potentials of many charges simply add (no directions to worry about).
- Work to move a charge $q$ from A to B: $W = q(V_B - V_A)$. Because the field is conservative, $W$ depends only on the end points, not on the path.
```

```formula
- Point charge: $V = \dfrac{Q}{4\pi\varepsilon r}$ (falls as $1/r$, while $E$ falls as $1/r^2$).
- Between two points at distances $r_A$ and $r_B$ from a point charge: $V_{AB} = \dfrac{Q}{4\pi\varepsilon_0}\left(\dfrac{1}{r_A} - \dfrac{1}{r_B}\right)$.
- Charged sphere (radius $a$, charge $Q$): outside $V = \dfrac{Q}{4\pi\varepsilon_0 r}$; on and inside a conducting sphere $V = \dfrac{Q}{4\pi\varepsilon_0 a}$.
- Uniform field (parallel plates): $V = Ed$, so $E = \dfrac{V}{d}$.
```

```example Worked example 1: potential difference near a point charge
A point charge of $10^{-9}$ C is in free space. Find the potential difference between points 10 cm and 20 cm from it.
:::given $\given{Q = 10^{-9}\ \text{C}},\ \given{r_1 = 0.1\ \text{m}},\ \given{r_2 = 0.2\ \text{m}}$
:::find $V_1 - V_2$
:::idea Potential is like height on a hill with the charge on top. Take the two heights and subtract.
:::step $\dfrac{Q}{4\pi\varepsilon_0} = 9 \times 10^9 \times 10^{-9}$.
$= 9$ V·m
:::step Potentials.
$V_1 = \dfrac{9}{0.1} = 90$ V, $V_2 = \dfrac{9}{0.2} = 45$ V
:::step Difference.
$90 - 45 = 45$ V
:::answer $\ans{45\ \text{V}}$ (the nearer point is at the higher potential)
:::remember **V = kQ/r. kQ for 1 nC is 9.**
```

```example Worked example 2: work done does not depend on the path
A 2 μC charge is at the origin. A 5 μC charge is moved from (0, 6, 0) to (3, 3, 3) and then to (3, 0, 0) (metres). Find the total work done.
:::given $\given{Q = 2\ \mu\text{C}},\ \given{q = 5\ \mu\text{C}}$, start distance $\given{6\ \text{m}}$, end distance $\given{3\ \text{m}}$
:::find $W$
:::idea Climbing a hill costs the same by any path. Only start and end count.
:::step Only the end points matter. Start: $r_A = 6$ m; end: $r_B = 3$ m.
$W = q(V_B - V_A) = \dfrac{Qq}{4\pi\varepsilon_0}\left(\dfrac{1}{r_B} - \dfrac{1}{r_A}\right)$
:::step $\dfrac{Qq}{4\pi\varepsilon_0} = 9 \times 10^9 \times 2 \times 10^{-6} \times 5 \times 10^{-6}$.
$= 0.09$ J·m
:::step Bracket.
$\dfrac{1}{3} - \dfrac{1}{6} = \dfrac{1}{6}$
:::answer $\ans{W = 0.09/6 = 0.015\ \text{J} = 15\ \text{mJ}}$
:::remember **W = kQq(1/r_B − 1/r_A).** Coming closer costs work.
```

## E as the negative gradient of V

```formula
- $\vec E = -\nabla V$: the field points "downhill", from high potential to low potential.
- Size of the field = potential gradient (V/m). "Potential gradient" and "field intensity" are the same thing in size.
- Because $\vec E = -\nabla V$ and the curl of a gradient is zero, $\nabla \times \vec E = 0$: the electrostatic field is conservative, $\oint \vec E \cdot d\vec l = 0$.
```

```example Worked example 3: field from a potential
$V = 3x^2y - 2yz$ volts. Find $\vec E$ at $(1, 1, 1)$.
:::given $\given{V = 3x^2y - 2yz}$
:::find $\vec E$ at $(1, 1, 1)$
:::idea The field runs downhill, as steep as the slope in each direction.
:::step Partial derivatives.
$\dfrac{\partial V}{\partial x} = 6xy,\ \dfrac{\partial V}{\partial y} = 3x^2 - 2z,\ \dfrac{\partial V}{\partial z} = -2y$
:::step Values at $(1, 1, 1)$.
$6,\ 1,\ -2$
:::step $\vec E = -\nabla V$.
$\vec E = -6\vec a_x - \vec a_y + 2\vec a_z$
:::answer $\ans{\vec E = -6\vec a_x - \vec a_y + 2\vec a_z\ \text{V/m}}$
:::remember **E = −∇V. Never forget the minus.**
```

## Equipotential surfaces

```remember
- An **equipotential surface** joins points at the same potential. No work is done in moving a charge along it.
- Field lines are always **perpendicular (orthogonal)** to equipotential surfaces. In a uniform field the field lines are parallel straight lines and the equipotentials are parallel planes at right angles to them.
- Equipotentials of a point charge are spheres around it.
- The surface of a conductor is an equipotential.
- For two unequal charges $q$ and $-2q$, the zero-potential surface is where $r_2 = 2r_1$: a sphere (a circle in a plane) around the smaller charge.
- Potential is not proportional to the field: $V$ goes as $1/r$, $E$ as $1/r^2$.
```

```watchout
- $\vec E = -\nabla V$, with a **minus** sign.
- $V_{PQ} = V_P - V_Q$. If P is farther from a positive charge than Q, $V_{PQ}$ is **negative**.
- A point can have zero field but non-zero potential (centre of a charged ring), or zero potential but non-zero field (midpoint between $+q$ and $-q$).
```

![Field lines and equipotentials of a point charge cross at right angles](fig:em1-equip)

## How the exam asks it

- $V = \dfrac{Q}{4\pi\varepsilon r}$, a scalar; potentials add directly.
- Work $= q\,\Delta V$, independent of the path.
- $\vec E = -\nabla V$; uniform field $E = V/d$.
- Field lines ⟂ equipotentials; a conductor is an equipotential body.

**Typical GATE-style question:** The potential is V = 2x² + 3y (volts). The electric field at the point (1, 0) is (A) −4ax − 3ay (B) 4ax + 3ay (C) −2ax − 3ay (D) 0. Answer: (A), because E = −∇V.
