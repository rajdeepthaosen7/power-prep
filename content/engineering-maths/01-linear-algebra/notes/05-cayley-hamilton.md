The Cayley-Hamilton theorem turns a hard job (finding $A^9$ or $A^{-1}$) into simple algebra. GATE asks it every few years, usually as "$A^n$ equals which of these?" or "$A^{-1}$ equals which of these?".

```definition
**Cayley-Hamilton theorem:** every square matrix satisfies its own characteristic equation. If $|\lambda I - A| = \lambda^n + c_1\lambda^{n-1} + \dots + c_n = 0$, then
$$A^n + c_1A^{n-1} + \dots + c_nI = O.$$
Here $O$ is the zero matrix and the number $c_n$ becomes $c_nI$.
```

```formula
- $2 \times 2$: $A^2 - (\text{tr}A)A + |A|I = O$, so $A^2 = (\text{tr}A)A - |A|I$.
- Any higher power of a $2 \times 2$ matrix can be written as $\alpha A + \beta I$.
- Inverse: from $A^n + c_1A^{n-1} + \dots + c_{n-1}A + c_nI = O$, multiply by $A^{-1}$:
$$A^{-1} = -\frac{1}{c_n}\left(A^{n-1} + c_1A^{n-2} + \dots + c_{n-1}I\right) \quad (c_n \ne 0).$$
- If $\lambda$ is an eigenvalue, the same relation holds with $A$ replaced by $\lambda$. So for $A^m = \alpha A + \beta I$: $\lambda^m = \alpha\lambda + \beta$ for **each** eigenvalue.
```

### Why it is true

Try it on an eigenvector. Let $p(\lambda) = 0$ be the characteristic equation. On $x_1$ the matrix acts like the number $\lambda_1$, so $p(A)x_1 = p(\lambda_1)x_1 = 0$. The same holds for every other eigenvector. If the eigenvectors fill the whole space, $p(A)$ sends **everything** to zero. The only matrix that does this is $O$.

(If some eigenvalues repeat there may be too few eigenvectors. The theorem still holds: change the matrix by a hair so that all eigenvalues differ, use the argument, and let the change go to zero.)

**What it is good for.** It says that $A^2$ is not new: it is made of $A$ and $I$. So is $A^3$, and every higher power. Dividing $\lambda^9$ by the characteristic polynomial leaves a remainder $\alpha\lambda + \beta$. At the eigenvalues the divided part is zero, so $\lambda^9 = \alpha\lambda + \beta$ there. That is the trick of example 3.

```example Worked example 1: A² from the theorem
$A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$. Write $A^2$ as $\alpha A + \beta I$.
:::given trace $= 5$, $|A| = 4 - 6 = -2$
:::find $\find{\alpha}$, $\find{\beta}$
:::idea A matrix obeys its own equation. So put A in place of λ.
:::step $\fx{A^2 = (\text{tr}A)A - |A|I}$
$A^2 = 5A + 2I$
:::answer $\ans{A^2 = 5A + 2I}$. Check one element: $(A^2)_{11} = 1 + 6 = 7$ and $5 \cdot 1 + 2 = 7$.
:::more **A matrix knows its own law:** A² never brings anything new: it is made of A and I. Like $j^2 = -1$: all powers of j fall back to 1 and j.

**Wrong turns**
- $A^2 = 5A - 2I$: $-|A| = +2$.
- Writing "+2" without I: a number cannot be added to a matrix.

**Full check:** A² = (7, 10 / 15, 22); 5A + 2I = (7, 10 / 15, 22) ✓.

**Inverse as a gift:** $A^2 - 5A - 2I = 0$ → times $A^{-1}$: $A^{-1} = \frac12(A - 5I)$ = (−2, 1 / 1.5, −0.5) ✓.

**When is it worth it?** For A² itself direct multiplying is as quick. From A³ on, or if only α and β are asked, or if the matrix is not given at all, this is the way.

**For which matrices?** Every square one, also with complex or equal eigenvalues.
:::remember **A² = (tr)A − |A|I.**
```

```example Worked example 2: A³ (GATE 2012 style)
$A = \begin{bmatrix} -5 & -3 \\ 2 & 0 \end{bmatrix}$. Find $A^3$ in terms of $A$ and $I$.
:::given trace $= -5$, $|A| = 0 - (-6) = 6$
:::find $\find{A^3}$
:::idea Each time A² comes, replace it.
:::step Characteristic equation.
$\lambda^2 + 5\lambda + 6 = 0$
:::step Cayley-Hamilton.
$A^2 = -5A - 6I$
:::step Multiply by $A$.
$A^3 = -5A^2 - 6A$
:::step Put in $A^2$.
$A^3 = -5(-5A - 6I) - 6A = 25A + 30I - 6A$
:::answer $\ans{A^3 = 19A + 30I}$
:::more **A staircase down:** each A² is changed for A and I; so the powers never grow.

**Wrong turns**
- $-5\times-6I$ = +30I, not −30.
- $-6A$ forgotten: 25A.

**Second way as a check** (eigenvalues −2, −3): $\lambda^3 = \alpha\lambda + \beta$: $-8 = -2\alpha + \beta$, $-27 = -3\alpha + \beta$: α = 19, β = 30 ✓: often even quicker.

**A table of steps:** if $A^n = pA + qI$, then $A^{n+1} = (pT + q)A - pD\,I$ with trace T and determinant D: here: (−5, −6) → ((−5)(−5) − 6, 5 × 6) = (19, 30) ✓ → next (−65, −114). Simple to do in the head.

**Check one element:** $A^3_{22}$: 19 × 0 + 30 = 30. Directly: A² = (19, 15 / −10, −6); row 2 of A² times column 2 of A: (−10)(−3) + (−6)(0) = 30 ✓.
:::remember **Powers fall down to A and I.**
```

```example Worked example 3: a high power using eigenvalues (GATE 2007 style)
$A = \begin{bmatrix} -3 & 2 \\ -1 & 0 \end{bmatrix}$. Write $A^9 = \alpha A + \beta I$.
:::given trace $= -3$, $|A| = 0 + 2 = 2$
:::find $\find{\alpha}$, $\find{\beta}$
:::idea For a high power use the eigenvalues; two of them give two equations.
:::step Characteristic equation.
$\lambda^2 + 3\lambda + 2 = 0$, so $\lambda = -1, -2$
:::step $\fx{\lambda^9 = \alpha\lambda + \beta}$ at $\lambda = -1$.
$-1 = -\alpha + \beta$
:::step At $\lambda = -2$: $(-2)^9 = -512$.
$-512 = -2\alpha + \beta$
:::step Subtract the first from the second.
$-511 = -\alpha$, so $\alpha = 511$
:::step Back into the first.
$\beta = -1 + 511 = 510$
:::answer $\ans{A^9 = 511A + 510I}$. This trick works for any power when the eigenvalues are distinct.
:::more **Two photos fix a straight line:** $\lambda^9$ is a wild curve, but the matrix looks at it only in two places, −1 and −2. A line through these two points does the same.

**Wrong turns**
- $(-2)^9 = +512$: odd power: minus.
- $(-1)^9 = -1$ ✓.

**Test with λ = −2:** $511\times(-2) + 510 = -512$ ✓.

**If both eigenvalues are equal** (say 2, 2): only one point: take also the slope: $n\lambda^{n-1} = \alpha$.

**The same with e:** $e^{At} = \alpha A + \beta I$, with $e^{-t} = -\alpha + \beta$, $e^{-2t} = -2\alpha + \beta$: $\alpha = e^{-t} - e^{-2t}$, $\beta = 2e^{-t} - e^{-2t}$: the state transition matrix in three lines, without Laplace: strongly recommended for control.

**For 3 × 3:** $\alpha A^2 + \beta A + \gamma I$ and three equations.
:::remember **λⁿ = αλ + β for each λ.**
```

```example Worked example 4: the inverse from the characteristic equation (GATE 2008 style)
The characteristic equation of a $3 \times 3$ matrix $P$ is $\lambda^3 + \lambda^2 + 2\lambda + 1 = 0$. Find $P^{-1}$.
:::given $\given{P^3 + P^2 + 2P + I = O}$ (Cayley-Hamilton)
:::find $\find{P^{-1}}$
:::idea The constant term has an I, so the inverse can be taken out.
:::step Move $I$ across.
$P^3 + P^2 + 2P = -I$
:::step Take out $P$.
$P(P^2 + P + 2I) = -I$
:::step Multiply both sides by $P^{-1}$ on the left.
$P^2 + P + 2I = -P^{-1}$
:::answer $\ans{P^{-1} = -(P^2 + P + 2I)}$
:::more **Take away one A from each term:** $P^3 \to P^2$, $P \to I$, $I \to P^{-1}$: that is all "multiply by $P^{-1}$" means.

**Wrong turns**
- Minus lost: $P^2 + P + 2I$: always in the options.
- $2P \to 2$: without I.

**When does it not work?** If the constant term is 0: then |P| = 0: no inverse ✓ fits.

**Determinant from the equation:** for 3 × 3: constant = −|P|: |P| = −1. And trace = −1, sum of minors 2.

**Test with a number:** for each eigenvalue: $\dfrac1\lambda = -(\lambda^2 + \lambda + 2)$: multiply by λ: the equation itself ✓.

**Higher:** $P^{-2} = -(P + I + 2P^{-1})$: again one step down.

**This saves** the whole calculation of cofactors: in GATE the matrix itself is not even given.
:::remember **Multiply by P⁻¹.**
```

```example Worked example 5: find unknown constants (GATE 2022 style)
$A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & -2 \\ 0 & 1 & 1 \end{bmatrix}$ satisfies $6A^{-1} = A^2 + cA + dI$. Find $c + d$.
:::given $\given{A}$
:::find $\find{c + d}$
:::idea Write the equation, multiply by A⁻¹, compare.
:::step Trace.
$1 + 4 + 1 = 6$
:::step Diagonal minors: $(4 + 2) + (1 - 0) + (4 - 0)$.
$11$
:::step Determinant (row 1): $1 \times (4 \cdot 1 - (-2) \cdot 1)$.
$6$
:::step Characteristic equation, then Cayley-Hamilton.
$A^3 - 6A^2 + 11A - 6I = O$
:::step Multiply by $A^{-1}$ and rearrange.
$6A^{-1} = A^2 - 6A + 11I$
:::step So $c = -6$, $d = 11$.
$c + d = 5$
:::answer $\ans{c + d = 5}$
:::more **Hidden Cayley-Hamilton:** whenever A⁻¹ stands beside A² and A, it is the characteristic equation divided by A.

**Wrong turns**
- c = +6: moved across with the wrong sign: $A^3 - 6A^2 + 11A = 6I$; times $A^{-1}$: $A^2 - 6A + 11I = 6A^{-1}$ ✓: nothing crosses.
- Determinant 6 checked with the 6 in the question ✓: a sign that one is on the right way.

**Block look:** first row and column stand alone: eigenvalue 1; the block (4, −2 / 1, 1): trace 5, determinant 6: 2 and 3. So 1, 2, 3: sum 6, pairs 2 + 3 + 6 = 11, product 6 ✓: all three numbers in ten seconds.

**Quickest of all:** put in an eigenvalue: λ = 1: $6 = 1 + c + d$: c + d = 5 at once! The question asks just for this sum.
:::remember **c = −trace, d = minors.**
```

```remember
- $2 \times 2$: $A^2 = (\text{tr}A)\,A - |A|\,I$.
- For $A^m = \alpha A + \beta I$, put each eigenvalue into $\lambda^m = \alpha\lambda + \beta$ and solve.
- For $A^{-1}$: write the characteristic equation in $A$, take out $A$, divide by the constant term.
```

```watchout
- The constant term becomes a multiple of $I$, not a plain number: write $6I$, not 6.
- "$\exp(A) = 0$" or "$A = 0$" never follows from Cayley-Hamilton.
- Check signs: the characteristic polynomial is $|\lambda I - A|$ $= \lambda^2 - (\text{tr})\lambda + \det$, with a minus before the trace.
```

## Exercise 1E

1. $A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$. Write $A^2$ as $\alpha A + \beta I$.
2. For the same $A$, find $A^{-1}$ in terms of $A$ and $I$.
3. $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. Write $A^3$ as $\alpha A + \beta I$.
4. $A$ has characteristic equation $\lambda^2 - 4\lambda + 3 = 0$. Write $A^5$ as $\alpha A + \beta I$.
5. A $3 \times 3$ matrix has characteristic equation $\lambda^3 - 2\lambda^2 + \lambda - 4 = 0$. Find $A^{-1}$ in terms of $A^2$, $A$ and $I$.
6. $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$. Find $A^4$ as $\alpha A + \beta I$.

**Answers:** 1. $A^2 = 5A - 5I$ 2. $A^{-1} = \tfrac15(5I - A)$ 3. $A^3 = 7A + 6I$ 4. $A^5 = 121A - 120I$ 5. $A^{-1} = \tfrac14(A^2 - 2A + I)$ 6. $A^4 = -15A - 14I$
