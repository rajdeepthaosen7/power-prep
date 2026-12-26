**Answer: (D) 64.**

### The idea
A painted cube is like a loaf of bread. The paint is the **crust**. We look for the pieces that have no crust: the soft **inside**. To get at it, cut off one layer on each side: left and right, top and bottom, front and back. So every edge becomes **2** shorter.

```formula
cubes without paint = (n − 2)³,   n = small cubes along one edge
```

### This question, step by step
1. Are **all** six sides painted? 2 blue + 2 black (opposite) + 2 green (the rest) = 6 ✓. So the colours do not matter. They are only there to frighten you.
2. n: 216 = 6 × 6 × 6 → **n = 6**.
3. Inside: 6 − 2 = 4 → 4 × 4 × 4 = **64**.

Option **(D)**.

### Why not the others
- **(B) 48** is the main trap: it is the number with **two** painted sides (12 × 4, see below).
- **(A) 56** and **(C) 32**: not a cube number (4³ = 64, 3³ = 27). The inside of a cube is again a cube, so the answer **must** be a cube number. Only 64 is one. Solved without any calculation!

### All four kinds for n = 6

| Painted sides | Where | How many |
|---|---|---|
| 3 | corners | 8 |
| 2 | edges | 12 × 4 = 48 |
| 1 | middle of the faces | 6 × 16 = 96 |
| 0 | inside | 64 |

Sum: 8 + 48 + 96 + 64 = 216 ✓

```remember
Corners always **8**. Edges 12(n−2). Faces 6(n−2)². Inside (n−2)³.
```

**Asked before (APSC):** APGCL Paper II 2023 Q47.
