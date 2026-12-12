For a single first-order equation $\dot x = ax$, the answer is $x(t) = e^{at}x(0)$. The state equation is the same idea with a matrix: $x(t) = e^{At}x(0)$. That matrix $e^{At}$ is called the **state transition matrix**: it carries the state from time 0 to time $t$.

## Solution of the state equation

```formula
$$x(t) = \Phi(t)x(0) + \int_0^t\Phi(t - \tau)Bu(\tau)\,d\tau$$
**State transition matrix:** $$\Phi(t) = e^{At} = \mathcal L^{-1}\left[(sI - A)^{-1}\right]$$
```

```remember
Properties of $\Phi(t)$:
- $\Phi(0) = I$
- $\Phi^{-1}(t) = \Phi(-t)$
- $\Phi(t_1 + t_2) = \Phi(t_1)\Phi(t_2)$
- $\dot\Phi = A\Phi$
For a diagonal $A = \text{diag}(\lambda_1, \lambda_2)$: $\Phi = \text{diag}(e^{\lambda_1t}, e^{\lambda_2t})$.
```

```example STM of a triangular matrix
:::given
$A = \begin{bmatrix}1 & 0\\ 1 & 1\end{bmatrix}$.
:::find
$\Phi(t)$.
:::step $sI - A = \begin{bmatrix}s - 1 & 0\\ -1 & s - 1\end{bmatrix}$, determinant
$(s - 1)^2$
:::step Inverse $= \dfrac{1}{(s-1)^2}\begin{bmatrix}s - 1 & 0\\ 1 & s - 1\end{bmatrix}$
$\begin{bmatrix}\frac1{s-1} & 0\\ \frac1{(s-1)^2} & \frac1{s-1}\end{bmatrix}$
:::step Inverse Laplace each entry
$\begin{bmatrix}e^t & 0\\ te^t & e^t\end{bmatrix}$
:::answer
**$\Phi(t) = \begin{bmatrix}e^t & 0\\ te^t & e^t\end{bmatrix}$** (check: $\Phi(0) = I$).
```

```example Free response of a stable system
:::given
$\dot x = \begin{bmatrix}-3 & 1\\ 0 & -2\end{bmatrix}x$, $x(0) = [10\ \ -10]^T$.
:::find
$x(\infty)$.
:::step Triangular: eigenvalues are the diagonal
$-3$, $-2$
:::step Both negative → every term of $\Phi(t)$ decays
$\Phi(\infty) = 0$
:::answer
**$x(\infty) = [0\ \ 0]^T$.**
```

## Stability in state space

```remember
- The system is (asymptotically) stable if **all eigenvalues of A have negative real parts**.
- Response to $x(0)$ along an eigenvector $v_i$ stays along that eigenvector: $x(t) = e^{\lambda_it}v_i$.
- A general initial state is split into eigenvector parts: $x(0) = c_1v_1 + c_2v_2$ → $x(t) = c_1e^{\lambda_1t}v_1 + c_2e^{\lambda_2t}v_2$.
```

## How the exam asks it

```remember
- $\Phi(t) = e^{At} = \mathcal L^{-1}[(sI - A)^{-1}]$; $\Phi(0) = I$; $\Phi^{-1}(t) = \Phi(-t)$.
- Diagonal A: $\Phi = \text{diag}(e^{\lambda_it})$.
- Stable when every eigenvalue of A has a negative real part.
```

**Typical GATE-style question:** For $A = \begin{bmatrix}-1 & 0\\ 0 & -2\end{bmatrix}$, $\Phi(t)$ is (A) $\text{diag}(e^{t}, e^{2t})$ (B) $\text{diag}(e^{-t}, e^{-2t})$ (C) $\text{diag}(-e^{-t}, -2e^{-2t})$ (D) $I$. Answer: (B).
