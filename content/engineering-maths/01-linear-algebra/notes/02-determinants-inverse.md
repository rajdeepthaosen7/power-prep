The **determinant** of a square matrix is one number worked out from its elements. It tells at once whether the matrix has an inverse, whether a set of equations has a unique answer, and (later) what the product of the eigenvalues is. It is written $|A|$ or $\det A$.

## What the determinant means

A matrix moves the unit square to a parallelogram whose sides are its two columns. **The determinant is the area of that parallelogram**, with a sign. If it is 6, every shape becomes 6 times as large. If it is 0, the square has been squashed flat into a line. If it is negative, the shape has also been turned over, like a glove turned inside out.

![The columns (a, c) and (b, d) span a parallelogram; its area is ad − bc](fig:la-area)

**Where does $ad - bc$ come from?** Put the parallelogram with sides $(a, c)$ and $(b, d)$ into the big rectangle of width $a + b$ and height $c + d$. The rectangle has area $(a + b)(c + d) = ac + ad + bc + bd$. Around the parallelogram there is waste: two triangles of area $\tfrac12ac$ each, two of $\tfrac12bd$ each, and two small rectangles $bc$ each. Take them away:

$$ac + ad + bc + bd - ac - bd - 2bc = ad - bc$$

In three dimensions it is the volume of the slanted box. This one picture explains nearly every property below.

## Determinant of a 2 × 2 and a 3 × 3 matrix

```formula
- $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$ (down-right product minus up-right product).
- $3 \times 3$, expanding along row 1:
$$\begin{vmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3 \end{vmatrix} = a_1(b_2c_3 - b_3c_2) - a_2(b_1c_3 - b_3c_1) + a_3(b_1c_2 - b_2c_1)$$
- Signs for expansion follow the chessboard pattern $\begin{smallmatrix} + & - & + \\ - & + & - \\ + & - & + \end{smallmatrix}$. You may expand along **any** row or column; pick the one with most zeros.
```

```definition
- **Minor $M_{ij}$:** the determinant left after deleting row $i$ and column $j$.
- **Cofactor $C_{ij}$:** $(-1)^{i+j}M_{ij}$, the minor with the chessboard sign.
- **Singular matrix:** $|A| = 0$. **Non-singular:** $|A| \ne 0$.
```

```example Worked example 1: a 3 × 3 determinant
Find $\begin{vmatrix} 2 & 1 & 3 \\ 0 & 4 & 1 \\ 1 & 2 & 0 \end{vmatrix}$.
:::given the $3 \times 3$ matrix above
:::find its determinant
:::idea Break the big one into small 2 × 2 ones along a row.
:::step Expand along row 1. First term: $2 \times (4 \cdot 0 - 1 \cdot 2)$.
$2 \times (-2) = -4$
:::step Second term (minus sign): $-1 \times (0 \cdot 0 - 1 \cdot 1)$.
$-1 \times (-1) = 1$
:::step Third term: $3 \times (0 \cdot 2 - 4 \cdot 1)$.
$3 \times (-4) = -12$
:::step Add.
$-4 + 1 - 12 = -15$
:::answer $\ans{|A| = -15}$
:::more **What is this number?** The volume of the box spanned by the three rows; minus: it is a mirror image.

**Shorter way:** column 1 has a zero: $2(0 - 2) + 1(1\cdot1 - 3\cdot4) = -4 - 11 = -15$ ✓: only two small ones.

**Wrong turns**
- Middle sign forgotten: −17.
- Small determinant turned: bc − ad.
- Sarrus rule used for 4 × 4: works only for 3 × 3.

**What changes the value?**

| do | value |
|---|---|
| exchange two rows | sign turns |
| row × k | × k |
| whole matrix × k (3 × 3) | × k³ |
| add a multiple of another row | nothing |
| transpose | nothing |

**So** $|2A| = 8\times(-15) = -120$; $|A^{-1}| = -\dfrac{1}{15}$; $|\text{adj}A| = |A|^2 = 225$: three questions from one number: the most frequent traps in this chapter.
:::remember **Signs + − +.** Take the row with the most zeros.
```

## Properties that save time

```formula
- Triangular or diagonal matrix: $|A|$ = **product of the diagonal elements**.
- $|A^T| = |A|$, $\quad |AB| = |A|\,|B|$, $\quad |A^n| = |A|^n$, $\quad |A^{-1}| = 1/|A|$.
- $|kA| = k^n|A|$ for an $n \times n$ matrix (every row gets a factor $k$).
- Two equal rows (or columns), or one row a multiple of another, or a row of zeros: $|A| = 0$.
- Swapping two rows changes the sign. Adding a multiple of one row to another changes nothing.
- Skew-symmetric matrix of **odd** order: $|A| = 0$.
```

### Why these are true

- **$|AB| = |A||B|$:** first areas grow $|B|$ times, then $|A|$ times.
- **$|A^{-1}| = 1/|A|$:** going back must undo the growth.
- **$|kA| = k^n|A|$:** every one of the $n$ sides grows $k$ times. A square with twice the side has 4 times the area, a cube 8 times the volume.
- **Equal or proportional rows give 0:** two sides lie on one line, so the shape is flat.
- **Adding a multiple of one row to another changes nothing:** this pushes a parallelogram over sideways, like a pack of cards. Base and height stay, so the area stays.
- **Swapping two rows changes the sign:** the shape is turned over.
- **Triangular: product of the diagonal.** With pushes like these you can clear everything off the diagonal without changing the area. A plain box is left, with the diagonal numbers as sides.
- **Skew-symmetric of odd order: 0.** $|A| = |A^T| = |-A| = (-1)^n|A|$. For odd $n$ this says $|A| = -|A|$.

```example Worked example 2: a triangular determinant (GATE 2002 style)
Find $\begin{vmatrix} 1 & 0 & 0 & 0 \\ 100 & 1 & 0 & 0 \\ 100 & 200 & 1 & 0 \\ 100 & 200 & 300 & 1 \end{vmatrix}$.
:::given a lower triangular $4 \times 4$ matrix
:::find its determinant
:::idea With zeros on one side, every other product dies.
:::step Triangular: multiply the diagonal. $\fx{|A| = a_{11}a_{22}a_{33}a_{44}}$
$1 \times 1 \times 1 \times 1$
:::answer $\ans{|A| = 1}$. The big numbers below the diagonal do not matter.
:::more **The big numbers are only make-up:** as soon as one looks for a product without a zero, only the diagonal is left.

**Wrong turns**
- 0: "so many zeros".
- Calculating with 100 × 200 × 300: the examiner hopes you do.

**This works for** upper triangular, lower triangular and diagonal, any size. And the eigenvalues of such a matrix are also just the diagonal entries: here 1, 1, 1, 1.

**How is it used?** To find any large determinant: make zeros below the diagonal by adding rows (value unchanged), then multiply: this is what a computer does. Example: rows (1, 2), (3, 4): R₂ − 3R₁: (0, −2): 1 × (−2) = −2 ✓.

**Block form:** $\begin{vmatrix} A & 0 \\ C & D \end{vmatrix} = |A||D|$: the same thought with blocks: worth looking for in 4 × 4 questions.
:::remember **Triangular: only multiply the diagonal.**
```

```example Worked example 3: finding x that makes a matrix singular
For what $x$ is $\begin{bmatrix} 2 & x \\ 3 & 6 \end{bmatrix}$ singular?
:::given $\given{|A| = 0}$
:::find $\find{x}$
:::idea Singular means: the rows say the same thing.
:::step $ad - bc = 0$.
$2 \times 6 - 3x = 0$
:::step Solve.
$12 = 3x$, $x = 4$
:::answer $\ans{x = 4}$. Then row 1 is $\tfrac23$ of row 2.
:::more **Same road, other scale:** (3, 6) and (2, 4): both say "the second is twice the first".

**Without a determinant:** 6 is 2 × 3, so x = 2 × 2 = 4 ✓.

**Wrong turns**
- $2\times3 - 6x$: wrong diagonal.
- x = −4: sign.

**What does singular mean elsewhere?** No inverse; rank below 2; one eigenvalue is zero; $Ax = 0$ has solutions other than 0; $Ax = b$ has none or endless many. Five sentences for the same fact: GATE changes the words.

**With a parameter in the diagonal:** $\begin{vmatrix} 2 - x & 3 \\ 1 & 4 - x \end{vmatrix} = 0$: $x^2 - 6x + 5 = 0$: x = 1, 5: these are just the eigenvalues.

**In networks:** a singular matrix means: one equation was written twice, or a loop of ideal voltage sources.
:::remember **|A| = 0.**
```

## The inverse of a matrix

```definition
- **Inverse $A^{-1}$:** the matrix with $AA^{-1} = A^{-1}A = I$. It exists **only** when $|A| \ne 0$ (non-singular).
- **Adjoint $\text{adj}\,A$:** the transpose of the matrix of cofactors.
```

```formula
- $A^{-1} = \dfrac{\text{adj}\,A}{|A|}$.
- $2 \times 2$ shortcut: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$ (swap the diagonal, change the sign of the other two, divide by the determinant).
- $(AB)^{-1} = B^{-1}A^{-1}$, $\quad (A^T)^{-1} = (A^{-1})^T$, $\quad (kA)^{-1} = \tfrac1k A^{-1}$.
- Diagonal matrix: invert each diagonal element.
- $A\,\text{adj}A = |A|I$, $\quad |\text{adj}A| = |A|^{n-1}$.
```

### Where the formula comes from

The inverse undoes the matrix. If $|A| = 0$, the square was squashed onto a line. Many points landed on the same spot, and nobody can say where each came from. **So a flat matrix cannot be undone.** That is the whole reason behind "$|A| \ne 0$".

For $2\times2$, just solve the two equations $ax + by = p$ and $cx + dy = q$. Multiply the first by $d$, the second by $b$, and subtract: $(ad - bc)x = dp - bq$. In the same way $(ad - bc)y = -cp + aq$. Read off the numbers in front of $p$ and $q$:

$$\begin{bmatrix} x \\ y \end{bmatrix} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}\begin{bmatrix} p \\ q \end{bmatrix}$$

For larger sizes: a row times **its own** cofactors gives $|A|$ (that is how you expand). A row times the cofactors of **another** row is the expansion of a matrix with two equal rows, so it gives 0. Therefore $A\cdot\text{adj}A = |A|I$, and dividing by $|A|$ gives the inverse. Take determinants on both sides: $|A||\text{adj}A| = |A|^n$, so $|\text{adj}A| = |A|^{n-1}$.

```example Worked example 4: inverse of a 2 × 2 matrix
Find the inverse of $A = \begin{bmatrix} 4 & 7 \\ 2 & 6 \end{bmatrix}$.
:::given $\given{A}$
:::find $\find{A^{-1}}$
:::idea Turn the matrix round and divide by its size.
:::step Determinant.
$4 \times 6 - 7 \times 2 = 10$
:::step Swap the diagonal, change the signs of the others.
$\begin{bmatrix} 6 & -7 \\ -2 & 4 \end{bmatrix}$
:::step Divide by 10.
$\begin{bmatrix} 0.6 & -0.7 \\ -0.2 & 0.4 \end{bmatrix}$
:::answer $\ans{A^{-1} = \begin{bmatrix} 0.6 & -0.7 \\ -0.2 & 0.4 \end{bmatrix}}$
Check: row 1 of $A$ times column 1 of $A^{-1}$: $4(0.6) + 7(-0.2) = 2.4 - 1.4 = 1$.
:::more **Undo:** A maps (1, 0) to (4, 2). The inverse must bring (4, 2) back: $0.6\times4 - 0.7\times2 = 1$, $-0.2\times4 + 0.4\times2 = 0$ ✓.

**Wrong turns**
- Swapping the wrong pair or changing the wrong signs: remember: **diagonal changes places, the others change signs**.
- Forgetting to divide by 10.
- Taking 1/4, 1/7 and so on, box by box.

**Check by determinant:** $0.6\times0.4 - 0.7\times0.2 = 0.1 = \dfrac{1}{10}$ ✓.

**Use:** $4x + 7y = 1$, $2x + 6y = 3$: $x = 0.6 - 2.1 = -1.5$, $y = -0.2 + 1.2 = 1$.

**In control and networks** this 2 × 2 rule is needed daily: $(sI - A)^{-1}$, Z from Y parameters: $z_{11} = \dfrac{y_{22}}{\Delta y}$: exactly the exchanged diagonal!

**Rules:** $(AB)^{-1} = B^{-1}A^{-1}$, $(A^T)^{-1} = (A^{-1})^T$.
:::remember **Swap the diagonal, change the two signs, divide by |A|.**
```

```example Worked example 5: inverse of a 3 × 3 matrix by the adjoint
Find the inverse of $S = \begin{bmatrix} 1 & -1 & 0 \\ 1 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$.
:::given $\given{S}$
:::find $\find{S^{-1}}$
:::idea For 3 × 3: all cofactors, then exchange rows and columns, then divide.
:::step Determinant along row 3 (two zeros): only $1 \times \begin{vmatrix} 1 & -1 \\ 1 & 1 \end{vmatrix}$.
$|S| = 1 \times (1 + 1) = 2$
:::step Cofactors of row 1: $C_{11} = +(1 \cdot 1 - 1 \cdot 0)$, $C_{12} = -(1 \cdot 1 - 1 \cdot 0)$, $C_{13} = +(1 \cdot 0 - 1 \cdot 0)$.
$1, \; -1, \; 0$
:::step Cofactors of row 2: $C_{21} = -(-1 \cdot 1 - 0 \cdot 0)$, $C_{22} = +(1 \cdot 1 - 0)$, $C_{23} = -(1 \cdot 0 - (-1) \cdot 0)$.
$1, \; 1, \; 0$
:::step Cofactors of row 3: $C_{31} = +(-1 \cdot 1 - 0 \cdot 1)$, $C_{32} = -(1 \cdot 1 - 0 \cdot 1)$, $C_{33} = +(1 \cdot 1 - (-1) \cdot 1)$.
$-1, \; -1, \; 2$
:::step Adjoint = transpose of the cofactor matrix.
$\begin{bmatrix} 1 & 1 & -1 \\ -1 & 1 & -1 \\ 0 & 0 & 2 \end{bmatrix}$
:::step Divide by $|S| = 2$.
$\begin{bmatrix} 0.5 & 0.5 & -0.5 \\ -0.5 & 0.5 & -0.5 \\ 0 & 0 & 1 \end{bmatrix}$
:::answer $\ans{S^{-1} = \tfrac12\begin{bmatrix} 1 & 1 & -1 \\ -1 & 1 & -1 \\ 0 & 0 & 2 \end{bmatrix}}$
Check row 1 of $S$ times column 3 of $S^{-1}$: $1(-0.5) + (-1)(-0.5) + 0(1) = 0$, as it should be (off-diagonal of $I$).
:::more **Two shorter ways**
- **Equations:** $x - y = p$, $x + y + z = q$, $z = r$: so $x + y = q - r$: $x = \frac12(p + q - r)$, $y = \frac12(-p + q - r)$ ✓: rows of the inverse can be read off. With so many zeros this is fastest.
- **Options:** multiply one row of S with one column of each option: usually one check decides.

**Wrong turns**
- Transpose forgotten: (1, −1, 0) as first row.
- Signs of the chessboard: + − + / − + − / + − +.
- |S| from the wrong row: always the one with most zeros.

**What if only one element is asked?** $(A^{-1})_{ij} = \dfrac{C_{ji}}{|A|}$: for row 1, column 3 one needs only $C_{31} = -1$: −0.5 ✓: one small determinant instead of nine. GATE often asks just this.

**Check by determinant:** $|S^{-1}| = \frac12$ ✓.
:::remember **A⁻¹ = (cofactors)ᵀ/|A|.** Don't forget the transpose.
```

```example Worked example 6: which matrix has an inverse? (GATE 2024 style)
Which of these has an inverse? (A) $\begin{bmatrix} 1 & 4 & 8 \\ 0 & 4 & 2 \\ 0.5 & 2 & 4 \end{bmatrix}$ (B) $\begin{bmatrix} 1 & 4 & 8 \\ 0 & 4 & 2 \\ 1 & 2 & 4 \end{bmatrix}$
:::given two $3 \times 3$ matrices
:::find the non-singular one
:::idea First look for rows that are copies of each other.
:::step In (A), row 3 = $0.5 \times$ row 1.
$|A| = 0$, no inverse
:::step (B): expand along column 1: $1(4 \cdot 4 - 2 \cdot 2) + 1(4 \cdot 2 - 8 \cdot 4)$.
$12 + (8 - 32) = -12$
:::answer $\ans{\text{(B) has an inverse}}$ ($|B| = -12 \ne 0$). Look for a row that is a multiple of another before you expand.
:::more **Twins in the class:** if two rows say the same, the class knows less than it seems.

**Wrong turns**
- Row 3 of (B) = (1, 2, 4) and row 1 = (1, 4, 8): "half": true for the last two, but not for the first: look at **all** entries.
- Only looking at rows: columns count too: in (A) and (B) column 3 is not a multiple of column 2: (4, 4, 2) and (8, 2, 4) ✓.

**Signs of singularity to see at a glance**
- a row or column of zeros
- one row a multiple of another
- one row = sum of two others (as in 1 2 3 / 4 5 6 / 7 8 9: middle = mean)
- each row sums to zero: then $A\,[1, 1, 1]^T = 0$
- skew-symmetric of odd order

**The last but one** is the case for every nodal matrix before earthing one node: that is why the Y-bus without a reference has no inverse.
:::remember **|A| ≠ 0 ⇔ inverse exists.**
```

```remember
- Inverse exists $\iff |A| \ne 0$.
- Triangular: determinant = product of the diagonal.
- $|kA| = k^n|A|$, not $k|A|$.
- $(AB)^{-1} = B^{-1}A^{-1}$ and $(AB)^T = B^TA^T$: both reverse the order.
```

```watchout
- In a $3 \times 3$ expansion along row 1 the middle term has a **minus** sign.
- $|A + B| \ne |A| + |B|$ in general.
```

## Exercise 1B

1. Find $\begin{vmatrix} 3 & -2 \\ 5 & 4 \end{vmatrix}$.
2. Find $\begin{vmatrix} 1 & 2 & 0 \\ 3 & -1 & 4 \\ 2 & 0 & 1 \end{vmatrix}$.
3. $|A| = 5$ for a $3 \times 3$ matrix $A$. Find $|2A|$, $|A^T|$, $|A^{-1}|$ and $|A^3|$.
4. For what $x$ is $\begin{bmatrix} x & 3 \\ 4 & x + 1 \end{bmatrix}$ singular?
5. Find the inverse of $\begin{bmatrix} 3 & 1 \\ 5 & 2 \end{bmatrix}$.
6. Find the inverse of $\text{diag}(2, -4, 5)$.
7. Find the determinant of $\begin{bmatrix} 2 & 7 & -3 \\ 0 & -1 & 9 \\ 0 & 0 & 4 \end{bmatrix}$.
8. Find the inverse of $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 0 & 0 & 1 \end{bmatrix}$.
9. $A$ is a $3 \times 3$ skew-symmetric matrix. What is $|A|$?
10. $|A| = 3$ and $|B| = -2$, both $4 \times 4$. Find $|A^{-1}B^T|$ and $|\text{adj}A|$.

**Answers:** 1. 22 2. 9 3. $40$, $5$, $\tfrac15$, $125$ 4. $x = 3$ or $x = -4$ 5. $\begin{bmatrix} 2 & -1 \\ -5 & 3 \end{bmatrix}$ 6. $\text{diag}(\tfrac12, -\tfrac14, \tfrac15)$ 7. $-8$ 8. $\begin{bmatrix} 1 & -2 & 5 \\ 0 & 1 & -4 \\ 0 & 0 & 1 \end{bmatrix}$ 9. 0 10. $-\tfrac23$; $27$
