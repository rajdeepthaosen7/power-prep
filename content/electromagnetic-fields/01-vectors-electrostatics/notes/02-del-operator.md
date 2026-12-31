## One tool, three questions

A field has a value at **every** point of space. The temperature in a room is a scalar field. The speed of water in a river is a vector field. When you look at such a field near one point, there are three natural questions:

1. For a height map: **which way is uphill, and how steep?** The answer is the **gradient**.
2. For flowing water: **does water come out of this spot?** The answer is the **divergence**.
3. For flowing water: **would a small paddle wheel spin here?** The answer is the **curl**.

All three are made with one tool, written $\nabla$ and called **del**. It is only a list of three slopes waiting for something to work on:

$$\nabla = \vec a_x\frac{\partial}{\partial x} + \vec a_y\frac{\partial}{\partial y} + \vec a_z\frac{\partial}{\partial z}$$

$\partial/\partial x$ means: how fast does it change when only $x$ changes and $y$, $z$ stand still?

## Gradient

You stand on a hill. One step east takes you up by 3 cm, one step north by 4 cm. In which direction does the hill rise fastest?

Let the height be $V(x, y)$. For a small step with parts $dx$ and $dy$, the climb is

$$dV = \frac{\partial V}{\partial x}dx + \frac{\partial V}{\partial y}dy$$

Look at the right side. It is a dot product of two vectors: the slopes $\left(\frac{\partial V}{\partial x}, \frac{\partial V}{\partial y}\right)$ and the step $(dx, dy)$. Give the first one a name, $\nabla V$. Then

$$dV = \nabla V\cdot d\vec l = |\nabla V|\,dl\cos\theta$$

Everything about the gradient can now be read from this one line:

- The climb is largest when $\cos\theta = 1$, so when you step **along** $\nabla V$. So $\nabla V$ points in the direction of the fastest rise, and its size is that steepest slope.
- The climb is zero when $\cos\theta = 0$, so when you step **square** to $\nabla V$. So $\nabla V$ is perpendicular to the lines (or surfaces) of equal $V$.

![On a contour map the gradient points straight up the slope and crosses the lines of equal height at right angles](fig:em1-gradient)

On our hill, $\nabla V = 3\vec a_x + 4\vec a_y$. The steepest way is 3 east for each 4 north, and it rises 5 cm for each step.

```definition
- **Gradient** of a scalar $V$: $\nabla V = \dfrac{\partial V}{\partial x}\vec a_x + \dfrac{\partial V}{\partial y}\vec a_y + \dfrac{\partial V}{\partial z}\vec a_z$. It is a **vector**.
- It points where $V$ rises fastest. Its size is that steepest slope.
- It is perpendicular to the surfaces of constant $V$.
```

```example Worked example 1: steepest slope and normal
$V = x^2y + z$. At the point (1, 2, 0), in which direction does $V$ rise fastest, and how fast? How fast does it change along $\vec a_x$?
:::given $\given{V = x^2y + z}$, point $\given{(1, 2, 0)}$
:::find $\nabla V$, its size, and the slope along $\vec a_x$
:::idea The three slopes form one arrow. The slope along any other direction is the shadow of that arrow on it.
:::step The three slopes.
$\dfrac{\partial V}{\partial x} = 2xy,\quad \dfrac{\partial V}{\partial y} = x^2,\quad \dfrac{\partial V}{\partial z} = 1$
:::step Values at (1, 2, 0).
$2 \times 1 \times 2 = 4,\quad 1^2 = 1,\quad 1$
:::step The size of the gradient.
$\sqrt{4^2 + 1^2 + 1^2} = \sqrt{18} = 4.24$
:::step Slope along $\vec a_x$ = shadow on $\vec a_x$.
$\nabla V\cdot\vec a_x = 4$
:::answer $\ans{\nabla V = 4\vec a_x + \vec a_y + \vec a_z}$, steepest slope $\ans{4.24}$; along $\vec a_x$ the slope is 4, less than 4.24 as it must be.
:::more **On a hillside:** the gradient points straight uphill. Walk along the contour line and you do not climb at all; walk at an angle and you climb a part of it.

**Wrong turns**
- $\sqrt{4 + 1 + 1}$: the squares of the parts, not the parts.
- Slope along (1, 1, 0) without making it a unit vector: 5 instead of $\dfrac{5}{\sqrt2} = 3.54$: the classic trap.
- Putting in the point before differentiating: a number has slope zero.

**Largest and smallest:** +4.24 along ∇V, −4.24 against it, 0 in all directions square to it.

**Second use: the normal.** ∇V is square to the surface V = constant. Here V = 2: the surface $x^2y + z = 2$ has the unit normal $\dfrac{(4, 1, 1)}{\sqrt{18}}$ at this point. GATE asks for this in the maths part too.

**In the field chapter:** $\vec E = -\nabla V$: a charge rolls downhill.
:::remember **Slope along a direction = ∇V · unit vector.**
```

### In cylinders and spheres

A slope is (change) ÷ (distance walked). When $\phi$ changes by $d\phi$, the distance walked is the arc $r\,d\phi$, not $d\phi$. So the slope along $\phi$ is $\dfrac{1}{r}\dfrac{\partial V}{\partial\phi}$. For the same reason a sphere has $\dfrac1R\dfrac{\partial V}{\partial\theta}$ and $\dfrac{1}{R\sin\theta}\dfrac{\partial V}{\partial\phi}$. That is all the extra factors mean.

## Divergence and the divergence theorem

Put a tiny wire cage, open on all sides, into a flowing river. Water comes in at one face and leaves at another. If more leaves than enters, there must be a tap inside. **Divergence is the net outflow of a tiny cage, for each unit of its volume.**

### Build the formula from the cage

Take a box with sides $\Delta x$, $\Delta y$, $\Delta z$.

![Net outflow of a tiny box: what leaves on the right minus what enters on the left](fig:em1-div-box)

1. Only the part of the field **through** a face counts. Through the left and right faces that is $A_x$. The area of each of these faces is $\Delta y\Delta z$.
2. On the left face, $A_x\Delta y\Delta z$ enters.
3. On the right face, $\Delta x$ further on, the field has grown to $A_x + \dfrac{\partial A_x}{\partial x}\Delta x$. So $\left(A_x + \dfrac{\partial A_x}{\partial x}\Delta x\right)\Delta y\Delta z$ leaves.
4. Leaving minus entering: $\dfrac{\partial A_x}{\partial x}\Delta x\Delta y\Delta z$. The big part $A_x$ cancelled. Only the **change** stays.
5. The two other pairs of faces give the same with $y$ and $z$. Add the three, and divide by the volume $\Delta x\Delta y\Delta z$:

$$\nabla\cdot\vec A = \frac{\partial A_x}{\partial x} + \frac{\partial A_y}{\partial y} + \frac{\partial A_z}{\partial z}$$

It is a plain number, so divergence is a **scalar**. Positive: a source sits here. Negative: a sink. Zero: what flows in flows out.

Note what it does **not** say. A strong field can have zero divergence. A river that runs evenly at 5 m/s has no tap anywhere.

### Why cylinders and spheres have an extra $r$ or $R^2$

Let water flow straight out from a long pipe with tiny holes, $\vec A = A_r\vec a_r$. Now take a thin pipe-shaped shell between $r$ and $r + dr$, of length 1. The outer wall is **larger** than the inner wall, so even a constant $A_r$ carries more water out than in. The flow through a wall is (field) × (area) $= A_r\times 2\pi r$. The net outflow is the change of this product, and the volume of the shell is $2\pi r\,dr$:

$$\nabla\cdot\vec A = \frac{d(2\pi r A_r)}{2\pi r\,dr} = \frac1r\frac{d(rA_r)}{dr}$$

For a ball the wall is $4\pi R^2$ and the shell's volume is $4\pi R^2dR$, so

$$\nabla\cdot\vec A = \frac{1}{R^2}\frac{d(R^2A_R)}{dR}$$

So the factor inside is the **area growing**, and the factor outside is the **volume of the shell**. You never have to learn these by heart.

```formula
- Cartesian: $\nabla\cdot\vec A = \dfrac{\partial A_x}{\partial x} + \dfrac{\partial A_y}{\partial y} + \dfrac{\partial A_z}{\partial z}$
- Cylindrical: $\dfrac1r\dfrac{\partial(rA_r)}{\partial r} + \dfrac1r\dfrac{\partial A_\phi}{\partial\phi} + \dfrac{\partial A_z}{\partial z}$
- Spherical: $\dfrac{1}{R^2}\dfrac{\partial(R^2A_R)}{\partial R} + \dfrac{1}{R\sin\theta}\dfrac{\partial(\sin\theta\,A_\theta)}{\partial\theta} + \dfrac{1}{R\sin\theta}\dfrac{\partial A_\phi}{\partial\phi}$
```

```example Worked example 2: divergence of a radial field (GATE 2012 and 2025 idea)
For $\vec A = R^{n}\vec a_R$ (spherical), find $\nabla \cdot \vec A$. For which $n$ is it zero? For which $n$ is it the same everywhere?
:::given $\given{A_R = R^n}$
:::find $\nabla \cdot \vec A$
:::idea The wall of a ball grows as R². A field that thins out as 1/R² exactly makes up for it, so the same amount passes every wall and nothing is added on the way.
:::step Put $A_R$ into the radial formula.
$\nabla \cdot \vec A = \dfrac{1}{R^2}\dfrac{d}{dR}\left(R^2 \cdot R^n\right)$
$= \dfrac{1}{R^2}\dfrac{d}{dR}R^{n + 2}$
:::step Differentiate.
$= \dfrac{(n + 2)R^{n + 1}}{R^2} = (n + 2)R^{n - 1}$
:::step It is zero for every $R$ when $n + 2 = 0$.
$n = -2$
:::step It does not depend on $R$ when the power of $R$ is zero.
$n - 1 = 0$, so $n = 1$ (then it is 3)
:::answer $\ans{(n + 2)R^{n - 1}}$; zero for $\ans{n = -2}$; constant (not zero) for $\ans{n = 1}$
:::more **Sprinkler in the middle of a lawn:** the same water passes a ring of 1 m and a ring of 2 m. No water is added on the grass: divergence zero there, although the arrows spread.

**Wrong turns**
- Differentiating $R^n$ alone: $nR^{n-1}$: gives n = 0, which would be a constant field; but a constant outward field needs new water at every step: $\dfrac2R$.
- Using the cylinder formula: there it is $(n + 1)r^{n-1}$, zero for n = −1.

**Keep as a pair**

| field without sources | shape |
|---|---|
| 1/R² | point charge (ball) |
| 1/r | line charge (cylinder) |
| constant | sheet (plane) |

**Test with $\vec A = \vec R$** (n = 1): $x\vec a_x + y\vec a_y + z\vec a_z$: 1 + 1 + 1 = 3 ✓: no formula needed.

**Physically n = 1** is the field inside an evenly charged ball: charge everywhere alike.
:::remember **1/R² has no divergence away from the centre.**
```

### The divergence theorem

Fill a big volume with these tiny cages, packed side by side. Add up all their outflows. What leaves one cage through a shared wall enters its neighbour, so at every inside wall the two cancel. Only the **outer skin** has no neighbour.

![Inside walls cancel in pairs, so only the outer surface is left](fig:em1-div-theorem)

So (sum of all the little outflows) = (outflow through the outer skin):

$$\oint_S\vec A\cdot d\vec S = \int_V(\nabla\cdot\vec A)\,dv$$

It is the bookkeeping of a water company: the water leaving a town through its border equals the water of all the taps inside.

```example Worked example 3: the divergence theorem saves work
Find the total outflow of $\vec v = x^2\vec a_x + y^2\vec a_y + z\vec a_z$ through the closed cylinder $x^2 + y^2 = 1$, $0 \le z \le 2$.
:::given $\given{\vec v},\ \given{r = 1,\ h = 2}$
:::find $\oint \vec v \cdot d\vec S$
:::idea The skin has three pieces, one of them round. Count the taps inside instead.
:::step Divergence.
$\nabla \cdot \vec v = 2x + 2y + 1$
:::step For each point at $+x$ there is one at $-x$, so $2x$ adds to zero. The same for $2y$.
$\int (2x + 2y)\,dv = 0$
:::step The constant 1 adds up to the volume.
$\int 1\,dv = \pi r^2 h = \pi \times 1 \times 2 = 2\pi$
:::answer $\ans{\oint \vec v \cdot d\vec S = 2\pi}$
:::more **Count the taps, not the leaks:** what flows out through the skin was produced inside.

**The long way as a check:** top: v = 2, area π: 2π. Bottom: z = 0: nothing. Round wall: $\oint(\cos^3\phi + \sin^3\phi)\,d\phi = 0$. Sum 2π ✓.

**Wrong turns**
- Putting x = 1, y = 1 into the divergence: 5 × 2π.
- Volume $\pi r^2h$ with the surface $2\pi rh$: keep the two apart.
- Using it for an **open** surface: then the missing lid must be subtracted.

**When do odd terms cancel?** Only if the body lies evenly around zero in that letter. If the cylinder stood at x = 3, 2x would give $2\times3\times$ volume.

**Change one thing:** $z$ replaced by $z^2$: divergence 2z: average of z is 1: result $2\times2\pi = 4\pi$ ✓: value at the middle × volume works for every linear term.
:::remember **Closed surface? Use ∫ div dv. Odd terms cancel by symmetry.**
```

```example Worked example 4: the field 1/r² and the hidden tap (GATE 2015)
$\vec f = \dfrac{1}{r^2}\vec a_r$ in spherical coordinates. Find the integral of its divergence over a sphere of radius $R$ with its centre at the origin.
:::given $\given{\vec f = \vec a_r/r^2}$
:::find $\int(\nabla\cdot\vec f)\,dv$
:::idea Everywhere outside the centre the divergence is zero. Yet water does flow out through the wall. So the whole tap sits in the single point at the centre, where the formula cannot be used. Measure at the wall instead.
:::step Use the theorem: the volume integral equals the outflow through the wall.
$\oint\vec f\cdot d\vec S$
:::step On the wall $f = 1/R^2$ everywhere, and the area is $4\pi R^2$.
$\dfrac{1}{R^2}\times 4\pi R^2 = 4\pi$
:::answer $\ans{4\pi}$, whatever the radius
:::more **A hole in the formula:** at r = 0 we would divide by zero. A question which says "divergence is zero, so the integral is zero" sets exactly this trap.

**Wrong turns**
- 0: the hidden tap overlooked.
- $4\pi R^2$: divided by nothing.
- $\frac43\pi R^3\times$ something: there is no spread-out source.

**With a mathematician's word:** $\nabla\cdot\dfrac{\vec a_r}{r^2} = 4\pi\,\delta(\vec r)$: all in one point.

**If the ball does not contain the origin:** the answer is 0: what enters on one side leaves on the other.

**Back to electricity:** $\vec D = \dfrac{Q}{4\pi}\dfrac{\vec a_r}{r^2}$: total $\dfrac{Q}{4\pi}\times4\pi = Q$ ✓: so this example **is** Gauss's law. And the size of the ball does not matter, for the same reason as there.
:::remember **A point source: divergence zero around it, but 4π in total.** This is exactly the field of a point charge.
```

## Curl and Stokes' theorem

Drop a small paddle wheel into a river. In the middle, where the water moves evenly, it drifts along without turning. Near the bank the water is slower on one side than on the other, and the wheel **spins**. Yet the water moves in straight lines! So curl does not mean "the lines are curved". It means: **a small wheel put here would spin**.

![A paddle wheel in a river: it spins where the speed is different on its two sides](fig:em1-curl-river)

### Build the formula from a small loop

How do we measure the push on the wheel? Walk once round a tiny square and add up the field along each side. This sum is called the **circulation**.

![Going once round a small square loop](fig:em1-curl-loop)

Take the square with sides $\Delta x$, $\Delta y$ in the $xy$-plane and go anticlockwise.

1. Bottom side, going $+x$: $+A_x\Delta x$.
2. Top side, going $-x$. The field there is $A_x + \dfrac{\partial A_x}{\partial y}\Delta y$. So it gives $-\left(A_x + \dfrac{\partial A_x}{\partial y}\Delta y\right)\Delta x$.
3. Bottom and top together: $-\dfrac{\partial A_x}{\partial y}\Delta x\Delta y$.
4. Right side going $+y$, left side going $-y$, in the same way: $+\dfrac{\partial A_y}{\partial x}\Delta x\Delta y$.
5. Add, and divide by the area $\Delta x\Delta y$. This is the $z$-part, because the wheel's axle points along $z$:

$$(\nabla\times\vec A)_z = \frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}$$

The other two parts follow by going round $x\to y\to z\to x$. An axle has a direction, so curl is a **vector**.

```formula
$$\nabla\times\vec A = \begin{vmatrix}\vec a_x & \vec a_y & \vec a_z\\ \frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z}\\ A_x & A_y & A_z\end{vmatrix}$$

- $x$-part: $\dfrac{\partial A_z}{\partial y} - \dfrac{\partial A_y}{\partial z}$; $y$-part: $\dfrac{\partial A_x}{\partial z} - \dfrac{\partial A_z}{\partial x}$; $z$-part: $\dfrac{\partial A_y}{\partial x} - \dfrac{\partial A_x}{\partial y}$.
- **Stokes' theorem**: $\displaystyle\oint_L\vec A\cdot d\vec l = \int_S(\nabla\times\vec A)\cdot d\vec S$.
```

**Stokes' theorem** is the same trick as before, one dimension lower. Tile a surface with small loops, all turning the same way. Two neighbours walk their shared side in opposite directions, so it cancels. Only the outer rim is left. So the walk round the rim equals the sum of all the little curls inside.

```example Worked example 5: curl of the river
The water speed near a bank is $\vec v = 3y\,\vec a_x$ ($y$ = distance from the bank). Find the curl and the divergence.
:::given $\given{v_x = 3y},\ \given{v_y = v_z = 0}$
:::find $\nabla\times\vec v$ and $\nabla\cdot\vec v$
:::idea Straight stream lines, but faster on the far side: the wheel must spin. No taps, so no divergence.
:::step $z$-part of the curl.
$\dfrac{\partial v_y}{\partial x} - \dfrac{\partial v_x}{\partial y} = 0 - 3 = -3$
:::step The other parts need $v_y$, $v_z$, or a change with $z$. All are zero.
$0,\ 0$
:::step Divergence: $v_x$ does not change with $x$.
$\dfrac{\partial(3y)}{\partial x} = 0$
:::answer $\ans{\nabla\times\vec v = -3\vec a_z}$ (the wheel spins clockwise), $\ans{\nabla\cdot\vec v = 0}$
:::more **Put a leaf wheel in:** its far blade is pushed harder than the near one: it turns. With the same speed everywhere it would only drift.

**Which way round?** x to the right, y up: the upper blade is pushed to the right: clockwise: −z ✓.

**Wrong turns**
- "Straight lines have no curl": false, as here. And round lines may have none: $\vec v = \dfrac{1}{r}\vec a_\phi$ (field of a wire) has curl zero outside the wire.
- Sign: $\dfrac{\partial v_x}{\partial y} - \dfrac{\partial v_y}{\partial x}$ turned round.

**The four kinds**

| | div | curl |
|---|---|---|
| charge at rest | not 0 at the charge | 0 |
| magnetic field of a wire | 0 always | not 0 in the wire |
| this river | 0 | −3 |
| even stream | 0 | 0 |

**Always true:** div of a curl = 0, curl of a gradient = 0.
:::remember **Spin comes from change ACROSS the flow, sources from change ALONG it.**
```

## Two results that are always zero

These are asked again and again. Both have a simple reason.

**The curl of a gradient is zero.** Think of $V$ as height. Walk round any closed path on a hill. Every climb is paid back by a descent, and you end at the height where you began. So the walk along $\nabla V$ round any loop adds to zero, for loops of any size. No loop, no spin: $\nabla\times(\nabla V) = 0$. In symbols, the $z$-part is $\dfrac{\partial}{\partial x}\dfrac{\partial V}{\partial y} - \dfrac{\partial}{\partial y}\dfrac{\partial V}{\partial x}$, and the order of the two slopes does not matter, so it cancels.

**The divergence of a curl is zero.** Take a closed bag and look at the total curl coming out of it. By Stokes this equals the walk round its rim. But a closed bag has no rim. So the total is zero, for every bag, however small: $\nabla\cdot(\nabla\times\vec A) = 0$.

```remember
- $\nabla\times(\nabla V) = 0$, the zero **vector**: on a hill, a round trip brings no gain.
- $\nabla\cdot(\nabla\times\vec A) = 0$, the zero **scalar**: a closed bag has no rim.
- **Laplacian** $\nabla^2V = \nabla\cdot(\nabla V) = \dfrac{\partial^2V}{\partial x^2} + \dfrac{\partial^2V}{\partial y^2} + \dfrac{\partial^2V}{\partial z^2}$: first slopes, then their outflow. It is a scalar.
- Gradient: scalar in, vector out. Divergence: vector in, scalar out. Curl: vector in, vector out.
```

## Conservative and solenoidal fields

Two special kinds of fields get their names from the two zeros.

**Conservative (irrotational): the curl is zero everywhere.** No wheel spins. By Stokes, a walk round any closed path gives zero. So going from A to B by one road and coming back by another gives zero, which means **both roads give the same value**. Work then depends only on where you start and end. Such a field can be written as the slope of a height, $-\nabla V$. The electrostatic field and gravity are of this kind.

**Solenoidal: the divergence is zero everywhere.** No taps and no drains. The lines cannot begin or end, so they must close on themselves. The magnetic field $\vec B$ is of this kind.

![Left: arrows leaving a point, divergence but no curl. Middle: arrows round a circle, curl but no divergence. Right: even flow, neither](fig:em1-three-fields)

GATE 2017 showed three such pictures and asked which has curl and which has divergence. Ask the two questions: "do more arrows leave than enter?" and "would a wheel spin?".

```definition
- **Conservative (irrotational)**: $\nabla \times \vec A = 0$. Then $\oint \vec A \cdot d\vec l = 0$, the path does not matter, and $\vec A$ is the gradient of a scalar. Example: $\vec E$ of charges at rest.
- **Solenoidal**: $\nabla \cdot \vec A = 0$. No sources or sinks; the lines close on themselves. Example: $\vec B$, always.
```

```example Worked example 6: make a field conservative (GATE 2020 idea)
Find $a$ and $b$ so that $\vec F = (2y + az)\vec a_x + (bx + 3z)\vec a_y + (4x + 3y)\vec a_z$ is conservative.
:::given $\given{F_x = 2y + az},\ \given{F_y = bx + 3z},\ \given{F_z = 4x + 3y}$
:::find $a, b$
:::idea Conservative means: no wheel spins, whichever way its axle points. So each of the three curl parts must be zero.
:::step $x$-part: $\dfrac{\partial F_z}{\partial y} - \dfrac{\partial F_y}{\partial z}$.
$3 - 3 = 0$, already fine
:::step $y$-part: $\dfrac{\partial F_x}{\partial z} - \dfrac{\partial F_z}{\partial x}$.
$a - 4 = 0$, so $a = 4$
:::step $z$-part: $\dfrac{\partial F_y}{\partial x} - \dfrac{\partial F_x}{\partial y}$.
$b - 2 = 0$, so $b = 2$
:::answer $\ans{a = 4,\ b = 2}$
Fast way: pair them up. The number at $y$ in $F_x$ must equal the number at $x$ in $F_y$, and so on for each pair.
:::more **What does "conservative" promise?** Walk any closed loop and the work is zero: so a potential exists. Let us find it: $\vec F = \nabla\phi$ with a = 4, b = 2: $\phi = 2xy + 4xz + 3yz$. Its slopes: $2y + 4z$, $2x + 3z$, $4x + 3y$ ✓: this is the best proof.

**Wrong turns**
- Using the divergence: $0 + 0 + 0$: says nothing about it.
- Pairing wrongly: a (at z in $F_x$) belongs to x in $F_z$.

**Use of the potential:** the work from (0,0,0) to (1,1,1) is $\phi$ at the end: 2 + 4 + 3 = 9, by any road: GATE's next question.

**Memory by a table:** write the numbers as a matrix with rows $F_x, F_y, F_z$ and columns x, y, z: conservative = the matrix is **symmetric**. Here: (0, 2, 4), (2, 0, 3), (4, 3, 0) ✓.
:::remember **Pair up: y in F_x = x in F_y.**
```

```example Worked example 7: make a field solenoidal
Find $c$ so that $\vec F = (3x + y)\vec a_x + (2y - z)\vec a_y + (x + cz)\vec a_z$ is solenoidal.
:::given $\given{\vec F}$
:::find $c$
:::idea No taps: the three slopes along the flow must add to zero.
:::step Slope of each part along its own direction.
$3,\ 2,\ c$
:::step Their sum is zero.
$3 + 2 + c = 0$
:::answer $\ans{c = -5}$
:::more **Pipes without taps and drains:** what flows in must flow out. Two directions gain 3 and 2, so the third must lose 5.

**Wrong turns**
- Using the other numbers (y, −z, x): they lie across the flow and belong to the curl.
- +5.

**With the matrix:** (3, 1, 0), (0, 2, −1), (1, 0, c): **trace** (sum of the diagonal) = 0 → solenoidal; **symmetric** → conservative. Both questions from one small table: the quickest way in the exam.

**Is this field also conservative?** 1 ≠ 0: no.

**Which real field is always solenoidal?** The magnetic one: $\nabla\cdot\vec B = 0$: no single magnetic poles. So the question "which of these can be a magnetic field?" is answered by the trace alone.

**And $\vec D$** is solenoidal where there is no charge.
:::remember **Conservative: curl 0. Solenoidal: div 0.**
```

```watchout
- "Conservative" goes with **curl = 0**, "solenoidal" with **divergence = 0**. Don't swap them.
- $\nabla \cdot (\nabla \times \vec E)$ is the **number** zero, not a "null vector": a divergence is always a scalar.
- Straight field lines can have curl (the river). Curved lines can have none: around a straight wire carrying current, $\vec H \propto 1/r$ goes in circles, but outside the wire its curl is zero.
```

## The reason behind each result

- **Gradient points up the steepest way:** $dV = |\nabla V|\,dl\cos\theta$ is largest at $\theta = 0$.
- **Divergence is a sum of slopes along each axis:** in a tiny box the field itself cancels and only its change is left.
- **$\frac1r\frac{d(rA_r)}{dr}$ and $\frac{1}{R^2}\frac{d(R^2A_R)}{dR}$:** the wall grows with the radius.
- **Both theorems:** shared walls (or sides) cancel in pairs, so only the outside is left.
- **Curl of a gradient is zero:** a round trip on a hill brings no gain.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Which one is a scalar and which a vector: gradient (vector), divergence (scalar), curl (vector).
- $\nabla\times\nabla V = 0$ and $\nabla\cdot(\nabla\times\vec A) = 0$.
- Zero curl: conservative or irrotational. Zero divergence: solenoidal.

### What GATE asks
<!-- exam: gate -->

- The power $n$ for which a radial field $kr^n$ has zero divergence ($n = -2$).
- The constants that make a field conservative or solenoidal. Two minutes, sure marks.
- The curl of the gradient of a long, ugly function. Don't calculate: it is zero.
- The divergence of $\vec a_r/r^2$ over a sphere around the origin ($4\pi$).
- Pictures of fields: which has curl, which has divergence.

**Typical GATE-style question:** A field with zero curl everywhere is called (A) solenoidal (B) conservative (irrotational) (C) rotational (D) harmonic. Answer: (B)
