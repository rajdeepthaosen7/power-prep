Statistics works the other way round from probability: we have data and want to describe it or guess the true values behind it. The GATE EE syllabus lists mean, median, mode, standard deviation, and correlation and regression. Questions are few but quick, so these are easy marks.

## Mean, median and mode of data

```formula
- **Mean:** $\bar x = \dfrac{x_1 + x_2 + \dots + x_n}{n}$. With frequencies $f_i$: $\bar x = \dfrac{\sum f_i x_i}{\sum f_i}$.
- **Median:** the middle value after sorting. $n$ odd: the $\tfrac{n + 1}{2}$-th value. $n$ even: the average of the two middle values.
- **Mode:** the value that occurs most often.
- For a moderately skewed set: Mode $\approx 3\,\text{Median} - 2\,\text{Mean}$.
```

```example Worked example 1: mean, median and mode
Find the mean, median and mode of 4, 7, 2, 7, 9, 3.
:::given sorted data: 2, 3, 4, 7, 7, 9 ($n = 6$)
:::find mean, median, mode
:::idea Put them in a row first.
:::step Mean.
$\dfrac{32}{6} \approx 5.33$
:::step Median: average of the 3rd and 4th values.
$\dfrac{4 + 7}{2} = 5.5$
:::answer $\ans{\text{mean} \approx 5.33, \; \text{median} = 5.5, \; \text{mode} = 7}$
:::more **Six pupils in a row by height:** the middle, the average, the most common.

**Wrong turns**
- Median 4.5 or (2 + 7)/2: not sorted.
- Mode 2: its count.

**One rich man enters** (9 → 90): mean 18.8, median still 5.5: median is robust ✓: incomes are given as median.

**Relation for skew data:** mode ≈ 3 median − 2 mean: 5.83 here: rough.

**Sum of deviations** from the mean: 0 ✓.

**Which one minimises what?** Mean: sum of squares; median: sum of |deviations|: calculus lesson ✓.

**A value added equal to the mean** does not change the mean, but reduces σ.

**GATE:** "mean of 5 numbers 10, one removed, mean 9: which?" 50 − 36 = 14.
:::remember **Median: middle one; even number → mean of the middle two.**
```

## Spread: variance and standard deviation

```formula
- **Variance of data:** $\sigma^2 = \dfrac{1}{n}\sum (x_i - \bar x)^2 = \dfrac{1}{n}\sum x_i^2 - \bar x^2$. Standard deviation $\sigma = \sqrt{\sigma^2}$.
- Adding a constant to every value does not change the spread. Multiplying every value by $a$ multiplies $\sigma$ by $|a|$.
- **Sum of independent parts:** total mean $=$ sum of the means; total variance $=$ sum of the variances.
- **The same part copied $n$ times** ($n$ times one value): mean $\times n$, variance $\times n^2$.
```

```example Worked example 2: standard deviation of data
Find the standard deviation of 2, 4, 6, 8.
:::given $\bar x = 5$
:::find $\sigma$
:::idea How far is each one from the middle? Square, average, root.
:::step Squares of the differences from the mean.
$9 + 1 + 1 + 9 = 20$
:::answer $\ans{\sigma^2 = \dfrac{20}{4} = 5, \; \sigma = \sqrt5 \approx 2.24}$
:::more **How restless is the crowd around its middle?**

**Wrong turns**
- 20/3 = 6.67: sample formula: when "sample" or "estimate" is said: σ = 2.58.
- 2: mean distance.
- 0: distances with sign.

**Second way:** mean of squares 30 − 25 = 5 ✓ quicker.

**All + 10:** same σ; all × 3: σ × 3.

**Equal steps d, n values:** d²(n² − 1)/12 = 4 · 15/12 = 5 ✓.

**rms, mean, σ:** 30 = 25 + 5: Pythagoras: rms² = dc² + ac² ✓ electrical view.

**Coefficient of variation:** 45%.

**One outlier** counts squared: so σ reacts strongly.

**On the calculator:** σ_n and σ_(n−1): know which button.
:::remember **Of the whole data: divide by n.**
```

```example Worked example 3: stacking independent pieces
A stack has 50 independent plates. Each is 2 mm thick on average with variance 0.01 mm$^2$. Find the mean and standard deviation of the stack height.
:::given 50 independent parts, each with mean 2 and variance 0.01
:::find mean and $\sigma$ of the total
:::idea Lengths add, and so do the variances, never the sigmas.
:::step Means add and variances add.
mean $= 100$ mm, $\quad$ variance $= 50 \times 0.01 = 0.5$
:::answer $\ans{\text{mean} = 100 \text{ mm}, \; \sigma = \sqrt{0.5} \approx 0.71 \text{ mm}}$
:::more **Fifty careless masons:** their errors partly cancel.

**Wrong turns**
- σ = 50 · 0.1 = 5 mm.
- Variance 50² · 0.01.
- One plate × 50: that is 50X: σ = 5: **different**: same error 50 times!

**Relative:** one plate 5%; stack 0.71%.

**Chance that the stack is above 101.4 mm:** 2σ: 2.3%.

**Transformer sheets, coil turns, bearings:** tolerance chains: worst case ±15 mm, statistical ±2 mm: saves money.

**Mean of 50** (instead of the sum): σ/√50 = 0.014: measuring often: accuracy with √n: four times the work for double precision.

**Differences:** X − Y: variances **add** too ✓ trap.

**If dependent** (all from one bad roll): full 5 mm.
:::remember **σ_total = σ√n.**
```

**Why independent variances add and copies give $n^2$.** Stack 10 different plates. One is a bit thick, the next a bit thin, so the errors partly cancel: the variance grows only 10 times, sigma only $\sqrt{10}$ times. But take **one** plate 10 times. If it is 1 mm too thick, the stack is 10 mm too thick; nothing cancels. So sigma grows 10 times and the variance 100 times.

## Estimating from a sample

```definition
- **Population:** all the values. **Sample:** the $n$ values we actually measure.
- **Estimator:** a rule that turns the sample into a guess, like $\bar x$ for the mean.
- **Unbiased estimator:** its average over many samples equals the true value: $E[\hat\theta] = \theta$.
```

```formula
- $\bar x$ is an unbiased estimator of the mean $\mu$.
- **True mean known** (for example 0): $\dfrac1n\sum (x_i - \mu)^2$ is unbiased for $\sigma^2$.
- **True mean not known** (we use $\bar x$): $s^2 = \dfrac{1}{n - 1}\sum (x_i - \bar x)^2$ is unbiased. Dividing by $n$ here gives a value slightly too small on average.
- An unbiased estimate of $\sigma^2$ does **not** make its square root an unbiased estimate of $\sigma$.
```

### Why $n - 1$?

We want to know how far the values lie from the **true** mean. But we do not know it. So we use $\bar x$, the mean of the sample itself. Now $\bar x$ was made from these same values, so it always lies in their middle, nearer to them than the true mean does. Therefore the squares come out a little **too small**. Dividing by $n - 1$ and not by $n$ makes up for it exactly.

Look at the smallest case: one single value. Then $\bar x$ is that value and the spread comes out as 0. But one value tells us nothing about the spread. $\frac00$ says this honestly, $\frac01$ does not. If the true mean is **known**, there is no such effect, and we divide by $n$. (GATE 2023 was about this: known mean zero.)

```example Worked example 4: which divisor?
Noise samples have true mean 0 and variance $\sigma^2$. From 100 samples we compute $A = \dfrac{1}{100}\sum x_i^2$ and $B = \dfrac{1}{99}\sum x_i^2$. Which is unbiased?
:::given $E[x_i^2] = \sigma^2$ because the mean is 0
:::find $E[A]$ and $E[B]$
:::idea The n − 1 is only there because we usually must guess the mean.
:::step Expectation of a sum.
$E\left[\sum x_i^2\right] = 100\sigma^2$
:::answer $\ans{E[A] = \sigma^2 \text{ (unbiased)}, \; E[B] = \tfrac{100}{99}\sigma^2}$. The $n - 1$ rule is only for when the mean is estimated from the same data.
:::more **A known target needs no correction;** one that is guessed from the hits themselves does.

**Wrong turns**
- "Always n − 1".
- B since it is larger, "safer".

**Why n − 1 otherwise?** The mean of the data lies in the middle of **these** data: distances look too small: on average by (n − 1)/n ✓.

**Test with n = 1:** mean from the data: distance 0: n − 1 = 0: no statement: honest; with known mean one value says something.

**Size here:** 1%.

**Degrees of freedom:** one is used up for each parameter guessed: regression line: n − 2.

**Unbiased ≠ best:** a slightly biased one may have a smaller error.

**Noise measuring:** mean 0 known → rms of samples directly ✓ practice.
:::remember **True mean known → n.**
```

## Correlation and regression

```formula
- **Correlation coefficient:** $r = \dfrac{\sum (x_i - \bar x)(y_i - \bar y)}{\sqrt{\sum (x_i - \bar x)^2 \sum (y_i - \bar y)^2}}$, $\quad -1 \le r \le 1$.
- $r = 1$: points on a rising straight line; $r = -1$: on a falling line; $r = 0$: no straight-line link.
- **Regression line of $y$ on $x$:** $y - \bar y = b_{yx}(x - \bar x)$ with $b_{yx} = r\dfrac{\sigma_y}{\sigma_x}$.
- **Regression line of $x$ on $y$:** $x - \bar x = b_{xy}(y - \bar y)$ with $b_{xy} = r\dfrac{\sigma_x}{\sigma_y}$.
- $r^2 = b_{yx}\,b_{xy}$, and $r$ has the same sign as both slopes. Both lines pass through $(\bar x, \bar y)$.
```

### What $r$ measures

Cut the picture into four parts at the point $(\bar x, \bar y)$. For a point at the upper right, both $x - \bar x$ and $y - \bar y$ are positive, and the product is positive. At the lower left both are negative, and the product is positive again. In the other two parts it is negative. So the sum of the products tells whether the cloud of points **rises** or **falls**. Dividing by both sigmas only takes the units away, so that $r$ lies between $-1$ and 1.

![Upper right and lower left count plus, the other two minus](fig:pr-corr)

**Why are there two regression lines?** One is made to guess $y$ from $x$, and makes the vertical errors small. The other guesses $x$ from $y$, and makes the horizontal errors small. They are the same line only if all points lie exactly on it, $r = \pm1$. Multiply the two slopes: $r\frac{\sigma_y}{\sigma_x}\times r\frac{\sigma_x}{\sigma_y} = r^2$.

```example Worked example 5: from the two slopes to r
The regression slopes are $b_{yx} = 0.8$ and $b_{xy} = 0.45$. Find $r$.
:::given both slopes are positive
:::find $r$
:::idea r is the geometric mean of the two slopes.
:::step $r^2 = 0.8 \times 0.45$.
$r^2 = 0.36$
:::answer $\ans{r = +0.6}$ (positive, like the slopes).
:::more **Two views of the same cloud:** looking from the left and from below.

**Wrong turns**
- 0.36.
- (0.8 + 0.45)/2.
- 0.8/0.45.
- Sign lost: slopes −0.8, −0.45: r = −0.6.

**Impossible data:** product > 1: 1.5 and 0.8: then the lines were exchanged: use 1/1.5 and 1/0.8: exam trick: two lines given: test which is y on x.

**Both lines cross** at (x̄, ȳ) ✓ often asked.

**From slopes the ratio of σ:** σ_y/σ_x = √(0.8/0.45) = 1.33.

**r² = 0.36:** 36% of the spread of y is explained by x.

**r = 1:** both lines equal; r = 0: at right angles.

**r measures only straight links:** y = x² on symmetrical x: r = 0 though fully dependent.
:::remember **r² = b_yx·b_xy, sign of the slopes.**
```

```remember
- Mean, median and mode are equal for a symmetric single-peaked set (like the normal curve).
- Independent parts: means add, variances add (standard deviations do not add).
- Known mean: divide by $n$. Mean estimated from the data: divide by $n - 1$.
- $r^2 = b_{yx}b_{xy}$, and the regression lines cross at $(\bar x, \bar y)$.
```

```watchout
- Do not add standard deviations; add variances and then take the square root.
- An even number of values has two middle values: average them for the median.
- $r$ near 0 means no straight-line link; there may still be a curved one.
```

## Exercise 3F

1. Find the mean and median of 5, 1, 8, 3, 3.
2. Find the mode of 2, 4, 4, 5, 5, 5, 6.
3. Find the variance of 1, 3, 5, 7.
4. Every value of a data set is multiplied by 3. What happens to the standard deviation?
5. A cable has 10 independent sections, each with resistance mean $2\ \Omega$ and variance $0.04\ \Omega^2$. Find the mean and variance of the total.
6. The mean of 4 numbers is 6. Three of them are 4, 5 and 9. Find the fourth.
7. Samples with true mean 0: is $\dfrac1n\sum x_i^2$ an unbiased estimate of the variance?
8. $b_{yx} = -0.5$ and $b_{xy} = -0.32$. Find $r$.
9. $\bar x = 10$, $\bar y = 20$, $b_{yx} = 1.5$. Find the predicted $y$ when $x = 12$.
10. Mean $= 40$, median $= 42$. Estimate the mode.

**Answers:** 1. 4, 3 2. 5 3. 5 4. it is multiplied by 3 5. $20\ \Omega$, $0.4\ \Omega^2$ 6. 6 7. yes 8. $-0.4$ 9. 23 10. 46
