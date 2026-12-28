## The multiplexer (data selector)

```definition
A **multiplexer (MUX)** has $2^n$ data inputs, $n$ **select lines** and one output. The binary number on the select lines chooses which input reaches the output. Think of it as a rotary switch controlled by bits.
```

```formula
4:1 MUX with select lines $S_1$ (MSB), $S_0$:
$$Y = \bar S_1\bar S_0I_0 + \bar S_1S_0I_1 + S_1\bar S_0I_2 + S_1S_0I_3$$
Select lines needed: $n = \log_2(\text{number of inputs})$ — 4:1 → 2, 8:1 → 3, 16:1 → 4.
```

![A 4-to-1 multiplexer: the select bits choose which input reaches the output](fig:ad2-mux)

## Building bigger MUXes

```remember
- With 2:1 MUXes, an $N$:1 MUX needs $N - 1$ of them (a tree): 16:1 → 8 + 4 + 2 + 1 = **15**.
- Two 16:1 MUXes + one 2:1 MUX (driven by a fifth select bit) = a **32:1** MUX.
- With 4:1 MUXes, a 16:1 needs 4 + 1 = 5.
```

## Implementing a function with a MUX

Any Boolean function of $n$ variables can be made with a $2^n$:1 MUX: put the variables on the select lines and the **truth table output** on the data inputs.

```example XOR with a 4:1 MUX
:::given
$F = A\oplus B$; $S_1 = A$ (MSB), $S_0 = B$.
:::find
$I_3I_2I_1I_0$.
:::idea A MUX is a table with a pointer: put the truth table on its inputs.
:::step $AB = 00$ → $F = 0$
$I_0 = 0$
:::step $AB = 01$ → 1
$I_1 = 1$
:::step $AB = 10$ → 1
$I_2 = 1$
:::step $AB = 11$ → 0
$I_3 = 0$
:::answer
$I_3I_2I_1I_0 = 0110$.
:::remember **I_n = value of F in row n.** Mind the order asked.
```

```example Another function
:::given
$F = X\bar Y + \bar X$; $S_1 = X$, $S_0 = Y$; inputs 0–3 are P, Q, R, S.
:::find
PQRS.
:::idea Go through the four rows and write down F.
:::step $XY = 00$: $F = 0 + 1$
$P = 1$
:::step $XY = 01$: $F = 0 + 1$
$Q = 1$
:::step $XY = 10$: $F = 1 + 0$
$R = 1$
:::step $XY = 11$: $F = 0 + 0$
$S = 0$
:::answer
PQRS = 1110 (the function is NAND).
:::remember **First input = row 00.**
```

A function of $n + 1$ variables can also fit a $2^n$:1 MUX: use $n$ variables as selects, and feed each data input with 0, 1, the last variable, or its complement.

## Demultiplexer

```definition
A **demultiplexer (DEMUX)** does the reverse: one input is sent to **one of $2^n$ outputs** chosen by $n$ select lines. A 1:16 DEMUX needs 4 select lines.
```

## Decoder and encoder

```definition
- **Decoder** ($n$-to-$2^n$): exactly one of $2^n$ outputs is active for each input code. A 3-to-8 decoder has 3 inputs, 8 outputs. Each output is one **minterm**, so a decoder + OR gate can make any function.
- A decoder with an enable input works as a DEMUX.
- **Encoder** ($2^n$-to-$n$): the reverse; gives the binary code of the one active input. A **priority encoder** gives the code of the highest-priority active input when several are active.
```

## How the exam asks it

```remember
- $2^n$:1 MUX ↔ $n$ select lines.
- $N$:1 from 2:1 MUXes: $N - 1$ needed.
- Function → MUX: truth table on the data inputs.
- Decoder outputs are minterms.
```

```watchout
- Read the MSB/LSB of the select lines carefully; $I_3$ corresponds to "11".
```

**Typical GATE-style question:** The number of select lines needed for a 16-to-1 multiplexer is (A) 2 (B) 4 (C) 8 (D) 16. Answer: (B)
