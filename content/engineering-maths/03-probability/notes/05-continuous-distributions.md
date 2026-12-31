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
