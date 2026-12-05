## B has no sources: $\nabla\cdot\mathbf B = 0$

```definition
Magnetic flux lines always close on themselves; there are no magnetic "charges" (monopoles). So the net flux out of any closed surface is zero:
$$\oint \mathbf B\cdot d\mathbf S = 0 \quad\Leftrightarrow\quad \nabla\cdot\mathbf B = 0$$
A field with zero divergence is called **solenoidal**.
```

```formula
$$\nabla\cdot\mathbf B = \frac{\partial B_x}{\partial x} + \frac{\partial B_y}{\partial y} + \frac{\partial B_z}{\partial z}$$
```

```example Find k
:::given
$\mathbf B = 4x\,\mathbf a_x + 2ky\,\mathbf a_y + 8\,\mathbf a_z$.
:::find
$k$.
:::step $\partial(4x)/\partial x$
$4$
:::step $\partial(2ky)/\partial y$
$2k$
:::step $\partial(8)/\partial z$
$0$
:::step Sum must be zero
$4 + 2k = 0$
:::answer
$k = -2$.
```

```remember
To test "which of these can be a magnetic field": compute the divergence of each option; only the one with **zero** divergence everywhere is a valid $\mathbf B$.
```

## Boundary conditions

At the surface between two materials ($\mu_1$, $\mu_2$):

```formula
| Component | Rule |
|---|---|
| Normal $B$ | **continuous**: $B_{1n} = B_{2n}$ |
| Tangential $H$ | continuous: $H_{1t} = H_{2t}$ (no surface current) |
| So tangential $B$ | $B_{1t}/\mu_1 = B_{2t}/\mu_2$ |
```

```example Iron cylinder in a uniform field
:::given
Iron cylinder ($\mu_r$ large) with its axis **parallel** to a uniform field $H_0$ in air.
:::find
$H$ and $B$ inside.
:::step Along the side surface the field is tangential
$H_{inside} = H_0$ (tangential $H$ continuous)
:::step $B$ inside
$B = \mu_0\mu_rH_0$
:::answer
Same $H$ as outside, $B$ is $\mu_r$ times larger. (If the axis were across the field, normal $B$ would be continuous and $H$ inside would be smaller.)
```

## Force on a moving charge (Lorentz force)

```formula
$$\mathbf F = q(\mathbf E + \mathbf v\times\mathbf B)$$
- The electric part $q\mathbf E$ acts even on a charge at rest.
- The magnetic part $q\mathbf v\times\mathbf B$ is **perpendicular** to the velocity, so it changes the **direction** of motion but does **no work** (speed unchanged).
```

```example Cross product
:::given
$q > 0$, $\mathbf v = 5\hat x$, $\mathbf E = 4\hat y$, $\mathbf B = -6\hat z$.
:::find
Net force direction.
:::step $\hat x\times\hat z = -\hat y$, so $\mathbf v\times\mathbf B = 5\times(-6)(-\hat y)$
$+30\hat y$
:::step Add $\mathbf E$
$4\hat y + 30\hat y = 34\hat y$
:::answer
$\mathbf F = 34q\,\hat y$: the charge is pushed along $+y$.
```

```remember
- For an **electron**, $q = -e$: $\mathbf F = -e(\mathbf E + \mathbf u\times\mathbf B)$.
- Cyclic order for cross products: $\hat x\times\hat y = \hat z$, $\hat y\times\hat z = \hat x$, $\hat z\times\hat x = \hat y$; reverse the order → minus sign.
```

```watchout
- Normal $B$ is continuous, normal $H$ is not.
- Keep the sign of $q$ (electron!) and the order $\mathbf v\times\mathbf B$.
```
