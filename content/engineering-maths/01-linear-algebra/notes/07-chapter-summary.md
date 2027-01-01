## The whole chapter on one page

### Formulas

```formula
- $AB$: $(m \times n)(n \times p) = m \times p$. $(AB)^T = B^TA^T$, $(AB)^{-1} = B^{-1}A^{-1}$.
- $2 \times 2$: $|A| = ad - bc$; $A^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$.
- $|kA| = k^n|A|$, $|AB| = |A||B|$, $|A^{-1}| = 1/|A|$, $|\text{adj}A| = |A|^{n-1}$.
- Triangular: determinant = product of the diagonal; eigenvalues = the diagonal.
- Equations $Ax = b$, $n$ unknowns: $r(A) < r(A|b)$ none; $r(A) = r(A|b) = n$ unique; $r(A) = r(A|b) < n$ infinite ($n - r$ free).
- $Ax = 0$: non-trivial solution $\iff |A| = 0$ (or $r < n$).
- Eigenvalues: $|A - \lambda I| = 0$. $2 \times 2$: $\lambda^2 - (\text{tr})\lambda + \det = 0$.
- Sum of eigenvalues = trace; product = determinant.
- $f(A)$ has eigenvalues $f(\lambda)$, same eigenvectors ($A^m$: $\lambda^m$; $A^{-1}$: $1/\lambda$; $A + kI$: $\lambda + k$; $e^A$: $e^\lambda$).
- Cayley-Hamilton ($2 \times 2$): $A^2 = (\text{tr}A)A - |A|I$. For $A^m = \alpha A + \beta I$: $\lambda^m = \alpha\lambda + \beta$ at each eigenvalue.
- Orthogonal $Q$: $Q^TQ = I$, $|Q| = \pm1$, $|\lambda| = 1$, $\|Qx\| = \|x\|$.
- Pseudo-inverse: $A^+ = (A^TA)^{-1}A^T$, $A^+A = I$.
```

### Facts that GATE asks again and again

```remember
- Inverse exists $\iff |A| \ne 0 \iff$ full rank $\iff$ no zero eigenvalue $\iff$ $Ax = b$ has a unique solution.
- More vectors than entries ($p > n$): always linearly dependent.
- $r(A^TA) = r(A)$; $r(xx^T) = 1$; $r(AB) \le \min(r(A), r(B))$.
- Real symmetric: real eigenvalues, orthogonal eigenvectors.
- Real skew-symmetric: zero diagonal, eigenvalues 0 or $\pm j\beta$, $x^TAx = 0$, odd order $\Rightarrow |A| = 0$.
- $n \times n$ all-ones matrix: eigenvalues $n, 0, \dots, 0$.
- $A^2 = A$: eigenvalues 0, 1. $A^k = O$: all eigenvalues 0, so $|A + I| = 1$. $P^3 = P$: eigenvalues from $\{0, 1, -1\}$.
- The normal to the plane $w^Tx = c$ is $w$.
- If $A$ and $B$ share eigenvector $x$ with eigenvalue 2: $(A + B)x = 4x$, so $|A + B - 4I| = 0$.
```

### Traps

```watchout
- $AB \ne BA$; $(A + B)^2 \ne A^2 + 2AB + B^2$ in general.
- $|kA| = k^n|A|$, not $k|A|$.
- Row operations keep the rank but change the eigenvalues.
- Dependent equations: still check the right-hand sides before saying "infinitely many".
- In Cayley-Hamilton, a constant term becomes a multiple of $I$.
- An orthogonal matrix may have complex eigenvalues; only $|\lambda| = 1$ is sure.
```

### How the marks have come
<!-- gate: skip -->

Linear algebra carries about 3 to 4 marks in a GATE EE paper. Eigenvalues (with trace and determinant) are the most common, then systems of equations and rank, then Cayley-Hamilton. Since 2022 the paper also asks MSQs (more than one correct option) on properties: orthogonal matrices, unique solutions, common eigenvectors. For those, test each option on its own with a small $2 \times 2$ example.
