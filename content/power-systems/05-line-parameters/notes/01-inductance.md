## A line is not just a wire

To us a transmission line looks like three wires on towers. To the power flowing through it, it is a long circuit with four properties spread evenly along every kilometre:

- **Resistance R** (series): turns some power into heat.
- **Inductance L** (series): the magnetic field round the conductors; it causes most of the voltage drop.
- **Capacitance C** (shunt): the conductors and the ground act like the plates of a long capacitor.
- **Conductance G** (shunt): leakage over insulators; so small that it is ignored.

Every later chapter (line performance, power flow, stability) uses these numbers. This topic finds R and L from first principles, so that each formula is something you can rebuild in the exam hall; the next topic finds C.

## Resistance and the skin effect

```formula
$$R_{dc} = \frac{\rho\ell}{A}$$
```

A stranded conductor is a little longer than the line itself, because each strand is wound in a spiral round the centre. So its real resistance is about 1 to 2 % more than $\rho\ell/A$ worked out with the line length. Resistance also rises with temperature, which is why a line's resistance is quoted at its working temperature (often 50 to 75 °C), not at room temperature.

**Why AC sees more resistance.** Think of the conductor as many thin threads side by side. A thread at the **centre** is surrounded by the magnetic flux of all the current around it, so it links more flux than a thread at the **surface**. More flux linkage means more inductance, and with AC that means more opposition. So the AC current takes the easier path and **crowds towards the surface**. This is the **skin effect**: less of the area is used, so the resistance is higher.

![Current density is highest at the surface and falls off inside; the skin depth is about 12 mm for aluminium at 50 Hz](fig:c-ps5-skin)

How deep does the current go? The current density falls off with depth, and the depth at which it has fallen to about 37 % of the surface value is the **skin depth**:

```formula
$$\fx{\delta = \sqrt{\frac{2\rho}{\omega\mu}}}$$
It is smaller (worse) for higher frequency, lower resistivity and higher permeability.
```

```example Worked example 1: skin depth in aluminium at 50 Hz
Find the skin depth in aluminium ($\given{\rho = 2.8\times10^{-8}\ \Omega\text{m}}$, non-magnetic so $\mu = \mu_0$) at $\given{50\ \text{Hz}}$.
:::given $\rho = 2.8\times10^{-8}$ Ω m, $\mu_0 = 4\pi\times10^{-7}$ H/m, $\omega = 314.16$ rad/s
:::find $\delta$
:::idea AC does not like the middle of a wire; it stays in the skin.
:::step $\omega\mu_0$
$314.16 \times 1.2566\times10^{-6} = 3.948\times10^{-4}$
:::step $\fx{\delta = \sqrt{2\rho / (\omega\mu)}}$
$\sqrt{5.6\times10^{-8} \div 3.948\times10^{-4}} = \sqrt{1.418\times10^{-4}}$
:::step Work it out
$0.0119$ m
:::answer $\ans{\delta \approx 12\ \text{mm}}$ (copper, with its lower resistivity, gives about 9.3 mm)
:::more **A crowd that runs along the walls:** the middle of the hall is empty.

**Why?** The middle of the wire is surrounded by more flux: larger back voltage there: so the current goes to the skin.

**Wrong turns**
- $\omega = 50$.
- √2 or the 2 forgotten: 8.4 mm.
- "Skin depth = all current within it": 63% within one δ.

**Scaling:** $\delta \propto \dfrac{1}{\sqrt f}$: at 5 kHz: 1.2 mm; at 1 MHz 0.08 mm.

**For our lines:** strands of a 15 mm radius conductor: ac resistance a few per cent higher than dc: table value. A solid bar of 40 mm radius would waste its middle: so large bus bars are tubes.

**In ACSR:** the steel core has a high µ and carries nearly nothing: no loss, since the current stays outside anyway.

**Shielding:** a sheet thicker than some δ keeps fields out: aluminium of 12 mm at 50 Hz: expensive; steel with µr = 1000 needs only about 1 mm.
:::remember **δ = √(2ρ/ωμ): about 9 mm in copper, 12 mm in aluminium.**
```

This number explains the practice. A conductor of radius well under 12 mm uses nearly all its area at 50 Hz, so skin effect hardly matters. A very fat conductor would waste its centre, so large conductors are **stranded** or hollow, and ACSR puts its steel (which carries little current anyway) right at the centre where the current would not go. Nearby conductors also push the current to one side (**proximity effect**), for the same reason.

```remember
Skin effect is negligible at 50 Hz for normal sizes, but is why large conductors are made **stranded** or hollow, and why ACSR has its steel at the centre. It grows with **frequency**, conductor **size** and **permeability**.
```

## Where the inductance comes from: the flux outside

Inductance is **flux linkage per ampere**. So we need the flux a current makes, and how much of the current each bit of flux goes round.

![Ampère's law round a circle of radius x outside the conductor](fig:c-ps5-ampere)

Take a straight conductor carrying current $I$. Draw a circle of radius $x$ round it, outside the conductor. By symmetry the magnetic field $H$ is the same all round the circle, and Ampère's law says (field) × (length of the path) = (current enclosed):

$$H \cdot 2\pi x = I \quad\Rightarrow\quad B = \mu_0 H = \frac{\mu_0 I}{2\pi x}$$

A thin ring between $x$ and $x + dx$, one metre long, carries flux $B\,dx$. This flux goes round the whole current, so its linkage is $B\,dx \times 1$. Add all the rings from the surface $r$ out to a distance $D$:

$$\lambda_{ext} = \int_r^D \frac{\mu_0 I}{2\pi x}dx = \frac{\mu_0 I}{2\pi}\ln\frac{D}{r} = 2\times10^{-7}\,I\ln\frac{D}{r}$$

(using $\mu_0 / 2\pi = 4\pi\times10^{-7} / 2\pi = 2\times10^{-7}$). The logarithm appears because the field gets weaker as $1/x$: each doubling of the distance adds the same amount of flux.

## The flux inside the conductor

Flux also exists **inside** the metal. At a radius $x$ less than $r$, the circle encloses only part of the current. If the current is spread evenly, the part inside is $I \cdot x^2 / r^2$ (area ratio), so:

$$H \cdot 2\pi x = I\frac{x^2}{r^2} \quad\Rightarrow\quad B = \frac{\mu_0 I x}{2\pi r^2}$$

![Flux density rises in a straight line inside the conductor and falls as 1/x outside](fig:c-ps5-b-profile)

A ring of this inside flux goes round only the fraction $x^2/r^2$ of the current, so it counts only that fraction towards the linkage:

$$\lambda_{int} = \int_0^r \frac{\mu_0 I x}{2\pi r^2}\cdot\frac{x^2}{r^2}\,dx = \frac{\mu_0 I}{2\pi r^4}\cdot\frac{r^4}{4} = \frac{\mu_0 I}{8\pi}$$

The $r$ cancels completely. So the inside part adds a fixed $\mu_0/8\pi = 0.5\times10^{-7}$ H/m, **whatever the conductor's size**. A fat conductor has more flux inside, but it is spread over a bigger area; the two effects balance exactly.

## The r′ trick: one formula instead of two

Adding the two parts per ampere:

$$L = 2\times10^{-7}\left(\ln\frac{D}{r} + \frac{1}{4}\right) = 2\times10^{-7}\left(\ln\frac{D}{r} + \ln e^{1/4}\right) = 2\times10^{-7}\ln\frac{D}{r e^{-1/4}}$$

So the solid conductor behaves exactly like a thin tube (no flux inside) of a slightly **smaller** radius $re^{-1/4}$. The extra outside flux between that smaller radius and $r$ makes up exactly for the inside flux we dropped.

![A solid conductor of radius r links the same flux as a thin tube of radius 0.7788 r](fig:c-ps5-rprime)

```formula
$$\fx{r' = re^{-1/4} = 0.7788\,r}$$
$$L = 2\times10^{-7}\ln\frac{D}{r'}\ \text{H/m per conductor}$$
```

```watchout
$r'$ exists only because of the flux **inside** the metal. Capacitance depends on the electric field, which has no "inside" part, so capacitance always uses the **actual** radius $r$.
```

## Single-phase line: why D is the spacing

Out to what distance $D$ do we count the flux? In a single-phase line the second wire carries the same current back. A circle that encloses only the first wire (radius less than the spacing) encloses $+I$. A circle bigger than the spacing encloses both wires, $+I$ and $-I$, a net current of zero, so there is **no flux** out there. So the flux of wire A that matters stops, roughly, at the other wire: $D$ is the spacing.

![Up to the return wire a circle encloses +I; beyond it, +I and −I cancel](fig:c-ps5-loop)

Each wire contributes $2\times10^{-7}\ln(D/r')$, and the loop (go and return) has twice that.

```formula
$$\fx{L_{loop} = 4\times10^{-7}\ln\frac{D}{r'}}\ \text{H/m}$$
```

```example Worked example 2: loop inductance
A single-phase line is $\given{10\ \text{km}}$ long. The conductors are $\given{1\ \text{cm}}$ in diameter and $\given{1.5\ \text{m}}$ apart. Find the loop inductance.
:::given $r = 0.5$ cm, $D = 150$ cm, length $10^4$ m
:::find $L_{loop}$
:::idea The field between the two wires grows with their distance. The wire counts with a slightly smaller radius, for the flux inside it.
:::step $\fx{r' = 0.7788r}$
$0.7788 \times 0.5 = 0.389$ cm
:::step $\ln(D/r')$
$\ln(150 / 0.389) = \ln 385.6 = 5.955$
:::step $\fx{L_{loop} = 4\times10^{-7}\ln(D/r')}$ per metre
$4\times10^{-7} \times 5.955 = 2.38\times10^{-6}$ H/m
:::step Multiply by the length
$2.38\times10^{-6} \times 10^4 = 0.0238$ H
:::answer $\ans{23.8\ \text{mH}}$
:::more **Where does 0.7788 come from?** $e^{-1/4}$: the flux **inside** the wire gives $\dfrac{\mu_0}{8\pi}$: written as a smaller radius.

**Wrong turns**
- 1 cm as the radius: diameter given!
- $2\times10^{-7}$: that is for one wire: 11.9 mH.
- 1.5 m and 0.389 cm not in the same unit.

**The other way to write it:** $4\times10^{-7}\left(\ln\dfrac Dr + \dfrac14\right) = 4\times10^{-7}(5.704 + 0.25)$ ✓.

**Reactance:** 7.48 Ω for 10 km.

**What if D is doubled?** + ln 2 = 0.693: +12%: slow. Therefore the distance is chosen by insulation, not by inductance.

**Hollow tube with a thin wall:** no inner flux: r itself.

**Stranded:** GMR from the table instead of r′: 7 strands: 0.726 × outer radius.

**For telephone wires** beside the line one uses the same ln with the distances: mutual inductance: a GATE favourite.
:::remember **Loop: 4·10⁻⁷ ln(D/r′), r′ = 0.7788r.**
```

## Three-phase line, equal spacing

Now there are three currents, and each one's flux links conductor a. Using the same "flux from a current out to a distance" result for each current, the linkage of conductor a is:

$$\lambda_a = 2\times10^{-7}\left(I_a\ln\frac{1}{r'} + I_b\ln\frac{1}{D_{ab}} + I_c\ln\frac{1}{D_{ac}}\right)$$

(The far-away parts cancel because $I_a + I_b + I_c = 0$, just as the far flux cancelled in the single-phase line.) If the three conductors sit at the corners of an equilateral triangle of side $D$, then $D_{ab} = D_{ac} = D$, and since $I_b + I_c = -I_a$:

$$\lambda_a = 2\times10^{-7}\left(I_a\ln\frac{1}{r'} - I_a\ln\frac{1}{D}\right) = 2\times10^{-7}\,I_a\ln\frac{D}{r'}$$

```formula
Equilateral spacing $D$:
$$L = 2\times10^{-7}\ln\frac{D}{r'}\ \text{H/m per phase}$$
The same as one wire of a single-phase line: the other two phases together play the part of the return wire.
```

## Unequal spacing and transposition

Real towers usually put the conductors in a row or in some uneven shape. Then $D_{ab}$ and $D_{ac}$ differ, the $I_b$ and $I_c$ terms no longer combine neatly, and each phase ends up with a different inductance. The phase voltage drops then differ and the receiving-end voltages come out unbalanced. The cure is **transposition**.

![Transposition: each phase takes each position for a third of the length](fig:c-ps5-transposition)

```definition
**Transposition:** swapping the positions of the three conductors at intervals so that each one occupies each position for one-third of the length. The average L and C of the three phases become **equal**, the system stays balanced, and interference with nearby telephone lines falls.
```

**Where the geometric mean comes from.** Follow conductor a through the three sections. In each section it sees $I_b$ and $I_c$ at two of the three spacings, and over the three sections each of $I_b$ and $I_c$ meets each spacing once. So the average linkage is:

$$\lambda_a = 2\times10^{-7}\left[I_a\ln\frac{1}{r'} + (I_b + I_c)\cdot\frac{1}{3}\left(\ln\frac{1}{D_{ab}} + \ln\frac{1}{D_{bc}} + \ln\frac{1}{D_{ca}}\right)\right]$$

The average of three logarithms is the logarithm of the cube root of the product, and $I_b + I_c = -I_a$ again, so the transposed line acts exactly like an equilateral one with side $\sqrt[3]{D_{ab}D_{bc}D_{ca}}$.

```formula
$$\fx{D_{eq} = \sqrt[3]{D_{ab}D_{bc}D_{ca}}}, \qquad L = 2\times10^{-7}\ln\frac{D_{eq}}{r'}\ \text{H/m per phase}$$
```

```example Worked example 3: unsymmetrical spacing
A transposed 3-phase, 50 Hz line has conductors of radius $\given{1\ \text{cm}}$ with spacings $\given{2\ \text{m}}$, $\given{2.5\ \text{m}}$ and $\given{4.5\ \text{m}}$. Find the inductance and the reactance per km per phase.
:::given $r = 1$ cm; spacings 2, 2.5, 4.5 m
:::find $L$ and $X$ per km
:::idea The wires change places along the way, so each sees the same average distance.
:::step $\fx{D_{eq} = \sqrt[3]{D_{ab}D_{bc}D_{ca}}}$
$\sqrt[3]{2 \times 2.5 \times 4.5} = \sqrt[3]{22.5} = 2.823$ m
:::step $r' = 0.7788$ cm; ratio $D_{eq}/r'$
$282.3 \div 0.7788 = 362.5$, $\ln 362.5 = 5.893$
:::step $\fx{L = 2\times10^{-7}\ln(D_{eq}/r')}$ per metre, × 1000
$2\times10^{-7} \times 5.893 \times 1000 = 1.18\times10^{-3}$ H
:::step $X = \omega L$
$314.16 \times 1.18\times10^{-3} = 0.37$ Ω
:::answer $\ans{L = 1.18\ \text{mH/km},\ X = 0.37\ \Omega\text{/km per phase}}$, the typical figures for an overhead line
:::more **Three friends who change places on a long walk,** so that each has walked beside each for the same time.

**Wrong turns**
- Arithmetic mean: 3 m: L = 1.19: nearly the same: but the options may differ in the third digit.
- $4\times10^{-7}$.
- r instead of r′: 1.13 mH/km: 4% less.

**Quick estimate:** every overhead line has 0.35 to 0.45 Ω/km (single conductor), 0.3 (bundle). If your result is 3.7 or 0.037, search for a unit mistake.

**Flat arrangement** D, D, 2D: $D_{eq} = 1.26D$: the most common in GATE.

**Why transposition?** Without it the middle phase has less inductance: unequal drops: unbalanced voltages, negative sequence in motors, noise in telephone lines. In India it is done at switching stations, about every 100 km.

**Double circuit:** each phase then has two conductors: use GMR and GMD of the group: next topic.
:::remember **D_eq = ³√(D₁D₂D₃), L = 2·10⁻⁷ ln(D_eq/r′).**
```

**Why L changes so slowly.** Spacing enters only through a logarithm. If the spacings in this example were all doubled, $\ln(D_{eq}/r')$ would go from 5.893 to $5.893 + \ln 2 = 6.586$: the inductance rises by only about 12 % for twice the spacing. That is why almost every overhead line, from 33 kV to 400 kV, ends up near 1 mH/km.

```remember
- $L$ **rises** with spacing and **falls** with conductor radius (but only as a logarithm, so slowly).
- Overhead line: about 1 mH/km per phase, $X \approx 0.3$ to $0.4$ Ω/km at 50 Hz.
- Cables: conductors very close, so **much smaller L** and **much larger C** than overhead lines.
```

## The reason behind each result

- **Skin effect:** central threads link more flux, so AC current moves to the surface; skin depth about 12 mm in aluminium at 50 Hz.
- **$2\times10^{-7}\ln(D/r)$:** Ampère's law gives $B \propto 1/x$; adding the rings gives a logarithm.
- **Inside part fixed at $0.5\times10^{-7}$:** more flux in a fat conductor, but each ring links a smaller share of the current; the radius cancels.
- **$r' = 0.7788r$:** the fixed $\frac{1}{4}$ inside the bracket is $\ln e^{1/4}$, folded into the radius.
- **D = spacing:** beyond the return wire the enclosed current is zero.
- **Equilateral three-phase = one wire:** $I_b + I_c = -I_a$, so the other two phases act as the return.
- **$D_{eq}$ is a geometric mean:** transposition averages the logarithms of the three spacings.

## How the exam asks it

```remember
- $r' = 0.7788r$ (used for inductance only).
- Single phase loop: $4\times10^{-7}\ln(D/r')$; per phase (3-phase): $2\times10^{-7}\ln(D_{eq}/r')$.
- $D_{eq} = \sqrt[3]{D_{ab}D_{bc}D_{ca}}$.
- Transposition balances the phases and reduces telephone interference.
- Skin effect: AC resistance > DC resistance; rises with frequency; skin depth $\delta = \sqrt{2\rho/\omega\mu}$.
```

**Typical GATE-style question:** *"Transposition of a transmission line is done to…"* **Balance the inductance and capacitance of the three phases** (and reduce interference with communication lines).
