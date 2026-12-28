**Answer: (C) high if all of its inputs are low.**

### The idea
OR says 1 if **anyone** says 1. NOR is the opposite: it says 1 only if **nobody** says 1. *Neither this nor that.*

| A | B | NOR |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

### This question
Option **(C)**.

### Why not the others
- **(B)** is just the opposite of the truth in the first row.
- **(D) only one low** (so one high): gives 0. That sentence sounds like NAND. The trap.
- **(A) all high** is AND.

```remember
**NOR: any 1 kills it.** NAND: any 0 wakes it. Both are *universal*: with either alone one can build every other gate.
```

**Asked before (APSC):** JM APGCL 2023 Q77.
