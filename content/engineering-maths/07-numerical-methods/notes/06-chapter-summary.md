## The whole chapter on one page

### Formulas

```formula
- **Root in $[a, b]$:** continuous $f$ and $f(a)f(b) < 0$. No root in $[a, b]$ means $f(a)f(b) > 0$.
- **Bisection:** error after $n$ steps $\le \dfrac{b - a}{2^n}$; steps needed: smallest $n$ with $2^n \ge \dfrac{b - a}{\varepsilon}$.
- **False position:** $c = \dfrac{a f(b) - b f(a)}{f(b) - f(a)}$.
- **Newton-Raphson:** $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$. Square root of $N$: $x_{n+1} = \tfrac12\left(x_n + \tfrac{N}{x_n}\right)$.
- **Trapezoidal:** $\dfrac h2\big[y_0 + 2(\text{inner}) + y_n\big]$. **Simpson 1/3:** $\dfrac h3\big[y_0 + 4(\text{odd}) + 2(\text{inner even}) + y_n\big]$, $n$ even.
- **Euler:** $y_{n+1} = y_n + h f(x_n, y_n)$. Stable for $y' = -y/\tau$ when $h < 2\tau$. Backward Euler is always stable.
- **Heun:** average the slopes at the start and at the Euler guess. **RK4:** $y_{n+1} = y_n + \tfrac16(k_1 + 2k_2 + 2k_3 + k_4)$.
- **Least squares** $y = a + bx$: $b = \dfrac{n\sum xy - \sum x\sum y}{n\sum x^2 - (\sum x)^2}$, $a = \bar y - b\bar x$; if $\sum x = 0$, $b = \dfrac{\sum xy}{\sum x^2}$.
```

### Facts that GATE asks again and again

```remember
- One Newton-Raphson step, or the error after two steps: 2008, 2013, 2014. The equation $e^x - 1 = 0$ came twice (2008 and 2014); its root is 0.
- Write the Newton-Raphson formula for a square root (2009, $x^2 - 117 = 0$).
- Bisection: how many steps for a given accuracy (2017); the sign test at the ends of the interval (2015).
- One trapezoidal step of $\dfrac{dx}{dt} = g(t)$ (2008).
- Largest stable step of Euler's method for a first-order decay: $2\tau$ (2007).
- Slope of the least-squares line through three points (2023).
- Power-system papers also use Newton-Raphson, for a load angle (2018) and for load flow.
```

### Traps

```watchout
- Round the number of bisection steps **up**.
- In Newton-Raphson with angles, the derivative is per radian.
- Simpson's rule needs an even number of strips; 4 goes on the odd points.
- Euler's stability limit is $2\tau$, not $\tau$.
- $\left(\sum x\right)^2 \ne \sum x^2$.
```

### How marks are spread

Numerical methods is the smallest chapter of GATE EE maths. From 2007 to 2026 it carried 0 to 4 marks a paper: 4 marks in 2008, 2 marks in 2007, 2009, 2013, the third 2014 session and the first 2017 paper, and 1 mark in the first 2015 session and in 2023. The other papers had no question from it. Newton-Raphson alone makes up almost half of all the questions, so learn its formula and practise one or two steps with a calculator.
