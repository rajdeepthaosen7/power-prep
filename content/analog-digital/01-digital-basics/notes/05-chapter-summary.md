## The whole chapter on one page

### The chain of ideas

1. Noise makes two levels the safe choice, so machines count in **base 2**. Hex and octal are only short names for groups of 4 and 3 bits.
2. A register goes round after $2^n$, so $2^n - N$ acts like $-N$. That is **2's complement**.
3. Decisions are made by **gates**. NAND alone (or NOR alone) can make all of them.
4. **Boolean algebra** throws gates away. A **K-map** does the same with the eye.

### Formulas and rules

```formula
- Hex digit = 4 bits; octal digit = 3 bits; group from the point outwards.
- Whole part: divide, read upwards. Fraction: multiply, read downwards.
- 2's complement = flip + 1 = $2^n - N$; range $-2^{n-1}$ to $2^{n-1} - 1$; first bit is worth $-2^{n-1}$.
- $A + \bar AB = A + B$; $A + BC = (A + B)(A + C)$; $A + AB = A$; $A(A + B) = A$.
- De Morgan: $\overline{AB} = \bar A + \bar B$, $\overline{A + B} = \bar A\bar B$.
- Consensus: $AB + \bar AC + BC = AB + \bar AC$.
- $\sum m(\text{ones}) = \prod M(\text{zeros})$; minterm: 0 gets the bar; maxterm: 1 gets the bar.
- XOR: $A \oplus B = A\bar B + \bar AB$; $X \oplus X = 0$, $X \oplus \bar X = 1$, $X \oplus 1 = \bar X$.
- NAND-NAND = AND-OR (SOP); NOR-NOR = OR-AND (POS).
- K-map: a group of $2^k$ boxes in an $n$-letter map leaves $n - k$ letters.
```

### Facts that are asked again and again

```remember
- Universal gates: NAND and NOR only.
- Output 1 when all inputs are 0: NOR (and NAND, NOT, XNOR).
- Two-way staircase switch: XOR.
- XOR of many bits: 1 for an odd number of ones (parity).
- BCD codes 1010 to 1111 are invalid (for example 1100).
- Gray code: one bit changes at a time; K-map labels follow it.
- 4FAD (hex) = 0100 1111 1010 1101.
- $(A + B)(A + C) = A + BC$.
- 8-bit 2's complement range: −128 to +127.
- Overflow: two numbers of the same sign give a result of the other sign.
```

### Traps

```watchout
- K-map order is 00, 01, **11**, 10.
- In a POS from a K-map, a letter that is 1 over a group of zeros appears **barred**.
- Don't cares are optional: use them only to make groups bigger.
- An $n$-bit 2's complement number is negative only if its first bit is 1.
- Breaking a bar changes AND into OR.
```
