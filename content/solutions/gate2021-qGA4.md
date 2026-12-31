**Answer: (D) $11^{52} - 1$.**

### The idea
Call $a = 11^{13}$. The question: which one is divisible by a + 1? Rule: put a = −1: if the result is 0, it is divisible.

### This question, step by step
1. (D): $11^{52} = a^4$: $a^4 - 1$: $(-1)^4 - 1 = 0$ ✓: option **(D)**.
2. (A): $a^2 + 1$: 2 ✗. (C): $a^3 - 1$: −2 ✗. (B): 33 is no multiple of 13 ✗.

### Why not the others
- **(A)** $a^2 + 1$: the main trap: it looks like the same pattern with a plus.

By factors: $a^4 - 1 = (a^2 + 1)(a^2 - 1) = (a^2 + 1)(a - 1)(\mathbf{a + 1})$ ✓.

A test with small numbers: instead of $11^{13}$ take a = 2: divisor 3: $a^2 + 1 = 5$ ✗, $a^3 - 1 = 7$ ✗, $a^4 - 1 = 15$ ✓. Ten seconds.

The rules:

| | divisible by |
|---|---|
| $a^n - 1$ | a − 1 always; **a + 1 if n is even** |
| $a^n + 1$ | a + 1 if n is odd |

So $11^{39} + 1$ would be divisible ($a^3 + 1$) ✓.

Why does putting −1 work? The remainder theorem: the rest at division by (a + 1) is the value at a = −1.

52 = 4 × 13 ✓: always look first whether the exponents are multiples.

```remember
Put **a = −1**: must give 0.
```
