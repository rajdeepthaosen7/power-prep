A few GATE maths questions are plain algebra: the roots of a polynomial, a pair of equations to solve, or two circles. They are quick marks if you know a handful of facts. This lesson collects them.

## Roots of a polynomial

```formula
- A polynomial of degree $n$ has exactly $n$ roots (counting repeats and complex roots).
- **Real coefficients:** complex roots come in **conjugate pairs** $a \pm jb$. So an **odd**-degree real polynomial has **at least one real root**.
- **Sum and product (cubic $ax^3 + bx^2 + cx + d$):** sum of roots $= -\dfrac{b}{a}$, sum of products two at a time $= \dfrac{c}{a}$, product $= -\dfrac{d}{a}$. Quadratic $ax^2 + bx + c$: sum $-\dfrac ba$, product $\dfrac ca$.
- If $d = 0$, then $x = 0$ is a root.
- **Root in an interval:** if $p(a)$ and $p(b)$ have opposite signs, there is at least one root between $a$ and $b$. If $p$ is also only increasing (or only decreasing) there, there is **exactly one**.
- Factor by grouping: $x^3 + x^2 + x + 1 = x^2(x + 1) + (x + 1) = (x + 1)(x^2 + 1)$.
```

### Why these facts are true

- **Sum and product.** If the roots are $\alpha, \beta$, then $ax^2 + bx + c = a(x - \alpha)(x - \beta)$. Multiply out: $a[x^2 - (\alpha + \beta)x + \alpha\beta]$. Compare: $\alpha + \beta = -\frac ba$, $\alpha\beta = \frac ca$. The cubic goes in the same way.
- **Conjugate pairs.** With real coefficients nothing in the equation tells $+j$ from $-j$. If $a + jb$ makes it zero, so must $a - jb$.
- **Odd degree has a real root.** For large positive $x$ the highest power wins and the curve is far up; for large negative $x$ it is far down (or the reverse). In between it must cross the axis.
- **Opposite signs mean a root between.** A joined curve cannot get from below the axis to above it without crossing. If it only rises, it crosses only once.

```example Worked example 1: factor by grouping
Find the roots of $x^3 - 2x^2 + 4x - 8 = 0$.
:::given four terms, try grouping in pairs
:::find the three roots
:::idea Look at the terms in pairs; often the same bracket shows up twice.
:::step Group.
$x^2(x - 2) + 4(x - 2) = (x - 2)(x^2 + 4)$
:::step Solve each factor.
$x = 2$, $\;x^2 = -4 \Rightarrow x = \pm 2j$
:::answer $\ans{2, \; 2j, \; -2j}$. The complex roots come as a conjugate pair, as they must with real coefficients.
:::remember **Real coefficients → complex roots in pairs.**
```

```example Worked example 2: sum and product of roots
For $2x^3 - 6x^2 + 5x - 4 = 0$, find the sum and the product of the roots.
:::given $\given{a = 2, b = -6, c = 5, d = -4}$
:::find sum and product
:::idea The roots hide in the coefficients.
:::step Sum $= -\dfrac{b}{a}$.
$\dfrac{6}{2} = 3$
:::step Product $= -\dfrac{d}{a}$.
$\dfrac{4}{2} = 2$
:::answer $\ans{\text{sum } 3, \; \text{product } 2}$
:::remember **Sum −b/a, product −d/a (cubic).**
```

```example Worked example 3: counting roots in an interval
How many roots does $p(x) = x^3 - 6x + 2$ have in $(0, 1)$?
:::given $\given{p(0) = 2, \; p(1) = 1 - 6 + 2 = -3}$
:::find the number of roots
:::idea Plus at one end, minus at the other: it must have crossed.
:::step Opposite signs: at least one root.
at least 1
:::step $p'(x) = 3x^2 - 6 < 0$ for $0 < x < 1$, so $p$ only falls there.
it crosses zero once
:::answer $\ans{\text{exactly one root in } (0, 1)}$
:::remember **Always falling → only once.**
```

```example Worked example 4: complex coefficients
$p(z) = z^2 + (1 + j)z + 1$. Can both roots be real?
:::given the sum of the roots is $-(1 + j)$
:::find whether both can be real
:::idea Two real numbers cannot add up to a complex one.
:::step Two real numbers always add up to a real number.
but $-(1 + j)$ is not real
:::answer $\ans{\text{No, the roots cannot all be real}}$. With complex coefficients the conjugate-pair rule does **not** apply.
:::remember **Pairs only with real coefficients.**
```

## Simultaneous equations

```formula
- Make one variable the subject from the simpler (linear) equation and substitute in the other.
- Check every answer in **both** original equations, and against conditions in the question ("integers", "$\sqrt{x}$ is defined", and so on).
```

```example Worked example 5: one linear and one quadratic equation
Solve $x + y = 5$ and $x^2 + y^2 = 13$.
:::given $\given{y = 5 - x}$
:::find $\find{x, y}$
:::idea Take one letter from the easy equation into the other.
:::step Substitute.
$x^2 + (5 - x)^2 = 13 \Rightarrow 2x^2 - 10x + 12 = 0$
:::step Divide by 2 and factor.
$(x - 2)(x - 3) = 0$
:::answer $\ans{(2, 3) \text{ or } (3, 2)}$. Both give $x + y = 5$ and $4 + 9 = 13$.
:::remember **x + y and x² + y² → a quadratic.**
```

```example Worked example 6: a hidden square
Solve $y^2 - 4y + 4 = x$ and $\sqrt x + y = 6$, with $y \ge 2$.
:::given $\given{y^2 - 4y + 4 = (y - 2)^2}$
:::find $\find{x, y}$
:::idea See the square before you calculate.
:::step So $\sqrt x = |y - 2| = y - 2$ (as $y \ge 2$).
$(y - 2) + y = 6$
:::step Solve.
$y = 4$, $\sqrt x = 2$, $x = 4$
:::answer $\ans{x = 4, \; y = 4}$
:::remember **√(a²) = |a|.**
```

## Circles

```formula
- Circle with centre $(h, k)$ and radius $r$: $(x - h)^2 + (y - k)^2 = r^2$.
- General form $x^2 + y^2 + 2gx + 2fy + c = 0$: centre $(-g, -f)$, radius $\sqrt{g^2 + f^2 - c}$.
- Two circles cut **orthogonally** (their tangents at a meeting point are at right angles) when $d^2 = r_1^2 + r_2^2$, where $d$ is the distance between the centres. Same thing: $2g_1g_2 + 2f_1f_2 = c_1 + c_2$.
- Subtracting the equations of two meeting circles gives the straight line through their meeting points.
```

**Why $d^2 = r_1^2 + r_2^2$?** At the meeting point the radius of each circle is square to its own tangent. If the tangents are at right angles, then so are the two radii. The two radii and the line between the centres form a right-angled triangle, and that is Pythagoras.

```example Worked example 7: orthogonal circles
The circles $x^2 + y^2 = 4$ and $(x - 3)^2 + y^2 = r^2$ cut orthogonally. Find $r$.
:::given centres $(0, 0)$ and $(3, 0)$, so $d = 3$; $r_1 = 2$
:::find $\find{r}$
:::idea At a right angle the two radii and the line between the centres make a Pythagoras triangle.
:::step Orthogonal: $d^2 = r_1^2 + r^2$.
$9 = 4 + r^2$
:::answer $\ans{r = \sqrt5}$
:::remember **d² = r₁² + r₂².**
```

```example Worked example 8: the line through the meeting points
Find the line through the meeting points of $x^2 + y^2 = 1$ and $(x - 1)^2 + y^2 = 1$.
:::given two circles of radius 1
:::find the common line
:::idea Take one from the other, and the squares go away.
:::step Expand the second: $x^2 - 2x + 1 + y^2 = 1$. Subtract the first.
$-2x + 1 = 0$
:::answer $\ans{x = \tfrac12}$. Both meeting points lie on it: $\left(\tfrac12, \pm\tfrac{\sqrt3}{2}\right)$.
:::remember **Circle − circle = the common line.**
```

```remember
- Real coefficients: complex roots in conjugate pairs; odd degree has a real root.
- Sign change plus only-increasing (or only-decreasing) means exactly one root.
- Orthogonal circles: $d^2 = r_1^2 + r_2^2$.
```

```watchout
- With **complex** coefficients, roots need not come in conjugate pairs.
- A polynomial with real coefficients can have all roots equal: $(x - 1)^3$.
```

## Exercise 2H

1. Find the roots of $x^3 + 2x^2 + x + 2 = 0$.
2. Find the sum and product of the roots of $x^3 - 7x + 6 = 0$.
3. How many real roots must a real cubic have at least?
4. How many roots does $x^3 + x - 1$ have in $(0, 1)$?
5. Solve $x - y = 1$ and $xy = 6$ for positive $x, y$.
6. Find the centre and radius of $x^2 + y^2 - 4x + 6y - 3 = 0$.
7. Do $x^2 + y^2 = 9$ and $(x - 5)^2 + y^2 = 16$ cut orthogonally?
8. Integers $x, y$ satisfy $x + y = 7$ and $x^2 + y^2 = 25$. Find $|x - y|$.

**Answers:** 1. $-2, \; j, \; -j$ 2. sum 0, product $-6$ 3. one 4. exactly one 5. $x = 3$, $y = 2$ 6. centre $(2, -3)$, radius 4 7. Yes ($25 = 9 + 16$) 8. 1
