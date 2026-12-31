For continuous random variables, GATE EE keeps coming back to three shapes: the flat **uniform**, the falling **exponential** (and its two-sided form), and the bell-shaped **normal** (Gaussian). Most questions are "find the constant" or "find a probability", and both come down to finding an area.

## Three shapes, three stories

![Flat: no place is better. Falling: waiting. Bell: many small effects added](fig:pr-shapes)

- **Uniform:** nothing is known but the limits. A bus comes every 20 minutes and you arrive at any moment.
- **Exponential:** the waiting time for something that can come at any moment with the same chance. The time to the next call.
- **Normal:** the sum of many small independent effects. The length of a bolt, the noise in a resistor. This is why the bell is seen everywhere.

## Uniform distribution

```formula
- $X \sim U(a, b)$: $\; f(x) = \dfrac{1}{b - a}$ for $a < x < b$, and 0 outside.
- $P(c < X < d) = \dfrac{d - c}{b - a}$ (the length of the piece divided by the full length, for $a \le c < d \le b$).
- Mean $= \dfrac{a + b}{2}$, $\quad$ Variance $= \dfrac{(b - a)^2}{12}$, $\quad E[X^n] = \dfrac{1}{b - a}\displaystyle\int_a^b x^n dx$.
- **Two independent uniforms:** $P(\max(X, Y) < t) = P(X < t)\,P(Y < t)$ and $P(\min(X, Y) > t) = P(X > t)\,P(Y > t)$.
```

**Where $\frac{(b-a)^2}{12}$ comes from.** Move the interval so that it lies from $-\frac L2$ to $\frac L2$; the spread does not change. The mean is 0. Then the variance is $\frac1L\int_{-L/2}^{L/2}x^2dx = \frac1L\cdot\frac{2}{3}\left(\frac L2\right)^3 = \frac{L^2}{12}$. (This same 12 returns as the quantisation noise of an ADC.)

**Max and min.** The larger of two is below $t$ only if **both** are below $t$. The smaller one is above $t$ only if both are above $t$. "Both" means multiply.

```example Worked example 1: a uniform probability
$X$ is uniform on $(-2, 6)$. Find $P(X > 1)$ and $E[X]$.
:::given length of the interval $= 8$
:::find $P(X > 1)$, $E[X]$
:::idea The chance is only a length.
:::step The piece from 1 to 6 has length 5.
$P(X > 1) = \dfrac58$
:::answer $\ans{P(X > 1) = 0.625, \; E[X] = \dfrac{-2 + 6}{2} = 2}$
:::more **A dart thrown on a stick of 8 m.**

**Wrong turns**
- 6/8: starting at 0.
- 5/6.
- f = 1.

**|X| > 1:** (−2 to −1) + (1 to 6) = 6/8.

**Variance:** 64/12 = 5.33.

**X² > 9:** X > 3 only (−3 lies outside): ⅜ ✓ a favourite trap.

**Given X > 1, chance of X > 4:** ⅖.

**Roots of an equation:** "k uniform on (0, 5): 4x² + 4xk + k + 2 = 0 has real roots?": k² − k − 2 ≥ 0: k ≥ 2: 3/5: classical exam use.

**Mean = middle** ✓.

**Picture:** rectangle of height ⅛.
:::remember **Part ÷ whole.**
```

```example Worked example 2: the larger of two uniforms
$X$ and $Y$ are independent and uniform on $(0, 2)$. Find $P(\max(X, Y) < 1.5)$.
:::given $P(X < 1.5) = \dfrac{1.5}{2} = 0.75$, the same for $Y$
:::find $P(\max < 1.5)$
:::idea The larger is below only when both are.
:::step The larger is below 1.5 only if both are.
$0.75 \times 0.75$
:::answer $\ans{P = 0.5625 = \tfrac{9}{16}}$
:::more **The slower of two walkers arrives in time only if both do.**

**Wrong turns**
- 0.75.
- 0.9375: at least one below: that is the **minimum**.
- 1.5/4.

**Picture:** square 2 × 2, inner square 1.5 × 1.5 ✓ area 2.25/4.

**Pdf of the maximum:** m/2 on (0, 2); mean 4/3; minimum mean 2/3 ✓ thirds of the way: for n: n/(n + 1).

**Minimum > 1.5:** 0.25² = 1/16.

**Life of systems:** parallel: maximum (all must fail); series: minimum ✓ reliability.

**Three:** 0.75³.

**Exponential lives:** minimum is again exponential with summed rates: two with mean 4: 2.

**In GATE:** P(max > ½) = 1 − (¼)² = 15/16.
:::remember **Multiply.**
```

```example Worked example: will they meet? (GATE 2012)
Two friends each come at a random moment between 1 and 2 o'clock. Each waits 15 minutes and then goes. What is the chance that they meet?
:::given two independent uniform times in 60 minutes, waiting time $\given{15}$ minutes
:::find $P(\text{meet})$
:::idea Two random times are one random **point** in a square of $60\times60$. They meet if the point lies near the diagonal. So the chance is an area.
:::step They miss each other if the times differ by more than 15. These are two corner triangles with the sides 45.
$2\times\tfrac12\times45^2 = 2025$
:::step Share of the square.
$2025/3600 = \tfrac{9}{16}$
:::step The rest is "meet".
$1 - \tfrac{9}{16}$
:::answer $\ans{\tfrac{7}{16}}$
:::more **A point rains into a square;** the friends meet in a band around the diagonal.

**Wrong turns**
- 15/60 = ¼; 30/60 = ½.
- 9/16: they miss.
- One triangle only.

**General:** 1 − (1 − w/T)² ✓: w/T = ¼: 7/16. For a half chance: w = 0.293T = 17.6 min.

**Different patience** (10 and 20 min): two different triangles: 1 − ½(50² + 40²)/3600 = 0.43.

**Other area questions:** sum of two uniforms < 1; stick broken in two places → triangle possible: ¼.

**Rule:** two independent uniforms → draw the square, shade, divide.

**Engineering:** two loads that start at random within the hour and run 15 min: chance of overlap: this number: diversity.

**7/16** = 0.4375.
:::remember **Two uniform numbers = one point in a square. Draw it.**
```

![They meet if the point falls into the band](fig:pr-meet)

```example Worked example 3: a pdf built from pieces
$f(x) = 0.3$ for $0 < x < 2$ and $0.1$ for $2 < x < 6$ (0 elsewhere). Check it is a pdf and find $P(1 < X < 4)$.
:::given two flat pieces
:::find total area, then $P(1 < X < 4)$
:::idea Areas of boxes.
:::step Total area.
$0.3 \times 2 + 0.1 \times 4 = 0.6 + 0.4 = 1$ (so it is a pdf)
:::step Area from 1 to 4.
$0.3 \times 1 + 0.1 \times 2 = 0.3 + 0.2$
:::answer $\ans{P(1 < X < 4) = 0.5}$
:::more **Two boxes of bricks, one high, one long:** the areas count, not the heights.

**Wrong turns**
- 0.3 + 0.1.
- (4 − 1)/6 = ½: right by chance!: as if uniform.
- Heights averaged.

**Mean:** 0.6 · 1 + 0.4 · 4 = 2.2 ✓ box shares × box centres.

**E[X²]:** 0.3 · 8/3 + 0.1 · (216 − 8)/3 = 7.73: variance 2.89.

**Median:** 0.5/0.3 = 1.67.

**CDF:** 0.3x to 2, then 0.6 + 0.1(x − 2).

**P(X > 4 | X > 2):** 0.2/0.4 = ½.

**Unknown height** "k for 2 < x < 6": from total 1 ✓ the exam's first step.

**Histogram of measured data** is such a pdf: height = share ÷ width of the class ✓.
:::remember **Total must be 1.**
```

## Exponential distribution

```formula
- $f(x) = \lambda e^{-\lambda x}$ for $x > 0$ (0 for $x < 0$), $\lambda > 0$.
- $P(X > t) = e^{-\lambda t}$, $\quad P(X \le t) = 1 - e^{-\lambda t}$.
- Mean $= \dfrac1\lambda$, $\quad$ Variance $= \dfrac{1}{\lambda^2}$.
- **No memory:** $P(X > s + t \mid X > s) = P(X > t)$.
- **Useful integral:** $\displaystyle\int_0^\infty e^{-cx}dx = \dfrac1c$, $\quad \displaystyle\int_0^\infty x^n e^{-cx}dx = \dfrac{n!}{c^{n + 1}}$.
- **Two-sided (Laplace) form:** $f(x) = a e^{-c|x|}$ has total area $\dfrac{2a}{c}$, so $a = \dfrac{c}{2}$.
```

### Why the exponential looks like this

If something breaks at the same small rate $\lambda$ at every moment, then of all pieces that still live, the share $\lambda\,dt$ breaks in the next $dt$. So the number $N$ of living pieces obeys $\frac{dN}{dt} = -\lambda N$. That is a capacitor that empties: $N = N_0e^{-\lambda t}$. So the chance to be still alive after $t$ is $e^{-\lambda t}$. The density is minus its slope: $\lambda e^{-\lambda t}$. And the mean $\frac1\lambda$ is just the time constant.

**No memory.** A lamp of this kind that has lived 1000 hours is as good as new. That sounds odd, but it follows from "the same rate at every moment". (Real lamps do wear out. So this fits electronic parts better than bearings.)

```example Worked example 4: life of a component
The life (in years) of a fan motor is exponential with mean 4 years. Find the chance that it lasts more than 2 years.
:::given $\lambda = \dfrac14$
:::find $P(X > 2)$
:::idea Wear without memory.
:::answer $\ans{P(X > 2) = e^{-2/4} = e^{-0.5} \approx 0.607}$
:::more **A lamp that never ages:** after two years it is as good as new.

**Wrong turns**
- 1 − 0.607 = 0.393: fails within 2 years.
- e^(−8).
- 0.5: "half of the mean life".

**Chance to reach the mean life:** e^(−1) = 37%, not 50 ✓; median 4 ln 2 = 2.8 years.

**No memory:** given it has run 5 years, 2 more: again 0.607.

**Two motors both > 2:** e^(−1); at least one: 0.845.

**Warranty:** which time for 5% failures? 4 · 0.051 = 0.2 year.

**Same curve as RC discharge** ✓ with τ = mean.

**True machines age:** bath-tub curve: early failures, constant middle (exponential), wear-out: only the flat part fits.

**Rate:** 0.25 per year.
:::remember **P(X > t) = e^(−t/mean).**
```

```example Worked example 5: a two-sided density
$f(x) = a e^{-3|x|}$ for all $x$. Find $a$ and $P(X > 1)$.
:::given area of each side $= \dfrac{a}{3}$
:::find $a$, $P(X > 1)$
:::idea Two equal halves; find the area of one.
:::step Total area $= \dfrac{2a}{3} = 1$.
$a = \dfrac32$
:::step Right tail.
$\displaystyle\int_1^\infty \tfrac32 e^{-3x}dx = \tfrac12 e^{-3}$
:::answer $\ans{a = 1.5, \; P(X > 1) = \tfrac12 e^{-3} \approx 0.025}$
:::more **A tent with two equal curved sides.**

**Wrong turns**
- a = 3: one side only.
- e^(−3): without ½.
- a = 3/2 · |x|.

**Name:** Laplace density.

**P(|X| < 1)** = 1 − e^(−3) = 0.95.

**Variance:** 2/9; σ = 0.47.

**Even function:** mean 0; use symmetry: ∫ = 2∫₀ ✓ as in the calculus lesson.

**The GATE form:** a e^(−3|x|) or "K₁e^(−2|x|) + K₂e^(−3|x|) = 1: relation?": K₁ + ⅔K₂ = 1 ✓ (2K/2, 2K/3): each term's area alone.

**Its Fourier transform:** 9/(9 + ω²): signals chapter ✓ same integral.

**Speech signals** follow roughly this density: more small values than the bell.
:::remember **a = 3/2; each side has ½.**
```

## Normal (Gaussian) distribution

```formula
- $X \sim N(\mu, \sigma^2)$: $\; f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-(x - \mu)^2/(2\sigma^2)}$. Bell shaped, symmetric about $\mu$.
- Mean $= $ median $=$ mode $= \mu$. Variance $= \sigma^2$.
- **Standardise:** $Z = \dfrac{X - \mu}{\sigma}$ is $N(0, 1)$. $P(X < x) = P\left(Z < \dfrac{x - \mu}{\sigma}\right)$.
- **68 - 95 - 99.7 rule:** within $1\sigma$, $2\sigma$, $3\sigma$ of the mean lie about 68%, 95%, 99.7% of the values.
- $P(X < \mu) = P(X > \mu) = 0.5$.
- Sum of independent normals is normal: means add, variances add.
```

### Why we standardise

There are endlessly many bells, wide and narrow, left and right. Nobody can make a table for each. But they all have **the same shape**. So measure every value in its own unit: "how many sigmas is it from the mean?" That number is $Z = \frac{X - \mu}{\sigma}$. Then one table is enough for all.

```example Worked example 6: using the 68 - 95 rule
Resistor values are normal with mean 100 $\Omega$ and standard deviation 2 $\Omega$. About what fraction lies between 96 and 104 $\Omega$?
:::given $\mu = 100$, $\sigma = 2$
:::find $P(96 < X < 104)$
:::idea How many standard deviations away?
:::step 96 and 104 are $2\sigma$ below and above the mean.
$z = \pm 2$
:::answer $\ans{\text{about } 95\%}$
:::more **Three rulers for all bells:** one, two, three sigma.

**Wrong turns**
- 68%.
- 98 to 102.
- 4σ: "from 96 to 104 are 8 = 4σ wide": ±2σ ✓.

**From it:** above 104: 2.5%; between 98 and 104: 34 + 47.5 = 81.5%; above 98: 84%.

**1% resistors** (±1 Ω): only 38%: with σ = 2.

**In series 4 pieces:** mean 400, σ = 4 (not 8): ±2%: relative 1%: better than one: averaging helps.

**Exactly:** 95.45%; 95% is at 1.96σ.

**Why is it so common?** Many small independent causes add up: central limit theorem.

**z-value:** (x − μ)/σ: turns every question into one table.

**Six sigma:** 3.4 in a million: a quality slogan.
:::remember **1σ: 68 %, 2σ: 95 %, 3σ: 99.7 %.**
```

```remember
- Uniform: probability $=$ length ratio. Exponential: $P(X > t) = e^{-\lambda t}$. Normal: standardise.
- Find a missing constant by making the total area 1, using symmetry where you can.
- For "max of two independent" multiply the "below" chances; for "min" multiply the "above" chances.
```

```watchout
- For $|x|$ in a pdf, split at 0: the area on each side is the same.
- The uniform pdf height is $\tfrac{1}{b - a}$, not 1 (unless the interval has length 1).
- $\lambda$ is a rate; the mean is $\tfrac1\lambda$, not $\lambda$.
```

## Exercise 3E

1. $X$ is uniform on $(0, 5)$. Find $P(1 < X < 3)$ and $\operatorname{Var}(X)$.
2. $X$ is uniform on $(0, 1)$. Find $E[X^4]$.
3. $X$ and $Y$ are independent and uniform on $(0, 1)$. Find $P(\max(X, Y) < 0.6)$.
4. In question 3, find $P(\min(X, Y) > 0.6)$.
5. $f(x) = e^{-x}$ for $x > 0$. Find $P(X > 2)$ and $P(1 < X < 2)$ (3 decimals).
6. The time between calls is exponential with mean 5 minutes. Find $P(\text{wait} < 5 \text{ minutes})$ (3 decimals).
7. $f(x) = a e^{-|x|}$. Find $a$ and $P(X \le 0)$.
8. $f(x) = k$ for $-1 < x < 1$ and $\tfrac{k}{2}$ for $1 < |x| < 3$ (0 elsewhere). Find $k$.
9. $X \sim N(50, 25)$. About what fraction of values is above 60?
10. $X \sim N(\mu, \sigma^2)$. Find $P(X > \mu)$.

**Answers:** 1. $0.4$, $\tfrac{25}{12}$ 2. $\tfrac15$ 3. $0.36$ 4. $0.16$ 5. $0.135$, $0.233$ 6. $0.632$ 7. $\tfrac12$, $\tfrac12$ 8. $\tfrac14$ 9. about $2.5\%$ 10. $0.5$
