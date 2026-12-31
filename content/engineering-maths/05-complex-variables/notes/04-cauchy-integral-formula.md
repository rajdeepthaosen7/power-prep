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
:::more **The rim knows the centre:** from values on the circle one learns the value inside.

**Wrong turns**
- 2πi: f forgotten.
- 2πi e².
- e.

**Value:** 17.08i ✓.

**If |z| = ½:** 0 ✓ always first: inside?

**e^z/z:** 2πi; e^(z)/(z + 1): 2πi/e ✓.

**e^(2z)/(2z − 1):** first pull out: ½e^(2z)/(z − ½): πi e ✓: factor of z must be 1: common slip.

**Why is it so?** Near a, f(z) is nearly f(a): comes out: the rest is 2πi ✓.

**Consequence:** the mean over a circle = value in the centre: potentials ✓: (1/2π)∫f(a + re^(iθ))dθ = f(a): numeric solution of Laplace: mean of the neighbours.

**15 seconds** each.
:::remember **∮f/(z − a)dz = 2πi f(a).**
```

```example Worked example 2: a polynomial on top
Find $\displaystyle\oint_{|z| = 3} \frac{z^2 + 1}{z - 2}\,dz$.
:::given $f(z) = z^2 + 1$, $a = 2$, inside $|z| = 3$
:::find $2\pi i\,f(2)$
:::idea The same: put a into the top.
:::step $f(2) = 4 + 1 = 5$.
:::answer $\ans{10\pi i}$
:::more **A coat hook:** all hangs on the value at 2.

**Wrong turns**
- 2πi · 2.
- z² + 1 = 0: ±i taken as poles: they are zeros ✓.
- |z| = 1: 0.

**Second way:** divide: z + 2 + 5/(z − 2) ✓: first part gives 0, rest 5 · 2πi.

**Value** 31.4i.

**|z − 2| = 0.01:** the same ✓: size does not matter.

**With (z² + 1)/(z − 2)²:** 2πi · f′(2) = 8πi ✓.

**With 1/(2πi) in front:** 5: many GATE questions ask so ✓: read the factor.

**(z² − 4)/(z − 2):** f(2) = 0: 0: removable.

**Ellipse, triangle:** only "is 2 inside" ✓.

**Rational functions:** the remainder theorem of school is the same: remainder f(2) = 5.
:::remember **f(2) = 5 → 10πi.**
```

```example Worked example 3: the point is outside
Find $\displaystyle\oint_{|z| = 1} \frac{\cos z}{z - \pi}\,dz$.
:::given the only zero of the bottom is $z = \pi \approx 3.14$, outside $|z| = 1$
:::find by Cauchy's theorem
:::idea First look: is the point inside at all?
:::answer $\ans{0}$
:::more **The fence is too small:** the dog sits outside.

**Wrong turns**
- 2πi cos π = −2πi ✓: this stands among the options.
- cos z = 0 at π/2 thought to be a pole.
- 180° against 1.

**For |z| = 4:** −2πi.

**Numbers to compare:** π = 3.14, π/2 = 1.57, e = 2.72 ✓: circles |z| = 1, 2, 3 are chosen to fool.

**cos z/(z − π/2) with |z| = 2:** f = cos(π/2) = 0: 0 also inside ✓.

**cos z/z:** 2πi.

**tan z round |z| = 2:** poles ±1.57 inside: each −1: −4πi ✓ harder cousin.

**Order of work:** 1 poles, 2 distance from the centre of the circle, 3 only then calculate ✓: saves half of all mistakes in this chapter.

**Centre not at 0:** |π − centre|.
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
:::more **Two trees, a rope around one.**

**Wrong turns**
- 0: both residues added ✓: valid only for both inside.
- 2πi · 1/(2i) = π: real: no error ✓.
- 1/(−2i).

**Round −i:** −π; round both: 0 ✓.

**The real sister:** ∫₋∞^∞ dx/(x² + 1) = π ✓: exactly this residue: upper half plane: check with tan⁻¹.

**1/(z² + 4) round |z − 2i| = 1:** π/2.

**|z − i| = 1 touches 0:** harmless.

**Distances:** |−i − i| = 2 > 1 ✓: always centre to pole.

**With p/q′:** 1/(2z) at i = 1/(2i) ✓ even shorter.

**e^z/(z² + 1):** πe^i = 1.70 + 2.64i.

**GATE's options:** π, 2πi, 0, −π: each belongs to a slip.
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
:::more **Two guests share the bill equally.**

**Wrong turns**
- 0: "opposite poles cancel": for 1/(z² − 1) yes, with z on top no ✓.
- πi: only one.

**p/q′:** z/(2z) = ½ at both ✓: no fractions needed.

**Large circle view:** z/z² = 1/z for large z: 2πi ✓: all poles inside → look only from far away: the coefficient of 1/z: quickest.

**So:** (3z + 5)/(z² − 1): 6πi ✓; (5)/(z² − 1): 0.

**Round only +1 (|z − 1| = 1):** πi.

**cosh link:** z/(z² − 1) ↔ inverse Laplace cosh t = ½(e^t + e^(−t)) ✓ the two halves.

**Three poles:** same.

**Numerator degree ≥ denominator:** divide first, the polynomial part gives 0 ✓.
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
:::more **A knot tied three times:** one must pull twice (two derivatives) to open it.

**Wrong turns**
- f″/3!.
- Third derivative.
- 2e², e²: chain rule 2² = 4 ✓.

**By series:** z = 1 + w: e² e^(2w)/w³: w² term: e² · 4/2 = 2e²: · 2πi = 4πi e² ✓ second way, no formula.

**Value** 92.9i.

**Table**

| bottom | answer |
|---|---|
| (z − a) | 2πi f |
| (z − a)² | 2πi f′ |
| (z − a)³ | πi f″ |
| (z − a)⁴ | (πi/3) f‴ |

✓ worth a card.

**sin z/z⁴:** (πi/3)(−cos 0) = −πi/3 ✓.

**Polynomials of low degree on top:** z/(z − 1)³: f″ = 0: 0.

**What it says:** an analytic function has all derivatives ✓: no such luxury in real calculus.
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
