A computer solves $\dfrac{dy}{dx} = f(x, y)$ by taking small steps of size $h$. **Euler's method** walks along the slope at the start of each step. Better methods average a few slopes. GATE asks one thing most of all: how large can the step be before the answer blows up?

## Euler's method and its cousins

```definition
- **Initial value problem:** $y' = f(x, y)$ with $y(x_0) = y_0$.
- **Step size** $h$: $x_{n+1} = x_n + h$.
- **Single-step method:** uses only $y_n$ to get $y_{n+1}$ (Euler, Heun, Runge-Kutta). A **multi-step** method also uses $y_{n-1}, y_{n-2}, \dots$
```

```formula
- **Euler (forward):** $y_{n+1} = y_n + h\,f(x_n, y_n)$. Error per unit length $\propto h$ (first order).
- **Backward Euler:** $y_{n+1} = y_n + h\,f(x_{n+1}, y_{n+1})$. The unknown is on both sides, so solve for it.
- **Heun (improved Euler):** first $y^{*} = y_n + h f(x_n, y_n)$, then $y_{n+1} = y_n + \dfrac{h}{2}\big[f(x_n, y_n) + f(x_{n+1}, y^{*})\big]$. Second order.
- **Runge-Kutta (4th order):** $k_1 = hf(x_n, y_n)$, $k_2 = hf(x_n + \tfrac h2, y_n + \tfrac{k_1}{2})$, $k_3 = hf(x_n + \tfrac h2, y_n + \tfrac{k_2}{2})$, $k_4 = hf(x_n + h, y_n + k_3)$; $y_{n+1} = y_n + \dfrac{k_1 + 2k_2 + 2k_3 + k_4}{6}$.
```

```example Worked example 1: two Euler steps
Solve $y' = x + y$, $y(0) = 1$, with $h = 0.1$. Find $y(0.2)$.
:::given $f(x, y) = x + y$
:::find $y_2$
:::idea Walk a small way in the direction in which you stand.
:::step $y_1 = 1 + 0.1(0 + 1) = 1.1$.
$y_2 = 1.1 + 0.1(0.1 + 1.1) = 1.1 + 0.12 = 1.22$.
:::answer $\ans{y(0.2) \approx 1.22}$. The exact value $2e^{0.2} - 1.2 = 1.2428$ is a little larger.
:::remember **y + h·f.**
```

```example Worked example 2: one Heun step
Same problem, $y' = x + y$, $y(0) = 1$, $h = 0.1$. Find $y(0.1)$ by Heun's method.
:::given $f(0, 1) = 1$
:::find $y_1$
:::idea Look also at the slope at the end and take the mean.
:::step Euler guess: $y^{*} = 1 + 0.1(1) = 1.1$. Slope there: $f(0.1, 1.1) = 1.2$.
$y_1 = 1 + 0.05(1 + 1.2) = 1.11$.
:::answer $\ans{y(0.1) \approx 1.11}$. Exact: $2e^{0.1} - 1.1 = 1.1103$.
:::remember **Heun: guess first, then average.**
```

```example Worked example 3: one Runge-Kutta step
Solve $y' = y$, $y(0) = 1$, with $h = 0.1$ by RK4.
:::given $f(x, y) = y$
:::find $y_1$
:::idea Four looks at the slope, the middle ones count double.
:::step $k_1 = 0.1$, $k_2 = 0.1(1.05) = 0.105$, $k_3 = 0.1(1.0525) = 0.10525$, $k_4 = 0.1(1.10525) = 0.110525$.
$y_1 = 1 + \dfrac{0.1 + 0.21 + 0.2105 + 0.110525}{6} = 1 + 0.1051708$.
:::answer $\ans{1.1051708}$, against $e^{0.1} = 1.1051709$.
:::remember **(k₁ + 2k₂ + 2k₃ + k₄)/6.**
```

## When does Euler's method blow up?

Test every method on the decay equation $y' = -\lambda y$ ($\lambda > 0$). The true answer $y = y_0 e^{-\lambda x}$ dies away, and a good method must do the same.

```formula
- Forward Euler gives $y_{n+1} = (1 - \lambda h)\,y_n$, so $y_n = (1 - \lambda h)^n y_0$.
- **Stable** (does not grow) when $|1 - \lambda h| \le 1$, that is $0 < h \le \dfrac{2}{\lambda}$.
- **No wiggle** (the sign does not flip each step) when $h \le \dfrac{1}{\lambda}$.
- With a time constant $\tau$, $\lambda = \dfrac1\tau$: the step must be less than $2\tau$.
- The constant input in $\dfrac{dx}{dt} = \dfrac{1 - x}{\tau}$ does not change this: the gap $x - 1$ obeys the same decay equation.
- Backward Euler gives $y_{n+1} = \dfrac{y_n}{1 + \lambda h}$: stable for **every** $h > 0$.
```

```example Worked example 4: largest safe step
For $y' = -10y$, $y(0) = 1$, what is the largest step for which forward Euler stays bounded? What happens with $h = 0.3$?
:::given $\lambda = 10$
:::find the limit and the behaviour at $h = 0.3$
:::idea With too large steps you jump over the goal, farther each time.
:::step The limit is $h \le \dfrac{2}{10} = 0.2$.
With $h = 0.3$ the factor is $1 - 3 = -2$: $y = 1, -2, 4, -8, \dots$
:::answer $\ans{h \le 0.2}$; with $h = 0.3$ the numbers flip sign and double each step, while the true answer goes to zero.
:::remember **h ≤ 2/λ.**
```

```example Worked example 5: backward Euler with a big step
Same equation, $y' = -10y$, $y(0) = 1$, but use backward Euler with $h = 0.3$.
:::given $y_1 = y_0 + h(-10y_1)$
:::find $y_1$ and $y_2$
:::idea Backward Euler uses the slope at the end, so it never runs away.
:::step $y_1(1 + 3) = 1$, so $y_1 = 0.25$. Then $y_2 = 0.25/4 = 0.0625$.
:::answer $\ans{0.25, \ 0.0625}$: it dies away, as it should, even with a large step.
:::remember **y₁ = y₀/(1 + hλ).**
```

```example Worked example 6: an RC circuit
A capacitor charges by $\dfrac{dv}{dt} = \dfrac{V - v}{RC}$ with $RC = 2$ ms. Forward Euler is used. Up to what step is it stable?
:::given $\tau = RC = 2$ ms, so $\lambda = \tfrac{1}{\tau}$
:::find the limit on $h$
:::idea Two time constants are the limit.
:::step $h < 2\tau = 4$ ms.
:::answer $\ans{h < 4 \text{ ms}}$ (and below 2 ms there is no wiggle).
:::remember **h < 2τ.**
```

```remember
- Euler: new $=$ old $+$ step $\times$ slope at the **old** point.
- Stability for $y' = -y/\tau$: $h < 2\tau$. Backward Euler is always stable.
- Order: Euler 1, Heun 2, RK4 4. Higher order means a smaller error for the same step.
```

```watchout
- The stability limit is $2\tau$, not $\tau$. At $h = \tau$ the answer jumps straight to the final value in one step, which is still stable.
- In Heun's method, the second slope uses $x_{n+1}$ **and** the Euler guess $y^{*}$.
- Do not mix up $\lambda$ and $\tau$: $\lambda = 1/\tau$, so $h < 2/\lambda = 2\tau$.
```

## Exercise 7D

1. $y' = y$, $y(0) = 1$, $h = 0.1$. Find $y(0.2)$ by Euler (4 decimals).
2. $y' = 2x$, $y(0) = 0$, $h = 0.5$. Find $y(1)$ by Euler. What is the exact value?
3. $y' = -y$, $y(0) = 1$, $h = 0.1$. Find $y(0.1)$ by Heun.
4. $y' = x$, $y(0) = 0$, $h = 1$. Find $y(1)$ by RK4.
5. For $y' = -4y$, find the largest stable step for forward Euler.
6. For $\dfrac{dx}{dt} = -\dfrac{x}{5}$, find the largest stable step.
7. $y' = -2y$, $y(0) = 1$, $h = 1$. Find $y_1$ by forward Euler and by backward Euler.
8. Is Runge-Kutta a single-step or a multi-step method?

**Answers:** 1. $1.21$ 2. $0.5$; exact $1$ 3. $1 + 0.05(-1 - 0.9) = 0.905$ 4. $0.5$ (exact) 5. $0.5$ 6. $10$ 7. $-1$ (Euler) and $\tfrac13$ (backward Euler) 8. single-step
