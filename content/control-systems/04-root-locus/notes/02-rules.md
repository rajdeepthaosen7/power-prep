## Rules for sketching (K > 0)

Let $P$ = number of open-loop poles, $Z$ = number of finite zeros.

```formula
| Rule | What it gives |
|---|---|
| 1. Real-axis segments | a point on the real axis is on the locus if the number of real poles + zeros **to its right** is **odd** |
| 2. Asymptotes | $P - Z$ branches go to infinity, at angles $\dfrac{(2q + 1)180^\circ}{P - Z}$ |
| 3. Centroid | asymptotes meet at $\sigma = \dfrac{\sum\text{poles} - \sum\text{zeros}}{P - Z}$ |
| 4. Breakaway / break-in | where $\dfrac{dK}{ds} = 0$ (with $K = -1/G_0(s)$) and the point lies on a real-axis segment |
| 5. $j\omega$ crossing | from the Routh array: the marginal $K$ and $\omega$ |
| 6. Angle of departure (from a complex pole) | $180^\circ - \sum\angle(\text{other poles}) + \sum\angle(\text{zeros})$ |
```

## Real-axis segments

```example Which points are on the locus?
:::given
$G = \dfrac{Ks(s + 2)}{(s + 5)(s + 7)}$; test $-1, -4, -6, -10$.
:::find
Points on the locus.
:::step −1: to its right, zero at 0 → 1
odd → on
:::step −4: zeros 0, −2 → 2
even → off
:::step −6: zeros 0, −2 and pole −5 → 3
odd → on
:::step −10: all four → 4
even → off
:::answer
−1 and −6.
```

## Asymptotes

```example Third-order type-1 system
:::given
$G = \dfrac{K}{s(s + 3)(s + 4)}$.
:::find
Asymptotes and $j\omega$ crossing.
:::step $P - Z = 3$; angles
$60^\circ, 180^\circ, 300^\circ$
:::step Centroid $(0 - 3 - 4)/3$
$-7/3$
:::step Characteristic $s^3 + 7s^2 + 12s + K$; marginal $K = 7\times12$
$K = 84$
:::step Frequency $\sqrt{12}$
$\pm j3.46$
:::answer
Asymptotes at ±60° and 180° from −2.33; the locus crosses the $j\omega$ axis at $\pm j\sqrt{12}$ when $K = 84$.
```

## Breakaway and break-in points

Where two branches meet on the real axis and leave it (breakaway), or arrive and join it (break-in), $K$ is at a local maximum or minimum along the axis, so $dK/ds = 0$.

```example Two simple poles
:::given
$G = \dfrac{K}{s(s + 6)}$.
:::find
Breakaway point.
:::step $K = -s(s + 6) = -s^2 - 6s$; differentiate
$\dfrac{dK}{ds} = -2s - 6 = 0$
:::step Solve
$s = -3$
:::answer
−3, midway between the two poles.
```

```example Double pole
:::given
$G = \dfrac{K}{s(s + 6)^2}$.
:::find
Breakaway between 0 and −6.
:::step $K = -s(s + 6)^2$; derivative $(s + 6)^2 + 2s(s + 6)$
$(s + 6)(3s + 6) = 0$
:::step Roots
$s = -6$ or $s = -2$
:::answer
$s = -2$ (the −6 is the double pole itself).
```

```example Break-in with a zero
:::given
$s^2 + 2s + 5 + 6Ks = 0$, i.e. $G = \dfrac{6Ks}{s^2 + 2s + 5}$.
:::find
Where the locus enters the real axis.
:::step $K = -\dfrac{s^2 + 2s + 5}{6s}$; $dK/ds = 0$
$s^2 - 5 = 0$
:::step On the locus (left of the zero at 0)
$s = -\sqrt5$
:::answer
$s = -\sqrt5$. The complex branches move on a circle of radius $\sqrt5$ round the zero and meet the axis there.
```

```remember
- Adding a **pole** pulls the locus to the **right** (less stable).
- Adding a **zero** (on the left) pulls the locus to the **left** (more stable) — the idea behind PD and lead compensation.
```

![Root locus of K/(s(s+1)(s+2)) with all the rules marked](fig:ct4-third)

## How the exam asks it

```remember
- Real axis: odd count to the right.
- Asymptote angles $(2q+1)180^\circ/(P - Z)$; centroid $(\Sigma p - \Sigma z)/(P - Z)$.
- Breakaway: $dK/ds = 0$.
- $j\omega$ crossing from Routh.
```

```watchout
- Count only **real** poles and zeros for the real-axis rule (complex pairs cancel out).
- A $dK/ds = 0$ root is valid only if it lies on the locus.
```

**Typical GATE-style question:** For $G(s)H(s) = K/(s(s+2)(s+4))$, the centroid of the asymptotes is at (A) −1 (B) −2 (C) −3 (D) −6. Answer: (B), $(0-2-4)/3$.
