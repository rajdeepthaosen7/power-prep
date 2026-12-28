## Combinational vs sequential

```definition
- A **combinational circuit**: the outputs depend **only on the present inputs** (no memory). Built from gates. Examples: adders, multiplexers, decoders, comparators.
- A **sequential circuit**: outputs depend on present inputs **and past history** (it has memory: flip-flops). Next chapter.
```

## Half adder

Adds two bits A and B.

```formula
| A | B | Sum S | Carry C |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
$$S = A\oplus B, \qquad C = AB$$
One XOR gate + one AND gate.
```

## Full adder

Adds three bits: A, B and a carry-in $C_{in}$ from the previous stage.

```formula
$$S = A\oplus B\oplus C_{in}, \qquad C_{out} = AB + C_{in}(A\oplus B) = AB + BC_{in} + AC_{in}$$
```

```remember
- A full adder = **two half adders + one OR gate**.
- $S = 1$ when an **odd** number of inputs are 1; $C_{out} = 1$ when **two or more** inputs are 1 (majority function).
- An $n$-bit **ripple-carry adder** chains $n$ full adders; the carry ripples through, so its delay grows with $n$. A **carry look-ahead** adder computes carries in parallel to be faster.
```

```example Full adder outputs
:::given
$A = 1$, $B = 1$, $C_{in} = 1$.
:::find
S and $C_{out}$.
:::idea Count the ones. An odd number leaves a sum bit, two or more give a carry.
:::step Count of 1s
3 (odd) → $S = 1$
:::step Two or more 1s
$C_{out} = 1$
:::answer
$S = 1$, $C_{out} = 1$ (1 + 1 + 1 = 11 in binary).
:::remember **S = odd, C = at least two.**
```

## Subtractors

```formula
Half subtractor ($A - B$): Difference $D = A\oplus B$, Borrow $B_o = \bar AB$.
Full subtractor: $D = A\oplus B\oplus B_{in}$, $B_{out} = \bar AB + \bar AB_{in} + BB_{in}$.
```

In practice subtraction is done with an adder using **2's complement**: $A - B = A + \bar B + 1$ (invert B, set the carry-in to 1).

## How the exam asks it

```remember
- Half adder: $S = A\oplus B$, $C = AB$.
- Full adder: $S = A\oplus B\oplus C_{in}$; $C_{out}$ = majority; = 2 half adders + OR.
- Subtract with 2's complement.
```

```watchout
- Half subtractor borrow is $\bar AB$, not $A\bar B$.
```

**Typical GATE-style question:** The carry output of a full adder with inputs A, B and carry-in C is (A) A ⊕ B ⊕ C (B) AB + BC + CA (C) ABC (D) A + B + C. Answer: (B)
