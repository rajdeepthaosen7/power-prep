## Currents make magnetic fields

In Chapter 1 we studied **static charges** and their electric field. Now the charges move steadily: a **steady (DC) current**. A steady current produces a **magnetic field** that does not change with time. The study of such fields is **magnetostatics**.

```definition
- $\mathbf H$ = **magnetic field intensity**. Unit: ampere per metre (A/m). It depends only on the currents that make it.
- $\mathbf B$ = **magnetic flux density**. Unit: tesla (T) = weber per square metre (Wb/m²). It is what exerts force on moving charges.
- In a material: $\mathbf B = \mu\mathbf H = \mu_0\mu_r\mathbf H$, with $\mu_0 = 4\pi\times10^{-7}$ H/m (free space) and $\mu_r$ the **relative permeability** (1 for air, hundreds or thousands for iron).
- **Current density** $\mathbf J$ (A/m²): current per unit cross-section area; $I = \int\mathbf J\cdot d\mathbf S$.
```

Compare with electrostatics: $\mathbf E$ (from charges) ↔ $\mathbf H$ (from currents); $\mathbf D = \varepsilon\mathbf E$ ↔ $\mathbf B = \mu\mathbf H$.

## The Biot–Savart law

The Biot–Savart law gives the field of a **small piece** of current; the field of a whole wire is the sum (integral) of all pieces.

```formula
$$d\mathbf H = \frac{I\,d\mathbf l\times\hat{\mathbf a}_R}{4\pi R^2}$$
$I\,d\mathbf l$ = a small current element; $R$ = distance from it to the point; $\hat{\mathbf a}_R$ = unit vector from the element to the point.
```

What it says in words:
- the field falls as $1/R^2$ (like Coulomb's law);
- it is **perpendicular** to both the current and the line to the point (the cross product), so the field lines **circle** round the current;
- a point straight along the line of the current ($d\mathbf l$ parallel to $\hat{\mathbf a}_R$) gets **no** field from that element.

```remember
**Right-hand rule:** hold the wire with the right thumb along the current; the curled fingers show the direction of $\mathbf H$ (and $\mathbf B$).
```

## Standard results

```formula
| Current | $H$ at the point |
|---|---|
| Infinite straight wire, distance $\rho$ | $\dfrac{I}{2\pi\rho}$ (circles round the wire) |
| Finite straight wire, end angles $\alpha_1$, $\alpha_2$ | $\dfrac{I}{4\pi\rho}(\sin\alpha_2 - \sin\alpha_1)$ |
| Centre of a circular loop, radius $a$ | $\dfrac{I}{2a}$ (along the axis) |
| On the axis of a loop, height $h$ | $\dfrac{Ia^2}{2(a^2 + h^2)^{3/2}}$ |
| Long solenoid, $n$ turns per metre | $nI$ inside (uniform), ≈ 0 outside |
| Infinite current sheet, $K$ A/m | $\dfrac K2$ on each side, parallel to the sheet |
```

The infinite-wire result follows from the finite-wire formula: an infinite wire has $\alpha_2 = 90^\circ$, $\alpha_1 = -90^\circ$, so $\sin\alpha_2 - \sin\alpha_1 = 2$ and $H = \dfrac{2I}{4\pi\rho} = \dfrac{I}{2\pi\rho}$.

```example Field near a long wire
:::given
Long straight wire, 10 A; point 5 cm away; air.
:::find
$H$ and $B$.
:::idea The field runs in circles round the wire and gets weaker as the circle grows.
:::step $2\pi\rho = 2\times3.1416\times0.05$
$0.314$ m
:::step $H = 10/0.314$
$31.8$ A/m
:::step $B = \mu_0H = 4\pi\times10^{-7}\times31.8$
$4\times10^{-5}$ T $= 40\ \mu$T
:::answer
$H = 31.8$ A/m, $B = 40\ \mu$T (comparable to the Earth's field). Shortcut: $B = \dfrac{\mu_0I}{2\pi\rho} = \dfrac{2\times10^{-7}I}{\rho}$.
:::remember **H = I/2πρ; B in air: 2·10⁻⁷·I/ρ.**
```

## Two parallel wires

Each wire's field circles round it. Midway between two wires:

```remember
- **Same direction** currents: the two fields point **opposite** ways at the midpoint and **cancel** → $H = 0$ all along the midline. The wires **attract**.
- **Opposite** currents: the fields **add** at the midpoint → $H = 2\times\dfrac{I}{2\pi(d/2)} = \dfrac{2I}{\pi d}$. The wires **repel**.
- Force per metre between them: $\dfrac{F}{l} = \dfrac{\mu_0I_1I_2}{2\pi d}$ (this defines the ampere: 1 A in each, 1 m apart → $2\times10^{-7}$ N/m).
```

```example Midway between opposite currents
:::given
Two long wires 10 cm apart, 5 A in opposite directions.
:::find
$H$ midway.
:::idea Right hand on both wires: between opposite currents both fields point the same way.
:::step Distance from each wire
$0.05$ m
:::step One wire: $5/(2\pi\times0.05)$
$15.9$ A/m
:::step Both add
$31.8$ A/m
:::answer
31.8 A/m. (Same direction → 0.)
:::remember **Opposite: add in the middle. Same way: cancel.**
```

## How the exam asks it

```remember
- $\mathbf B = \mu\mathbf H$; $\mu_0 = 4\pi\times10^{-7}$ H/m.
- Biot–Savart: $d\mathbf H = I\,d\mathbf l\times\hat{\mathbf a}_R/4\pi R^2$; right-hand rule.
- Long wire $I/2\pi\rho$; loop centre $I/2a$; solenoid $nI$; sheet $K/2$.
- Parallel same-direction currents: zero field midway, attract.
```

```watchout
- $I/2\pi\rho$ is only for an **infinite** wire.
- Loop centre is $I/2a$ (radius $a$), not $I/2\pi a$.
```

**Typical GATE-style question:** The magnetic field at the centre of a circular loop of radius a carrying current I is (A) I/(2a) (B) I/(2πa) (C) μ₀I/(2a) (D) μ₀I/(4πa). Answer: (C)
