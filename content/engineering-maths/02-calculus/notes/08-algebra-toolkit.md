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
:::more **Sort the washing in pairs:** the same bracket appears twice.

**Wrong turns**
- x² = −4 → x = ±2.
- Only 2 given.
- Sign in the second pair: +4x − 8 = 4(x − 2) ✓.

**If no pairs show:** guess a small divisor of the last number: ±1, ±2, ±4, ±8: test 2: 8 − 8 + 8 − 8 = 0 ✓; then divide.

**Check by sum and product:** 2 + 2j − 2j = 2 = −b/a ✓; 2 · 4 = 8 ✓.

**In control:** the root +2 lies in the right half: unstable; the signs + − + − show it: a change of sign in the coefficients betrays it at once. With all plus: x³ + 2x² + 4x + 8: roots −2, ±2j: on the edge: Routh: 2 · 4 = 8 ✓: inner product = outer product: the same factoring by pairs always works at this edge.

**With the calculator:** GATE's has no root finder: such factoring is needed.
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
:::more **A family photo from which you read the total age without knowing the names.**

**Wrong turns**
- Division by a = 2 forgotten: 6 and 4.
- Signs: −b/a, +c/a, −d/a: they alternate.
- Product of a quadratic: +c/a; cubic: −d/a.

**Sum of pairs:** c/a = 2.5. **Sum of squares:** 3² − 2 · 2.5 = 4 ✓ no roots needed.

**One root known, others asked:** roots 2 and? test 2: 16 − 24 + 10 − 4 = −2: no.

**Where used?** Matrices: sum of eigenvalues = trace, product = determinant: the same law; control: sum of the poles stays when gain changes (if at least two more poles than zeros): asymptotes.

**Sum of reciprocals:** (c/a)/(−d/a) = 2.5/2 = 1.25.

**Error check:** whenever you have found roots, add them: five seconds.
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
:::more **A river crossed on foot:** left bank, right bank: somewhere you were in the water.

**Wrong turns**
- "Cubic, so three roots here": three in all, but one in (0, 1).
- Same signs at both ends → "no root": there may be two!
- Ends themselves counted.

**The other two:** p(2) = −2, p(3) = 11: one in (2, 3); p(−3) = −7, p(−2) = 6: one in (−3, −2) ✓ all three found by signs.

**Nearer:** 6x ≈ 2: x ≈ 0.33; with x³: 0.3399: by one Newton step: 0.333 − (0.037)/(−5.67) = 0.3399 ✓.

**Counting by turning points:** max at −√2: 7.66, min at √2: −3.66: different signs → three real roots.

**Sturm or Descartes:** signs + − +: two or no positive roots ✓ two.

**In GATE:** "f(0)f(1) < 0" + monotone = exactly one: two reasons: both must be given in thought.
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
:::more **Two whole apples never make half a pear.**

**Wrong turns**
- "Roots come in conjugate pairs": then their sum would be real: also impossible here.
- Discriminant (1 + j)² − 4 = 2j − 4: complex: its root is needed for exact roots: not asked.

**Could one of them be real?** Put z = x real: x² + x + 1 + jx = 0: imaginary part: x = 0; then 1 = 0: no. So neither is real: a stronger answer.

**Method:** for a real root both parts, real and imaginary, must vanish at the same x: a useful trick.

**Product 1:** so |z₁||z₂| = 1: if one lies inside the unit circle, the other lies outside.

**When do such polynomials appear?** In rotating-frame equations of machines (space vectors) and digital filters for complex signals: rare: but GATE used it to test whether the rule's **condition** is known.

**Lesson:** each rule has a small print: "with real coefficients".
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
:::more **Two numbers with known sum and known sum of squares:** a riddle for children.

**Wrong turns**
- (x + y)² = x² + y²: 25 ≠ 13.
- (5 − x)² = 25 − x².
- Only one pair.

**Shorter by the product:** 2xy = 25 − 13 = 12: xy = 6: numbers with sum 5 and product 6: 2 and 3 ✓: no quadratic written.

**Difference:** (x − y)² = 13 − 12 = 1: ±1 ✓.

**In a picture:** a line cuts a circle of radius 3.61: distance of the line from the centre 5/√2 = 3.54 < 3.61: two points; at x² + y² = 12.5 they touch: x = y = 2.5: the smallest possible sum of squares for a given sum.

**In our subject:** P and pf questions: R + r known, losses known; two loads with sum and product; economic loading.

**Always test** both equations at the end: ✓.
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
:::more **A wrapped parcel:** feel its shape before you open it.

**Wrong turns**
- √x = 2 − y: negative for y > 2: for y ≥ 2 it is y − 2.
- x = (6 − y)² put in: y² − 4y + 4 = 36 − 12y + y²: 8y = 32: y = 4 ✓: also short here, as y² cancels.
- √x = ±: the root sign means the non-negative one.

**If y < 2 were allowed:** 2 − y + y = 2 = 6: impossible: so there is only the one solution; the condition was only a help.

**Typical places of |a|:** √(x²) = |x|; √(1 − sin 2x) = |sin x − cos x|: when integrating from 0 to π/2 this must be cut at π/4: 2(√2 − 1) = 0.83: without bars 0: a real exam trap.

**Hidden squares to know:** a² ± 2ab + b²; x² + 1/x² = (x + 1/x)² − 2: for x + 1/x = 3: 7.

**Rms calculations** use the same.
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
:::more **Two gears that meet at a right angle:** each one's tangent goes through the centre of the other.

**Wrong turns**
- d = r₁ + r₂: touching from outside: r = 1.
- r = 5: root forgotten.
- d² = 9: d = 3 ✓.

**Where do they meet?** Subtract: 6x − 9 = 4 − 5: x = 4/3, y = ±1.49. Test of the right angle: (4/3, 1.49)·(4/3 − 3, 1.49) = −2.22 + 2.22 = 0 ✓.

**Meaning in fields:** field lines and equipotential lines always cross at right angles: for two parallel wires both families are circles: exactly such pairs. In the Smith chart too: circles of constant r and x.

**General form** x² + y² + 2gx + 2fy + c: condition 2g₁g₂ + 2f₁f₂ = c₁ + c₂: 0 = −4 + (9 − r²) ✓ r² = 5.

**Position of circles:** d > r₁ + r₂: apart; = : touch; between: two points; d < |r₁ − r₂|: one inside the other.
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
:::more **Two soap bubbles press together:** the wall between them is flat.

**Wrong turns**
- Equations added.
- y-values not found, if they are asked: ±0.866.
- Used when the circles do not meet: then the line still exists ("radical axis"), but no common points.

**By symmetry:** equal circles with centres 0 and 1: the line is the perpendicular in the middle: x = ½ ✓: no calculation.

**Length of the common chord:** √3 = 1.73. **Common area:** 2π/3 − √3/2 = 1.23: a well-known lens.

**For unequal circles** the line is nearer to the smaller one, still perpendicular to the line of centres.

**The method in general:** subtracting two equations removes the nonlinear part: GPS does just this: distance equations (spheres) subtracted: linear equations for the place. And three-antenna or fault location with travelling waves: the same trick.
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
