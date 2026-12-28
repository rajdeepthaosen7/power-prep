## Electric flux and flux density

```definition
- **Electric flux density** $\vec D = \varepsilon\vec E = \varepsilon_0\varepsilon_r\vec E$, unit C/m². So $E = \dfrac{D}{\varepsilon_0\varepsilon_r}$.
- $\vec D$ depends only on the free charges; $\vec E$ also depends on the medium.
- **Electric flux** through a surface: $\psi = \int_S \vec D \cdot d\vec S$, unit coulomb (C). Only the part of $\vec D$ normal to the surface counts.
- In a homogeneous, isotropic medium $\varepsilon$ is one constant, the same at every point and in every direction.
```

## Gauss's law

```formula
- **Integral form**: $\displaystyle\oint_S \vec D \cdot d\vec S = Q_{\text{enclosed}} = \int_V \rho_v\,dv$.
- **Point (differential) form**: $\nabla \cdot \vec D = \rho_v$; in a homogeneous medium $\nabla \cdot \vec E = \dfrac{\rho_v}{\varepsilon}$ (in free space $\nabla \cdot \vec E = \rho_v/\varepsilon_0$).
- In words: the total electric flux out of any closed surface equals the net (free) charge enclosed by it.
- The flux of $\vec E$ (not $\vec D$) out of the closed surface is $Q/\varepsilon_0$.
```

```remember
- Gauss's law is one of **Maxwell's equations** ($\nabla \cdot \vec D = \rho_v$). Its magnetic partner is $\nabla \cdot \vec B = 0$.
- The flux out depends only on the charge **inside**. Charges outside add as much flux in as they take out.
- The total flux from a charge is the same through any closed surface around it, however large.
- A point charge sitting in an infinite plane sends exactly **half** its flux through each side of the plane.
- To get the charge density from a given field: $\rho_v = \nabla \cdot \vec D = \varepsilon\,\nabla \cdot \vec E$.
```

```example Worked example 1: charge density from a field
Inside a dielectric with $\varepsilon_r = 2$, $\vec E = 3r\,\vec a_r + \dfrac{5}{r}\vec a_\phi$ V/m (cylindrical). Find the volume charge density.
:::given $\given{\varepsilon_r = 2},\ \given{E_r = 3r},\ \given{E_\phi = 5/r},\ \given{E_z = 0}$
:::find $\rho_v$
:::idea Where field lines begin, there is charge. The divergence of D counts them.
:::step Cylindrical divergence.
$\nabla \cdot \vec E = \dfrac{1}{r}\dfrac{\partial}{\partial r}(r \cdot 3r) + \dfrac{1}{r}\dfrac{\partial}{\partial \phi}\left(\dfrac{5}{r}\right) + 0$
:::step Work each term; $E_\phi$ does not depend on $\phi$.
$= \dfrac{6r}{r} + 0 = 6$
:::step $\rho_v = \varepsilon_0\varepsilon_r\,\nabla \cdot \vec E$.
$\rho_v = 2\varepsilon_0 \times 6$
:::answer $\ans{\rho_v = 12\varepsilon_0\ \text{C/m}^3}$
:::remember **ρ = div D. In a cylinder: (1/r)·d(rE_r)/dr.**
```

## Using Gauss's law: sphere, line and sheet

Pick a closed "Gaussian surface" on which $D$ is the same everywhere and points straight out. Then $D \times (\text{area}) = Q_{\text{enclosed}}$.

```formula
| Charge | Gaussian surface | Result |
|---|---|---|
| Point charge $Q$ | sphere of radius $r$ | $D \cdot 4\pi r^2 = Q \Rightarrow E = \dfrac{Q}{4\pi\varepsilon_0 r^2}$ |
| Uniformly charged solid sphere (radius $R$, charge $Q$), **outside** ($r > R$) | sphere of radius $r$ | $E = \dfrac{Q}{4\pi\varepsilon_0 r^2}$ (as if all charge were at the centre) |
| Same sphere, **inside** ($r < R$) | sphere of radius $r$ | enclosed $= Q\dfrac{r^3}{R^3}$, so $E = \dfrac{Qr}{4\pi\varepsilon_0R^3}$ (rises linearly from zero) |
| Infinite line $\rho_L$ | cylinder | $E = \dfrac{\rho_L}{2\pi\varepsilon_0 r}$ |
| Infinite sheet $\rho_s$ | pill-box | $E = \dfrac{\rho_s}{2\varepsilon_0}$ |
```

```example Worked example 2: field inside a charged insulating sphere
A solid insulating sphere of radius $R$ carries total charge $Q$ spread uniformly. Find $E$ at radius $r < R$.
:::given $\given{Q},\ \given{R},\ \given{r < R}$
:::find $E(r)$
:::idea Only the charge **inside** your ball counts. It grows with r³, the surface only with r².
:::step Charge per unit volume.
$\rho_v = \dfrac{Q}{\tfrac{4}{3}\pi R^3}$
:::step Charge inside the Gaussian sphere of radius $r$.
$Q_{\text{enc}} = \rho_v \cdot \tfrac{4}{3}\pi r^3 = Q\dfrac{r^3}{R^3}$
:::step Gauss: $\varepsilon_0E \cdot 4\pi r^2 = Q_{\text{enc}}$.
$E = \dfrac{Qr^3/R^3}{4\pi\varepsilon_0 r^2}$
:::answer $\ans{E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{Qr}{R^3}}$ (zero at the centre, largest at the surface)
:::remember **Inside E ∝ r, outside 1/r².**
```

```example Worked example 3: flux through a plane
Charges of 10 μC and 20 μC lie in the plane $z = 0$. Find the total electric flux through the plane $z = -2$.
:::given $\given{Q_1 = 10\ \mu\text{C}},\ \given{Q_2 = 20\ \mu\text{C}}$, both in $z = 0$
:::find flux through $z = -2$
:::idea Each charge sends half its lines up and half down. An endless plane below catches all of the lower half.
:::step Each charge sends its flux equally up and down; all the downward half crosses the infinite plane $z = -2$.
$\psi = \tfrac{1}{2}(Q_1 + Q_2)$
:::step Add.
$\psi = \tfrac{1}{2}(30\ \mu\text{C})$
:::answer $\ans{\psi = 15\ \mu\text{C}}$
:::remember **Infinite plane: half the charge, wherever it lies.**
```

![Choosing the Gaussian surface for a point, a line and a sheet of charge](fig:em1-gauss)

## Conductors in electrostatics

```remember
- Inside a conductor (in the static state) $\vec E = 0$. Any extra charge moves to the **outer surface**.
- Inside a **hollow** charged conductor (with no charge in the hollow) $E = 0$ everywhere, so the whole conductor and its hollow are at **one potential**, the potential $V$ of the conductor.
- Just outside a conductor, $\vec E$ is **normal** to the surface and $E = \rho_s/\varepsilon_0$.
- A charge $+q$ placed inside a hollow conductor draws $-q$ onto the inner wall and pushes $+q$ to the outer wall: **inside negative, outside positive**. The field in the cavity is due to the inner charges only.
- A charged sphere at potential $V$ (radius $a$) holds $Q = 4\pi\varepsilon_0 aV$; the flux out of any bigger sphere around it is that $Q$.
- Charge crowds at **sharp points** of a conductor, so the field is strongest there (that is why corona starts at sharp edges).
```

```watchout
- Gauss's law counts only the charge **enclosed**. The field at a point can still be made by outside charges; it is the **total flux** that ignores them.
- Inside a solid charged **insulator** the field is not zero (it grows as $r$). Inside a **conductor** (solid or hollow) it is zero.
- $\oint \vec D \cdot d\vec S = Q$, not $Q/\varepsilon_0$. It is the flux of $\vec E$ that equals $Q/\varepsilon_0$.
```

## How the exam asks it

- $\vec D = \varepsilon_0\varepsilon_r\vec E$ (C/m²); flux $\psi = \int\vec D \cdot d\vec S$ (C).
- Gauss: $\oint\vec D \cdot d\vec S = Q_{\text{enc}}$; point form $\nabla \cdot \vec D = \rho_v$.
- Charged insulating sphere: $E \propto r$ inside, $E \propto 1/r^2$ outside.
- Conductors: $E = 0$ inside, charge on the outer surface, field normal at the surface.

**Typical GATE-style question:** The electric field at a distance r from an infinite line charge varies as (A) 1/r² (B) 1/r (C) r (D) independent of r. Answer: (B)
