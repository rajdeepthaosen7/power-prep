Time and work, pipes and cisterns, and interest look like three topics, but the first two are one idea: **work per day (a rate) adds up**. Interest is the third idea: money grows either by the same amount every year (simple) or by the same **fraction** every year (compound).

## Time and work: think in "work per day"

If A finishes a job in $a$ days, then in one day A does $\dfrac1a$ of the job. Rates add when people work together, so A and B together do $\dfrac1a + \dfrac1b$ per day, and the whole job takes

$$\frac{1}{\frac1a + \frac1b} = \frac{ab}{a + b}\ \text{days}$$

```formula
- One person: rate $= \dfrac1{\text{days}}$.
- Two together: $\dfrac{ab}{a + b}$ days. Three together: $\dfrac{1}{\frac1a + \frac1b + \frac1c}$ days.
- If A and B together take $t$ days and A alone takes $a$, then B alone: $\dfrac1t - \dfrac1a = \dfrac1b$.
```

**The LCM trick (no fractions).** Take the total work as the LCM of the days. A: 10 days, B: 15 days → total work 30 units; A does 3 units/day, B does 2 units/day; together 5 units/day → $30 \div 5 = 6$ days.

```example One leaves midway
:::given
A can do a job in 12 days and B in 18 days. They start together, and A leaves after 4 days.
:::find
Total days taken.
:::step Total work (LCM of 12, 18)
36 units; A = 3/day, B = 2/day
:::step Work in first 4 days $= 4\times5$
20 units
:::step Left for B $= 16$ units at 2/day
8 days
:::answer
**12 days in all.**
```

**Men, days and hours.** Work done = men × days × hours (when all work at the same speed). So $M_1D_1H_1 = M_2D_2H_2$ for the same job. If the jobs differ, divide each side by its work: $\dfrac{M_1D_1H_1}{W_1} = \dfrac{M_2D_2H_2}{W_2}$.

```example Men and days
:::given
12 men finish a wall in 15 days.
:::find
Days for 20 men.
:::step $12\times15 = 20\times D$
$D = 9$
:::answer
**9 days.**
```

**Wages** are shared in the ratio of work done, which is the ratio of rates when they work the same number of days.

## Pipes and cisterns

A pipe that fills a tank in $a$ hours adds $\dfrac1a$ of the tank per hour. A pipe (or leak) that empties it in $b$ hours takes away $\dfrac1b$ per hour. So the rule is the time and work rule with a **minus** for emptying pipes.

```formula
Fill in $a$ h, empty in $b$ h, both open: net rate $\dfrac1a - \dfrac1b$ → time $= \dfrac{ab}{b - a}$ hours (when $b > a$).
```

```example A leak
:::given
A pipe fills a tank in 6 h. Because of a leak it takes 8 h.
:::find
Time for the leak alone to empty the full tank.
:::step Leak rate $= \dfrac16 - \dfrac18$
$\dfrac1{24}$ per hour
:::answer
**24 hours.**
```

## Simple interest

Simple interest is paid only on the original amount (the **principal** $P$). Every year adds the same $\dfrac{R}{100}P$. So after $T$ years:

```formula
$$SI = \frac{P\times R\times T}{100},\qquad A = P + SI$$
- A sum **doubles** in $T$ years at simple interest when $RT = 100$ (e.g. 8% → 12.5 years).
```

## Compound interest

With compound interest, each year's interest is added to the principal, and next year's interest is on the bigger amount. Every year the amount is multiplied by the same factor $\left(1 + \dfrac R{100}\right)$:

$$A = P\left(1 + \frac R{100}\right)^T,\qquad CI = A - P$$

**Difference between CI and SI for 2 years.** CI for 2 years $= P\left[\left(1 + r\right)^2 - 1\right] = P(2r + r^2)$ with $r = \frac R{100}$. SI for 2 years $= 2Pr$. Subtract:

$$CI - SI = Pr^2 = P\left(\frac R{100}\right)^2$$

For 3 years the difference is $P r^2(3 + r)$.

```formula
- Half-yearly compounding: rate $\frac R2$, periods $2T$. Quarterly: $\frac R4$ and $4T$.
- Population or a machine's value works the same way: growth $\left(1 + \frac r{100}\right)^n$, depreciation $\left(1 - \frac r{100}\right)^n$.
```

```example CI minus SI
:::given
₹5000 at 10% per year for 2 years.
:::find
CI − SI.
:::step $P\left(\frac{R}{100}\right)^2 = 5000\times0.01$
₹50
:::answer
**₹50.**
```

```watchout
"Rate per annum, compounded half-yearly" does not mean the yearly rate is halved for the whole year: it means half the rate, twice a year. ₹100 at 10% compounded half-yearly becomes $100\times1.05^2 = ₹110.25$ in one year, not ₹110.
```

## How the exam asks it

```remember
- Time and work: add the one-day rates; use the LCM as total work.
- Emptying pipe or leak: subtract its rate.
- $M_1D_1H_1/W_1 = M_2D_2H_2/W_2$.
- SI $= PRT/100$; CI amount $= P(1 + R/100)^T$; 2-year CI − SI $= P(R/100)^2$.
```

**Typical APSC question:** A can do a job in 10 days and B in 15 days. Working together they finish it in (A) 5 days (B) 6 days (C) 12.5 days (D) 25 days. Answer: (B)
