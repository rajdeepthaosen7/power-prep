## Scalars, vectors and unit vectors

```definition
- A **scalar** has size only: charge, potential, energy, temperature.
- A **vector** has size and direction: force, electric field $\vec E$, flux density $\vec D$, $\vec B$.
- A **unit vector** has size 1 and only shows a direction. $\vec a_A = \dfrac{\vec A}{|\vec A|}$.
- In Cartesian form $\vec A = A_x\vec a_x + A_y\vec a_y + A_z\vec a_z$ and $|\vec A| = \sqrt{A_x^2 + A_y^2 + A_z^2}$.
- The **distance vector** from point P to point Q is $\vec R_{PQ} = \vec r_Q - \vec r_P$ (end minus start).
```

```example Worked example 1: unit vector from one point to another
Find the unit vector from P(1, 2, 3) towards Q(3, 0, 4).
:::given $\given{P(1, 2, 3)},\ \given{Q(3, 0, 4)}$
:::find $\vec a_{PQ}$
:::idea A unit vector only says "this way". So take end minus start, and divide by the length.
:::step Distance vector = end minus start.
$\vec R = (3 - 1)\vec a_x + (0 - 2)\vec a_y + (4 - 3)\vec a_z = 2\vec a_x - 2\vec a_y + \vec a_z$
:::step Its length.
$|\vec R| = \sqrt{4 + 4 + 1} = 3$
:::step Divide the vector by its length.
$\vec a_{PQ} = \dfrac{2\vec a_x - 2\vec a_y + \vec a_z}{3}$
:::answer $\ans{\vec a_{PQ} = \tfrac{2}{3}\vec a_x - \tfrac{2}{3}\vec a_y + \tfrac{1}{3}\vec a_z}$
:::remember **End − start, then ÷ length.**
```

## Dot and cross products

```formula
| | Dot product $\vec A \cdot \vec B$ | Cross product $\vec A \times \vec B$ |
|---|---|---|
| Result | a scalar | a vector, perpendicular to both $\vec A$ and $\vec B$ |
| Size | $AB\cos\theta$ | $AB\sin\theta$ |
| Cartesian form | $A_xB_x + A_yB_y + A_zB_z$ | determinant of $\vec a_x, \vec a_y, \vec a_z$ / $A_x, A_y, A_z$ / $B_x, B_y, B_z$ |
| Order | $\vec A \cdot \vec B = \vec B \cdot \vec A$ | $\vec A \times \vec B = -\vec B \times \vec A$ |
| Parallel vectors | $AB$ (largest) | zero |
| Perpendicular vectors | zero | $AB$ (largest) |
```

```remember
- Unit vectors: $\vec a_x \cdot \vec a_x = 1$, $\vec a_x \cdot \vec a_y = 0$.
- Cyclic order $x \to y \to z \to x$: $\vec a_x \times \vec a_y = \vec a_z$, $\vec a_y \times \vec a_z = \vec a_x$, $\vec a_z \times \vec a_x = \vec a_y$. Going backwards gives a minus sign: $\vec a_y \times \vec a_x = -\vec a_z$.
- $\vec a_x \times \vec a_x = 0$ (a vector crossed with itself is zero).
- $|\vec A \cdot \vec B| \le |\vec A||\vec B|$. The dot product is positive for $\theta < 90°$, zero at $90°$ and negative for $\theta > 90°$.
- $\vec A \cdot \vec B$ = (size of $\vec A$) × (projection of $\vec B$ on $\vec A$). The projection of $\vec B$ on $\vec A$ is $\vec B \cdot \vec a_A$.
- Work $= \vec F \cdot \vec d$ (a dot product); force on a current $= I\vec L \times \vec B$ (a cross product).
```

```example Worked example 2: angle between two vectors
$\vec A = 3\vec a_x + 4\vec a_y$ and $\vec B = 4\vec a_x - 3\vec a_y + 5\vec a_z$. Find the angle between them.
:::given $\given{\vec A = (3, 4, 0)},\ \given{\vec B = (4, -3, 5)}$
:::find $\theta$
:::idea The dot product asks how much two arrows point the same way. Zero means not at all: they stand square.
:::step Dot product.
$\vec A \cdot \vec B = 12 - 12 + 0 = 0$
:::step A zero dot product means $\cos\theta = 0$.
$\theta = 90°$
:::answer $\ans{\theta = 90°}$ (the two vectors are perpendicular)
:::remember **A·B = 0 → 90°.**
```

## Coordinate systems

```formula
| System | Coordinates | Unit vectors | Small volume $dv$ |
|---|---|---|---|
| Cartesian | $x, y, z$ | $\vec a_x, \vec a_y, \vec a_z$ | $dx\,dy\,dz$ |
| Cylindrical | $r$ (distance from the z-axis), $\phi$, $z$ | $\vec a_r, \vec a_\phi, \vec a_z$ | $r\,dr\,d\phi\,dz$ |
| Spherical | $R$ (distance from the origin), $\theta$ (from the z-axis), $\phi$ | $\vec a_R, \vec a_\theta, \vec a_\phi$ | $R^2\sin\theta\,dR\,d\theta\,d\phi$ |
```

```remember
- In every system the three unit vectors are at right angles to one another, so $\vec a_r \cdot \vec a_\theta = 0$ and $\vec a_r \times \vec a_\theta = \vec a_\phi$ (spherical).
- Cylindrical ↔ Cartesian: $x = r\cos\phi$, $y = r\sin\phi$, $r = \sqrt{x^2 + y^2}$.
- Spherical ↔ Cartesian: $x = R\sin\theta\cos\phi$, $y = R\sin\theta\sin\phi$, $z = R\cos\theta$.
- Surface of a sphere $= 4\pi R^2$; curved surface of a cylinder $= 2\pi r h$; volume of a sphere $= \tfrac{4}{3}\pi R^3$.
- Use cylindrical coordinates for wires and line charges, spherical for point charges and spheres.
```

```watchout
- $\vec a_r$, $\vec a_\phi$ (and $\vec a_R$, $\vec a_\theta$) change direction from point to point; $\vec a_x, \vec a_y, \vec a_z$ do not.
- $\vec a_x \times \vec a_x = 0$, not 1. It is the **dot** product $\vec a_x \cdot \vec a_x$ that equals 1.
```

## How the exam asks it

- A unit vector = vector ÷ its length; distance vector = end point − start point.
- Dot product: scalar, $AB\cos\theta$, zero for perpendicular vectors.
- Cross product: vector, $AB\sin\theta$, zero for parallel vectors, changes sign when the order is changed.
- Use cylindrical coordinates for lines and wires, spherical for points and spheres.

**Typical GATE-style question:** If A · B = 0 for two non-zero vectors, then A and B are (A) parallel (B) perpendicular (C) equal (D) opposite. Answer: (B)
