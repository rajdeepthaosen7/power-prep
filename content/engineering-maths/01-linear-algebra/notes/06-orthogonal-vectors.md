This topic collects the smaller ideas GATE asks about: vectors and their dot product, orthogonal matrices and rotations, LU decomposition and the pseudo-inverse. Each one is short, and each has come in GATE at least once.

## Vectors and the dot product

```definition
- **Vector** with $n$ real entries: a column $x = [x_1, x_2, \dots, x_n]^T$. The set of all of them is called $\mathbb{R}^n$.
- **Dot (inner) product:** $x \cdot y = x^Ty = x_1y_1 + x_2y_2 + \dots + x_ny_n$, a number.
- **Length (Euclidean norm):** $\|x\| = \sqrt{x^Tx} = \sqrt{x_1^2 + \dots + x_n^2}$. A **unit vector** has length 1.
- **Orthogonal vectors:** $x^Ty = 0$ (at right angles). **Orthonormal:** orthogonal **and** each of length 1.
- For complex vectors the inner product is $\bar x^T y$ (conjugate the first one).
```

```formula
- $x^Ty = \|x\|\,\|y\|\cos\theta$, where $\theta$ is the angle between them.
- The plane $w^Tx = c$ (all points $x$ with $w_1x_1 + w_2x_2 + w_3x_3 = c$) has **normal vector $w$**: $w$ is at right angles to the plane.
- Gram determinant: $\begin{vmatrix} x^Tx & x^Ty \\ y^Tx & y^Ty \end{vmatrix} = \|x\|^2\|y\|^2 - (x^Ty)^2 = \|x\|^2\|y\|^2\sin^2\theta \ge 0$. It is 0 when $x, y$ are dependent (parallel) and **positive** when they are independent.
- Cross product as a matrix: $b \times x = \begin{bmatrix} 0 & -b_3 & b_2 \\ b_3 & 0 & -b_1 \\ -b_2 & b_1 & 0 \end{bmatrix}x$, a skew-symmetric matrix.
```

**Why is $w$ normal to the plane $w^Tx = c$?** Take two points of the plane, $x$ and $y$. Then $w^Tx = c$ and $w^Ty = c$, so $w^T(x - y) = 0$. But $x - y$ is an arrow lying in the plane. So $w$ is square to every arrow in the plane.

```example Worked example 1: orthogonal or not?
Are $u = [1, 1, 1]$ and $v = [1, a, a^2]$ orthogonal, where $a = -\tfrac12 + j\tfrac{\sqrt3}{2}$?
:::given $\given{a}$ is a cube root of unity: $a^3 = 1$ and $1 + a + a^2 = 0$
:::find whether $u \perp v$
:::idea At right angles means the inner product is zero.
:::step Inner product (the entries of $u$ are real, so conjugating $u$ changes nothing).
$1 + a + a^2$
:::step Use $1 + a + a^2 = 0$.
$0$
:::step Lengths: $\|u\| = \sqrt3$, not 1.
not orthonormal
:::answer $\ans{\text{Orthogonal (but not orthonormal)}}$
:::more **Three equal forces at 120°:** they cancel: $1 + a + a^2 = 0$: just the balanced three-phase system! u is the zero sequence, v a rotating sequence: they are orthogonal: that is why symmetrical components can be calculated separately.

**Wrong turns**
- Without conjugate for complex vectors: $v^Tv = 1 + a^2 + a^4 = 1 + a^2 + a = 0$: a vector with length 0? With conjugate: $1 + 1 + 1 = 3$ ✓: so the bar is necessary.
- Orthonormal: both lengths are √3.

**Make it orthonormal:** divide by √3: with this factor the transformation keeps the power: $V^{abc}I^{abc*}$ = the same in sequences.

**Rules for a:** $a^3 = 1$, $a^4 = a$, $1/a = a^2 = a^*$, $a - a^2 = j\sqrt3$.

**Real orthogonal matrix:** $Q^TQ = I$: length and angle stay, |Q| = ±1, |λ| = 1.
:::remember **1 + a + a² = 0.** Orthonormal also needs length 1.
```

```example Worked example 2: the normal to a plane (GATE 2023 style)
$w = [1, 2, 3]^T$. Which vector is normal to the plane $w^Tx = 1$?
:::given the plane $\given{x_1 + 2x_2 + 3x_3 = 1}$
:::find a normal vector
:::idea The numbers before x, y, z point straight out of the plane.
:::step The coefficients of the plane's equation form the normal.
$w = [1, 2, 3]^T$
:::step Any non-zero multiple also works, for example $[2, 4, 6]^T$.
same direction
:::answer $\ans{[1, 2, 3]^T}$ (or any multiple of it).
:::more **A table top and its leg:** the leg is the normal: it stands square to every line on the top.

**Why?** Two points in the plane: $w^Tx_1 = 1$, $w^Tx_2 = 1$: subtract: $w^T(x_1 - x_2) = 0$: w is square to every direction in the plane ✓.

**Wrong turns**
- [1, 1, 1] or [1, ½, ⅓]: the latter are the points where the axes are cut.
- "It depends on the 1": the right side only moves the plane.

**Next question: distance from the origin:** $\dfrac{1}{|w|} = \dfrac{1}{\sqrt{14}} = 0.267$. For a point p: $\dfrac{|w^Tp - 1|}{|w|}$.

**Angle between two planes** = angle between their normals.

**Compare with the gradient:** $f = x + 2y + 3z$: ∇f = (1, 2, 3) ✓: the same rule as for curved surfaces in vector calculus.

**In machine learning** w is the weight vector of a dividing plane.
:::remember **wᵀx = c: normal is w.**
```

## Orthogonal matrices

```definition
- **Orthogonal matrix:** a real square $Q$ with $Q^TQ = QQ^T = I$, so $Q^{-1} = Q^T$.
- Its columns are orthonormal (each of length 1, each pair at right angles), and so are its rows.
```

```formula
- $|Q| = +1$ or $-1$.
- Every eigenvalue has $|\lambda| = 1$ (it may be complex, like $\cos\theta \pm j\sin\theta$).
- Lengths and angles are kept: $\|Qx\| = \|x\|$ and $(Qx)^T(Qy) = x^Ty$ for all $x, y$.
- Product of two orthogonal matrices is orthogonal.
- Rotation by angle $\theta$ in the plane: $R = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ ($|R| = +1$). Rotation **clockwise** by $\theta$: $\begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}$.
```

### Why these are true

- **$Q^TQ = I$ means orthonormal columns:** the element in row $i$, column $j$ of $Q^TQ$ is (column $i$) · (column $j$). It must be 1 for $i = j$ and 0 otherwise.
- **Lengths are kept:** $\|Qx\|^2 = (Qx)^T(Qx) = x^TQ^TQx = x^Tx$.
- **$|Q| = \pm1$:** $|Q^TQ| = |Q|^2 = |I| = 1$.

**The rotation matrix need not be learnt.** The columns are the places where the unit arrows land. Turn $[1, 0]^T$ by $\theta$ and it lands at $[\cos\theta, \sin\theta]^T$. Turn $[0, 1]^T$ and it lands at $[-\sin\theta, \cos\theta]^T$. Write these two side by side.

![Turning the two unit arrows by θ gives the two columns of the rotation matrix](fig:la-rotation)

```example Worked example 3: a rotation that maps one vector to another (GATE 2023 style)
$u = [4, 3]^T$ and $v = [5, 0]^T$ have the same length 5. Find the rotation $A$ with $Au = v$.
:::given $\given{u}$ makes angle $\theta$ with the x-axis: $\cos\theta = \tfrac45$, $\sin\theta = \tfrac35$
:::find $\find{A}$
:::idea Same length, so only turned. Find the angle.
:::step $v$ lies on the x-axis, so $u$ must turn **clockwise** by $\theta$.
clockwise rotation
:::step $\fx{A = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}}$
$\begin{bmatrix} 4/5 & 3/5 \\ -3/5 & 4/5 \end{bmatrix}$
:::step Check: row 1 times $u$: $\tfrac{16}{5} + \tfrac{9}{5}$; row 2: $-\tfrac{12}{5} + \tfrac{12}{5}$.
$[5, 0]^T$
:::answer $\ans{A = \begin{bmatrix} 4/5 & 3/5 \\ -3/5 & 4/5 \end{bmatrix}}$
:::more **A compass needle** from 36.9° to 0°: turned clockwise by 36.9°.

**Wrong turns**
- Counter-clockwise matrix: gives (7/5, 24/5): turned to 73.7°.
- $\sin = \frac45$.
- Another matrix also gives (5, 0): the mirror $\begin{bmatrix} 4/5 & 3/5 \\ 3/5 & -4/5 \end{bmatrix}$: determinant −1: not a rotation: test the determinant: +1 ✓.

**Which sign where?** Test with (1, 0): counter-clockwise by a small angle must give (cos, plus sin): so the plus stands at the bottom left. Clockwise: minus there ✓.

**Back:** transpose = inverse.

**Eigenvalues:** $\cos\theta \pm j\sin\theta = e^{\pm j\theta}$: complex: no real direction stays: clear for a rotation.

**Where you meet it:** Park transformation of machines: a, b axes turned into d, q: this very matrix with θ = ωt.
:::remember **Clockwise: [cos sin; −sin cos].**
```

## A matrix as a transformation: circles and ellipses

A matrix $P$ moves each point $x$ to $Px$. A symmetric $P$ stretches the plane along its eigenvectors by its eigenvalues.

![A symmetric matrix turns a circle into an ellipse along its eigenvectors; the points that land on the circle form the opposite ellipse](fig:la-ellipse)

```example Worked example 4: which points map onto the unit circle? (GATE 2016 style)
$P = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$. Describe the set of points $x$ for which $Px$ lies on the circle of radius 1.
:::given $\given{\|Px\| = 1}$
:::find the shape of the set of $x$
:::idea Go backwards: where the matrix stretches much, the start must be short.
:::step Eigenvalues: trace 6, determinant 8.
$\lambda^2 - 6\lambda + 8 = 0$, $\lambda = 4, 2$
:::step Eigenvectors: $\lambda = 4$ along $[1, 1]^T$; $\lambda = 2$ along $[1, -1]^T$.
two perpendicular directions
:::step Along $[1, 1]$ distances are stretched 4 times, so $x$ needs length $\tfrac14$; along $[1, -1]$, length $\tfrac12$.
semi-axes $\tfrac14$ and $\tfrac12$
:::answer $\ans{\text{An ellipse with its minor axis along } (1, 1)}$ and its major axis along $(1, -1)$.
:::more **Looking for the cookie before baking:** along (1, 1) the dough grows four times: so there the start is only ¼ long.

**Wrong turns**
- Major axis along (1, 1): true for the picture of the circle **under** P (axes 4 and 2), not for the starting points.
- Half axes 4 and 2.
- Axes along x and y: only if P is diagonal.

**Written out:** $x^TP^TPx = 1$: $10x^2 + 12xy + 10y^2 = 1$. Test on (1, 1)/√2 · ¼: x = y = 0.1768: $32\times0.03125 = 1$ ✓.

**Area:** $\pi\times\frac14\times\frac12 = \dfrac\pi8 = \dfrac{\pi}{|P|}$ ✓: the determinant is the factor of the area.

**If P is not symmetric** take the eigenvalues of $P^TP$ (singular values): the same picture.

**In control** such ellipses are the lines of equal Lyapunov function.
:::remember **Half axis = 1/λ along each eigenvector.**
```

## LU decomposition

```definition
**LU decomposition:** writing a square matrix as $A = LU$, where $L$ is **lower** triangular and $U$ is **upper** triangular. It is used to solve $Ax = b$ in two easy steps ($Ly = b$, then $Ux = y$).
- Doolittle form: $L$ has 1s on its diagonal. Crout form: $U$ has 1s on its diagonal.
```

**How to find it.** Do the usual row clearing and write down what you subtract. For $\begin{bmatrix} 2 & 3 \\ 6 & 5 \end{bmatrix}$: row 2 minus **3** times row 1 gives $[0, -4]$. So $U = \begin{bmatrix} 2 & 3 \\ 0 & -4 \end{bmatrix}$, and the 3 goes into $L = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}$. It must work, because $L$ says: row 2 of $A$ = 3 × (row 1 of $U$) + 1 × (row 2 of $U$).

```example Worked example 5: checking an LU option (GATE 2011 style)
Is $L = \begin{bmatrix} 2 & 0 \\ 4 & -3 \end{bmatrix}$, $U = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix}$ a correct decomposition of $A = \begin{bmatrix} 2 & 1 \\ 4 & -1 \end{bmatrix}$?
:::given $\given{L}$ and $\given{U}$
:::find whether $LU = A$
:::idea Just multiply back.
:::step Row 1 of $L$ times $U$.
$[2, \; 1]$
:::step Row 2: $[4 \cdot 1 + (-3) \cdot 0, \;\; 4 \cdot 0.5 + (-3) \cdot 1]$.
$[4, \; -1]$
:::answer $\ans{LU = A}$: yes (this is the Crout form). In an exam, multiply each option out; only the right one gives back $A$.
:::more **Two easy jobs instead of a hard one:** $Ax = b$: first $Ly = b$ from above, then $Ux = y$ from below. For each new b only this: that is why load-flow programs use LU.

**Wrong turns**
- Comparing only the first row: both kinds agree there or not: multiply all.
- UL instead of LU: order.

**Two customs**

| | ones on the diagonal of |
|---|---|
| Crout | U (as here) |
| Doolittle | L |

Doolittle for this A: L = (1, 0 / 2, 1), U = (2, 1 / 0, −3) ✓: from R₂ − 2R₁.

**Determinant for free:** 2 × (−3) = −6 ✓ (−2 − 4).

**When does it fail?** If a zero comes to the diagonal: exchange rows first (pivoting).

**For symmetric positive matrices:** $A = LL^T$ (Cholesky): half the work.
:::remember **L lower, U upper, LU = A.**
```

## Pseudo-inverse (for a tall full-rank matrix)

```definition
For an $m \times n$ matrix $A$ with $m > n$ and full column rank, the (left) **pseudo-inverse** is $A^+ = (A^TA)^{-1}A^T$. It gives the least-squares answer to $Ax = b$.
```

**Where it comes from.** With more equations than unknowns, $Ax = b$ usually has no solution. We look for the $x$ that comes nearest. The error $b - Ax$ is shortest when it stands square to everything that $A$ can reach, as the shortest way from a point to a floor is straight down. Square to all columns of $A$ means $A^T(b - Ax) = 0$. So $A^TAx = A^Tb$ and $x = (A^TA)^{-1}A^Tb$.

```formula
- $A^+A = I$ ($n \times n$), $\quad AA^+A = A$, $\quad (AA^+)^2 = AA^+$.
- But $AA^+ \ne I$ when $m > n$, and $AA^+A \ne A^+$ (the sizes do not even match).
```

```remember
- Orthogonal: $Q^{-1} = Q^T$, $|Q| = \pm1$, $|\lambda| = 1$, lengths and angles kept.
- The normal to the plane $w^Tx = c$ is $w$.
- Gram determinant is 0 for dependent vectors and positive for independent ones.
- LU: multiply the options out.
- Pseudo-inverse: $A^+ = (A^TA)^{-1}A^T$ and $A^+A = I$.
```

```watchout
- An orthogonal matrix's eigenvalues need not be real; only their size is 1.
- Orthogonal vectors are not orthonormal unless each has length 1.
```

## Exercise 1F

1. Find the angle between $[1, 0, 1]^T$ and $[0, 1, 1]^T$.
2. For what $k$ are $[2, k, 1]^T$ and $[3, -1, 4]^T$ orthogonal?
3. Show that $\tfrac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}$ is orthogonal, and write its inverse.
4. Find the matrix that rotates every vector in the plane by $90°$ anticlockwise. What are its eigenvalues?
5. Write a normal vector to the plane $2x - y + 5z = 7$.
6. Find the LU decomposition (Doolittle, 1s on the diagonal of $L$) of $\begin{bmatrix} 2 & 3 \\ 6 & 5 \end{bmatrix}$.
7. $Q$ is a $3 \times 3$ orthogonal matrix and $x = [1, 2, 2]^T$. Find $\|Qx\|$.

**Answers:** 1. $60°$ ($\cos\theta = \tfrac12$) 2. $k = 10$ 3. $Q^TQ = I$; $Q^{-1} = Q^T = Q$ (it is symmetric) 4. $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$; $\pm j$ 5. $[2, -1, 5]^T$ 6. $L = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}$, $U = \begin{bmatrix} 2 & 3 \\ 0 & -4 \end{bmatrix}$ 7. 3
