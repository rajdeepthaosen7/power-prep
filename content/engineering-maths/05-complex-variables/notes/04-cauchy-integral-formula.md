Cauchy's integral formula is the tool for the most common GATE question in this chapter: a closed contour integral with one factor $(z - a)$ in the bottom. If $a$ is inside the contour, the answer is $2\pi i$ times the rest of the function at $a$. If $a$ is outside, the answer is 0.

## The formula

```formula
- **Cauchy's integral formula:** if $f$ is analytic on and inside $C$ (counter-clockwise) and $a$ is inside $C$,
  $\displaystyle\oint_C \frac{f(z)}{z - a}\,dz = 2\pi i\,f(a)$.
- **For a higher power:** $\displaystyle\oint_C \frac{f(z)}{(z - a)^{n + 1}}\,dz = \frac{2\pi i}{n!}\,f^{(n)}(a)$.
- **The recipe:** (1) find where the bottom is zero; (2) keep only the points inside $C$; (3) cover up the factor $(z - a)$ and put $z = a$ in what is left; (4) multiply by $2\pi i$.
- If two or more points are inside, split with partial fractions (or use residues, Lesson 5) and add.
- $\dfrac{1}{2\pi i}\displaystyle\oint_C \frac{f(z)}{z - a}\,dz = f(a)$: the factor $\dfrac{1}{2\pi i}$ in front just removes the $2\pi i$.
```

### Why the formula is true

Shrink the loop to a tiny circle round $a$ (allowed, see the last lesson). On this tiny circle $f(z)$ is almost the same everywhere: it is $f(a)$. So take it out of the integral:

$$\oint\frac{f(z)}{z - a}\,dz \approx f(a)\oint\frac{dz}{z - a} = f(a)\cdot2\pi i$$

The smaller the circle, the more exact. And since the size doesn't matter, it **is** exact.

This is a remarkable thing: whoever knows an analytic function on the rim knows it everywhere inside.

**The higher powers** come by differentiating both sides with respect to $a$. Each time the left side gets one more $(z - a)$ below and a factor 1, 2, 3 …, and the right side gets one more dash on $f$. That is where $\dfrac{f^{(n)}(a)}{n!}$ comes from.

```example Worked example 1: the simplest case
Find $\displaystyle\oint_{|z| = 2} \frac{e^z}{z - 1}\,dz$.
:::given $f(z) = e^z$, $a = 1$, $|1| < 2$ so $a$ is inside
:::find $2\pi i\,f(1)$
:::idea The value at the fenced-in point is all that counts.
:::answer $\ans{2\pi i e}$
:::remember **∮f/(z − a)dz = 2πi f(a).**
```

```example Worked example 2: a polynomial on top
Find $\displaystyle\oint_{|z| = 3} \frac{z^2 + 1}{z - 2}\,dz$.
:::given $f(z) = z^2 + 1$, $a = 2$, inside $|z| = 3$
:::find $2\pi i\,f(2)$
:::idea The same: put a into the top.
:::step $f(2) = 4 + 1 = 5$.
:::answer $\ans{10\pi i}$
:::remember **f(2) = 5 → 10πi.**
```

```example Worked example 3: the point is outside
Find $\displaystyle\oint_{|z| = 1} \frac{\cos z}{z - \pi}\,dz$.
:::given the only zero of the bottom is $z = \pi \approx 3.14$, outside $|z| = 1$
:::find by Cauchy's theorem
:::idea First look: is the point inside at all?
:::answer $\ans{0}$
:::remember **Outside → 0.**
```

```example Worked example 4: a factorised bottom, one point inside
Find $\displaystyle\oint_C \frac{dz}{z^2 + 1}$ where $C$ is $|z - i| = 1$, counter-clockwise.
:::given $z^2 + 1 = (z - i)(z + i)$. Distance of $i$ from the centre $i$: 0, inside. Distance of $-i$: $2$, outside.
:::find take $f(z) = \dfrac{1}{z + i}$ and $a = i$
:::idea Two points, one inside. Put the other factor into f.
:::step $f(i) = \dfrac{1}{2i}$.
$2\pi i \times \dfrac{1}{2i}$
:::answer $\ans{\pi}$
:::remember **Factor first; distance from the centre.**
```

```example Worked example 5: both points inside
Find $\displaystyle\oint_{|z| = 2} \frac{z}{z^2 - 1}\,dz$.
:::given $z = 1$ and $z = -1$ are both inside $|z| = 2$
:::find partial fractions
:::idea Both inside: break into two simple ones.
:::step $\dfrac{z}{(z - 1)(z + 1)} = \dfrac{1/2}{z - 1} + \dfrac{1/2}{z + 1}$.
Each piece gives $2\pi i \times \tfrac12 = \pi i$.
:::answer $\ans{2\pi i}$
:::remember **2πi × sum.**
```

```example Worked example 6: a cube in the bottom
Find $\displaystyle\oint_{|z| = 2} \frac{e^{2z}}{(z - 1)^3}\,dz$.
:::given $f(z) = e^{2z}$, $a = 1$ inside, $n + 1 = 3$ so $n = 2$
:::find $\dfrac{2\pi i}{2!}f''(1)$
:::idea A higher power asks for derivatives.
:::step $f''(z) = 4e^{2z}$, so $f''(1) = 4e^2$.
$\dfrac{2\pi i}{2} \times 4e^2$
:::answer $\ans{4\pi i e^2}$
:::remember **2πi f⁽ⁿ⁾(a)/n!, power n + 1.**
```

```remember
- With one point inside, cover up its factor and put in the point; multiply by $2\pi i$.
- The "rest of the function" $f(z)$ must itself be analytic inside $C$. If another zero of the bottom is also inside, use partial fractions or residues.
- Circles in GATE are often off-centre, like $|z + 1| = 1$ (centre $-1$) or $|z - i/2| = 1$ (centre $i/2$). Measure distances from that centre.
```

```watchout
- $|z + 1| = 1$ has its centre at $-1$, not at $+1$.
- With $(z - a)^3$ the formula has $f''(a)/2!$, not $f''(a)$.
- Some options drop the $2\pi i$ or keep only $\pi i$; check what you multiply by.
```

## Exercise 5D

1. Find $\displaystyle\oint_{|z| = 1} \frac{\sin z}{z}\,dz$.
2. Find $\displaystyle\oint_{|z| = 4} \frac{z^3}{z - 3}\,dz$.
3. Find $\displaystyle\oint_{|z| = 1} \frac{e^z}{z - 2}\,dz$.
4. Find $\displaystyle\frac{1}{2\pi i}\oint_{|z + 1| = 1} \frac{dz}{z + 1}$.
5. Find $\displaystyle\oint_{|z| = 1} \frac{e^z}{z^2}\,dz$.
6. Find $\displaystyle\oint_{|z| = 3} \frac{dz}{z(z - 2)}$.
7. Find $\displaystyle\oint_{|z - 2| = 1} \frac{dz}{z(z - 2)}$.
8. Find $\displaystyle\oint_{|z| = 2} \frac{z^2}{(z - 1)^2}\,dz$.
9. Find $\displaystyle\oint_{|z + 2i| = 1} \frac{dz}{z^2 + 4}$.
10. Find $\displaystyle\oint_{|z| = 2} \frac{\cos z}{z}\,dz$ taken clockwise.

**Answers:** 1. 0 2. $54\pi i$ 3. 0 4. 1 5. $2\pi i$ 6. 0 7. $\pi i$ 8. $4\pi i$ 9. $-\tfrac{\pi}{2}$ 10. $-2\pi i$
