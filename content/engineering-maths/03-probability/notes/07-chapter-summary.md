## The whole chapter on one page

### Formulas

```formula
- Classical: $P(A) = \dfrac{\text{favourable}}{\text{total}}$. $P(A') = 1 - P(A)$. $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- Counting: $^nP_r = \dfrac{n!}{(n - r)!}$, $\; ^nC_r = \dfrac{n!}{r!(n - r)!}$, repetition with order $n^r$, repetition without order $\binom{n + r - 1}{r}$.
- Conditional: $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$. Independent: $P(A \cap B) = P(A)P(B)$.
- Total probability $P(A) = \sum P(B_i)P(A \mid B_i)$; Bayes $P(B_i \mid A) = \dfrac{P(B_i)P(A \mid B_i)}{P(A)}$.
- $E[X] = \sum x p$ or $\int x f$. $\operatorname{Var} = E[X^2] - (E[X])^2$. rms $= \sqrt{E[X^2]}$.
- $E[aX + b] = aE[X] + b$, $\operatorname{Var}(aX + b) = a^2\operatorname{Var}(X)$. Independent: variances add.
- $Y = g(X)$: go through the CDF, $f_Y = f_X\,|dx/dy|$.
- $E[Y \mid X = x] = \sum y\,\dfrac{p(x, y)}{P(X = x)}$. $E[(X - \alpha Y)^2]$ smallest at $\alpha = \dfrac{E[XY]}{E[Y^2]}$.
- Binomial $\binom nk p^k q^{n - k}$: mean $np$, variance $npq$. Geometric $q^{k - 1}p$: mean $\tfrac1p$. Poisson $\dfrac{e^{-\lambda}\lambda^k}{k!}$: mean $=$ variance $= \lambda$.
- Uniform $(a, b)$: mean $\tfrac{a + b}{2}$, variance $\tfrac{(b - a)^2}{12}$. Exponential: $P(X > t) = e^{-\lambda t}$, mean $\tfrac1\lambda$. $ae^{-c|x|}$: $a = \tfrac c2$.
- Normal: $Z = \dfrac{X - \mu}{\sigma}$; 68 - 95 - 99.7 rule.
- Statistics: unbiased $\sigma^2$ estimate divides by $n$ (mean known) or $n - 1$ (mean estimated). $r^2 = b_{yx}b_{xy}$.
```

### Facts that GATE asks again and again

```remember
- "At least one" or "at least two the same": use $1 - P(\text{none})$ or $1 - P(\text{all different})$.
- A ball thrown away unseen does not change the chance for the next draw.
- Taking turns until a first success: a geometric series. Fair coin, first head on an odd toss: $\tfrac23$; fair die, first six: the starter wins with $\tfrac{6}{11}$.
- Uniform on $(-a, a)$: rms $= \tfrac{a}{\sqrt3}$. Zero mean: rms $=$ standard deviation.
- Expected tosses until the first head: $\tfrac1p$.
- Max of two independent variables below $t$: multiply the two "below $t$" chances.
- For a pdf with an unknown constant, set the total area to 1 first.
- A one-to-one function of a uniform discrete variable is still uniform; a squaring that sends two values to one is not.
```

### Traps

```watchout
- Ordered or unordered? Check the options to see which counting the paper means.
- $P(A \mid B) \ne P(B \mid A)$.
- $\operatorname{Var}(aX) = a^2\operatorname{Var}(X)$; standard deviations do not add, variances do (when independent).
- Heads $-$ tails has the same parity as the number of tosses; an impossible value has probability 0.
- The uniform pdf height is $\tfrac{1}{b - a}$.
```

### How marks are spread
<!-- gate: skip -->

Probability and statistics carries about 2 marks in a GATE EE paper. A question on a pdf (find the constant or a probability) or on dice, coins and balls comes almost every year; mean and variance of a random signal, and the binomial or geometric distribution, come most years; estimators and regression come now and then.
