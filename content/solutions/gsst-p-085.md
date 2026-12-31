**Answer: (B) Its 1's complement plus 1.**

### The idea
Think of the kilometre counter in an old car: 0000. Go **one back**: 9999. So 9999 plays the role of −1. In binary: one back from 0000 is 1111. So 1111 = −1! That's the 2's complement: negative numbers are what you get by turning the counter backwards.

How do you find −5 without turning? **Flip the bits and add 1**.

### This question, step by step
1. 5 = 0101
2. flip: 1010
3. +1: **1011** = −5
4. Check: 0101 + 1011 = 1 0000: the 1 falls out, 0000 remains ✓: 5 + (−5) = 0.
5. → **1's complement plus 1**. Option **(B)**.

### Why not the others
- **(C) minus 1**: wrong direction. The main trap for those who learnt it without a check.
- **(A) last bit flipped**: that changes the number by 1 only.
- **(D) shifted left**: that's × 2.

### Quick way by eye
From the right: copy all up to and **including the first 1**; flip the rest. 0110**1000** → 1001**1000**.

### Why is it so loved?
- only **one** zero
- subtraction = addition, the same adder
- the first bit shows the sign: 1 = negative

### Range
n bits: $-2^{n-1}$ to $2^{n-1} - 1$. With 8 bits: **−128 to +127**.

```remember
**Flip and add 1.** Test: number + its 2's complement = 0.
```
