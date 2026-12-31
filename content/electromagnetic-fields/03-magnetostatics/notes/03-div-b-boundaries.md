## The idea: a line without an end

Break a bar magnet in two. You hope to get one piece with only a north pole and one with only a south pole. You get two smaller magnets, each with both. Break again: four magnets. You can go down to a single atom and never find a pole alone.

Why? Because a magnet is not made of poles at all. It is made of **tiny current loops** in its atoms, and the field of a current loop goes in on one side and out on the other. There is nothing at which a line could begin.

![Cut a magnet: every piece has both poles, and every line is a closed loop](fig:em3-divb)

## Magnetic flux

```definition
**Magnetic flux** through a surface is the total $\vec B$ passing through it:
$$\Phi = \int\vec B\cdot d\vec S\quad\text{in weber (Wb)}$$
```

## No magnetic charges: $\nabla\cdot\mathbf B = 0$

Put a closed bag anywhere in a magnetic field. Every line that goes in must also come out, since it has no end inside. So the total is always 0:

```formula
$$\oint\vec B\cdot d\vec S = 0 \quad\Longleftrightarrow\quad \nabla\cdot\vec B = 0$$
$$\nabla\cdot\vec B = \frac{\partial B_x}{\partial x} + \frac{\partial B_y}{\partial y} + \frac{\partial B_z}{\partial z}$$
```

This is **Gauss's law for magnetism**, one of the four Maxwell equations. A field without divergence is called **solenoidal**.

```example Worked example 1: find the unknown (GATE 2013)
$\vec B = 4x\,\vec a_x + 2ky\,\vec a_y + 8\,\vec a_z$ Wb/m². Find $k$.
:::given $\given{\vec B = 4x\,\vec a_x + 2ky\,\vec a_y + 8\,\vec a_z}$
:::find $k$
:::idea Every real $\vec B$ has zero divergence. That gives one equation for one unknown.
:::step The three slopes, each with its own letter.
$4$, $2k$, $0$
:::step Their sum must be 0.
$4 + 2k = 0$
:::answer $\ans{k = -2}$
:::remember **div B = 0 gives the unknown.**
```

```example Worked example 2: which one can be a magnetic field? (GATE 2021)
A: $10x\vec a_x + 20y\vec a_y - 30z\vec a_z$. B: $10y\vec a_x + 20x\vec a_y - 10z\vec a_z$. C: $10z\vec a_x + 20y\vec a_y - 30x\vec a_z$. D: $10x\vec a_x - 30z\vec a_y + 20y\vec a_z$.
:::given four fields
:::find the possible $\vec B$
:::idea Test the divergence of each. Only the slope of a part **along its own letter** counts.
:::step A: $10 + 20 - 30$.
$0$, possible
:::step B, C and D.
$-10$, $20$ and $10$, not possible
:::answer $\ans{\text{only A}}$
:::remember **Magnetic field: divergence 0. Static electric field: curl 0.**
```

```example Worked example 3: in spherical form (GATE 2024)
In free space $\vec H = \dfrac{1}{r^3}(P\cos\theta\,\vec a_r + \sin\theta\,\vec a_\theta)$. Find $P$.
:::given $\given{H_r = P\cos\theta/r^3},\ \given{H_\theta = \sin\theta/r^3}$
:::find $P$
:::idea In free space $\vec B = \mu_0\vec H$, so $\vec H$ also has zero divergence. Use the spherical form.
:::step The $r$ part: $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}(r^2H_r)$ with $r^2H_r = P\cos\theta/r$.
$-P\cos\theta/r^4$
:::step The $\theta$ part: $\dfrac{1}{r\sin\theta}\dfrac{\partial}{\partial\theta}(\sin\theta H_\theta)$ with $\sin^2\theta/r^3$.
$2\cos\theta/r^4$
:::step The sum must be 0.
$-P + 2 = 0$
:::answer $\ans{P = 2}$
:::remember **This is the field of a small current loop (a magnetic dipole): $2\cos\theta$ along $r$, $\sin\theta$ along θ.** The field of a small electric dipole has the same shape.
```

## Boundary conditions

A field line passes from air into iron. What happens to it? We ask the same two small tests as with dielectrics. Only the letters change.

1. **A very flat box across the border.** $\oint\vec B\cdot d\vec S = 0$. Only the two lids count, so the part of $\vec B$ **across** the border is the same: $B_{1n} = B_{2n}$. There is no magnetic charge, so this is always true.
2. **A very thin loop across the border.** $\oint\vec H\cdot d\vec l = I_{\text{enc}}$. Only the two long sides count. If no current runs in the border itself, the part of $\vec H$ **along** the border is the same: $H_{1t} = H_{2t}$. If a surface current $K$ runs there, the difference is $K$.

```formula
| Part | Rule | So |
|---|---|---|
| Across | $B_{1n} = B_{2n}$ | $\mu_1H_{1n} = \mu_2H_{2n}$ |
| Along | $H_{1t} = H_{2t}$ | $\dfrac{B_{1t}}{\mu_1} = \dfrac{B_{2t}}{\mu_2}$ |
| Bending | $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{\mu_1}{\mu_2}$ | angles from the normal |
```

![Lines leave iron almost square to its surface](fig:em3-boundary)

**What this means for iron.** Let $\mu_r = 1000$ and let a line meet the surface inside the iron at 80° from the normal. Then in air $\tan\theta = \tan80^\circ/1000 = 0.0057$, that is 0.3°. So **lines leave iron practically square to its surface**, whatever they do inside. This is the magnetic twin of "$\vec E$ leaves a conductor square to its surface". Machine designers use it: shape the iron, and you have shaped the field in the air gap.

```example Worked example 4: toroid round a wire (GATE 2016)
A ring of soft iron ($\mu_r = 100$) lies round a long wire with current $I$. Compare $B$ just inside and just outside the surface of the ring.
:::given $\given{\mu_r = 100}$
:::find $B_{\text{in}}/B_{\text{out}}$
:::idea The field of the wire runs in circles, and so does the surface of the ring. So the field is **along** the border.
:::step Along the border $H$ is the same.
$H_{\text{in}} = H_{\text{out}}$
:::step $B = \mu H$.
$B_{\text{in}}/B_{\text{out}} = \mu_r$
:::answer $\ans{100}$
:::remember **First ask: along or across? Along: H same. Across: B same.**
```

```example Worked example 5: an iron cylinder along the field (GATE 2017)
A solid iron cylinder stands with its axis along a uniform field in air. What do the lines do?
:::given axis parallel to the field, $\mu_r$ large
:::find the shape of the lines inside
:::idea Iron offers an easy road for flux. Lines from the air around like to go through it.
:::step At the long side the field runs along the surface, so $H$ is the same and $B$ is $\mu_r$ times larger. Many more lines must be inside than would fit in the same air.
extra lines come in
:::step They can only come in through the ends. So near the ends the lines of the surrounding air bend in towards the iron.
they bend towards the axis
:::answer $\ans{\text{the lines bend closer to the cylinder axis}}$ (the answer GATE took)
:::remember **Iron gathers flux.** For an endless cylinder the lines inside would be straight.
```

```example Worked example 6: numbers across a border
The plane $z = 0$ separates iron ($\mu_r = 5$, $z < 0$) from air ($z > 0$). In the iron $\vec B_1 = 10\vec a_x + 2\vec a_z$ mT. No current runs on the border. Find $\vec B_2$ in the air.
:::given $\given{\mu_{r1} = 5},\ \given{\vec B_1 = 10\vec a_x + 2\vec a_z}$
:::find $\vec B_2$
:::idea Across is $z$: $B$ stays. Along is $x$: $H$ stays, so $B/\mu$ stays.
:::step Across.
$B_{2z} = 2$ mT
:::step Along.
$B_{2x} = 10/5 = 2$ mT
:::answer $\ans{\vec B_2 = 2\vec a_x + 2\vec a_z\ \text{mT}}$. In the iron the line leaned 79° from the normal, in the air 45°.
:::remember **In dielectrics E stays along and D across. Here H stays along and B across.**
```

## The reason behind each result

```remember
- **$\nabla\cdot\vec B = 0$:** magnets are made of current loops, so lines have no ends.
- **$B_n$ same:** a flat box, nothing begins inside.
- **$H_t$ same:** a thin loop, no current inside.
- **Lines leave iron square to its surface:** $\mu_r$ is very large.
```

## How the exam asks it

### What APSC asks

```remember
- $\oint\mathbf B\cdot d\mathbf S = 0$, $\nabla\cdot\mathbf B = 0$: no single poles, solenoidal field.
- Normal $B$ is continuous, tangential $H$ is continuous.
```

### What GATE asks

```remember
- An unknown constant from $\nabla\cdot\vec B = 0$, also in cylindrical or spherical form.
- Which field can be a magnetic field.
- $B$ on both sides of an iron surface.
```

```watchout
- Normal **B** is continuous, not normal **H**.
- $\nabla\cdot\vec H = 0$ only where $\mu$ is the same everywhere.
```

**Typical GATE-style question:** ∇ · B = 0 means (A) B is conservative (B) magnetic monopoles do not exist (C) B is zero everywhere (D) current is zero. Answer: (B)
