## Algebra with only two numbers

You found a circuit with nine gates that does the job. Your friend found one with two gates that does the same job. The friend's circuit is cheaper, faster and fails less often. **Boolean algebra is the way to find the short one.** Every law below is a way to throw gates away.

In this algebra a letter can only be 0 or 1. "+" means *or*, "·" (or nothing) means *and*, a bar means *not*. It looks like school algebra, and most school rules hold. But a few results look wrong at first, like $1 + 1 = 1$. Read it as words: "yes or yes" is yes.

**A safe way to prove anything here:** try all cases. With one letter there are only two. This is something you could never do in school algebra.

## Laws of Boolean algebra

### Laws with one letter

Think of a switch $A$ in a circuit with another part that is always on (1) or always off (0).

- $A + 0 = A$: a dead switch in parallel changes nothing. $A\cdot1 = A$: a closed switch in series changes nothing.
- $A + 1 = 1$: with a wire in parallel, the lamp is always on. $A\cdot0 = 0$: with a cut in series, always off.
- $A + A = A$ and $A\cdot A = A$: two switches moved by the same finger are one switch.
- $A + \bar A = 1$: one of the two is always closed. $A\cdot\bar A = 0$: they are never closed together.

### The law that school algebra does not have

$A(B + C) = AB + AC$ is known from school. But here the other one is true as well:

$$A + BC = (A + B)(A + C)$$

**Proof.** Multiply out the right side: $AA + AC + AB + BC$. Now $AA = A$, and $A + AC + AB = A(1 + C + B) = A\cdot1 = A$. What is left is $A + BC$. In words: "I pass if I have a pass card, or both a ticket and an ID." You can also say: "I need (card or ticket) and (card or ID)."

### Absorption: the small one swallows the big one

$$A + AB = A(1 + B) = A$$

In words: "I come if it is Sunday, or if it is Sunday and sunny." The second part adds nothing. **A term with more letters is a smaller set**, and it lies inside the term with fewer letters.

![Circles for A and B: AB lies inside A, so A + AB = A; and A plus the rest of B is A + B](fig:ad1-venn)

$$A + \bar AB = A + B$$

In words: "I come if I am invited, or if I am not invited but it is my friend's party." If the first part fails, "not invited" is true anyway, so you need not say it. To prove it, use the law above: $(A + \bar A)(A + B) = 1\cdot(A + B)$. This one is used in nearly every exam question.

### De Morgan: break the bar, change the sign

Your mother says: "It is not true that you washed **and** dried the plates." Then you did not wash them, **or** you did not dry them. So

$$\overline{AB} = \bar A + \bar B$$

And "it is not true that A or B came" means that A did not come **and** B did not come:

$$\overline{A + B} = \bar A\,\bar B$$

For a long expression: change every AND into OR, every OR into AND, and put a bar on every letter. Take care to keep the brackets.

### Consensus: the go-between is not needed

$$AB + \bar AC + BC = AB + \bar AC$$

Why may $BC$ go? $BC$ is 1 only when $B = C = 1$. In that case, either $A = 1$, and then $AB$ is already 1; or $A = 0$, and then $\bar AC$ is already 1. So $BC$ never does anything alone.

**How to spot it:** two terms contain a letter and its opposite. Drop that letter and join what is left: this is the term you may throw away.

```formula
| Law | AND form | OR form |
|---|---|---|
| Identity | $A \cdot 1 = A$ | $A + 0 = A$ |
| Null | $A \cdot 0 = 0$ | $A + 1 = 1$ |
| Idempotent | $AA = A$ | $A + A = A$ |
| Complement | $A\bar A = 0$ | $A + \bar A = 1$ |
| Distributive | $A(B + C) = AB + AC$ | $A + BC = (A + B)(A + C)$ |
| Absorption | $A(A + B) = A$ | $A + AB = A$ |
| Short form | $A(\bar A + B) = AB$ | $A + \bar AB = A + B$ |
| **De Morgan** | $\overline{AB} = \bar A + \bar B$ | $\overline{A + B} = \bar A\bar B$ |
| **Consensus** | $(A + B)(\bar A + C)(B + C) = (A + B)(\bar A + C)$ | $AB + \bar AC + BC = AB + \bar AC$ |
```

**Duality.** Look at the two columns. Exchange AND with OR and 0 with 1 in any true law, and you get another true law. So you only need to learn half of the table.

```example Worked example 1: consensus (GATE 2017)
Simplify $AB + A\bar C + BC$.
:::given $\given{AB + A\bar C + BC}$
:::find simplest form
:::idea Which letter appears both ways? $C$ and $\bar C$. The term without it is the go-between.
:::step The two terms with $\bar C$ and $C$.
$A\bar C$ and $BC$
:::step Drop $C$, join the rest.
$A\cdot B$
:::step That is exactly the third term. Throw it away.
$A\bar C + BC$
:::answer $\ans{A\bar C + BC}$
Check with $A = B = 1$, $C = 0$: before $1 + 1 + 0 = 1$, after $1 + 0 = 1$.
:::more **In words:** "If C, then B decides; if not C, then A decides." If A and B both say yes, the result is yes anyway: so the third term says nothing new.

**That is a multiplexer:** $A\bar C + BC$: select line C. So why would anyone build the third term? Against a needle: with A = B = 1 and C changing, for a moment both terms may be 0. The unneeded AB bridges it: "hazard-free". GATE asks both.

**Wrong turns**
- Throwing away another term: only the one **without** C may go.
- Consensus only for two terms: there must be one letter both ways, and just one.

**By algebra:** $AB = AB(C + \bar C) = ABC + AB\bar C$: the first lies in BC, the second in $A\bar C$ ✓.

**Mirror image:** $(A + B)(A + \bar C)(B + C) = (A + \bar C)(B + C)$.
:::remember **X and X̄ in two terms: the rest joined is not needed.**
```

```example Worked example 2: multiply out and absorb (GATE 2004)
Simplify $Y = (\bar ABC + D)(\bar AD + \bar B\bar C)$.
:::given $\given{(\bar ABC + D)(\bar AD + \bar B\bar C)}$
:::find simplest form
:::idea Multiply as in school. Then strike out what is zero, and what lies inside a bigger term.
:::step $\bar ABC\cdot\bar AD$.
$\bar ABCD$
:::step $\bar ABC\cdot\bar B\bar C$ contains $B\bar B$.
$0$
:::step $D\cdot\bar AD$.
$\bar AD$
:::step $D\cdot\bar B\bar C$.
$\bar B\bar CD$
:::step $\bar ABCD$ lies inside $\bar AD$.
$\bar AD + \bar B\bar CD$
:::answer $\ans{Y = \bar AD + \bar B\bar CD}$
:::more **School algebra with two extra gifts:** $B\bar B = 0$ and $DD = D$.

**Wrong turns**
- $D\cdot\bar AD = \bar AD^2$: there are no squares: DD = D.
- Leaving out one of the four products.
- Joining $\bar AD$ and $\bar B\bar CD$ to something shorter: they have no letter both ways: finished.

**Check by one row:** A = 0, B = 0, C = 0, D = 1: first bracket: 0 + 1 = 1, second: 1 + 1 = 1: Y = 1; answer: 1 ✓. A = 1, B = 1, C = 0, D = 1: 1 × 0 = 0; answer 0 + 0 ✓.

**Taking out D:** $D(\bar A + \bar B\bar C) = D\,\overline{A(B + C)}$: only 2-input gates: OR, NAND, AND: three pieces: when the question asks for the fewest gates, this form counts, not the SOP.

**"Lies inside":** the shorter term covers more boxes of the map.
:::remember **B·B̄ = 0 kills a term. More letters: lies inside.**
```

```example Worked example 3: a long bar (GATE 2016)
Simplify $\overline{(a + \bar b + c + \bar d) + (b + \bar c)}$.
:::given $\given{\overline{(a + \bar b + c + \bar d) + (b + \bar c)}}$
:::find simplest form
:::idea Look inside before you break the bar. Is something always true there?
:::step Inside we have $\bar b$ and $b$, joined by OR.
$\bar b + b = 1$
:::step 1 or anything is 1.
inside = 1
:::step The bar over it.
$\bar1 = 0$
:::answer $\ans{0}$
:::more **Read before you work:** a long expression is often a disguise for 0 or 1.

**Wrong turns**
- De Morgan at once: right in the end, but long: $\bar a\,b\,\bar c\,d\cdot\bar b\,c$: here $b\bar b = 0$ ✓: also zero.
- Answer 1: the outer bar forgotten.

**Search list, in this order**
1. Do X and $\bar X$ stand in one OR? → 1.
2. In an AND? → 0.
3. Is one term inside another? → drop it.
4. One letter both ways? → consensus.
5. Only then break bars or draw a map.

**Change one thing:** without $\bar b$ in the first bracket: $\overline{a + c + \bar d + b + \bar c}$: again c and $\bar c$: 0. With neither: $\overline{a + \bar d + b} = \bar a\,\bar b\,d$.

**In the exam** two of five Boolean questions end in a single letter or constant.
:::remember **First hunt for A + Ā = 1 and A·Ā = 0.** It can save the whole question.
```

```example Worked example 4: four variables (GATE 2024)
Simplify $F = \bar P\bar Q + \bar PQS + P\bar Q\bar R\bar S + P\bar QR\bar S$.
:::given $\given{F}$ with four terms
:::find simplest form
:::idea Pair up terms that differ in one letter only. That letter falls out.
:::step Last two terms: only $R$ differs.
$P\bar Q\bar S(\bar R + R) = P\bar Q\bar S$
:::step First two terms: take out $\bar P$.
$\bar P(\bar Q + QS) = \bar P(\bar Q + S)$
:::step Write it all.
$\bar P\bar Q + \bar PS + P\bar Q\bar S$
:::step $\bar P\bar Q$ and $P\bar Q\bar S$: take out $\bar Q$.
$\bar Q(\bar P + P\bar S) = \bar Q(\bar P + \bar S)$
:::step Now.
$\bar P\bar Q + \bar Q\bar S + \bar PS$
:::step $\bar Q\bar S$ and $\bar PS$ have $S$ both ways. The go-between is $\bar P\bar Q$. Throw it away.
$\bar Q\bar S + \bar PS$
:::answer $\ans{F = \bar PS + \bar Q\bar S}$
:::more **The same with a map** (rows PQ, columns RS): $\bar P\bar Q$: whole row 00. $\bar PQS$: 0101, 0111. $P\bar Q\bar S$: 1000, 1010. Groups: $\bar PS$ (0001, 0011, 0101, 0111) and $\bar Q\bar S$ (0000, 0010, 1000, 1010) ✓: all eight ones covered with two groups of four.

**Wrong turns**
- Stopping at three terms: the go-between not seen: a wrong option.
- $\bar Q + QS = \bar Q + S$, not $S$.

**When algebra, when a map?** Up to 3 letters algebra; from 4 a map; with 5 or more try to take something out first.

**Check with a row:** P = 1, Q = 0, R = 1, S = 0: original: last term 1 ✓; answer: $\bar Q\bar S = 1$ ✓. P = 1, Q = 1: both 0 ✓.

**Read as a multiplexer:** S = 1 → $\bar P$, S = 0 → $\bar Q$: one 2-to-1 multiplexer builds it all.
:::remember **Pair, shorten with A + ĀB, then look for a consensus.** With 4 letters a K-map (next lesson) is safer.
```

## Canonical forms: minterms and maxterms

A designer often starts from a table: "for these inputs the output must be 1". How do you get an expression from a table?

**Way 1: say when it is 1.** For each row with a 1, write an AND of all the letters that is true for this row **only**. For the row $ABC = 101$ it is $A\bar BC$: a letter that is 0 gets a bar, so that it counts as 1. Such a product is called a **minterm**. Join them with OR. This is the **sum of products**, SOP.

**Way 2: say when it is 0.** For each row with a 0, write an OR of all the letters that is **false** for this row only. For 101 it is $\bar A + B + \bar C$: put in $1, 0, 1$ and all three parts are 0. So here a letter that is **1** gets the bar. This is a **maxterm**. Join them with AND, so that each one can pull the result down to 0. This is the **product of sums**, POS.

![A truth table: the rows with 1 give minterms, the rows with 0 give maxterms](fig:ad1-minmax)

Each row has a number: read its bits as a binary number. So row 101 is number 5, its minterm is $m_5$ and its maxterm $M_5$.

**How the two hang together.** By De Morgan, $\overline{A\bar BC} = \bar A + B + \bar C$. So $\overline{m_5} = M_5$. And every row holds either a 1 or a 0. So the numbers that are **missing** in the SOP list are exactly the POS list.

```definition
- **Minterm** $m_i$: AND of all letters, 1 for row $i$ only. A letter that is 0 gets a bar.
- **Maxterm** $M_i$: OR of all letters, 0 for row $i$ only. A letter that is 1 gets a bar.
- $F = \sum m(\text{rows with }1) = \prod M(\text{rows with }0)$.
- $\bar F = \sum m(\text{rows with }0)$. $\overline{m_i} = M_i$.
- "Canonical" means: every term holds every letter.
```

```example Worked example 5: SOP to POS (GATE 2015)
$F = ABC + \bar A\bar BC + A\bar BC + \bar ABC + \bar A\bar B\bar C$. Write $F$ as a product of sums.
:::given $\given{\text{five minterms}}$, $A$ the first bit
:::find POS
:::idea Turn the terms into row numbers. The missing numbers are the answer.
:::step Row numbers.
$ABC = 7,\ \bar A\bar BC = 1,\ A\bar BC = 5,\ \bar ABC = 3,\ \bar A\bar B\bar C = 0$
:::step Which of 0 to 7 are missing?
2, 4, 6
:::step Row 2 = 010.
$M_2 = A + \bar B + C$
:::step Row 4 = 100.
$M_4 = \bar A + B + C$
:::step Row 6 = 110.
$M_6 = \bar A + \bar B + C$
:::answer $\ans{F = (A + \bar B + C)(\bar A + B + C)(\bar A + \bar B + C)}$
Shorter: rows 2, 4, 6 together are "$C = 0$ but not row 0". So $F = C + \bar A\bar B$.
:::more **Guest list and absent list:** five are present, three absent: the shorter list tells the same.

**Wrong turns**
- Bars as in SOP: for row 2 = 010: $\bar A B\bar C$ is a **min**term; as a **max**term each letter is turned: $A + \bar B + C$: it is 0 just in this row ✓.
- The numbers of the ones used for POS.

**Why turned round?** A factor must be 0 exactly in its row: with A = 0, B = 1, C = 0: $0 + 0 + 0$ ✓.

**Simplest POS from the short form:** $F = C + \bar A\bar B = (C + \bar A)(C + \bar B)$: from three factors of three to two factors of two. So "canonical" (all letters) and "minimal" are two different questions: read which.

**Complement:** $\bar F = \sum m(2, 4, 6)$ = $\prod M(0, 1, 3, 5, 7)$.

**Number of functions** of 3 letters: $2^8 = 256$.
:::remember **SOP: the ones. POS: the missing numbers, bars the other way.**
```

```example Worked example 6: factors that differ in one letter (GATE 2025)
Simplify $f = (\bar u + \bar v + \bar w + \bar x)(\bar u + \bar v + \bar w + x)(\bar u + v + \bar w + \bar x)(\bar u + v + \bar w + x)$.
:::given $\given{\text{four factors of a POS}}$
:::find simplest form
:::idea In a POS, $(K + x)(K + \bar x) = K$. It is the mirror image of $Kx + K\bar x = K$.
:::step First two factors: only $x$ differs.
$\bar u + \bar v + \bar w$
:::step Last two factors: only $x$ differs.
$\bar u + v + \bar w$
:::step These two differ only in $v$.
$\bar u + \bar w$
:::answer $\ans{f = \bar u + \bar w = \overline{uw}}$
:::more **The mirror:** exchange · and +, 0 and 1: every law has a twin. $Kx + K\bar x = K$ ↔ $(K + x)(K + \bar x) = K$.

**Wrong turns**
- Multiplying four brackets of four letters: 256 products.
- Stopping at $(\bar u + \bar v + \bar w)(\bar u + v + \bar w)$: the rule can be used once more, for v.
- Answer $uw$: the bar forgotten.

**By numbers:** each factor is one zero of the map: uvwx = 1111, 1110, 1011, 1010: common: u = 1, w = 1: a group of four **zeros**: factor $\bar u + \bar w$ ✓. It is the fastest way.

**One gate:** a NAND of u and w: from four 4-input ORs and an AND to a single gate.

**When is f = 0?** Only if u and w are both 1: test: u = w = 1, v = x = 0: fourth factor: $\bar u + v + \bar w + x = 0$ ✓.
:::remember **(K + x)(K + x̄) = K.**
```

```watchout
- $\overline{AB}\ne\bar A\,\bar B$. Breaking the bar changes the sign.
- You may not "subtract" or "divide": from $A + B = A + C$ it does **not** follow that $B = C$.
- In a minterm the 0 gets the bar, in a maxterm the 1 gets it.
- The order of the letters fixes the row numbers. Check which letter is the MSB.
```

## The reason behind each result

- **$A + AB = A$:** more letters means a smaller set, inside the bigger one.
- **$A + \bar AB = A + B$:** if the first part fails, $\bar A$ is true anyway.
- **De Morgan:** "not both" means one of them is missing.
- **Consensus:** whichever value the letter has, one of the two other terms already covers it.
- **$\sum m = \prod M$ of the missing:** every row is either a 1 or a 0.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Short simplifications: $A + \bar AB = A + B$, $A + AB = A$, $(A + B)(A + C) = A + BC$.
- De Morgan's two laws. $A + 1 = 1$, $A + A = A$.
- Minterm and maxterm of a row.

### What GATE asks
<!-- exam: gate -->

- "Simplifies to", with three or four letters (2004, 2016, 2017, 2024, 2025). Look for zeros and ones first, then pairs, then consensus.
- SOP into POS and back (2015).
- In the exam you can also **test the options**: put in one row where two options differ.

**Typical GATE-style question:** The expression A + A'B simplifies to (A) A (B) B (C) A + B (D) AB. Answer: (C)
