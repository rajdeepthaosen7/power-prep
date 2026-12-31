A **matrix** is a set of numbers arranged in rows and columns inside brackets. In electrical engineering a matrix stores the coefficients of many equations at once: node equations, the $Y_{bus}$ of a power system, the $A$ matrix of a state model. GATE asks about matrices in almost every paper, so this chapter starts from zero and goes step by step.

## What a matrix is

```definition
- **Matrix:** numbers arranged in $m$ rows (across) and $n$ columns (down). Example: $A = \begin{bmatrix} 2 & 5 & 1 \\ 0 & 3 & 4 \end{bmatrix}$ has 2 rows and 3 columns.
- **Order:** "rows × columns", written $m \times n$. The matrix above is of order $2 \times 3$.
- **Element $a_{ij}$:** the number in row $i$ and column $j$. Above, $a_{12} = 5$ (row 1, column 2) and $a_{23} = 4$.
- **Square matrix:** same number of rows and columns ($n \times n$). Its **main diagonal** is $a_{11}, a_{22}, \dots, a_{nn}$ (top-left to bottom-right).
```

```example Worked example 1: building a matrix from a rule
Write the $2 \times 2$ matrix with $a_{ij} = i + 2j$.
:::given $\given{a_{ij} = i + 2j}$, $i = 1, 2$ and $j = 1, 2$
:::find the matrix
:::idea i is the row, j is the seat in the row. Put both numbers into the rule.
:::step Row 1: $i = 1$.
$a_{11} = 1 + 2 = 3$, $a_{12} = 1 + 4 = 5$
:::step Row 2: $i = 2$.
$a_{21} = 2 + 2 = 4$, $a_{22} = 2 + 4 = 6$
:::answer $\ans{A = \begin{bmatrix} 3 & 5 \\ 4 & 6 \end{bmatrix}}$
:::more **Cinema tickets:** "row 2, seat 1": first the row, then the seat. $a_{21}$ and $a_{12}$ are two different seats.

**Wrong turns**
- i and j exchanged: 3, 4 / 5, 6: the transpose.
- Counting from 0, as in Java: in maths it begins with 1.

**What does the rule tell without writing it out?** Going one step right adds 2, one step down adds 1. For a 100 × 100 matrix the last entry is 300.

**Sum of all entries** (a favourite GATE form): each i appears twice, each j twice: $2(1 + 2) + 2\times2(1 + 2) = 6 + 12 = 18$ ✓ (3 + 5 + 4 + 6).

**Types you see in the rule**

| rule | type |
|---|---|
| i + j, i·j | symmetric |
| i − j | skew-symmetric |
| 0 for i > j | upper triangular |
| i·j | also rank 1 |

**Here** $i + 2j$: neither symmetric nor skew.
:::remember **First row, then column.**
```

## Types of matrices

| Name | What it looks like | Example |
|---|---|---|
| Row matrix | only one row ($1 \times n$) | $[1 \;\; 4 \;\; 7]$ |
| Column matrix (column vector) | only one column ($n \times 1$) | $\begin{bmatrix} 2 \\ 5 \end{bmatrix}$ |
| Zero (null) matrix $O$ | every element 0 | $\begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$ |
| Diagonal matrix | square; every element off the main diagonal is 0 | $\begin{bmatrix} 3 & 0 \\ 0 & -2 \end{bmatrix}$ |
| Scalar matrix | diagonal, with all diagonal elements equal | $\begin{bmatrix} 5 & 0 \\ 0 & 5 \end{bmatrix}$ |
| Identity (unit) matrix $I$ | diagonal, with every diagonal element 1 | $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ |
| Upper triangular | square; every element **below** the diagonal is 0 | $\begin{bmatrix} 1 & 4 \\ 0 & 3 \end{bmatrix}$ |
| Lower triangular | square; every element **above** the diagonal is 0 | $\begin{bmatrix} 1 & 0 \\ 4 & 3 \end{bmatrix}$ |

## Adding matrices and multiplying by a number

- Two matrices can be added only if they have the **same order**. Add the elements in the same places: $(A + B)_{ij} = a_{ij} + b_{ij}$.
- Multiplying by a number $k$ (a **scalar**) multiplies **every** element by $k$.

## Multiplying two matrices

$AB$ is defined only when the **number of columns of $A$ = number of rows of $B$**. If $A$ is $m \times n$ and $B$ is $n \times p$, then $AB$ is $m \times p$.

```formula
- Element in row $i$, column $j$ of $AB$ = (row $i$ of $A$) · (column $j$ of $B$): multiply in pairs and add.
- $(m \times n)(n \times p) = (m \times p)$. The two inside numbers must match; the outside numbers give the order.
- $AB \ne BA$ in general. $A(BC) = (AB)C$. $A(B + C) = AB + AC$. $AI = IA = A$.
```

### Why rows meet columns

Rows times columns looks like a strange rule. It comes from two simple uses.

**A bill.** You buy 2 pens and 3 books. In shop 1 a pen costs ₹10 and a book ₹50. In shop 2 the prices are ₹12 and ₹45. The bill in shop 1 is $2\times10 + 3\times50$: (your row) meets (the shop's column), multiply in pairs and add. With several buyers (rows) and several shops (columns), you get a whole table of bills. That table is the product.

**A machine.** A matrix takes a point $x$ and moves it to $Ax$. Feed in the unit arrow $[1, 0]^T$, and out comes the **first column** of $A$. Feed in $[0, 1]^T$ and you get the second column. So the columns tell where the two unit arrows land, and everything else follows, because every point is made of these two.

![A matrix moves the unit square: its columns are the places where the two unit arrows land](fig:la-machine)

Now let $B$ work first and then $A$. The result is $A(Bx)$, and $AB$ is the one matrix that does both jobs in one go. This explains three things at once:

- **$AB\ne BA$.** Putting on socks and then shoes is not the same as shoes and then socks.
- **The inside numbers must match.** What comes out of $B$ must fit into $A$.
- **$(AB)^T = B^TA^T$ and later $(AB)^{-1} = B^{-1}A^{-1}$ turn the order round.** To undo socks and shoes, the shoes come off first.

```example Worked example 2: multiplying two 2 × 2 matrices
Find $AB$ for $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 0 \\ 1 & 5 \end{bmatrix}$.
:::given $\given{A}$ and $\given{B}$, both $2 \times 2$
:::find $\find{AB}$
:::idea Each box of the answer is one row meeting one column: multiply in pairs and add.
:::step Row 1 of A with column 1 of B.
$1 \times 2 + 2 \times 1 = 4$
:::step Row 1 of A with column 2 of B.
$1 \times 0 + 2 \times 5 = 10$
:::step Row 2 of A with column 1 of B.
$3 \times 2 + 4 \times 1 = 10$
:::step Row 2 of A with column 2 of B.
$3 \times 0 + 4 \times 5 = 20$
:::answer $\ans{AB = \begin{bmatrix} 4 & 10 \\ 10 & 20 \end{bmatrix}}$
Check $BA$ yourself: it is $\begin{bmatrix} 2 & 4 \\ 16 & 22 \end{bmatrix}$, which is different. Order matters.
:::more **Shopping lists:** rows of A: what two people buy (1 pen and 2 books; 3 pens and 4 books). Columns of B: the prices in two shops. The product: who pays how much in which shop.

**Wrong turns**
- Box times box: 2, 0 / 3, 20: this is not the matrix product.
- Column times row: gives BA.

**Quick tests without the full product:** $|AB| = |A||B| = (-2)(10) = -20$: and $4\times20 - 10\times10 = -20$ ✓. Trace of AB = trace of BA: 24 = 24 ✓. Both tests kill wrong options in seconds.

**What stays true?** $(AB)C = A(BC)$, $A(B + C) = AB + AC$, $(AB)^T = B^TA^T$: the order turns round. $AB = 0$ does **not** mean that one of them is 0.

**How many multiplications?** For (m×n)(n×p): m·n·p: here 8. GATE asks for the best order of brackets with three matrices.
:::remember **Row × column. AB ≠ BA.**
```

```example Worked example 3: a column times a row
$x = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$. Find $x^T x$ and $x x^T$.
:::given $\given{x}$ is $3 \times 1$, so $x^T = [1 \;\; 2 \;\; 3]$ is $1 \times 3$
:::find $\find{x^Tx}$ and $\find{xx^T}$
:::idea The inner sizes must be the same and vanish; the outer ones remain.
:::step $x^Tx$ is $(1 \times 3)(3 \times 1) = 1 \times 1$: a single number.
$1 + 4 + 9 = 14$
:::step $xx^T$ is $(3 \times 1)(1 \times 3) = 3 \times 3$. Row $i$ = $x_i$ times the row $[1 \;\; 2 \;\; 3]$.
row 1: $[1 \;\; 2 \;\; 3]$, row 2: $[2 \;\; 4 \;\; 6]$, row 3: $[3 \;\; 6 \;\; 9]$
:::answer $\ans{x^Tx = 14}$ (the square of the length of $x$); $\ans{xx^T}$ is a $3 \times 3$ matrix whose rows are all multiples of one row.
This kind of matrix ($xx^T$) has **rank 1**: you will meet it again in the rank topic.
:::more **Two ways to multiply an arrow with itself:** one squeezes it to its length, the other spreads it out to a table.

**Wrong turns**
- Both 3 × 3, or both numbers.
- $x\,x$: not possible: (3×1)(3×1).
- "Rank 3, as it is 3 × 3".

**The matrix $xx^T$ in a nutshell:** rank 1, determinant 0, symmetric, trace = 14 = $x^Tx$ ✓. Its eigenvalues: 14, 0, 0; the eigenvector to 14 is x itself: $xx^Tx = x(x^Tx) = 14x$. GATE has asked every one of these.

**Two different vectors:** $xy^T$: also rank 1, trace = $y^Tx$.

**With $I + xx^T$:** eigenvalues 15, 1, 1: determinant 15: one more favourite.

**Backwards:** if you see a matrix whose rows are multiples of one row, write it as column × row: then all questions are done in the head.
:::remember **(m×n)(n×p) = m×p. xᵀx is a number, xxᵀ a matrix of rank 1.**
```

## Transpose and trace

```definition
- **Transpose $A^T$:** rows become columns. $(A^T)_{ij} = a_{ji}$. A $2 \times 3$ matrix has a $3 \times 2$ transpose.
- **Trace:** for a square matrix, the sum of the main-diagonal elements. $\text{tr}\begin{bmatrix} 3 & 1 \\ 7 & -5 \end{bmatrix} = 3 + (-5) = -2$.
```

```formula
- $(A^T)^T = A$, $\quad (A + B)^T = A^T + B^T$, $\quad (kA)^T = kA^T$, $\quad (AB)^T = B^TA^T$ (order reverses).
- $\text{tr}(A + B) = \text{tr}A + \text{tr}B$, $\quad \text{tr}(kA) = k\,\text{tr}A$, $\quad \text{tr}(AB) = \text{tr}(BA)$.
```

**Why is $\text{tr}(AB) = \text{tr}(BA)$?** The trace of $AB$ adds up all products $a_{ij}b_{ji}$ (row $i$ of $A$ with column $i$ of $B$, for every $i$). The trace of $BA$ adds up all $b_{ji}a_{ij}$. These are the same products, only collected in another order.

## Symmetric and skew-symmetric matrices

```definition
- **Symmetric:** $A^T = A$, that is $a_{ij} = a_{ji}$. The matrix is a mirror image about its main diagonal. Example: $\begin{bmatrix} 2 & 7 \\ 7 & 1 \end{bmatrix}$.
- **Skew-symmetric:** $A^T = -A$, that is $a_{ij} = -a_{ji}$. Putting $i = j$ gives $a_{ii} = -a_{ii}$, so **every diagonal element is 0**. Example: $\begin{bmatrix} 0 & 3 \\ -3 & 0 \end{bmatrix}$.
```

```formula
- Any square $A$ = symmetric part + skew part: $A = \tfrac12(A + A^T) + \tfrac12(A - A^T)$.
- $AA^T$ and $A^TA$ are always symmetric.
- For a real skew-symmetric $A$ and any real column $x$: $x^TAx = 0$.
```

Why is $x^TAx = 0$ for a skew-symmetric $A$? The number $x^TAx$ is $1 \times 1$, so it equals its own transpose: $x^TAx = (x^TAx)^T = x^TA^Tx = -x^TAx$. A number that equals its own negative is 0.

```example Worked example 4: symmetric or skew-symmetric? (GATE 2022 style)
$A$ is $3 \times 3$ with $a_{ij} = (i - j)^3$. What type is it?
:::given $\given{a_{ij} = (i - j)^3}$
:::find the type of $A$
:::idea Exchange i and j, and see what changes.
:::step Diagonal: $i = j$.
$a_{ii} = 0^3 = 0$
:::step Swap $i$ and $j$.
$a_{ji} = (j - i)^3 = -(i - j)^3 = -a_{ij}$
:::answer $\ans{A^T = -A}$: $A$ is **skew-symmetric**. The matrix is $\begin{bmatrix} 0 & -1 & -8 \\ 1 & 0 & -1 \\ 8 & 1 & 0 \end{bmatrix}$.
:::more **A tug of war table:** what i wins against j, j loses against i; against himself nobody wins: zeros on the diagonal.

**Wrong turns**
- Symmetric: true for $(i - j)^2$: even power.
- Diagonal overlooked: a skew matrix must have zeros there.

**What follows at once?** Order 3 is odd: $|A^T| = |-A| = (-1)^3|A|$: so |A| = −|A| = 0: singular. No calculation. (For even order the determinant is a perfect square.)

**Eigenvalues:** zero or purely imaginary: here $0, \pm j\sqrt{1 + 64 + 1} = \pm j8.12$.

**Every matrix is a sum of both:** $\frac12(A + A^T)$ symmetric, $\frac12(A - A^T)$ skew.

**And $x^TAx = 0$** for every x, if A is skew: another line in GATE.

**In our field:** the cross product $\vec\omega\times\vec r$ is just such a matrix.
:::remember **a_ji = −a_ij and zeros on the diagonal → skew-symmetric.**
```

## Matrices with complex numbers

For complex matrices, the **conjugate transpose** $A^* = \bar A^T$ (take the conjugate of every element, then transpose) plays the role of the transpose.

```definition
- **Hermitian:** $A^* = A$. Diagonal elements are real. A real symmetric matrix is Hermitian.
- **Skew-Hermitian:** $A^* = -A$. Diagonal elements are 0 or purely imaginary.
- **Unitary:** $A^*A = I$. A real unitary matrix is called **orthogonal** ($A^TA = I$).
```

## Powers of a matrix

For a square matrix, $A^2 = AA$, $A^3 = AAA$, and so on. Some special names:

```definition
- **Idempotent:** $A^2 = A$. Example: $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$.
- **Involutory:** $A^2 = I$. Example: $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.
- **Nilpotent:** $A^k = O$ for some whole number $k$. Example: $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ (its square is $O$).
```

```remember
- $AB$ needs (columns of $A$) = (rows of $B$); the answer has the rows of $A$ and the columns of $B$.
- $AB \ne BA$ in general, and $AB = O$ does **not** mean $A = O$ or $B = O$.
- $(AB)^T = B^TA^T$: the order reverses.
- Skew-symmetric: diagonal all zero, and $x^TAx = 0$.
- $x^Tx$ is a number (length squared); $xx^T$ is a matrix of rank 1.
```

```watchout
- $(A + B)^2 = A^2 + AB + BA + B^2$, not $A^2 + 2AB + B^2$, unless $AB = BA$.
- A $2 \times 3$ matrix has no trace, no determinant and no inverse: those need a square matrix.
```

## Exercise 1A

1. Write the $2 \times 3$ matrix with $a_{ij} = 2i - j$.
2. $A = \begin{bmatrix} 2 & -1 \\ 0 & 3 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 4 \\ 2 & -2 \end{bmatrix}$. Find $AB$ and $BA$.
3. If $A$ is $3 \times 4$ and $B$ is $4 \times 2$, what is the order of $AB$? Is $BA$ defined?
4. Find the trace of $\begin{bmatrix} 4 & 9 & 1 \\ 2 & -6 & 0 \\ 5 & 3 & 7 \end{bmatrix}$.
5. Write $A = \begin{bmatrix} 3 & 5 \\ 1 & 2 \end{bmatrix}$ as a symmetric matrix plus a skew-symmetric matrix.
6. Show that $A = \begin{bmatrix} 2 & -2 \\ 1 & -1 \end{bmatrix}$ is idempotent.
7. $u = \begin{bmatrix} 2 \\ -1 \end{bmatrix}$. Find $u^Tu$ and $uu^T$.
8. $A = \begin{bmatrix} 0 & 4 \\ -4 & 0 \end{bmatrix}$ and $x = \begin{bmatrix} 3 \\ 7 \end{bmatrix}$. Find $x^TAx$ without long working.
9. Find $A^2$ and $A^3$ for $A = \begin{bmatrix} 0 & 2 & 5 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{bmatrix}$. What kind of matrix is $A$?
10. For which value of $k$ is $\begin{bmatrix} 0 & k & 2 \\ -3 & 0 & -1 \\ -2 & 1 & 0 \end{bmatrix}$ skew-symmetric?

**Answers:** 1. $\begin{bmatrix} 1 & 0 & -1 \\ 3 & 2 & 1 \end{bmatrix}$ 2. $AB = \begin{bmatrix} 0 & 10 \\ 6 & -6 \end{bmatrix}$, $BA = \begin{bmatrix} 2 & 11 \\ 4 & -8 \end{bmatrix}$ 3. $3 \times 2$; $BA$ is not defined ($2 \ne 3$) 4. 5 5. $\begin{bmatrix} 3 & 3 \\ 3 & 2 \end{bmatrix} + \begin{bmatrix} 0 & 2 \\ -2 & 0 \end{bmatrix}$ 6. $A^2 = \begin{bmatrix} 2 & -2 \\ 1 & -1 \end{bmatrix} = A$ 7. $u^Tu = 5$, $uu^T = \begin{bmatrix} 4 & -2 \\ -2 & 1 \end{bmatrix}$ 8. 0 ($A$ is skew-symmetric) 9. $A^2 = \begin{bmatrix} 0 & 0 & 6 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$, $A^3 = O$; nilpotent 10. $k = 3$
