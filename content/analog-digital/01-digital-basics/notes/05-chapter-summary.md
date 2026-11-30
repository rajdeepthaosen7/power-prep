## The whole chapter on one page

### Formulas and rules

```formula
- Hex digit = 4 bits; octal digit = 3 bits; group from the point outwards.
- 2's complement = 1's complement + 1; $n$-bit range $-2^{n-1}$ to $2^{n-1} - 1$.
- $A + \bar AB = A + B$; $A + BC = (A + B)(A + C)$; $A + AB = A$; $A(A + B) = A$.
- De Morgan: $\overline{AB} = \bar A + \bar B$, $\overline{A + B} = \bar A\bar B$.
- Consensus: $AB + \bar AC + BC = AB + \bar AC$.
- $\sum m(\text{ones}) = \prod M(\text{zeros})$; minterm: 0 bit → barred; maxterm: 1 bit → barred.
- XOR: $A \oplus B = A\bar B + \bar AB$; $X \oplus X = 0$, $X \oplus \bar X = 1$, $X \oplus 1 = \bar X$.
- NAND–NAND = AND–OR; NOR–NOR = OR–AND.
```

### One-line facts that are asked again and again

```remember
- Universal gates: NAND and NOR only.
- Output 1 when all inputs are 0: NOR (and NAND, NOT, XNOR). "NOR or EX-NOR" is the usual answer pair.
- Two-way staircase switch: XOR.
- XOR of many bits: 1 for an odd number of 1s (parity).
- BCD codes 1010–1111 are invalid (e.g. 1100).
- Gray code: one bit changes at a time; K-map labels follow it.
- 4FAD (hex) = 0100 1111 1010 1101.
- $(A + B)(A + C) = A + BC$.
- 8-bit 2's complement range: −128 to +127.
```

### Traps

```watchout
- K-map order is 00, 01, **11**, 10, not 00, 01, 10, 11.
- In a POS from a K-map, a variable that is 1 over a group of zeros appears **barred**.
- Don't cares are optional: use them only to make groups bigger.
- A number of the form $1xxx$ in 2's complement is negative.
```
