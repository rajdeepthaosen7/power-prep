Most GATE questions on equations come down to one idea: **rank**. Once you can find the rank of a matrix, you can say at once whether a set of equations has no solution, exactly one, or infinitely many.

## Linear independence

```definition
- **Linear combination** of vectors $v_1, v_2, \dots, v_p$: $c_1v_1 + c_2v_2 + \dots + c_pv_p$, where the $c$'s are numbers.
- **Linearly dependent:** some combination with the $c$'s **not all zero** gives the zero vector. In plain words, at least one vector can be built from the others.
- **Linearly independent:** the only combination giving zero is $c_1 = c_2 = \dots = c_p = 0$. No vector can be built from the others.
```

```formula
- Two vectors are dependent $\iff$ one is a multiple of the other.
- $n$ vectors with $n$ entries each are independent $\iff$ the determinant of the matrix made from them is not zero.
- More than $n$ vectors with $n$ entries each are **always dependent** (in $\mathbb{R}^2$ any 3 vectors are dependent).
- Any set that contains the zero vector is dependent.
```

## Rank of a matrix

```definition
- **Rank $r(A)$:** the largest number of linearly independent rows of $A$. It is also the largest number of independent columns (the two are always equal).
- In practice: the order of the largest square sub-matrix with a non-zero determinant.
- **Row echelon form:** make zeros below each leading element by row operations; the rank is the number of non-zero rows left.
```

```formula
- $0 \le r(A) \le \min(m, n)$ for an $m \times n$ matrix. Only the zero matrix has rank 0.
- $n \times n$ matrix: $r(A) = n \iff |A| \ne 0$ (full rank $\iff$ inverse exists).
- $r(A^T) = r(A)$, $\quad r(A^TA) = r(AA^T) = r(A)$ (for real $A$).
- $r(AB) \le \min(r(A), r(B))$.
- For a non-zero column $x$: $r(xx^T) = 1$.
- Row operations (swap rows, multiply a row by a non-zero number, add a multiple of one row to another) do **not** change the rank.
```

### What rank means

Three people tell you about an accident. If the third only repeats what the first two said, you have **two** pieces of news, not three. Rank counts the rows that say something new.

In the machine picture, rank is what is left after the matrix has done its work. A $3\times3$ matrix of rank 3 sends space to the whole space. With rank 2 everything lands on a plane, with rank 1 on a line.

**Why the rules hold.**

- **Row operations keep the rank:** you only mix the news, you neither add nor lose any.
- **$r(AB) \le \min(r(A), r(B))$:** what has been squashed once cannot be unsquashed by the next step.
- **$r(xx^T) = 1$:** each row is a multiple of the one row $x^T$.
- **$r(A^TA) = r(A)$:** if $A^TAx = 0$, multiply by $x^T$ from the left: $(Ax)^T(Ax) = 0$. That is a length squared, so $Ax = 0$. So both matrices send exactly the same $x$ to zero.

```example Worked example 1: rank by row operations
Find the rank of $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 7 \\ 3 & 6 & 10 \end{bmatrix}$.
:::given $\given{A}$, $3 \times 3$
:::find $\find{r(A)}$
:::idea Rank counts the rows that say something new. Clear away the copies.
:::step $R_2 \to R_2 - 2R_1$.
$[0 \;\; 0 \;\; 1]$
:::step $R_3 \to R_3 - 3R_1$.
$[0 \;\; 0 \;\; 1]$
:::step $R_3 \to R_3 - R_2$.
$[0 \;\; 0 \;\; 0]$
:::step Count the non-zero rows: $[1 \;\; 2 \;\; 3]$ and $[0 \;\; 0 \;\; 1]$.
2
:::answer $\ans{r(A) = 2}$. So $|A| = 0$ too.
:::more **Witnesses in court:** three speak, but the third only repeats what the first two said: two real statements.

**Wrong turns**
- "(2, 4) is twice (1, 2), so rank 1": the third column breaks it: 7 ≠ 6.
- Counting rows before the clearing is finished.

**See it at once:** row 3 = row 1 + row 2: (3, 6, 10) ✓: so at most 2; rows 1 and 2 are not multiples: exactly 2.

**Column view:** column 2 = 2 × column 1: also one lost ✓: row rank = column rank, always.

**What is lost?** Nullity = 3 − 2 = 1: one direction is pressed to zero: $x = [-2, 1, 0]^T$: test: −2 + 2 = 0 ✓ in every row.

**Rules for GATE**
- $r(AB) \le$ the smaller of both
- $r(A^TA) = r(A)$
- $r(A + B) \le r(A) + r(B)$
- m × n matrix: at most the smaller of m, n.
:::remember **Rank = rows not all zero after the clearing.**
```

```example Worked example 2: rank from the determinant (GATE 2019 style)
Find the rank of $M = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$.
:::given $\given{M}$, $3 \times 3$
:::find $\find{r(M)}$
:::idea If the determinant is not zero, all rows are new.
:::step Expand along row 1: $0 - 1(0 - 1) + 1(1 - 0)$.
$|M| = 1 + 1 = 2$
:::step $|M| \ne 0$, so the matrix is full rank.
$r = 3$
:::answer $\ans{r(M) = 3}$
:::more **Two at a time:** each row says "the sum of the two others": no one repeats another.

**A clever look:** M = J − I with J = all ones. J has eigenvalues 3, 0, 0; so M has 2, −1, −1: product 2 ✓: rank 3. The same for any size n: eigenvalues n − 1 and −1.

**Wrong turns**
- "Zeros on the diagonal, so singular": no: true for skew-symmetric ones of odd order: here the matrix is symmetric.
- If the determinant is 0, answering 0 or 1: then look for a 2 × 2 piece that is not 0: rank 2.

**Order of work:** square matrix: determinant first. Not square: rows clearing. With a parameter: determinant = 0 gives the special values; then test each of them.

**Change one thing:** 1 instead of the first 0: rows (1, 1, 1), (1, 0, 1), (1, 1, 0): determinant 1: still 3.
:::remember **|A| ≠ 0 → full rank.**
```

## Systems of linear equations

A set of equations such as
$$x + 2y + z = 4, \quad 3x - y + 2z = 1, \quad \dots$$
is written $Ax = b$: $A$ holds the coefficients, $x$ the unknowns, $b$ the right-hand sides. The **augmented matrix** $[A \,|\, b]$ is $A$ with $b$ added as one more column.

```definition
- **Consistent:** has at least one solution. **Inconsistent:** has no solution.
- **Homogeneous:** $b = 0$, that is $Ax = 0$. It always has the **trivial solution** $x = 0$.
```

```formula
Let $n$ = number of unknowns, $r(A)$ = rank of $A$, $r(A|b)$ = rank of the augmented matrix.

- $r(A) < r(A|b)$: **no solution**.
- $r(A) = r(A|b) = n$: **exactly one (unique) solution**.
- $r(A) = r(A|b) < n$: **infinitely many solutions**, with $n - r$ free variables you may choose.

Homogeneous $Ax = 0$ (always consistent):
- $r(A) = n$ ($|A| \ne 0$ for a square $A$): only the trivial solution.
- $r(A) < n$ ($|A| = 0$ for a square $A$): infinitely many (non-trivial) solutions.
```

### The reason, with two lines

Each equation in $x$ and $y$ is a line. The solution is where the lines meet.

![Two lines that cross give one solution, two parallel lines none, one line drawn twice infinitely many](fig:la-lines)

- **They cross:** two different pieces of news about the direction, one common point. $r(A) = r(A|b) = 2$.
- **Parallel:** the left sides say the same ($r(A) = 1$), but the right sides disagree. The $b$ column brings in something new: $r(A|b) = 2$. No solution.
- **The same line twice:** no new news at all, $r(A) = r(A|b) = 1$. Every point of the line is a solution.

So: if $b$ raises the rank, the equations **contradict** each other. If not, $r$ true pieces of news fix $r$ unknowns, and the other $n - r$ stay **free**.

For a square system ($n$ equations, $n$ unknowns) all of these say the same thing: unique solution $\iff |A| \ne 0 \iff$ rows independent $\iff$ $A^{-1}$ exists $\iff$ no eigenvalue is 0 (eigenvalues come in the next topic).

```example Worked example 3: unique, none or infinite?
Discuss $x + y + z = 6$, $\; x + 2y + 3z = 14$, $\; x + 2y + \lambda z = \mu$.
:::given the three equations, $n = 3$
:::find when there is a unique solution, no solution, infinite solutions
:::idea Clear down to the last row and ask what it says.
:::step Augmented matrix rows: $[1 \; 1 \; 1 \,|\, 6]$, $[1 \; 2 \; 3 \,|\, 14]$, $[1 \; 2 \; \lambda \,|\, \mu]$.
start
:::step $R_2 - R_1$ and $R_3 - R_1$.
$[0 \; 1 \; 2 \,|\, 8]$, $[0 \; 1 \; \lambda - 1 \,|\, \mu - 6]$
:::step $R_3 - R_2$.
$[0 \; 0 \; \lambda - 3 \,|\, \mu - 14]$
:::step If $\lambda \ne 3$: three non-zero rows.
$r(A) = r(A|b) = 3$: unique
:::step If $\lambda = 3$ and $\mu \ne 14$: last row reads $0 = \mu - 14 \ne 0$.
$r(A) = 2$, $r(A|b) = 3$: none
:::step If $\lambda = 3$ and $\mu = 14$: last row is all zero.
$r = 2 < 3$: infinite
:::answer Unique when $\ans{\lambda \ne 3}$; no solution when $\lambda = 3, \mu \ne 14$; infinitely many when $\lambda = 3, \mu = 14$.
:::more **Three planes in a room:** they meet in one point (unique), or like the pages of a book in one line (endless), or like a tent without a common point (none).

**Wrong turns**
- λ = 3 → "infinite" at once: the right side decides.
- μ = 14 alone: with λ ≠ 3 still unique.

**See it directly:** for λ = 3 the third equation has the same left side as the second: then the right sides must agree too: 14 ✓. So look for equal left sides first.

**The endless solutions:** z = t, y = 8 − 2t, x = t − 2: a line: one free number. Test t = 3: 1 + 2 + 3 = 6 ✓, 1 + 4 + 9 = 14 ✓.

**With b = 0 (homogeneous):** never "none": x = 0 is always there. Other solutions exist only if |A| = 0.

**In power systems:** more measurements than unknowns: usually no exact solution: least squares: state estimation.
:::remember **0 = 0: endless. 0 = number: none. Else: one.**
```

```example Worked example 4: more unknowns than equations (GATE 2014 style)
How many solutions do $x + 2y + 2z = b_1$ and $5x + y + 3z = b_2$ have?
:::given 2 equations, $\given{n = 3}$ unknowns
:::find the nature of the solutions
:::idea Two facts for three unknowns: one stays free.
:::step The two rows $[1 \; 2 \; 2]$ and $[5 \; 1 \; 3]$ are not multiples of each other.
$r(A) = 2$
:::step $[A|b]$ has only 2 rows, so its rank cannot be more than 2.
$r(A|b) = 2$
:::step Equal ranks, but $2 < 3$.
$3 - 2 = 1$ free variable
:::answer $\ans{\text{Infinitely many solutions for any } b_1, b_2}$.
:::more **Two planes in a room** that are not parallel: they meet in a line: endless many points.

**Wrong turns**
- "2 equations, 3 unknowns: always endless": not if the planes are parallel: (1, 2, 2 | 1) and (2, 4, 4 | 5): none.
- "It depends on b₁ and b₂": only if the rank of A were less than 2.

**What can one say in general?** Fewer equations than unknowns: **never** unique: none or endless. More equations: anything is possible. Rank of A = number of rows: always solvable, for every b.

**A solution to try:** z = 0: x + 2y = b₁, 5x + y = b₂: $x = \dfrac{2b_2 - b_1}{9}$, $y = \dfrac{5b_1 - b_2}{9}$. Then add t × (4, 7, −9) (cross product of the rows): all solutions.

**Check of the direction:** 4 + 14 − 18 = 0 ✓, 20 + 7 − 27 = 0 ✓.
:::remember **Free variables = n − rank.**
```

```example Worked example 5: a system that has no solution
Solve $x + 2y = 3$, $\; 2x + 4y = 7$.
:::given 2 equations, 2 unknowns
:::find the solutions
:::idea Same left side, other right side: they contradict.
:::step $|A| = 1 \cdot 4 - 2 \cdot 2$.
$0$, so not unique
:::step $R_2 - 2R_1$ on $[A|b]$.
$[0 \;\; 0 \,|\, 1]$
:::step This row says $0 = 1$.
$r(A) = 1$, $r(A|b) = 2$
:::answer $\ans{\text{No solution}}$ (two parallel lines). If the second right-hand side were 6, the lines would be the same and there would be infinitely many solutions.
:::more **Two receipts:** 1 tea and 2 samosas: 3 coins; 2 teas and 4 samosas: 7 coins. One of them is wrong: no price fits.

**Wrong turns**
- "|A| = 0: endless": |A| = 0 only excludes "unique".
- Subtracting only the left side.

**Proportions tell all for 2 × 2:**

| $\dfrac{a_1}{a_2}, \dfrac{b_1}{b_2}, \dfrac{c_1}{c_2}$ | |
|---|---|
| first two differ | one point |
| first two equal, third differs | none |
| all equal | endless |

Here $\frac12, \frac12, \frac37$: none ✓.

**What does the computer say?** With rounding |A| is perhaps $10^{-16}$: it gives huge numbers instead of an error: "ill-conditioned". A practical person looks at the lines: nearly parallel: do not trust the result.

**Best compromise** (least squares) exists: x + 2y = 3.4: both slightly wrong.
:::remember **r(A) < r(A|b) → no solution.**
```

```remember
- Equal ranks = consistent. Rank = number of unknowns = unique.
- $Ax = 0$ always has $x = 0$; it has more only when $|A| = 0$ (or $r < n$).
- Fewer equations than unknowns: never a unique solution.
- $b$ must be a combination of the columns of $A$ for a solution to exist.
- $r(A^TA) = r(A)$; $r(xx^T) = 1$.
```

```watchout
- "The equations are dependent" does not by itself mean "infinitely many": also check that the right-hand sides agree (equal ranks).
- Rank counts **independent** rows, not non-zero rows of the original matrix.
```

## Exercise 1C

1. Find the rank of $\begin{bmatrix} 2 & 4 \\ 3 & 6 \end{bmatrix}$.
2. Find the rank of $\begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 2 & 3 & 4 \end{bmatrix}$.
3. Find the rank of $\begin{bmatrix} 1 & 2 & 3 & 4 \\ 2 & 4 & 6 & 8 \\ 3 & 6 & 9 & 12 \end{bmatrix}$.
4. Are $[1, 2, 3]^T$, $[2, 5, 7]^T$ and $[1, 3, 4]^T$ linearly independent?
5. For what $k$ are $[1, k]^T$ and $[k, 4]^T$ linearly dependent?
6. Solve $2x + y = 5$, $x - y = 1$.
7. For what $k$ does $x + y = 2$, $3x + 3y = k$ have infinitely many solutions? What happens for other $k$?
8. For what $\lambda$ does $x + 2y = 0$, $3x + \lambda y = 0$ have a non-trivial solution?
9. $A$ is $5 \times 3$ with rank 3. What is the rank of $A^TA$? Is $A^TA$ invertible?
10. A system of 4 equations in 6 unknowns has $r(A) = r(A|b) = 4$. How many free variables are there?

**Answers:** 1. 1 2. 2 3. 1 4. No ($[2,5,7] = [1,2,3] + [1,3,4]$) 5. $k = 2$ or $k = -2$ 6. $x = 2$, $y = 1$ 7. $k = 6$; no solution when $k \ne 6$ 8. $\lambda = 6$ 9. 3; yes ($A^TA$ is $3 \times 3$ with rank 3) 10. 2
