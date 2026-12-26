**Answer: (D) 01.**

### The idea
A computer knows only 0 and 1. To subtract, it uses a trick: it adds the "opposite" number. The first step to this opposite is the **1's complement**. It is very simple: **turn every bit over**. 0 becomes 1, and 1 becomes 0. Like pressing every light switch once.

```formula
1's complement: turn over each bit.   2's complement: the same, then add 1.
```

### This question, step by step
The number is binary 10:
1. first bit 1 → 0
2. second bit 0 → 1

Result: **01**. Option **(D)**.

**Check:** a number and its 1's complement always add up to all ones: $10 + 01 = 11$ ✓. That is where the name comes from: it *completes* the number to ones.

### Why not the others
- **(A) 10** is the number itself. It is also its **2's** complement: $01 + 1 = 10$. This is the main trap.
- **(B) 11** is all ones, the sum.
- **(C) 110** has three bits. The complement never changes the number of bits.

**Careful:** the "10" here is binary, not ten. You see it from the options, which all contain only 0 and 1.

```remember
1's: flip. 2's: flip and add 1. Computers use 2's, because with 1's there would be two zeros (000 and 111).
```

**Asked before (APSC):** APDCL Paper II 2023 Q22.
