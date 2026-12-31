## Why a map, when we have algebra?

The laws of the last lesson work, but they need luck. Which two terms should you pair? Did you miss a consensus? Are you really at the end? In 1953 Maurice Karnaugh gave a better way: **draw the truth table so that terms that can be joined lie side by side**. Then the eye does the work that algebra left to luck.

What lets two terms join? They must differ in **one letter only**: $AB\bar C + ABC = AB(\bar C + C) = AB$. That letter falls out. So all we need is a drawing in which **neighbours differ in one letter only**.

## The Karnaugh map

### How it is drawn

Take four letters $A, B, C, D$, so 16 rows. Draw a square of 4 × 4 boxes, with $AB$ down the side and $CD$ along the top. In plain counting order the columns would be 00, 01, 10, 11. But from 01 to 10 **two** bits change, so these neighbours could not be joined. Use the Gray order instead:

$$00,\quad 01,\quad \mathbf{11},\quad 10$$

Now one bit changes at each step. And from the last (10) back to the first (00) only one bit changes too. So the left and right edges are neighbours, and so are top and bottom. **Think of the map as printed on a ball: it has no edges.** Even its four corners touch.

![The 4-variable map with its row numbers; the order 00, 01, 11, 10 makes neighbours differ in one bit, also across the edges](fig:ad1-kmap-numbers)

Learn the box numbers. In each row of the map they run 0, 1, 3, 2 (not 0, 1, 2, 3), and the third and fourth map rows start with 12 and 8.

### How a group is read

Circle two neighbours with 1: one letter falls out. Circle four in a square or a row: two letters fall out. Eight: three letters. Why only 1, 2, 4, 8 and never 3 or 6? Because each letter that falls out must appear both ways, with all combinations. $k$ letters give $2^k$ boxes.

To read a group, ask for each letter: is it the **same** in the whole group? If it is always 1, write it. If it is always 0, write it with a bar. If it changes, leave it out.

![A 4-variable K-map: one square group and one corner group give F = BD + B'D'](fig:ad1-kmap)

In this picture the square has $B = 1$ and $D = 1$ all over, while $A$ and $C$ change: $BD$. The four corners have $B = 0$ and $D = 0$: $\bar B\bar D$.

### Prime and essential

- An **implicant** is any legal group of ones.
- A **prime implicant** is a group that cannot grow any more.
- An **essential** prime implicant holds at least one 1 that no other prime implicant can reach. You **must** take it.

![Prime implicants of one map: two are essential, the third only covers ones that are covered already](fig:ad1-prime)

So the recipe is:

1. Find a 1 that can be grouped in only one way. Draw its largest group. It is essential.
2. Repeat until no such 1 is left.
3. If some ones are still free, cover them with as few large groups as possible.
4. Look once more: is there a group whose ones are all covered by others? Take it away.

```definition
- 2 letters: 2 × 2 boxes. 3 letters: 2 × 4. 4 letters: 4 × 4. Order 00, 01, 11, 10.
- **Group**: 1, 2, 4, 8 or 16 neighbouring boxes in a rectangle, all with 1 (or X).
- **Prime implicant**: a group that cannot grow. **Essential**: covers a 1 that no other prime implicant covers.
```

```formula
- A group of $2^k$ boxes in a map with $n$ letters gives a term with $n - k$ letters.
- **SOP**: circle the **ones**. A letter that is 0 gets a bar.
- **POS**: circle the **zeros**. A letter that is 1 gets a bar. Each group is a sum, and the sums are multiplied.
```

```example Worked example 1: a 3-variable map (GATE 2012)
Find the prime implicants of $f(X, Y, Z) = \sum m(2, 3, 4, 5)$.
:::given $\given{\sum m(2, 3, 4, 5)}$, $X$ the MSB
:::find the prime implicants
:::idea Put the ones in and ask how far each group can grow.
:::step Write the numbers in bits.
$2 = 010,\ 3 = 011,\ 4 = 100,\ 5 = 101$
:::step 2 and 3: $X = 0$, $Y = 1$ stay, $Z$ changes.
$\bar XY$
:::step 4 and 5: $X = 1$, $Y = 0$ stay, $Z$ changes.
$X\bar Y$
:::step Can 2 join 4? 010 and 100 differ in two bits.
no
:::answer $\ans{\bar XY \text{ and } X\bar Y}$. Together they are $X\oplus Y$.
:::more **Prime implicant:** a group that cannot be made larger. **Essential:** it holds a 1 that no other group reaches. Here both are prime and both essential.

**Wrong turns**
- 3 and 4 as neighbours, since the numbers follow each other: 011 and 100 differ in all three bits.
- 2 and 4: opposite corners do not count.

**What are neighbours?** Numbers whose difference is a power of 2 **and** with only one bit changed: 2 and 3 ✓, 4 and 5 ✓, 3 and 7 ✓; but 3 and 4 not.

**How many gates?** Two AND, one OR, two NOT: or one XOR: a map does not show an XOR as a big group but as a chessboard or as two blocks placed crosswise: learn to see this pattern.

**Change one thing:** add 6 and 7: then X and Y cover all but 0 and 1: $f = X + Y$.
:::remember **Pair: 1 letter gone. Four: 2 gone. Eight: 3 gone.**
```

```example Worked example 2: a 4-variable map (GATE 2014 numbers)
Minimise $F(A, B, C, D) = \sum m(0, 1, 3, 7, 11)$.
:::given ones at $\given{0, 1, 3, 7, 11}$
:::find the simplest SOP
:::idea Start with the lonely ones: those with a single neighbour.
:::step 7 = 0111. Its neighbours are 3, 5, 6, 15. Only 3 is a 1.
3 and 7: $\bar ACD$
:::step 11 = 1011. Its neighbours are 3, 9, 10, 15. Only 3 is a 1.
3 and 11: $\bar BCD$
:::step 0 = 0000. Its neighbours are 1, 2, 4, 8. Only 1 is a 1.
0 and 1: $\bar A\bar B\bar C$
:::step All ones covered? 0, 1, 3, 7, 11.
yes. The pair 1 and 3 is not needed.
:::answer $\ans{F = \bar A\bar B\bar C + \bar ACD + \bar BCD}$
:::more **A puzzle:** begin with the piece that fits only in one place.

**Wrong turns**
- Starting with the pair 1, 3, since it stands in the middle: then three more pairs are needed: four terms instead of three: right, but not minimal.
- $\bar ACD$ with 3 and 7: which letters stay? 0011 and 0111: A = 0, C = 1, D = 1 ✓; B falls out.

**Words for the exam:** prime implicants: (0,1), (1,3), (3,7), (3,11): four. Essential: three: (0,1) because of 0, (3,7) because of 7, (3,11) because of 11. "Number of essential prime implicants" is a favourite: 3.

**Take out CD:** $\bar A\bar B\bar C + CD(\bar A + \bar B) = \bar A\bar B\bar C + CD\,\overline{AB}$.

**Check with 1 = 0001:** first term 1 ✓. With 15: $\bar ACD = 0$, $\bar BCD = 0$ ✓: 15 is a zero.
:::remember **Begin with the 1 that has only one way out.**
```

### Don't care: the joker

Sometimes an input combination never happens. A BCD digit is never 1010 to 1111. Or it happens, but nobody minds what the output is. Mark such a box with **X**. It is a joker: count it as 1 if that makes a group larger, otherwise as 0. You never have to cover it.

```example Worked example 3: with a don't care (GATE 2018)
$F(A, B, C) = m_0 + m_2 + m_3 + m_5 + m_7$ with a don't care at $m_1$. Simplify.
:::given ones at $\given{0, 2, 3, 5, 7}$; X at $\given{1}$
:::find the simplest SOP
:::idea Would the joker make a big group? Then use it.
:::step $A = 0$: boxes 0, 1, 2, 3 hold 1, X, 1, 1.
a group of 4: $\bar A$
:::step $C = 1$: boxes 1, 3, 5, 7 hold X, 1, 1, 1.
a group of 4: $C$
:::step Are 0, 2, 3, 5, 7 all covered?
yes
:::answer $\ans{F = \bar A + C}$
Without the joker it would be $\bar A\bar C + AC + \bar AB$, more than twice as many gates.
:::more **A joker in cards:** you may take it as what you like, but nobody forces you to use it.

**Wrong turns**
- Joker as 0 out of caution: three terms.
- Joker as a 1 that must be covered: here it is anyway, but in other maps it leads to an unneeded extra group.
- Writing "X" in the answer.

**Where do jokers come from?** Input patterns that never occur: 1010 to 1111 in BCD; or outputs nobody looks at. In a seven-segment decoder they save about half of the gates.

**What does our circuit give for m₁?** $\bar A + C = 1$: the joker has been fixed as 1. A different simplification could give 0: both allowed.

**As POS:** zeros at 4 and 6: $\bar A + C$ ✓: the same with a single factor.

**In words:** f is 0 only if A = 1 and C = 0.
:::remember **A joker may be used twice, or not at all.**
```

### POS: circle the zeros

If the table has few zeros, or if NOR gates are wanted, work with the zeros. Circle the zeros, and you get the simplest $\bar F$. Put a bar over it, and De Morgan turns it into sums. That is why the bars come out the other way round: a letter that is 1 in the group of zeros gets the bar.

```example Worked example 4: a POS (GATE 2015)
$f(A, B, C, D) = \prod M(0, 1, 3, 4, 5, 7, 9, 11, 12, 13, 14, 15)$. Find the simplest POS.
:::given zeros at $\given{0, 1, 3, 4, 5, 7, 9, 11, 12, 13, 14, 15}$
:::find the simplest POS
:::idea Twelve zeros and only four ones (2, 6, 8, 10). Circle the zeros in groups as large as possible.
:::step $D = 1$: boxes 1, 3, 5, 7, 9, 11, 13, 15. All zero.
a group of 8: the factor $\bar D$
:::step $A = 1, B = 1$: boxes 12, 13, 14, 15.
a group of 4: $(\bar A + \bar B)$
:::step $A = 0, C = 0$: boxes 0, 1, 4, 5.
a group of 4: $(A + C)$
:::step All twelve covered? 0, 4 by the last, 12, 14 by the second, the odd ones by the first.
yes
:::answer $\ans{f = \bar D(A + C)(\bar A + \bar B)}$
Check with 8 = 1000: $1\cdot(1)\cdot(0 + 1) = 1$. Good, 8 is a one.
:::more **Which is shorter?** Ones: 2, 6 (0x10) and 8, 10 (10x0): SOP: $\bar AC\bar D + A\bar B\bar D$: 6 letters. POS: 5 letters. Exam: "simplest POS" says which one is wanted.

**Wrong turns**
- Letters as with ones: group A = 1, B = 1 gives $(\bar A + \bar B)$, not (A + B).
- Group of zeros at D = 1: factor $\bar D$, not D.
- Writing + between the factors: they are multiplied.

**From one to the other:** $\bar D(A + C)(\bar A + \bar B) = \bar D(A\bar B + \bar AC + \bar BC)$; the last is the go-between of A: drops: $\bar D(A\bar B + \bar AC)$ ✓ the SOP.

**Quick test of options:** take a one (2 = 0010): $1\cdot1\cdot1 = 1$ ✓; a zero (12 = 1100): $\bar A + \bar B = 0$ ✓. Two rows usually kill three options.
:::remember **Zeros: circle, then write each letter the other way round and join with +.**
```

### When the map in the question looks strange

GATE often changes the names: $PQ$ along the top and $RS$ down the side, or $C$ down and $AB$ along the top. Don't force it into your own order. **Read the labels, not the numbers.** A group is read from the labels at its side and top.

```example Worked example 5: a map with labels turned (GATE 2019)
Columns $PQ$ = 00, 01, 11, 10. Rows $RS$: row 00 is 0 1 1 0, rows 01 and 11 are 1 1 1 1, row 10 is 0 1 1 0. Find the output.
:::given the map above
:::find simplest expression
:::idea Two big blocks jump to the eye: the middle columns, and the middle rows.
:::step Middle columns are $PQ = 01$ and $11$. $Q = 1$ in both, all rows.
a group of 8: $Q$
:::step Middle rows are $RS = 01$ and $11$. $S = 1$ in both, all columns.
a group of 8: $S$
:::answer $\ans{Q + S}$
:::more **Don't trust the place, trust the label:** the map here is turned by 90° against the usual one: columns PQ, rows RS. The groups are the same, only the letters must be read from the edge.

**Wrong turns**
- Columns taken as RS: $S + Q$: here the result looks nearly the same by chance; in other maps not.
- Middle columns as "P": columns 01 and 11: P changes, **Q** stays 1.
- Many small groups: long expression, right but not simplest.

**From the other side:** zeros only where Q = 0 and S = 0: the four corners: one group of four zeros: factor $Q + S$ ✓: four zeros are quicker to see than twelve ones.

**The corners belong together:** 0000, 0010, 1000, 1010: the map is a tyre: left touches right, top touches bottom. As ones: $\bar Q\bar S$: the most overlooked group.
:::remember **A group of 8 in a 4-letter map is a single letter.**
```

```watchout
- The order is 00, 01, **11**, 10. Filling the third column with 10 is the most common mistake of all.
- Overlapping groups are fine. A group of 3 or 6 is never allowed, an L-shape neither.
- The simplest answer may not be unique. If yours is not among the options, look for another equally good cover.
- In POS a letter that is 1 over the zeros gets the bar.
```

## From the map to the gates
<!-- exam: gate -->

GATE 2010 and 2014 asked for the **circuit** of a map. An SOP gives AND gates followed by one OR, or NAND gates all through. A POS gives OR gates followed by one AND, or NOR gates all through. So "using NOR gates only" is a hint: circle the zeros.

```example Worked example 6: NOR gates only
$F = \bar D(A + C)(\bar A + \bar B)$. How many 2-input or 3-input NOR gates are needed if the inverted letters are given?
:::given a POS with three factors, $\given{\text{one is a single letter}}$
:::find the NOR circuit
:::idea NOR-NOR is OR-AND. A single letter skips the first level, so it must be given the other way round.
:::step First level.
$\overline{A + C}$ and $\overline{\bar A + \bar B}$: two NOR gates
:::step The last NOR gets both and $D$ (not $\bar D$).
$\overline{D + \overline{A + C} + \overline{\bar A + \bar B}}$
:::step De Morgan.
$\bar D(A + C)(\bar A + \bar B)$
:::answer $\ans{3 \text{ NOR gates}}$
:::more **Why are NOR or NAND enough for everything?** With one kind one can build NOT (inputs joined), OR and AND: universal gates: a chip factory likes to have only one kind.

**Wrong turns**
- $\bar D$ into the last NOR: then the result has D: wrong way round.
- 4 gates: one extra for D: only if D itself is not available (only $\bar D$ given).
- Counting with 2-input gates only: the last one has 3 inputs: with 2-input NORs one needs more: OR of two = NOR + NOT: 5 in all.

**Small numbers to remember**

| function | NAND | NOR |
|---|---|---|
| NOT | 1 | 1 |
| AND | 2 | 3 |
| OR | 3 | 2 |
| XOR | 4 | 5 |
| XNOR | 5 | 4 |

**With NAND** the same function as SOP: $\bar AC\bar D + A\bar B\bar D$: 3 NANDs too.
:::remember **NOR only: POS. NAND only: SOP. A single letter goes in turned round.**
```

## The reason behind each result

- **Gray order:** neighbours must differ in one letter, or they cannot join.
- **Edges and corners touch:** from 10 back to 00 only one bit changes.
- **Groups of 1, 2, 4, 8:** each letter that falls out doubles the number of boxes.
- **Largest groups:** each doubling removes one more letter from the term.
- **Bars turned in POS:** you circle $\bar F$ and then De Morgan turns it over.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Order of the labels: 00, 01, 11, 10 (Gray code).
- A group of 8 in a 4-variable map: a term with 1 letter. A group of 4: 2 letters. A pair: 3.
- What an X means.

### What GATE asks
<!-- exam: gate -->

- Read a given map (2003, 2010, 2016, 2017, 2019). About one minute each.
- Don't care (2018), POS from maxterms (2015), prime implicants (2012).
- Choose the circuit that belongs to the map (2010, 2014).

**Typical GATE-style question:** In a 4-variable K-map, a group of 8 adjacent 1s gives a term with (A) 3 literals (B) 2 literals (C) 1 literal (D) 0 literals. Answer: (C)
