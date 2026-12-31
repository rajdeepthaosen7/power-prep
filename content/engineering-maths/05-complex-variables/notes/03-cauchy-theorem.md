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
:::remember **Put in both z and dz.**
```

```example Worked example 3: an analytic function, any path
Find $\displaystyle\int_0^{1 + i} z^2\,dz$.
:::given $z^2$ is entire, with $F = z^3/3$
:::find $F(1 + i) - F(0)$
:::idea Analytic: only the ends count, as with a hill.
:::step $(1 + i)^2 = 2i$, so $(1 + i)^3 = 2i(1 + i) = -2 + 2i$.
:::answer $\ans{\dfrac{-2 + 2i}{3}}$, the same on every path from $0$ to $1 + i$.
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
:::remember **∮ = 0.**
```

```example Worked example 5: inside or outside?
Find $\displaystyle\oint_C \frac{dz}{z - 2}$ counter-clockwise round (a) $|z| = 1$ and (b) $|z| = 3$.
:::given the only singular point is $z = 2$, with $|2| = 2$
:::find whether it is inside each circle
:::idea Is the bad point fenced in or not?
:::step (a) $2 > 1$: outside. (b) $2 < 3$: inside.
:::answer $\ans{(a)\ 0 \qquad (b)\ 2\pi i}$
:::remember **∮dz/(z − a) = 2πi inside, 0 outside.**
```

```example Worked example 6: z̄ round the unit circle
Find $\displaystyle\oint_{|z| = 1} \bar z\,dz$ counter-clockwise.
:::given on $|z| = 1$, $z\bar z = 1$, so $\bar z = \dfrac1z$
:::find $\oint \dfrac{dz}{z}$
:::idea On the unit circle z̄ is 1/z.
:::answer $\ans{2\pi i}$. This is not 0, because $\bar z$ is not analytic. The trick $\bar z = 1/z$ works only on the unit circle.
:::remember **2πi.** Only there!
```

```example Worked example 7: clockwise
Find $\displaystyle\oint_C \frac{dz}{z}$ with $C$ the circle $|z| = 1$ taken **clockwise**, and $\displaystyle\oint_C 5z\,dz$ on the same path.
:::given clockwise flips the sign of the counter-clockwise answer
:::find both
:::idea The other way round only changes the sign.
:::step Counter-clockwise these are $2\pi i$ and $0$.
:::answer $\ans{-2\pi i \text{ and } 0}$. Minus zero is still zero.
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
