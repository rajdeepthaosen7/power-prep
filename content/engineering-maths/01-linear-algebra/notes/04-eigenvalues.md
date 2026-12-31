Eigenvalues are the most asked part of GATE EE maths: some question on them comes in nearly every paper. In control systems the eigenvalues of the $A$ matrix are the poles, so they decide stability. This topic is long; go slowly and do every example.

## What eigenvalues and eigenvectors are

When a square matrix $A$ multiplies a vector $x$, the vector usually turns to a new direction. For a few special vectors the direction does not change; the vector only gets stretched or shrunk.

```definition
- **Eigenvector:** a **non-zero** vector $x$ with $Ax = \lambda x$. Multiplying by $A$ only scales it.
- **Eigenvalue $\lambda$:** the scaling number in $Ax = \lambda x$ (it can be negative, zero or complex).
- **Characteristic equation:** $|A - \lambda I| = 0$. Its roots are the eigenvalues. ($|\lambda I - A| = 0$ gives the same roots.)
- An $n \times n$ matrix has exactly $n$ eigenvalues (counting repeats).
```

Why $|A - \lambda I| = 0$? From $Ax = \lambda x$ we get $(A - \lambda I)x = 0$. This homogeneous system has a non-zero answer $x$ only if $|A - \lambda I| = 0$ (topic 3).

![A matrix turns most arrows, but an eigenvector only gets longer or shorter](fig:la-eigen)

**Where you have met them.** Spin a ball: every point moves, but the points on the axis stay. The axis is an eigenvector with $\lambda = 1$. In a control system $\dot x = Ax$, start along an eigenvector, and the state stays on that line and grows or dies as $e^{\lambda t}$. That is why the eigenvalues are the poles.

## Steps to find them

1. Write $|A - \lambda I| = 0$ and solve for $\lambda$.
2. For each $\lambda$, solve $(A - \lambda I)x = 0$ for a non-zero $x$. Any non-zero multiple of an eigenvector is also an eigenvector.

```formula
- $2 \times 2$ shortcut: $\lambda^2 - (\text{trace})\lambda + (\text{determinant}) = 0$.
- $3 \times 3$: $\lambda^3 - (\text{trace})\lambda^2 + (\text{sum of the three diagonal minors})\lambda - |A| = 0$.
- **Sum of eigenvalues = trace. Product of eigenvalues = determinant.**
```

### Why sum = trace and product = determinant

For a $2\times2$ matrix, write out $|A - \lambda I| = (a - \lambda)(d - \lambda) - bc$ and collect:

$$\lambda^2 - (a + d)\lambda + (ad - bc) = 0$$

But if $\lambda_1$ and $\lambda_2$ are the roots, the same equation is $(\lambda - \lambda_1)(\lambda - \lambda_2) = \lambda^2 - (\lambda_1 + \lambda_2)\lambda + \lambda_1\lambda_2$. Compare the two lines. The sum of the roots is $a + d$, the trace. The product is $ad - bc$, the determinant. For larger matrices it works in the same way.

It fits the area picture too: along its eigenvectors the matrix stretches by $\lambda_1$ and by $\lambda_2$, so an area grows $\lambda_1\lambda_2$ times.

```example Worked example 1: eigenvalues from trace and determinant (GATE 2009 style)
A $2 \times 2$ matrix has trace $-2$ and determinant $-35$. Find its eigenvalues.
:::given $\given{\text{trace} = -2}$, $\given{\text{det} = -35}$
:::find the eigenvalues
:::idea Two numbers whose sum and product you know.
:::step $\fx{\lambda^2 - (\text{trace})\lambda + \text{det} = 0}$
$\lambda^2 + 2\lambda - 35 = 0$
:::step Factor: two numbers with product $-35$ and sum $2$.
$(\lambda + 7)(\lambda - 5) = 0$
:::answer $\ans{\lambda = -7 \text{ and } 5}$. Check: $-7 + 5 = -2$ and $(-7)(5) = -35$.
:::remember **Sum = trace, product = determinant.**
```

```example Worked example 2: eigenvalues and eigenvectors of a 2 × 2 matrix
Find them for $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.
:::given $\given{A}$
:::find eigenvalues and eigenvectors
:::idea An eigenvector is a direction that is only stretched, not turned.
:::step Trace $= 7$, determinant $= 12 - 2 = 10$.
$\lambda^2 - 7\lambda + 10 = 0$
:::step Factor.
$(\lambda - 2)(\lambda - 5) = 0$, so $\lambda = 2, 5$
:::step $\lambda = 5$: $(A - 5I)x = 0$ gives row $[-1 \;\; 1]$, so $-x_1 + x_2 = 0$.
$x = [1, 1]^T$
:::step $\lambda = 2$: $(A - 2I)x = 0$ gives row $[2 \;\; 1]$, so $2x_1 + x_2 = 0$.
$x = [1, -2]^T$
:::answer $\ans{\lambda = 5: [1, 1]^T}$ and $\ans{\lambda = 2: [1, -2]^T}$.
Check: $A[1, 1]^T = [5, 5]^T = 5[1, 1]^T$.
:::remember **|A − λI| = 0, then (A − λI)x = 0.**
```

```example Worked example 3: a 3 × 3 matrix
Find the eigenvalues of $A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & -3 & -4 \end{bmatrix}$.
:::given $\given{A}$ (a "companion" matrix, common in state space)
:::find the eigenvalues
:::idea For 3 × 3 use trace, minors and determinant.
:::step Trace.
$0 + 0 - 4 = -4$
:::step Sum of diagonal minors: delete row and column 1, 2, 3 in turn: $(0 \cdot (-4) - 1 \cdot (-3)) + (0 - 0) + (0 - 0)$.
$3$
:::step Determinant: column 1 is all zeros.
$0$
:::step $\fx{\lambda^3 - (\text{tr})\lambda^2 + (\text{minors})\lambda - |A| = 0}$
$\lambda^3 + 4\lambda^2 + 3\lambda = 0$
:::step Factor.
$\lambda(\lambda + 1)(\lambda + 3) = 0$
:::answer $\ans{\lambda = 0, -1, -3}$
:::remember **λ³ − (trace)λ² + (minors)λ − |A| = 0.**
```

## Properties: learn this table

If $A$ has eigenvalue $\lambda$ with eigenvector $x$:

| Matrix | Eigenvalue | Eigenvector |
|---|---|---|
| $kA$ | $k\lambda$ | same $x$ |
| $A + kI$ | $\lambda + k$ | same $x$ |
| $A^m$ | $\lambda^m$ | same $x$ |
| $A^{-1}$ (if $\lambda \ne 0$) | $1/\lambda$ | same $x$ |
| any polynomial $f(A)$ | $f(\lambda)$ | same $x$ |
| $e^A$ | $e^\lambda$ | same $x$ |
| $A^T$ | $\lambda$ (same values) | usually different |
| $\text{adj}\,A$ | $|A|/\lambda$ | same $x$ |

```formula
- Triangular or diagonal matrix: eigenvalues = **diagonal elements**.
- $A$ is singular $\iff$ at least one eigenvalue is 0.
- Real symmetric matrix: all eigenvalues are **real**; eigenvectors for different eigenvalues are **orthogonal** ($x_1^Tx_2 = 0$).
- Real skew-symmetric matrix: eigenvalues are 0 or purely imaginary ($\pm j\beta$).
- Orthogonal (or unitary) matrix: every eigenvalue has $|\lambda| = 1$.
- Idempotent ($A^2 = A$): eigenvalues are only 0 or 1. Nilpotent ($A^k = O$): all eigenvalues are 0.
- If $P^3 = P$, every eigenvalue satisfies $\lambda^3 = \lambda$: $\lambda \in \{0, 1, -1\}$.
- $n \times n$ matrix with every element 1: eigenvalues $n, 0, 0, \dots, 0$ (it is $xx^T$ with $x$ all ones).
- Rank-one matrix $xx^T$: one eigenvalue $x^Tx$, all others 0.
- Real $A$: complex eigenvalues come in conjugate pairs $a \pm jb$.
```

### Why each line is true

Don't learn the table. Every line starts from $Ax = \lambda x$.

- **$A^2$:** apply $A$ again: $A(Ax) = A(\lambda x) = \lambda(Ax) = \lambda^2x$. On its own direction the matrix acts like a plain number, so any polynomial of $A$ acts like the same polynomial of $\lambda$.
- **$A^{-1}$:** multiply $Ax = \lambda x$ by $A^{-1}$: $x = \lambda A^{-1}x$, so $A^{-1}x = \tfrac1\lambda x$.
- **$A + kI$:** $Ax + kx = (\lambda + k)x$.
- **$A^T$:** $|A^T - \lambda I| = |(A - \lambda I)^T| = |A - \lambda I|$. Same equation, same roots.
- **Triangular:** $|A - \lambda I|$ is the product of $(a_{ii} - \lambda)$.
- **Singular:** the product of the eigenvalues is $|A| = 0$, so one of them is 0.
- **Symmetric, eigenvectors at right angles:** $\lambda_1x_1^Tx_2 = (Ax_1)^Tx_2 = x_1^TA^Tx_2 = x_1^TAx_2 = \lambda_2x_1^Tx_2$. If $\lambda_1 \ne \lambda_2$, this can hold only if $x_1^Tx_2 = 0$.
- **Symmetric, eigenvalues real:** for $2\times2$ the part under the root is $(a + d)^2 - 4(ad - b^2) = (a - d)^2 + 4b^2$. A sum of squares is never negative.
- **Orthogonal, $|\lambda| = 1$:** it keeps every length, so it can stretch nothing.
- **Idempotent:** $\lambda^2 = \lambda$, so 0 or 1. **Nilpotent:** $\lambda^k = 0$, so 0.
- **All ones, $n\times n$:** each row adds up to $n$, so $[1, 1, \dots, 1]^T$ is stretched $n$ times. The rank is 1, so all other eigenvalues are 0.

```example Worked example 4: eigenvalues of a polynomial in A (GATE 2016 style)
$A$ ($2 \times 2$) has eigenvalues $1$ and $-2$ with eigenvectors $x_1$ and $x_2$. Find the eigenvalues and eigenvectors of $B = A^2 - 3A + 4I$.
:::given $\given{\lambda = 1, -2}$
:::find eigenvalues and eigenvectors of $\find{B}$
:::idea On its own direction the matrix acts as a plain number, so put the number in.
:::step $\fx{f(\lambda) = \lambda^2 - 3\lambda + 4}$ at $\lambda = 1$.
$1 - 3 + 4 = 2$
:::step At $\lambda = -2$.
$4 + 6 + 4 = 14$
:::step A polynomial in $A$ keeps the eigenvectors.
$x_1$ and $x_2$
:::answer $\ans{2 \text{ and } 14}$, with the same eigenvectors $x_1$ and $x_2$.
:::remember **f(A) has eigenvalues f(λ), same vectors.**
```

```example Worked example 5: determinant without the matrix (GATE 2018 style)
A non-singular $2 \times 2$ matrix has $\text{tr}(A) = 4$ and $\text{tr}(A^2) = 5$. Find $|A|$.
:::given $\given{\lambda_1 + \lambda_2 = 4}$, $\given{\lambda_1^2 + \lambda_2^2 = 5}$ (eigenvalues of $A^2$ are $\lambda^2$)
:::find $\find{|A| = \lambda_1\lambda_2}$
:::idea Square the sum, and the product comes out.
:::step Square the sum: $(\lambda_1 + \lambda_2)^2 = \lambda_1^2 + \lambda_2^2 + 2\lambda_1\lambda_2$.
$16 = 5 + 2\lambda_1\lambda_2$
:::step Solve.
$\lambda_1\lambda_2 = 5.5$
:::answer $\ans{|A| = 5.5}$
:::remember **tr(A²) = λ₁² + λ₂².**
```

```example Worked example 6: a matrix built from its eigenvalues (GATE 2013 style)
A $2 \times 2$ matrix has eigenvalues $-1$ and $-2$, with eigenvectors $[1, -1]^T$ and $[1, -2]^T$. Find the matrix.
:::given $\given{A[1, -1]^T = -1 \cdot [1, -1]^T}$ and $\given{A[1, -2]^T = -2 \cdot [1, -2]^T}$
:::find $\find{A}$
:::idea Build it from the directions and the stretches.
:::step Put the eigenvectors as columns of $P$ and the eigenvalues in $D$. $\fx{A = PDP^{-1}}$
$P = \begin{bmatrix} 1 & 1 \\ -1 & -2 \end{bmatrix}$, $D = \begin{bmatrix} -1 & 0 \\ 0 & -2 \end{bmatrix}$
:::step $|P| = -2 + 1 = -1$, so $P^{-1} = \frac{1}{-1}\begin{bmatrix} -2 & -1 \\ 1 & 1 \end{bmatrix}$.
$P^{-1} = \begin{bmatrix} 2 & 1 \\ -1 & -1 \end{bmatrix}$
:::step $PD$ (scale the columns of $P$ by $-1$ and $-2$).
$\begin{bmatrix} -1 & -2 \\ 1 & 4 \end{bmatrix}$
:::step $(PD)P^{-1}$: row 1: $[-2 + 2, \; -1 + 2]$; row 2: $[2 - 4, \; 1 - 4]$.
$\begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$
:::answer $\ans{A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}}$. Quick check in an exam: trace $= -3 = (-1) + (-2)$ and determinant $= 2 = (-1)(-2)$. Then test one eigenvector.
:::remember **A = PDP⁻¹.** In the exam test the options by trace and determinant.
```

```example Worked example 7: ratio of eigenvalues of a 3 × 3 matrix (GATE 2014 style)
$A = \begin{bmatrix} 0 & 1 & -1 \\ -6 & -11 & 6 \\ -6 & -11 & 5 \end{bmatrix}$. Find |largest eigenvalue ÷ smallest eigenvalue| (by size).
:::given $\given{A}$
:::find the ratio
:::idea Try small whole numbers as a root, then a quadratic is left.
:::step Trace.
$0 - 11 + 5 = -6$
:::step Diagonal minors: $(-11 \cdot 5 - 6 \cdot (-11)) + (0 \cdot 5 - (-1)(-6)) + (0 \cdot (-11) - 1 \cdot (-6))$.
$11 + (-6) + 6 = 11$
:::step Determinant (expand along row 1): $0 - 1(-30 + 36) + (-1)(66 - 66)$.
$-6$
:::step $\lambda^3 + 6\lambda^2 + 11\lambda + 6 = 0$. Try $\lambda = -1$: $-1 + 6 - 11 + 6 = 0$.
$(\lambda + 1)(\lambda^2 + 5\lambda + 6) = 0$
:::step Factor the quadratic.
$\lambda = -1, -2, -3$
:::answer Sizes 1, 2, 3, so the ratio is $\ans{3}$.
:::remember **Try ±1, ±2, ±3 first.**
```

## Diagonalisation

```definition
- $A$ is **diagonalisable** when it has $n$ linearly independent eigenvectors. Then $A = PDP^{-1}$, where the columns of $P$ are the eigenvectors and $D$ is the diagonal matrix of eigenvalues.
- Distinct eigenvalues $\Rightarrow$ independent eigenvectors $\Rightarrow$ diagonalisable. Every real symmetric matrix is diagonalisable.
- A repeated eigenvalue may give fewer eigenvectors. Example: $\begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$ has $\lambda = 2, 2$ but only one eigenvector $[1, 0]^T$, so it is not diagonalisable.
```

**Why $A = PDP^{-1}$.** Put the eigenvectors side by side as the columns of $P$. Then $AP$ has the columns $\lambda_1x_1, \lambda_2x_2, \dots$, and that is $PD$. So $AP = PD$. If the eigenvectors are independent, $P$ can be inverted, and $A = PDP^{-1}$. In words: turn to the eigenvector axes, stretch along each, turn back. This makes powers easy: $A^k = PD^kP^{-1}$, since each $P^{-1}P$ in the middle cancels.

```remember
- $\lambda^2 - (\text{tr})\lambda + \det = 0$ for any $2 \times 2$.
- Sum = trace, product = determinant: use these to check every answer.
- Triangular: read the eigenvalues off the diagonal.
- Symmetric: real eigenvalues, orthogonal eigenvectors. Skew: 0 or $\pm j\beta$. Orthogonal: $|\lambda| = 1$.
- $f(A)$ has eigenvalues $f(\lambda)$ and the same eigenvectors.
- To test an option eigenvector $x$: multiply $Ax$ and see if you get a multiple of $x$.
```

```watchout
- The zero vector is never an eigenvector, but 0 can be an eigenvalue.
- Row operations change eigenvalues. Never reduce a matrix to echelon form to find eigenvalues.
- $A$ and $A^T$ have the same eigenvalues but not always the same eigenvectors.
```

## Exercise 1D

1. Find the eigenvalues of $\begin{bmatrix} 5 & 4 \\ 1 & 2 \end{bmatrix}$.
2. Find the eigenvalues and eigenvectors of $\begin{bmatrix} 2 & 3 \\ 0 & -1 \end{bmatrix}$.
3. A $3 \times 3$ matrix has eigenvalues $1, 2, 4$. Find its trace, its determinant, and the eigenvalues of $A^{-1}$, $A^2$ and $A + 3I$.
4. Find the eigenvalues of $\begin{bmatrix} 3 & 0 & 0 \\ 7 & -2 & 0 \\ 1 & 5 & 6 \end{bmatrix}$.
5. Is $[1, 1, 1]^T$ an eigenvector of $\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$? If so, for which eigenvalue?
6. Find all eigenvalues of the matrix in question 5.
7. Find the eigenvalues of $\begin{bmatrix} 0 & 2 \\ -2 & 0 \end{bmatrix}$.
8. $A$ ($2 \times 2$) has eigenvalues $2$ and $3$. Find the eigenvalues of $A^2 - 5A + 6I$. What is its determinant?
9. A $2 \times 2$ matrix has trace 6 and one eigenvalue 4. Find its determinant.
10. Find the eigenvalues of the $4 \times 4$ matrix whose every element is 2.

**Answers:** 1. 1, 6 2. $\lambda = 2: [1, 0]^T$; $\lambda = -1: [1, -1]^T$ 3. trace 7, determinant 8; $A^{-1}$: $1, \tfrac12, \tfrac14$; $A^2$: 1, 4, 16; $A + 3I$: 4, 5, 7 4. 3, $-2$, 6 5. Yes, $\lambda = 4$ 6. 4, 1, 1 7. $\pm 2j$ 8. 0 and 0; determinant 0 9. 8 10. 8, 0, 0, 0
