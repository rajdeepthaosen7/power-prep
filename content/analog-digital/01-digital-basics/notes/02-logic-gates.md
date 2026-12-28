## The basic gates

A **logic gate** gives an output 0 or 1 that depends only on its present inputs. Logic 1 is usually a high voltage (say 5 V) and logic 0 a low one (0 V).

```definition
| Gate | Expression | Output is 1 when | Truth table (A B → Y) |
|---|---|---|---|
| NOT | $Y = \bar A$ | input is 0 | 0→1, 1→0 |
| AND | $Y = AB$ | **all** inputs are 1 | 00→0, 01→0, 10→0, 11→1 |
| OR | $Y = A + B$ | **any** input is 1 | 00→0, 01→1, 10→1, 11→1 |
| NAND | $Y = \overline{AB}$ | **any** input is 0 | 00→1, 01→1, 10→1, 11→0 |
| NOR | $Y = \overline{A + B}$ | **all** inputs are 0 | 00→1, 01→0, 10→0, 11→0 |
| XOR | $Y = A\bar B + \bar AB = A \oplus B$ | inputs are **different** | 00→0, 01→1, 10→1, 11→0 |
| XNOR | $Y = AB + \bar A\bar B$ | inputs are **equal** | 00→1, 01→0, 10→0, 11→1 |
```

```remember
- The output is 1 when all inputs are 0 for: **NOT, NAND, NOR, XNOR**.
- An $n$-input gate has $2^n$ rows in its truth table.
- A staircase light controlled by two switches (either switch toggles the bulb) is an **XOR** (or XNOR) function.
- NAND state diagram: the output is 0 only for input 11.
```

## Universal gates

**NAND** and **NOR** are **universal**: any Boolean function can be built using only NAND gates (or only NOR gates).

```formula
With NAND gates:
- NOT: tie both inputs together, $\overline{AA} = \bar A$.
- AND: NAND followed by a NAND-inverter.
- OR: invert each input with a NAND, then NAND them: $\overline{\bar A\bar B} = A + B$.
- A **two-level NAND–NAND** circuit equals AND–OR: $\overline{\overline{AB}\cdot\overline{CD}} = AB + CD$.
- A two-level NOR–NOR circuit equals OR–AND.
```

## XOR: parity and special properties

```formula
- $A \oplus 0 = A$, $A \oplus 1 = \bar A$, $A \oplus A = 0$, $A \oplus \bar A = 1$.
- XOR is associative: $A \oplus B \oplus C \oplus D$ is **1 when an odd number of inputs are 1** (odd-parity detector).
- So $A + B + C + D + (A \oplus B \oplus C \oplus D)$, added as numbers, is always even: the XOR output is the **even-parity bit**.
```

```example Worked example 1: XOR of a signal with its own inverse
A signal X and its inverse $\bar X$ feed an XOR gate. Find the output.
:::given inputs $\given{X}$ and $\given{\bar X}$
:::find $Y$
:::idea XOR says 1 when its two inputs differ, and a signal always differs from its opposite.
:::step The two inputs always differ.
$X \oplus \bar X$
:::step XOR of different inputs is 1.
$Y = 1$
:::answer $\ans{Y = 1 \text{ always}}$
:::remember **X ⊕ X̄ = 1, X ⊕ X = 0.**
```

```example Worked example 2: reading a gate circuit
In a circuit, the first NAND gets P and $\bar Q$, the second NAND gets Q and R, and a three-input NAND gets the two outputs and Q. Find Z.
:::given $n_1 = \overline{P\bar Q}$, $n_2 = \overline{QR}$, $Z = \overline{n_1 \cdot Q \cdot n_2}$
:::find $Z$
:::idea Start from the last gate and move back. A NAND after NANDs is just an OR of ANDs.
:::step De Morgan on the last NAND.
$Z = \bar n_1 + \bar Q + \bar n_2$
:::step Put in $\bar n_1 = P\bar Q$ and $\bar n_2 = QR$.
$Z = P\bar Q + \bar Q + QR$
:::step $P\bar Q + \bar Q = \bar Q$ (absorption).
$Z = \bar Q + QR$
:::step $\bar Q + QR = \bar Q + R$.
$Z = \bar Q + R$
:::answer $\ans{Z = \bar Q + R}$
:::remember **De Morgan: break the bar, change the sign.** Q̄ + QR = Q̄ + R.
```

## How the exam asks it

- AND: all 1; OR: any 1; NAND: any 0; NOR: all 0; XOR: different; XNOR: equal.
- NAND and NOR are universal; NAND–NAND = AND–OR.
- XOR of many inputs = odd parity; $X \oplus \bar X = 1$.

**Typical GATE-style question:** Which gate gives output 1 only when its two inputs are different? (A) NAND (B) XNOR (C) XOR (D) NOR. Answer: (C)
