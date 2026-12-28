## Gradient

The **del operator** is $\nabla = \vec a_x\dfrac{\partial}{\partial x} + \vec a_y\dfrac{\partial}{\partial y} + \vec a_z\dfrac{\partial}{\partial z}$. Used on a scalar it gives the gradient.

```definition
- **Gradient** of a scalar $V$: $\nabla V = \dfrac{\partial V}{\partial x}\vec a_x + \dfrac{\partial V}{\partial y}\vec a_y + \dfrac{\partial V}{\partial z}\vec a_z$.
- It is a **vector**. It points in the direction in which $V$ increases fastest; its size is that fastest rate of rise.
- It is perpendicular to the surfaces of constant $V$.
```

## Divergence and the divergence theorem

```definition
- **Divergence** of a vector $\vec A$: $\nabla \cdot \vec A = \dfrac{\partial A_x}{\partial x} + \dfrac{\partial A_y}{\partial y} + \dfrac{\partial A_z}{\partial z}$. The result is a **scalar**.
- It measures how much the field "flows out" of a tiny volume around a point (outflow per unit volume). Positive divergence: a source; negative: a sink; zero: what flows in flows out.
- **Divergence theorem**: $\displaystyle\oint_S \vec A \cdot d\vec S = \int_V (\nabla \cdot \vec A)\,dv$. Total outflow through a closed surface = volume integral of the divergence inside it.
```

```formula
| | Cylindrical $(r, \phi, z)$ | Spherical $(R, \theta, \phi)$ |
|---|---|---|
| Divergence | $\dfrac{1}{r}\dfrac{\partial (rA_r)}{\partial r} + \dfrac{1}{r}\dfrac{\partial A_\phi}{\partial \phi} + \dfrac{\partial A_z}{\partial z}$ | $\dfrac{1}{R^2}\dfrac{\partial (R^2A_R)}{\partial R} + \dfrac{1}{R\sin\theta}\dfrac{\partial (\sin\theta\,A_\theta)}{\partial \theta} + \dfrac{1}{R\sin\theta}\dfrac{\partial A_\phi}{\partial \phi}$ |
| Purely radial field | $\dfrac{1}{r}\dfrac{d(rA_r)}{dr}$ | $\dfrac{1}{R^2}\dfrac{d(R^2A_R)}{dR}$ |
```

```example Worked example 1: divergence of a radial field
For $\vec A = R^{n}\vec a_R$ (spherical), find $\nabla \cdot \vec A$. For which $n$ is it zero?
:::given $\given{A_R = R^n}$
:::find $\nabla \cdot \vec A$
:::idea Divergence asks: does more flow out of a tiny ball than into it? A field that thins out as 1/R² just keeps its amount.
:::step Radial formula.
$\nabla \cdot \vec A = \dfrac{1}{R^2}\dfrac{d}{dR}\left(R^2 \cdot R^n\right) = \dfrac{1}{R^2}\dfrac{d}{dR}R^{n + 2}$
:::step Differentiate.
$= \dfrac{(n + 2)R^{n + 1}}{R^2} = (n + 2)R^{n - 1}$
:::step Zero for every $R$ only when $n + 2 = 0$.
$n = -2$
:::answer $\ans{\nabla \cdot \vec A = (n + 2)R^{n - 1};\ \text{zero for } n = -2}$
The field $\vec a_R/R^2$ (the field of a point charge) has zero divergence everywhere **except at the origin**, where all its "source" sits. Its total outflow through any sphere around the origin is $4\pi$.
:::remember **1/R² has no divergence away from the charge.**
```

```example Worked example 2: divergence theorem
Find the total outflow of $\vec v = x^2\vec a_x + y^2\vec a_y + z\vec a_z$ through the closed cylinder $x^2 + y^2 = 1$, $0 \le z \le 2$.
:::given $\given{\vec v},\ \given{r = 1,\ h = 2}$
:::find $\oint \vec v \cdot d\vec S$
:::idea Instead of adding up the outflow over three surfaces, add up the sources inside. What is odd in x or y cancels.
:::step Divergence.
$\nabla \cdot \vec v = 2x + 2y + 1$
:::step Over a cylinder centred on the z-axis, the terms $2x$ and $2y$ add to zero (as much positive as negative).
$\int (2x + 2y)\,dv = 0$
:::step The constant term gives 1 × volume.
$\int 1\,dv = \pi r^2 h = \pi \times 1 \times 2 = 2\pi$
:::answer $\ans{\oint \vec v \cdot d\vec S = 2\pi}$
:::remember **Outflow = ∫ divergence dv.**
```

## Curl and Stokes' theorem

```definition
- **Curl** of $\vec A$: $\nabla \times \vec A$ = the determinant of $\vec a_x, \vec a_y, \vec a_z$ / $\partial_x, \partial_y, \partial_z$ / $A_x, A_y, A_z$. The result is a **vector**.
- $x$-part: $\dfrac{\partial A_z}{\partial y} - \dfrac{\partial A_y}{\partial z}$; $y$-part: $\dfrac{\partial A_x}{\partial z} - \dfrac{\partial A_z}{\partial x}$; $z$-part: $\dfrac{\partial A_y}{\partial x} - \dfrac{\partial A_x}{\partial y}$.
- It measures how much the field "swirls" (circulates) around a point.
- **Stokes' theorem**: $\displaystyle\oint_L \vec A \cdot d\vec l = \int_S (\nabla \times \vec A) \cdot d\vec S$. Circulation round a closed path = flux of the curl through any surface on that path.
```

```remember
- Two identities that are asked again and again:
  - **curl of a gradient is zero**: $\nabla \times (\nabla V) = 0$ (a zero vector);
  - **divergence of a curl is zero**: $\nabla \cdot (\nabla \times \vec A) = 0$ (a zero scalar).
- **Laplacian** of a scalar: $\nabla^2 V = \nabla \cdot \nabla V = \dfrac{\partial^2 V}{\partial x^2} + \dfrac{\partial^2 V}{\partial y^2} + \dfrac{\partial^2 V}{\partial z^2}$ (a scalar).
- Result types: gradient → vector; divergence → scalar; curl → vector; Laplacian of a scalar → scalar.
```

## Conservative and solenoidal fields

```definition
- **Conservative (irrotational)** field: $\nabla \times \vec A = 0$. Then $\oint \vec A \cdot d\vec l = 0$, the line integral between two points does not depend on the path, and $\vec A$ can be written as the gradient of a scalar. The electrostatic field is conservative: $\nabla \times \vec E = 0$, $\vec E = -\nabla V$.
- **Solenoidal** field: $\nabla \cdot \vec A = 0$. No sources or sinks; field lines close on themselves. The magnetic field is solenoidal: $\nabla \cdot \vec B = 0$.
```

```example Worked example 3: make a field conservative
Find $a$ and $b$ so that $\vec F = (2y + az)\vec a_x + (bx + 3z)\vec a_y + (4x + 3y)\vec a_z$ is conservative.
:::given $\given{F_x = 2y + az},\ \given{F_y = bx + 3z},\ \given{F_z = 4x + 3y}$
:::find $a, b$
:::idea Conservative means: no whirl anywhere. So each of the three curl parts must be zero.
:::step $x$-part of the curl must be zero.
$\dfrac{\partial F_z}{\partial y} - \dfrac{\partial F_y}{\partial z} = 3 - 3 = 0$ ✓
:::step $y$-part.
$\dfrac{\partial F_x}{\partial z} - \dfrac{\partial F_z}{\partial x} = a - 4 = 0 \Rightarrow a = 4$
:::step $z$-part.
$\dfrac{\partial F_y}{\partial x} - \dfrac{\partial F_x}{\partial y} = b - 2 = 0 \Rightarrow b = 2$
:::answer $\ans{a = 4,\ b = 2}$
Shortcut: in a conservative Cartesian field, the coefficient of $y$ in $F_x$ equals the coefficient of $x$ in $F_y$, and so on for each pair.
:::remember **Pair up: y in F_x = x in F_y, and so on.**
```

```example Worked example 4: make a field solenoidal
Find $c$ so that $\vec F = (3x + y)\vec a_x + (2y - z)\vec a_y + (x + cz)\vec a_z$ is solenoidal.
:::given $\given{\vec F}$
:::find $c$
:::idea Solenoidal means: nothing starts, nothing ends. The three slopes must add to zero.
:::step Divergence.
$\nabla \cdot \vec F = 3 + 2 + c$
:::step Set it to zero.
$5 + c = 0$
:::answer $\ans{c = -5}$
:::remember **Conservative: curl 0. Solenoidal: div 0.**
```

```watchout
- "Conservative" goes with **curl = 0**; "solenoidal" goes with **divergence = 0**. Don't swap them.
- $\nabla \cdot (\nabla \times \vec E)$ is the scalar **zero**, not a "null vector": a divergence is always a scalar.
- The field $\vec a_R/R^2$ has zero divergence away from the origin, but its divergence **integrated over a sphere that contains the origin** is $4\pi$ (all the source is at the centre).
```

## How the exam asks it

- Gradient (of a scalar) → vector, points uphill fastest.
- Divergence → scalar, outflow per unit volume; divergence theorem turns a closed-surface integral into a volume integral.
- Curl → vector, swirl; Stokes' theorem turns a closed-path integral into a surface integral.
- curl grad = 0, div curl = 0.
- Conservative: curl = 0 (electrostatic $\vec E$). Solenoidal: divergence = 0 ($\vec B$).

**Typical GATE-style question:** A field with zero curl everywhere is called (A) solenoidal (B) conservative (irrotational) (C) rotational (D) harmonic. Answer: (B)
