**Answer: (D) XOR.**

### The idea
Do not read the whole table. Look at the two rows where the inputs are **alike**: 0,0 → 0 and 1,1 → 0. And where they **differ**: → 1. So the gate asks *are they different?* That is XOR.

### This question
Option **(D)**.

### Why not the others
- **(A) OR** agrees in three rows. Only the last tells them apart: OR gives 1 for 1,1. The great trap.
- **(B) AND** gives 1 only for 1,1.
- **(C) NAND** gives 1 for 0,0.

```remember
**Go first to the row 1,1.** AND, OR, XNOR → 1. NAND, NOR, XOR → 0. Then the row 0,0 decides.
```

**Asked before (APSC):** JM APGCL 2023 Q83.
