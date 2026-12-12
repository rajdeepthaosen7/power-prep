## Real conductors are made of strands

A transmission conductor is not a solid rod; it is many strands twisted together, and on EHV lines each phase is two to four separate conductors held apart by spacers. We do not want a new formula for every shape. So we replace any arrangement by one **equivalent round conductor** and one **equivalent spacing**, and keep the same simple formula.

## Geometric mean distances

```definition
- **Self-GMD (GMR), $D_s$:** the geometric mean of all distances between the strands of **one** conductor, counting each strand's "distance to itself" as $r' = 0.7788r$. It is the radius of the equivalent conductor.
- **Mutual GMD, $D_m$:** the geometric mean of all distances from the strands of one conductor to the strands of the other. It is the equivalent spacing.
$$\fx{L = 2\times10^{-7}\ln\frac{D_m}{D_s}}\ \text{H/m}$$
```

Why a **geometric** mean? Because inductance depends on the **logarithm** of distance, and the average of logarithms is the logarithm of the geometric mean.

```example Worked example 1: GMR of four strands
Four equal strands of radius $\given{r}$ touch each other with their centres on the corners of a square of side $\given{2r}$. Find the GMR.
:::given 4 strands, side $2r$, diagonal $2\sqrt2 r$
:::find $D_s$
:::step From one strand: itself $0.7788r$, two neighbours $2r$ each, the diagonal $2.828r$; product
$0.7788 \times 2 \times 2 \times 2.828\ r^4 = 8.81r^4$
:::step All four strands give the same product, so take the 16th root of $(8.81r^4)^4$
$(8.81)^{1/4}\,r$
:::step Work it out
$1.723r$
:::answer $\ans{D_s = 1.723r}$
```

```remember
- Seven-strand conductor (one in the centre, six round it): GMR $= 2.177r$.
- Self-GMD uses $r'$ and is **only for inductance**. For **capacitance** use the **actual outer radius** $r$: the electric field has no "inside" part.
```

## Bundled conductors

![Bundled conductors behave like one conductor of a larger radius](fig:c-ps5-bundle)

At 400 kV and above each phase is a **bundle** of 2, 3 or 4 sub-conductors, a few tens of centimetres apart. The bundle behaves like a single conductor of much **larger** radius.

```formula
Spacing between sub-conductors $d$:
- 2 sub-conductors: $D_s = \sqrt{r'd}$
- 3 (triangle): $D_s = \sqrt[3]{r'd^2}$
- 4 (square): $D_s = 1.09\sqrt[4]{r'd^3}$
For capacitance, use $r$ in place of $r'$.
```

```example Worked example 2: what a twin bundle gains
Each sub-conductor has radius $\given{1\ \text{cm}}$; the two are $\given{40\ \text{cm}}$ apart. Find the equivalent radius for inductance.
:::given $r' = 0.7788$ cm, $d = 40$ cm
:::find $D_s$
:::step $\fx{D_s = \sqrt{r'd}}$
$\sqrt{0.7788 \times 40} = \sqrt{31.15}$
:::step Work it out
$5.58$ cm
:::answer $\ans{D_s = 5.58\ \text{cm}}$, about seven times the single conductor's 0.78 cm. So $\ln(D/D_s)$ is smaller and the inductance falls (by roughly 30 % on a typical line).
```

```remember
Bundling **increases** the effective radius, so:
- **L falls, C rises** → surge impedance $\sqrt{L/C}$ falls → **SIL and power capacity rise**;
- the **surface voltage gradient falls** → **less corona loss and radio interference**.
```

## Capacitance

The conductors carry charge, and the air between them is the dielectric, so the line is a long capacitor. The electric field lines run from one conductor to the other (or to the neutral).

```formula
Single-phase line:
$$C_{ab} = \frac{\pi\varepsilon_0}{\ln(D/r)}\ \text{(line to line)}, \qquad \fx{C_n = \frac{2\pi\varepsilon_0}{\ln(D/r)}}\ \text{(line to neutral)}$$
Three-phase, transposed:
$$C_n = \frac{2\pi\varepsilon_0}{\ln(D_{eq}/r)}\ \text{F/m per phase}$$
Useful number: $2\pi\varepsilon_0 = 55.6\times10^{-12}$ F/m.
```

Line-to-neutral capacitance is **twice** the line-to-line value, because the neutral plane sits halfway between the conductors (two equal capacitors in series make the line-to-line value).

```example Worked example 3: capacitance per phase
For the line of the previous topic ($\given{r = 1\ \text{cm}}$, $\given{D_{eq} = 2.823\ \text{m}}$), find the capacitance to neutral per km.
:::given $r = 1$ cm, $D_{eq} = 282.3$ cm
:::find $C_n$ per km
:::step $\ln(D_{eq}/r)$ (actual radius, not $r'$)
$\ln 282.3 = 5.643$
:::step $\fx{C_n = 2\pi\varepsilon_0 / \ln(D_{eq}/r)}$
$55.6\times10^{-12} \div 5.643 = 9.86\times10^{-12}$ F/m
:::step Per km
$9.86\times10^{-9}$ F
:::answer $\ans{C_n \approx 0.0099\ \mu\text{F/km}}$
```

## Charging current

Even with no load connected, the line capacitance draws a leading current from the sending end.

```formula
$$\fx{I_c = V_{ph}\,\omega C_n\ell}\ \text{per phase}$$
```

```example Worked example 4: charging current
A $\given{132\ \text{kV}}$, 50 Hz, 3-phase line is $\given{100\ \text{km}}$ long with $\given{C_n = 0.01\ \mu\text{F/km}}$. Find the charging current per phase.
:::given $V_L = 132$ kV, $C = 0.01 \times 100 = 1\ \mu$F
:::find $I_c$
:::step $V_{ph} = V_L/\sqrt3$
$132 \div 1.732 = 76.2$ kV
:::step $\fx{I_c = V_{ph}\omega C}$
$76200 \times 314.16 \times 10^{-6}$
:::step Work it out
$23.9$ A
:::answer $\ans{\approx 24\ \text{A per phase}}$
```

```remember
- The **earth** acts like an image conductor below the line; it slightly **increases** C.
- $LC \approx \mu_0\varepsilon_0$, so waves on an overhead line travel at nearly the **speed of light**.
- C **falls** with spacing; L **rises** with spacing.
```

## How the exam asks it

```remember
- Inductance uses $r'$ (or GMR); capacitance uses the actual $r$.
- $C_n = 2\pi\varepsilon_0/\ln(D/r)$; line-to-neutral = 2 × line-to-line.
- Bundling: lower L, higher C, lower surge impedance, higher SIL, less corona.
- Charging current $I_c = V_{ph}\omega C$, leading.
- $v = 1/\sqrt{LC} \approx 3\times10^8$ m/s on overhead lines.
```

**Typical GATE-style question:** *"Bundled conductors in EHV lines reduce…"* **Corona loss and line inductance** (and raise the capacitance and SIL).
