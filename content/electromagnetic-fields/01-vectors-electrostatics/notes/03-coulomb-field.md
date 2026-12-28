## Coulomb's law

```formula
- Force between two point charges: $F = \dfrac{Q_1Q_2}{4\pi\varepsilon r^2}$, along the line joining them.
- Like charges repel, unlike charges attract.
- $\varepsilon = \varepsilon_0\varepsilon_r$; $\varepsilon_0 = 8.854 \times 10^{-12}$ F/m; $\dfrac{1}{4\pi\varepsilon_0} \approx 9 \times 10^{9}$ m/F.
- In vector form, force on $Q_2$: $\vec F_2 = \dfrac{Q_1Q_2}{4\pi\varepsilon_0 R^2}\vec a_{12}$, where $\vec a_{12}$ is the unit vector from $Q_1$ to $Q_2$.
```

```remember
- Units: permittivity $\varepsilon$ in **F/m** (farad per metre); charge in coulomb (C); one electron carries $1.602 \times 10^{-19}$ C, so 1 C is about $6.24 \times 10^{18}$ electrons.
- In a medium of relative permittivity $\varepsilon_r$ the force becomes $1/\varepsilon_r$ times the force in air.
- **Superposition**: the total force on a charge is the vector sum of the forces from each other charge.
- **Newton's third law**: the forces inside a group of charges add to zero. So if three charges feel forces $\vec F_1, \vec F_2, \vec F_3$ from one another, $\vec F_1 + \vec F_2 + \vec F_3 = 0$.
- **Magnetic poles** follow the same inverse-square law: $F = \dfrac{m_1m_2}{4\pi\mu_0 r^2}$ (pole strengths in Wb). A **unit pole** repels an equal, similar pole 1 m away in vacuum with a force of $\dfrac{1}{4\pi\mu_0}$ N.
```

```example Worked example 1: forces inside a group
Three point charges Q, 2Q and 3Q act on one another. The force on 3Q is $3\vec F$ and the force on 2Q is $2\vec F$. Find the force on Q.
:::given $\given{\vec F_{3Q} = 3\vec F},\ \given{\vec F_{2Q} = 2\vec F}$
:::find $\vec F_Q$
:::idea Three people pull each other on ice: the group as a whole does not move. So all forces add to zero.
:::step The forces are only between the three charges, so they add to zero.
$\vec F_Q + 2\vec F + 3\vec F = 0$
:::answer $\ans{\vec F_Q = -5\vec F}$
:::remember **Inner forces cancel (action = reaction).**
```

## Electric field intensity

```definition
- **Electric field intensity** $\vec E$ = force per unit positive test charge: $\vec E = \dfrac{\vec F}{q}$. Unit: N/C = **V/m**.
- Field of a point charge: $E = \dfrac{Q}{4\pi\varepsilon_0 r^2}$, pointing away from a positive charge and towards a negative charge.
- In vector form, the field at P of a charge $Q$ at point S: $\vec E = \dfrac{Q(\vec r_P - \vec r_S)}{4\pi\varepsilon_0|\vec r_P - \vec r_S|^3}$.
- Field lines start on positive charges and end on negative charges. Where lines are **close together the field is strong**. Lines leave a conductor's surface at right angles.
```

```example Worked example 2: field of a point charge in vector form
A charge of $+1\ \mu$C sits at $(-1, 1, 1)$ m. Find $\vec E$ at $(1, 1, 0)$.
:::given $\given{Q = 10^{-6}\ \text{C at } (-1, 1, 1)},\ \given{P(1, 1, 0)}$
:::find $\vec E$
:::idea Draw the arrow from the charge to the point. Its length gives the strength, its direction the direction.
:::step Vector from the charge to P.
$\vec R = (1 - (-1))\vec a_x + (1 - 1)\vec a_y + (0 - 1)\vec a_z = 2\vec a_x - \vec a_z$
:::step Its length.
$|\vec R| = \sqrt{4 + 1} = \sqrt 5$
:::step Put into $\vec E = \dfrac{Q\vec R}{4\pi\varepsilon_0|\vec R|^3}$; $|\vec R|^3 = 5\sqrt 5$.
$\vec E = \dfrac{10^{-6}(2\vec a_x - \vec a_z)}{4\pi\varepsilon_0 \times 5\sqrt 5}$
:::answer $\ans{\vec E = \dfrac{10^{-6}}{20\sqrt 5\,\pi\varepsilon_0}(2\vec a_x - \vec a_z)\ \text{V/m}}$
:::remember **E = kQ·R/|R|³. The cube, as R is not yet a unit vector.**
```

```example Worked example 3: where is the field zero?
Charges $-5Q$ and $+2Q$ are 50 cm apart. Where on the line through them is the field zero?
:::given $\given{-5Q},\ \given{+2Q},\ \given{d = 0.5\ \text{m}}$
:::find the zero-field point
:::idea Between plus and minus both fields point the same way. Outside they oppose, and the zero lies near the weaker charge, so that nearness makes up for size.
:::step Between unlike charges the two fields point the same way (towards $-5Q$), so they cannot cancel there.
not between them
:::step Outside, the point must be nearer the **smaller** charge, so that its field can match the larger charge's field.
beyond $+2Q$
:::step Let the point be $x$ beyond $+2Q$: $\dfrac{5}{(0.5 + x)^2} = \dfrac{2}{x^2}$.
$\sqrt{5}\,x = \sqrt{2}\,(0.5 + x) \Rightarrow x = \dfrac{0.707}{2.236 - 1.414} \approx 0.86$ m
:::answer $\ans{\text{about 0.86 m beyond the } +2Q \text{ charge}}$
Rule: for unlike charges the zero is outside, on the side of the smaller charge; for like charges it is between them, nearer the smaller one.
:::remember **Unlike: outside, beside the smaller. Like: between.**
```

## Fields of standard charge shapes

```formula
| Charge shape | Field $E$ | Depends on distance as |
|---|---|---|
| Point charge $Q$ | $\dfrac{Q}{4\pi\varepsilon_0 r^2}$ | $1/r^2$ |
| Infinite line charge $\rho_L$ (C/m) | $\dfrac{\rho_L}{2\pi\varepsilon_0 r}$ | $1/r$ |
| Infinite sheet $\rho_s$ (C/m²) | $\dfrac{\rho_s}{2\varepsilon_0}$ | does not depend on distance |
| Ring of charge $Q$, radius $a$, on its axis at height $h$ | $\dfrac{Qh}{4\pi\varepsilon_0(a^2 + h^2)^{3/2}}$ | zero at the centre ($h = 0$) |
| Parallel plates (charges $\pm\rho_s$) | $\dfrac{\rho_s}{\varepsilon_0}$ between, zero outside | uniform |
```

```remember
- At the **centre of a uniform ring** the pulls from opposite sides cancel: the field (and the force on a charge placed there) is **zero**. The potential there is not zero: $V = \dfrac{Q}{4\pi\varepsilon_0 a}$.
- Between parallel plates the field is uniform: $E = V/d$.
- A **neutron** has no charge, so it feels no electric force. Between an electron and a proton the attraction is the same size on both, but the electron is about 1836 times lighter, so it accelerates much faster.
```

```example Worked example 4: zero field from three charges
Charges $Q$ at $(-1, 0, 0)$, $Q$ at $(1, 0, 0)$ and $\alpha Q$ at $(0, -1, 0)$. Find $\alpha$ so that $\vec E = 0$ at $(0, 0.5, 0)$.
:::given $\given{Q, Q, \alpha Q}$, point $\given{(0, 0.5, 0)}$
:::find $\alpha$
:::idea The two equal charges push up together; sideways they cancel. The third, farther off, must pull down just as much.
:::step Each $Q$ is at distance $\sqrt{1 + 0.25} = \sqrt{1.25}$; their x-parts cancel and each y-part is $\dfrac{kQ \times 0.5}{(1.25)^{3/2}}$.
$E_{y,\,\text{both}} = \dfrac{kQ}{(1.25)^{3/2}} = \dfrac{kQ}{1.398} = 0.716\,kQ$ (along $+y$)
:::step The charge $\alpha Q$ is 1.5 m below the point; its field along $+y$ is
$\dfrac{k\alpha Q}{1.5^2} = 0.444\,k\alpha Q$
:::step Add and set to zero.
$0.716 + 0.444\alpha = 0 \Rightarrow \alpha = -1.61$
:::answer $\ans{\alpha \approx -1.6}$ (the third charge must be negative, to pull the field back down)
:::remember **Symmetry first, then only one direction is left.**
```

```watchout
- The field of a positive charge points **away** from it; at a point between two equal positive charges the fields cancel.
- Closely spaced field lines mean a **strong** field, not a weak one.
- Line charge: $1/r$; point charge: $1/r^2$; infinite sheet: no change with distance.
```

## How the exam asks it

- $F = \dfrac{Q_1Q_2}{4\pi\varepsilon r^2}$; $\dfrac{1}{4\pi\varepsilon_0} = 9 \times 10^9$; $\varepsilon$ in F/m.
- $\vec E = \vec F/q$ in V/m; add fields of many charges as vectors.
- Point $1/r^2$, line $1/r$, sheet constant, ring centre zero.
- Forces inside a group of charges add to zero.

**Typical GATE-style question:** If the distance between two point charges is doubled, the force between them becomes (A) double (B) half (C) one-fourth (D) four times. Answer: (C)
