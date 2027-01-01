## The idea: many wires, one road

Eight rooms want to speak over one telephone line. We need a switch at one end that picks **which room speaks**, and a switch at the other end that picks **which room listens**. The first is a **multiplexer**, the second a **demultiplexer**. Instead of turning them by hand, we give the number of the room in binary.

And here comes a nice surprise. The circuit that picks a wire by its number can also make **any Boolean function**. That is what GATE asks most.

## The multiplexer (data selector)

```definition
A **multiplexer (MUX)** has $2^n$ data inputs, $n$ **select lines** and one output. The binary number on the select lines says which input goes to the output.
```

![A 4-to-1 multiplexer: the select bits choose which input reaches the output](fig:ad2-mux)

### What is inside

Begin with two inputs, $I_0$ and $I_1$, and one select line $S$. We want: if $S = 0$ then $Y = I_0$, if $S = 1$ then $Y = I_1$.

An AND gate works as a door: with a 1 on one input the data passes, with a 0 the output stays 0. So give each data line its own door. Door 0 opens with $\bar S$, door 1 opens with $S$. Only one is open at a time, so an OR can join them:

$$Y = \bar SI_0 + SI_1$$

![Inside a 2-to-1 multiplexer: two AND gates are doors, and the select line opens one](fig:ad2-mux-inside)

For four inputs we need four doors, each opened by one of the four combinations of two select lines:

```formula
$$Y = \bar S_1\bar S_0I_0 + \bar S_1S_0I_1 + S_1\bar S_0I_2 + S_1S_0I_3$$
Select lines: $n = \log_2(\text{inputs})$. 4:1 needs 2, 8:1 needs 3, 16:1 needs 4.
```

**Read it:** each $I$ stands next to the minterm of its own number. Remember this sentence, the next part comes from it.

## Building bigger MUXes

Suppose we have only 2:1 MUXes and need a 16:1. Think of a knock-out tournament: 16 players, each match sends one on. First round 8 matches, then 4, 2, 1. In all $8 + 4 + 2 + 1 = 15$. In general every match throws out one player, and $N - 1$ must go. So $N - 1$ matches.

![A 4-to-1 multiplexer from three 2-to-1: the lowest select bit works in the first round](fig:ad2-mux-tree)

```remember
- $N$:1 from 2:1 MUXes: **$N - 1$**. For 16:1 it is 15.
- 16:1 from 4:1 MUXes: $4 + 1 = 5$. 64:1 from 4:1: $16 + 4 + 1 = 21$. From 8:1: $8 + 1 = 9$.
- Two 16:1 and one 2:1 make a **32:1** (5 select lines).
- The **lowest** select bit works in the first round, the highest in the final.
```

## Implementing a function with a MUX

Put the truth table of a function next to the formula of the MUX. The function is "1 at these minterms". The MUX gives "$I_k$ at minterm $k$". So connect the variables to the select lines, and tie each $I_k$ to the value that the table has in row $k$. The MUX then **looks up** the table. No simplification is needed.

```example Worked example 1: XOR with a 4:1 MUX (GATE 2015)
$S_1 = A$ (MSB), $S_0 = B$. The output must be $F = A\oplus B$. Find $I_3I_2I_1I_0$.
:::given $\given{F = A\oplus B},\ \given{S_1 = A},\ \given{S_0 = B}$
:::find $I_3I_2I_1I_0$
:::idea The MUX is a table with a pointer. Write the table on its inputs.
:::step Rows $AB = 00, 01, 10, 11$.
$F = 0, 1, 1, 0$, so $I_0 = 0$, $I_1 = 1$, $I_2 = 1$, $I_3 = 0$
:::step Write them in the order that is asked, $I_3$ first.
$0110$
:::answer $\ans{I_3I_2I_1I_0 = 0110}$
:::more **A ticket machine with four slips prepared:** the address says which one comes out.

**Wrong turns**
- 0110 here is the same forwards and backwards: with other functions the order decides.
- Select lines exchanged: rows 1 and 2 change places: here no harm, as XOR is symmetrical.

**Any function of two variables** needs only four constants: 16 functions, 16 settings: written with I₃ first: AND 1000, OR 1110, NAND 0111, NOR 0001: always say which end comes first.

**The same with a 2:1 MUX:** select A: I₀ = B, I₁ = B̄: one inverter more, one MUX smaller.

**An FPGA** consists of such tables: a "look-up table" with 4 or 6 select inputs: the program writes the constants. So this example is modern hardware in small.

**Formula:** F = S̄₁S̄₀I₀ + S̄₁S₀I₁ + S₁S̄₀I₂ + S₁S₀I₃.
:::remember **$I_k$ = value of F in row k. Watch the order of writing.**
```

```example Worked example 2: another table (GATE 2024)
$F = X\bar Y + \bar X$, $S_1 = X$, $S_0 = Y$. Inputs 0, 1, 2, 3 are called P, Q, R, S. Find PQRS.
:::given $\given{F = X\bar Y + \bar X}$
:::find PQRS
:::idea Go through the four rows.
:::step $X = 0$: $\bar X = 1$, so $F = 1$ for both values of $Y$.
$P = 1$, $Q = 1$
:::step $X = 1$: $F = \bar Y$.
$Y = 0$ gives $R = 1$; $Y = 1$ gives $S = 0$
:::answer $\ans{PQRS = 1110}$. The function is NAND.
:::more **"Not both":** only when X and Y are both 1 the answer is no.

**Wrong turns**
- XȲ + X̄ thought to be only XȲ's rows: 10.
- PQRS read from the bottom: 0111.

**Simplify first:** X̄ + XȲ = X̄ + Ȳ = NAND(X, Y) ✓: rule A + ĀB = A + B: then the table is clear at once: 1, 1, 1, 0.

**Check with one row:** X = 1, Y = 1: X̄ = 0, XȲ = 0: 0 ✓.

**If the select lines were exchanged** (S₁ = Y): rows 01 and 10 change: both 1: the same: NAND is symmetrical. With F = XȲ it would not be.

**Backwards:** a MUX with P, Q, R, S = 1, 0, 0, 1: XNOR; 0, 0, 0, 1: AND; 1, 0, 0, 0: NOR.

**Why does GATE ask it?** One mark for reading the row order: the danger lies in haste, not in knowledge.
:::remember **P is row 00, S is row 11.**
```

### One variable more than the select lines

A 3-variable function has 8 rows. Must we use an 8:1 MUX? No. Put two variables on the select lines. Each data input then stands for **two** rows, which differ only in the third variable, say $C$. In these two rows $F$ can be:

| F for C = 0 | F for C = 1 | give the input |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 0 | 1 | $C$ |
| 1 | 0 | $\bar C$ |

There is no other case. So **a $2^n$:1 MUX makes any function of $n + 1$ variables**, with at most one inverter.

![Three variables on a 4-to-1 multiplexer: every input stands for two rows of the table](fig:ad2-shannon)

```example Worked example 3: sum of a full adder on a 4:1 MUX (GATE 2003)
$P$ and $Q$ are on the select lines. The data inputs may be 0, 1, $C_{in}$ or $\bar C_{in}$. Make $S = P\oplus Q\oplus C_{in}$.
:::given $\given{S = P\oplus Q\oplus C_{in}},\ \given{S_1 = P,\ S_0 = Q}$
:::find $I_0, I_1, I_2, I_3$
:::idea Fix $P$ and $Q$. What is left of the XOR is either $C_{in}$ or its opposite.
:::step $PQ = 00$ or $11$: $P\oplus Q = 0$, and $0\oplus C_{in} = C_{in}$.
$I_0 = I_3 = C_{in}$
:::step $PQ = 01$ or $10$: $P\oplus Q = 1$, and $1\oplus C_{in} = \bar C_{in}$.
$I_1 = I_2 = \bar C_{in}$
:::answer $\ans{I_0 = C_{in},\ I_1 = \bar C_{in},\ I_2 = \bar C_{in},\ I_3 = C_{in}}$
:::more **Fix two of the three switches:** the third then rules alone, straight or crossed.

**Wrong turns**
- I₃ = C̄: "1 and 1 make 1".
- Constants 0 and 1: these come only if C has no influence.

**The carry with the same MUX:** PQ = 00: 0; 01: C; 10: C; 11: 1. So two 4:1 MUX and one inverter make a full adder: a classical question.

**General idea:** n + 1 variables with n select lines: the last variable goes to the data inputs: each is 0, 1, C or C̄: no more possibilities. So a 4:1 MUX (and one inverter) can do **every** function of three variables; an 8:1 of four.

**Which variables on the select lines?** Free to choose: a clever choice saves the inverter or gates.

**From minterms:** Σ(1, 2, 4, 7): pairs (0,1): only odd: C; (2,3): only even: C̄; (4,5): C̄; (6,7): C ✓: the quick way: next examples use it.
:::remember **Fix the select variables, and simplify what is left.**
```

```example Worked example 4: back from the MUX to the function (GATE 2006)
A 4:1 MUX has $S_1 = B$, $S_0 = C$ and inputs $I_0 = A$, $I_1 = \bar A$, $I_2 = 1$, $I_3 = 0$. Find $F(A, B, C)$ in minterms.
:::given $\given{S_1 = B,\ S_0 = C},\ \given{I = A, \bar A, 1, 0}$
:::find $F = \Sigma(\ldots)$
:::idea Each input gives the rows where $B, C$ are fixed. Then ask which $A$ makes a 1. Remember that $A$ is the MSB of the row number.
:::step $I_0$: $BC = 00$, $F = 1$ if $A = 1$.
$100 = 4$
:::step $I_1$: $BC = 01$, $F = 1$ if $A = 0$.
$001 = 1$
:::step $I_2$: $BC = 10$, always 1.
$010 = 2$ and $110 = 6$
:::answer $\ans{F = \Sigma(1, 2, 4, 6)}$
:::more **A lock with a turned label:** the digits stand in another order than on the door.

**Wrong turns**
- A, B on the select lines by habit: a wrong list, but it stands in the options.
- I₁ = Ā: row 001 ✓ not 101.
- MSB forgotten.

**Table with A outside**

| BC | input | A = 0 | A = 1 |
|---|---|---|---|
| 00 | A | 0 | 4 ✓ |
| 01 | Ā | 1 ✓ | 5 |
| 10 | 1 | 2 ✓ | 6 ✓ |
| 11 | 0 | 3 | 7 |

Tick and read off ✓.

**As algebra:** F = A·B̄C̄ + Ā·B̄C + BC̄. Simplify: AB̄C̄ + BC̄ = C̄(A + B): F = AC̄ + BC̄ + ĀB̄C.

**Number pattern:** column distance 4, as A has the weight 4. If B were the free variable, the distance would be 2; for C: 1: neighbours.

**Test:** A = 1, B = 1, C = 0: I₂ = 1 ✓ minterm 6.
:::remember **The select lines here are B and C, not A and B. Always look which variables sit there.**
```

```example Worked example 5: four variables on an 8:1 MUX (GATE 2015)
$f(A,B,C,D) = \Pi(1, 5, 12, 15)$, with $ABC$ on the select lines $S_2S_1S_0$. Find the eight inputs.
:::given $\given{f = \Pi(1,5,12,15)}$: it is **0** in rows 1, 5, 12, 15 and 1 in all others
:::find $I_0 \ldots I_7$
:::idea Input $I_k$ stands for rows $2k$ ($D = 0$) and $2k + 1$ ($D = 1$). Look only at the pairs that contain a zero.
:::step Row 1 is the $D = 1$ row of $I_0$. Row 5 is the $D = 1$ row of $I_2$.
$I_0 = \bar D$, $I_2 = \bar D$
:::step Row 12 is the $D = 0$ row of $I_6$.
$I_6 = D$
:::step Row 15 is the $D = 1$ row of $I_7$.
$I_7 = \bar D$
:::answer $\ans{I_0\ldots I_7 = \bar D, 1, \bar D, 1, 1, 1, D, \bar D}$
:::more **Sixteen seats in eight double benches:** look only at the benches with an empty seat.

**Wrong turns**
- Π read as Σ: everything inverted: D, 0, D, 0, 0, 0, D̄, D.
- I₆: row 12 = 1100: D = 0 is zero: so F = D ✓; easily exchanged with I₇.

**Quick table:** bench k: rows 2k, 2k + 1: values (even, odd): (1,1) → 1; (0,0) → 0; (0,1) → D; (1,0) → D̄.

**Check I₇:** row 14: 1, row 15: 0: D̄ ✓.

**With a 16:1 MUX** no thinking is needed: just the 16 values. With a 4:1 MUX (AB on select) the data inputs are functions of C and D: AB = 00: zero only at 01: C + D̄; 01: the same: C + D̄; 10: 1; 11: zeros at 00 and 11: C⊕D: so a 4:1 MUX with a few gates does it as well.

**From Π to Σ:** the other twelve numbers: Σ(0, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14).
:::remember **Rows $2k$ and $2k + 1$ belong to $I_k$. With Π you are given the zeros.**
```

```remember
A 2:1 MUX can make every gate, so it is **universal**: NOT ($I_0 = 1$, $I_1 = 0$), AND ($I_0 = 0$, $I_1 = B$), OR ($I_0 = B$, $I_1 = 1$), XOR ($I_0 = B$, $I_1 = \bar B$), each with $S = A$.
```

## Demultiplexer

```definition
A **demultiplexer (DEMUX)** does the reverse: one input is sent to **one of $2^n$ outputs**, chosen by $n$ select lines. A 1:16 DEMUX needs 4 select lines.
```

It has the same doors, but now one input goes to all of them, and there is no OR at the end: $Y_0 = \bar S_1\bar S_0D$, $Y_1 = \bar S_1S_0D$ and so on. All outputs that are not chosen stay 0.

## Decoder and encoder

### Decoder: from a number to one wire

Take the DEMUX and tie its data input to 1. Then exactly one output is 1, the one whose number is on the inputs. This is a **decoder**. It turns the number 101 into "wire 5 is on". A computer uses it to pick one memory chip out of many.

```definition
- **Decoder** ($n$ to $2^n$): for each input code exactly one output is active. A 3-to-8 decoder has 3 inputs and 8 outputs.
- With an **enable** input it can also work as a DEMUX: use the enable as the data input.
```

Look at one output: $Y_5$ is 1 only for $ABC = 101$. So $Y_5 = A\bar BC$. **Each output is one minterm.** A sum of minterms is any function we like, so

$$\text{decoder} + \text{OR gate} = \text{any function}$$

One decoder can serve several functions at once: a full adder needs one 3-to-8 decoder and two OR gates, on outputs 1, 2, 4, 7 and on 3, 5, 6, 7.

![A full adder from one decoder: join the minterms of S and of the carry](fig:ad2-decoder)

**Active-low decoders.** Many chips (74138) give a **0** at the chosen output and 1 at the others. So the outputs are $\bar m_0, \bar m_1, \ldots$ Then:

- a **NAND** gate on them gives $\overline{\bar m_1\bar m_2} = m_1 + m_2$: a sum of minterms,
- an **AND** gate gives $\bar m_1\bar m_2$: the function is **0** at these rows and 1 at all others.

```example Worked example 6: active-low decoder (GATE 2008 idea)
Outputs 0, 2 and 4 of an active-low 3-to-8 decoder (inputs $A, B, C$, $A$ is MSB) go to an AND gate. Find $F$ in simplest form.
:::given $\given{\text{outputs } 0, 2, 4},\ \given{\text{active low}},\ \given{\text{AND gate}}$
:::find $F$
:::idea The AND falls to 0 as soon as one of its inputs is 0. That happens in rows 0, 2, 4. So these are the **zeros** of $F$.
:::step Write the zeros.
$F = \Pi(0, 2, 4)$, rows 000, 010, 100
:::step Join 000 with 010: $A = 0$, $C = 0$ stay.
factor $(A + C)$
:::step Join 000 with 100: $B = 0$, $C = 0$ stay.
factor $(B + C)$
:::answer $\ans{F = (A + C)(B + C)}$, the same as $AB + C$
:::more **A row of lamps that are all on; the chosen one goes out.** AND asks "are all three still on?"

**Wrong turns**
- Σ(0, 2, 4): treated as active high with OR.
- F = (A + C̄)(B + C̄): in a sum a variable appears plain if it is **0** in the zero row.
- Other outputs (1, 3, 5, 6, 7) forgotten: there all three lines are 1: F = 1 ✓.

**Four combinations**

| outputs | gate | the listed rows are |
|---|---|---|
| active high | OR | ones |
| active high | NOR | zeros |
| active low | NAND | ones |
| active low | AND | zeros |

**Check AB + C:** row 6 (110): 1 ✓; row 4 (100): 0 ✓; row 1: 1 ✓.

**Address decoding** in the 8085 uses such chips (74138): the selected output goes low and switches on one memory chip: chapter on memory: the same reading "which address makes this line 0?".

**Enable not active:** all outputs 1: F = 1 always.
:::remember **Active low + NAND: ones. Active low + AND: zeros.**
```

**Bigger decoders.** To make a 4-to-16 from two 3-to-8, give the three low bits to both, and use the highest bit to enable the first one or the second one. For a 6-to-64 from 3-to-8 decoders: 8 at the end and 1 to choose among them, 9 in all.

### Encoder: from one wire to a number
<!-- gate: skip -->

```definition
- **Encoder** ($2^n$ to $n$): the reverse of a decoder. It gives the number of the input that is active. Example: a keypad, one key down, and its number comes out.
- **Priority encoder:** if several inputs are active, it gives the number of the **highest** one.
```

The plain encoder has a limitation. Press keys 1 and 2 together and it gives $01$ OR $10 = 11$, that is key 3, which nobody pressed. The priority encoder solves this: the highest key wins and the lower ones are ignored. It is used in flash ADCs and for interrupts in a processor.

## The reason behind each result

```remember
- **AND is a door:** 1 opens it, 0 closes it.
- **$n = \log_2N$ select lines:** $n$ bits can name $2^n$ inputs.
- **$N - 1$ small MUXes:** each one removes one input.
- **MUX makes any function:** it looks up the truth table.
- **$n + 1$ variables:** the two rows of one input can only be 0, 1, $C$ or $\bar C$.
- **Decoder + OR makes any function:** its outputs are the minterms.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Select lines of a $2^n$:1 MUX: $n$. A 16:1 needs 4.
- 16:1 from 2:1 MUXes: 15.
- Two 16:1 and one 2:1: a 32:1.
- MUX = data selector, DEMUX = data distributor.
```

### What GATE asks

```remember
- The data inputs for a given function, or the function for given inputs.
- A function with one variable more than the select lines.
- Decoder with active-low outputs and an AND or NAND gate.
- A MUX driven by a counter: read the output as a list over time.
```

```watchout
- Read carefully which variable is the MSB of the select lines. $I_3$ belongs to 11.
- $\Sigma$ lists the ones, $\Pi$ lists the zeros.
```

**Typical GATE-style question:** The number of select lines needed for a 16-to-1 multiplexer is (A) 2 (B) 4 (C) 8 (D) 16. Answer: (B)
