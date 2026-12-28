In a conductor the charges are free to move, so they keep moving until the field inside is zero. That one fact explains almost everything here: the charge sits on the surface, the whole conductor is at one potential, and the field just outside leaves the surface at right angles. The method of images is a neat trick built on the same idea.

## Current and current density

```formula
$$I = \int_S\vec J\cdot d\vec S, \qquad \vec J = \sigma\vec E\ \ \text{(point form of Ohm's law)}$$
$\sigma$ = conductivity (S/m). For a uniform bar: $R = \dfrac{\ell}{\sigma A}$.
**Continuity equation** (charge is conserved): $$\nabla\cdot\vec J = -\frac{\partial\rho_v}{\partial t}$$
```

## Conductors in electrostatic equilibrium

```remember
In a perfect conductor in electrostatics:
- $\vec E = 0$ **inside**.
- Charge density inside is zero; any excess charge sits on the **surface**.
- The conductor is an **equipotential** body.
- Just outside, $\vec E$ is **normal** to the surface: $E_n = \dfrac{\rho_s}{\varepsilon}$, $E_t = 0$.
- Free charge placed inside a good conductor spreads to the surface in about the **relaxation time** $\tau = \varepsilon/\sigma$ (about $10^{-19}$ s for copper).
```

## Method of images

A charge near a large **grounded conducting plane** produces the same field (in the region above the plane) as the charge plus an **image charge** of opposite sign, placed at the mirror point below the plane. The plane is then exactly at zero potential.

```formula
Charge $+Q$ at height $h$ above a grounded plane $z = 0$ → image $-Q$ at $z = -h$.
The image is used only to find the field **above** the plane; below the plane (inside the conductor) $E = 0$.
```

```example Field between a charge and a ground plane
:::given
$+1$ nC at (0, 0, 0.2) m above the grounded plane $z = 0$; $\varepsilon_0 = 8.85\times10^{-12}$ F/m.
:::find
$E_z$ at (0, 0, 0.1).
:::idea A grounded plate acts like a mirror with an opposite charge behind it. Forget the plate and use the two charges.
:::step Constant $k = 1/4\pi\varepsilon_0$
$8.99\times10^9$
:::step From the real charge (0.1 m above the point, pushing down): $-kQ/0.1^2$
$-899.2$ V/m
:::step Image $-1$ nC at $z = -0.2$ (0.3 m below, pulling down): $-kQ/0.3^2$
$-99.9$ V/m
:::step Add
$-999.1$ V/m
:::answer
**$E_z \approx -999.09$ V/m** (pointing towards the plane).
:::remember **Image: same distance, opposite sign.** Here both push down.
```

```remember
- A line charge parallel to a ground plane → image line charge of opposite sign.
- A charge between two planes at 90° → three images.
- Images are why a transmission line's capacitance to earth is calculated with an image conductor below ground.
```

![Method of images: a charge above a grounded plane](fig:em2-images)

## Poisson's and Laplace's equations

```formula
$$\nabla^2V = -\frac{\rho_v}{\varepsilon}\ \ \text{(Poisson)}, \qquad \nabla^2V = 0\ \ \text{(Laplace, charge-free region)}$$
Solving Laplace's equation with the boundary voltages gives $V$ everywhere; $\vec E = -\nabla V$.
**Uniqueness theorem:** a solution that satisfies Laplace's equation and the boundary conditions is the only one.
```

```example Parallel plates by Laplace
:::given
Plates at $x = 0$ ($V = 0$) and $x = d$ ($V = V_0$), no charge between.
:::find
$V(x)$ and $E$.
:::idea No charge between the plates, so the potential runs in a straight line. Its slope is the field.
:::step $\dfrac{d^2V}{dx^2} = 0$ → integrate twice
$V = Ax + B$
:::step $V(0) = 0$ → $B = 0$; $V(d) = V_0$ → $A = V_0/d$
$V = \dfrac{V_0x}{d}$
:::step $E = -dV/dx$
$-\dfrac{V_0}{d}\hat a_x$
:::answer
**$V = V_0x/d$; uniform field $V_0/d$** pointing from the high-voltage plate to the low one.
:::remember **V = V₀x/d, E = V₀/d.**
```

## How the exam asks it

```remember
- $\mathbf J = \sigma\mathbf E$; $I = \int \mathbf J\cdot d\mathbf S$.
- Inside a conductor in equilibrium: $E = 0$, charge only on the surface, whole body equipotential.
- Just outside: $E$ normal to the surface, $E = \rho_s/\varepsilon$.
- Poisson: $\nabla^2 V = -\rho_v/\varepsilon$; Laplace (charge-free): $\nabla^2 V = 0$.
```

**Typical GATE-style question:** Inside a conductor in electrostatic equilibrium, the electric field is (A) maximum (B) zero (C) equal to the surface field (D) infinite. Answer: (B)
