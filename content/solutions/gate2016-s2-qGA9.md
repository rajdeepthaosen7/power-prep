**Answer: (A) 0.2508.**

### The idea
Exactly 6 hits in 10 attempts. Two things are needed: the chance of **one** certain series, for example six hits and then four misses, and the **number** of such series.

```formula
$$P = \binom{10}{6}\,0.6^6\times0.4^4$$
```

### This question, step by step
1. Number: $\dbinom{10}{6} = \dbinom{10}{4} = \dfrac{10\times9\times8\times7}{24} = 210$.
2. One series: $0.6^6\times0.4^4 = 0.046656\times0.0256 = 0.0011944$.
3. $210\times0.0011944 = $ **0.2508**, option **(A)**.

### Why not the others
- **(D) 0.6000** is the chance of a single throw. This is the main trap: "60% player, 6 of 10, so 60%". But also 5 or 7 hits are quite possible. The exact number 6 comes only in a quarter of the cases.
- **(B)** and **(C)** are near to the right value. So the calculation must be done.

In the General Aptitude part there is a calculator on the screen. Type step by step.

6 is still the most likely number. The next ones: 7 hits with 0.215 and 5 hits with 0.201.

```remember
Number of orders × chance of **one** order.
```
