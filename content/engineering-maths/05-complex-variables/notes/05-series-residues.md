Near a singular point, a function can be written as a series with negative powers of $(z - a)$. Only one number from that series matters for contour integrals: the coefficient of $\dfrac{1}{z - a}$, called the **residue**. The residue theorem then turns any closed contour integral into "add the residues inside, multiply by $2\pi i$". This is the GATE favourite: about one question a year.

## Taylor and Laurent series

```definition
- **Taylor series** of $f$ analytic in a disc round $a$: $\quad f(z) = \displaystyle\sum_{n = 0}^{\infty} \frac{f^{(n)}(a)}{n!}(z - a)^n$.
- **Laurent series** of $f$ round a singular point $a$: $\quad f(z) = \displaystyle\sum_{n = 0}^{\infty} c_n (z - a)^n + \sum_{n = 1}^{\infty} \frac{b_n}{(z - a)^n}$. The second sum is the **principal part**.
- **Residue** of $f$ at $a$: the coefficient $b_1$ of $\dfrac{1}{z - a}$. Written $\text{Res}(f, a)$.
```

```formula
- $e^z = 1 + z + \dfrac{z^2}{2!} + \dfrac{z^3}{3!} + \cdots$ $\qquad \sin z = z - \dfrac{z^3}{3!} + \cdots$ $\qquad \cos z = 1 - \dfrac{z^2}{2!} + \cdots$
- $\dfrac{1}{1 - z} = 1 + z + z^2 + \cdots$ for $|z| < 1$.
```

```definition
Kinds of singular point at $z = a$:
- **Removable:** no negative powers (example $\dfrac{\sin z}{z}$ at 0). Residue 0.
- **Pole of order $m$:** the negative powers stop at $\dfrac{1}{(z - a)^m}$ (example $\dfrac{1}{(z - 1)^2}$ has a pole of order 2 at 1). Order 1 is a **simple pole**.
- **Essential:** infinitely many negative powers (example $e^{1/z}$ at 0).
```

```example Worked example 1: reading a residue from a series
Find the residue of $\dfrac{e^z}{z^2}$ at $z = 0$.
:::given $e^z = 1 + z + \dfrac{z^2}{2} + \cdots$
:::find the coefficient of $\dfrac1z$ in $\dfrac{e^z}{z^2}$
:::idea The residue is the number in front of 1/z in the series.
:::step Divide each term by $z^2$.
$\dfrac{e^z}{z^2} = \dfrac{1}{z^2} + \dfrac{1}{z} + \dfrac12 + \cdots$
:::answer $\ans{1}$. The point $0$ is a pole of order 2.
:::more **In a long row of houses only number −1 has a parcel for us.**

**Wrong turns**
- ½: constant term.
- 1 from 1/z² ✓: same number here, wrong place: test with e^(2z)/z²: residue 2.
- 0: "e^z has no poles".

**For e^(2z)/z²:** 2 ✓.

**e^z/z³:** ½; e^z/zⁿ: 1/(n − 1)! ✓.

**e^(1/z):** 1 + 1/z + 1/(2z²) and so on: residue 1: **essential** point ✓: only the series helps.

**sin z/z²:** 1; cos z/z²: 0 ✓ (even functions have residue 0 at 0: a gift).

**z²e^(1/z):** 1/6 ✓ often asked.

**Kinds of points:** no negative powers: removable; finitely many: pole; endlessly many: essential ✓.

**∮|z|=1** then 2πi.
:::remember **Write out the series and look.**
```

### Why only one number of the series counts

Write $f$ near $a$ as a series in powers of $(z - a)$, negative ones too. Integrate round $a$, one term at a time. In the last lesson you saw: every power gives 0, only $\dfrac{1}{z - a}$ gives $2\pi i$. So of the whole endless series one single number is left over: its coefficient $b_1$. This is what the word **residue** says: "what is left".

## Working out residues

```formula
- **Simple pole:** $\quad \text{Res}(f, a) = \displaystyle\lim_{z \to a} (z - a)f(z)$. In practice: cover up $(z - a)$ and put $z = a$.
- **Simple pole of $\dfrac{p(z)}{q(z)}$** with $q(a) = 0$, $q'(a) \ne 0$: $\quad \text{Res} = \dfrac{p(a)}{q'(a)}$.
- **Pole of order $m$:** $\quad \text{Res}(f, a) = \dfrac{1}{(m - 1)!}\displaystyle\lim_{z \to a} \frac{d^{m - 1}}{dz^{m - 1}}\Big[(z - a)^m f(z)\Big]$.
- **Residue theorem:** $\displaystyle\oint_C f(z)\,dz = 2\pi i \times$ (sum of the residues of $f$ at the singular points **inside** $C$), $C$ counter-clockwise.
```

### Why the recipes work

**Simple pole.** $f = \dfrac{b_1}{z - a} + c_0 + c_1(z - a) + \dots$ Multiply by $(z - a)$: $b_1 + c_0(z - a) + \dots$ Now put $z = a$: only $b_1$ is left. That is the cover-up.

**The rule $p/q'$.** Near $a$ the bottom is $q(z)\approx q'(a)(z - a)$, since $q(a) = 0$. So $\dfrac pq\approx\dfrac{p(a)}{q'(a)}\cdot\dfrac1{z - a}$.

**Double pole.** Multiply by $(z - a)^2$: $b_2 + b_1(z - a) + c_0(z - a)^2 + \dots$ Now $b_1$ stands in front of $(z - a)$. One derivative brings it to the front: $b_1 + 2c_0(z - a) + \dots$ Then put $z = a$. For a pole of order $m$ you need $m - 1$ derivatives, and they leave a factor $(m - 1)!$ that must be divided out.

**The residue theorem.** Shrink the loop to small circles, one round each pole inside. Each gives $2\pi i\times$ its residue. Add.

```example Worked example 2: simple poles by cover-up
Find the residues of $f(z) = \dfrac{2z + 1}{z(z - 1)}$.
:::given simple poles at $0$ and $1$
:::find cover up each factor
:::idea Cover the factor and put in the number.
:::step At $0$: $\dfrac{2(0) + 1}{0 - 1} = -1$. At $1$: $\dfrac{2(1) + 1}{1} = 3$.
:::answer $\ans{\text{Res at } 0 = -1, \quad \text{Res at } 1 = 3}$
:::more **Cover the hole with a finger and read what is left.**

**Wrong turns**
- At 0: +1: sign of (0 − 1).
- At 1: 3/(−1).
- Sum 4.

**Check from far away:** 2z/z² = 2/z: sum must be 2 = −1 + 3 ✓: control for any such pair.

**Partial fractions:** −1/z + 3/(z − 1) ✓: residues **are** the coefficients: the same work as in Laplace.

**Integrals:** |z| = ½: −2πi; |z| = 2: 4πi ✓.

**With (2z − 1) in the bottom:** ½ in front: 1/(2z − 1): residue ½ ✓ trap.

**Cancelling:** (z² − 1)/(z(z − 1)) = (z + 1)/z: no pole at 1.

**Time functions:** −1 + 3e^t ✓.

**Three poles:** same finger three times.
:::remember **Simple pole: cover-up.**
```

```example Worked example 3: the p/q' rule
Find the residue of $\dfrac{1}{z^2 + 4}$ at $z = 2i$.
:::given $p = 1$, $q = z^2 + 4$, $q' = 2z$
:::find $\dfrac{p(2i)}{q'(2i)}$
:::idea With a bottom that is hard to factor: top over slope of the bottom.
:::answer $\ans{\dfrac{1}{4i} = -\dfrac{i}{4}}$
:::more **Slope of the bottom instead of factoring it.**

**Wrong turns**
- 4i: turned over.
- +i/4: 1/i = −i ✓.
- q′(0).

**By factors:** 1/(2i + 2i) ✓.

**Where it shines:** 1/(z⁴ + 1): 1/(4z³) at e^(iπ/4) = −e^(iπ/4)/4 ✓; tan z at π/2: sin/(−sin) = −1; 1/sin z at nπ: (−1)ⁿ ✓; 1/(e^z − 1) at 0: 1 ✓.

**Only for simple poles** ✓: q′ ≠ 0: q = z²: fails.

**Real integral:** ∫dx/(x² + 4) = 2πi · 1/(4i) = π/2 ✓.

**At −2i:** +i/4: conjugate: sum 0.

**Same as Heaviside's formula** in Laplace: Σ p/q′ e^(at) ✓: ½ sin 2t.

**Quick for** z/(z² + 4): ½ each.
:::remember **p(a)/q′(a).**
```

```example Worked example 4: a double pole
Find the residue of $\dfrac{1}{z^2(z - 3)}$ at $z = 0$.
:::given pole of order $m = 2$ at $0$
:::find $\dfrac{1}{1!}\dfrac{d}{dz}\Big[z^2 f(z)\Big]$ at $z = 0$
:::idea A double pole needs one derivative.
:::step $z^2 f(z) = \dfrac{1}{z - 3}$, and $\dfrac{d}{dz}\dfrac{1}{z - 3} = -\dfrac{1}{(z - 3)^2}$.
At $z = 0$: $-\dfrac19$
:::answer $\ans{-\tfrac19}$
:::more **A door with two locks: open one, then turn once.**

**Wrong turns**
- −⅓: value instead of derivative ✓.
- +1/9: sign: d/dz (z − 3)^(−1) = −(z − 3)^(−2).
- Two derivatives.

**By series:** 1/(z − 3) = −⅓(1 + z/3 + z²/9 and so on): ÷ z²: 1/z has −1/9 ✓.

**By the sum rule:** residue at 3: 1/9; bottom degree 3: sum 0: so −1/9 ✓: the quickest: calculate the easy one, get the hard one free.

**Order m:** m − 1 derivatives, ÷ (m − 1)! ✓.

**Partial fractions:** −1/(3z²) − 1/(9z) + 1/(9(z − 3)) ✓.

**|z| = 1:** −2πi/9; |z| = 4: 0.

**In time:** −t/3 − 1/9 + e^(3t)/9.
:::remember **d/dz[(z − a)²f] at a.**
```

```example Worked example 5: the residue theorem
Find $\displaystyle\oint_{|z| = 2} \frac{z + 2}{z(z - 1)}\,dz$.
:::given simple poles at $0$ and $1$, both inside $|z| = 2$
:::find the two residues
:::idea Add the residues that are inside.
:::step At $0$: $\dfrac{2}{-1} = -2$. At $1$: $\dfrac{3}{1} = 3$. Sum $= 1$.
:::answer $\ans{2\pi i}$
:::more **A census: only the people inside the fence are counted.**

**Wrong turns**
- 2πi · 3.
- −2 + 3 = 1 → "1": 2πi forgotten ✓.
- Zero at −2 as a pole.

**From far away:** z/z² = 1/z: 1 ✓: whole answer in one look.

**Other fences:** |z| = ½: −4πi; |z − 1| = ½: 6πi ✓.

**General principle of argument:** ∮f′/f = 2πi(Z − P) ✓: for this f: Z = 1 (−2 is on |z| = 2: not allowed); |z| = 3: 1 − 2 = −1.

**With factor 1/(2πi):** 1.

**Poles on the path:** not allowed.

**Three steps for each problem:** list, in or out, residues ✓: write them under one another: no mistakes.

**2 marks, one minute.**
:::remember **∮ = 2πi Σ residues.**
```

```example Worked example 6: only one pole inside
Find $\displaystyle\oint_{|z| = 2} \frac{dz}{(z - 1)(z - 4)}$.
:::given poles at $1$ (inside) and $4$ (outside)
:::find the residue at $1$ only
:::idea Only count what lies within the circle.
:::step $\dfrac{1}{1 - 4} = -\dfrac13$.
:::answer $\ans{-\dfrac{2\pi i}{3}}$
:::more **Two houses, one fence:** the far one does not concern us.

**Wrong turns**
- 0: both: true for |z| = 5 ✓ (degree 2 against 0).
- +2πi/3: 1 − 4 = −3.
- ⅓ of both.

**As Cauchy formula:** f = 1/(z − 4), a = 1 ✓ the same.

**|z − 4| = 1:** +2πi/3.

**|z| = 2 twice round:** −4πi/3.

**Laurent series question from the same function:** in the ring 1 < |z| < 4: ⅓[1/(z − 4) − 1/(z − 1)]: first in powers of z, second in powers of 1/z ✓: coefficient of 1/z: −⅓: again the residue: beautiful agreement.

**Three regions, three series** ✓ like ROC in the z-transform: poles 1 and 4.

**z-transform view:** inverse at n = 1.
:::remember **Poles outside do not count.**
```

## A short cut for big circles

```formula
If $f = \dfrac{p(z)}{q(z)}$ with $\deg q \ge \deg p + 2$, then the residues at **all** the poles add up to 0. So a contour that encloses every pole gives $\displaystyle\oint_C f(z)\,dz = 0$.
```

```example Worked example 7: every pole inside
Find $\displaystyle\oint_{|z| = 5} \frac{z}{(z - 1)^2(z + 2)}\,dz$.
:::given poles at $1$ and $-2$, both inside; top degree 1, bottom degree 3
:::find by the short cut
:::idea With all poles inside and a much heavier bottom there is nothing left.
:::step $3 \ge 1 + 2$, so the residues add to 0.
Check: Res at $-2$ $= \dfrac{-2}{9}$; Res at $1$ $= \dfrac{d}{dz}\dfrac{z}{z + 2}\Big|_{z=1} = \dfrac{2}{(z + 2)^2}\Big|_{z=1} = \dfrac29$.
:::answer $\ans{0}$
:::more **Everybody is at home, and the accounts add to zero.**

**Wrong turns**
- Calculating both and making a slip in the derivative ✓.
- Rule used though a pole is outside.
- Degree difference 1: then not zero.

**Check:** −2/9 + 2/9 = 0 ✓.

**The rule complete:** all poles inside: degree bottom − top ≥ 2: 0; = 1: 2πi · ratio of the leading coefficients ✓.

**Why?** Blow up the circle: length 2πR, function ~ 1/R²: goes to 0 ✓.

**With z² on top:** 2πi: check: at −2: 4/9; at 1: d/dz z²/(z + 2) = (z² + 4z)/(z + 2)² = 5/9 ✓ sum 1.

**|z| = 1.5:** only the double one: 4πi/9 ✓.

**Use in reverse:** a hard residue = −(sum of the easy ones).

**Look for "|z| = 5", "|z| = 10":** big circles invite this rule ✓.
:::remember **Degree at least 2 more below → sum 0.**
```

```remember
- Find the poles, keep the ones **inside** the contour, add their residues, multiply by $2\pi i$.
- Simple pole: cover up. Double pole: cover up $(z - a)^2$, then differentiate once.
- If the top has a higher degree than the bottom (like $\dfrac{z^3 + 1}{z - 2}$), the residue at a simple pole is still just "cover up and put in"; the polynomial part has no residue.
- $\dfrac{\sin z}{z}$ at $0$ is removable: residue 0.
```

```watchout
- A pole on the far side of an off-centre circle is easy to count wrongly; work out each distance.
- At a double pole, cover-up alone is wrong; you must differentiate.
- Do not forget the $\dfrac{1}{(m - 1)!}$ for poles of order 3 or more.
- When a question asks for the **magnitude**, give $|\text{answer}|$: for example $|2\pi i \cdot w| = 2\pi|w|$.
```

## Exercise 5E

1. Find the residue of $\dfrac{\cos z}{z}$ at $0$.
2. Find the residue of $\dfrac{z + 3}{(z - 1)(z + 2)}$ at $z = 1$.
3. Find the residue of $\dfrac{1}{z^2 + 1}$ at $z = -i$.
4. Find the residue of $\dfrac{e^z}{(z - 1)^2}$ at $z = 1$.
5. What kind of singular point is $z = 0$ for $\dfrac{1 - \cos z}{z^2}$?
6. Find $\displaystyle\oint_{|z| = 3} \frac{dz}{z(z + 2)}$.
7. Find $\displaystyle\oint_{|z| = 1} \frac{z + 1}{z(z - 2)}\,dz$.
8. Find $\displaystyle\oint_{|z| = 2} \frac{dz}{z^3(z - 3)}$.
9. Find $\displaystyle\oint_{|z| = 10} \frac{3z + 7}{(z - 1)^2(z + 4)^3}\,dz$.
10. Find $\left|\displaystyle\oint_{|z - 1| = 1} \frac{z^2}{(z - 1)(z + 1)}\,dz\right|$.

**Answers:** 1. 1 2. $\tfrac43$ 3. $\tfrac{i}{2}$ 4. $e$ 5. removable 6. 0 7. $-\pi i$ 8. $-\tfrac{2\pi i}{27}$ 9. 0 10. $\pi$
