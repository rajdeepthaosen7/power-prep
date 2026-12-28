## The Karnaugh map

A **Karnaugh map** (K-map) is the truth table drawn as a grid so that **neighbouring cells differ in one variable only**. The rows and columns are therefore labelled in **Gray-code order**: 00, 01, **11**, 10. Cells on opposite edges are also neighbours (the map wraps round like a cylinder), and so are the four corners.

```definition
- 2 variables: 2 × 2 cells; 3 variables: 2 × 4; 4 variables: 4 × 4.
- Put 1 in each cell where the function is 1 (from the minterm list), 0 elsewhere, and X for a **don't care** (an input that never occurs or whose output does not matter).
- A **group** (implicant) is a rectangle of $1, 2, 4, 8, \dots$ adjacent cells, all 1 (or X).
- A **prime implicant** is a group that cannot be made any bigger. An **essential** prime implicant covers some 1 that no other prime implicant covers.
```

```formula
Reading a group: keep the variables that stay **the same** over the whole group (a variable that is 0 appears with a bar); drop those that change.
- A group of $2^k$ cells in an $n$-variable map gives a term with $n - k$ literals.
- **SOP**: group the 1s. **POS**: group the 0s; each group gives a sum term, written with the variables **complemented** compared to SOP (a variable that is 1 over the group appears with a bar).
- Don't cares are used only when they make a group bigger.
```

```remember
Rules for the simplest answer:
1. Make the groups as **large** as possible.
2. Use as **few** groups as possible.
3. Every 1 must be in at least one group; groups may overlap.
4. Start with the 1s that can be grouped in only one way (they give the essential prime implicants).
```

```example Worked example 1: a 3-variable map
Minimise $f(X, Y, Z) = \sum m(2, 3, 4, 5)$ and list its prime implicants.
:::given $\given{\sum m(2, 3, 4, 5)}$, $X$ the MSB
:::find prime implicants
:::idea Neighbours differ in one letter only, and that letter falls out.
:::step Minterms in binary.
$2 = 010,\ 3 = 011,\ 4 = 100,\ 5 = 101$
:::step Pair 2 and 3: X = 0, Y = 1 stay fixed, Z changes.
$\bar XY$
:::step Pair 4 and 5: X = 1, Y = 0 stay fixed, Z changes.
$X\bar Y$
:::step No bigger group is possible (2, 3 and 4, 5 are not neighbours of each other).
two prime implicants
:::answer $\ans{f = \bar XY + X\bar Y}$
:::remember **Pair: 1 letter gone, four: 2, eight: 3.**
```

```example Worked example 2: with a don't care
$F(A, B, C) = m_0 + m_2 + m_3 + m_5 + m_7$ with a don't care at $m_1$. Simplify.
:::given ones at 0, 2, 3, 5, 7; X at 1
:::find simplest SOP
:::idea A don't care is a joker: use it as 1 where it makes a group larger.
:::step Rows with A = 0 are 0, 1, 2, 3: all 1 or X.
group of 4: $\bar A$
:::step Rows with C = 1 are 1, 3, 5, 7: all 1 or X.
group of 4: $C$
:::step Every 1 is covered.
$\bar A + C$
:::answer $\ans{F = \bar A + C}$
Without the don't care, $m_1$ could not be used and the groups would be smaller.
:::remember **Take jokers only when they help.**
```

```example Worked example 3: a POS from the zeros
Find the minimal POS of $F(A, B, C, D) = \sum m(0, 1, 3, 7, 11)$.
:::given ones at 0, 1, 3, 7, 11
:::find minimal POS
:::idea For POS group the zeros, and write each letter the other way round.
:::step Zeros.
$2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 15$
:::step Group of zeros 4, 5, 12, 13 ($B = 1$, $C = 0$).
$(\bar B + C)$
:::step Group 8, 9, 12, 13 ($A = 1$, $C = 0$).
$(\bar A + C)$
:::step Group 12, 13, 14, 15 ($A = 1$, $B = 1$).
$(\bar A + \bar B)$
:::step Group 2, 6, 10, 14 ($C = 1$, $D = 0$).
$(\bar C + D)$
:::answer $\ans{F = (\bar B + C)(\bar A + C)(\bar A + \bar B)(\bar C + D)}$
Check: $m_7 = 0111$: $(\bar 1 + 1)(1 + 1)(1 + 0)(0 + 1) = 1$. ✓
:::remember **Zero group B = 1, C = 0 → (B̄ + C).**
```

![A 4-variable K-map: one square group and one corner group give F = BD + B'D'](fig:ad1-kmap)

## How the exam asks it

- Gray-code order 00, 01, 11, 10; edges and corners are neighbours.
- Biggest groups of 1, 2, 4, 8; fewest groups; don't cares only if they help.
- SOP from 1s; POS from 0s (complemented literals).
- Prime implicant: a group that cannot grow; essential: covers a 1 no other covers.

**Typical GATE-style question:** In a 4-variable K-map, a group of 8 adjacent 1s gives a term with (A) 3 literals (B) 2 literals (C) 1 literal (D) 0 literals. Answer: (C)
