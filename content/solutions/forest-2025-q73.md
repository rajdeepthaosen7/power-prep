**Answer: (B) 15.**

### The idea
The flash converter is like a ladder painted on a wall beside a child: you see at **one** glance how high it reaches. For 16 steps you need 15 lines between them. At each line sits one comparator, and all look at the same time.

```formula
$$\text{comparators} = 2^n-1$$
```

### This question
$2^4-1 = 15$. Option **(B)**.

### Why not the others
- **(A) 16** is the number of steps, not of lines between them. The great trap.
- **(C) 4** is the count for the **successive approximation** type.
- **(D) 3** is a 2-bit flash.

```remember
**Flash: fastest, but the parts double with every bit** (8 bits: 255). Resistors in the ladder: $2^n$ = 16. SAR: $n$ steps. Dual slope: slowest, most exact.
```

**Asked before (APSC):** Forest 2025 Q73.
