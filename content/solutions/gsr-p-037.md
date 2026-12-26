**Answer: (B) 8.**

### The idea
Think of a big **loaf of bread**. Only the crust is brown. If you cut off the crust from all the sides, a smaller white loaf is left inside. The cubes with **no paint** are that inner loaf.

![Take off one layer on each side: 4 becomes 2, and the inner cube has 2 × 2 × 2 = 8 small cubes](fig:sol-gsr-p-037)

### This question, step by step
1. How many cuts along one edge? $n^3 = 64$, so $n = 4$.
2. Take off one layer on the left **and** one on the right: $4 - 2 = 2$. The same for front and back, and for top and bottom.
3. Inner cube: $2\times2\times2 = 8$. Option **(B)**.

### Why not the others
- **(D) 24** is the number of cubes with **one** face painted, $6(n-2)^2$. For $n = 4$ it is also the number with **two** faces, $12(n-2)$. So it is a strong trap.
- **(A) 0** would be right for 8 small cubes ($n = 2$): there every cube is a corner.
- **(C) 16** comes from $4\times4$.

### Check the whole
$8$ (three faces) $+ 24$ (two) $+ 24$ (one) $+ 8$ (none) $= 64$ ✓

```remember
For $n$ cubes on an edge: 3 faces = **8** (corners), 2 faces = **12(n − 2)** (edges), 1 face = **6(n − 2)²** (faces), none = **(n − 2)³** (inside).
```
