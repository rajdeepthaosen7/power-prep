**Answer: (C) 7.**

### The idea
For the last digit of a product only the **last digits** matter. And powers repeat in a cycle.

### This question, step by step
1. $211^{870}$: 1 stays 1: **1**.
2. $146^{127}$: $6\times6 = 36$: always **6**.
3. $3^{424}$: 3, 9, 7, 1, 3, …: cycle of 4: 424 is divisible by 4: **1**.
4. $1 + 6\times1 = $ **7**, option **(C)**.

### Why not the others
- **(B) 6** forgets the first number. **(A)** and **(D)** no. The main trap: rest 0 means the **4th** in the cycle (1), not the first.
- And: multiply before adding.

The cycles:

| last digit | cycle |
|---|---|
| 0, 1, 5, 6 | always the same |
| 4 | 4, 6 |
| 9 | 9, 1 |
| 2 | 2, 4, 8, 6 |
| 3 | 3, 9, 7, 1 |
| 7 | 7, 9, 3, 1 |
| 8 | 8, 4, 2, 6 |

So: divide the exponent by 4, look at the rest. For the rest only its **last two** digits are needed: 24 ÷ 4: 0 ✓.

Example: $7^{95}$: 95 ÷ 4: rest 3: **3**.

A calculator cannot do it: $3^{424}$ has 203 digits. So the examiner wants the pattern.

*units position* = ones: the last digit.

```remember
Exponent ÷ 4: **rest 0 = 4th place**.
```
