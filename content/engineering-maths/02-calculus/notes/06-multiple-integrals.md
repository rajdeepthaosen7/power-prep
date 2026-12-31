A double integral $\iint_R f(x, y)\,dx\,dy$ adds up $f$ over a region $R$ of the $xy$ plane. If $f$ is a height, the answer is the **volume** under the surface; if $f = 1$, it is the **area** of $R$. GATE asks you to set up the limits, change the order, or work out a small volume.

## Working out a double integral

```formula
- Do the **inner** integral first, holding the outer variable fixed, then the outer one.
- Rectangle $a \le x \le b$, $c \le y \le d$: limits are all constants, and the order does not matter.
- If $f(x, y) = g(x)h(y)$ on a rectangle: $\iint f = \left(\int g\,dx\right)\left(\int h\,dy\right)$.
- Region between curves: for each fixed $x$ from $a$ to $b$, $y$ runs from the lower curve $y_1(x)$ to the upper curve $y_2(x)$:
$$\int_{x=a}^{b}\int_{y = y_1(x)}^{y_2(x)} f(x, y)\,dy\,dx$$
- **Volume** under $z = f(x, y)$ over $R$: $\iint_R f\,dA$. **Area** of $R$: $\iint_R 1\,dA$.
```

### What the two integrals do

Cut a loaf of bread. First take one slice at a fixed $x$: its area is $\int f\,dy$. Then add all slices along $x$: $\int(\text{slice area})\,dx$. This is why the inner limits may depend on $x$ (the slices have different lengths), but the outer limits must be plain numbers (the loaf begins and ends somewhere).

```example Worked example 1: a rectangle
Find $\displaystyle\int_0^1\int_0^2 xy^2\,dy\,dx$.
:::given a rectangle and a product $x \cdot y^2$
:::find the value
:::idea On a rectangle a product falls apart into two easy ones.
:::step Split into two single integrals.
$\left(\int_0^1 x\,dx\right)\left(\int_0^2 y^2\,dy\right)$
:::step Each one.
$\tfrac12 \times \tfrac83$
:::answer $\ans{\tfrac43}$
:::remember **∫∫f(x)g(y) = ∫f · ∫g, only on a rectangle.**
```

```example Worked example 2: volume over a triangle (GATE 2015 style)
Find the volume under $z = e^{y}$ over the triangle bounded by $y = x$, $y = 0$ and $x = 1$.
:::given the triangle: for each $x$ from 0 to 1, $y$ goes from 0 up to $x$
:::find the volume
:::idea Cut the triangle into thin strips and ask from where to where each strip goes.
:::step Inner integral in $y$.
$\int_0^x e^y\,dy = e^x - 1$
:::step Outer integral in $x$.
$\int_0^1 (e^x - 1)\,dx = (e - 1) - 1$
:::answer $\ans{e - 2 \approx 0.718}$
:::remember **Inner limits may hold x, outer ones only numbers.**
```

```example Worked example 3: a region between two curves
Set up and find the area of the region where $y > x^2$ and $x > y^2$ (inside the unit square).
:::given the curves $y = x^2$ and $x = y^2$ (that is $y = \sqrt x$) meet at $(0, 0)$ and $(1, 1)$
:::find the area
:::idea In each strip: from the lower curve to the upper.
:::step For each $x$ from 0 to 1, $y$ runs from $x^2$ (lower) to $\sqrt{x}$ (upper).
$\displaystyle\int_0^1\int_{x^2}^{\sqrt x} dy\,dx$
:::step Inner: $\sqrt x - x^2$. Outer: $\tfrac23 - \tfrac13$.
$\tfrac13$
:::answer $\ans{\tfrac13}$. With $x$ inside instead: $\int_{y=0}^{1}\int_{x=y^2}^{\sqrt y} dx\,dy$, the same shape.
:::remember **Area = ∫(√x − x²)dx = 1/3.**
```

## Changing the order of integration

You may also cut the same loaf the other way. The bread is the same, only the slices differ. **Never turn the limits round by rule. Draw the region, turn your knife, and read the new limits from the picture.**

![The same region cut in two ways](fig:cal-order)

Why would one change the order? Because sometimes only one way can be done by hand. $\int e^{y^2}dy$ has no simple answer. But if we first integrate over $x$, a factor $y$ appears, and $ye^{y^2}$ is easy.

```example Worked example: the limits from two curves (GATE 2009)
$f(x, y)$ is defined on the unit square. Write the volume under $f$ over the region where $x > y^2$ and $y > x^2$.
:::given $\given{x > y^2},\ \given{y > x^2}$ inside the unit square
:::find the limits
:::idea Two parabolas that meet at $(0, 0)$ and $(1, 1)$. The region is the leaf between them.
:::step Cut upwards at a fixed $x$. The lower edge is $y = x^2$.
from $y = x^2$
:::step The upper edge comes from $x = y^2$, that is $y = \sqrt x$.
to $y = \sqrt x$
:::step The leaf reaches from $x = 0$ to $x = 1$.
outer limits 0 and 1
:::answer $\ans{\displaystyle\int_0^1\int_{x^2}^{\sqrt x}f(x, y)\,dy\,dx}$
:::remember **Options with letters in the outer limits can be crossed out at once.**
```

```example Worked example 4: reversing the order
Reverse the order in $\displaystyle\int_0^1\int_x^1 f(x, y)\,dy\,dx$.
:::given for each $x$ in $[0, 1]$, $y$ runs from $x$ to 1: the triangle above the line $y = x$
:::find the same region with $x$ inside
:::idea The same land, now cut the other way.
:::step The triangle has corners $(0, 0)$, $(0, 1)$ and $(1, 1)$. For each $y$ from 0 to 1, $x$ runs from 0 to $y$.
$\displaystyle\int_0^1\int_0^y f(x, y)\,dx\,dy$
:::answer $\ans{\int_{y=0}^{1}\int_{x=0}^{y} f\,dx\,dy}$. Always draw the region first.
:::remember **Draw it, then read the limits again.**
```

## Change of variables and polar form

```formula
- New variables $u(x, y)$, $v(x, y)$: $dx\,dy = |J|\,du\,dv$, where $J = \dfrac{\partial(x, y)}{\partial(u, v)} = \begin{vmatrix} x_u & x_v \\ y_u & y_v \end{vmatrix}$.
- Polar: $x = r\cos\theta$, $y = r\sin\theta$, $\;dx\,dy = r\,dr\,d\theta$.
- Change the **limits** too: find where the old boundaries go in the new variables.
```

### Why the factor $|J|$, and why $r\,dr\,d\theta$

In the new variables a small square $du\,dv$ is not a small square in the old picture. It is a small slanted patch. How large is it? In linear algebra we saw it: the determinant is the factor by which areas grow. So $dx\,dy = |J|\,du\,dv$.

![The small patch in polar form has the sides dr and r dθ](fig:cal-polar)

In polar form you see it at once. The patch has one side $dr$ and another side which is an arc: $r\,d\theta$. The further out, the longer the arc. So the area is $r\,dr\,d\theta$.

```example Worked example 5: change of variables
Rewrite $\displaystyle\int_0^4\int_{y}^{y + 2} (x - y)\,dx\,dy$ using $u = x - y$, $v = y$.
:::given $\given{x = u + v, \; y = v}$
:::find the new integral
:::idea New letters make the slanting region a rectangle.
:::step Jacobian: $x_u = 1$, $x_v = 1$, $y_u = 0$, $y_v = 1$.
$J = 1 \cdot 1 - 1 \cdot 0 = 1$
:::step Limits: $x = y$ gives $u = 0$; $x = y + 2$ gives $u = 2$. $y$ from 0 to 4 gives $v$ from 0 to 4.
$u: 0 \to 2, \; v: 0 \to 4$
:::answer $\ans{\int_0^4\int_0^2 u\,du\,dv = 8}$
:::remember **dx dy = |J| du dv.**
```

```example Worked example 6: polar form
Find $\displaystyle\iint_R (x^2 + y^2)\,dx\,dy$ over the disc $x^2 + y^2 \le 4$.
:::given $x^2 + y^2 = r^2$, $r$ from 0 to 2, $\theta$ from 0 to $2\pi$
:::find the value
:::idea For a disc use rings; a ring farther out is longer, so there is the extra r.
:::step Change to polar, remembering the extra $r$.
$\displaystyle\int_0^{2\pi}\int_0^2 r^2 \cdot r\,dr\,d\theta$
:::step Inner: $\left[\tfrac{r^4}{4}\right]_0^2 = 4$. Outer: $\times 2\pi$.
$8\pi$
:::answer $\ans{8\pi \approx 25.1}$
:::remember **dA = r dr dθ.**
```

```remember
- Draw the region before writing limits.
- Inner limits may depend on the outer variable, never the other way round.
- Polar: $dx\,dy = r\,dr\,d\theta$. Change of variables: multiply by $|J|$.
```

```watchout
- The outer limits must be **numbers**. An answer like $\int_{y = x^2}^{1}\int_{x = y^2}^{1}$ has variables outside, so it cannot be right.
- Do not forget the $r$ in polar form, or the Jacobian when you substitute.
```

## Exercise 2F

1. Find $\displaystyle\int_0^2\int_0^3 (x + y)\,dy\,dx$.
2. Find $\displaystyle\int_0^1\int_0^x y\,dy\,dx$.
3. Find the volume under $z = x + y$ over the square $0 \le x \le 1$, $0 \le y \le 1$.
4. Reverse the order of $\displaystyle\int_0^2\int_0^{x} f\,dy\,dx$.
5. Find the area between $y = x$ and $y = x^2$ as a double integral.
6. Find $\displaystyle\iint dx\,dy$ over the disc $x^2 + y^2 \le 9$ using polar form.
7. With $u = x + y$, $v = x - y$, find $|J| = \left|\dfrac{\partial(x, y)}{\partial(u, v)}\right|$.
8. Find $\displaystyle\int_0^1\int_0^1 e^{x + y}\,dx\,dy$.

**Answers:** 1. 15 2. $\tfrac16$ 3. 1 4. $\int_0^2\int_y^2 f\,dx\,dy$ 5. $\int_0^1\int_{x^2}^{x} dy\,dx = \tfrac16$ 6. $9\pi$ 7. $\tfrac12$ 8. $(e - 1)^2 \approx 2.95$
