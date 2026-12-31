Some random variables come up so often that they have names. This lesson covers three counting ones: the **binomial** (how many successes in $n$ tries), the **geometric** (how many tries until the first success) and the **Poisson** (how many rare events). For each one, learn the formula, the mean and the variance. GATE often asks only for the mean.

## Binomial distribution

```definition
- **Bernoulli trial:** one try with two results, success (chance $p$) or failure (chance $q = 1 - p$).
- **Binomial:** $X$ = number of successes in $n$ independent Bernoulli trials with the same $p$. Written $X \sim B(n, p)$.
```

```formula
- $P(X = k) = \dbinom{n}{k} p^k q^{\,n - k}$, $\quad k = 0, 1, \dots, n$.
- Mean $E[X] = np$, $\quad$ Variance $= npq$.
- $P(X \ge 1) = 1 - q^n$, $\quad P(X \ge 2) = 1 - q^n - npq^{\,n - 1}$.
- With $n$ tosses of a fair coin, heads $-$ tails $= 2(\text{heads}) - n$, so the difference always has the **same parity** (odd or even) as $n$.
```

### Where the binomial formula comes from

Toss 5 times. What is the chance of exactly 2 successes? Take **one** such row, for example S S F F F. Its chance is $p\,p\,q\,q\,q = p^2q^3$. But S F S F F also has 2 successes, and the same chance. How many such rows are there? As many as ways to choose the 2 places out of 5: $\binom52 = 10$. So

$$P = \underbrace{\binom nk}_{\text{how many rows}}\times\underbrace{p^kq^{n-k}}_{\text{chance of each}}$$

**Mean.** Each try gives on average $p$ successes. $n$ tries give $np$. No sum is needed.

**Variance.** One try is 1 or 0. Then $X^2 = X$, so $E[X^2] = p$ and the variance is $p - p^2 = pq$. Independent tries: the variances add, $npq$. It is largest for $p = \frac12$, where we know the least.

```example Worked example 1: exactly k successes
A fair die is rolled 4 times. Find the probability of exactly two sixes.
:::given $n = 4$, $p = \tfrac16$, $q = \tfrac56$
:::find $P(X = 2)$
:::idea One order with two sixes, times the number of such orders.
:::step Formula.
$\dbinom42\left(\tfrac16\right)^2\left(\tfrac56\right)^2 = 6 \cdot \dfrac{1}{36}\cdot\dfrac{25}{36}$
:::answer $\ans{P = \dfrac{150}{1296} \approx 0.116}$
:::remember **C(n, k) pᵏ q^(n−k).**
```

```example Worked example 2: two or more faulty items
Each fuse is faulty with probability 0.1. In a pack of 10, find the probability of two or more faulty fuses.
:::given $n = 10$, $p = 0.1$, $q = 0.9$
:::find $P(X \ge 2)$
:::idea "Two or more" is everything but 0 and 1.
:::step Zero and one faulty.
$P(0) = 0.9^{10} \approx 0.349$, $\quad P(1) = 10(0.1)(0.9)^9 \approx 0.387$
:::answer $\ans{P(X \ge 2) \approx 1 - 0.349 - 0.387 = 0.264}$
:::remember **1 − P(0) − P(1).**
```

```example Worked example 3: a difference that cannot happen
A fair coin is tossed 6 times. Find the probability that heads $-$ tails $= 3$.
:::given heads $+$ tails $= 6$
:::find $P(\text{heads} - \text{tails} = 3)$
:::idea First ask whether it can happen at all.
:::step Add the two equations: $2(\text{heads}) = 9$.
heads $= 4.5$, not a whole number
:::answer $\ans{P = 0}$
:::remember **n even → difference even.**
```

## Geometric distribution

```definition
- $X$ = number of the trial on which the **first** success comes, when trials are independent with success chance $p$.
```

```formula
- $P(X = k) = q^{\,k - 1}p$, $\quad k = 1, 2, 3, \dots$
- Mean $E[X] = \dfrac1p$, $\quad$ Variance $= \dfrac{q}{p^2}$.
- $P(X > k) = q^k$ (the first $k$ tries all fail).
- Fair coin, first head on an odd toss: $\dfrac{1/2}{1 - 1/4} = \dfrac23$.
```

### Why the mean of the geometric is $\frac1p$

A die shows a six in one of six rolls. So you wait 6 rolls on average. That is $\frac1p$, and it is what common sense says.

The proof is short. Let the mean be $m$. You must make one try in any case. With chance $q$ it fails, and you stand where you were at the beginning, with again $m$ tries before you. So $m = 1 + qm$, and $m = \frac{1}{1 - q} = \frac1p$.

```example Worked example 4: expected number of tries
A switch works on each try with probability 0.2. On average, how many tries are needed until it first works?
:::given $p = 0.2$
:::find $E[X]$
:::idea It works one time in five, so about five tries.
:::answer $\ans{E[X] = \dfrac{1}{0.2} = 5 \text{ tries}}$
:::remember **Mean = 1/p.**
```

```example Worked example 5: from the mean back to a chance
The expected number of tosses for the first head of a coin is 5. Find the chance that the first head comes on the third toss.
:::given $\dfrac1p = 5$, so $p = 0.2$, $q = 0.8$
:::find $P(X = 3)$
:::idea First get p from the mean.
:::step Two tails, then a head.
$q^2p = 0.64 \times 0.2$
:::answer $\ans{P(X = 3) = 0.128}$
:::remember **qqp: miss, miss, hit.**
```

## Poisson distribution

```definition
- Counts events that happen at random at an average rate $\lambda$ in a fixed time or space: calls per minute, faults per km of cable.
- **Poisson approximation:** a binomial with large $n$ and small $p$ is close to a Poisson with $\lambda = np$.
```

```formula
- $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$, $\quad k = 0, 1, 2, \dots$
- Mean $= \lambda$, $\quad$ Variance $= \lambda$ (mean and variance are equal).
- $P(X \ge 1) = 1 - e^{-\lambda}$, $\quad P(X \ge 2) = 1 - e^{-\lambda}(1 + \lambda)$.
```

### Where the Poisson formula comes from

A telephone rings on average $\lambda = 3$ times an hour. Cut the hour into $n$ tiny pieces. In each piece it rings with the small chance $p = \frac\lambda n$, or not. That is a binomial. Now let $n$ grow without end.

- No call: $\left(1 - \frac\lambda n\right)^n \to e^{-\lambda}$. (This limit is from the calculus chapter.)
- $k$ calls: $\binom nk$ becomes $\frac{n^k}{k!}$ for large $n$, and $p^k = \frac{\lambda^k}{n^k}$. The $n^k$ cancels, and $\frac{\lambda^k}{k!}$ is left.

Together: $\frac{e^{-\lambda}\lambda^k}{k!}$. So **the Poisson is a binomial with very many tries and a very small chance**. The variance $npq$ becomes $\lambda$, since $q \to 1$.

```example Worked example 6: Poisson in place of binomial
1% of resistors are faulty. Find the chance of at least one faulty resistor in a box of 200 (use Poisson).
:::given $\lambda = np = 200 \times 0.01 = 2$
:::find $P(X \ge 1)$
:::idea Many tries, small chance: Poisson.
:::step None faulty.
$P(0) = e^{-2} \approx 0.135$
:::answer $\ans{P(X \ge 1) \approx 0.865}$
:::remember **λ = np; P(none) = e^(−λ).**
```

```remember
- Fixed number of tries, count the successes: binomial. Count tries until the first success: geometric. Rare events at a rate: Poisson.
- Means: binomial $np$, geometric $\tfrac1p$, Poisson $\lambda$.
- "At least two" $= 1 - P(0) - P(1)$.
```

```watchout
- The geometric mean $\tfrac1p$ counts the successful try too. "Failures before the first success" has mean $\tfrac{q}{p}$.
- A quantity that must be a whole number (like a count of heads) makes some events impossible. Check this before calculating.
- If the number of tries is capped (for example "at most 3 tosses"), it is no longer a plain geometric: write the few cases out.
```

## Exercise 3D

1. A fair coin is tossed 5 times. Find $P(\text{exactly 3 heads})$.
2. $X \sim B(10, 0.3)$. Find the mean and variance.
3. Each bulb fails in a year with probability 0.05. Of 20 bulbs, find $P(\text{none fails})$ (3 decimals).
4. In question 3, find $P(\text{two or more fail})$ (3 decimals).
5. A fair die is rolled until the first six. Find the expected number of rolls.
6. In question 5, find the probability that the first six comes after the third roll.
7. The mean of a binomial is 4 and its variance is 3. Find $n$ and $p$.
8. Calls come at an average of 3 per minute (Poisson). Find $P(\text{no call in a minute})$.
9. In question 8, find $P(\text{at most one call})$.
10. A fair coin is tossed 7 times. Find $P(\text{heads} - \text{tails} = 2)$.

**Answers:** 1. $\tfrac{5}{16}$ 2. 3, $2.1$ 3. $0.358$ 4. $0.264$ 5. 6 6. $\tfrac{125}{216}$ 7. $n = 16$, $p = \tfrac14$ 8. $e^{-3} \approx 0.050$ 9. $4e^{-3} \approx 0.199$ 10. 0
