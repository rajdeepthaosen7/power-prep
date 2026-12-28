Measured points never lie exactly on a line. The **least-squares line** is the line that keeps the total of the squared vertical gaps as small as possible. You need two sums, two equations, and one shortcut for points that are spread evenly around zero.

## The normal equations

```definition
- Data: $n$ points $(x_1, y_1), \dots, (x_n, y_n)$. Line to fit: $y = a + bx$.
- **Residual** of a point: $e_i = y_i - (a + bx_i)$, the vertical gap.
- **Least squares:** choose $a$ and $b$ so that $S = \sum e_i^2$ is as small as possible.
```

```formula
- Setting $\dfrac{\partial S}{\partial a} = 0$ and $\dfrac{\partial S}{\partial b} = 0$ gives the **normal equations**:
- $\sum y = na + b\sum x$ and $\sum xy = a\sum x + b\sum x^2$.
- **Slope:** $b = \dfrac{n\sum xy - \sum x\sum y}{n\sum x^2 - \left(\sum x\right)^2}$. **Intercept:** $a = \bar y - b\,\bar x$.
- The best line always passes through the mean point $(\bar x, \bar y)$.
- **Shortcut** when $\sum x = 0$ (points symmetric about $x = 0$): $b = \dfrac{\sum xy}{\sum x^2}$ and $a = \bar y$.
- **Line through the origin** $y = bx$: $b = \dfrac{\sum xy}{\sum x^2}$.
- **Curves:** for $y = ae^{bx}$, fit a line to $(x, \ln y)$; for $y = ax^{b}$, fit a line to $(\ln x, \ln y)$.
```

```example Worked example 1: four points
Fit $y = a + bx$ to $(1, 2), (2, 3), (3, 5), (4, 6)$.
:::given $n = 4$, $\sum x = 10$, $\sum y = 16$, $\sum xy = 2 + 6 + 15 + 24 = 47$, $\sum x^2 = 30$
:::find $a$ and $b$
:::idea The line that lies as near as possible to all points.
:::step $b = \dfrac{4(47) - 10(16)}{4(30) - 10^2} = \dfrac{188 - 160}{120 - 100} = 1.4$.
$a = \bar y - b\bar x = 4 - 1.4(2.5) = 0.5$.
:::answer $\ans{y = 0.5 + 1.4x}$
:::remember **b = (nΣxy − ΣxΣy)/(nΣx² − (Σx)²), a = ȳ − b x̄.**
```

```example Worked example 2: the symmetric shortcut
Fit a line to $(-2, 1), (-1, 2), (0, 4), (1, 5), (2, 8)$.
:::given $\sum x = 0$, $\sum y = 20$, $\sum xy = -2 - 2 + 0 + 5 + 16 = 17$, $\sum x^2 = 10$
:::find $a$ and $b$
:::idea If the x are symmetric about 0, much falls away.
:::step $b = \dfrac{17}{10} = 1.7$, $a = \bar y = \dfrac{20}{5} = 4$.
:::answer $\ans{y = 4 + 1.7x}$
:::remember **b = Σxy/Σx², a = ȳ.**
```

```example Worked example 3: a line through the origin
A resistor gives $(I, V) = (1, 2.1), (2, 3.9), (3, 6.2)$. Fit $V = RI$.
:::given $\sum IV = 2.1 + 7.8 + 18.6 = 28.5$, $\sum I^2 = 14$
:::find $R$
:::idea A line through zero needs only one number.
:::step $R = \dfrac{28.5}{14}$.
:::answer $\ans{R \approx 2.04}$
:::remember **R = ΣIV/ΣI².**
```

```example Worked example 4: how good is the fit?
Find the sum of squared residuals for the line $y = 0.5 + 1.4x$ of Worked example 1.
:::given predicted values $1.9, 3.3, 4.7, 6.1$ at $x = 1, 2, 3, 4$
:::find $S$
:::idea How far is each point from the line? Square, so that plus and minus don't cancel.
:::step Residuals: $2 - 1.9 = 0.1$, $3 - 3.3 = -0.3$, $5 - 4.7 = 0.3$, $6 - 6.1 = -0.1$.
$S = 0.01 + 0.09 + 0.09 + 0.01 = 0.2$.
:::answer $\ans{S = 0.2}$. The residuals add up to zero, as they always do for the least-squares line.
:::remember **S = Σ(y − line)²; the residuals themselves add to 0.**
```

```remember
- Two normal equations: $\sum y = na + b\sum x$ and $\sum xy = a\sum x + b\sum x^2$.
- When the $x$ values are $-1, 0, 1$ (or any set symmetric about 0), the slope is just $\sum xy / \sum x^2$.
- The line passes through $(\bar x, \bar y)$, and the residuals add up to zero.
```

```watchout
- $\left(\sum x\right)^2$ and $\sum x^2$ are different: for $x = 1, 2, 3, 4$ they are 100 and 30.
- Least squares minimises **vertical** gaps (in $y$), not the shortest distance to the line.
- The slope through just the first and last points is not the least-squares slope.
```

## Exercise 7E

1. Fit $y = a + bx$ to $(0, 1), (1, 3), (2, 5)$.
2. Fit $y = a + bx$ to $(-1, 1), (0, 2), (1, 6)$.
3. Fit $y = bx$ to $(1, 3), (2, 5)$.
4. Fit $y = a + bx$ to $(1, 1), (2, 2), (3, 2), (4, 3)$.
5. The best line through some data has slope 2, and the means are $\bar x = 3$, $\bar y = 10$. Find the intercept.
6. To fit $y = ae^{bx}$, which two quantities do you plot on a straight line?

**Answers:** 1. $y = 1 + 2x$ (the points lie on it) 2. $b = 2.5$, $a = 3$ 3. $b = \tfrac{13}{5} = 2.6$ 4. $b = \tfrac{4(23) - 10(8)}{4(30) - 100} = 0.6$, $a = 2 - 1.5 = 0.5$ 5. $a = 10 - 2(3) = 4$ 6. $\ln y$ against $x$
