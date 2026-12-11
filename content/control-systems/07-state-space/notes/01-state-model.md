To predict where a ball will be a moment from now, you need two numbers: where it is and how fast it is going. Those two numbers are its **state**. Know them, and the input, and the whole future follows.

A state model writes any system this way: a few first-order equations, one for each stored quantity (a capacitor voltage, an inductor current, a position, a speed). It handles many inputs and outputs at once, and a computer can solve it directly.

## State variables

```definition
**State variables:** the smallest set of variables which, with the inputs, fully decide the future behaviour of a system. In circuits: capacitor voltages and inductor currents. Their number = order of the system.
```

```formula
State model: $$\dot x = Ax + Bu, \qquad y = Cx + Du$$
$A$ ($n\times n$) system matrix, $B$ input matrix, $C$ output matrix, $D$ feed-through.
Transfer function: $$G(s) = C(sI - A)^{-1}B + D$$
Poles of $G(s)$ = **eigenvalues of A** = roots of $|sI - A| = 0$.
```

```example State model from a differential equation
:::given
$\ddot y + 3\dot y + 2y = u$.
:::find
A state model.
:::step Choose $x_1 = y$, $x_2 = \dot y$
$\dot x_1 = x_2$
:::step From the equation
$\dot x_2 = -2x_1 - 3x_2 + u$
:::step Matrices
$A = \begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}$, $B = \begin{bmatrix}0\\1\end{bmatrix}$, $C = [1\ \ 0]$
:::answer
**Phase-variable (companion) form;** eigenvalues −1, −2.
```

```remember
- A state model is **not unique** (many choices of state), but the eigenvalues and transfer function are.
- Eigenvalues of a **triangular or diagonal** matrix are its diagonal entries.
- Sum of eigenvalues = trace of A; product = det A.
```

![The state model as a block diagram: the loop through A is the system's own dynamics](fig:ct7-state)

## Controllability and observability

```definition
- **Controllable:** the input can move the state from any value to any other in finite time.
**Kalman test:** $Q_c = [B\ \ AB\ \ A^2B\ \ldots\ A^{n-1}B]$ must have rank $n$.
- **Observable:** the initial state can be found from the output over a finite time.
$Q_o = [C^T\ \ A^TC^T\ \ldots\ (A^T)^{n-1}C^T]$ must have rank $n$.
```

```example Controllability check
:::given
$A = \begin{bmatrix}-1 & 0\\ 0 & -2\end{bmatrix}$, $B = \begin{bmatrix}1\\0\end{bmatrix}$.
:::find
Is it controllable?
:::step $AB$
$\begin{bmatrix}-1\\0\end{bmatrix}$
:::step $Q_c = \begin{bmatrix}1 & -1\\ 0 & 0\end{bmatrix}$, determinant
$0$ → rank 1
:::answer
**Not controllable** — the input never reaches $x_2$.
```

```remember
- In diagonal form, a mode is uncontrollable if its row of B is zero, unobservable if its column of C is zero.
- A pole–zero **cancellation** in the transfer function means the state model is uncontrollable or unobservable (the transfer function hides that mode).
```

## How the exam asks it

```remember
- Poles = eigenvalues of A = roots of $|sI - A| = 0$; $G(s) = C(sI-A)^{-1}B + D$.
- Sum of eigenvalues = trace A; product = det A.
- Controllable if $[B\ AB\ \ldots]$ has full rank; observable if $[C;\ CA;\ \ldots]$ has full rank.
```

**Typical GATE-style question:** For $A = \begin{bmatrix}0 & 1\\ -6 & -5\end{bmatrix}$, the eigenvalues are (A) −1, −6 (B) −2, −3 (C) 2, 3 (D) −1, −5. Answer: (B), $s^2 + 5s + 6 = 0$.
