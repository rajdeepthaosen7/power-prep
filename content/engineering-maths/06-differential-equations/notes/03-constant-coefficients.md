Most GATE differential equations look like $y'' + by' + cy = 0$ with two starting values. They are solved by turning the equation into an ordinary quadratic, the **auxiliary equation**. Its roots tell you the shape of the answer at once.

## The auxiliary equation

```definition
- **Homogeneous linear equation with constant coefficients:** $a\,y'' + b\,y' + c\,y = 0$, with $a, b, c$ numbers.
- **Auxiliary (characteristic) equation:** put $y = e^{mx}$ to get $a m^2 + b m + c = 0$.
- The general solution has two arbitrary constants $C_1, C_2$; two conditions fix them.
```

| Roots of $am^2 + bm + c = 0$ | General solution |
|---|---|
| real and different, $m_1 \ne m_2$ | $y = C_1e^{m_1x} + C_2e^{m_2x}$ |
| real and equal, $m_1 = m_2 = m$ | $y = (C_1 + C_2x)\,e^{mx}$ |
| complex, $\alpha \pm i\beta$ | $y = e^{\alpha x}\big(C_1\cos\beta x + C_2\sin\beta x\big)$ |

```formula
- Higher order works the same way: each root gives one term; a root repeated $k$ times gives $(C_1 + C_2x + \dots + C_kx^{k - 1})e^{mx}$.
- $y'' + \omega^2 y = 0$ gives $y = C_1\cos\omega x + C_2\sin\omega x$.
```

```example Worked example 1: two real roots
Solve $y'' - 5y' + 6y = 0$ with $y(0) = 0$ and $y'(0) = 1$.
:::given $m^2 - 5m + 6 = 0$, so $m = 2, 3$
:::find $C_1, C_2$ in $y = C_1e^{2x} + C_2e^{3x}$
:::step $y(0)$: $C_1 + C_2 = 0$. $y'(0)$: $2C_1 + 3C_2 = 1$.
So $C_2 = 1$, $C_1 = -1$.
:::answer $\ans{y = e^{3x} - e^{2x}}$
```

```example Worked example 2: two negative roots
Solve $y'' + 4y' + 3y = 0$ with $y(0) = 1$ and $y'(0) = 0$.
:::given $m^2 + 4m + 3 = 0$, so $m = -1, -3$
:::find $C_1, C_2$ in $y = C_1e^{-x} + C_2e^{-3x}$
:::step $C_1 + C_2 = 1$ and $-C_1 - 3C_2 = 0$.
So $C_1 = \tfrac32$, $C_2 = -\tfrac12$.
:::answer $\ans{y = \tfrac32 e^{-x} - \tfrac12 e^{-3x}}$
```

```example Worked example 3: a repeated root
Solve $y'' + 4y' + 4y = 0$ with $y(0) = 1$ and $y'(0) = 0$.
:::given $(m + 2)^2 = 0$, so $m = -2, -2$
:::find $C_1, C_2$ in $y = (C_1 + C_2x)e^{-2x}$
:::step $y(0) = C_1 = 1$.
$y' = C_2e^{-2x} - 2(C_1 + C_2x)e^{-2x}$, so $y'(0) = C_2 - 2 = 0$ and $C_2 = 2$.
:::answer $\ans{y = (1 + 2x)e^{-2x}}$
```

```example Worked example 4: conditions at two points
$y'' - 2y' + y = 0$, $y(0) = 1$ and $y(1) = 2e$. Find $y(2)$.
:::given $(m - 1)^2 = 0$, so $y = (C_1 + C_2x)e^{x}$
:::find $C_1$ and $C_2$, then $y(2)$
:::step $y(0) = C_1 = 1$. $y(1) = (1 + C_2)e = 2e$, so $C_2 = 1$.
$y = (1 + x)e^{x}$.
:::answer $\ans{y(2) = 3e^2}$
```

```example Worked example 5: pure imaginary roots
Solve $y'' + 4y = 0$ with $y(0) = 2$ and $y'(0) = 6$.
:::given $m^2 + 4 = 0$, so $m = \pm 2i$ and $y = C_1\cos 2x + C_2\sin 2x$
:::find $C_1, C_2$
:::step $y(0) = C_1 = 2$. $y'(0) = 2C_2 = 6$, so $C_2 = 3$.
:::answer $\ans{y = 2\cos 2x + 3\sin 2x}$
```

```example Worked example 6: complex roots with damping
Solve $y'' + 2y' + 5y = 0$ with $y(0) = 1$ and $y'(0) = 1$.
:::given $m = \dfrac{-2 \pm \sqrt{4 - 20}}{2} = -1 \pm 2i$, so $y = e^{-x}(C_1\cos 2x + C_2\sin 2x)$
:::find $C_1, C_2$
:::step $y(0) = C_1 = 1$.
$y'(0) = -C_1 + 2C_2 = 1$, so $C_2 = 1$.
:::answer $\ans{y = e^{-x}(\cos 2x + \sin 2x)}$
```

```example Worked example 7: third order
Find the general solution of $y''' - y' = 0$.
:::given $m^3 - m = m(m - 1)(m + 1) = 0$
:::find one term for each root
:::answer $\ans{y = C_1 + C_2e^{x} + C_3e^{-x}}$. The root $m = 0$ gives the constant $C_1$.
```

```remember
- **Option check, no solving:** put $x = 0$ into each option and compare with $y(0)$; then compare $y'(0)$. This often leaves one option.
- For $y'(0)$ of $(C_1 + C_2x)e^{mx}$: $y'(0) = C_2 + mC_1$.
- For $y'(0)$ of $e^{\alpha x}(C_1\cos\beta x + C_2\sin\beta x)$: $y'(0) = \alpha C_1 + \beta C_2$.
```

```watchout
- A repeated root needs the extra $x$: $(C_1 + C_2x)e^{mx}$, not $C_1e^{mx} + C_2e^{mx}$.
- With complex roots the exponent is the **real part** $\alpha$ and the angle uses $\beta$, the imaginary part, without the $i$.
- Read the signs: $y'' - 4y' + 4y$ has the root $+2$; $y'' + 4y' + 4y$ has $-2$.
```

## Exercise 6C

1. Solve $y'' - 3y' + 2y = 0$ with $y(0) = 0$, $y'(0) = 1$.
2. Solve $y'' + 5y' + 6y = 0$ with $y(0) = 1$, $y'(0) = 0$.
3. Solve $y'' - 6y' + 9y = 0$ with $y(0) = 0$, $y'(0) = 1$.
4. Solve $y'' + 2y' + y = 0$ with $y(0) = 2$, $y'(0) = 0$.
5. Solve $y'' + 9y = 0$ with $y(0) = 0$, $y'(0) = 3$.
6. Solve $y'' + 2y' + 2y = 0$ with $y(0) = 1$, $y'(0) = 0$.
7. Write the general solution of $y'' + y' + y = 0$.
8. Write the general solution of $y''' - 3y'' + 3y' - y = 0$.
9. $y'' + 2y' + y = 0$, $y(0) = 1$, $y(1) = 2e^{-1}$. Find $y(2)$.
10. $y'' - 4y = 0$, $y(0) = 1$, $y'(0) = 2$. Find $y(1)$.

**Answers:** 1. $e^{2x} - e^{x}$ 2. $3e^{-2x} - 2e^{-3x}$ 3. $xe^{3x}$ 4. $2(1 + x)e^{-x}$ 5. $\sin 3x$ 6. $e^{-x}(\cos x + \sin x)$ 7. $e^{-x/2}\big(C_1\cos\tfrac{\sqrt3}{2}x + C_2\sin\tfrac{\sqrt3}{2}x\big)$ 8. $(C_1 + C_2x + C_3x^2)e^{x}$ 9. $3e^{-2}$ 10. $e^2$
