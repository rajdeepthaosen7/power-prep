**Answer: (D) 0101011.**

### The idea
2's complement = turn all bits round, then add 1.

### This question, step by step
1. 1010101 → 0101010
2. + 1 → **0101011**. Option **(D)**.

**In one look:** start at the right. Copy up to and with the first 1. Here the very first bit from the right is a 1: keep it. Turn round all the rest: 101010 → 010101. Together 0101011 ✓

### Why not the others
- **(A)** stops after the first step (1's complement). The trap.
- **(C)** ends in 0. But the number ends in 1, and its 2's complement must end in 1 too.
- **(B)** follows no rule.

```remember
**Number + its 2's complement = 0** (the carry drops off). So subtraction becomes addition: that is why computers love it.
```

**Asked before (APSC):** JM APGCL 2023 Q82 and Forest 2025 Q72.
