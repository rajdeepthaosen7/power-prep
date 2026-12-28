## Laws of Boolean algebra

Variables take only the values 0 and 1. "+" means OR, "·" (or nothing) means AND, a bar means NOT.

```formula
| Law | AND form | OR form |
|---|---|---|
| Identity | $A \cdot 1 = A$ | $A + 0 = A$ |
| Null | $A \cdot 0 = 0$ | $A + 1 = 1$ |
| Idempotent | $AA = A$ | $A + A = A$ |
| Complement | $A\bar A = 0$ | $A + \bar A = 1$ |
| Involution | $\bar{\bar A} = A$ | |
| Commutative, associative | $AB = BA$ | $A + B = B + A$ |
| Distributive | $A(B + C) = AB + AC$ | $A + BC = (A + B)(A + C)$ |
| Absorption | $A(A + B) = A$ | $A + AB = A$ |
| Redundant literal | $A(\bar A + B) = AB$ | $A + \bar AB = A + B$ |
| **De Morgan** | $\overline{AB} = \bar A + \bar B$ | $\overline{A + B} = \bar A\bar B$ |
| **Consensus** | $AB + \bar AC + BC = AB + \bar AC$ | $(A + B)(\bar A + C)(B + C) = (A + B)(\bar A + C)$ |
```

```remember
- De Morgan in words: break the bar and change the sign (AND ↔ OR).
- The second distributive law $A + BC = (A + B)(A + C)$ has no counterpart in ordinary algebra: it is often asked.
- Consensus: in $XY + \bar XZ + YZ$ the term $YZ$ (made from the two others by dropping $X$) is redundant.
```

```example Worked example 1: consensus
Simplify $AB + A\bar C + BC$.
:::given $AB + A\bar C + BC$
:::find simplest form
:::idea Two terms with C and C̄ already cover the term without C. So it is not needed.
:::step The terms $A\bar C$ and $BC$ contain $\bar C$ and $C$; their consensus is $A \cdot B$.
$AB$ is the consensus term
:::step A consensus term is redundant.
$A\bar C + BC$
:::answer $\ans{BC + A\bar C}$
Check $A = 1, B = 1, C = 0$: original $1 + 1 + 0 = 1$; result $0 + 1 = 1$. ✓
:::remember **Consensus: XY + X̄Z + YZ = XY + X̄Z.**
```

```example Worked example 2: multiply out and cancel
Simplify $Y = (\bar ABC + D)(\bar AD + \bar B\bar C)$.
:::given $(\bar ABC + D)(\bar AD + \bar B\bar C)$
:::find simplest form
:::idea Multiply out like school algebra; then drop zeros (A·Ā) and what lies inside a larger term.
:::step First × first.
$\bar ABC \cdot \bar AD = \bar ABCD$
:::step First × second.
$\bar ABC \cdot \bar B\bar C = 0$ (contains $B\bar B$)
:::step Second × first.
$D \cdot \bar AD = \bar AD$
:::step Second × second.
$D\bar B\bar C$
:::step Add.
$\bar ABCD + \bar AD + \bar B\bar CD$
:::step $\bar ABCD$ is absorbed by $\bar AD$.
$\bar AD + \bar B\bar CD$
:::answer $\ans{Y = \bar AD + \bar B\bar CD}$
:::remember **X + XY = X.**
```

## Canonical forms: minterms and maxterms

```definition
- **Minterm** $m_i$: a product (AND) term containing every variable once, true for exactly one input combination. With $A$ as MSB, $m_5$ for $ABC = 101$ is $A\bar BC$ (a 0 bit gets a bar).
- **Maxterm** $M_i$: a sum (OR) term containing every variable once, **false** for exactly one combination. $M_5$ for 101 is $\bar A + B + \bar C$ (a 1 bit gets a bar).
- **SOP** (sum of products): $F = \sum m(\dots)$ lists the rows where $F = 1$.
- **POS** (product of sums): $F = \prod M(\dots)$ lists the rows where $F = 0$.
- The same function: $\sum m(\text{ones}) = \prod M(\text{zeros})$; the two lists together contain every row once.
- $\overline{m_i} = M_i$.
```

```example Worked example 3: SOP to POS
$F = ABC + \bar A\bar BC + A\bar BC + \bar ABC + \bar A\bar B\bar C$. Write F as a product of maxterms.
:::given five minterms of A, B, C
:::find POS
:::idea Where is F zero? These rows make the maxterms, with every sign turned.
:::step Minterm numbers ($A$ MSB).
$ABC = 7,\ \bar A\bar BC = 1,\ A\bar BC = 5,\ \bar ABC = 3,\ \bar A\bar B\bar C = 0$
:::step Missing rows (where F = 0).
$2, 4, 6$
:::step Maxterms: $M_2 = (A + \bar B + C)$, $M_4 = (\bar A + B + C)$, $M_6 = (\bar A + \bar B + C)$.
$F = (A + \bar B + C)(\bar A + B + C)(\bar A + \bar B + C)$
:::answer $\ans{F = \prod M(2, 4, 6)}$
:::remember **SOP: ones. POS: the missing numbers.**
```

## How the exam asks it

- De Morgan, absorption, $A + \bar AB = A + B$, $A + BC = (A + B)(A + C)$, consensus.
- Minterm: product true for one row; maxterm: sum false for one row.
- $\sum m(\text{ones}) = \prod M(\text{zeros})$.

**Typical GATE-style question:** The expression A + A'B simplifies to (A) A (B) B (C) A + B (D) AB. Answer: (C)
