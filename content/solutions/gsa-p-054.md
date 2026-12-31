**Answer: (A) 400.**

### The idea
Lay stones in a square. 1 stone. Put 3 around it in an L: 2 × 2. Put 5 around: 3 × 3. Then 7: 4 × 4. Every odd number is exactly the next L-shaped border. So the first $n$ odd numbers make an $n\times n$ square.

### This question, step by step
1. $1 = 1^2$, $1 + 3 = 2^2$, $1 + 3 + 5 = 3^2$ ...
2. First 20: $20^2 = 400$. Option **(A)**.

### Why not the others
- **(C) 420** = 20 × 21: that's the sum of the first 20 **even** numbers. The main trap.
- **(D) 441** = 21²: one too many.
- **(B) 200**: half.

### Take care of the wording
- "First 20 odd numbers": n = 20 → 400. The last one is 2·20 − 1 = 39.
- "Odd numbers **up to** 20": 1, 3, ..., 19: only **10** numbers → 100.
- "Odd numbers up to 39": (39 + 1)/2 = 20 → 400.

This difference costs many people a mark.

### The other sums
| Sum of the first n | |
|---|---|
| natural | $\dfrac{n(n + 1)}2$ |
| even | $n(n + 1)$ |
| odd | $n^2$ |
| squares | $\dfrac{n(n + 1)(2n + 1)}6$ |
| cubes | $\left[\dfrac{n(n + 1)}2\right]^2$ |

### Galileo knew it too
A falling stone covers 1, 3, 5, 7 parts in successive seconds: in all $n^2$. Hence $s = \frac12gt^2$.

```remember
First n odd numbers = **n²** (a square of stones). Even: n(n + 1).
```
