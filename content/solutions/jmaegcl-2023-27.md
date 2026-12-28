**Answer: (D) 4150 W, 8300 W.**

### The idea
Two wattmeters are enough for three wires. But they do not read alike: each sees the angle of the load turned by 30°, one way or the other.

```formula
$$W_1 = V_LI_L\cos(30°-\phi),\qquad W_2 = V_LI_L\cos(30°+\phi)$$
```

### This question, step by step
1. $V_LI_L = 415\times20 = 8300$
2. $\phi = 30°$: $\cos0° = 1\to8300$ W, $\cos60° = 0.5\to4150$ W. Option **(D)**.

**Check:** sum 12,450 W, and $\sqrt3\times8300\times\cos30° = 12{,}450$ ✓

### Why not the others
- **(B)** 4150 and 0 is the case $\phi = 60°$. The trap.
- **(A)**, **(C)**: 3590 W is $\dfrac{8300}{\sqrt3}\times0.75$, from mixing in the phase voltage.

```remember
φ = 0°: equal readings. **φ = 30° (pf 0.866): one is double the other.** φ = 60° (pf 0.5): one is zero. Below pf 0.5: one goes negative.
```

**Asked before (APSC):** JM AEGCL 2023 Q27.
