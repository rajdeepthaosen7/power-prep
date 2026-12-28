## Magnetic flux

```definition
**Magnetic flux** through a surface is the total $\mathbf B$ passing through it:
$$\Phi = \int\mathbf B\cdot d\mathbf S \quad\text{(weber, Wb)}$$
```

## No magnetic charges: $\nabla\cdot\mathbf B = 0$

Electric field lines start on positive charges and end on negative charges. **Magnetic field lines have no start or end**: they always form **closed loops**. Cut a bar magnet in half and you get two smaller magnets, never a lone N or S pole. There are no **magnetic monopoles**.

So whatever flux goes into any closed surface also comes out of it:

```formula
$$\oint\mathbf B\cdot d\mathbf S = 0 \quad\Longleftrightarrow\quad \nabla\cdot\mathbf B = 0$$
This is **Gauss's law for magnetism** (one of Maxwell's equations). A field with zero divergence everywhere is called **solenoidal**.
```

In Cartesian coordinates:

```formula
$$\nabla\cdot\mathbf B = \frac{\partial B_x}{\partial x} + \frac{\partial B_y}{\partial y} + \frac{\partial B_z}{\partial z}$$
```

```example Find the unknown constant
:::given
$\mathbf B = 4x\,\mathbf a_x + 2ky\,\mathbf a_y + 8\,\mathbf a_z$ Wb/m².
:::find
$k$.
:::idea There is no single north pole, so magnetic lines never begin or end. The divergence is zero everywhere.
:::step $\partial(4x)/\partial x$
$4$
:::step $\partial(2ky)/\partial y$
$2k$
:::step $\partial(8)/\partial z$
$0$
:::step Divergence must be zero
$4 + 2k = 0$
:::answer
$k = -2$.
:::remember **div B = 0 gives the unknown.**
```

```example Which one can be a magnetic field?
:::given
A: $10x\hat x + 20y\hat y - 30z\hat z$; B: $10y\hat x + 20x\hat y - 10z\hat z$; C: $10z\hat x + 20y\hat y - 30x\hat z$; D: $10x\hat x - 30z\hat y + 20y\hat z$.
:::find
The valid $\mathbf B$.
:::idea Test each one: the three slopes must add up to zero.
:::step A: $10 + 20 - 30$
$0$ ✓
:::step B: $0 + 0 - 10$
$-10$
:::step C: $0 + 20 + 0$
$20$
:::step D: $10 + 0 + 0$
$10$
:::answer
Only **A** has zero divergence.
:::remember **Only slopes of its own letter count: ∂B_x/∂x, …**
```

```remember
- To test "can this be a magnetic field?" → check **divergence = 0**.
- To test "can this be a static electric field?" → check **curl = 0**.
```

## Boundary conditions

At the surface between two magnetic materials (permeabilities $\mu_1$ and $\mu_2$), split each field into a **normal** part (across the surface) and a **tangential** part (along the surface).

1. **Normal $B$ is continuous.** Take a very flat closed box across the surface: $\oint\mathbf B\cdot d\mathbf S = 0$ leaves only the top and bottom faces, so $B_{1n} = B_{2n}$. (This comes from $\nabla\cdot\mathbf B = 0$.)
2. **Tangential $H$ is continuous** (when no surface current flows). Take a very thin rectangle across the surface: $\oint\mathbf H\cdot d\mathbf l = 0$ leaves only the two long sides, so $H_{1t} = H_{2t}$.

```formula
| Component | Rule | Consequence |
|---|---|---|
| Normal | $B_{1n} = B_{2n}$ | $\mu_1H_{1n} = \mu_2H_{2n}$ |
| Tangential | $H_{1t} = H_{2t}$ | $\dfrac{B_{1t}}{\mu_1} = \dfrac{B_{2t}}{\mu_2}$ |
| Refraction | $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{\mu_1}{\mu_2}$ | angles from the normal |
```

```example Iron cylinder along a field
:::given
A long solid iron cylinder is placed with its axis **parallel** to a uniform field $H_0$ in air.
:::find
The field inside.
:::idea The field runs along the iron's side, and along a border H stays the same.
:::step On the side surface the field is tangential
$H_{inside} = H_0$
:::step $B$ inside
$\mu_0\mu_rH_0$, uniform
:::answer
The lines stay **straight and uniform** inside (same $H$, $B$ is $\mu_r$ times larger). Bending would happen only where lines cross a surface at an angle.
This is for a very long cylinder. A real one has ends, and there the lines from the air bend **in towards the axis** to enter the iron. GATE 2017 (Set 1, Q4) asked for this and took "bend closer to the cylinder axis" as the answer.
:::remember **Parallel: H same, B μᵣ times.**
```

```example Toroid round a wire
:::given
A soft-iron toroid ($\mu_r = 100$) is concentric with a long straight wire carrying $I$.
:::find
Ratio of $B$ just inside and just outside the toroid surface.
:::idea The wire's field runs along the ring's surface. So H is the same on both sides and only B jumps.
:::step The wire's $H = I/2\pi\rho$ circles the wire, i.e. along the toroid surface (tangential)
$H_{in} = H_{out}$
:::step $B = \mu H$
$\dfrac{B_{in}}{B_{out}} = \dfrac{\mu_0\mu_rH}{\mu_0H}$
:::answer
100.
:::remember **H_t same → B ratio = μᵣ.**
```

## How the exam asks it

```remember
- $\Phi = \int\mathbf B\cdot d\mathbf S$; $\oint\mathbf B\cdot d\mathbf S = 0$; $\nabla\cdot\mathbf B = 0$ (no monopoles, solenoidal).
- Normal $B$ continuous; tangential $H$ continuous.
- A field along a surface: same $H$ both sides, $B$ ratio $= \mu$ ratio.
```

```watchout
- Normal **B** is continuous, not normal **H**.
- "Divergence zero" tests a magnetic field; "curl zero" tests an electrostatic field.
```

**Typical GATE-style question:** ∇ · B = 0 means (A) B is conservative (B) magnetic monopoles do not exist (C) B is zero everywhere (D) current is zero. Answer: (B)
