Lesson 4 linked a closed surface to the volume inside it. This lesson links a closed **curve** to the surface it encloses. In the plane this is **Green's theorem**; in space it is **Stokes' theorem**. Both say the same thing: the total swirl inside a loop equals the circulation round the loop. GATE asks both for direct use and for matching the theorem names to their formulas.

## Green's theorem in the plane

```formula
- $\displaystyle\oint_C (P\,dx + Q\,dy) = \iint_R \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dx\,dy$
- $C$ is a closed curve taken **counter-clockwise**, and $R$ is the region inside it.
- **Area of $R$** $= \displaystyle\iint_R dx\,dy = \oint_C x\,dy = -\oint_C y\,dx = \frac12\oint_C (x\,dy - y\,dx)$.
- Clockwise round the curve changes every sign above.
```

### Why Green's theorem is true: whirls inside don't count

The same trick, one dimension lower. Cut the region into tiny squares. For each one we know from lesson 2: circulation = $\left(\dfrac{\partial Q}{\partial x} - \dfrac{\partial P}{\partial y}\right)\times$ its area. Add all squares. Each inner edge is walked twice, in opposite directions, so it cancels. Only the outer boundary is left.

![Inner edges are walked both ways and cancel; the boundary is left](fig:vec-green)

**And the area formulas?** Choose $P$ and $Q$ so that $Q_x - P_y = 1$. Then the right side is just the area. With $Q = x, P = 0$ you get $\oint x\,dy$. With $P = -y, Q = 0$ you get $-\oint y\,dx$. Half of each gives the third form.

```example Worked example 1: twice the area
Find $\oint_C (-y\,dx + x\,dy)$ counter-clockwise round the circle of radius 3.
:::given $P = -y$, $Q = x$
:::find $\iint \left(\dfrac{\partial Q}{\partial x} - \dfrac{\partial P}{\partial y}\right)dA$
:::idea All small whirls inside add up to the big way round.
:::step The integrand.
$1 - (-1) = 2$
:::answer $\ans{2 \times \pi \cdot 3^2 = 18\pi}$
:::remember **∮P dx + Q dy = ∬(Q_x − P_y)dA.**
```

```example Worked example 2: area of an ellipse
Use $\tfrac12\oint (x\,dy - y\,dx)$ to find the area inside $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$.
:::given $x = a\cos t$, $y = b\sin t$, $0 \le t \le 2\pi$
:::find $\tfrac12\int_0^{2\pi}(x\,y' - y\,x')\,dt$
:::idea This also gives an area by walking round the edge.
:::step Put in.
$x\,dy - y\,dx = ab\cos^2 t\,dt + ab\sin^2 t\,dt = ab\,dt$
:::answer $\ans{\tfrac12 \cdot ab \cdot 2\pi = \pi ab}$
:::remember **½∮(x dy − y dx) = πab.**
```

```example Worked example 3: a square
Find $\oint_C (x^2 - y)\,dx + (x + y^2)\,dy$ counter-clockwise round the square with corners $(0,0)$, $(1,0)$, $(1,1)$, $(0,1)$.
:::given $P = x^2 - y$, $Q = x + y^2$
:::find $\iint (Q_x - P_y)\,dA$
:::idea One small integral in place of four sides.
:::step The integrand.
$1 - (-1) = 2$
:::answer $\ans{2 \times 1 = 2}$. Doing the four sides one by one gives the same answer with much more work.
:::remember **2 × area.**
```

## Stokes' theorem

```formula
- $\displaystyle\oint_C \mathbf F\cdot d\mathbf r = \iint_S (\nabla\times\mathbf F)\cdot d\mathbf S$, where $S$ is any surface whose edge is $C$.
- The direction round $C$ and the normal of $S$ follow the right-hand rule: fingers along $C$, thumb along $\hat{\mathbf n}$. Counter-clockwise seen from above means $\hat{\mathbf n} = \mathbf k$.
- If $\nabla\times\mathbf F = \mathbf 0$, the circulation round every closed loop is 0.
- Green's theorem is Stokes' theorem for a flat region in the $xy$-plane.
```

### From Green to Stokes

Bend the flat region into a bowl. Cover the bowl with tiny loops. Each has a circulation of (curl through it) × area. Inner edges cancel again, and the rim is left. The bowl may have **any** shape, as long as the rim is the same. This is a great help: choose the simplest surface, usually the flat disc.

```remember
One idea, four names. **The sum of the small changes inside = what you see at the edge.**

- A line: $\int_a^b f'\,dx = f(b) - f(a)$
- A path: $\int\nabla\phi\cdot d\mathbf r = \phi(B) - \phi(A)$
- A surface: curl inside = circulation round the rim (Green, Stokes)
- A volume: divergence inside = flux through the skin (Gauss)
```

```example Worked example 4: Stokes on a circle in a plane
Find $\oint_C \mathbf F\cdot d\mathbf r$ for $\mathbf F = yz\,\mathbf i$ counter-clockwise round $x^2 + y^2 = 1$ in the plane $z = 1$.
:::given $\nabla\times\mathbf F = \left(0, \dfrac{\partial(yz)}{\partial z}, -\dfrac{\partial(yz)}{\partial y}\right) = (0, y, -z)$
:::find $\iint (\nabla\times\mathbf F)\cdot\mathbf k\,dA$ over the disc
:::idea The same in space, with the curl through the surface.
:::step On the disc $z = 1$, $\hat{\mathbf n} = \mathbf k$.
$(\nabla\times\mathbf F)\cdot\mathbf k = -z = -1$
:::answer $\ans{-1 \times \pi = -\pi}$. Line check: on $z = 1$ the integral is $\oint y\,dx = -(\text{area}) = -\pi$.
:::remember **∮F·dr = ∬curl F · dS.**
```

```example Worked example 5: a gradient field round a loop
Find $\oint_C \nabla(x^2y + z)\cdot d\mathbf r$ round any closed curve.
:::given $\nabla\times(\nabla\phi) = \mathbf 0$
:::find the circulation
:::idea A hill: go round and you are back at the same height.
:::answer $\ans{0}$
:::remember **∮∇φ·dr = 0.**
```

## The four integral theorems side by side

```formula
- **Gauss's law (electrostatics):** $\oiint_S \mathbf D\cdot d\mathbf S = Q$ (charge enclosed).
- **Divergence theorem:** $\iiint_V (\nabla\cdot\mathbf A)\,dV = \oiint_S \mathbf A\cdot d\mathbf S$.
- **Stokes' theorem:** $\iint_S (\nabla\times\mathbf A)\cdot d\mathbf S = \oint_C \mathbf A\cdot d\mathbf l$.
- **Cauchy's integral theorem (complex numbers, Chapter 5):** $\oint_C f(z)\,dz = 0$ when $f$ is analytic inside and on $C$.
```

```example Worked example 6: matching by shape
Which theorem has a **curl** on one side and a **closed line integral** on the other?
:::given divergence $\leftrightarrow$ volume and closed surface; curl $\leftrightarrow$ surface and closed line
:::find the name
:::idea See what stands on both sides.
:::answer $\ans{\text{Stokes' theorem}}$. Look at what is integrated: a volume integral of a divergence is Gauss's divergence theorem; $\oint f(z)\,dz$ is Cauchy.
:::remember **Curl + closed line: Stokes. Divergence + volume: Gauss.**
```

```remember
- Green: $\oint (P\,dx + Q\,dy) = \iint (Q_x - P_y)\,dA$, counter-clockwise.
- Area $= \oint x\,dy = -\oint y\,dx = \tfrac12\oint(x\,dy - y\,dx)$. So $\oint y\,dx$ alone gives **minus** the area.
- Stokes: circulation round a loop $=$ flux of the curl through any surface on that loop.
- Gauss divergence: closed surface $\leftrightarrow$ volume. Stokes: closed curve $\leftrightarrow$ surface.
```

```watchout
- The sign in Green's theorem is $Q_x - P_y$, not $P_y - Q_x$.
- $\oint y\,dx$ counter-clockwise is negative (minus the area). This is a favourite trap.
- Clockwise curves flip the sign of every result in this lesson.
```

## Exercise 4E

1. Use Green's theorem to find $\oint (x\,dy - y\,dx)$ counter-clockwise round the circle of radius 2.
2. Find $\oint (2x - y)\,dx + (x + 3y)\,dy$ counter-clockwise round the unit circle.
3. Use $\oint x\,dy$ to find the area of a circle of radius $a$.
4. Find $\oint y\,dx$ counter-clockwise round the unit square $0 \le x, y \le 1$.
5. Find $\oint (x^2\,dx + y^2\,dy)$ round any closed curve.
6. Use Stokes' theorem to find $\oint (-y\,dx + x\,dy)$ counter-clockwise round the unit circle in the plane $z = 0$.
7. Which theorem changes a closed surface integral into a volume integral?
8. Find $\oint (3y\,dx + 2x\,dy)$ counter-clockwise round the triangle with corners $(0, 0)$, $(2, 0)$, $(0, 2)$.

**Answers:** 1. $8\pi$ 2. $2\pi$ 3. $\pi a^2$ 4. $-1$ 5. 0 6. $2\pi$ 7. Gauss's divergence theorem 8. $-2$
