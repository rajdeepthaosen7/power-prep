## Region of convergence (ROC)

```definition
**ROC:** the set of $z$ for which the sum $\sum x[n]z^{-n}$ converges. The same $X(z)$ can belong to different signals; the ROC tells which one.
```

```remember
**Rules:**
- The ROC is a ring (annulus) centred at the origin; it **never contains a pole**.
- **Right-sided** (causal) signal → ROC **outside** the outermost pole: $|z| > r_{max}$.
- **Left-sided** (anti-causal) → ROC **inside** the innermost pole: $|z| < r_{min}$.
- **Two-sided** → a ring between two poles.
- **Finite-length** → whole $z$-plane (except perhaps $z = 0$ and/or $\infty$).
- The **DTFT exists** iff the ROC contains the **unit circle** $|z| = 1$.
```

```example Two-sided exponential
:::given
$x[n] = 0.9^{|n|}$.
:::find
ROC.
:::step Right part $0.9^nu[n]$
$|z| > 0.9$
:::step Left part $0.9^{-n}$ for $n < 0$
$|z| < 1/0.9 = 1.11$
:::step Overlap
$0.9 < |z| < 1.11$
:::answer
**$0.9 < |z| < 1/0.9$** — a ring containing the unit circle, so the DTFT exists.
```

## Causality and stability from the ROC

```remember
| System | ROC must be |
|---|---|
| Causal | outside the outermost pole ($\vert z\vert  > r$) |
| Stable | includes the unit circle |
| **Causal and stable** | all poles **inside** the unit circle |
| Anti-causal and stable | inside the innermost pole, which must be **outside** the unit circle: $\vert z\vert  < r$, $r > 1$ |
```

```example Which ROC gives a DTFT?
:::given
$X(z) = \dfrac{4z}{(z - \frac15)(z - \frac23)(z - 3)}$.
:::find
ROC for which the DTFT converges.
:::step Pole radii
$0.2$, $0.667$, $3$
:::step Possible rings: $|z| < 0.2$, $0.2$–$0.667$, $0.667$–$3$, $|z| > 3$; which contains $|z| = 1$?
$\frac23 < |z| < 3$
:::answer
**$\frac23 < |z| < 3$** (a two-sided signal).
```

```example Anti-causal and stable
:::given
Choices: $2 < |z| < 3$, $|z| < 3$, $|z| > 1$, $|z| < 0.5$.
:::find
Which can be anti-causal and stable.
:::step Anti-causal → inside a circle
$|z| < 3$ or $|z| < 0.5$
:::step Must contain $|z| = 1$
only $|z| < 3$
:::answer
**$|z| < 3$.**
```

## Mapping between s and z

```formula
$$z = e^{sT}$$
- Left half s-plane → **inside** the unit circle.
- $j\omega$ axis → the unit circle.
- Right half → outside.
```
