A surface integral measures how much of a vector field passes through a surface, like the amount of water flowing through a net held in a stream. This is called **flux**. When the surface is closed (a sphere, a cube, a cylinder with its lids), the **divergence theorem of Gauss** turns that flux into a much easier volume integral of the divergence.

## Flux through a surface

```definition
- **Flux** of $\mathbf F$ through a surface $S$: $\quad \displaystyle\iint_S \mathbf F\cdot d\mathbf S = \iint_S \mathbf F\cdot\hat{\mathbf n}\,dS$, where $\hat{\mathbf n}$ is the unit normal to the surface.
- For a closed surface we write $\displaystyle\oiint_S$ and always take $\hat{\mathbf n}$ pointing **outwards**.
- On a flat face the normal is simple: the top face $z = 1$ of a box has $\hat{\mathbf n} = \mathbf k$, the bottom face $z = 0$ has $\hat{\mathbf n} = -\mathbf k$.
```

## The divergence theorem (Gauss)

```formula
- $\displaystyle\oiint_S \mathbf F\cdot d\mathbf S = \iiint_V (\nabla\cdot\mathbf F)\,dV$, where $V$ is the volume inside the closed surface $S$.
- In words: total flux out of a closed surface $=$ total divergence inside it.
- If $\nabla\cdot\mathbf F$ is a constant $c$: flux $= c \times$ (volume).
- If $\nabla\cdot\mathbf F = 0$: the flux out of **any** closed surface is 0.
- Volumes: sphere $\tfrac43\pi a^3$, cube of side $a$: $a^3$, cylinder $\pi a^2 h$.
- In EE: Gauss's law $\oiint \mathbf D\cdot d\mathbf S = Q$ is the same idea with $\nabla\cdot\mathbf D = \rho$.
```

### Why the theorem is true: walls inside don't count

Cut the volume into many tiny boxes. For each box you know from lesson 2: flow out = $(\nabla\cdot\mathbf F)\times$ its volume. Now add all boxes.

Look at a wall between two neighbours. What leaves the left box through it enters the right one: once plus, once minus. **All inner walls cancel.** Only the outer skin is left. So

(sum over all boxes of divergence × volume) = (flow through the skin)

![Inner walls cancel in pairs, only the skin is left](fig:vec-gauss)

This is common sense: what comes out of a house through its doors is what the taps inside have delivered.

```example Worked example 1: the radial field through a sphere
Find $\oiint_S \mathbf r\cdot d\mathbf S$ over the sphere of radius $a$ centred at the origin.
:::given $\nabla\cdot\mathbf r = 3$
:::find $\iiint 3\,dV$
:::idea All that goes out through the skin was made inside.
:::step Divergence theorem.
$3 \times \tfrac43\pi a^3$
:::answer $\ans{4\pi a^3}$. Direct check: on the sphere $\mathbf r\cdot\hat{\mathbf n} = a$, and the area is $4\pi a^2$, so the flux is $a \cdot 4\pi a^2$.
:::remember **∮∮F·dS = ∭∇·F dV.** ∇·r = 3.
```

```example Worked example 2: a constant divergence in a cube
Find $\iiint_V (\nabla\cdot\mathbf F)\,dV$ for $\mathbf F = 2x\,\mathbf i + 3y\,\mathbf j + z\,\mathbf k$ over the unit cube $0 \le x, y, z \le 1$.
:::given $\nabla\cdot\mathbf F = 2 + 3 + 1 = 6$
:::find $6 \times$ volume
:::idea The same source everywhere: times volume.
:::answer $\ans{6 \times 1 = 6}$
:::remember **Constant divergence × volume.**
```

```example Worked example 3: zero divergence
Find the flux of $\mathbf F = y^2\,\mathbf i + x^2\,\mathbf j + 4\,\mathbf k$ out of any closed surface.
:::given $F_1$ has no $x$, $F_2$ has no $y$, $F_3$ has no $z$
:::find $\nabla\cdot\mathbf F$
:::idea No source inside: as much in as out.
:::step Divergence.
$0 + 0 + 0 = 0$
:::answer $\ans{0}$, for a sphere, a cube or any other closed surface.
:::remember **Divergence 0 → flux 0.**
```

```example Worked example 4: a divergence that changes
Find $\oiint \mathbf F\cdot d\mathbf S$ for $\mathbf F = x^2\,\mathbf i + y^2\,\mathbf j + z^2\,\mathbf k$ over the unit cube $0 \le x, y, z \le 1$.
:::given $\nabla\cdot\mathbf F = 2x + 2y + 2z$
:::find $\iiint (2x + 2y + 2z)\,dV$
:::idea It changes, so integrate, one term at a time.
:::step One term at a time.
$\displaystyle\iiint 2x\,dV = 2 \cdot \tfrac12 \cdot 1 \cdot 1 = 1$, and the same for $y$ and $z$
:::answer $\ans{3}$
:::remember **Each 2x gives 1 in the unit cube.**
```

```example Worked example 5: one face on its own
For $\mathbf F = x\,\mathbf i + y\,\mathbf j + z\,\mathbf k$, find the flux through the top face $z = 1$ of the unit cube, and then the total flux out of the cube.
:::given on the top face $\hat{\mathbf n} = \mathbf k$, $z = 1$, area 1
:::find $\iint z\,dA$ on the top, and $\iiint 3\,dV$
:::idea For one face only its own part counts.
:::step Top face.
$\mathbf F\cdot\mathbf k = z = 1$, so the flux $= 1 \times 1 = 1$
:::step Whole cube.
$\nabla\cdot\mathbf F = 3$, volume 1
:::answer $\ans{1 \text{ through the top}, \; 3 \text{ in total}}$. The three faces through the origin give 0 (on $x = 0$, $\mathbf F\cdot(-\mathbf i) = -x = 0$), and the three far faces give 1 each.
:::remember **F·n × area.** Gauss is for the whole skin.
```

```example Worked example 6: a cylinder
Find the flux of $\mathbf F = x\,\mathbf i + y\,\mathbf j$ out of the closed cylinder of radius 2 and height 3.
:::given $\nabla\cdot\mathbf F = 2$
:::find $2 \times \pi a^2 h$
:::idea 2 × volume of the cylinder.
:::answer $\ans{2 \times \pi \cdot 4 \cdot 3 = 24\pi}$
:::remember **2·πa²h.**
```

```remember
- Closed surface: always try the divergence theorem first.
- Constant divergence: flux $=$ divergence $\times$ volume.
- If each component is free of its own variable (like $\sin y\,\mathbf i + \cos x\,\mathbf j + 5\,\mathbf k$), the divergence is 0 and the closed-surface flux is 0.
```

```watchout
- The divergence theorem needs a **closed** surface. For an open surface (one face, a hemisphere with no base) you must either integrate directly or close it and subtract.
- The normal is outward. A face on the "minus" side of the box has $\hat{\mathbf n} = -\mathbf i$, $-\mathbf j$ or $-\mathbf k$.
- Do not confuse the divergence theorem (surface $\leftrightarrow$ volume) with Stokes' theorem (line $\leftrightarrow$ surface).
```

## Exercise 4D

1. Find $\oiint \mathbf r\cdot d\mathbf S$ over the sphere of radius 2.
2. Find the flux of $\mathbf F = 3x\,\mathbf i + 2y\,\mathbf j - z\,\mathbf k$ out of the unit cube.
3. Find the flux of $\mathbf F = (y - z)\,\mathbf i + (z - x)\,\mathbf j + (x - y)\,\mathbf k$ out of any closed surface.
4. Find the flux of $\mathbf F = x^3\,\mathbf i + y^3\,\mathbf j + z^3\,\mathbf k$ out of the unit cube $0 \le x, y, z \le 1$.
5. Find the flux of $\mathbf F = 4x\,\mathbf i - 2y^2\,\mathbf j + z^2\,\mathbf k$ out of the unit cube $0 \le x, y, z \le 1$.
6. Find the flux of $\mathbf r$ out of the closed cylinder of radius 1 and height 2.
7. Find the flux of $\mathbf F = z\,\mathbf k$ out of the sphere of radius $a$.
8. Find the flux of the constant field $\mathbf F = 5\,\mathbf k$ out of a sphere.

**Answers:** 1. $32\pi$ 2. 4 3. 0 4. 3 5. 3 6. $6\pi$ 7. $\tfrac43\pi a^3$ 8. 0
