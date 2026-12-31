## The whole chapter on one page

### The chain of ideas

1. A rule for the change, and a start: the whole story follows.
2. First order: multiply so that the left side becomes one derivative. Answer: start, final, exponential.
3. Second order: the exponential keeps its shape, so a quadratic is left. Three kinds of roots: creep, swing, just right.
4. A right side forces its own shape (PI). The own movement (CF) is added.
5. $x^2y'' + axy' + by$: the same with $z = \ln x$.
6. Two variables: curvature drives heat and waves.

![The chapter as one map](fig:de-map)

### Formulas

```formula
- **Order** = highest derivative; **linear** = $y$ and its derivatives only to power 1, never multiplied together or inside another function. Coefficients may depend on $x$ or $t$.
- **Separable:** $\int \dfrac{dy}{g(y)} = \int f(x)\,dx + C$. **Direct:** $y(x) = y(x_0) + \int_{x_0}^{x} f$.
- **Linear first order** $y' + Py = Q$: IF $= e^{\int P\,dx}$, $\;y\cdot\text{IF} = \int Q\cdot\text{IF}\,dx + C$. $\;y' = ky \Rightarrow y = y(t_0)e^{k(t - t_0)}$.
- **Unique solution** of $y' + Py = Q$, $y(x_0) = y_0$: on the largest open interval round $x_0$ where $P$ and $Q$ are continuous.
- **Constant coefficients** $ay'' + by' + cy = 0$: roots of $am^2 + bm + c = 0$ give $C_1e^{m_1x} + C_2e^{m_2x}$, or $(C_1 + C_2x)e^{mx}$, or $e^{\alpha x}(C_1\cos\beta x + C_2\sin\beta x)$.
- **Right side not zero:** $y = $ CF $+$ PI; PI of $e^{ax}$ is $\dfrac{e^{ax}}{f(a)}$ (times $x$ if $f(a) = 0$); PI of a constant $k$ is $k/c$.
- **Impulse** $\delta(t)$ in $y'' + by' + cy$: $y$ is continuous, $y'$ jumps by 1.
- **Cauchy-Euler** $x^2y'' + axy' + by = 0$: $m(m - 1) + am + b = 0$; answers $x^{m}$, $x^m\ln x$, $x^\alpha\cos(\beta\ln x)$.
- **PDEs:** heat $u_t = c^2\nabla^2u$ (parabolic), wave $u_{tt} = c^2\nabla^2u$ (hyperbolic), Laplace $\nabla^2u = 0$ (elliptic), Poisson $\nabla^2u = f$.
```

### Facts that GATE asks again and again

```remember
- Second-order, constant coefficients, two starting values, pick the solution: asked in 2010, 2014, 2015, 2016 (three times) and 2026. Check $y(0)$ and $y'(0)$ against each option.
- The repeated root $(C_1 + C_2t)e^{mt}$ appears most of all (2016, three questions).
- First-order linear equation with a starting value, then a number: 2012, 2015, 2020.
- Linear or nonlinear, time-varying or not: 2024 and 2026.
- Name the PDE: the wave equation (2019).
- Interval where a unique solution is sure to exist (2017).
- An impulse makes $y'$ jump by 1 (2012).
- Cauchy-Euler, "which function is a solution": $x^2y'' + xy' - y = 0$ gives $x$ and $1/x$ (2014).
- A chain of two equations solved one after the other (2025); an integral found by a numerical rule (2023).
```

### Traps

```watchout
- Repeated root: keep the $x$ in $(C_1 + C_2x)e^{mx}$.
- Fix $C_1, C_2$ only after adding the particular integral.
- Make the coefficient of $y'$ equal to 1 before reading $P$.
- $t\,y'$ is linear (time-varying); $y\,y'$ is nonlinear.
- The indicial equation has $m(m - 1)$, not $m^2$.
- Heat has one time derivative, wave two.
```

### How marks are spread

Differential equations carried 1 to 3 marks a paper in most GATE EE papers from 2010 to 2026: 3 marks in 2012, in the second 2016 session and in 2026, 2 marks in each 2015 session, and 1 or 2 marks in the other years. No question was tagged to this chapter in 2007 to 2009, 2013, the second 2017 paper, 2018, 2021 or 2022 (equations solved with the Laplace transform are counted in Signals and Control). Second-order equations with constant coefficients make up more than a third of all the questions.
