## The four line parameters

A transmission line has **resistance** R, **inductance** L (series), **capacitance** C and **conductance** G (shunt), spread evenly along its length. This chapter finds L and C from the conductor size and spacing.

## Resistance in brief

```formula
$$R_{dc} = \frac{\rho\ell}{A}$$
AC resistance is a little higher because of the **skin effect**: alternating current crowds towards the surface of the conductor, so the effective area falls. It grows with frequency, conductor size and permeability. The **proximity effect** (nearby conductors pushing current to one side) adds a little more.
```

## Inductance of a single conductor

Flux links the conductor's current both **inside** the conductor and **outside** it.

```formula
- Internal: $L_{int} = \dfrac{\mu_0}{8\pi} = 0.5\times10^{-7}$ H/m (independent of radius).
- External (between radius $r$ and distance $D$): $2\times10^{-7}\ln\dfrac{D}{r}$ H/m.
Combine both by using a fictitious radius:
$$r' = re^{-1/4} = 0.7788r$$
Then $L = 2\times10^{-7}\ln\dfrac{D}{r'}$ H/m per conductor.
```

## Single-phase two-wire line

```formula
Per conductor: $$L = 2\times10^{-7}\ln\frac{D}{r'}\ \text{H/m}$$
Loop (both conductors): $$L_{loop} = 4\times10^{-7}\ln\frac{D}{r'}\ \text{H/m}$$
```

```example Loop inductance
:::given
Single-phase line, 10 km, spacing 1.5 m, conductor diameter 1 cm.
:::find
Loop inductance.
:::step $r = 0.5$ cm; $r' = 0.7788\times0.5$
$0.389$ cm
:::step $\ln(D/r') = \ln(150/0.389)$
$\ln385.6 = 5.955$
:::step Per metre: $4\times10^{-7}\times5.955$
$2.38\times10^{-6}$ H/m
:::step For $10^4$ m
$23.8\times10^{-3}$ H
:::answer
**23.8 mH.**
```

## Three-phase line

```formula
Symmetrical spacing (equilateral, side $D$): $$L = 2\times10^{-7}\ln\frac{D}{r'}\ \text{H/m per phase}$$
Unsymmetrical spacing, **transposed**: use the geometric mean distance
$$D_{eq} = \sqrt[3]{D_{ab}D_{bc}D_{ca}}, \qquad L = 2\times10^{-7}\ln\frac{D_{eq}}{r'}$$
```

```definition
**Transposition:** exchanging the positions of the three phase conductors at regular intervals (each occupies each position for one-third of the length). It makes the average inductance and capacitance of all three phases **equal**, keeping the system balanced and reducing interference with nearby telephone lines.
```

```remember
- $L$ **increases** with spacing $D$ and with line length; it **decreases** with larger conductor radius.
- Typical overhead line: about 1 mH/km per phase ($X \approx 0.3$–$0.4$ Ω/km at 50 Hz).
- Cables have much **smaller** inductance (conductors close) and much **larger** capacitance than overhead lines.
```
