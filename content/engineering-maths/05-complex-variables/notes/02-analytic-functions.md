A function of $z$ is **analytic** when it has a derivative at every point of a region, with the same value whichever way you approach the point. That one demand is strong: it gives the Cauchy-Riemann equations, and every theorem in the rest of this chapter rests on it. GATE asks "which of these is analytic?" almost every other year.

## Derivative and analytic functions

```definition
- Write $f(z) = u(x, y) + i\,v(x, y)$, with $u$ and $v$ real.
- $f$ is **differentiable** at $z_0$ if $f'(z_0) = \displaystyle\lim_{\Delta z \to 0} \frac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$ exists and is the same from every direction.
- $f$ is **analytic** at $z_0$ if it is differentiable at every point of some small disc round $z_0$. It is analytic in a region if it is analytic at every point of the region.
- An **entire** function is analytic in the whole plane: polynomials, $e^z$, $\sin z$, $\cos z$.
- A **singular point** is a point where $f$ stops being analytic, such as $z = a$ for $\dfrac{1}{z - a}$.
```

```formula
- **Cauchy-Riemann (CR) equations:** $\quad u_x = v_y, \qquad u_y = -v_x$.
- If $u, v$ have continuous partial derivatives and satisfy CR in a region, $f$ is analytic there, and $f'(z) = u_x + i\,v_x$.
- **Rules:** sums, differences, products and compositions of analytic functions are analytic. A quotient $p(z)/q(z)$ is analytic except where $q(z) = 0$.
- **Harmonic:** the real and imaginary parts of an analytic function satisfy Laplace's equation, $u_{xx} + u_{yy} = 0$ and $v_{xx} + v_{yy} = 0$. Then $v$ is called a **harmonic conjugate** of $u$.
```

### Why the Cauchy-Riemann equations

On a line you can come to a point only from the left or the right. In the plane you can come from every side. For a derivative, all must give the same answer. Test just two ways.

**Come along $x$:** $\Delta z = \Delta x$. The quotient is $u_x + i\,v_x$.

**Come along $y$:** $\Delta z = i\,\Delta y$. The quotient is $\dfrac{u_y + i\,v_y}{i} = v_y - i\,u_y$ (since $\frac1i = -i$).

Both must be equal. Real part: $u_x = v_y$. Imaginary part: $v_x = -u_y$. **These are the CR equations.** They say no more than: "the slope is the same from both sides".

![Two ways to come to a point must give the same slope](fig:cv-cr)

**What does it mean as a picture?** Near a point, an analytic function multiplies every small step by the same complex number $f'(z)$: it turns and stretches all steps alike. $\bar z$ does not do this: it leaves a step along $x$ as it is and turns a step along $y$ over. So it has no derivative anywhere.

**Why harmonic?** Differentiate the first equation by $x$: $u_{xx} = v_{yx}$. The second by $y$: $u_{yy} = -v_{xy}$. Add: 0. So each half of an analytic function is a possible electric potential in empty space.

```example Worked example 1: z² passes the test
Check the CR equations for $f(z) = z^2$.
:::given $z^2 = (x + iy)^2 = x^2 - y^2 + i\,2xy$, so $u = x^2 - y^2$, $v = 2xy$
:::find $u_x, v_y, u_y, v_x$
:::idea The slope must be the same from every direction. This gives two conditions.
:::step Partial derivatives.
$u_x = 2x = v_y$, $\quad u_y = -2y = -v_x$
:::answer $\ans{\text{CR holds everywhere, so } z^2 \text{ is analytic (entire)}}$, and $f'(z) = u_x + iv_x = 2x + 2iy = 2z$.
:::more **A map without distortion:** small squares stay squares, only turned and enlarged.

**Wrong turns**
- (x + iy)² = x² + y².
- u_y = v_x: the minus is missing ✓.
- v = 2ixy: v is without i.

**Why these two conditions?** Going a step in x and a step in y must give the same slope ✓: f′ = u_x + iv_x = v_y − iu_y.

**At which place are angles not kept?** f′ = 0: z = 0: angles double ✓ ("conformal except at critical points").

**Polar CR:** u_r = v_θ/r, v_r = −u_θ/r ✓: for zⁿ and ln z easier.

**Entire functions:** polynomials, e^z, sin z, cos z ✓; not: 1/z, tan z, ln z.

**u = const and v = const** cross at right angles ✓: field lines and equipotentials.

**Quick test for formulas:** if only z occurs (no z̄, |z|, Re), it is analytic.
:::remember **u_x = v_y, u_y = −v_x.**
```

```example Worked example 2: z̄ fails
Is $f(z) = \bar z$ analytic?
:::given $\bar z = x - iy$, so $u = x$, $v = -y$
:::find $u_x$ and $v_y$
:::idea A mirror picture breaks the condition.
:::step First CR equation.
$u_x = 1$ but $v_y = -1$
:::answer $\ans{\text{not analytic anywhere}}$, even though $\bar z$ is continuous everywhere.
:::more **A mirror turns left into right:** no turning and stretching can do this.

**Wrong turns**
- "Smooth, so analytic": real smoothness is not enough ✓.
- Second condition holds (0 = 0): both are needed.

**From two directions:** Δz̄/Δz: along x: +1; along y: −1 ✓: no slope.

**The one-line rule:** ∂f/∂z̄ = 0 ✓: f written with z and z̄: any z̄ kills.

**Test by it:** x = (z + z̄)/2: not; |z|² = z z̄: only at z = 0 differentiable, analytic nowhere ✓: subtle MCQ: "differentiable at a point" is not "analytic".

**e^(z̄), z̄², Re z, Im z, |z|, arg z:** nowhere ✓.

**conj(f(z̄))** is analytic again: two mirrors ✓.

**Consequence:** ∮z̄ dz ≠ 0: = 2i · area ✓: planimeter: next lesson.
:::remember **z̄: 1 ≠ −1, nowhere analytic.**
```

```example Worked example 3: a real-valued function
Is $f(z) = z + \bar z$ analytic? Is it continuous?
:::given $z + \bar z = 2x$, so $u = 2x$, $v = 0$
:::find CR
:::idea A purely real function that changes can never pass.
:::step $u_x = 2$, $v_y = 0$.
They are never equal.
:::answer $\ans{\text{continuous everywhere, analytic nowhere}}$
:::more **A lift that only moves along one line** cannot turn: but analytic means turning is allowed everywhere.

**Wrong turns**
- "2x is linear, so fine" ✓: x alone is no function of z.
- Second CR fine: 0 = 0.

**General theorem:** real-valued + analytic → constant ✓; also |f| constant → constant; Re f constant → constant.

**z − z̄** = 2iy: the same: nowhere.

**z + 1/z:** analytic but at 0 ✓: do not mix up: on the unit circle it equals 2 cos θ.

**Continuity is cheap:** u and v continuous.

**In MCQs:** "analytic nowhere, continuous everywhere" fits: z̄, Re z, |z|, |z|² ✓.

**Direction test:** Δf/Δz along y: 0; along x: 2.

**By z̄ rule:** ∂f/∂z̄ = 1 ≠ 0 ✓ 3 seconds.
:::remember **v = 0 → u must be constant.**
```

```remember
- A function that is **real-valued** (like $\text{Re}(z)$, $\text{Im}(z)$, $|z|$, $|z|^2$, $e^{|z|}$) has $v = 0$, so CR forces $u_x = u_y = 0$: it is analytic only if it is a constant.
- A function that really depends on $\bar z$ (the $\bar z$ does not cancel) is not analytic.
- Continuous does **not** mean differentiable. Differentiable does mean continuous.
- The real and imaginary parts of a differentiable function need **not** be differentiable as functions of $z$ (they are real-valued).
```

```example Worked example 4: analytic inside a disc
Which of these is analytic in the region $|z| \le 1$: $\;\dfrac{1}{z}$, $\;\dfrac{1}{z - 0.5i}$, $\;\dfrac{z}{z - 3}$?
:::given each is analytic except where its bottom is zero
:::find which singular point lies outside the disc
:::idea Only the zeros of the bottom are bad points.
:::step The singular points are $0$, $0.5i$ and $3$, with moduli $0$, $0.5$ and $3$.
Only $3$ lies outside $|z| \le 1$.
:::answer $\ans{\dfrac{z}{z - 3}}$
:::more **Is there a hole in the plate on which you want to stand?**

**Wrong turns**
- 1/z "analytic except at a point, that's enough" ✓: no: the whole region counts.
- z/(z − 3) bad because of 3: outside.

**What would fit for |z| ≤ 4?** None.

**A few more to sort for |z| ≤ 1:** tan z: first pole π/2 = 1.57: outside ✓ good; 1/(z² + 4): ±2i: good; 1/sin z: 0: bad; e^(1/z): bad; ln(z + 2): cut from −2: good ✓.

**What does it give?** ∮ over |z| = 1 is 0 ✓; Taylor series about 0 with radius = distance to the nearest bad point: 3 ✓: MCQ.

**On the edge?** Pole at |z| = 1: not analytic in the closed disc.

**ROC of signals** is the same thought ✓.

**Only denominators, logs and roots** make trouble.
:::remember **Are they outside the region?**
```

```example Worked example 5: find the harmonic conjugate
Show that $u = x^2 - y^2 + 2x$ is harmonic, and find $v$ and $f(z)$.
:::given $u_{xx} = 2$, $u_{yy} = -2$, sum 0, so $u$ is harmonic
:::find $v$ with $v_y = u_x$, $v_x = -u_y$
:::idea From u get v by the two conditions, step by step.
:::step $v_y = 2x + 2$, so $v = 2xy + 2y + g(x)$. Then $v_x = 2y + g'(x)$ must equal $-u_y = 2y$, so $g$ is a constant.
$v = 2xy + 2y$
:::answer $\ans{f(z) = z^2 + 2z}$ (plus an imaginary constant)
:::more **Find the partner for the dance:** u is given, v must match every step.

**Wrong turns**
- v_x = +u_y.
- g(x) forgotten or left with y.
- v = 2xy.

**The quick way (Milne-Thomson):** f′(z) = u_x − iu_y with x = z, y = 0: 2z + 2: f = z² + 2z ✓: two lines: always use it.

**Check:** z² + 2z: imaginary part 2xy + 2y ✓.

**Not every u has a partner:** first u_xx + u_yy = 0: e.g. x² + y² fails ✓.

**Physics:** u potential, v flow lines ✓: field between plates, water flow.

**The constant:** given by a point: f(0) = 3i: + 3i.

**v given, u wanted:** f′ = v_y + iv_x ✓.

**Practice:** u = e^x cos y → e^z; u = ln r → ln z; u = x³ − 3xy² → z³ ✓.
:::remember **Integrate v_y = u_x, then fix g(x) with v_x.**
```

```example Worked example 6: choose the constants
Find $a$ and $b$ so that $f(z) = (x^2 + a y^2) + i\,b\,xy$ is analytic.
:::given $u = x^2 + ay^2$, $v = bxy$
:::find CR
:::idea Put it into both conditions and compare.
:::step $u_x = 2x$, $v_y = bx$, so $b = 2$. $u_y = 2ay$, $-v_x = -by = -2y$, so $a = -1$.
:::answer $\ans{a = -1, \; b = 2}$, and then $f(z) = z^2$.
:::more **Two screws to turn till the machine runs smoothly.**

**Wrong turns**
- a = 1.
- b = −2.
- b without i: here ibxy: v = bxy ✓.

**Shortcut:** put y = 0: f(x) = x²: so f(z) must be z² ✓: then compare: x² − y² + 2ixy: no derivatives at all: works whenever f is analytic.

**By harmonic test:** u: 2 + 2a = 0: a = −1 ✓.

**A longer one:** (x² + axy + by²) + i(cx² + dxy + y²): y = 0: (1 + ic)z²; compare: a = −2c, b = −1, d = 2, and y²: −c = 1: c = −1, a = 2 ✓: result (1 − i)z²: typical GATE shape.

**Unknown numbers = CR equations** compared power by power.

**Then questions like f′(1 + i):** 2(1 + i) ✓.
:::remember **x² − y² + 2ixy = z².**
```

```watchout
- Check **both** CR equations; one alone is not enough.
- "Continuous" and "analytic" are different questions; answer each one.
- A function with a singular point only outside the region is still analytic **in** that region.
```

## Exercise 5B

1. Is $f(z) = e^z$ analytic? Find $f'(z)$ from $u_x + iv_x$.
2. Is $f(z) = |z|^2$ analytic anywhere except possibly at one point? At which point does it have a derivative?
3. Is $f(z) = \text{Re}(z)$ analytic?
4. Find the singular points of $\dfrac{z + 1}{z^2 + 4}$.
5. Which of $\dfrac{1}{z - 2}$, $\dfrac{1}{z + 0.5}$, $\dfrac{1}{z}$ is analytic in $|z| < 1$?
6. Show that $u = 2xy$ is harmonic and find a harmonic conjugate $v$.
7. Find $k$ so that $u = x^3 + kxy^2$ is harmonic.
8. $f(z) = x + ay + i(bx + y)$. Find $a$ and $b$ so that $f$ is analytic.
9. Is $f(z) = z\bar z + z$ analytic?
10. True or false: if $g$ and $h$ are analytic at $z_0$, then $gh$ is analytic at $z_0$.

**Answers:** 1. Yes, $f'(z) = e^z$ 2. No; only at $z = 0$ 3. No 4. $z = \pm 2i$ 5. $\dfrac{1}{z - 2}$ 6. $v = y^2 - x^2$ 7. $k = -3$ 8. $a = -b$, any $b$ (for example $a = -1$, $b = 1$) 9. No 10. True
