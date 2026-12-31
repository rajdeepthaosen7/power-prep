## The whole chapter on one page

### The chain of ideas

1. Write the table, read the gates: that gives the **half adder**. It has no place for a carry, so we make the **full adder**.
2. Copy it in a row: **ripple adder**. It waits for the carry, so we calculate the carry ahead: **look-ahead**.
3. AND gates as doors, opened by a number: **multiplexer**. The same doors turned round: **demultiplexer**. With a fixed 1 at the input: **decoder**.
4. A MUX looks up a truth table and a decoder gives minterms. So both can make **any function**.
5. XNOR asks "equal?", XOR asks "odd?": **comparator** and **parity**.

![The blocks of this chapter and how one leads to the next](fig:ad2-map)

### Formulas

```formula
- Half adder: $S = A\oplus B$, $C = AB$. Half subtractor: $D = A\oplus B$, $B_o = \bar AB$.
- Full adder: $S = A\oplus B\oplus C_{in} = \Sigma(1,2,4,7)$; $C_{out} = AB + BC_{in} + AC_{in} = \Sigma(3,5,6,7)$.
- Ripple adder: $t = (n - 1)t_c + t_s$. Look-ahead: $C_{i+1} = G_i + P_iC_i$, $G = AB$, $P = A\oplus B$.
- Subtract: $A + \bar B + 1$.
- MUX: $Y = \sum m_kI_k$; $\log_2N$ select lines; $N - 1$ of 2:1 for $N$:1.
- Comparator: $A > B$ in $(4^n - 2^n)/2$ rows. Flash ADC: $2^n - 1$ comparators.
- Even parity bit: XOR of all data bits. Gray: $G_i = B_{i+1}\oplus B_i$.
```

### Facts that are asked again and again

```remember
- Full adder = 2 half adders + 1 OR; 9 NAND gates.
- A $2^n$:1 MUX makes any function of $n + 1$ variables (with one inverter).
- Decoder + OR: any function. Active-low decoder + NAND: sum of minterms. Active-low + AND: the listed rows are zeros.
- A 2:1 MUX is universal.
- Priority encoder: the highest active input wins.
- Analog comparator = 1-bit quantizer.
```

### Traps

```watchout
- Borrow is $\bar AB$, not $A\bar B$.
- Which variable is the MSB of the select lines?
- $\Sigma$ = ones, $\Pi$ = zeros.
- Inputs asked as $I_3I_2I_1I_0$ are written with $I_3$ first.
- 2-bit comparator: $A > B$ is 6, $A \ge B$ is 10.
```
