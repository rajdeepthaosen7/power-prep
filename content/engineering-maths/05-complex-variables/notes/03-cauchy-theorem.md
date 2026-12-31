A contour integral adds up $f(z)\,dz$ along a path in the complex plane, in the same way as the line integrals of the last chapter. For an analytic function round a closed loop, the answer is simply zero. That fact, Cauchy's theorem, is the reason the hard-looking GATE integrals usually take two lines.

## Integrating along a path

```definition
- A **contour** is a path in the plane made of smooth pieces. A **closed** contour ends where it starts; we write $\oint_C$.
- With $f = u + iv$ and $dz = dx + i\,dy$: $\quad \displaystyle\int_C f(z)\,dz = \int_C (u\,dx - v\,dy) + i\int_C (v\,dx + u\,dy)$.
- **Positive direction:** counter-clockwise (anticlockwise), with the inside of the loop on your left. Going clockwise changes the sign.
```

```formula
- **Method:** write the path as $z(t)$, $a \le t \le b$. Then $\displaystyle\int_C f(z)\,dz = \int_a^b f\big(z(t)\big)\,z'(t)\,dt$.
- **Straight segment** from $z_1$ to $z_2$: $z(t) = z_1 + t(z_2 - z_1)$, $0 \le t \le 1$, $dz = (z_2 - z_1)\,dt$.
- **Circle** $|z - a| = r$, counter-clockwise: $z = a + re^{it}$, $0 \le t \le 2\pi$, $dz = ire^{it}\,dt$.
- If $f$ is analytic with $F' = f$ along the path, then $\displaystyle\int_{z_1}^{z_2} f(z)\,dz = F(z_2) - F(z_1)$, on any path.
```

```example Worked example 1: a function that is not analytic
Find $\displaystyle\int_C \bar z\,dz$ along the straight line from $0$ to $1 + i$.
:::given $z = t(1 + i)$, $\bar z = t(1 - i)$, $dz = (1 + i)\,dt$, $0 \le t \le 1$
:::find $\int_0^1 t(1 - i)(1 + i)\,dt$
:::idea Not analytic: then the way matters and you must walk it.
:::step $(1 - i)(1 + i) = 2$.
$\displaystyle\int_0^1 2t\,dt$
:::answer $\ans{1}$. Because $\bar z$ is not analytic, the answer would change on another path.
:::more **A walk in wind that changes with the place:** the effort depends on the way.

**Wrong turns**
- F = z̄²/2.
- dz = dt.
- 0.

**Other way, first right then up:** ∫₀¹x dx + ∫₀¹(1 − iy)i dy = ½ + i + ½ = 1 + i ✓: different from 1: proof.

**Difference:** i = 2i · area of the triangle (½) ✓: Green.

**Physics:** ∫z̄ dz = work + i · flux of the field (x, y).

**When does one have to walk?** If z̄, x, y, |z| stand in it ✓.

**Method:** 1 write z(t); 2 dz = z′dt; 3 put in; 4 ordinary integral ✓.

**For circles:** z = re^(iθ), dz = iz dθ.

**|z| along the same line:** √2t(1 + i): (1 + i)/√2 ✓.
:::remember **z = z(t), dz = z′dt.**
```

```example Worked example 2: x and y in the integrand
Find $\displaystyle\int_C (x + iy^2)\,dz$ along the straight line from $0$ to $1 + i$.
:::given on the line $y = x$, so $z = x(1 + i)$, $dz = (1 + i)\,dx$, $0 \le x \le 1$
:::find the integral in $x$
:::idea On the line y = x everything is in x.
:::step Put $y = x$.
$\displaystyle\int_0^1 (x + ix^2)(1 + i)\,dx = (1 + i)\left(\tfrac12 + \tfrac{i}{3}\right)$
:::answer $\ans{\tfrac12 + \tfrac i3 + \tfrac i2 - \tfrac13 = \tfrac16 + \tfrac{5i}{6}}$
:::more **A path along the diagonal: x and y walk hand in hand.**

**Wrong turns**
- y² = x: y = x ✓.
- dz = dx.
- i² sign: i/3 · i = −⅓ ✓.

**Finish:** 1/6 + 5i/6 ✓.

**First right then up:** ½ + ∫(1 + iy²)i dy = ½ + i − ⅓ = 1/6 + i ✓: differs.

**Along the parabola y = x²:** dz = (1 + 2ix)dx: ∫(x + ix⁴)(1 + 2ix) = ½ + 2i/3 + i/5 − ⅓ = 1/6 + 13i/15 ✓ third value.

**Real part the same in all three:** by chance of ∫x dx and −∫y²dy: both depend only on the ends ✓ nice eye.

**So before calculating:** is the integrand analytic? If yes: only ends.

**Exam says the path clearly:** "along y = x²" is a signal for a non-analytic one ✓.
:::remember **Put in both z and dz.**
```

```example Worked example 3: an analytic function, any path
Find $\displaystyle\int_0^{1 + i} z^2\,dz$.
:::given $z^2$ is entire, with $F = z^3/3$
:::find $F(1 + i) - F(0)$
:::idea Analytic: only the ends count, as with a hill.
:::step $(1 + i)^2 = 2i$, so $(1 + i)^3 = 2i(1 + i) = -2 + 2i$.
:::answer $\ans{\dfrac{-2 + 2i}{3}}$, the same on every path from $0$ to $1 + i$.
:::more **A mountain hike:** gain in height depends only on start and end.

**Wrong turns**
- (1 + i)³ = 1 + i³.
- 2z.
- Walking the path: right but long.

**Polar:** (√2)³∠135° = 2.83∠135° = −2 + 2i ✓.

**Size:** 0.943.

**To the point i:** i³/3 = −i/3 ✓.

**Closed way:** 0.

**With 1/z:** F = ln z: allowed as long as one does not go round 0 ✓: from 1 to i: iπ/2 (short way), −3πi/2 the other way round ✓: the difference is 2πi: that is the seed of residues.

**e^z from 0 to πi:** −1 − 1 = −2 ✓ well liked.

**cos z from 0 to π/2 · i:** sin = i sinh 1.571 = 2.30i.
:::remember **F(end) − F(start).**
```

## Cauchy's theorem

```formula
- **Cauchy's theorem:** if $f$ is analytic on and inside a closed contour $C$, then $\displaystyle\oint_C f(z)\,dz = 0$.
- **The key integral:** for the circle (or any closed contour) $C$ taken counter-clockwise,
  $\displaystyle\oint_C \frac{dz}{z - a} = \begin{cases} 2\pi i & a \text{ inside } C \\ 0 & a \text{ outside } C \end{cases}$
- For any whole number $n \ne -1$: $\displaystyle\oint_C (z - a)^n\,dz = 0$.
- Only what lies **inside** the contour matters. A singular point outside it changes nothing.
```

### Why the answer round a loop is zero

Write the integral with real parts: $\oint(u\,dx - v\,dy) + i\oint(v\,dx + u\,dy)$. These are two ordinary line integrals, and for each you know Green's theorem from the vector chapter:

$$\oint(u\,dx - v\,dy) = \iint(-v_x - u_y)\,dA$$
$$\oint(v\,dx + u\,dy) = \iint(u_x - v_y)\,dA$$

By the CR equations both brackets are 0 at every point inside. So both integrals are 0. **Cauchy's theorem is Green plus CR.**

### Why $\dfrac1z$ is the exception

Go round the circle $z = re^{it}$. Each small step is $dz = i\,re^{it}\,dt = i\,z\,dt$. So

$$\frac{dz}z = i\,dt$$

The integral of $dz/z$ just counts the angle that you have turned, times $i$. Once round: $2\pi i$. For $(z - a)^n$ with another $n$, each step has a factor $e^{i(n + 1)t}$: arrows that turn round and round and add up to nothing.

### Why the size of the loop doesn't matter

Between a large loop and a small one round the same point the function is analytic. Go round the large one, cross over by a small bridge, go round the small one backwards, and return over the bridge. This is a closed path without a singular point inside, so it gives 0. The bridge is walked twice and cancels. So: large loop = small loop.

![A loop can be shrunk to small circles round the singular points](fig:cv-shrink)

```example Worked example 4: an entire function
Find $\displaystyle\oint_{|z| = 2} (e^z + z^3)\,dz$.
:::given $e^z + z^3$ is analytic everywhere
:::find by Cauchy's theorem
:::idea No bad point anywhere: round trip gives nothing.
:::answer $\ans{0}$
:::more **A round trip in a land without holes:** you come home as you left.

**Wrong turns**
- 2πi times something.
- e² − e⁻²: end points of a diameter.
- "It depends on the radius": no ✓.

**Why?** e^z + z⁴/4 is a stem function: end = start ✓.

**Holds for every closed path:** square, ellipse, figure of eight.

**Is the reverse true?** If all closed integrals vanish: analytic (Morera) ✓. But one zero alone proves nothing: ∮dz/z² = 0 though there is a pole ✓: MCQ trap.

**Look for the poles first, always:** if none inside: write 0 and go on: 5 seconds ✓.

**Disguised:** ∮ (z² − 1)/(z − 1) dz: cancels: 0; ∮ sin z/z: removable: 0 ✓.

**Physics:** field without charge or current inside: Ampere's law with nothing enclosed ✓.
:::remember **∮ = 0.**
```

```example Worked example 5: inside or outside?
Find $\displaystyle\oint_C \frac{dz}{z - 2}$ counter-clockwise round (a) $|z| = 1$ and (b) $|z| = 3$.
:::given the only singular point is $z = 2$, with $|2| = 2$
:::find whether it is inside each circle
:::idea Is the bad point fenced in or not?
:::step (a) $2 > 1$: outside. (b) $2 < 3$: inside.
:::answer $\ans{(a)\ 0 \qquad (b)\ 2\pi i}$
:::more **A lamp post and a rope:** laid around it, the rope catches; laid beside, it slips off.

**Wrong turns**
- (a) 2πi "since there is a pole".
- 1/(2 − 2).
- Radius in the answer: 6πi ✓: does not matter.

**Why 2πi?** z − 2 = re^(iθ): dz/(z − 2) = i dθ: once round: 2πi ✓: the radius cancels: the most important line of the chapter.

**All other powers:** (z − 2)ⁿ, n ≠ −1: 0 ✓: also (z − 2)^(−2).

**Twice round:** 4πi.

**On the path itself (|z| = 2):** principal value πi ✓ seldom.

**Ellipse with half axes 3 and 1:** 2 inside: 2πi: check: 4/9 < 1 ✓.

**Square with corners ±1 ± i:** outside.

**Ampere:** ∮H dl = I ✓: same law, other clothes.
:::remember **∮dz/(z − a) = 2πi inside, 0 outside.**
```

```example Worked example 6: z̄ round the unit circle
Find $\displaystyle\oint_{|z| = 1} \bar z\,dz$ counter-clockwise.
:::given on $|z| = 1$, $z\bar z = 1$, so $\bar z = \dfrac1z$
:::find $\oint \dfrac{dz}{z}$
:::idea On the unit circle z̄ is 1/z.
:::answer $\ans{2\pi i}$. This is not 0, because $\bar z$ is not analytic. The trick $\bar z = 1/z$ works only on the unit circle.
:::more **A costume that fits only at one place:** on the circle of radius 1, z̄ looks like 1/z.

**Wrong turns**
- 0 by Cauchy ✓: not analytic.
- π.

**For radius R:** z̄ = R²/z: 2πiR² ✓ = 2i · area: for every closed curve.

**For a square of side 2 around 0:** 2i · 4 = 8i ✓.

**Directly:** e^(−iθ) · ie^(iθ)dθ = i dθ ✓.

**Others on |z| = 1:** ∮|z| dz = ∮dz = 0; ∮Re z dz = ∮½(z + 1/z) dz = πi ✓; ∮z̄² dz = ∮z⁻² = 0.

**|dz|** instead of dz: length 2π ✓: read.

**Real integrals from it:** cos θ = ½(z + 1/z), dθ = dz/(iz) ✓: how ∫dθ/(2 + cos θ) = 2π/√3 is found.

**Two marks for one thought.**
:::remember **2πi.** Only there!
```

```example Worked example 7: clockwise
Find $\displaystyle\oint_C \frac{dz}{z}$ with $C$ the circle $|z| = 1$ taken **clockwise**, and $\displaystyle\oint_C 5z\,dz$ on the same path.
:::given clockwise flips the sign of the counter-clockwise answer
:::find both
:::idea The other way round only changes the sign.
:::step Counter-clockwise these are $2\pi i$ and $0$.
:::answer $\ans{-2\pi i \text{ and } 0}$. Minus zero is still zero.
:::more **A clock hand instead of the mathematician's turning.**

**Wrong turns**
- 2πi: direction overlooked ✓: read "clockwise".
- 5 · 2πi.

**Which way is positive?** The inside lies at your left hand ✓.

**Ring region between two circles:** outer counter-clockwise, inner clockwise: sum 0 if no pole between ✓: one can shrink paths onto the poles.

**In Nyquist** the path runs clockwise: N = Z − P with its sign ✓: same chapter in control.

**Figure of eight** round two poles: +2πi R₁ − 2πi R₂ ✓ GATE liked it.

**Inverse Laplace:** closing to the left: counter-clockwise: +; to the right: − ✓.

**Notation:** arrows in the picture count more than words.

**Double turn clockwise:** −4πi.
:::remember **Clockwise → minus.**
```

```remember
- First question for every closed contour integral: **where are the singular points, and which are inside?**
- No singular point inside means the answer is 0.
- Higher powers $(z - a)^{-2}, (z - a)^{-3}, \dots$ and all positive powers integrate to 0 round a loop; only $(z - a)^{-1}$ survives.
```

```watchout
- Test "inside" with the distance from the **centre** of the circle: $a$ is inside $|z - c| = r$ when $|a - c| < r$.
- Cauchy's theorem needs $f$ analytic. $\bar z$, $\text{Re}(z)$ and $|z|$ do not obey it.
- Clockwise gives minus the usual answer.
```

## Exercise 5C

1. Find $\displaystyle\int_C z\,dz$ along any path from $0$ to $2 + i$.
2. Find $\displaystyle\int_C \bar z\,dz$ along the straight line from $0$ to $2$ and then from $2$ to $2 + 2i$.
3. Find $\displaystyle\oint_{|z| = 1} \cos z\,dz$.
4. Find $\displaystyle\oint_{|z| = 2} \frac{dz}{z - 1}$ counter-clockwise.
5. Find $\displaystyle\oint_{|z| = 2} \frac{dz}{z - 3}$.
6. Find $\displaystyle\oint_{|z| = 1} \frac{dz}{(z - 0.5)^2}$.
7. Find $\displaystyle\oint_{|z - i| = 1} \frac{dz}{z - 1.5i}$ counter-clockwise.
8. Find $\displaystyle\oint \frac{dz}{z}$ clockwise round $|z| = 4$.
9. Find $\displaystyle\int_C y\,dz$ along the straight line from $0$ to $i$.
10. Find $\displaystyle\oint_{|z| = 2} \bar z\,dz$ counter-clockwise. (Hint: on $|z| = 2$, $\bar z = 4/z$.)

**Answers:** 1. $\tfrac{(2 + i)^2}{2} = \tfrac32 + 2i$ 2. $4 + 4i$ 3. 0 4. $2\pi i$ 5. 0 6. 0 7. $2\pi i$ 8. $-2\pi i$ 9. $\tfrac i2$ 10. $8\pi i$
