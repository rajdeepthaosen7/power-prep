A Cauchy-Euler equation has $x^2$ in front of $y''$ and $x$ in front of $y'$. Here $e^{mx}$ does not work, but $y = x^m$ does, and the problem again becomes a quadratic in $m$.

## Try $y = x^m$

```definition
- **Cauchy-Euler (equidimensional) equation:** $x^2y'' + a\,x\,y' + b\,y = 0$, with $a, b$ numbers, for $x > 0$.
- The power of $x$ in each coefficient matches the order of the derivative it multiplies.
```

```formula
- Put $y = x^m$: $\;y' = mx^{m - 1}$, $\;y'' = m(m - 1)x^{m - 2}$. Every term then carries $x^m$.
- **Indicial equation:** $m(m - 1) + a\,m + b = 0$, that is $m^2 + (a - 1)m + b = 0$.
```

### Why $x^m$, and where the $\ln x$ comes from

The same question as before: which function keeps its shape? Here each derivative is multiplied by its own power of $x$. If $y = x^m$, then $xy' = mx^m$ and $x^2y'' = m(m - 1)x^m$. The power that is lost by differentiating is given back by the factor. So $x^m$ keeps its shape.

This is the constant-coefficient equation in disguise. Put $x = e^z$, that is $z = \ln x$. Then $x^m = e^{mz}$. So you can take over every answer from lesson 3: write $e^{mz} = x^m$ and $z = \ln x$.

- Double root: $(C_1 + C_2z)e^{mz}$ becomes $(C_1 + C_2\ln x)\,x^m$.
- Complex roots: $\cos\beta z$ becomes $\cos(\beta\ln x)$.

| Roots of the indicial equation | General solution |
|---|---|
| real and different, $m_1 \ne m_2$ | $y = C_1x^{m_1} + C_2x^{m_2}$ |
| real and equal, $m$ | $y = x^{m}(C_1 + C_2\ln x)$ |
| complex, $\alpha \pm i\beta$ | $y = x^{\alpha}\big(C_1\cos(\beta\ln x) + C_2\sin(\beta\ln x)\big)$ |

```formula
- **Another way:** put $x = e^z$. Then $xy' = \dfrac{dy}{dz}$ and $x^2y'' = \dfrac{d^2y}{dz^2} - \dfrac{dy}{dz}$, and the equation has constant coefficients in $z$. Use this for a right side that is not zero.
- **To test an option:** put the option into the left side and see if it gives 0.
```

```example Worked example 1: two real powers
Solve $x^2y'' + xy' - y = 0$.
:::given $a = 1$, $b = -1$
:::find the indicial roots
:::idea The power of x and the order of the derivative fit together, so try x^m.
:::step $m(m - 1) + m - 1 = m^2 - 1 = 0$, so $m = \pm 1$.
:::answer $\ans{y = C_1x + \dfrac{C_2}{x}}$
:::more **Each derivative takes one x away, and each factor x brings it back:** powers survive.

**Wrong turns**
- m² + m − 1: x y′ counted twice.
- e^(mx).
- C₂x^(−1) dropped because "infinite at 0".

**Indicial equation:** m² + (a − 1)m + b = 0 ✓: with a = 1: m² − 1.

**Check:** 1/x: x² · 2/x³ + x(−1/x²) − 1/x = (2 − 1 − 1)/x = 0 ✓.

**Substitution x = e^t:** ÿ + (a − 1)ẏ + by = 0 ✓: constant coefficients: the whole old lesson comes back: roots → e^(mt) = x^m.

**Finite at 0?** C₂ = 0; finite at ∞? C₁ = 0: boundary conditions in fields ✓: E inside and outside of a cylinder (potential A r + B/r): exactly this equation.

**y(1) = 2, y′(1) = 0:** C₁ = C₂ = 1: x + 1/x ✓.
:::remember **m(m − 1) + am + b = 0.**
```

```example Worked example 2: another pair
Solve $x^2y'' - 2xy' + 2y = 0$.
:::given $a = -2$, $b = 2$
:::find the indicial roots
:::idea The same with other numbers.
:::step $m(m - 1) - 2m + 2 = m^2 - 3m + 2 = 0$, so $m = 1, 2$.
:::answer $\ans{y = C_1x + C_2x^2}$
:::more **The same lock, another key.**

**Wrong turns**
- m² − 2m + 2: the (a − 1) forgotten: roots 1 ± i.
- Sum of roots: 1 − a = 3 ✓ quick check; product b = 2 ✓.
- e^x, e^(2x).

**By eye:** try y = x: 0 − 2x + 2x = 0 ✓; y = x²: 2 − 4 + 2 = 0 ✓: ten seconds.

**Wronskian:** x · 2x − x² · 1 = x²: zero at x = 0: allowed, since the plain form breaks there (P = −2/x) ✓.

**Interval:** x > 0 or x < 0.

**Backward:** which equation has x² and x³? sum 5 = 1 − a: a = −4; b = 6 ✓.

**With right side x³:** try Ax³: 6A − 6A + 2A = 2A = 1: ½x³ ✓.

**With right side x²:** resonance: x² ln x ✓ (A = 1).

**Both solutions pass through 0:** y(0) = 0 always: y(0) = 1 is impossible.
:::remember **Two roots → x^m₁, x^m₂.**
```

```example Worked example 3: a repeated root
Solve $x^2y'' - xy' + y = 0$.
:::given $a = -1$, $b = 1$
:::find the indicial roots
:::idea Root twice: here a ln x comes in, not an x.
:::step $m(m - 1) - m + 1 = m^2 - 2m + 1 = (m - 1)^2$, so $m = 1, 1$.
:::answer $\ans{y = x(C_1 + C_2\ln x)}$
:::more **A twin root again, but here the twin wears a ln.**

**Wrong turns**
- x(C₁ + C₂x): this is the constant-coefficient rule ✓ the trap.
- m = −1.
- ln x without x.

**Why ln?** With t = ln x the solution is (C₁ + C₂t)e^t ✓: t = ln x: that is all.

**Check of x ln x:** y′ = ln x + 1; y″ = 1/x: x − x ln x − x + x ln x = 0 ✓.

**y(1) = 0, y′(1) = 1:** x ln x: at e: e ✓.

**m = 0 twice:** x²y″ + xy′ = 0: C₁ + C₂ ln x ✓: potential of a line charge or coaxial cable: V = V₀ ln(r/b)/ln(a/b): this equation is Laplace's in cylinder form!

**Behaviour at 0:** x ln x → 0 ✓.

**Condition for a double root:** (a − 1)² = 4b ✓: 4 = 4.
:::remember **x^m(C₁ + C₂ ln x).**
```

```example Worked example 4: complex roots
Solve $x^2y'' + xy' + y = 0$.
:::given $a = 1$, $b = 1$
:::find the indicial roots
:::idea Complex roots swing in ln x.
:::step $m(m - 1) + m + 1 = m^2 + 1 = 0$, so $m = \pm i$ ($\alpha = 0$, $\beta = 1$).
:::answer $\ans{y = C_1\cos(\ln x) + C_2\sin(\ln x)}$
:::more **A swing whose beats get longer and longer:** in ln x even, in x stretched.

**Wrong turns**
- cos x, sin x.
- x^i left standing: right, but not real ✓: x^i = e^(i ln x).
- α forgotten when it is not 0: x^α in front.

**Zeros of sin(ln x):** x = 1, e^π = 23.1, e^(2π) = 535: each time × 23 ✓; toward 0 endlessly many.

**With damping:** x²y″ + 3xy′ + 5y = 0: m² + 2m + 5 = 0: −1 ± 2i: (1/x)[C₁ cos(2 ln x) + C₂ sin(2 ln x)] ✓: compare with the constant example 6: same numbers.

**y(1) = 1, y′(1) = 0:** cos(ln x) ✓.

**Table of partners**

| constant coefficients | Cauchy-Euler |
|---|---|
| e^(mx) | x^m |
| x e^(mx) | x^m ln x |
| cos βx | cos(β ln x) |

✓ only x → ln x.
:::remember **cos(β ln x), sin(β ln x).**
```

```example Worked example 5: with starting values
Solve $x^2y'' - 2xy' + 2y = 0$ with $y(1) = 0$ and $y'(1) = 1$.
:::given from Worked example 2, $y = C_1x + C_2x^2$
:::find $C_1, C_2$
:::idea General answer first, then the starting values.
:::step $y(1) = C_1 + C_2 = 0$. $y'(1) = C_1 + 2C_2 = 1$.
So $C_2 = 1$, $C_1 = -1$.
:::answer $\ans{y = x^2 - x}$
:::more **At 1 all powers are 1:** the friendliest starting point.

**Wrong turns**
- y′(1) = C₁ + C₂.
- x − x²: y′(1) = −1 ✓ sign test.
- Conditions at 0: impossible here.

**Check:** 2x² − 2x(2x − 1) + 2x² − 2x = 0 ✓.

**y(2)** = 2; y(3) = 6.

**Lowest point** at x = ½: −¼: still x > 0 ✓.

**With t = ln x:** e^(2t) − e^t: the same as constant example 1 with 1 and 2: ✓.

**General at x = 1:** C₁ + C₂ = y; m₁C₁ + m₂C₂ = y′: C₂ = (y′ − m₁y)/(m₂ − m₁) ✓.

**With conditions y(1) = 0, y(2) = 4:** C₂ · 2 = 4: 2x² − 2x ✓.

**GATE** likes y(1), y(2) → y(3): answer in 40 seconds.

**Unique?** P, Q unbroken for x > 0 ✓.
:::remember **At x = 1 everything is easy.**
```

```example Worked example 6: which option is a solution?
Which of $x^2$, $x^3$, $x^{-2}$, $\ln x$ solves $x^2y'' + 2xy' - 6y = 0$?
:::given $a = 2$, $b = -6$
:::find the indicial roots
:::idea Find the roots and compare with the options.
:::step $m(m - 1) + 2m - 6 = m^2 + m - 6 = (m + 3)(m - 2) = 0$, so $m = 2$ or $-3$.
The solutions are $x^2$ and $x^{-3}$.
:::answer $\ans{x^2}$
:::more **Try the keys in the lock** instead of studying the lock.

**Wrong turns**
- x³: root −3 read with the wrong sign ✓: prepared trap.
- x^(−2).
- ln x: only with double root.

**By trying x²:** 2 + 4 − 6 = 0 ✓; x³: 6 + 6 − 6 = 6 ✗.

**In your head for x^m:** m(m − 1) + 2m − 6.

**This equation is well known:** radial part of Laplace in spheres: r²R″ + 2rR′ − l(l + 1)R = 0 with l = 2: r^l and r^(−l−1) ✓: r², r^(−3).

**l = 0:** constants and 1/r: point charge ✓; l = 1: r and 1/r²: uniform field and dipole.

**Sum of solutions:** 5x² − x^(−3) also right: an option may hide so ✓.

**Not a solution:** x² · x^(−3).

**Time:** 20 seconds.
:::remember **m = 2, −3.** Or just put in the options.
```

```remember
- See $x^2y''$ and $x\,y'$ together: try $y = x^m$ at once.
- Indicial equation: $m(m - 1) + am + b = 0$. Do not forget the $-1$ from $m(m - 1)$.
- Where constant-coefficient answers have $e^{mx}$ and $x\,e^{mx}$, Cauchy-Euler answers have $x^m$ and $x^m\ln x$.
```

```watchout
- $x^2y'' + xy' - y = 0$ has $m^2 - 1 = 0$, not $m^2 + m - 1 = 0$.
- These solutions are for $x > 0$ (because of $\ln x$ and powers like $x^{-1}$).
- If the coefficient of $y'$ is a plain number, not $x$ times a number, it is **not** Cauchy-Euler.
```

## Exercise 6E

1. Solve $x^2y'' - 2y = 0$.
2. Solve $x^2y'' + 3xy' + y = 0$.
3. Solve $x^2y'' + xy' + 4y = 0$.
4. Solve $x^2y'' - 3xy' + 4y = 0$.
5. Solve $x^2y'' - 4xy' + 6y = 0$.
6. Solve $x^2y'' + xy' - 4y = 0$ with $y(1) = 2$, $y'(1) = 0$.
7. Is $y = \ln x$ a solution of $x^2y'' + xy' = 0$?
8. Write the indicial equation of $x^2y'' + 5xy' + 3y = 0$.
9. Solve $x^2y'' - xy' + y = 0$ with $y(1) = 1$, $y'(1) = 2$.
10. Which of $x$, $x^2$, $1/x$, $1/x^2$ solves $x^2y'' + 4xy' + 2y = 0$? (two answers)

**Answers:** 1. $C_1x^2 + C_2x^{-1}$ 2. $x^{-1}(C_1 + C_2\ln x)$ 3. $C_1\cos(2\ln x) + C_2\sin(2\ln x)$ 4. $x^2(C_1 + C_2\ln x)$ 5. $C_1x^2 + C_2x^3$ 6. $x^2 + x^{-2}$ 7. Yes 8. $m^2 + 4m + 3 = 0$ 9. $x(1 + \ln x)$ 10. $1/x$ and $1/x^2$
