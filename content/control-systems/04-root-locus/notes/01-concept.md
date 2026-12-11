## What the root locus shows

The closed-loop poles decide everything (stability, damping, speed). They depend on the loop gain $K$. The **root locus** is the path traced by the closed-loop poles in the $s$-plane as $K$ goes from 0 to ∞.

For the loop $G(s)H(s) = K\dfrac{N(s)}{D(s)}$, the closed-loop poles satisfy

$$1 + KG_0(s) = 0 \quad\Leftrightarrow\quad D(s) + KN(s) = 0$$

![Root locus of K/(s(s+2)): the two poles meet at −1 and split up and down](fig:ct4-simple)

## Magnitude and angle conditions

Rewrite as $KG_0(s) = -1$. A complex number equals −1 when its magnitude is 1 and its angle is 180°:

```formula
$$\textbf{Angle condition:}\quad \angle G_0(s) = \pm180^\circ(2q + 1), \quad q = 0, 1, 2, \dots$$
$$\textbf{Magnitude condition:}\quad K = \frac{1}{|G_0(s)|} = \frac{\prod\text{(distances from poles)}}{\prod\text{(distances from zeros)}}$$
```

- The **angle condition** decides **whether a point is on the locus**.
- The **magnitude condition** gives the **value of $K$** at that point.

```example Is a point on the locus?
:::given
$G_0 = \dfrac{1}{s(s + 4)}$. Test $s = -2 + j2$.
:::find
On the locus? K there?
:::step Angle from pole at 0: point is up-left
$180^\circ - 45^\circ = 135^\circ$
:::step Angle from pole at −4: point is up-right
$45^\circ$
:::step $\angle G_0 = -(135^\circ + 45^\circ)$
$-180^\circ$ ✓ on the locus
:::step Distances: $|s| = 2\sqrt2$, $|s + 4| = 2\sqrt2$
product $= 8$
:::answer
Yes; $K = 8$ there (closed loop $s^2 + 4s + 8$ has roots $-2 \pm j2$ ✓).
```

## Where the locus starts and ends

```remember
- **Starts** ($K = 0$) at the **open-loop poles**.
- **Ends** ($K \to \infty$) at the **open-loop zeros**; branches without a finite zero go to infinity along asymptotes.
- Number of branches = number of open-loop poles (= order of the closed loop).
- The locus is **symmetric about the real axis** (complex roots come in conjugate pairs).
```

## How the exam asks it

```remember
- Root locus = closed-loop poles as K: 0 → ∞.
- Angle condition: odd multiple of 180° → point on locus. Magnitude condition → K.
- From poles to zeros (or infinity); symmetric about real axis.
```

```watchout
- Angles from zeros are **added**, from poles **subtracted**.
```

**Typical GATE-style question:** A point $s_0$ lies on the root locus of $G(s)H(s)$ if (A) $|GH| = 1$ at $s_0$ (B) $\angle GH = \pm 180^\circ$ at $s_0$ (C) $GH = 0$ (D) $|GH| = 0$. Answer: (B); the magnitude condition then gives the K.
