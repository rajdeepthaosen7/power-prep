**Answer: (C) $\dfrac{C_S + 3C_C}{2}$.**

### The idea
This is a picture of a 3-core cable. Each core has a capacitance $C_S$ to the earthed sheath, and each pair of cores has a capacitance $C_C$ between them. One core, R, is joined to the sheath.

First **redraw**. A wire makes its two ends the same point. So R and the ground are one node. Call it G.

![R is tied to ground, so only three nodes are left: B, Y and G](fig:sol-gate-1999-capacitance-by)

### The two rules
```formula
$$\text{Side by side (parallel): } C = C_1 + C_2, \qquad \text{in a row (series): } C = \frac{C_1C_2}{C_1 + C_2}$$
```

Side by side, the plates get bigger, so capacitances add. In a row, the gaps get longer, so the result is smaller. Two **equal** ones in a row give **half**.

### This question, step by step
1. **Between B and G:** $C_C$ (it went from B to R, and R is G) and $C_S$. Side by side: $C_C + C_S$.
2. **Between Y and G:** the same, $C_C + C_S$.
3. **Between B and Y directly:** $C_C$.
4. Now go from B to Y. Road 1 is direct: $C_C$. Road 2 goes B → G → Y: two equal ones in a row, so half: $\dfrac{C_C + C_S}{2}$.
5. The two roads are side by side, so add: $C_C + \dfrac{C_C + C_S}{2} = \dfrac{2C_C + C_C + C_S}{2} = \dfrac{3C_C + C_S}{2}$. Option **(C)**.

### Why not the others
- **(A) $C_C + \dfrac{C_S}{2}$** forgets the two $C_C$ that go to core R. They matter, because R is part of the road through G.
- **(D) $3C_C + 2C_S$** adds everything as if all were side by side.
- **(B)** has the two letters mixed up.

**Check with easy numbers:** $C_C = C_S = 1$. Then $1 + \dfrac{2}{2} = 2$. Option (C): $\dfrac{1 + 3}{2} = 2$ ✓. (A) gives 1.5, (B) 1.5, (D) 5.

```remember
Name the nodes first. Everything joined by a plain wire is one node. Then the picture becomes a simple triangle.
```
