## The idea: teach gates to add

Chapter 1 gave us gates, and binary numbers. Now we join the two and make a circuit that **adds**. You already know how: you add on paper column by column, from the right, and you carry. A circuit does exactly the same. So we need one small circuit for one column, and then we copy it as often as there are columns.

This way of working is the whole chapter: **write what you want as a truth table, read the gates from it, then build big things from small blocks.**

## Combinational vs sequential

```definition
- **Combinational circuit:** the output depends **only on the inputs now**. It has no memory. Examples: adders, multiplexers, decoders, comparators.
- **Sequential circuit:** the output depends on the inputs **and on what happened before**. It has memory (flip-flops). That is the next chapter.
```

A lamp with a plain switch is combinational: look at the switch, and you know the lamp. A lamp with a push button (press: on, press again: off) is sequential: to know what the next press does, you must know the state now.

## Half adder

Take the simplest column: two bits, $A$ and $B$. There are only four cases. Do them on paper: $0+0=0$, $0+1=1$, $1+0=1$, and $1+1=2$, which is written $10$: put down 0, carry 1.

| A | B | Carry C | Sum S |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

Now read the columns. The sum is 1 when the inputs are **different**: that is XOR. The carry is 1 when **both** are 1: that is AND.

```formula
$$S = A\oplus B, \qquad C = AB$$
One XOR gate and one AND gate.
```

![A half adder: XOR makes the sum, AND makes the carry](fig:ad2-half)

**Its limitation:** it has no place for a carry that comes from the column on its right. So it can only be used for the last column. That is why it is called "half".

## Full adder

A real column has three bits to add: $A$, $B$, and the carry $C_{in}$ from the right. The total can be 0, 1, 2 or 3.

- The **sum bit** is 1 when the total is 1 or 3, that is when the number of ones is **odd**. XOR of three bits says exactly this.
- The **carry** is 1 when the total is 2 or 3, that is when **at least two** inputs are 1. This is a **majority vote** of three.

```formula
$$S = A\oplus B\oplus C_{in}$$
$$C_{out} = AB + BC_{in} + AC_{in}$$
$$C_{out} = AB + C_{in}(A\oplus B)$$
```

**Why are the two forms of the carry the same?** The second says: a carry comes out if this column makes one itself ($A$ and $B$ both 1), or if it passes on the one that came in (exactly one of $A$, $B$ is 1, and $C_{in}$ is 1). The case "all three are 1" is already in $AB$. So nothing is missing.

### Two half adders and an OR

Add three numbers as you would in your head: first $A + B$, then add $C_{in}$ to the result.

1. The first half adder gives $A\oplus B$ and the carry $AB$.
2. The second adds $C_{in}$: it gives $S = A\oplus B\oplus C_{in}$ and the carry $C_{in}(A\oplus B)$.
3. Can both carries be 1 together? If the first carry is 1, then $A = B = 1$, so $A\oplus B = 0$, and the second carry is 0. So never both. A simple OR joins them.

![A full adder is two half adders and one OR gate](fig:ad2-full)

```remember
- Full adder = **2 half adders + 1 OR gate**.
- $S = 1$: an **odd** number of ones. $C_{out} = 1$: **two or more** ones.
- With NAND gates only: half adder 5, full adder 9.
```

```example Worked example 1: read a full adder
$A = 1$, $B = 1$, $C_{in} = 1$. Find the outputs.
:::given $\given{A = B = C_{in} = 1}$
:::find $S$, $C_{out}$
:::idea Don't use the formulas. Count the ones.
:::step The number of ones is 3, which is odd.
$S = 1$
:::step It is two or more.
$C_{out} = 1$
:::answer $\ans{C_{out}S = 11}$, which is 3 in binary. Correct: $1 + 1 + 1 = 3$.
:::more **Count coins:** three coins of 1: write 1, carry 1 (= 2).

**Wrong turns**
- S = 0: "1 + 1 = 0" and the third 1 forgotten.
- C = 0 since A⊕B = 0: the first half adder already gives a carry.
- Reading S first: 11 looks the same; with 1, 0 the order matters: C is the left digit.

**All cases in one line:** number of ones 0, 1, 2, 3 → CS = 00, 01, 10, 11: so a full adder is a **counter of ones**: three inputs of equal rights: they can be exchanged freely.

**Use:** seven bits' ones counted by four full adders: 3 + 3 + 1: a "3 to 2 compressor": the heart of fast multipliers.

**From half adders:** two half adders + one OR ✓: also XOR would do instead of the OR, as both carries never come together: asked in GATE.

**Number of NAND gates:** full adder 9, half adder 5.
:::remember **S = odd. C = at least two. Together $C_{out}S$ is just the count of ones.**
```

```example Worked example 2: the sum of a full adder in minterms (GATE type)
Write $S$ and $C_{out}$ as lists of minterms of $A, B, C_{in}$.
:::given $\given{S = A\oplus B\oplus C_{in}},\ \given{C_{out} = \text{majority}}$
:::find $\Sigma$ form
:::idea Go through the numbers 0 to 7 and count the ones in each.
:::step Odd number of ones: 001, 010, 100, 111.
$S = \Sigma(1, 2, 4, 7)$
:::step Two or more ones: 011, 101, 110, 111.
$C_{out} = \Sigma(3, 5, 6, 7)$
:::answer $\ans{S = \Sigma(1,2,4,7),\quad C_{out} = \Sigma(3,5,6,7)}$
:::more **Two lists that together show 1 to 7,** with only 7 in both.

**Wrong turns**
- S = Σ(1, 2, 4): 7 forgotten.
- C with 3 = 011 ✓, 5 = 101 ✓, 6 = 110 ✓: do not mix with 4 = 100.

**In simplest form:** C = AB + BC + CA; S cannot be simplified: a chessboard in the K-map: XOR never joins.

**Self-dual:** invert all inputs: both outputs invert: S: 1, 2, 4, 7 ↔ 6, 5, 3, 0 ✓. A nice test, and useful: an adder made for active-high signals works for active-low too.

**With a decoder:** OR of the outputs 1, 2, 4, 7 and OR of 3, 5, 6, 7: a full adder with one 3-to-8 decoder and two ORs.

**Subtractor:** difference: the **same** list as S; borrow (A − B − C): Σ(1, 2, 3, 7): compare: only the carry differs: it is Ā instead of A: majority of Ā, B, C.
:::remember **These two lists come again and again: with decoders, with multiplexers, with K-maps.**
```

## Adding whole numbers

### Ripple carry adder

Put $n$ full adders in a row. The carry out of each goes to the next on the left, just as on paper.

![Four full adders in a row: the carry runs from right to left](fig:ad2-ripple)

It works, but it is slow. The last adder cannot finish until the carry from the one before arrives, and that one waits for the one before it. The carry **ripples** through like a message passed along a queue.

If each stage needs $t_c$ to make its carry and $t_s$ to make its sum, the last sum is ready after

$$t = (n - 1)t_c + t_s$$

The carry passes through $n - 1$ stages, and then the last stage makes its sum.

```example Worked example 3: how long does the addition take? (GATE type)
In a full adder the carry takes 12 ns and the sum 15 ns. Four of them make a 4-bit ripple adder. How many additions per second are possible?
:::given $\given{t_c = 12\ \text{ns}},\ \given{t_s = 15\ \text{ns}},\ \given{n = 4}$
:::find the rate
:::idea Follow the slowest road: the carry runs through three stages, then the last stage makes the sum or its own carry, whichever is later.
:::step Carry into the last stage.
$3\times12 = 36$ ns
:::step The last sum. It is later than the last carry (48 ns).
$36 + 15 = 51$ ns
:::step One addition every 51 ns.
$1/(51\times10^{-9}) = 19.6\times10^6$
:::answer $\ans{\approx 19.6\times10^6\ \text{additions per second}}$
:::more **A bucket chain:** the last one can pour only when the bucket has come through all hands.

**Wrong turns**
- 4 × 15 = 60: sums do not wait for each other.
- 4 × 12 = 48: last sum forgotten.
- 1/51 ns = 19.6 k: units.

**Critical path:** draw it in red from A₀ to S₃.

**For 32 bits:** 31 × 12 + 15 = 387 ns: 2.6 million per second: too slow: therefore **carry look-ahead**: carries from generate G = AB and propagate P = A⊕B: C₁ = G₀ + P₀C₀, C₂ = G₁ + P₁G₀ + P₁P₀C₀: two gate levels for every carry, at the cost of wide gates.

**The first stage** without carry-in can be a half adder: then a different time is given.

**Worst input:** 1111 + 0001: the carry runs through all; 0101 + 1010: none runs: the delay depends on the numbers, but the clock must wait for the worst.

**Pipelining:** a result every 15 ns, though each one still takes 51.
:::remember **$(n-1)$ carries, then the larger of $t_s$ and $t_c$.**
```

### Carry look-ahead: don't wait, calculate
<!-- exam: gate -->

The limitation of the ripple adder is waiting. Can we know the carry early? Look at one column. There are only two ways to get a carry out:

- the column **generates** one: $G_i = A_iB_i$,
- or it **propagates** the one that came: $P_i = A_i\oplus B_i$ and $C_i = 1$.

So $C_{i+1} = G_i + P_iC_i$. Now put each into the next:

$$C_1 = G_0 + P_0C_0$$
$$C_2 = G_1 + P_1C_1 = G_1 + P_1G_0 + P_1P_0C_0$$

$C_2$ now needs only $G$, $P$ and $C_0$. All of these are ready at the start. So every carry can be made in two gate levels at the same time, and nobody waits. This is the **carry look-ahead adder**. The price is more and larger gates, so it is done in groups of 4 bits.

## Subtractors

You can make a subtractor in the same way as an adder, from its table. For $A - B$: if $A = 0$ and $B = 1$, we must borrow.

```formula
Half subtractor: $D = A\oplus B$, borrow $B_o = \bar AB$.
Full subtractor: $D = A\oplus B\oplus B_{in}$, $B_{out} = \bar AB + \bar AB_{in} + BB_{in}$.
```

The difference is the same as the sum, because in one bit $+1$ and $-1$ do the same thing: they flip it. Only the borrow is different: it is needed when what we take away ($B$, $B_{in}$) is more than what we have ($A$). So it is a majority vote of $\bar A$, $B$ and $B_{in}$.

### One circuit for both

Nobody builds separate subtractors. In Chapter 1 we saw that $A - B = A + \bar B + 1$ (2's complement). So the same adder can subtract, if we can **invert $B$** and **add 1**.

XOR can do the first: $B\oplus0 = B$ and $B\oplus1 = \bar B$. So XOR is an inverter with a switch. Connect a control line $M$ to all these XOR gates and also to the first carry input.

![M = 0: the adder gets B. M = 1: it gets NOT B and a carry of 1, so it subtracts](fig:ad2-addsub)

- $M = 0$: $A + B + 0$. It adds.
- $M = 1$: $A + \bar B + 1 = A - B$. It subtracts.

One wire changes the job. This is the heart of every processor.

```example Worked example 4: subtract with the adder
In a 4-bit adder with control $M = 1$, $A = 0110$ and $B = 1001$. What comes out?
:::given $\given{A = 6},\ \given{B = 9},\ \given{M = 1}$
:::find the output and its meaning
:::idea It makes $A + \bar B + 1$. The answer should be $-3$ in 2's complement.
:::step Invert $B$.
$\bar B = 0110$
:::step Add with the carry of 1.
$0110 + 0110 + 1 = 1101$, no carry out
:::step Read it as 2's complement.
$1101 = -8 + 5 = -3$
:::answer $\ans{1101 = -3}$
:::more **Owing three rupees:** the account shows −3, written in the special way of 2's complement.

**Wrong turns**
- 1101 = 13: read as unsigned.
- +1 forgotten: 1100 = −4 (that is 1's complement of 3).
- A inverted instead of B.

**How does M do it?** XOR gates at B: M = 1 inverts, M = 0 lets pass; and M goes to the first carry-in: +1 ✓: one wire, two jobs.

**Overflow?** 6 − 9 with signed 4-bit numbers: B = 1001 is not +9 but −7! Then 6 − (−7) = 13: does not fit: 1101 = −3: overflow: V = C₄⊕C₃ = 0⊕1 = 1 ✓. So the same bits: unsigned: −3 correct with borrow; signed: overflow. A deep point which GATE likes.

**To see the size** when there is no carry out: take the 2's complement again: 0011 = 3.

**Comparison by subtraction:** carry 1: A ≥ B; all sum bits 0: A = B: each processor compares so.
:::remember **In subtraction, carry out = 1 means "no borrow" ($A \ge B$). Carry out = 0 means $A < B$.**
```

### BCD adder
<!-- exam: gate -->

In BCD each digit has its own 4 bits and may only go up to 9. Add 5 and 8 with a binary adder: $0101 + 1000 = 1101$. That is 13, right in binary, but not a BCD digit. Four bits can count 16 values and BCD uses 10, so **6 are to be skipped**. So when the result is above 9, or a carry comes out, add 6 ($0110$): $1101 + 0110 = 1\,0011$, a carry and a 3. That is 13 in BCD.

The test "above 9 or carry" is $C + S_3S_2 + S_3S_1$.

## The reason behind each result

```remember
- **XOR for the sum:** the sum bit is 1 when the count of ones is odd.
- **Majority for the carry:** two ones already make 10.
- **OR is enough for the two carries:** they are never 1 together.
- **Ripple is slow:** each stage waits for the one before.
- **Look-ahead is fast:** $C_{i+1} = G_i + P_iC_i$, opened out to the first carry.
- **XOR with $M$:** it passes or inverts, so one adder can add and subtract.
- **Add 6 in BCD:** to jump over the 6 codes that BCD does not use.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Half adder: $S = A\oplus B$, $C = AB$. Outputs for given inputs.
- Full adder: 2 half adders + 1 OR.
- Combinational has no memory, sequential has.
```

```watchout
- The borrow of the half subtractor is $\bar AB$, not $A\bar B$.
```

### What GATE asks

```remember
- $S = \Sigma(1,2,4,7)$, $C_{out} = \Sigma(3,5,6,7)$.
- Delay of a ripple carry adder.
- What a chain of full adders with XOR gates does for $M = 0$ and $M = 1$.
- Subtraction with 2's complement.
```

**Typical GATE-style question:** The carry output of a full adder with inputs A, B and carry-in C is (A) A ⊕ B ⊕ C (B) AB + BC + CA (C) ABC (D) A + B + C. Answer: (B)
