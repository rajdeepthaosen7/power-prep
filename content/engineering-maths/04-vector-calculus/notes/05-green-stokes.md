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
:::more **Many small whirls in a crowd:** inside, neighbours cancel; only the edge is left over.

**Wrong turns**
- 9π: once the area.
- 0: P_y with wrong sign: 1 − 1.
- 6π: circumference.
- −18π: clockwise.

**Any closed curve, any place:** 2 × area ✓: a triangle with base 4 and height 3: 12.

**The formula's order:** Q_x − P_y: "Q first": say "cue-ex minus pee-why". With P_y − Q_x the sign is wrong in each question.

**Direction:** the area always on your left hand ✓.

**When not allowed?** If P or Q is infinite inside: (−y, x)/(x² + y²): Q_x − P_y = 0, but the integral is 2π: because of the hole at the origin.

**Special cases:** (0, x) → area; (−y, 0) → area ✓ three ways to one area.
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
:::more **Walking round the field tells its size.**

**Wrong turns**
- 2πab.
- π(a + b)²/4.
- y′ sign.

**Check:** a = b: πa² ✓.

**Second way:** stretching the unit circle by a and b: area × ab ✓ determinant of the matrix: linear algebra.

**Use in electrical things:** current and voltage of equal frequency on an oscilloscope make an ellipse (Lissajous): its area is π · V_mI_m sin φ. The loss of a hysteresis loop is such an area: ∮H dB ✓: "area = energy per cycle".

**For polygons:** ½Σ(x_iy_{i+1} − x_{i+1}y_i): the "shoelace" formula: Green for straight pieces: works for triangles from three points: (0,0), (4,0), (0,3): 6 ✓.

**Polar form:** ½∫r² dθ.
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
:::more **One look from above** instead of a walk with four corners.

**Wrong turns**
- x² and y² integrated: they drop out: x² has no y, y² no x ✓.
- 0.
- Clockwise: −2.

**The four sides as a check:** bottom: ∫x² = ⅓; right: ∫(1 + y²) = 4/3; top (from 1 to 0): −∫(x² − 1) = ⅔; left: −∫y² = −⅓: sum 2 ✓.

**General trick:** terms f(x)dx + g(y)dy in a closed integral are always 0: cross them out at first sight ✓.

**Triangle (0,0), (1,0), (0,1):** 1.

**Rectangle 3 × 2:** 12.

**With Q_x − P_y not constant,** e.g. Q = x²: ∬2x dA = 2 · ½ = 1 for the unit square: mean at the centre ✓.

**GATE** gives curves of odd shapes with constant Q_x − P_y: then only the area is asked.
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
:::more **A net held by a ring:** what goes through the net depends only on the ring.

**Wrong turns**
- +π: sign of the third part.
- y from the j part counted: n = k: only the third ✓.
- z = 0: gives 0.
- 2π.

**Another surface on the same ring** (a dome above): the same −π ✓: since div curl = 0. So choose always the flat disc.

**Direction:** counter-clockwise seen from above ↔ n = +k: right hand ✓.

**Other terms:** F = (yz, xz, 0): curl k part: z − z = 0: 0.

**Tilted plane:** x + y + z = 1 cut by a cylinder: n dS = (1, 1, 1) dx dy: curl · (1, 1, 1) integrated over the shadow in the xy-plane ✓ 2-mark standard.

**In electricity:** ∮E · dl = −dΦ/dt: Faraday is Stokes in action; ∮H · dl = ∬J · dS too.
:::remember **∮F·dr = ∬curl F · dS.**
```

```example Worked example 5: a gradient field round a loop
Find $\oint_C \nabla(x^2y + z)\cdot d\mathbf r$ round any closed curve.
:::given $\nabla\times(\nabla\phi) = \mathbf 0$
:::find the circulation
:::idea A hill: go round and you are back at the same height.
:::answer $\ans{0}$
:::more **A round trip in the mountains:** all metres up were also metres down.

**Wrong turns**
- Path asked for: "any": a hint.
- 2xy + x² + 1 integrated.
- 2π.

**Two reasons:** φ(end) = φ(start) ✓; or curl grad = 0 ✓.

**The two always-zero laws**
- curl(grad φ) = 0
- div(curl A) = 0
By heart: they occur nearly every year as statements. **Not** zero: div grad φ = ∇²φ; curl curl A.

**Converse:** curl F = 0 in a region without holes → F = ∇φ; div B = 0 → B = curl A: vector potential ✓ field theory.

**The exception:** φ = angle θ: its "gradient" round the origin gives 2π: since θ is not single-valued.

**Kirchhoff's voltage law** is this statement: as long as no changing flux passes through the loop.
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
:::more **Family names:** each theorem joins an inside with its edge.

**Wrong turns**
- Green: also curl and closed line: but only flat: it is the special case of Stokes; if both are options and "surface" is said: Stokes.
- Gauss for each closed sign: ∮ with a surface, not a line.

**One idea, four sizes**

| inside | edge | name |
|---|---|---|
| line | two points | φ(B) − φ(A) |
| flat area | curve | Green |
| curved surface | curve | Stokes |
| volume | closed surface | Gauss |

Always: ∫ (derivative) over the inside = ∫ (field) over the edge ✓. Who sees this needs to learn only one theorem, not four: the ordinary ∫f′dx = f(b) − f(a) heads the family.

**Matching questions:** list the integrals' dimensions: 3 ↔ 2 Gauss; 2 ↔ 1 Stokes; 1 ↔ 0 potential.

**In Maxwell:** integral form ↔ point form by just these two.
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
