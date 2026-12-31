A random variable turns each outcome into a number: the number of heads, the life of a bulb, the noise voltage at an instant. Once we have numbers we can talk about the average (mean) and the spread (variance). These two ideas are behind most GATE probability questions, and in EE they appear as the mean square and the rms value of a random signal.

## Discrete and continuous random variables

```definition
- **Random variable $X$:** a rule that gives a number to each outcome.
- **Discrete:** takes separate values $x_1, x_2, \dots$ with probabilities $p_i = P(X = x_i)$ (the **pmf**). All $p_i \ge 0$ and $\sum p_i = 1$.
- **Continuous:** takes any value in an interval. It has a **probability density function (pdf)** $f(x) \ge 0$ with $\displaystyle\int_{-\infty}^{\infty} f(x)\,dx = 1$.
- **Cumulative distribution function (CDF):** $F(x) = P(X \le x)$. It rises from 0 to 1 and never goes down.
```

```formula
- Continuous: $P(a < X < b) = \displaystyle\int_a^b f(x)\,dx = F(b) - F(a)$. A single point has probability 0, so $<$ and $\le$ give the same answer.
- $f(x) = F'(x)$, $\quad F(x) = \displaystyle\int_{-\infty}^{x} f(t)\,dt$.
- To find an unknown constant in a pdf: set the total area equal to 1.
```

### Why a density, and not a probability?

What is the chance that a man is **exactly** 170.000000... cm tall? Zero. With endlessly many possible values, no single one can have a share. But "between 170 and 171 cm" has a good chance. So for continuous values we do not give a probability to a point but to a **piece**, and the density says how thickly the probability lies there. It is like the mass of a rod: a single point weighs nothing, but each centimetre does.

![The probability is the area under the density; the CDF is the area so far](fig:pr-pdf)

So: probability = density × width = **area**. And $F(x)$ is the area up to $x$. That is why $F' = f$, exactly as in the fundamental theorem of calculus.

## Mean, variance and rms

```formula
- **Mean (expected value):** $E[X] = \sum x_i p_i$ (discrete), $\quad E[X] = \displaystyle\int x f(x)\,dx$ (continuous). Also written $\mu$.
- **Expectation of a function:** $E[g(X)] = \sum g(x_i)p_i$ or $\displaystyle\int g(x) f(x)\,dx$. For example $E[X^2]$ is the **mean square**.
- **Variance:** $\operatorname{Var}(X) = E[(X - \mu)^2] = E[X^2] - (E[X])^2$. **Standard deviation** $\sigma = \sqrt{\operatorname{Var}(X)}$.
- **rms value** $= \sqrt{E[X^2]}$. If the mean is 0, then mean square $=$ variance and rms $=$ standard deviation.
- $E[aX + b] = aE[X] + b$, $\quad \operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$.
- $E[X + Y] = E[X] + E[Y]$ always. $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$ when $X$, $Y$ are independent.
```

### What mean and variance really are

**The mean is a balance point.** Put weights $p_i$ at the places $x_i$ on a light rod. The point where the rod balances is $\sum x_ip_i$. It is also the average of a very long row of tries.

![The mean is where the rod balances](fig:pr-balance)

**The variance says how far the values lie from it.** Why do we square? If you simply average the distances $X - \mu$, the plus and the minus cancel, and you always get 0. The square makes all of them positive, and it punishes the far ones more. At the end the root brings the unit back.

**The short formula.** $E[(X - \mu)^2] = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - 2\mu^2 + \mu^2 = E[X^2] - \mu^2$.

In electrical words: $E[X]$ is the DC part, $E[X^2]$ is the total power in 1 Ω, and the variance is the power of the **AC part**. "Total = DC + AC".

**Why $a^2$ in $\operatorname{Var}(aX + b)$?** Moving everything by $b$ does not change the spread. Stretching by $a$ makes every distance $a$ times as large, and the square $a^2$ times.

```example Worked example 1: mean and variance of a die
$X$ is the score on one fair die. Find $E[X]$ and $\operatorname{Var}(X)$.
:::given $p_i = \tfrac16$ for $x = 1, \dots, 6$
:::find $E[X]$, $\operatorname{Var}(X)$
:::idea The mean is the balance point; the variance tells how wide it is spread.
:::step Mean.
$E[X] = \dfrac{1 + 2 + \dots + 6}{6} = \dfrac{21}{6} = 3.5$
:::step Mean square.
$E[X^2] = \dfrac{1 + 4 + 9 + 16 + 25 + 36}{6} = \dfrac{91}{6}$
:::answer $\ans{\operatorname{Var}(X) = \dfrac{91}{6} - 3.5^2 = \dfrac{35}{12} \approx 2.92}$
:::more **A plank with six equal weights:** it balances at 3.5, where no weight stands.

**Wrong turns**
- 3: "the middle number".
- Var = 91/6 = 15.2: mean² not subtracted.
- σ and variance mixed: σ = 1.71.

**Formula for 1 to n:** mean (n + 1)/2, variance (n² − 1)/12: 35/12 ✓.

**Two dice:** mean 7, variance 35/6: add (independent).

**Changed scale:** 10X + 3: mean 38, variance 100 × 2.92; the +3 does nothing.

**E[X²] ≠ (E[X])²:** difference is just the variance: never negative: check.

**In ac language:** mean = dc, E[X²] = rms², variance = ac power ✓: 15.17 = 12.25 + 2.92.

**A game:** pay 3.5 for one throw: fair.
:::remember **Var = E[X²] − (E[X])².**
```

```example Worked example 2: a constant in a pdf
$f(x) = kx$ for $0 < x < 2$, and 0 otherwise. Find $k$, $E[X]$ and $P(X < 1)$.
:::given total area must be 1
:::find $k$, $E[X]$, $P(X < 1)$
:::idea The whole area is 1, and this gives k.
:::step Area.
$\displaystyle\int_0^2 kx\,dx = 2k = 1 \Rightarrow k = \tfrac12$
:::step Mean.
$E[X] = \displaystyle\int_0^2 x\cdot\tfrac{x}{2}\,dx = \dfrac{8}{6} = \dfrac43$
:::step Probability.
$P(X < 1) = \displaystyle\int_0^1 \tfrac{x}{2}\,dx = \tfrac14$
:::answer $\ans{k = \tfrac12, \; E[X] = \tfrac43, \; P(X < 1) = \tfrac14}$
:::more **A sand heap that grows to the right:** its centre lies right of the middle.

**Wrong turns**
- k = 1.
- E = 1: middle of 0 and 2.
- P(X < 1) = ½.
- f(2) = 1 read as probability: a density may even be above 1.

**Geometry:** triangle: area ½ · 2 · 2k = 1 ✓; centre at ⅔ of the base: 4/3 ✓; left half is a quarter of the area ✓: no integral needed.

**CDF:** x²/4: median √2 = 1.41; mean 1.33; mode 2.

**Variance:** E[X²] = 2; 2 − 16/9 = 2/9.

**Exactly X = 1:** 0: only intervals have probability: so < or ≤ is the same.

**Mechanical twin:** mass, centre of gravity, moment of inertia = 1, mean, variance.
:::remember **∫f = 1 first.**
```

```example Worked example 3: rms of a random signal
A noise voltage is uniform between $-2$ V and $+2$ V. Find its rms value.
:::given $f(v) = \tfrac14$ on $(-2, 2)$, mean 0
:::find $\sqrt{E[V^2]}$
:::idea With mean 0 the rms is the standard deviation.
:::step Mean square.
$E[V^2] = \displaystyle\int_{-2}^{2} v^2 \cdot \tfrac14\,dv = \tfrac14 \cdot \dfrac{16}{3} = \dfrac43$
:::answer $\ans{\text{rms} = \sqrt{4/3} = \dfrac{2}{\sqrt3} \approx 1.155 \text{ V}}$. In general, uniform on $(-a, a)$ has rms $\dfrac{a}{\sqrt3}$.
:::more **An uneasy needle that visits all values equally often.**

**Wrong turns**
- 0: mean.
- 1: mean of |V|.
- 4/√3; (b − a)²/12 = 16/12 = 4/3 ✓ the same.

**Known brothers:** sawtooth and triangle of peak a: rms a/√3: same value distribution ✓; sine a/√2; square a.

**Quantisation noise** of an A/D converter: uniform ±½ step: Δ/√12: gives "6 dB per bit": communication and digital chapters.

**With dc of 3 V:** rms = √(9 + 4/3) = 3.21.

**Power in 1 Ω:** 1.33 W.

**P(|V| > 1.155)** = 42%.

**Sum of two such noises** (independent): rms × √2; not double: as powers add.
:::remember **Uniform ±a: a/√3.**
```

```example Worked example 4: a mean that comes in pieces
A bus comes every 10 minutes. You arrive at a random time. Find your expected wait.
:::given arrival uniform over the 10 minutes, wait $= 10 - t$
:::find $E[\text{wait}]$
:::idea Sometimes just missed, sometimes just right: the middle.
:::step The wait is uniform between 0 and 10.
$E = \dfrac{0 + 10}{2}$
:::answer $\ans{5 \text{ minutes}}$. If part of a cycle gives no wait at all, split the cycle: $E = \sum P(\text{part}) \times (\text{average wait in that part})$.
:::more **Come when you like: on average you wait half a bus.**

**Wrong turns**
- 10.
- 0 or random.

**With uneven gaps:** buses at 0, 5, 20 (gaps 5 and 15): you hit the long gap with ¾: wait = ¼ · 2.5 + ¾ · 7.5 = 6.25: more than half of the mean gap (5): "the bus is always late" has a mathematical reason ✓.

**The GATE version (2006/2017 type):** red 2 min, green 1 min: wait = P(red) · half the red: (2/3) · 1 = 0.67 min.

**Chance to wait more than 7 min:** 0.3.

**If buses come completely at random** (exponential, mean 10): expected wait 10, not 5: no memory.

**E of a function:** wait = 10 − t: straight function: E passes through: 10 − 5 ✓.
:::remember **Half the interval.**
```

## A function of a random variable

```formula
- **Discrete:** list each value of $Y = g(X)$ and add the chances of all $x$ that give it. $Y$ is uniform only if every value of $Y$ gets the same chance.
- **Continuous, $g$ increasing:** $F_Y(y) = P(g(X) \le y) = F_X(g^{-1}(y))$, then $f_Y(y) = F_Y'(y)$.
- Short form: $f_Y(y) = f_X(x)\left|\dfrac{dx}{dy}\right|$ with $x = g^{-1}(y)$.
```

**Where the factor $\left|\frac{dx}{dy}\right|$ comes from.** The probability in a small piece does not change when you rename the values: $f_Y(y)\,dy = f_X(x)\,dx$. If the piece gets wider, the same probability lies thinner. It is like butter on a larger bread.

```example Worked example 5: the pdf of Y = √X
$X$ is uniform on $(0, 1)$ and $Y = \sqrt{X}$. Find the pdf of $Y$.
:::given $F_X(x) = x$ on $(0, 1)$
:::find $f_Y(y)$
:::idea Go through the CDF: when is √X below y?
:::step CDF of $Y$ for $0 < y < 1$.
$F_Y(y) = P(\sqrt X \le y) = P(X \le y^2) = y^2$
:::step Differentiate.
$f_Y(y) = 2y$
:::answer $\ans{f_Y(y) = 2y, \; 0 < y < 1}$. Check: $\int_0^1 2y\,dy = 1$.
:::more **A rubber band stretched unevenly:** where it is stretched much, the marks get thin.

**Wrong turns**
- √f = 1.
- f_Y = √y.
- E[Y] = √(½) = 0.707: the mean of a root is not the root of the mean: ∫2y² = ⅔.

**By the slope formula:** f_Y = f_X · |dx/dy| = 1 · 2y ✓.

**Sense:** X < 0.25 (a quarter of all) becomes Y < 0.5: so little sits below 0.5 ✓.

**Use:** computers make uniform numbers; with F⁻¹ each other distribution: −ln(1 − U)/λ: exponential.

**Y = X²:** f = 1/(2√y): infinite at 0, area 1.

**Same 2y as max of two uniforms** ✓ (max < y: y²): two different stories, one density.

**Not one-to-one** (Y = X² on −1 to 1): add both branches.
:::remember **CDF first, then differentiate.**
```

## Two random variables together

```formula
- **Joint pmf:** $p(x, y) = P(X = x, Y = y)$. **Marginal:** $P(X = x) = \sum_y p(x, y)$ (add along a row).
- **Conditional:** $P(Y = y \mid X = x) = \dfrac{p(x, y)}{P(X = x)}$, $\quad E[Y \mid X = x] = \sum_y y\,P(Y = y \mid X = x)$.
- **Independent:** $p(x, y) = P(X = x)P(Y = y)$ for every pair.
- **Covariance:** $\operatorname{Cov}(X, Y) = E[XY] - E[X]E[Y]$. **Correlation coefficient:** $\rho = \dfrac{\operatorname{Cov}(X, Y)}{\sigma_X\sigma_Y}$, with $-1 \le \rho \le 1$.
- **Best multiple:** $E[(X - \alpha Y)^2]$ is smallest when $\alpha = \dfrac{E[XY]}{E[Y^2]}$.
```

```example Worked example 6: a conditional mean from a table
$P(X = 0, Y = 0) = 0.1$, $P(X = 0, Y = 1) = 0.3$, $P(X = 1, Y = 0) = 0.2$, $P(X = 1, Y = 1) = 0.4$. Find $E[Y \mid X = 1]$.
:::given the row $X = 1$: $0.2$ and $0.4$
:::find $E[Y \mid X = 1]$
:::idea Take only the row X = 1 and make it 1 in total.
:::step Marginal.
$P(X = 1) = 0.2 + 0.4 = 0.6$
:::step Conditional chance of $Y = 1$.
$P(Y = 1 \mid X = 1) = \dfrac{0.4}{0.6} = \dfrac23$
:::answer $\ans{E[Y \mid X = 1] = 0 \cdot \tfrac13 + 1 \cdot \tfrac23 = \tfrac23}$
:::more **One row of the table becomes the whole world.**

**Wrong turns**
- 0.4.
- E[Y] = 0.7.
- Column instead of row.

**The other row:** 0.3/0.4 = ¾. Then E[Y] = 0.4 · ¾ + 0.6 · ⅔ = 0.7 ✓: law of total mean: a check.

**Independent?** P(X=1)P(Y=1) = 0.6 · 0.7 = 0.42 ≠ 0.4: slightly dependent; covariance 0.4 − 0.42 = −0.02.

**Correlation:** −0.02/√(0.24 · 0.21) = −0.09.

**For a pdf:** f(y | x) = f(x, y)/f_X(x): the same, sums become integrals: region limits careful.

**Prediction:** the best guess of Y when X is known is exactly E[Y | X]: base of regression and Kalman filter.
:::remember **Divide by the row's sum.**
```

**Where $\alpha = \frac{E[XY]}{E[Y^2]}$ comes from.** $E[(X - \alpha Y)^2] = E[X^2] - 2\alpha E[XY] + \alpha^2E[Y^2]$. This is an upward parabola in $\alpha$. Its lowest point is where the slope is 0: $-2E[XY] + 2\alpha E[Y^2] = 0$. (GATE 2026: $E[XY] = 0.9$ and $E[Y^2] = 9$ give $\alpha = 0.1$. The other numbers in the question are not needed.)

```example Worked example 7: minimising a mean square
$E[X^2] = 5$, $E[Y^2] = 4$, $E[XY] = 2$. Find $\alpha$ that makes $E[(X - \alpha Y)^2]$ smallest.
:::given $E[(X - \alpha Y)^2] = E[X^2] - 2\alpha E[XY] + \alpha^2 E[Y^2] = 5 - 4\alpha + 4\alpha^2$
:::find the minimising $\alpha$
:::idea A parabola in α; look for its lowest point.
:::step Set the derivative with respect to $\alpha$ to 0.
$-4 + 8\alpha = 0$
:::answer $\ans{\alpha = \tfrac12}$, which is $\dfrac{E[XY]}{E[Y^2]} = \dfrac24$.
:::more **The shadow of X on Y:** how much of Y is in X?

**Wrong turns**
- 1; 0.4 = 2/5.
- Minimum value forgotten if asked: 5 − 2 + 1 = 4.

**Geometry:** treat X and Y as arrows with "dot product" E[XY]: α = X·Y/Y·Y ✓ projection; the rest stands at right angles: E[(X − αY)Y] = 2 − 2 = 0 ✓.

**It is least squares** through the origin; with a constant: covariance/variance.

**Echo canceller, noise reduction, adaptive filter:** find α that takes the disturbance Y out of X.

**Minimum:** E[X²] − (E[XY])²/E[Y²] ✓ 5 − 1 = 4.

**Must be ≥ 0:** (E[XY])² ≤ E[X²]E[Y²]: Cauchy-Schwarz: 4 ≤ 20 ✓: a test for given data.
:::remember **α = E[XY]/E[Y²].**
```

```remember
- Find a missing constant from "total probability $= 1$" before anything else.
- $\operatorname{Var} = E[X^2] - (E[X])^2$ is the quickest way.
- Zero mean: mean square $=$ variance, rms $=$ standard deviation.
- Uniform on $(-a, a)$: variance $\tfrac{a^2}{3}$, rms $\tfrac{a}{\sqrt3}$.
```

```watchout
- $E[X^2] \ne (E[X])^2$ in general. Their difference is the variance.
- $\operatorname{Var}(aX) = a^2\operatorname{Var}(X)$, not $a\operatorname{Var}(X)$.
- For $Y = X^2$ do not just put $\sqrt y$ into $f_X$; go through the CDF (or multiply by $|dx/dy|$).
```

## Exercise 3C

1. $X$ takes values 0, 1, 2 with chances $0.2, 0.5, 0.3$. Find $E[X]$ and $\operatorname{Var}(X)$.
2. $f(x) = c x^2$ on $0 < x < 3$. Find $c$.
3. For the pdf in question 2, find $P(X > 2)$.
4. $X$ is uniform on $(0, 4)$. Find $E[X^2]$.
5. A zero-mean noise has variance 9 mV$^2$. Find its rms value.
6. $E[X] = 2$, $\operatorname{Var}(X) = 3$. Find $E[3X + 1]$ and $\operatorname{Var}(3X + 1)$.
7. $X$ is uniform on $(0, 1)$ and $Y = 2X + 1$. Find the pdf of $Y$.
8. $X$ is uniform on $\{-2, -1, 0, 1, 2\}$. Is $Y = X^2$ uniform? Give the pmf of $Y$.
9. In Worked example 6, find $E[Y \mid X = 0]$.
10. $E[XY] = 3$, $E[Y^2] = 12$. Find the $\alpha$ that minimises $E[(X - \alpha Y)^2]$.

**Answers:** 1. $1.1$, $0.49$ 2. $\tfrac19$ 3. $\tfrac{19}{27}$ 4. $\tfrac{16}{3}$ 5. 3 mV 6. 7, 27 7. $\tfrac12$ on $(1, 3)$ 8. No: $P(0) = 0.2$, $P(1) = 0.4$, $P(4) = 0.4$ 9. $0.75$ 10. $0.25$
