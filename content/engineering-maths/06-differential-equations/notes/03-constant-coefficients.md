Most GATE differential equations look like $y'' + by' + cy = 0$ with two starting values. They are solved by turning the equation into an ordinary quadratic, the **auxiliary equation**. Its roots tell you the shape of the answer at once.

## The auxiliary equation

```definition
- **Homogeneous linear equation with constant coefficients:** $a\,y'' + b\,y' + c\,y = 0$, with $a, b, c$ numbers.
- **Auxiliary (characteristic) equation:** put $y = e^{mx}$ to get $a m^2 + b m + c = 0$.
- The general solution has two arbitrary constants $C_1, C_2$; two conditions fix them.
```

### Why we try $e^{mx}$

We look for a function that, added to its own first and second derivative (with some numbers), gives zero **for all** $x$. So the function and its derivatives must have the same shape, or they could not cancel. Which function keeps its shape when it is differentiated? The exponential: $(e^{mx})' = me^{mx}$. Put it in:

$$(am^2 + bm + c)\,e^{mx} = 0$$

$e^{mx}$ is never zero, so the bracket must be. **The differential equation has become a quadratic.**

**Why may we add two solutions?** The equation is linear and its right side is 0. If $y_1$ gives 0 and $y_2$ gives 0, then $C_1y_1 + C_2y_2$ gives $0 + 0$.

**Why the extra $x$ for a double root?** One root gives only one function, but we need two constants. Imagine the two roots are not quite equal: $m$ and $m + h$. Then $\dfrac{e^{(m + h)x} - e^{mx}}{h}$ is also a solution. Let $h\to0$. This is the derivative of $e^{mx}$ with respect to $m$: $\;xe^{mx}$. So this is the second function.

**Why cos and sin for complex roots?** By Euler, $e^{(\alpha\pm i\beta)x} = e^{\alpha x}(\cos\beta x\pm i\sin\beta x)$. Half the sum of the two is $e^{\alpha x}\cos\beta x$, half their difference over $i$ is $e^{\alpha x}\sin\beta x$. Both are real, and both are solutions.

![Three kinds of roots, three kinds of movement](fig:de-roots)

A door with a closer shows all three. Strong oil brake: it creeps shut (two real roots). Weak brake: it swings to and fro (complex roots). Just right: it shuts as fast as possible without swinging (double root). In a circuit this is **overdamped, underdamped, critically damped**.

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
:::idea Try e^(mx): each derivative is a factor m.
:::step $y(0)$: $C_1 + C_2 = 0$. $y'(0)$: $2C_1 + 3C_2 = 1$.
So $C_2 = 1$, $C_1 = -1$.
:::answer $\ans{y = e^{3x} - e^{2x}}$
:::more **Two runners start together:** one grows with e^(2x), the other with e^(3x): the quicker wins at once.

**Wrong turns**
- m = −2, −3: signs of a factor (m − 2)(m − 3) ✓.
- C₁ = 1, C₂ = −1: y negative while y′(0) = +1 ✓ test the sign.
- One constant only.

**Check:** y′ = 3e^(3x) − 2e^(2x): at 0: 1 ✓.

**y(1)** = 20.09 − 7.39 = 12.7.

**Positive roots = growing = unstable** ✓: the same thing control calls poles on the right.

**Building the equation from the roots:** sum 5, product 6: y″ − (sum)y′ + (product)y ✓: backward question.

**Laplace:** Y = 1/(s² − 5s + 6) = 1/(s − 3) − 1/(s − 2) ✓ the same fractions.

**Wronskian** of the two: e^(5x) ≠ 0: independent ✓.

**y(0) = y′(0) = 0** gives only y = 0.
:::remember **Quadratic in m → two exponentials.**
```

```example Worked example 2: two negative roots
Solve $y'' + 4y' + 3y = 0$ with $y(0) = 1$ and $y'(0) = 0$.
:::given $m^2 + 4m + 3 = 0$, so $m = -1, -3$
:::find $C_1, C_2$ in $y = C_1e^{-x} + C_2e^{-3x}$
:::idea Two starting values fix two constants.
:::step $C_1 + C_2 = 1$ and $-C_1 - 3C_2 = 0$.
So $C_1 = \tfrac32$, $C_2 = -\tfrac12$.
:::answer $\ans{y = \tfrac32 e^{-x} - \tfrac12 e^{-3x}}$
:::more **A heavy door with a closer:** it returns without swinging.

**Wrong turns**
- C₁ = C₂ = ½.
- y′(0) = C₁ + 3C₂.
- Signs of roots.

**Check:** 3/2 − 1/2 = 1 ✓; −3/2 + 3/2 = 0 ✓.

**Which term lives longest?** e^(−x): after x = 2: 0.203 against 0.001 ✓: the slow pole rules: dominant pole.

**y(1)** = 0.552 − 0.025 = 0.527.

**Damping:** ω_n = √3, 2ζω_n = 4: ζ = 1.15: over-damped ✓.

**Does it cross zero?** 3e^(−x) = e^(−3x): e^(2x) = ⅓: x negative: never for x > 0 ✓.

**Circuit:** series RLC with R = 4, L = 1, C = ⅓: capacitor charged to 1 V.

**Area under the curve:** 3/2 − 1/6 = 4/3 ✓: also from the equation: integrate: 0 − 0 + 4(0 − 1) + 3∫y = 0: 4/3 without solving! Nice trick.
:::remember **y(0) and y′(0).**
```

```example Worked example 3: a repeated root
Solve $y'' + 4y' + 4y = 0$ with $y(0) = 1$ and $y'(0) = 0$.
:::given $(m + 2)^2 = 0$, so $m = -2, -2$
:::find $C_1, C_2$ in $y = (C_1 + C_2x)e^{-2x}$
:::idea The same root twice: the second solution gets an x.
:::step $y(0) = C_1 = 1$.
$y' = C_2e^{-2x} - 2(C_1 + C_2x)e^{-2x}$, so $y'(0) = C_2 - 2 = 0$ and $C_2 = 2$.
:::answer $\ans{y = (1 + 2x)e^{-2x}}$
:::more **The best door closer:** quickest without swinging.

**Wrong turns**
- C₁e^(−2x) + C₂e^(−2x): only one constant in truth ✓.
- y′(0) = C₂ = 0: product rule forgotten.
- (1 − 2x).

**Check:** y′ = −4x e^(−2x) ✓: zero at 0; always negative: falls steadily.

**y(1)** = 3e^(−2) = 0.406.

**Why does an x appear?** Two roots m and m + ε: (e^((m+ε)x) − e^(mx))/ε → x e^(mx) ✓: the limit of two neighbours.

**Compare the family with ω_n = 2**

| ζ | behaviour |
|---|---|
| 0.5 | swings, overshoots |
| 1 | this |
| 2 | creeps |

**Triple root:** (C₁ + C₂x + C₃x²)e^(mx).

**Laplace:** (s + 4)/(s + 2)² = 1/(s + 2) + 2/(s + 2)² ✓.

**In matrices:** Jordan block ✓.
:::remember **(C₁ + C₂x)e^(mx).**
```

```example Worked example 4: conditions at two points
$y'' - 2y' + y = 0$, $y(0) = 1$ and $y(1) = 2e$. Find $y(2)$.
:::given $(m - 1)^2 = 0$, so $y = (C_1 + C_2x)e^{x}$
:::find $C_1$ and $C_2$, then $y(2)$
:::idea The conditions may stand at two places.
:::step $y(0) = C_1 = 1$. $y(1) = (1 + C_2)e = 2e$, so $C_2 = 1$.
$y = (1 + x)e^{x}$.
:::answer $\ans{y(2) = 3e^2}$
:::more **A rope fixed at two poles** instead of a ball thrown with known speed.

**Wrong turns**
- y(1) = 1 + C₂: e lost.
- y(2) = 3e.
- m = −1.

**Check:** y(1) = 2e ✓.

**Danger of two-point conditions:** they can have no or endlessly many solutions: y″ + y = 0, y(0) = 0, y(π) = 0: sin x with any factor ✓; with y(π) = 1: none. Starting values never have this trouble.

**Here safe:** two equations, two unknowns, determinant 1 · e ≠ 0 ✓.

**Quick form:** divide y by e^x: a straight line 1 + x: through (0, 1) and (1, 2): at 2: 3 ✓: the most elegant way: repeated root → y e^(−mx) is a line.

**Practice:** y(0) = 2, y(1) = 0: line 2 − 2x: y(2) = −2e² ✓.

**Eigenvalue problems** (buckling, waveguides) are of the two-point type.
:::remember **Put in each, then solve.**
```

```example Worked example 5: pure imaginary roots
Solve $y'' + 4y = 0$ with $y(0) = 2$ and $y'(0) = 6$.
:::given $m^2 + 4 = 0$, so $m = \pm 2i$ and $y = C_1\cos 2x + C_2\sin 2x$
:::find $C_1, C_2$
:::idea No friction: it swings for ever.
:::step $y(0) = C_1 = 2$. $y'(0) = 2C_2 = 6$, so $C_2 = 3$.
:::answer $\ans{y = 2\cos 2x + 3\sin 2x}$
:::more **A weight on a spring without air:** it never stops.

**Wrong turns**
- e^(±2x).
- C₂ = 6: the factor 2 of the derivative forgotten.
- ω = 4.

**Largest swing:** √(4 + 9) = 3.61 ✓; phase: 3.61 cos(2x − 56.3°).

**Period** π, not 2π ✓.

**First zero:** tan 2x = −⅔: 2x = 146.3° = 2.55: x = 1.28.

**Energy:** y′² + 4y² = 36 + 16 = 52: always the same ✓: check of any later point.

**Circuit:** L = 1, C = ¼.

**Sign check:** y″ − 4y = 0 would give e^(±2x): cosh, sinh: no swinging: one sign decides between swing and run-away ✓.

**In general** C₁ = y(0), C₂ = y′(0)/ω ✓ to be known by heart.

**y(π/2)** = −2: half a period: minus the start ✓.
:::remember **m = ±iω → cos ωx, sin ωx.**
```

```example Worked example 6: complex roots with damping
Solve $y'' + 2y' + 5y = 0$ with $y(0) = 1$ and $y'(0) = 1$.
:::given $m = \dfrac{-2 \pm \sqrt{4 - 20}}{2} = -1 \pm 2i$, so $y = e^{-x}(C_1\cos 2x + C_2\sin 2x)$
:::find $C_1, C_2$
:::idea With friction: it swings and gets smaller.
:::step $y(0) = C_1 = 1$.
$y'(0) = -C_1 + 2C_2 = 1$, so $C_2 = 1$.
:::answer $\ans{y = e^{-x}(\cos 2x + \sin 2x)}$
:::more **A bell:** it rings and fades.

**Wrong turns**
- C₂ = ½: −C₁ forgotten: y′(0) = αC₁ + βC₂ ✓.
- cos 5x.
- e^(−2x): divided only once by 2.

**Quick:** m² + 2m + 5 = (m + 1)² + 4 ✓: complete the square: α = −1, β = 2.

**General:** C₂ = (y′(0) − αy(0))/β = (1 + 1)/2 = 1 ✓.

**Size and phase:** √2 e^(−x) cos(2x − 45°).

**ζ** = 1/√5 = 0.447; overshoot rule 21%.

**First top:** y′ = e^(−x)(cos 2x − 3 sin 2x) = 0: tan 2x = ⅓: x = 0.161: y = 1.077 ✓.

**First zero:** 2x = 135°: 1.18.

**Per period (π):** size × e^(−π) = 4%: nearly dead after one swing.

**Laplace:** (s + 3)/((s + 1)² + 4) ✓.
:::remember **e^(αx)(C₁ cos βx + C₂ sin βx).**
```

```example Worked example 7: third order
Find the general solution of $y''' - y' = 0$.
:::given $m^3 - m = m(m - 1)(m + 1) = 0$
:::find one term for each root
:::idea One part for each root.
:::answer $\ans{y = C_1 + C_2e^{x} + C_3e^{-x}}$. The root $m = 0$ gives the constant $C_1$.
:::more **Three roots, three voices.** The root 0 is a voice that hums one tone for ever.

**Wrong turns**
- Root 0 forgotten: only two constants for order three ✓.
- m² − 1 only.
- C₁x: only for a double zero root: y‴ − y″ = 0.

**Another way:** let v = y′: v″ − v = 0: v = Ae^x + Be^(−x); integrate: + C ✓.

**Table of roots**

| root | term |
|---|---|
| 0 | 1 |
| 0, 0 | 1, x |
| ±2i | cos 2x, sin 2x |
| ±2i twice | also x cos 2x, x sin 2x |

✓.

**With cosh:** C₁ + A cosh x + B sinh x: the same.

**y⁗ − y = 0:** ±1, ±i: four terms: the bending beam ✓.

**For the solution to stay finite as x → ∞:** C₂ = 0: "bounded solution": frequent small addition.
:::remember **m = 0 → a constant.**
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
