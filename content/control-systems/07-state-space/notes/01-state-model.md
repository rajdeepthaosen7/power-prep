## The story of this chapter

Until now we described a system by one transfer function: one input goes in, one output comes out, and $G(s)$ links them. That works well, but it hides what is going on **inside** the box. It gets clumsy when a system has two inputs and three outputs, and it assumes that everything starts from rest.

The **state-space** method opens the box. It keeps track of every quantity inside that "remembers" something (a capacitor's voltage, a coil's current, a mass's position and speed) and writes one simple first-order equation for each. A computer can solve these equations directly, step by step, for any input and any starting condition.

## Why "state"? A ball tells the story

A ball is in the air, 5 m above the ground. A friend asks: "Where will this ball be one second from now?" Can you answer if you only know that it is at 5 m?

No. Look at the picture. Ball A and ball B are both at 5 m. Ball A is moving **up** at 4 m/s, so it rises a little more before falling. Ball B is moving **down** at 4 m/s, so it hits the ground soon. Same position, completely different futures.

![Two balls at the same height: one moving up, one moving down, with very different futures](fig:ct7-why-state)

But if you know the position **and** the speed, and you know the force acting (gravity, a push), the whole future is fixed. Nothing else about the past matters: not how high it was thrown, not who threw it. Position and speed together are the ball's **memory**. They are its **state**.

Every system with energy stores works like this. A store cannot change its energy instantly, so it carries information from the past into the future:

- A **capacitor** stores energy $\tfrac12Cv^2$ in its electric field. Its **voltage** $v_C$ cannot jump (that would need an infinite current), so it is a natural state.
- An **inductor (coil)** stores energy $\tfrac12Li^2$ in its magnetic field. Its **current** $i_L$ cannot jump (that would need an infinite voltage), so it is a natural state.
- A **mass** stores kinetic energy (speed) and a **spring** stores potential energy (stretch): position and speed are states.

The number of independent energy stores is the number of state variables, and this number is the **order** of the system. A series RLC circuit has two stores (one $L$, one $C$), so it is second order, exactly as its transfer function has $s^2$ in the denominator.

```definition
**State variables:** the smallest set of variables which, together with the inputs, fully decide the future behaviour of a system. In circuits: capacitor voltages and inductor currents. Their number $n$ = the **order** of the system.
**State vector** $x$: the state variables stacked in a column, $x = [x_1\ \ x_2\ \ldots\ x_n]^T$. Its rate of change is $\dot x = dx/dt$ (each entry differentiated).
```

## The state model: two matrix equations

For each state we ask one question: **how fast is it changing, right now?** The answer depends only on the present states and the present input. For a linear system that answer is a plain weighted sum:

$$\dot x_1 = a_{11}x_1 + a_{12}x_2 + b_1u, \qquad \dot x_2 = a_{21}x_1 + a_{22}x_2 + b_2u$$

Stacking these rows gives a matrix equation. Then we say what we measure: the output $y$ is again a weighted sum of the states (and sometimes of the input directly).

```formula
State model: $$\dot x = Ax + Bu, \qquad y = Cx + Du$$
- $A$ ($n\times n$) **system matrix**: how the states push each other.
- $B$ ($n\times m$) **input matrix**: how the $m$ inputs push the states.
- $C$ ($p\times n$) **output matrix**: which mix of states the $p$ outputs show.
- $D$ ($p\times m$) **feed-through**: input reaching the output directly (usually 0 for a physical plant).
```

Think of the first equation as **the rule of motion** (how the state changes) and the second as **the meter** (what we read). The picture draws them as blocks. The loop through $A$ is the system's own behaviour; everything else is the way in ($B$) and the way out ($C$, $D$).

![The state model as a block diagram: the loop through A is the system's own dynamics](fig:ct7-state)

## Writing a state model from a circuit, step by step

Take a series RLC circuit driven by a voltage $u(t)$. We want the capacitor voltage as the output.

![Series RLC circuit with R = 3 ohm, L = 1 H, C = 0.5 F; the states are the capacitor voltage and the coil current](fig:ct7-rlc)

**Step 1: choose the states.** One per energy store: $x_1 = v_C$ (volt) and $x_2 = i_L$ (ampere).

**Step 2: for each capacitor, use KCL to get its current.** A capacitor's current is $C\,dv_C/dt$. By KCL at the node between the coil and the capacitor, the current into the capacitor is the coil current (it is one series loop). So

$$C\frac{dv_C}{dt} = i_L \quad\Rightarrow\quad \dot x_1 = \frac{1}{C}\,x_2$$

**Step 3: for each inductor, use KVL to get its voltage.** Going round the loop, the source voltage is shared by the resistor, the coil and the capacitor:

$$u = Ri_L + L\frac{di_L}{dt} + v_C \quad\Rightarrow\quad \dot x_2 = -\frac{1}{L}x_1 - \frac{R}{L}x_2 + \frac{1}{L}u$$

**Step 4: the output.** We measure $v_C$, so $y = x_1$.

(Careful: in this circuit $C$ is the **capacitance** in farad. Do not mix it up with the output matrix $C$ of the state model.)

```example State model of the RLC circuit
:::given
$R = 3\ \Omega$, $L = 1$ H, capacitance $0.5$ F; output = capacitor voltage.
:::find
$A$, $B$, $C$, $D$.
:::idea The states are what stores energy: capacitor voltage and coil current.
:::step $\dot x_1 = x_2/C$, with capacitance 0.5 F
$\dot x_1 = x_2/0.5 = 2x_2$
:::step $\dot x_2 = -x_1/L - (R/L)x_2 + u/L$, with $L = 1$ and $R = 3$
$\dot x_2 = -x_1 - 3x_2 + u$
:::step Read the coefficients row by row
$A = \begin{bmatrix}0 & 2\\ -1 & -3\end{bmatrix}$, $B = \begin{bmatrix}0\\1\end{bmatrix}$
:::step Output $y = x_1$
$C = [1\ \ 0]$, $D = 0$
:::answer
$\ans{\dot x = \begin{bmatrix}0 & 2\\ -1 & -3\end{bmatrix}x + \begin{bmatrix}0\\1\end{bmatrix}u,\ \ y = [1\ \ 0]\,x}$. Sense check of units: $2x_2$ is ampere ÷ farad = volt per second, the right unit for $\dot v_C$ ✓.
:::more **Two bank accounts** tell everything about tomorrow: the charge and the current. The rest can be calculated.

**Wrong turns**
- 0.5 in place of 2: C dv/dt = i ✓.
- Sign of −x₁: Kirchhoff: u = Ri + L di/dt + v.
- Resistor voltage as a state: it stores nothing.

**Number of states** = number of independent L and C ✓: a loop of only capacitors or a node with only coils takes one away: MCQ.

**Characteristic equation:** s² + 3s + 2 ✓: = s² + (R/L)s + 1/LC.

**Other output, the coil's voltage:** y = −x₁ − 3x₂ + u: C = [−1 −3], D = 1 ✓: D appears when the input reaches the output at once.

**Parallel RLC:** same states, other coefficients.

**Method for each circuit:** for each C write a node equation, for each L a loop equation; throw out all other unknowns ✓.

**Rest:** ẋ = 0: x₂ = 0, x₁ = u.
:::remember **One equation for each slope.**
```

### Drawing the state block diagram

A state model can always be drawn with **integrators**. The rule is simple: **one integrator per state**. Its output is $x_i$; its input is $\dot x_i$. Then build each $\dot x_i$ from its row of the equations.

![State block diagram of the RLC circuit: two integrators, a gain of 2 forward, feedback gains 3 and 1](fig:ct7-rlc-sbd)

Read it from left to right: the summing point builds $\dot x_2 = u - 3x_2 - x_1$; the first integrator turns it into $x_2$; the gain 2 makes $\dot x_1 = 2x_2$; the second integrator gives $x_1 = y$. The two feedback paths are the two negative numbers in the second row of $A$.

## Writing a state model from a differential equation

Suppose we are given $\ddot y + 3\dot y + 2y = u$ directly. A second-order equation needs two states. The natural choice is the output and its rate:

$$x_1 = y, \qquad x_2 = \dot y$$

These are called **phase variables**. Then:
- $\dot x_1 = \dot y = x_2$ (this row is just the definition).
- $\dot x_2 = \ddot y$, and the equation solved for the highest derivative gives $\ddot y = -2y - 3\dot y + u = -2x_1 - 3x_2 + u$.

```example State model from a differential equation
:::given
$\ddot y + 3\dot y + 2y = u$.
:::find
A state model.
:::idea Take y and its derivative as states.
:::step Choose $x_1 = y$, $x_2 = \dot y$
$\dot x_1 = x_2$
:::step From the equation
$\dot x_2 = -2x_1 - 3x_2 + u$
:::step Matrices
$A = \begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}$, $B = \begin{bmatrix}0\\1\end{bmatrix}$, $C = [1\ \ 0]$
:::step Eigenvalues from $|sI - A| = s(s + 3) + 2$
$s^2 + 3s + 2 = (s + 1)(s + 2)$
:::answer
**Phase-variable (companion) form;** eigenvalues $\ans{-1,\ -2}$, the same as the roots of $s^2 + 3s + 2$ ✓.
:::more **Place and speed:** whoever knows both, knows the rest of the journey.

**Wrong turns**
- Last row +2, +3.
- −3, −2: order turned: first the coefficient of y ✓.
- B = [1; 0].

**Direct reading:** G = 1/(s² + 3s + 2): denominator from behind, with minus ✓: no thinking needed.

**With numerator:** (s + 5)/(s² + 3s + 2): C = [5 1] ✓ same A and B: numerator also from behind.

**Not the only model:** diagonal: A = diag(−1, −2), B = [1; 1], C = [1 −1] ✓: partial fractions.

**Observable form:** A turned over the diagonal, B and C exchanged ✓: three standard forms, asked as "which of these models has the transfer function".

**Always controllable** in this form ✓ (name: controllable canonical).

**Meaning in the block diagram:** two integrators in a row; feedback from both.
:::remember **First row 0 1, last row the coefficients with minus, turned round.**
```

![Phase-variable block diagram: a chain of two integrators with the coefficients fed back](fig:ct7-phase-sbd)

**The pattern for any order.** For $y^{(n)} + a_{n-1}y^{(n-1)} + \ldots + a_1\dot y + a_0y = b_0u$, choose $x_1 = y$, $x_2 = \dot y$, …, $x_n = y^{(n-1)}$. Every row says "my rate is the next state", except the last, which is the equation itself:

```formula
**Phase-variable (companion) form:**
$$A = \begin{bmatrix}0 & 1 & 0 & \cdots & 0\\ 0 & 0 & 1 & \cdots & 0\\ \vdots & & & \ddots & \vdots\\ -a_0 & -a_1 & -a_2 & \cdots & -a_{n-1}\end{bmatrix}, \quad B = \begin{bmatrix}0\\ \vdots\\ 0\\ b_0\end{bmatrix}, \quad C = [1\ \ 0\ \cdots\ 0]$$
1s just above the diagonal; the last row is the **negated coefficients, lowest first**.
```

**When the transfer function has zeros.** For $G(s) = \dfrac{b_1s + b_0}{s^2 + a_1s + a_0}$, split it in two. First let a helper signal $q$ obey $\ddot q + a_1\dot q + a_0q = u$, so $Q = U/(s^2 + a_1s + a_0)$. Then make $y = b_1\dot q + b_0q$, so $Y = (b_1s + b_0)Q$. With $x_1 = q$, $x_2 = \dot q$, the matrix $A$ is exactly the companion matrix, $B = [0\ \ 1]^T$, and the numerator only changes the output row: $C = [b_0\ \ b_1]$. This is called the **controllable canonical form**.

```example A third-order equation
:::given
$\dddot y + 6\ddot y + 11\dot y + 6y = 6u$.
:::find
$A$ in phase-variable form, and its eigenvalues.
:::idea For a companion matrix nothing need be computed: the equation is the characteristic equation.
:::step Superdiagonal of 1s, last row $= -a_0, -a_1, -a_2$
$A = \begin{bmatrix}0 & 1 & 0\\ 0 & 0 & 1\\ -6 & -11 & -6\end{bmatrix}$, $B = \begin{bmatrix}0\\0\\6\end{bmatrix}$
:::step Characteristic equation = the left side of the equation with $s$ for each derivative
$s^3 + 6s^2 + 11s + 6 = 0$
:::step Try $s = -1$: $-1 + 6 - 11 + 6$
$0$, so $(s + 1)$ is a factor
:::step Divide out
$(s + 1)(s^2 + 5s + 6) = (s + 1)(s + 2)(s + 3)$
:::answer
Eigenvalues $\ans{-1,\ -2,\ -3}$. Sense check: their sum $-6$ equals the trace $0 + 0 - 6$ ✓ (the reason comes below).
:::more **A staircase of ones and a ground floor with all secrets.**

**Wrong turns**
- Signs +.
- −6, −11, −6 read from the wrong side: here symmetrical by luck at the ends: −6, −11, −6 ✓.
- 6 of the input put into C as well: once only.

**Quick checks:** trace −6 = sum of roots; determinant = −6 = product (−1)(−2)(−3) ✓.

**Final value for a unit step:** 6/6 = 1.

**Diagonal form:** the change of coordinates uses the **Vandermonde matrix**: columns [1, λ, λ²] ✓: eigenvectors of every companion matrix.

**Root search:** with positive coefficients only negative roots; try factors of 6.

**Stable without roots:** Routh: 6 · 11 > 6 ✓.

**With right side 6u + 2u̇:** C = [6 2 0], B = [0 0 1] ✓.

**Number of integrators** = order = 3.
:::remember **Sum of eigenvalues = trace.**
```

## From the state model to the transfer function

The transfer function assumes the system starts from rest, so take Laplace transforms with $x(0) = 0$. Differentiation becomes multiplication by $s$:

1. $\dot x = Ax + Bu$ becomes $sX(s) = AX(s) + BU(s)$.
2. Bring the $X$ terms together: $sX - AX = BU$. We cannot write $(s - A)$, because $s$ is a number and $A$ is a matrix; write $s$ as $sI$ ($I$ = identity matrix): $(sI - A)X = BU$.
3. Multiply by the inverse on the **left**: $X(s) = (sI - A)^{-1}BU(s)$.
4. Put this into the output equation $Y = CX + DU$:

$$Y(s) = \left[C(sI - A)^{-1}B + D\right]U(s)$$

```formula
Transfer function: $$G(s) = \frac{Y(s)}{U(s)} = C(sI - A)^{-1}B + D$$
Keep the order $C\,\cdot\,(sI - A)^{-1}\,\cdot\,B$: matrices cannot be swapped.
```

For a 2×2 matrix the inverse is quick: **swap the two diagonal entries, change the sign of the other two, divide by the determinant.**

$$\begin{bmatrix}p & q\\ r & t\end{bmatrix}^{-1} = \frac{1}{pt - qr}\begin{bmatrix}t & -q\\ -r & p\end{bmatrix}$$

```example Transfer function of the RLC circuit
:::given
$A = \begin{bmatrix}0 & 2\\ -1 & -3\end{bmatrix}$, $B = \begin{bmatrix}0\\1\end{bmatrix}$, $C = [1\ \ 0]$, $D = 0$.
:::find
$G(s) = V_C(s)/U(s)$.
:::idea Turn the matrix (sI − A) round, then B picks a column and C a row.
:::step $sI - A$
$\begin{bmatrix}s & -2\\ 1 & s + 3\end{bmatrix}$
:::step Determinant $= s(s + 3) - (-2)(1)$
$s^2 + 3s + 2$
:::step Swap the diagonal, change the signs of the others
$(sI - A)^{-1} = \dfrac{1}{s^2 + 3s + 2}\begin{bmatrix}s + 3 & 2\\ -1 & s\end{bmatrix}$
:::step Times $B = [0\ \ 1]^T$ picks the second column
$(sI - A)^{-1}B = \dfrac{1}{s^2 + 3s + 2}\begin{bmatrix}2\\ s\end{bmatrix}$
:::step $C = [1\ \ 0]$ picks the first entry
$G(s) = \dfrac{2}{s^2 + 3s + 2}$
:::answer
$\ans{G(s) = \dfrac{2}{(s + 1)(s + 2)}}$. Sense check with circuit theory: $\dfrac{1/LC}{s^2 + (R/L)s + 1/LC} = \dfrac{2}{s^2 + 3s + 2}$ ✓.
:::more **A detour with matrices** to a result that the voltage divider gives in one line.

**Wrong turns**
- Off-diagonals swapped: they keep their place, only the sign turns ✓.
- (C B)/det.
- The 2 on top lost.

**Finish:** 2/(s² + 3s + 2) ✓. Divider: (2/s)/(s + 3 + 2/s) ✓ the same.

**dc gain:** −CA⁻¹B = 1 ✓: quick formula without s: often asked.

**For the current as output (C = [0 1]):** s/(s² + 3s + 2): zero at 0: no dc current ✓.

**Only one entry is needed:** with B = [0; 1], C = [1 0]: entry (1, 2) of the inverse: −(minor)/det ✓: saves half the work.

**Poles of G ⊆ eigenvalues of A** ✓: equal if nothing cancels.

**First coefficients at high frequency:** CB = 0, CAB = 2: 2/s² ✓: relative degree 2.
:::remember **G = C(sI − A)⁻¹B + D. 2×2: swap the diagonal, turn the other signs.**
```

## Why the poles are the eigenvalues of A

Look again at the third step of the example. **Every** entry of $(sI - A)^{-1}$ has the same denominator, $\det(sI - A)$. That is not luck: the inverse of any matrix is its adjoint divided by its determinant,

$$(sI - A)^{-1} = \frac{\text{adj}(sI - A)}{\det(sI - A)}$$

and the adjoint contains only polynomials in $s$. So when we form $C(\ldots)B$, the denominator of $G(s)$ is $\det(sI - A)$. The poles of $G(s)$ are the roots of $\det(sI - A) = 0$.

Now recall what an **eigenvalue** $\lambda$ of $A$ is: a number for which some non-zero vector $v$ (an **eigenvector**) is only stretched by $A$, not turned: $Av = \lambda v$. Rewrite it as $(\lambda I - A)v = 0$. A matrix can send a non-zero vector to zero only if its determinant is zero. So the eigenvalues are the roots of $\det(\lambda I - A) = 0$: **the very same equation**.

```formula
Characteristic equation: $$\det(sI - A) = |sI - A| = 0$$
Its roots are the **eigenvalues of A** = the **poles of G(s)** (unless a pole is cancelled by a zero; see the end of this topic).
```

## The model is not unique, but the eigenvalues are

For the RLC circuit we chose $x_1 = v_C$, $x_2 = i_L$. Someone else might choose $x_1 = v_C$ and $x_2 = \dot v_C$ (phase variables) and get a different-looking $A$. Both are right. It is like measuring a room in metres or in feet: the numbers change, the room does not.

Any new choice is a mix of the old states: $z = Px$, where $P$ is a fixed invertible matrix (the "change of units"). Put $x = P^{-1}z$ into $\dot x = Ax + Bu$ and multiply by $P$:

$$\dot z = PAP^{-1}z + PBu, \qquad y = CP^{-1}z + Du$$

So the new system matrix is $\bar A = PAP^{-1}$ (a **similarity transform**). Its characteristic polynomial is

$$\det(sI - PAP^{-1}) = \det\big(P(sI - A)P^{-1}\big) = \det P\cdot\det(sI - A)\cdot\frac{1}{\det P} = \det(sI - A)$$

(we wrote $sI = P\,sI\,P^{-1}$ and used "the determinant of a product is the product of the determinants"). The same polynomial means the **same eigenvalues**. In the same way the $P$'s cancel inside $C(sI - A)^{-1}B$, so the transfer function is unchanged too.

```example Two models of the same circuit
:::given
RLC model $A = \begin{bmatrix}0 & 2\\ -1 & -3\end{bmatrix}$, $B = \begin{bmatrix}0\\1\end{bmatrix}$. New states $z_1 = v_C$, $z_2 = \dot v_C = 2i_L$, so $P = \begin{bmatrix}1 & 0\\ 0 & 2\end{bmatrix}$.
:::find
The new model $PAP^{-1}$, $PB$.
:::idea Other names for the states, the same circuit.
:::step $P^{-1}$ (invert each diagonal entry)
$\begin{bmatrix}1 & 0\\ 0 & 0.5\end{bmatrix}$
:::step $AP^{-1}$: second column times 0.5
$\begin{bmatrix}0 & 1\\ -1 & -1.5\end{bmatrix}$
:::step $PAP^{-1}$: second row times 2
$\begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}$
:::step $PB$: second entry times 2
$\begin{bmatrix}0\\2\end{bmatrix}$
:::answer
$\ans{\bar A = \begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}}$: the phase-variable form of $\ddot y + 3\dot y + 2y = 2u$. A different matrix, but the same eigenvalues −1 and −2 ✓.
:::more **The same room measured in metres or feet:** numbers change, the room does not.

**Wrong turns**
- P⁻¹AP: only for x = Pz; here z = Px ✓: read the definition.
- B unchanged.
- "Eigenvalues change": never ✓.

**What stays:** eigenvalues, trace −3, determinant 2, transfer function, controllability, observability ✓.
**What changes:** eigenvectors, A, B, C, Q_c.

**C̄ = CP⁻¹** = [1 0] ✓: G = 2/(s² + 3s + 2).

**It is the phase-variable form** of ÿ + 3ẏ + 2y = 2u ✓.

**Test by eye if two models can be the same:** compare trace and determinant first ✓: 5 seconds.

**Endlessly many models** for one G; but one G for each model ✓ MCQ.

**Best P:** eigenvectors: diagonal: decoupled.

**Physical states** can be measured, others are only easy to calculate with.
:::remember **Eigenvalues and G stay.**
```

## Trace and determinant: two quick checks

For a 2×2 matrix $A = \begin{bmatrix}a_{11} & a_{12}\\ a_{21} & a_{22}\end{bmatrix}$, expand the characteristic polynomial:

$$\det(sI - A) = (s - a_{11})(s - a_{22}) - a_{12}a_{21} = s^2 - (a_{11} + a_{22})s + (a_{11}a_{22} - a_{12}a_{21})$$

The middle coefficient holds the **trace** (sum of the diagonal) and the last one is $\det A$. But the same polynomial, written with its roots, is $(s - \lambda_1)(s - \lambda_2) = s^2 - (\lambda_1 + \lambda_2)s + \lambda_1\lambda_2$. Compare the two lines term by term:

```formula
$$\lambda_1 + \lambda_2 + \ldots + \lambda_n = \text{trace}\,A, \qquad \lambda_1\lambda_2\cdots\lambda_n = \det A$$
For a **triangular or diagonal** $A$, $\det(sI - A) = (s - a_{11})(s - a_{22})\cdots$, so the eigenvalues are the **diagonal entries**.
```

(For an $n\times n$ matrix, comparing the $s^{n-1}$ term and the constant term in the same way gives the same two facts.) Two uses in the exam:
- $\det A = 0$ means one eigenvalue is 0: a pole at the origin (an integrator).
- A positive trace means the eigenvalues add up to a positive number, so at least one has a positive real part: **unstable**, found in one second.

```example Eigenvalues without solving
:::given
(a) $A = \begin{bmatrix}0 & 1\\ -6 & -5\end{bmatrix}$; (b) $A = \begin{bmatrix}-3 & 7\\ 0 & -2\end{bmatrix}$.
:::find
The eigenvalues.
:::idea For 2×2 one only needs sum and product.
:::step (a) trace
$0 + (-5) = -5$
:::step (a) determinant
$0\times(-5) - (1)(-6) = 6$
:::step (a) two numbers with sum −5 and product 6
$-2$ and $-3$
:::step (b) triangular: read the diagonal
$-3$ and $-2$
:::answer
(a) $\ans{-2,\ -3}$; (b) $\ans{-3,\ -2}$ (the 7 above the diagonal does not matter).
:::more **Two numbers are known by their sum and product.**

**Wrong turns**
- (a) +2, +3: s² − (trace)s + det = s² + 5s + 6 ✓.
- (b) 7 included.
- det = −6.

**For any 2×2:** λ = t/2 ± √(t²/4 − d) ✓.

**Stability at a glance:** t < 0 and d > 0 ✓ the whole test for 2×2.

**Kinds of rest points**

| | |
|---|---|
| d < 0 | saddle |
| t² > 4d | node |
| t² < 4d | spiral |
| t = 0, d > 0 | centre: swings |

✓.

**Block-triangular** matrices: eigenvalues of the blocks: 4×4 problems shrink ✓: GATE's trick.

**det A = 0:** one eigenvalue 0: an integrator.

**Link to maths:** same chapter, other name: characteristic polynomial.
:::remember **Trace = sum, determinant = product. Triangular: read the diagonal.**
```

## Controllability and observability

Write a system in **diagonal form**, where each state is a separate **mode** that moves on its own: $\dot x_1 = -x_1 + b_1u$, $\dot x_2 = -2x_2 + b_2u$, and $y = c_1x_1 + c_2x_2$. Two things can go wrong.

![Uncontrollable: no road from the input into mode 2. Unobservable: no road from mode 2 to the output](fig:ct7-ctrb)

- If $b_2 = 0$, the input has **no road into mode 2**. Whatever we do with $u$, $x_2$ just decays on its own. We cannot steer it: the system is **not controllable**.
- If $c_2 = 0$, mode 2 has **no road out** to the output. It may be moving, but $y$ never shows it, so by watching $y$ we can never work out $x_2$: the system is **not observable**.

```definition
- **Controllable:** the input can move the state from any value to any other value in finite time.
- **Observable:** the initial state can be worked out from the output (and the known input) over a finite time.
```

```remember
- In diagonal form (distinct eigenvalues), a mode is **uncontrollable** if its **row of B is zero**, and **unobservable** if its **column of C is zero**.
```

### The Kalman rank test, with the reason (2×2 case)

When $A$ is not diagonal the "roads" are hidden, so we need a test. Start at $x = 0$ and give a short push $u$. At the first instant $\dot x = Bu$: the state moves in the **direction of $B$**. A moment later the state is no longer zero, so $A$ acts on it and bends the motion: the new push is in the **direction $AB$**. Next would come $A^2B$, and so on.

For a 2×2 matrix, $A^2B$ brings nothing new. A matrix satisfies its own characteristic equation (the **Cayley–Hamilton theorem**): $A^2 - (\text{trace})A + (\det)I = 0$. So $A^2B = (\text{trace})AB - (\det)B$, a mix of the two directions we already have. All the directions in which the input can ever push the state are mixes of $B$ and $AB$.

- If $B$ and $AB$ point in **different directions**, their mixes cover the whole plane: any state can be reached. **Controllable.**
- If they lie on **one line**, the input can only slide the state along that line. **Not controllable.**

Two columns lie on one line exactly when the matrix they form has determinant zero (rank less than 2).

**Observability, the same idea.** With no input, the output and its rate at $t = 0$ are $y(0) = Cx(0)$ and $\dot y(0) = C\dot x(0) = CAx(0)$. That is two equations for the two unknowns $x_1(0)$, $x_2(0)$. They can be solved exactly when the rows $C$ and $CA$ are independent, that is, when $\det\begin{bmatrix}C\\ CA\end{bmatrix} \ne 0$.

```formula
**Kalman tests** ($n$ states):
- Controllability matrix $Q_c = [B\ \ AB\ \ A^2B\ \ldots\ A^{n-1}B]$ must have rank $n$.
- Observability matrix $Q_o = \begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix}$, or its transpose $[C^T\ \ A^TC^T\ \ldots\ (A^T)^{n-1}C^T]$, must have rank $n$.
For one input and $n = 2$: controllable $\Leftrightarrow \det[B\ \ AB] \ne 0$.
```

```example Controllability check
:::given
$A = \begin{bmatrix}-1 & 0\\ 0 & -2\end{bmatrix}$, $B = \begin{bmatrix}1\\0\end{bmatrix}$.
:::find
Is it controllable?
:::idea Can the input push every state, even if by a detour?
:::step $AB$
$\begin{bmatrix}-1\\0\end{bmatrix}$
:::step $Q_c = \begin{bmatrix}1 & -1\\ 0 & 0\end{bmatrix}$, determinant
$0$ → rank 1
:::answer
**Not controllable**: $B$ and $AB$ both lie along $x_1$; the input never reaches $x_2$ (diagonal form, second row of $B$ is zero ✓).
:::more **A tap over the first of two separate tubs:** the second never gets water.

**Wrong turns**
- "Stable, so controllable": different things ✓.
- AB = [−1; −2].
- Rank 1 = controllable.

**With coupling a₂₁ = 1:** AB = [−1; 1]: det = 1: controllable by a detour ✓.

**Two equal eigenvalues on the diagonal with one input:** never controllable: both react the same way: cannot be separated ✓ MCQ.

**Here at least "stabilisable":** the unreachable state dies by itself (−2) ✓.

**In G(s)** the hidden mode does not appear: 1/(s + 1).

**What does controllable give?** State feedback may put the poles **anywhere** ✓.

**Three states:** [B AB A²B]: 3×3 determinant.

**Practice:** a satellite with a nozzle only on one axis.
:::remember **det[B AB] ≠ 0.** A zero in B on the diagonal form: not reachable.
```

```example A non-diagonal check of both
:::given
$A = \begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}$, $B = \begin{bmatrix}0\\1\end{bmatrix}$, $C = [2\ \ 1]$.
:::find
Controllability and observability.
:::idea Controllable: does the input reach it. Observable: does it show at the output.
:::step $AB$ = second column of $A$
$\begin{bmatrix}1\\ -3\end{bmatrix}$
:::step $\det[B\ \ AB] = \det\begin{bmatrix}0 & 1\\ 1 & -3\end{bmatrix}$
$0\times(-3) - 1\times1 = -1 \ne 0$ → controllable
:::step $CA = [2\ \ 1]\begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}$
$[2\times0 + 1\times(-2)\ \ \ \ 2\times1 + 1\times(-3)] = [-2\ \ -1]$
:::step $\det\begin{bmatrix}2 & 1\\ -2 & -1\end{bmatrix}$
$2\times(-1) - 1\times(-2) = 0$ → not observable
:::answer
$\ans{\text{controllable, but not observable}}$. The next section shows what is hiding.
:::more **A machine that obeys, but hides something from the dial.**

**Wrong turns**
- Order of rows and determinant sign: only ≠ 0 counts ✓.
- "Companion form is always both": only controllable ✓.
- C = [2 1] read as numerator 2s + 1: it is s + 2 ✓.

**Transfer function:** (s + 2)/((s + 1)(s + 2)) = 1/(s + 1): the cancelled −2 is the hidden mode ✓: this is the quick way: a cancelled factor always means a loss.

**Which one is lost?** In controllable form: observability; in observable form: controllability ✓.

**If the hidden mode were +2:** output calm, inside something grows till it breaks: "internal instability" ✓: never cancel an unstable pole.

**Which start value stays unseen?** x(0) = [1; −2]: y = 0 for ever ✓: eigenvector of −2.

**Duality:** (A, C) observable ⇔ (Aᵀ, Cᵀ) controllable.
:::remember **det[C; CA] = 0: a pole is cancelled in G.**
```

### The link with pole–zero cancellation

Find the transfer function of the system in the last example. $A$ and $B$ are in companion form, so (as in the RLC example) $(sI - A)^{-1}B = \dfrac{1}{s^2 + 3s + 2}\begin{bmatrix}1\\ s\end{bmatrix}$, and

$$G(s) = [2\ \ 1]\cdot\frac{1}{(s + 1)(s + 2)}\begin{bmatrix}1\\ s\end{bmatrix} = \frac{s + 2}{(s + 1)(s + 2)} = \frac{1}{s + 1}$$

The state model has two eigenvalues, −1 and −2, but the transfer function shows only one pole. The mode at −2 is still inside the system; the output simply cannot see it, so the zero at −2 "cancels" it. **A cancellation in $G(s)$ is the transfer function's way of hiding an unobservable or uncontrollable mode.**

This matters. If the hidden mode had been at $+2$ instead of −2, the transfer function would look perfectly stable while a state inside quietly grew without limit: a capacitor voltage creeping up until something fails. The transfer function tells you only about the part that is both reachable and visible.

```remember
- A pole–zero **cancellation** in the transfer function means the state model is uncontrollable or unobservable (or both); the transfer function hides that mode.
- Controllable **and** observable ⇔ no cancellation: the order of $G(s)$ equals the number of states.
- Poles of $G(s)$ are some or all of the eigenvalues of $A$; all of them when nothing cancels.
```

## How the exam asks it

```remember
- State variables = energy stores (capacitor voltages, inductor currents, positions, speeds); their number = order.
- $\dot x = Ax + Bu$, $y = Cx + Du$; $G(s) = C(sI - A)^{-1}B + D$.
- Poles = eigenvalues of A = roots of $|sI - A| = 0$.
- A state model is **not unique** (many choices of state, $\bar A = PAP^{-1}$), but the eigenvalues and transfer function are.
- Eigenvalues of a **triangular or diagonal** matrix are its diagonal entries.
- Sum of eigenvalues = trace of A; product = det A.
- Companion form: 1s above the diagonal, last row $-a_0, -a_1, \ldots$
- Controllable if $[B\ AB\ \ldots]$ has full rank; observable if $[C;\ CA;\ \ldots]$ has full rank.
```

```watchout
- $C$ in a circuit is a capacitance; $C$ in $y = Cx$ is the output matrix. Keep them apart.
- Write $(sI - A)$, never $(s - A)$; and keep the order $C(sI - A)^{-1}B$.
- A diagonal $A$ with a **repeated** eigenvalue (e.g. $A = -I$) and one input is never controllable: $AB = -B$ lies on the same line as $B$.
- A stable-looking transfer function does not prove the inside is stable: a cancelled unstable mode is still there.
```

**Typical GATE-style question:** For $A = \begin{bmatrix}0 & 1\\ -6 & -5\end{bmatrix}$, the eigenvalues are (A) −1, −6 (B) −2, −3 (C) 2, 3 (D) −1, −5. Answer: (B), $s^2 + 5s + 6 = 0$.
