A **series** adds up infinitely many terms. Some sums have a finite value (they **converge**). A **Taylor series** writes a function as an endless polynomial, which lets us read off one coefficient without heavy work. GATE asks for a sum like $\sum n\alpha^n$ or for one coefficient of a Taylor series.

## Sums worth knowing

```formula
- Geometric series ($|r| < 1$): $\displaystyle\sum_{n=0}^{\infty} r^n = 1 + r + r^2 + \dots = \frac{1}{1 - r}$, and $a + ar + ar^2 + \dots = \dfrac{a}{1 - r}$.
- Differentiate it and multiply by $r$: $\displaystyle\sum_{n=0}^{\infty} n r^n = \frac{r}{(1 - r)^2}$ for $|r| < 1$.
- $1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$, $\;1^2 + 2^2 + \dots + n^2 = \dfrac{n(n + 1)(2n + 1)}{6}$.
- **p-series:** $\sum \dfrac{1}{n^p}$ converges for $p > 1$ and diverges for $p \le 1$ ($\sum\frac1n$ diverges).
- **Ratio test:** if $\left|\dfrac{a_{n+1}}{a_n}\right| \to L$, the series converges for $L < 1$ and diverges for $L > 1$.
```

### Where these sums come from

**Geometric series.** Call the sum $S = 1 + r + r^2 + \dots$ Multiply by $r$: $rS = r + r^2 + \dots$ That is the same list without the first 1. So $S - rS = 1$ and $S = \frac{1}{1 - r}$. A picture for $r = \frac12$: eat half a cake, then half of the rest, and so on. All pieces together make one cake: $\frac12 + \frac14 + \frac18 + \dots = 1$.

![Half, a quarter, an eighth and so on fill exactly one square](fig:cal-geo)

**Why $|r| < 1$?** Otherwise the pieces do not shrink, and the sum never settles.

**$\sum nr^n$.** Differentiate $1 + r + r^2 + r^3 + \dots = \frac{1}{1 - r}$ on both sides: $1 + 2r + 3r^2 + \dots = \frac{1}{(1 - r)^2}$. Multiply by $r$.

**Why does $\sum\frac1n$ diverge although its terms go to 0?** Put it in groups: $\frac13 + \frac14 > \frac12$, then $\frac15 + \dots + \frac18 > \frac12$, and the next eight again more than $\frac12$. There is no end to these halves.

**Ratio test.** If each term is about $L$ times the one before, the series behaves like a geometric series with $r = L$.

```example Worked example 1: a geometric series
Find $1 + \tfrac13 + \tfrac19 + \tfrac1{27} + \dots$
:::given first term $a = 1$, ratio $r = \tfrac13$
:::find the sum
:::idea Each step is a third of the one before, so there is an end.
:::step $|r| < 1$, so it converges.
$\dfrac{1}{1 - \frac13}$
:::answer $\ans{\tfrac32}$
:::more **Walk two thirds of the remaining way each time:** you never pass the goal.

**Wrong turns**
- 3/2 from memory for r = ½: this gives 2.
- $\dfrac{r}{1 - r}$ = ½: begins with ⅓.
- r = 3: diverges: the formula gives −½: nonsense: check |r| < 1.

**How quickly?** 1; 1.333; 1.444; 1.481; 1.494: the gap falls to a third each time.

**Finite sum:** $\dfrac{1 - r^n}{1 - r}$: six terms: 1.4979.

**With changing signs** (r = −⅓): ¾.

**In our subject:** z-transform of aⁿ: $\dfrac{1}{1 - az^{-1}}$: just this formula; travelling waves on a line (200 − 100 + 50): 133 ✓; feedback: 1/(1 − GH) as endless rounds through the loop.

**Repeating decimals:** 0.777 repeating = 0.7/(1 − 0.1) = 7/9.

**x as ratio:** 1/(1 + x²) = 1 − x² + x⁴: gives the series of tan⁻¹x by integration.
:::remember **a/(1 − r), |r| < 1.**
```

```example Worked example 2: the sum of n r^n
Find $\displaystyle\sum_{n=0}^{\infty} \frac{n}{2^n}$.
:::given $\given{r = \tfrac12}$
:::find the sum
:::idea The slope of the geometric series gives the n in front.
:::step Use $\dfrac{r}{(1 - r)^2}$.
$\dfrac{1/2}{(1/2)^2}$
:::answer $\ans{2}$
:::more **Tossing a coin until heads comes:** on average two tosses: this very sum.

**Wrong turns**
- $\dfrac{1}{(1 - r)^2} = 4$: this is Σ(n + 1)rⁿ or Σnr^(n−1).
- $\dfrac{r}{1 - r}$ = 1.

**Derivation in two lines:** Σrⁿ = 1/(1 − r); differentiate: Σnr^(n−1) = 1/(1 − r)²; times r ✓.

**By a trick:** S = ½ + 2/4 + 3/8 + 4/16; S/2 = ¼ + 2/8 + 3/16; subtract: S/2 = ½ + ¼ + ⅛ and so on = 1: S = 2 ✓.

**Terms:** 0.5; 1; 1.375; 1.625; 1.78 → 2.

**For a die until six:** Σn(1/6)(5/6)^(n−1) = 6: mean of the geometric distribution = 1/p: probability chapter.

**z-transform:** n·aⁿ ↔ $\dfrac{az^{-1}}{(1 - az^{-1})^2}$: the same formula.

**Σn²rⁿ** = r(1 + r)/(1 − r)³: at ½: 6: rarely, but asked.
:::remember **Σn rⁿ = r/(1 − r)².**
```

```example Worked example 3: the ratio test
Does $\displaystyle\sum_{n=1}^{\infty} \frac{n^2}{3^n}$ converge?
:::given $\given{a_n = \dfrac{n^2}{3^n}}$
:::find $\find{L}$
:::idea Ask how much smaller the next term is.
:::step Ratio.
$\dfrac{a_{n+1}}{a_n} = \dfrac{(n + 1)^2}{n^2} \cdot \dfrac13$
:::step As $n \to \infty$, $\dfrac{(n + 1)^2}{n^2} \to 1$.
$L = \tfrac13 < 1$
:::answer $\ans{\text{converges}}$
:::more **A snail against a rocket:** n² grows, but 3ⁿ runs away from it.

**Wrong turns**
- "n² → ∞, so diverges".
- L = 3: upside down.
- L = 1 judged as "converges": at 1 the test says nothing: Σ1/n and Σ1/n² both have L = 1.

**Order of growth:** ln n < nᵏ < aⁿ < n! < nⁿ: with this line most questions are answered without a test.

**Value:** from the last formula with r = ⅓: (⅓)(4/3)/(8/27) = 1.5.

**Which test when?** factorials and powers: ratio; a whole bracket to the power n: root test; fractions of polynomials: compare with 1/nᵖ (p > 1 converges); alternating: Leibniz.

**First necessary check:** do the terms go to 0? If not: diverges at once.

**Radius of convergence:** Σn²xⁿ/3ⁿ: |x| < 3: ratio test with x left in: the usual exam use.
:::remember **Ratio < 1 → has a sum. The power beats n².**
```

## Taylor and Maclaurin series

```formula
- **Taylor series about $x = a$:** $f(x) = f(a) + f'(a)(x - a) + \dfrac{f''(a)}{2!}(x - a)^2 + \dfrac{f'''(a)}{3!}(x - a)^3 + \dots$
- **Maclaurin series** is the Taylor series about $a = 0$. The coefficient of $x^n$ is $\dfrac{f^{(n)}(0)}{n!}$.
- $e^x = 1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \dots$ $\qquad \sin x = x - \dfrac{x^3}{3!} + \dfrac{x^5}{5!} - \dots$ $\qquad \cos x = 1 - \dfrac{x^2}{2!} + \dfrac{x^4}{4!} - \dots$
- $\ln(1 + x) = x - \dfrac{x^2}{2} + \dfrac{x^3}{3} - \dots$ $(|x| < 1)$ $\qquad \dfrac{1}{1 - x} = 1 + x + x^2 + \dots$ $(|x| < 1)$
- $(1 + x)^n = 1 + nx + \dfrac{n(n - 1)}{2!}x^2 + \dots$
- **Even** functions ($\cos x$, $e^{x^2}$) have only even powers; **odd** functions ($\sin x$, $\tan x$) only odd powers.
- Replace $x$ by $2x$, $-x$, $x^2$ inside a known series to get a new one.
```

### Where Taylor's formula comes from

A computer can only add and multiply. How does it find $\sin0.3$? We look for a polynomial that **copies** the function near one point. Say $f(x) = c_0 + c_1x + c_2x^2 + c_3x^3 + \dots$ Which numbers $c$?

- Put $x = 0$: all terms but the first vanish, so $c_0 = f(0)$.
- Differentiate once and put $x = 0$: $c_1 = f'(0)$.
- Differentiate twice: $2c_2 = f''(0)$. Three times: $3\cdot2\,c_3 = f^{(3)}(0)$.

So $c_n = \frac{f^{(n)}(0)}{n!}$. The factorial is just what $n$ differentiations bring down from $x^n$. **In words: the polynomial has the same height, the same slope, the same bending and so on as the function.** Each new term keeps the copy good a little further.

![Each new term copies sin x a little further](fig:cal-taylor)

This is also why $\sin x \approx x$ for small angles: it is the first term, and the next one, $\frac{x^3}{6}$, is tiny.

```example Worked example 4: one coefficient
Find the coefficient of $x^3$ in the Maclaurin series of $e^{2x}$.
:::given $\given{e^u = \sum \dfrac{u^n}{n!}}$ with $u = 2x$
:::find the $x^3$ coefficient
:::idea Put 2x into the known series and take only the one term.
:::step The $n = 3$ term.
$\dfrac{(2x)^3}{3!} = \dfrac{8x^3}{6}$
:::answer $\ans{\tfrac43}$
:::more **Pick one plate from the shelf;** you need not take down the whole shelf.

**Wrong turns**
- 1/3! = 1/6: 2³ forgotten.
- 2/6: the 2 not cubed.
- 8: factorial forgotten.

**By derivatives:** f‴(0)/3! = 8/6 ✓: f‴ = 8e^(2x).

**Products:** coefficient of x³ in x·e^(2x): coefficient of x² in e^(2x) = 2; in e^(2x) sin x: multiply short series: x(1 + 2x + 2x²) − x³/6: 2 − 1/6 = 11/6.

**Turned round:** "f‴(0) of e^(2x) sin x": 3! × 11/6 = 11: derivatives through series: quick.

**Approximation:** e^(0.2) with x = 0.1: 1 + 0.2 + 0.02 + 0.00133 = 1.22133; true 1.221403 ✓.

**In control:** e^(−sT) ≈ 1 − sT + s²T²/2: dead time; and e^(At) with a matrix: I + At + A²t²/2: the same series with matrices.
:::remember **xⁿ of e^(ax): aⁿ/n!.**
```

```example Worked example 5: substituting x²
Find the first three non-zero terms of $e^{x^2}$, and the coefficient of $x^5$.
:::given replace $x$ by $x^2$ in $e^x$
:::find the series
:::idea The same with x² put in.
:::step Substitute.
$1 + x^2 + \dfrac{x^4}{2!} + \dfrac{x^6}{3!} + \dots$
:::step Only even powers appear.
coefficient of $x^5$ is 0
:::answer $\ans{1 + x^2 + \tfrac{x^4}{2}; \; x^5 \text{ coefficient } = 0}$
:::more **The same dress in another cloth:** wherever x stood, now x² stands.

**Wrong turns**
- (eˣ)² = e^(2x): not e^(x²).
- x⁴/4 instead of x⁴/2.
- Differentiating five times: endless.

**What does it give us?** ∫₀¹e^(x²)dx has no formula: by series: 1 + ⅓ + 1/10 + 1/42 + 1/216 = 1.4618 (true 1.4627) ✓: five terms are enough.

**Tenth derivative at 0:** coefficient of x¹⁰ is 1/5!: × 10! = 30240: impossible by hand otherwise: a GATE classic.

**Even and odd:** f(−x) = f(x): only even powers; its derivatives of odd order are 0 at 0 ✓.

**With −x²:** the bell curve: 1 − x² + x⁴/2.

**sin(x²)/x²** → 1 at x = 0: limits by series as in lesson 1.

**Rule:** only substitute if the inner part is 0 at x = 0: e^(cos x) needs e·e^(cos x − 1).
:::remember **Only even powers.**
```

```example Worked example 6: Taylor series about a point other than 0
Find the Taylor series of $\ln x$ about $x = 1$ up to $(x - 1)^3$.
:::given $\given{f(1) = 0, \; f' = \tfrac1x, \; f'' = -\tfrac1{x^2}, \; f''' = \tfrac{2}{x^3}}$
:::find the first terms
:::idea Seen from x = 1: height, slope, bend.
:::step At $x = 1$: $f' = 1$, $f'' = -1$, $f''' = 2$.
$0 + 1(x - 1) - \dfrac{1}{2!}(x - 1)^2 + \dfrac{2}{3!}(x - 1)^3$
:::answer $\ans{(x - 1) - \tfrac12(x - 1)^2 + \tfrac13(x - 1)^3 - \dots}$
:::more **A road map with its centre in another town:** near x = 1 it is exact, far away it is useless.

**Wrong turns**
- Around 0: ln 0 does not exist.
- Powers of x instead of (x − 1).
- 2/3! = 1/3 ✓ not 2/3.

**With t = x − 1:** ln(1 + t) = t − t²/2 + t³/3: the known series: no derivatives needed: substitute first.

**Test:** x = 1.1: 0.1 − 0.005 + 0.000333 = 0.095333; true 0.095310 ✓.

**Up to where?** 0 < x ≤ 2: distance to the trouble at 0 is 1: in general: radius = distance to the nearest singular point: complex analysis explains it.

**At x = 2:** ln 2 = 1 − ½ + ⅓ − ¼: true, but terribly slow.

**Linear part alone:** ln x ≈ x − 1: linearisation: an engineer's daily bread: small-signal model of a diode or a transistor: first two terms of a Taylor series about the working point.
:::remember **f⁽ⁿ⁾(a)/n! · (x − a)ⁿ.**
```

```remember
- $\sum r^n = \dfrac{1}{1 - r}$, $\;\sum nr^n = \dfrac{r}{(1 - r)^2}$, both for $|r| < 1$.
- Coefficient of $x^n$ in Maclaurin: $\dfrac{f^{(n)}(0)}{n!}$.
- Even function: odd-power coefficients are 0.
```

```watchout
- A geometric series converges only for $|r| < 1$.
- Terms going to 0 do not prove convergence: $\sum\frac1n$ diverges.
```

## Exercise 2G

1. Find $2 + 1 + \tfrac12 + \tfrac14 + \dots$
2. Find $\displaystyle\sum_{n=0}^{\infty} \frac{n}{3^n}$.
3. Does $\displaystyle\sum \frac{1}{n^{1.5}}$ converge?
4. Find the coefficient of $x^4$ in $\cos x$.
5. Find the coefficient of $x^3$ in $\sin 2x$.
6. Find the coefficient of $x^6$ in $e^{x^2}$.
7. Find the first three terms of $\dfrac{1}{1 + x}$.
8. Find $\alpha$ in $(0, 1)$ with $\displaystyle\sum_{n=0}^{\infty} \alpha^n = 4$.

**Answers:** 1. 4 2. $\tfrac34$ 3. Yes ($p = 1.5 > 1$) 4. $\tfrac1{24}$ 5. $-\tfrac43$ 6. $\tfrac16$ 7. $1 - x + x^2$ 8. $\tfrac34$
