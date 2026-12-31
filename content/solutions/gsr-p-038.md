**Answer: (A) 24.**

### The idea
$64 = 4\times4\times4$: so each edge of the big cube is cut in **4**. Take the painted cube apart in your mind:

- **corner** pieces: 3 painted faces
- **edge** pieces (without corners): **2**
- middle of a face: 1
- inside: 0

### This question, step by step
1. A cube has 12 edges.
2. On each edge 4 small cubes, minus the 2 corners: 2.
3. $12\times2 = 24$. Option **(A)**.

### Why not the others
- **(B) 8** is the number of corners: 3 faces painted. The main trap.
- **(D) 12** is only the number of edges.
- **(C) 16**: a miscount.

(Whoever forgets to take off the corners gets 48.)

```formula
3 faces: 8

2 faces: $12(n - 2)$

1 face: $6(n - 2)^2$

0 faces: $(n - 2)^3$
```

### Check by adding, n = 4
$8 + 24 + 24 + 8 = 64$ ✓. This sum is the best control.

### Why (n − 2)?
At each end one layer is outside. What's left between is n − 2.

### Variations
- *At least* two faces: 24 + 8 = 32.
- No paint: $2^3 = 8$.
- Cuts needed for 64 cubes: 3 in each direction: 9.
- Two opposite faces unpainted: the formula fails; count by layers.

```remember
Corners 8, **edges 12(n − 2)**, faces 6(n − 2)², inside (n − 2)³. $64 = 4^3$ → n = 4.
```
