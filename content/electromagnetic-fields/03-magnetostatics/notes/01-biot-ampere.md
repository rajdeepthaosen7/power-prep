## Magnetic field of a current

```definition
- $\mathbf H$ = **magnetic field intensity**, unit A/m. It depends only on the currents.
- $\mathbf B$ = **magnetic flux density**, unit tesla (T = Wb/m²). In a material $\mathbf B = \mu\mathbf H = \mu_0\mu_r\mathbf H$, with $\mu_0 = 4\pi\times10^{-7}$ H/m.
- $\mathbf J$ = **current density**, current per unit area (A/m²); $I = \int \mathbf J\cdot d\mathbf S$.
```

## Biot–Savart law

```formula
$$d\mathbf H = \frac{I\,d\mathbf l\times\hat{\mathbf R}}{4\pi R^2}$$
A small piece of wire $d\mathbf l$ carrying $I$ makes a field at distance $R$; direction by the **right-hand rule** (thumb along current, fingers curl along $\mathbf H$).
```

```formula
| Current shape | $H$ |
|---|---|
| Infinite straight wire, distance $r$ | $\dfrac{I}{2\pi r}$ (circles around the wire) |
| Finite wire, angles $\alpha_1, \alpha_2$ at the ends | $\dfrac{I}{4\pi r}(\sin\alpha_2 - \sin\alpha_1)$ |
| Centre of a circular loop, radius $a$ | $\dfrac{I}{2a}$ |
| Axis of a loop, height $h$ | $\dfrac{Ia^2}{2(a^2+h^2)^{3/2}}$ |
| Long solenoid, $n$ turns per metre | $nI$ inside, ≈ 0 outside |
| Infinite sheet, $\mathbf K$ A/m | $\dfrac{K}{2}$ on each side |
```

## Ampère's circuital law

```formula
$$\oint \mathbf H\cdot d\mathbf l = I_{enc} \qquad\text{(point form: } \nabla\times\mathbf H = \mathbf J\text{)}$$
The line integral of $\mathbf H$ around any closed path = the current passing through that path.
```

Use it when the current has symmetry (long wire, cylinder, coaxial cable, solenoid, toroid): choose a path on which $H$ is constant.

```example Field inside a cylinder with non-uniform current
:::given
Long cylinder of radius $b$ along $z$; $\mathbf J = J_a r^3\hat z$ for $r < b$.
:::find
$H$ at radius $r < b$.
:::step Current inside radius $r$: ring area $2\pi r'\,dr'$
$I_{enc} = \int_0^r J_a r'^3\cdot2\pi r'\,dr'$
:::step Integrate $r'^4$
$2\pi J_a\dfrac{r^5}{5}$
:::step Ampère: $H\cdot2\pi r = I_{enc}$
$H = \dfrac{2\pi J_ar^5/5}{2\pi r}$
:::step Simplify
$H = \dfrac{J_ar^4}{5}$
:::answer
$\mathbf H = \dfrac{J_ar^4}{5}\hat\phi$. Check: at $r = 0$ it is 0 ✓ (no enclosed current).
```

## Two parallel currents

```remember
- **Same** direction: the fields of the two wires **cancel** on the line midway between them ($H = 0$ there) and the wires **attract**.
- **Opposite** directions: fields **add** midway; the wires **repel**.
- Force per metre between two wires: $F/l = \dfrac{\mu_0I_1I_2}{2\pi d}$.
- Two wide strips carrying $+I$ and $-I$ (like a parallel-plate line): the field is $K = I/w$ between them and nearly **zero outside**; inductance per metre $= \mu_0 d/w$.
```

```watchout
- $H = I/2\pi r$ is for an **infinite** wire; for a finite one use the angle formula.
- With non-uniform $\mathbf J$, integrate to get $I_{enc}$; do not multiply $J$ by area.
```
