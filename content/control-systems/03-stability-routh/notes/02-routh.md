## The Routh array

The Routh–Hurwitz criterion tells **how many** roots are in the right half plane without solving the polynomial.

For $a_0s^n + a_1s^{n-1} + a_2s^{n-2} + \cdots$:

1. Row $s^n$: $a_0, a_2, a_4, \dots$ (every other coefficient starting with the first).
2. Row $s^{n-1}$: $a_1, a_3, a_5, \dots$
3. Each new element uses the two rows above it:
$$b_1 = \frac{a_1a_2 - a_0a_3}{a_1}, \quad b_2 = \frac{a_1a_4 - a_0a_5}{a_1}, \dots$$
4. Continue down to row $s^0$.

```definition
**Routh's criterion:** the number of roots in the right half plane = the number of **sign changes** in the **first column**. The system is stable if and only if the first column has **no sign change** (all elements of the same sign).
```

![Count the sign changes down the first column: each one is a right-half-plane root](fig:ct3-routh)

## The cubic shortcut

For $s^3 + a s^2 + b s + c$ (with all of $a, b, c > 0$):

```formula
$$\text{Stable} \iff ab > c, \qquad \text{marginal when } ab = c, \text{ oscillating at } \omega = \sqrt b$$
```

```example Range of K
:::given
$s^3 + 3s^2 + 2s + K = 0$.
:::find
Range of $K$ for stability.
:::step Cubic rule $ab > c$
$3\times2 > K$
:::step And $K > 0$
$0 < K < 6$
:::answer
$0 < K < 6$.
```

```example From an open-loop transfer function
:::given
$GH = \dfrac{K}{s(s + 2)(s + 4)}$.
:::find
$K$ at which it just becomes unstable, and the frequency.
:::step Characteristic: $s(s+2)(s+4) + K$
$s^3 + 6s^2 + 8s + K$
:::step Marginal: $6\times8 = K$
$K = 48$
:::step $\omega = \sqrt8$
$2.83$ rad/s
:::answer
$K = 48$, oscillation at 2.83 rad/s.
```

```example Coefficients depending on K
:::given
$s^3 + Ks^2 + (K + 2)s + 3 = 0$.
:::find
Condition for stability.
:::step $K(K + 2) > 3$
$K^2 + 2K - 3 > 0$
:::step Factor
$(K + 3)(K - 1) > 0$
:::step With $K > 0$
$K > 1$
:::answer
$K > 1$.
```

## A fourth-order example

```example Full Routh array
:::given
$s^4 + 3s^3 + 3s^2 + s + k = 0$.
:::find
Range of $k$.
:::step Row $s^4$
1, 3, $k$
:::step Row $s^3$
3, 1
:::step Row $s^2$: $\dfrac{3\cdot3 - 1\cdot1}{3}$, then $k$
$\dfrac83$, $k$
:::step Row $s^1$: $\dfrac{\frac83\cdot1 - 3k}{\frac83}$
$1 - \dfrac{9k}{8}$
:::step Row $s^0$
$k$
:::step First column positive
$1 - \dfrac{9k}{8} > 0$ and $k > 0$
:::answer
$0 < k < \dfrac89$.
```

## Special case 1: a zero in the first column

If a first-column element is zero but the rest of its row is not, replace the zero by a small positive $\varepsilon$, continue, and let $\varepsilon \to 0$ when counting sign changes.

## Special case 2: a whole row of zeros

A complete row of zeros means the polynomial has a factor whose roots are placed **symmetrically about the origin**: pairs $\pm j\omega$ (most common), real pairs $\pm\sigma$, or quadruplets.

1. Form the **auxiliary polynomial** $A(s)$ from the row just above the zero row.
2. Replace the zero row by the coefficients of $dA/ds$ and continue.
3. The roots of $A(s) = 0$ are the symmetric roots (for marginal stability, the $j\omega$-axis roots and hence the oscillation frequency).

```example Oscillation frequency and gain
:::given
Unity feedback, $G(s) = \dfrac{K(s + 1)}{s^3 + as^2 + 2s + 1}$; the system oscillates at 2 rad/s.
:::find
$K$ and $a$.
:::step Characteristic: $s^3 + as^2 + (2 + K)s + (1 + K)$
cubic
:::step Oscillation frequency $\omega^2 = 2 + K = 4$
$K = 2$
:::step Marginal: $a(2 + K) = 1 + K$ → $4a = 3$
$a = 0.75$
:::answer
$K = 2$, $a = 0.75$.
```

## How the exam asks it

```remember
- First column sign changes = number of RHP roots.
- Cubic $s^3 + as^2 + bs + c$: stable iff $ab > c$; marginal frequency $\sqrt b$.
- Zero in first column → $\varepsilon$. Zero row → auxiliary polynomial (symmetric roots, usually $\pm j\omega$).
```

```watchout
- Use the cubic shortcut only for cubics; quartics need the full array.
- Divide by the first element of the row above, not by the element you are computing.
```

**Typical GATE-style question:** For $s^3 + 3s^2 + 2s + K = 0$, the range of $K$ for stability is (A) $K>0$ (B) $0<K<6$ (C) $0<K<2$ (D) $K>6$. Answer: (B), from $3\cdot 2 > K$.
