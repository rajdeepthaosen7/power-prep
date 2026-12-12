## Coming back to time

After solving a problem in $s$, we need $f(t)$ again: the **inverse Laplace transform**. In practice we never use the inverse integral. Instead:

1. Break $F(s)$ into simple fractions (**partial fractions**).
2. Read each fraction from the table of topic 1.

This works when $F(s)$ is a ratio of polynomials $N(s)/D(s)$ with the degree of $N$ **less** than that of $D$ (a **proper** fraction). If not, divide first.

## Case 1: distinct real poles

$$F(s) = \frac{N(s)}{(s - p_1)(s - p_2)\cdots} = \frac{A_1}{s - p_1} + \frac{A_2}{s - p_2} + \cdots$$

```definition
**Cover-up rule:** $A_k = \left[(s - p_k)F(s)\right]_{s = p_k}$. In words: cover the factor $(s - p_k)$ in $F(s)$ and put $s = p_k$ in what is left.
```

```example Two real poles
:::given
$F(s) = \dfrac{2}{(s+1)(s+3)}$.
:::find
$f(t)$.
:::step Cover $(s+1)$, put $s = -1$
$\dfrac{2}{-1+3} = 1$
:::step Cover $(s+3)$, put $s = -3$
$\dfrac{2}{-3+1} = -1$
:::step Fractions
$\dfrac{1}{s+1} - \dfrac{1}{s+3}$
:::answer
$f(t) = e^{-t} - e^{-3t}$. Check: $f(0) = 0$ ✓ (denominator 2 degrees above numerator).
```

## Case 2: a repeated pole

For $(s - p)^2$ we need two fractions: $\dfrac{A}{s - p} + \dfrac{B}{(s - p)^2}$. A neat trick is to rewrite the numerator in powers of $(s - p)$.

```example Double pole
:::given
$H(s) = \dfrac{s+3}{s^2+2s+1}$.
:::find
$h(t)$ for $t \ge 0$.
:::step Factor the denominator
$(s+1)^2$
:::step Write $s + 3$ as $(s+1) + 2$
$\dfrac{(s+1) + 2}{(s+1)^2}$
:::step Split
$\dfrac{1}{s+1} + \dfrac{2}{(s+1)^2}$
:::step Table: $\dfrac{1}{s+1} \to e^{-t}$, $\dfrac{1}{(s+1)^2} \to te^{-t}$
$e^{-t} + 2te^{-t}$
:::answer
$h(t) = (1 + 2t)e^{-t}$. Check: $h(0) = 1$ = ratio of the leading coefficients ✓.
```

## Case 3: complex poles

Complete the square in the denominator to match $(s + a)^2 + \omega^2$, then split the numerator into a $(s + a)$ part (→ cosine) and a constant part (→ sine).

```example Complex poles
:::given
$F(s) = \dfrac{s + 3}{s^2 + 2s + 5}$.
:::find
$f(t)$.
:::step Complete the square: $s^2 + 2s + 5$
$(s+1)^2 + 4$, so $a = 1$, $\omega = 2$
:::step Numerator in terms of $(s+1)$
$(s + 1) + 2$
:::step Split
$\dfrac{s+1}{(s+1)^2 + 4} + \dfrac{2}{(s+1)^2 + 4}$
:::step Table
$e^{-t}\cos2t + e^{-t}\sin2t$
:::answer
$f(t) = e^{-t}(\cos2t + \sin2t)$.
```

## Case 4: with a delay factor

Take the $e^{-sT}$ aside, invert the rest, then delay the answer by $T$.

```example Delayed exponential
:::given
$F(s) = \dfrac{e^{-2s}}{s+1}$.
:::find
$f(t)$.
:::step Without the delay
$e^{-t}u(t)$
:::step Delay by 2
$e^{-(t-2)}u(t-2)$
:::answer
$f(t) = e^{-(t-2)}u(t-2)$.
```

## How the exam asks it

```remember
- Partial fractions, then the table.
- Cover-up rule for simple poles.
- Double pole: rewrite the numerator in powers of $(s - p)$.
- Complex poles: complete the square; $(s+a)$ part → $\cos$, constant part → $\sin$.
- Delay: invert without $e^{-sT}$, then shift.
- Check with $f(0^+)$ and $f(\infty)$ (topic 4).
```

```watchout
- $\dfrac{1}{(s+a)^2}$ is $te^{-at}$, not $e^{-2at}$.
- Do the cover-up only for **simple** poles.
```

**Typical GATE-style question:** The inverse Laplace transform of 1/(s(s + 1)) is (A) e^{−t} (B) 1 − e^{−t} (C) 1 + e^{−t} (D) te^{−t}. Answer: (B)
