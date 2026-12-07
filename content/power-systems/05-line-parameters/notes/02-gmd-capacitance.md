## Geometric mean distances

For conductors made of strands, or for bundles, we replace the real arrangement with an equivalent single conductor.

```definition
- **Self-GMD (GMR, $D_s$):** the geometric mean of all distances between the strands of **one** conductor, taking each strand's own "distance to itself" as $r' = 0.7788r$. For $n$ strands it is the $n^2$-th root of $n^2$ distances.
- **Mutual GMD ($D_m$):** the geometric mean of all distances from strands of one conductor to strands of the other.
$$L = 2\times10^{-7}\ln\frac{D_m}{D_s}\ \text{H/m}$$
```

```example GMR of four strands
:::given
Four equal strands of radius $r$, touching, centres on the corners of a square (side $2r$).
:::find
GMR.
:::step For one strand: self $0.7788r$, two neighbours $2r$ each, diagonal $2\sqrt2r$; product
$0.7788r\times2r\times2r\times2.828r = 8.81r^4$
:::step All four strands give the same product; GMR $= (8.81r^4)^{4/16}$
$(8.81)^{1/4}r$
:::step Evaluate
$1.723r$
:::answer
**GMR = 1.723r.**
```

```remember
- Seven-strand conductor (one centre, six around): GMR $= 2.177r$.
- Self-GMD is used **only for inductance** (it carries the internal flux). For **capacitance**, use the **actual outer radius** $r$.
```

## Bundled conductors

EHV lines use 2, 3 or 4 sub-conductors per phase (a **bundle**).

```formula
For 2 sub-conductors at spacing $d$: $D_s = \sqrt{r'd}$ (for L) and $\sqrt{rd}$ (for C).
For 3 (triangle): $D_s = \sqrt[3]{r'd^2}$; for 4 (square): $D_s = 1.09\sqrt[4]{r'd^3}$.
```

```remember
Bundling **increases** the effective radius, so:
- inductance falls and capacitance rises → **surge impedance falls** → SIL and power capacity rise;
- surface voltage gradient falls → **less corona loss and radio interference**.
```

## Capacitance

```formula
Single-phase line (line-to-line): $$C_{ab} = \frac{\pi\varepsilon_0}{\ln(D/r)}\ \text{F/m}$$
Line to neutral (each conductor): $$C_n = \frac{2\pi\varepsilon_0}{\ln(D/r)}\ \text{F/m}$$
Three-phase transposed: $$C_n = \frac{2\pi\varepsilon_0}{\ln(D_{eq}/r)}\ \text{F/m per phase}$$
Charging current per phase: $I_c = \dfrac{V_{ph}}{X_c} = V_{ph}\,\omega C_n\ell$.
```

```example Charging current
:::given
3-phase, 132 kV, 50 Hz line, 100 km, $C_n = 0.01$ µF/km.
:::find
Charging current per phase.
:::step $C = 0.01\times100$
$1$ µF
:::step $V_{ph} = 132/\sqrt3$
$76.2$ kV
:::step $I_c = V\omega C = 76200\times314.16\times10^{-6}$
$23.9$ A
:::answer
**About 24 A per phase.**
```

```remember
- Effect of the **earth** on capacitance: the ground acts like an image conductor below; it slightly **increases** the capacitance (more so for low lines).
- $LC = \mu_0\varepsilon_0$ (for $D \gg r$, ignoring internal flux) → waves travel at nearly the speed of light on overhead lines.
- Capacitance **decreases** with spacing; inductance increases with spacing.
```
