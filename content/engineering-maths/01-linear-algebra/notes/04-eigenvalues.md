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
:::more **A number riddle:** sum −2, product −35: one plus, one minus; 5 and 7.

**Wrong turns**
- 7 and −5: sum +2: sign: always test the **sum**.
- $\lambda^2 - 2\lambda - 35$: minus trace: −(−2) = +2.

**What can be read without solving?** Determinant negative: two real eigenvalues with different signs: in control: a saddle: unstable. Both plus: determinant > 0 and trace > 0. Both in the left half: trace < 0 and determinant > 0: the stability test for every 2 × 2 state matrix.

**Discriminant:** $T^2 - 4D = 4 + 140 = 144$: root 12: $\dfrac{-2\pm12}{2}$ ✓. If negative: a pair of complex numbers.

**Then all else follows:** A²: 49 and 25; A⁻¹: −1/7 and 1/5; A + 3I: −4 and 8.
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
:::more **A sheet of rubber:** most arrows turn when it is stretched; two directions do not: along (1, 1) five times longer, along (1, −2) twice.

**Quick look:** each row sums to 5: so (1, 1) belongs to λ = 5 at once. The other: trace − 5 = 2.

**Wrong turns**
- (1, 2) instead of (1, −2): put it back: $A(1, -2) = (2, -4)$ ✓.
- The zero vector: never an eigenvector.
- "The eigenvector is unique": any multiple is right: (2, −4), (−1, 2): compare **ratios** with the options.

**The second row of A − λI** must say the same as the first: for λ = 5: (2, −2) ✓: a test that λ is right.

**Are they square to each other?** 1 − 2 = −1: no: only a symmetric matrix promises this.

**What for?** $e^{At}$, the natural movements of a circuit: each eigenvector is a pattern that dies or grows by itself with its own λ.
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
:::more **A matrix with a visible equation:** the last row holds the coefficients with minus, from behind: $\lambda^3 + 4\lambda^2 + 3\lambda + 0$ ✓: no calculation: every companion matrix (state space, controllable form) can be read so.

**Wrong turns**
- Signs from the last row taken as they are: $\lambda^3 - 4\lambda^2 - 3\lambda$.
- Eigenvalues from the diagonal: 0, 0, −4: only for triangular matrices.
- Root 0 forgotten after dividing by λ.

**Meaning:** the system $\dfrac{1}{s(s + 1)(s + 3)}$: an integrator and two time constants: not asymptotically stable because of the 0.

**Eigenvectors too for free:** $[1, \lambda, \lambda^2]^T$: for −1: (1, −1, 1); test: $A(1, -1, 1) = (-1, 1, -1)$ ✓.

**Zero as eigenvalue** ⟺ determinant 0 ⟺ rank below 3: here 2.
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
:::more **A one-way glass:** seen along x₁ the whole matrix is only the number 1: so B is only $1 - 3 + 4$.

**Wrong turns**
- 4I counted as nothing: −2 and 10.
- New eigenvectors calculated: they stay.
- $\lambda^2 - 3\lambda + 4$ mistaken for the characteristic equation of A: that is $\lambda^2 + \lambda - 2 = 0$.

**So the determinant of B:** 28; trace 16. Without knowing one element of A!

**Works for** powers, inverse, $e^A$: 1 → e, −2 → $e^{-2}$. The transposed matrix keeps the eigenvalues, but not the vectors.

**Shorten with Cayley-Hamilton:** $A^2 = -A + 2I$: B = −4A + 6I: at 1: 2, at −2: 14 ✓.

**A trap:** eigenvalues of A + C for two **different** matrices are not the sums: only if they share the eigenvectors.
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
:::more **The identity from school:** $(a + b)^2 = a^2 + 2ab + b^2$: knows sum and sum of squares: gives the product.

**Wrong turns**
- $\text{tr}(A^2) = (\text{tr}A)^2 = 16$: false: trace is no product rule.
- $\frac{16 + 5}{2}$: sign.

**What are the eigenvalues?** $\lambda^2 - 4\lambda + 5.5 = 0$: discriminant −6: $2\pm j1.22$: complex: and the sum of their squares is still 5 ✓: so do not be surprised.

**By Cayley-Hamilton:** $A^2 = 4A - |A|I$; trace: $5 = 16 - 2|A|$ ✓: the same in one line, and the best way to remember it: $|A| = \dfrac{(\text{tr}A)^2 - \text{tr}(A^2)}{2}$.

**For 3 × 3** the same expression gives the sum of the diagonal minors, not the determinant.

**tr(AᵀA)** is something else: the sum of the squares of all elements.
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
:::more **Two facts per eigenvector, four unknowns:** one can also solve directly: A = (a, b / c, d): $a - b = -1$, $a - 2b = -2$ → b = 1, a = 0; $c - d = 1$, $c - 2d = 4$ → d = −3, c = −2 ✓: without any inverse: often faster.

**Wrong turns**
- $P^{-1}DP$: wrong order.
- Eigenvectors as rows.
- Order in D not the same as in P.

**Options:** trace −3, determinant 2: often two options pass: then test (1, −1): row 1: 0 − 1 = −1 ✓.

**Again a companion matrix:** $\lambda^2 + 3\lambda + 2$: and its eigenvectors (1, λ) ✓: once you know this, you see the answer.

**What is it for?** $A^{10} = PD^{10}P^{-1}$; $e^{At} = Pe^{Dt}P^{-1}$: the matrix is taken apart into independent single lanes: decoupled equations: the same thought as symmetrical components in power systems.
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
:::more **Coefficients 1, 6, 11, 6:** nearly a signature: (λ + 1)(λ + 2)(λ + 3): know it by sight: examiners use it often. With minus signs: 1, 2, 3.

**Wrong turns**
- "Largest" is −1 and "smallest" −3: ratio 1/3: the question asks by size.
- Sign of the last term: $-|A| = +6$.
- Minor of the middle: rows and columns 1 and 3: $0\cdot5 - (-1)(-6) = -6$ ✓.

**Test for −1 without the equation:** A + I: rows (1, 1, −1), (−6, −10, 6), (−6, −11, 6): column 3 = −column 1: determinant 0 ✓.

**What does the ratio tell?** How different the time constants are: 1 s, 0.5 s, 0.33 s. If it is very large (1000), the system is "stiff": simulation needs tiny steps: a point for numerical methods.

**For symmetric positive matrices** the ratio is the condition number: how much errors grow.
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
