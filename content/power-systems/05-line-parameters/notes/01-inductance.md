## A line is not just a wire

To us a transmission line looks like three wires on towers. To the power flowing through it, it is a long circuit with four properties spread evenly along every kilometre:

- **Resistance R** (series): turns some power into heat.
- **Inductance L** (series): the magnetic field round the conductors; it causes most of the voltage drop.
- **Capacitance C** (shunt): the conductors and the ground act like the plates of a long capacitor.
- **Conductance G** (shunt): leakage over insulators; so small that it is ignored.

Every later chapter (line performance, power flow, stability) uses these numbers. This topic finds R and L; the next finds C.

## Resistance and the skin effect

```formula
$$R_{dc} = \frac{\rho\ell}{A}$$
```

With AC the resistance is a little higher. Current near the centre of a conductor is linked by more flux than current near the surface, so the centre has more "inductive opposition" and the current crowds towards the **surface**. This is the **skin effect**: less effective area, more resistance. It grows with **frequency**, conductor **size** and **permeability**. Nearby conductors push the current to one side as well (**proximity effect**).

```remember
Skin effect is negligible at 50 Hz for normal sizes, but is why large conductors are made **stranded** or hollow, and why ACSR has its steel (which carries little current) at the centre.
```

## Where the inductance comes from

![Flux inside and outside a conductor](fig:c-ps5-flux)

Inductance is flux linkage per ampere. A current in a round conductor makes circular flux lines both **inside** and **outside** it.

- The flux **outside**, out to a distance $D$, links the whole current: it gives $2\times10^{-7}\ln(D/r)$ H/m.
- The flux **inside** links only the part of the current inside each circle: it adds a fixed $\mu_0/8\pi = 0.5\times10^{-7}$ H/m, whatever the radius.

Carrying two terms is clumsy, so we use a trick: pretend the conductor is a thin tube with no flux inside, but of a slightly **smaller** radius $r'$, chosen so that the extra outside flux makes up for the missing inside flux.

```formula
$$\fx{r' = re^{-1/4} = 0.7788\,r}$$
$$L = 2\times10^{-7}\ln\frac{D}{r'}\ \text{H/m per conductor}$$
```

## Single-phase line

The two wires carry equal and opposite currents. Each has $2\times10^{-7}\ln(D/r')$; the loop has twice that.

```formula
$$\fx{L_{loop} = 4\times10^{-7}\ln\frac{D}{r'}}\ \text{H/m}$$
```

```example Worked example 1: loop inductance
A single-phase line is $\given{10\ \text{km}}$ long. The conductors are $\given{1\ \text{cm}}$ in diameter and $\given{1.5\ \text{m}}$ apart. Find the loop inductance.
:::given $r = 0.5$ cm, $D = 150$ cm, length $10^4$ m
:::find $L_{loop}$
:::step $\fx{r' = 0.7788r}$
$0.7788 \times 0.5 = 0.389$ cm
:::step $\ln(D/r')$
$\ln(150 / 0.389) = \ln 385.6 = 5.955$
:::step $\fx{L_{loop} = 4\times10^{-7}\ln(D/r')}$ per metre
$4\times10^{-7} \times 5.955 = 2.38\times10^{-6}$ H/m
:::step Multiply by the length
$2.38\times10^{-6} \times 10^4 = 0.0238$ H
:::answer $\ans{23.8\ \text{mH}}$
```

## Three-phase line

If the three conductors sit at the corners of an equilateral triangle of side $D$, each phase gets the same formula as one wire:

```formula
$$L = 2\times10^{-7}\ln\frac{D}{r'}\ \text{H/m per phase}$$
```

Real towers usually put the conductors in a row or in some uneven shape. Then each phase would see a different inductance, and the phase voltages would come out unequal. The cure is **transposition**.

![Transposition: each phase takes each position for a third of the length](fig:c-ps5-transposition)

```definition
**Transposition:** swapping the positions of the three conductors at intervals so that each one occupies each position for one-third of the length. The average L and C of the three phases become **equal**, the system stays balanced, and interference with nearby telephone lines falls.
```

For a transposed line, replace $D$ by the **geometric mean** of the three spacings:

```formula
$$\fx{D_{eq} = \sqrt[3]{D_{ab}D_{bc}D_{ca}}}, \qquad L = 2\times10^{-7}\ln\frac{D_{eq}}{r'}\ \text{H/m per phase}$$
```

```example Worked example 2: unsymmetrical spacing
A transposed 3-phase line has conductors of radius $\given{1\ \text{cm}}$ with spacings $\given{2\ \text{m}}$, $\given{2.5\ \text{m}}$ and $\given{4.5\ \text{m}}$. Find the inductance per km per phase.
:::given $r = 1$ cm; spacings 2, 2.5, 4.5 m
:::find $L$ per km
:::step $\fx{D_{eq} = \sqrt[3]{D_{ab}D_{bc}D_{ca}}}$
$\sqrt[3]{2 \times 2.5 \times 4.5} = \sqrt[3]{22.5} = 2.823$ m
:::step $r' = 0.7788$ cm; ratio $D_{eq}/r'$
$282.3 \div 0.7788 = 362.5$, $\ln 362.5 = 5.893$
:::step $\fx{L = 2\times10^{-7}\ln(D_{eq}/r')}$ per metre, × 1000
$2\times10^{-7} \times 5.893 \times 1000 = 1.18\times10^{-3}$ H
:::answer $\ans{1.18\ \text{mH/km per phase}}$, the typical "about 1 mH/km" of an overhead line
```

```remember
- $L$ **rises** with spacing and **falls** with conductor radius (but only as a logarithm, so slowly).
- Overhead line: about 1 mH/km per phase, $X \approx 0.3$ to $0.4$ Ω/km at 50 Hz.
- Cables: conductors very close, so **much smaller L** and **much larger C** than overhead lines.
```

## How the exam asks it

```remember
- $r' = 0.7788r$ (used for inductance only).
- Single phase loop: $4\times10^{-7}\ln(D/r')$; per phase (3-phase): $2\times10^{-7}\ln(D_{eq}/r')$.
- $D_{eq} = \sqrt[3]{D_{ab}D_{bc}D_{ca}}$.
- Transposition balances the phases and reduces telephone interference.
- Skin effect: AC resistance > DC resistance; rises with frequency.
```

**Typical GATE-style question:** *"Transposition of a transmission line is done to…"* **Balance the inductance and capacitance of the three phases** (and reduce interference with communication lines).
