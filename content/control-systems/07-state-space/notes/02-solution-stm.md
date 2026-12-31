## What we want to find

In topic 1 we wrote a system as $\dot x = Ax + Bu$. That equation only tells us how fast the state is changing **right now**. What we really want is the state at every later time: "the capacitor started at 3 V, the step came on at $t = 0$; what is the voltage at $t = 2$ s?"

We build the answer the way a good teacher builds anything: first the simplest case (one state, no input), then many states with no input, then the input on top.

## One state, no input: $\dot x = ax$

Think of a cup of hot tea cooling in a room. The hotter it is (above the room), the faster it cools. "Rate proportional to the amount" is the equation $\dot x = ax$, where $x$ is the temperature above the room and $a$ is a negative number (unit: 1/s).

Which function has a derivative equal to $a$ times itself? The exponential: $\dfrac{d}{dt}e^{at} = a\,e^{at}$. So $x(t) = e^{at}\cdot(\text{number})$, and at $t = 0$ the number must be $x(0)$:

$$x(t) = e^{at}x(0)$$

![Solution of x-dot = a x for a negative, zero and positive a](fig:ct7-scalar)

The sign of $a$ decides everything:
- $a < 0$: $x$ dies away. After one **time constant** $\tau = 1/|a|$ only $e^{-1} = 0.37$ of it is left.
- $a = 0$: $x$ stays where it is.
- $a > 0$: $x$ grows without limit (like money at compound interest).

```example A cooling cup
:::given
$\dot x = -2x$, $x(0) = 5$ (°C above the room).
:::find
$x$ at $t = 0.5$ s.
:::idea The hotter it is, the quicker it cools: always the same share per time.
:::step $x(t) = e^{at}x(0)$ with $a = -2$, $t = 0.5$
$at = -2\times0.5 = -1$
:::step $e^{-1}$
$0.368$
:::step $x = 0.368\times5$
$1.84$
:::answer
$\ans{x(0.5) \approx 1.84}$ °C above the room. Sense check: 0.5 s is exactly one time constant ($1/2$ s), so 37 % of 5 is left ✓.
:::more **Tea in a cold room:** in each half second it loses 63% of its extra warmth.

**Wrong turns**
- 5 − 2 · 0.5 = 4: straight line.
- e^(+1).
- 0.368.

**Time to 1 °C:** ln 5/2 = 0.80 s ✓.

**e^(at) is the scalar Φ:** all that follows is only this with matrices ✓: Φ(0) = 1, Φ(t₁ + t₂) = Φ(t₁)Φ(t₂), Φ⁻¹(t) = Φ(−t).

**With a = +2:** 13.6 after 0.5 s: unstable.

**After a second step of 0.5 s:** 1.84 · 0.368 = 0.68 ✓: product rule: digital: x[k + 1] = 0.368x[k].

**From two measurements to a:** a = ln(x₂/x₁)/Δt ✓.

**Units:** a in 1/s.

**Same equation:** discharge of a coil, decay of an isotope, money with negative interest.
:::remember **x = e^(at)x(0).**
```

## Many states, no input: the matrix exponential

For $\dot x = Ax$ we would love to write $x(t) = e^{At}x(0)$. But what does "$e$ to the power of a matrix" mean? Go back to how the ordinary exponential is built, from its series:

$$e^{at} = 1 + at + \frac{(at)^2}{2!} + \frac{(at)^3}{3!} + \ldots$$

Every term is made only of multiplying and adding, and we can multiply and add matrices. So we **define** the matrix exponential by the same series:

```definition
**State transition matrix (STM):**
$$\Phi(t) = e^{At} = I + At + \frac{A^2t^2}{2!} + \frac{A^3t^3}{3!} + \ldots$$
An $n\times n$ matrix of functions of $t$. It "carries" the state from time 0 to time $t$: $x(t) = \Phi(t)\,x(0)$.
```

**Does it really solve $\dot x = Ax$?** Differentiate the series term by term:

$$\frac{d}{dt}e^{At} = 0 + A + \frac{2A^2t}{2!} + \frac{3A^3t^2}{3!} + \ldots = A\left(I + At + \frac{A^2t^2}{2!} + \ldots\right) = A\,e^{At}$$

So $x(t) = e^{At}x(0)$ gives $\dot x = Ae^{At}x(0) = Ax$ ✓, and at $t = 0$ the series is just $I$, so $x(0) = x(0)$ ✓. It is the solution.

Two cases where the series can be summed by hand:

- **Diagonal $A$.** Powers of a diagonal matrix are diagonal: $\text{diag}(\lambda_1, \lambda_2)^k = \text{diag}(\lambda_1^k, \lambda_2^k)$. So each diagonal place collects its own series $1 + \lambda_it + \ldots = e^{\lambda_it}$. Each state just does its own scalar exponential.
- **A matrix whose powers become zero.** Then the series stops after a few terms.

```formula
$$\text{Diagonal: } A = \begin{bmatrix}\lambda_1 & 0\\ 0 & \lambda_2\end{bmatrix} \ \Rightarrow\ \Phi(t) = \begin{bmatrix}e^{\lambda_1t} & 0\\ 0 & e^{\lambda_2t}\end{bmatrix}$$
```

```example A cart rolling freely (the series stops)
:::given
$A = \begin{bmatrix}0 & 1\\ 0 & 0\end{bmatrix}$: $x_1$ = position, $x_2$ = speed, no force.
:::find
$\Phi(t)$ and what it means.
:::idea The series ends when a power of A is zero.
:::step $A^2 = \begin{bmatrix}0 & 1\\ 0 & 0\end{bmatrix}\begin{bmatrix}0 & 1\\ 0 & 0\end{bmatrix}$
$\begin{bmatrix}0 & 0\\ 0 & 0\end{bmatrix}$, so every later term is zero too
:::step $\Phi = I + At$
$\begin{bmatrix}1 & t\\ 0 & 1\end{bmatrix}$
:::step $x(t) = \Phi x(0)$
$x_1(t) = x_1(0) + t\,x_2(0)$, $x_2(t) = x_2(0)$
:::answer
$\ans{\Phi(t) = \begin{bmatrix}1 & t\\ 0 & 1\end{bmatrix}}$: "new position = old position + speed × time, speed unchanged". Physics ✓.
:::more **A shopping cart let go on ice.**

**Wrong turns**
- e^t in the places of the ones.
- t in the lower corner.
- "A² = 0, so Φ = 0".

**Nilpotent:** powers end: 3×3 with two ones above: I + At + A²t²/2: t²/2 in the corner ✓.

**By Laplace:** (sI − A)⁻¹ = [1/s 1/s²; 0 1/s] ✓.

**Force as input:** B = [0; 1]: x₁ = t²/2, x₂ = t ✓ school physics.

**Properties to test an option:** Φ(0) = I ✓; Φ′(0) = A ✓: with these two one finds the right matrix among four in 15 seconds: the most valuable trick of the lesson.

**Stable?** Double eigenvalue 0 with chain: grows with t: unstable ✓.

**Φ(−t):** 1, −t: running backward.

**Discrete form:** Δt = T: used in GPS filters (Kalman).
:::remember **Φ = I + At + A²t²/2 + …** Φ(0) = I.
```

## Finding Φ(t) with the Laplace transform

The series is good for proving things but slow for a full 2×2 matrix. The Laplace transform is faster. Transform $\dot x = Ax$, this time **keeping** the starting value (the derivative rule is $\mathcal L\{\dot x\} = sX(s) - x(0)$):

1. $sX(s) - x(0) = AX(s)$
2. $(sI - A)X(s) = x(0)$
3. $X(s) = (sI - A)^{-1}x(0)$

Compare with $x(t) = \Phi(t)x(0)$. The matrix that multiplies $x(0)$ in the $s$-world is $(sI - A)^{-1}$, so in the time world it must be $\Phi(t)$:

```formula
**State transition matrix:** $$\Phi(t) = e^{At} = \mathcal L^{-1}\left[(sI - A)^{-1}\right]$$
($(sI - A)^{-1}$ is called the **resolvent matrix**.) Take the inverse Laplace of **each entry**.
```

```example STM of a triangular matrix
:::given
$A = \begin{bmatrix}1 & 0\\ 1 & 1\end{bmatrix}$.
:::find
$\Phi(t)$.
:::idea Repeated eigenvalue: a t comes in.
:::step $sI - A = \begin{bmatrix}s - 1 & 0\\ -1 & s - 1\end{bmatrix}$, determinant
$(s - 1)^2$
:::step Inverse $= \dfrac{1}{(s-1)^2}\begin{bmatrix}s - 1 & 0\\ 1 & s - 1\end{bmatrix}$
$\begin{bmatrix}\frac1{s-1} & 0\\ \frac1{(s-1)^2} & \frac1{s-1}\end{bmatrix}$
:::step Inverse Laplace each entry ($\frac{1}{(s-1)^2} \leftrightarrow te^t$)
$\begin{bmatrix}e^t & 0\\ te^t & e^t\end{bmatrix}$
:::answer
**$\Phi(t) = \begin{bmatrix}e^t & 0\\ te^t & e^t\end{bmatrix}$** (check: $\Phi(0) = I$ ✓). The repeated eigenvalue 1 brings the $te^t$ term.
:::more **A teacher and a pupil:** the first grows alone, the second also gets from the first.

**Wrong turns**
- te^t in the upper corner: transposed ✓.
- e^t everywhere.
- 1 + t.

**Quick for triangular with equal diagonal:** A = I + N, N = [0 0; 1 0]: e^(At) = e^t(I + Nt) ✓ one line.

**Check Φ′(0):** (2,1): (1 + t)e^t → 1 ✓.

**If diagonal were a, b:** corner (e^(at) − e^(bt))/(a − b) ✓; for b → a: te^(at).

**Number:** x(0) = [1; 0], t = 1: [2.72; 2.72].

**Unstable:** +1.

**With −1:** te^(−t): first rises to 0.37, then falls ✓.

**Not diagonalisable:** only one eigenvector [0; 1] ✓: Jordan case: sign: te^(λt).

**determinant** e^(2t) = e^(trace · t) ✓.
:::remember **1/(s − 1)² → te^t.**
```

```example A full 2×2 matrix with partial fractions
:::given
$A = \begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}$ (eigenvalues −1, −2).
:::find
$\Phi(t)$.
:::idea Invert, split each entry, transform back.
:::step $sI - A$ and its determinant
$\begin{bmatrix}s & -1\\ 2 & s + 3\end{bmatrix}$, $\ s(s + 3) + 2 = (s + 1)(s + 2)$
:::step Swap the diagonal, change the signs of the others
$(sI - A)^{-1} = \dfrac{1}{(s + 1)(s + 2)}\begin{bmatrix}s + 3 & 1\\ -2 & s\end{bmatrix}$
:::step $\dfrac{s + 3}{(s+1)(s+2)}$: cover-up at $s = -1$ gives $\frac{2}{1}$, at $s = -2$ gives $\frac{1}{-1}$
$\dfrac{2}{s + 1} - \dfrac{1}{s + 2} \leftrightarrow 2e^{-t} - e^{-2t}$
:::step $\dfrac{1}{(s+1)(s+2)}$
$\dfrac{1}{s + 1} - \dfrac{1}{s + 2} \leftrightarrow e^{-t} - e^{-2t}$
:::step $\dfrac{-2}{(s+1)(s+2)}$ is −2 times the last one
$-2e^{-t} + 2e^{-2t}$
:::step $\dfrac{s}{(s+1)(s+2)}$: cover-up gives $\frac{-1}{1}$ and $\frac{-2}{-1}$
$-\dfrac{1}{s + 1} + \dfrac{2}{s + 2} \leftrightarrow -e^{-t} + 2e^{-2t}$
:::answer
$\ans{\Phi(t) = \begin{bmatrix}2e^{-t} - e^{-2t} & e^{-t} - e^{-2t}\\ -2e^{-t} + 2e^{-2t} & -e^{-t} + 2e^{-2t}\end{bmatrix}}$. Check at $t = 0$: $\begin{bmatrix}1 & 0\\ 0 & 1\end{bmatrix}$ ✓. Every entry is built from $e^{-t}$ and $e^{-2t}$: one exponential per eigenvalue.
:::more **Four small partial fractions** for four corners.

**Wrong turns**
- −2 and 1 in the wrong corners: inverse: signs turn, places stay ✓.
- s/((s + 1)(s + 2)): −1 and +2 ✓: exchanged often.
- Φ(0) not tested.

**Finish:** first row: 2e^(−t) − e^(−2t), e^(−t) − e^(−2t); second: −2e^(−t) + 2e^(−2t), −e^(−t) + 2e^(−2t) ✓.

**For companion matrices the second row is the derivative of the first** ✓: since x₂ = ẋ₁: half of the work saved.

**By Cayley-Hamilton:** e^(At) = α₀I + α₁A: e^(−t) = α₀ − α₁, e^(−2t) = α₀ − 2α₁: α₁ = e^(−t) − e^(−2t), α₀ = 2e^(−t) − e^(−2t) ✓: quickest of all; no inverse.

**Tests:** Φ(0) = I; det = e^(−3t).

**Every entry** is a mixture of only e^(−t) and e^(−2t): kills wrong options.
:::remember **Test: t = 0 must give I.**
```

That last remark is the key fact of this topic: **every entry of Φ(t) is a mix of $e^{\lambda_it}$ terms, one for each eigenvalue** (with extra $t\,e^{\lambda t}$ terms when an eigenvalue repeats). The reason is the partial fractions: the denominator of every entry is $\det(sI - A)$, whose roots are the eigenvalues.

## Properties of Φ(t), each with its reason

Think of $\Phi(t)$ as a machine: "put in the state now, get out the state $t$ seconds later".

![Phi carries the state along its path: two moves in a row equal one longer move, and Phi(-t) runs back](fig:ct7-stm-carry)

```remember
Properties of $\Phi(t)$, with the one-line reason:
- $\Phi(0) = I$: moving forward by zero time changes nothing.
- $\dot\Phi(t) = A\Phi(t)$: each column of $\Phi$ is itself a solution of $\dot x = Ax$. So $A = \dot\Phi(0)$.
- $\Phi(t_1 + t_2) = \Phi(t_1)\Phi(t_2)$: going $t_1$ and then $t_2$ is the same as going $t_1 + t_2$ (the system does not change with time).
- $\Phi^{-1}(t) = \Phi(-t)$: go forward $t$, then back $t$, and you are where you started: $\Phi(-t)\Phi(t) = \Phi(0) = I$.
- $[\Phi(t)]^k = \Phi(kt)$: $k$ moves of $t$ each make one move of $kt$.
- $\Phi(t_2 - t_1)\Phi(t_1 - t_0) = \Phi(t_2 - t_0)$: from $t_0$ to $t_1$, then $t_1$ to $t_2$.
- Eigenvalues of $\Phi(t)$ are $e^{\lambda_it}$, so $\det\Phi(t) = e^{\lambda_1t}e^{\lambda_2t}\cdots = e^{(\text{trace}A)t}$. Since this is never zero, $\Phi(t)$ always has an inverse.
For a diagonal $A = \text{diag}(\lambda_1, \lambda_2)$: $\Phi = \text{diag}(e^{\lambda_1t}, e^{\lambda_2t})$.
```

Why are the eigenvalues of $\Phi(t)$ equal to $e^{\lambda t}$? If $Av = \lambda v$ then $A^2v = A(\lambda v) = \lambda^2v$, and so on: $A^kv = \lambda^kv$. Put this into the series: $e^{At}v = \left(1 + \lambda t + \frac{(\lambda t)^2}{2!} + \ldots\right)v = e^{\lambda t}v$.

```example Find A from Φ(t)
:::given
$\Phi(t) = \begin{bmatrix}2e^{-t} - e^{-2t} & e^{-t} - e^{-2t}\\ -2e^{-t} + 2e^{-2t} & -e^{-t} + 2e^{-2t}\end{bmatrix}$.
:::find
$A$, using $A = \dot\Phi(0)$.
:::idea The slope of Φ at the start is A itself.
:::step Differentiate the (1,1) entry and put $t = 0$
$-2e^{-t} + 2e^{-2t} \to -2 + 2 = 0$
:::step (1,2) entry
$-e^{-t} + 2e^{-2t} \to -1 + 2 = 1$
:::step (2,1) entry
$2e^{-t} - 4e^{-2t} \to 2 - 4 = -2$
:::step (2,2) entry
$e^{-t} - 4e^{-2t} \to 1 - 4 = -3$
:::answer
$\ans{A = \begin{bmatrix}0 & 1\\ -2 & -3\end{bmatrix}}$, the matrix we started from ✓. Also $\det\Phi = e^{-3t}$ = $e^{(\text{trace})t}$ with trace −3 ✓.
:::more **The first step tells the direction of the whole walk.**

**Wrong turns**
- Φ(0) = I given as A.
- Chain rule: −2 forgotten.
- A = ln of the entries.

**Second way, without derivative:** eigenvalues −1, −2 seen in the exponents ✓ trace −3, determinant 2: options thinned out.

**When is a matrix a Φ at all?** Φ(0) = I and Φ(2t) = Φ(t)² ✓: question type "which of these can be a state transition matrix".

**A⁻¹ from Φ?** ∫Φ dt = A⁻¹(Φ − I).

**If Φ(1) is only known as numbers:** then eigenvalues by ln: digital → continuous.

**Find Φ⁻¹:** put −t ✓: no inverse needed: 2e^t − e^(2t) and so on.

**Diagonal case:** Φ = diag(e^(−2t), e^(−t)): A = diag(−2, −1) in the head.
:::remember **A = Φ′(0).**
```

## Adding the input: the complete solution

**One state first.** $\dot x = ax + bu$. Here is a neat trick: multiply both sides by $e^{-at}$ and notice that the left side becomes one derivative:

$$\frac{d}{dt}\left(e^{-at}x\right) = e^{-at}\dot x - ae^{-at}x = e^{-at}(\dot x - ax) = e^{-at}\,b\,u(t)$$

Integrate from 0 to $t$ (using $\tau$ for the time inside the integral):

$$e^{-at}x(t) - x(0) = \int_0^t e^{-a\tau}\,b\,u(\tau)\,d\tau$$

Multiply by $e^{at}$:

$$x(t) = e^{at}x(0) + \int_0^t e^{a(t - \tau)}\,b\,u(\tau)\,d\tau$$

**What the integral means.** Think of taking a medicine: each small dose $b\,u(\tau)\,d\tau$ given at time $\tau$ then fades in the body for the time that is left, $t - \tau$, so by now it has shrunk by $e^{a(t - \tau)}$. The integral adds up all the faded doses. The first term is what is left of the starting amount.

**Many states.** The same steps work with $e^{-At}$ in place of $e^{-at}$ (it obeys the same derivative rule), so:

```formula
$$x(t) = \underbrace{\Phi(t)x(0)}_{\text{zero-input response}} + \underbrace{\int_0^t\Phi(t - \tau)Bu(\tau)\,d\tau}_{\text{zero-state response}}$$
In Laplace form: $X(s) = (sI - A)^{-1}x(0) + (sI - A)^{-1}BU(s)$. Output: $y = Cx + Du$.
```

The **zero-input** part is what the system does with its memory alone (input switched off). The **zero-state** part is what the input does to a system that started at rest. For a linear system the total is simply their sum.

![Zero-input part, zero-state part and their sum for x-dot = -2x + 4u, x(0) = 3, unit step](fig:ct7-zi-zs)

```example One state with a step input
:::given
$\dot x = -2x + 4u$, $x(0) = 3$, $u$ = unit step.
:::find
$x(t)$.
:::idea Two parts: what was there dies out, what is fed builds up.
:::step Zero-input part $e^{at}x(0)$
$3e^{-2t}$
:::step Zero-state part $\int_0^t e^{-2(t - \tau)}\cdot4\,d\tau$; put $\sigma = t - \tau$
$4\int_0^t e^{-2\sigma}d\sigma = 4\cdot\dfrac{1 - e^{-2t}}{2}$
:::step Simplify
$2(1 - e^{-2t})$
:::step Add
$3e^{-2t} + 2 - 2e^{-2t} = 2 + e^{-2t}$
:::answer
$\ans{x(t) = 2 + e^{-2t}}$. Sense check: at $t = 0$, $x = 3$ ✓; finally $\dot x = 0$ needs $-2x + 4 = 0$, so $x = 2$ ✓.
:::more **The old tenant moves out while the new one moves in.**

**Wrong turns**
- 4 as the final value: 4/2 ✓.
- Zero-state: 4(1 − e^(−2t)).
- Start value added at the end once more.

**Quick:** end + (start − end)e^(−2t) = 2 + (3 − 2)e^(−2t) ✓.

**Names:** zero-input 3e^(−2t), zero-state 2 − 2e^(−2t); **or** transient e^(−2t), steady 2 ✓: two different cuts of the same answer: MCQ trap.

**Linearity:** double u: zero-state part doubles, not the whole ✓: 4 + (3 − 4)e^(−2t) = 4 − e^(−2t).

**For which x(0) is there no movement?** 2.

**Impulse 4δ:** jump by 4: 7e^(−2t).

**Ramp input:** 2t − 1 plus a dying part: lag ½.

**Transfer function:** 4/(s + 2).
:::remember **x = e^(at)x₀ + (b/−a)(1 − e^(at)).**
```

```example Two states with a step input
:::given
$\dot x = \begin{bmatrix}0 & 1\\ 0 & -3\end{bmatrix}x + \begin{bmatrix}1\\0\end{bmatrix}u$, $x(0) = \begin{bmatrix}-1\\ 3\end{bmatrix}$, $u$ = unit step.
:::find
$\Phi(t)$ and $x(t)$.
:::idea The same with matrices: Φ times start plus the input's part.
:::step $(sI - A)^{-1}$ (triangular, determinant $s(s + 3)$)
$\begin{bmatrix}\frac1s & \frac{1}{s(s + 3)}\\ 0 & \frac{1}{s + 3}\end{bmatrix}$
:::step $\dfrac{1}{s(s + 3)} = \dfrac13\left(\dfrac1s - \dfrac{1}{s + 3}\right)$
$\leftrightarrow \tfrac13(1 - e^{-3t})$
:::step So
$\Phi(t) = \begin{bmatrix}1 & \tfrac13(1 - e^{-3t})\\ 0 & e^{-3t}\end{bmatrix}$
:::step Zero-input, first entry: $1\times(-1) + \tfrac13(1 - e^{-3t})\times3$
$-1 + 1 - e^{-3t} = -e^{-3t}$
:::step Zero-input, second entry: $e^{-3t}\times3$
$3e^{-3t}$
:::step Zero-state: $(sI - A)^{-1}B\cdot\frac1s$ = first column divided by $s$
$\begin{bmatrix}1/s^2\\ 0\end{bmatrix} \leftrightarrow \begin{bmatrix}t\\ 0\end{bmatrix}$
:::step Add
$x_1 = t - e^{-3t}$, $x_2 = 3e^{-3t}$
:::answer
$\ans{x(t) = \begin{bmatrix}t - e^{-3t}\\ 3e^{-3t}\end{bmatrix}}$. Check the first row of the equation: $\dot x_1 = 1 + 3e^{-3t}$ and $x_2 + u = 3e^{-3t} + 1$ ✓.
:::more **A tank with an inflow and a neighbour who pours his rest in.**

**Wrong turns**
- Input counted for x₂ as well: B = [1; 0] ✓.
- Φ₂₁ ≠ 0.
- −1 + 3t.

**Finish:** zero-input: −1 + ⅓ · 3(1 − e^(−3t)) = −e^(−3t); 3e^(−3t); input: [t; 0]: x = [t − e^(−3t); 3e^(−3t)] ✓.

**Check:** ẋ₁ = 1 + 3e^(−3t) = x₂ + u ✓; x(0) = [−1; 3] ✓.

**Eigenvalue 0** → the step is integrated: t: grows without end: not BIBO stable ✓.

**Quicker without Φ:** from below: x₂ first, then x₁ by integrating ✓: for triangular systems always.

**Controllable?** AB = [0; 0]: no: x₂ goes its own way ✓.

**x₁ = 0 when?** t = e^(−3t): t = 0.35.

**Good practice:** do it both ways once.
:::remember **Check with ẋ at the end.**
```

## Eigenvectors: the natural directions of motion

Suppose the starting state lies exactly along an eigenvector $v$ of $A$, so $x(0) = v$. We showed above that $e^{At}v = e^{\lambda t}v$. So

$$x(t) = e^{\lambda t}v$$

The state **stays on the line of $v$**; it only shrinks (or grows) along it, at the rate set by $\lambda$. Each eigenvector is a "lane" with its own speed limit. These lanes are the **modes** of the system.

Any other starting state can be split into pieces along the eigenvectors: $x(0) = c_1v_1 + c_2v_2$. The system is linear, so each piece moves in its own lane and we add the results:

```formula
$$x(0) = c_1v_1 + c_2v_2 \ \Rightarrow\ x(t) = c_1e^{\lambda_1t}v_1 + c_2e^{\lambda_2t}v_2$$
Starting on an eigenvector $v_i$: $x(t) = e^{\lambda_it}v_i$, a straight line into (or out of) the origin.
```

```example Free response, split into modes
:::given
$\dot x = \begin{bmatrix}-3 & 1\\ 0 & -2\end{bmatrix}x$, $x(0) = [10\ \ -10]^T$.
:::find
$x(t)$ and $x(\infty)$.
:::idea Each eigenvector goes its own way at its own speed.
:::step Triangular: eigenvalues are the diagonal
$\lambda_1 = -3$, $\lambda_2 = -2$
:::step Eigenvector for −3: $(A + 3I)v = \begin{bmatrix}0 & 1\\ 0 & 1\end{bmatrix}v = 0$ needs $v_2 = 0$
$v_1 = [1\ \ 0]^T$
:::step Eigenvector for −2: $(A + 2I)v = \begin{bmatrix}-1 & 1\\ 0 & 0\end{bmatrix}v = 0$ needs $v_1 = v_2$
$v_2 = [1\ \ 1]^T$
:::step Split $[10, -10] = c_1[1, 0] + c_2[1, 1]$: second entries
$c_2 = -10$
:::step First entries: $c_1 + c_2 = 10$
$c_1 = 20$
:::step Each piece moves in its own lane
$x(t) = 20e^{-3t}\begin{bmatrix}1\\0\end{bmatrix} - 10e^{-2t}\begin{bmatrix}1\\1\end{bmatrix}$
:::step Both exponents negative → every term decays
$x(\infty) = [0\ \ 0]^T$
:::answer
$\ans{x_1 = 20e^{-3t} - 10e^{-2t},\ x_2 = -10e^{-2t};\ x(\infty) = [0\ \ 0]^T}$. The starting value does not matter for $x(\infty)$ in a stable free system.
:::more **A crowd leaving by two doors:** each door has its own speed.

**Wrong turns**
- [10e^(−3t); −10e^(−2t)]: coupling forgotten ✓.
- x(∞) = 10.
- c₁ = 10.

**Finish:** x₁ = 20e^(−3t) − 10e^(−2t), x₂ = −10e^(−2t); both → 0 ✓. Check at 0: 10, −10 ✓.

**Funny:** x₁ turns negative at e^t = 2: t = 0.69 ✓: crosses zero and returns: although no swinging poles.

**In the long run** only the slow mode: along [1; 1] ✓: all paths enter the origin in this direction.

**Start values on an eigenvector** move on a straight line: [1; 1] → e^(−2t)[1; 1] ✓: question type.

**ẋ₁(0)** = −30 − 10 = −40 ✓ from the equation at once.

**Integral of x₁:** 20/3 − 5 = 1.67.
:::remember **Split the start into eigenvectors.**
```

![Phase plane of the example: paths come in, the fast mode dies first, and the state arrives along the slow eigenvector](fig:ct7-phase-plane)

The **phase plane** plots $x_2$ against $x_1$, so time is hidden and we see the path of the state. Along the red lane (eigenvalue −3) the state moves fast; along the green lane (−2) more slowly. Starting at $[10, -10]$, the fast part $20e^{-3t}$ dies first, so the path bends round and comes home along the slow green lane. The slowest mode always has the last word.

```example Reading the output directly
:::given
$\dot x = \begin{bmatrix}1 & 0\\ 0 & 2\end{bmatrix}x$, $y = x_1 + x_2$, $x(0) = [1\ \ 1]^T$.
:::find
$y$ at $t = \ln 2$.
:::idea Diagonal: each state lives alone.
:::step Diagonal: each state on its own
$x_1 = e^{t}$, $x_2 = e^{2t}$
:::step At $t = \ln2$: $e^{\ln2}$
$2$
:::step $e^{2\ln2} = (e^{\ln2})^2$
$4$
:::step $y = 2 + 4$
$6$
:::answer
$\ans{y = 6}$. The usual slips: $2 + 1 = 3$ (forgetting the 2 in $e^{2t}$) or $2\times2 = 4$.
:::more **Two savings accounts** with different interest, both started with 1.

**Wrong turns**
- 3 and 4.
- e^(3 ln 2) = 8: exponents added.
- ln 2 = 0.693 rounded: 2.0 and 4.0 all the same.

**Rule:** e^(k ln 2) = 2^k ✓: examiner's gift.

**Unstable:** both +.

**y from a differential equation:** ÿ − 3ẏ + 2y = 0: y(0) = 2, ẏ(0) = 3 ✓ same answer.

**Observable?** C = [1 1], different eigenvalues, no zero: yes ✓.

**Start [1; −1]:** y = e^t − e^(2t): −2.

**With t = ln 3:** 3 + 9 = 12.

**Growth over time:** the faster one takes over: after 5 s: 148 against 22,026 ✓: only the largest eigenvalue counts in the end.
:::remember **e^(ln 2) = 2, e^(2 ln 2) = 4.**
```

```example State after one second, from a given Φ
:::given
$\Phi(t) = \begin{bmatrix}e^{-2t} & 0\\ 0 & e^{-t}\end{bmatrix}$, $x(0) = [2\ \ 3]^T$, no input.
:::find
$x(1)$.
:::idea Put in the time, times the starting value.
:::step $x_1(1) = 2e^{-2}$
$2\times0.135 = 0.271$
:::step $x_2(1) = 3e^{-1}$
$3\times0.368 = 1.104$
:::answer
$\ans{x(1) = [0.271\ \ 1.10]^T}$. Trap: forgetting to multiply by the starting values gives $[0.135\ \ 0.368]$.
:::more **Price list × quantity:** Φ is the list, x(0) the basket.

**Wrong turns**
- [0.135; 0.368].
- 2 and 3 exchanged.
- e^(−2 · 2).

**Which A?** diag(−2, −1) ✓.

**From t = 1 to t = 2:** multiply once more with the same Φ(1): [0.037; 0.406] ✓.

**If x(1) is given and x(0) wanted:** Φ(−1): [e²x₁; e x₂] ✓.

**If the start is given at t = 3 and wanted at 4:** only the difference 1 counts: time-invariant ✓.

**Sum of energies** or norms are not kept.

**With full Φ (example 4) and x(0) = [1; 0]:** first column alone ✓: columns of Φ = answers to unit starts: also the way to **measure** Φ in a lab: start each state alone.

**Time:** 20 seconds.
:::remember **x(t) = Φ(t)x(0).**
```

## Stability from the eigenvalues

Every entry of $\Phi(t)$ is a mix of $e^{\lambda_it}$ terms (and $t\,e^{\lambda_it}$ for repeated eigenvalues), and the free response is $\Phi(t)x(0)$. So the fate of the state is the fate of these exponentials. For a complex eigenvalue $\lambda = \sigma + j\omega$, $e^{\lambda t} = e^{\sigma t}(\cos\omega t + j\sin\omega t)$: an oscillation whose size goes as $e^{\sigma t}$. **Only the real part decides growth or decay.**

![Phase portraits: real negative eigenvalues, complex with negative real part, purely imaginary, and one positive](fig:ct7-portraits)

```remember
- The system is (asymptotically) **stable** if **all eigenvalues of A have negative real parts**: every path returns to zero.
- **Unstable** if any eigenvalue has a positive real part, or a **repeated** eigenvalue sits on the $j\omega$ axis in a way that brings a $t$ term (e.g. $A = \begin{bmatrix}0 & 1\\ 0 & 0\end{bmatrix}$, $\Phi$ contains $t$).
- **Marginally stable** if the eigenvalues on the $j\omega$ axis are simple and the rest are in the left half: the state neither dies nor grows (constant, or steady oscillation).
- Response to $x(0)$ along an eigenvector $v_i$ stays along that eigenvector: $x(t) = e^{\lambda_it}v_i$.
- A general initial state is split into eigenvector parts: $x(0) = c_1v_1 + c_2v_2$ → $x(t) = c_1e^{\lambda_1t}v_1 + c_2e^{\lambda_2t}v_2$.
```

This is **internal** stability: it watches every state, hidden or not. In topic 1 we saw that a cancelled mode is invisible in $G(s)$. So a system can have a stable-looking transfer function and still be internally unstable; the eigenvalues of $A$ never lie.

```example A quick verdict
:::given
$A = \begin{bmatrix}0 & 2\\ 2 & 0\end{bmatrix}$.
:::find
Eigenvalues and stability.
:::idea One positive eigenvalue is enough.
:::step $|sI - A| = \begin{vmatrix}s & -2\\ -2 & s\end{vmatrix}$
$s^2 - 4$
:::step Roots
$s = +2,\ -2$
:::answer
$\ans{\pm2}$: one eigenvalue is positive, so the system is **unstable** (a saddle, last panel of the picture). Trap: $\pm j2$ would come from $\begin{bmatrix}0 & 2\\ -2 & 0\end{bmatrix}$, which gives $s^2 + 4$.
:::more **Two people who praise each other:** each grows by the other's growth.

**Wrong turns**
- "Zeros on the diagonal: no own motion: stable."
- ±j2.
- ±4.

**Trace 0, determinant −4** ✓: negative determinant = saddle, at once.

**Two directions:** [1; 1] grows with e^(2t); [1; −1] dies with e^(−2t) ✓: only exactly on the second line does it return to 0: like a pencil on its tip.

**With one sign changed:** [0 2; −2 0]: circles: marginal ✓.

**Symmetrical matrix:** always real eigenvalues ✓.

**Saved by feedback:** u = −Kx with B = [0; 1]: s² + k₂s + 2(k₁ − 2) : k₁ > 2, k₂ > 0 ✓.

**One look is enough:** time 10 seconds.
:::remember **Zeros on the diagonal do not mean stable.**
```

## How the exam asks it

```remember
- $\Phi(t) = e^{At} = I + At + A^2t^2/2! + \ldots = \mathcal L^{-1}[(sI - A)^{-1}]$; $x(t) = \Phi(t)x(0)$ with no input.
- $\Phi(0) = I$; $\Phi^{-1}(t) = \Phi(-t)$; $\Phi(t_1 + t_2) = \Phi(t_1)\Phi(t_2)$; $A = \dot\Phi(0)$; $\det\Phi = e^{(\text{trace}A)t}$.
- Diagonal A: $\Phi = \text{diag}(e^{\lambda_it})$.
- Full solution = zero-input $\Phi(t)x(0)$ + zero-state $\int_0^t\Phi(t - \tau)Bu(\tau)d\tau$.
- Stable when every eigenvalue of A has a negative real part.
```

```watchout
- $\Phi(t)$ is **not** $e^{a_{ij}t}$ entry by entry, unless $A$ is diagonal. Use the series or the Laplace route.
- Check any answer for $\Phi$ at $t = 0$: it must give $I$. This kills most wrong options in one line.
- $e^{(A + B)t} \ne e^{At}e^{Bt}$ in general (only when $AB = BA$).
- In $x(t) = \Phi(t)x(0)$, multiply by the starting values; do not drop them.
```

**Typical GATE-style question:** For $A = \begin{bmatrix}-1 & 0\\ 0 & -2\end{bmatrix}$, $\Phi(t)$ is (A) $\text{diag}(e^{t}, e^{2t})$ (B) $\text{diag}(e^{-t}, e^{-2t})$ (C) $\text{diag}(-e^{-t}, -2e^{-2t})$ (D) $I$. Answer: (B).
