**Answer: (D) Gray code.**

### The idea
A disc turns, and light barriers read its angle as a binary number. From 3 to 4 in ordinary binary: 011 → 100: **three** bits must change at the same moment. But no machine is so exact. For an instant it may read 111 = 7! With the **Gray** code only **one** bit changes at each step. The worst that can happen: one reads the old or the new value.

### This question, step by step
1. Look at the row:

| Decimal | Binary | Gray |
|---|---|---|
| 0 | 000 | 000 |
| 1 | 001 | 001 |
| 2 | 010 | 011 |
| 3 | 011 | 010 |
| 4 | 100 | 110 |

2. In the Gray column always only one bit changes.
3. **Gray code**. Option **(D)**.

### Why not the others
- **(C) Excess-3** is the main trap: also a special code. It's BCD + 3 and **self-complementing**.
- **(A) BCD**: each decimal digit in 4 bits: 7 → 8: 0111 → 1000: four changes.
- **(B) ASCII**: letters.

### From binary to Gray
First bit stays. Then each bit **XOR** its left neighbour: 1011 → 1, 1⊕0 = 1, 0⊕1 = 1, 1⊕1 = 0 → **1110**.

### Where do you meet it?
On the edges of the **Karnaugh map**: 00, 01, 11, 10! That's why neighbours can be put together.

Other names: *unit distance code*, *reflected code*. It isn't weighted.

```remember
One step, **one bit**: Gray. K-map: 00 01 **11** 10.
```
