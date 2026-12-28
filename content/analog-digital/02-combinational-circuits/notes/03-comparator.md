## Magnitude comparator

```definition
A **magnitude comparator** compares two binary numbers A and B and gives three outputs: $A > B$, $A = B$, $A < B$.
```

## One-bit comparator

```formula
$$(A > B) = A\bar B, \qquad (A < B) = \bar AB, \qquad (A = B) = \overline{A\oplus B} = AB + \bar A\bar B \ \text{(XNOR)}$$
```

## Two-bit comparator

For $A = A_1A_0$ and $B = B_1B_0$: compare the MSBs first; only if they are equal, compare the LSBs.

```formula
$$(A > B) = A_1\bar B_1 + (A_1\odot B_1)A_0\bar B_0$$
$$(A = B) = (A_1\odot B_1)(A_0\odot B_0)$$
($\odot$ = XNOR)
```

```example Counting A > B
:::given
2-bit A and B (each 0–3).
:::find
Number of input combinations with $A > B$.
:::idea All pairs less the equal ones, and by symmetry half of the rest.
:::step Total combinations
$4\times4 = 16$
:::step Equal pairs
4
:::step The rest split equally between A > B and A < B
$(16 - 4)/2 = 6$
:::answer
6. (Direct count: A=1 → 1, A=2 → 2, A=3 → 3.)
:::remember **A > B: (4ⁿ − 2ⁿ)/2.**
```

## Comparators in analog-to-digital conversion

An **analog comparator** (an op-amp without feedback, Op-amps chapter) gives a high output if $V_+ > V_-$ and a low output otherwise: it turns an analog voltage into **one bit**, so it is a **1-bit quantizer**.

```remember
- A **flash (parallel) ADC** of $n$ bits uses $2^n - 1$ comparators and a priority encoder: the fastest ADC.
- 3-bit flash ADC → 7 comparators; 8-bit → 255.
```

## Parity generator and checker

```remember
- **Even parity generator**: parity bit $P = A\oplus B\oplus C\oplus\cdots$ (makes the total number of 1s even).
- A parity checker XORs all received bits: 0 means no (single-bit) error for even parity.
```

## How the exam asks it

```remember
- 1-bit: $A\bar B$, $\bar AB$, XNOR.
- 2-bit: 16 combinations — 4 equal, 6 greater, 6 less.
- Analog comparator = 1-bit quantizer; flash ADC uses $2^n - 1$ comparators.
```

```watchout
- "A greater than B" for 2 bits is 6, not 10 (10 would be $A \ge B$).
```

**Typical GATE-style question:** For one-bit inputs A and B, the output A > B of a comparator is (A) A'B (B) AB' (C) A ⊕ B (D) (A ⊕ B)'. Answer: (B)
