## Real conductors are made of strands

A transmission conductor is not a solid rod; it is many strands twisted together, and on EHV lines each phase is two to four separate conductors held apart by spacers. We do not want a new formula for every shape. So we replace any arrangement by one **equivalent round conductor** and one **equivalent spacing**, and keep the same simple formula from the previous topic.

## Geometric mean distances

```definition
- **Self-GMD (GMR), $D_s$:** the geometric mean of all distances between the strands of **one** conductor, counting each strand's "distance to itself" as $r' = 0.7788r$. It is the radius of the equivalent conductor.
- **Mutual GMD, $D_m$:** the geometric mean of all distances from the strands of one conductor to the strands of the other. It is the equivalent spacing.
$$\fx{L = 2\times10^{-7}\ln\frac{D_m}{D_s}}\ \text{H/m}$$
```

**Why a geometric mean, and why the strand's own $r'$?** Say a conductor has $n$ equal strands, each carrying $I/n$. Each strand's flux linkage is a sum of terms like $\frac{I}{n}\ln\frac{1}{d}$, one for every strand of its own conductor (with $d = r'$ for itself, because of its own inside flux) and one for every strand of the return conductor. So a strand's linkage is an **average of logarithms** of distances. The strands are in parallel, so the conductor's inductance comes from the average over all its strands, which is again an average of logarithms. And an average of logarithms is the logarithm of the geometric mean:

$$\frac{1}{N}\left(\ln d_1 + \ln d_2 + \dots + \ln d_N\right) = \ln\sqrt[N]{d_1 d_2 \cdots d_N}$$

That is all a GMD is: it lets one distance stand for many, inside the same logarithm.

<!-- paper: 2022 -->
```example Worked example 1: GMR of four strands
Four equal strands of radius $\given{r}$ touch each other with their centres on the corners of a square of side $\given{2r}$. Find the GMR.
:::given 4 strands, side $2r$, diagonal $2\sqrt2 r$
:::find $D_s$
:::idea GMR is a kind of average distance of the strands from each other, themselves included.
:::step From one strand: itself $0.7788r$, two neighbours $2r$ each, the diagonal $2.828r$; product
$0.7788 \times 2 \times 2 \times 2.828\ r^4 = 8.81r^4$
:::step All four strands give the same product, so take the 16th root of $(8.81r^4)^4$
$(8.81)^{1/4}\,r$
:::step Work it out
$1.723r$
:::answer $\ans{D_s = 1.723r}$
:::more **Average distance in a family,** where one also counts "the distance to oneself": r′.

**Wrong turns**
- Diagonal as 4r: this is the way along the sides.
- Wrong root: there are 16 distances, so the 16th root; since all rows are equal: the 4th root of one row ✓.
- r instead of r′ for itself: $\sqrt[4]{11.31} = 1.834r$: this is the value for **capacitance**.

**Compare with a solid wire of the same area:** radius 2r: r′ = 1.558r: the group has 1.723r: a loose group acts like a thicker wire: this is the reason for bundles.

**Bundle of four** at distance s: $\sqrt[4]{r'\cdot s\cdot s\cdot\sqrt2s} = 1.09\sqrt[4]{r's^3}$ ✓: the formula in your sheet is just this example.

**For 2:** $\sqrt{r's}$, for 3: $\sqrt[3]{r's^2}$.

**Seven strands:** the centre and the outer ones have different rows: multiply all: 2.177r: a longer GATE question, same idea.
:::remember **Itself r′, others the distances; root of the product.**
```

![Seven-strand conductor: the distances from one outer strand](fig:c-ps5-seven)

The common **seven-strand** conductor (one in the centre, six round it) works the same way, with 49 distances. The centre strand sees itself ($r'$) and six strands at $2r$. Each outer strand sees itself ($r'$), its two neighbours and the centre at $2r$, two strands at $2\sqrt3 r$ and the opposite one at $4r$. Multiplying all 49 and taking the 49th root gives $D_s = 2.177r$. The outer diameter is $6r$, so the GMR is about 0.726 of the outer radius $3r$.

```remember
- Seven-strand conductor (one in the centre, six round it): GMR $= 2.177r$, about $0.726 \times$ the overall radius.
- Self-GMD uses $r'$ and is **only for inductance**. For **capacitance** use the **actual outer radius** $r$: the electric field has no "inside" part.
```

## Bundled conductors

![Bundled conductors behave like one conductor of a larger radius](fig:c-ps5-bundle)

At 400 kV and above each phase is a **bundle** of 2, 3 or 4 sub-conductors, a few tens of centimetres apart. The bundle behaves like a single conductor of much **larger** radius. The formulas come straight from the GMR definition. For a twin bundle the four distances are $r'$, $d$, $d$, $r'$, so $D_s = \sqrt[4]{r'^2d^2} = \sqrt{r'd}$. For a square bundle each sub-conductor sees itself, two neighbours at $d$ and one diagonal at $\sqrt2 d$, so $D_s = \sqrt[4]{r' \cdot d \cdot d \cdot \sqrt2 d} = 2^{1/8}\sqrt[4]{r'd^3} = 1.09\sqrt[4]{r'd^3}$.

```formula
Spacing between sub-conductors $d$:
- 2 sub-conductors: $D_s = \sqrt{r'd}$
- 3 (triangle): $D_s = \sqrt[3]{r'd^2}$
- 4 (square): $D_s = 1.09\sqrt[4]{r'd^3}$
For capacitance, use $r$ in place of $r'$.
```

```example Worked example 2: what a twin bundle gains at 400 kV
Each sub-conductor has radius $\given{1\ \text{cm}}$; the two are $\given{40\ \text{cm}}$ apart. The phases are transposed with $\given{D_{eq} = 10\ \text{m}}$. Compare a single conductor with the twin bundle for L, C, surge impedance and surge impedance loading at $\given{400\ \text{kV}}$.
:::given $r = 1$ cm, $r' = 0.7788$ cm, $d = 40$ cm, $D_{eq} = 1000$ cm
:::find $L$, $C$, $Z_c$ and SIL, single against bundle
:::idea Two wires act like one very thick wire: less L, more C, so more load.
:::step Equivalent radius for L, $\fx{D_s = \sqrt{r'd}}$
$\sqrt{0.7788 \times 40} = 5.58$ cm (single: 0.7788 cm)
:::step $L = 2\times10^{-7}\ln(D_{eq}/D_s)$ per km
single $2\times10^{-4}\ln 1284 = 1.43$ mH/km; bundle $2\times10^{-4}\ln 179.2 = 1.04$ mH/km
:::step Equivalent radius for C uses $r$: $\sqrt{rd}$
$\sqrt{1 \times 40} = 6.32$ cm (single: 1 cm)
:::step $C = 2\pi\varepsilon_0 / \ln(D_{eq}/r_{eq})$ per km
single $55.6 \div \ln 1000 = 8.05$ nF/km; bundle $55.6 \div \ln 158.1 = 10.99$ nF/km
:::step $Z_c = \sqrt{L/C}$
single $\sqrt{1.43\times10^{-3} \div 8.05\times10^{-9}} = 422$ Ω; bundle 307 Ω
:::step $\text{SIL} = V^2 / Z_c$
single $400^2 \div 422 = 379$ MW; bundle $400^2 \div 307 = 521$ MW
:::answer $\ans{\text{L falls 27 \%, C rises 36 \%, SIL rises from about 380 MW to 520 MW}}$
:::more **One wire split in two gives three gains:** less voltage drop, more transmissible power, less corona.

**Wrong turns**
- r′ for C or r for L.
- $\sqrt{0.7788\times0.4}$: cm and m mixed.
- SIL with phase voltage: a third.

**Why does $Z_c$ fall so much?** L falls and C rises: L/C falls by 47%: root: 27%. And $\dfrac{1}{\sqrt{LC}}$ stays: the wave still runs at nearly the speed of light: check: $1.04\times10^{-3}\times10.99\times10^{-9}$: root: $3.38\times10^{-6}$ s/km: 296 000 km/s ✓. This is a very good test for all line constants: L·C ≈ $\dfrac{1}{c^2}$.

**Quad bundle:** about 0.8 mH/km: SIL about 650 MW.

**Costs:** spacers every 60 m, more wind load; the two wires attract each other: at a short circuit they clash.

**Reactive power** of the line grows too: more reactors needed at light load.
:::remember **L: √(r′d). C: √(rd).**
```

So a second sub-conductor, 40 cm away, lets the same line carry about 37 % more power at its natural loading, and (as the corona topic showed) it also lowers the surface gradient because the charge is shared over two surfaces.

```remember
Bundling **increases** the effective radius, so:
- **L falls, C rises** → surge impedance $\sqrt{L/C}$ falls → **SIL and power capacity rise**;
- the **surface voltage gradient falls** → **less corona loss and radio interference**.
```

## Capacitance: start with one charged wire

The conductors carry charge, and the air between them is the dielectric, so the line is a long capacitor. To find its capacitance we need the voltage between the wires for a given charge. Start with one long wire carrying charge $q$ coulombs per metre.

![Gauss's law: an imaginary cylinder of radius x round a charged conductor](fig:c-ps5-gauss)

Draw an imaginary cylinder of radius $x$ and length one metre round the wire. By symmetry the field points straight outward and has the same strength all over the cylinder. Gauss's law says (field) × (area) = (charge inside) / $\varepsilon_0$:

$$E \cdot 2\pi x \cdot 1 = \frac{q}{\varepsilon_0} \quad\Rightarrow\quad E = \frac{q}{2\pi\varepsilon_0 x}$$

The same $1/x$ shape as the magnetic field, so the voltage between two distances $D_1$ and $D_2$ from the wire is again a logarithm:

$$V_{12} = \int_{D_1}^{D_2}\frac{q}{2\pi\varepsilon_0 x}dx = \frac{q}{2\pi\varepsilon_0}\ln\frac{D_2}{D_1}$$

The charge sits on the **surface** of the metal and there is no field inside, which is why capacitance uses the actual radius $r$ and never $r'$.

## Single-phase line

Wire a carries $+q$ and wire b carries $-q$, a distance $D$ apart. The voltage of a above b is the sum of what each charge does:

- $+q$ on a: from a's surface ($r$) to b ($D$) gives $\frac{q}{2\pi\varepsilon_0}\ln\frac{D}{r}$.
- $-q$ on b: from a ($D$ away from b) to b's surface ($r$) gives $\frac{-q}{2\pi\varepsilon_0}\ln\frac{r}{D} = \frac{q}{2\pi\varepsilon_0}\ln\frac{D}{r}$.

The two add, so $V_{ab} = \frac{q}{\pi\varepsilon_0}\ln\frac{D}{r}$, and $C_{ab} = q/V_{ab}$.

![The neutral plane lies halfway; line-to-line capacitance is two line-to-neutral capacitances in series](fig:c-ps5-neutral)

By symmetry the plane halfway between the wires is at zero volts (the neutral). Each wire sees half of $V_{ab}$ to that plane, so its capacitance to neutral is twice $C_{ab}$: two equal capacitors $C_n$ in series make $C_{ab} = C_n/2$.

```formula
Single-phase line:
$$C_{ab} = \frac{\pi\varepsilon_0}{\ln(D/r)}\ \text{(line to line)}, \qquad \fx{C_n = \frac{2\pi\varepsilon_0}{\ln(D/r)}}\ \text{(line to neutral)}$$
Three-phase, transposed (the same steps as for inductance, with $I_a + I_b + I_c = 0$ replaced by $q_a + q_b + q_c = 0$):
$$C_n = \frac{2\pi\varepsilon_0}{\ln(D_{eq}/r)}\ \text{F/m per phase}$$
Useful number: $2\pi\varepsilon_0 = 2\pi \times 8.854\times10^{-12} = 55.6\times10^{-12}$ F/m.
```

```example Worked example 3: capacitance per phase
For the line of the previous topic ($\given{r = 1\ \text{cm}}$, $\given{D_{eq} = 2.823\ \text{m}}$), find the capacitance to neutral per km.
:::given $r = 1$ cm, $D_{eq} = 282.3$ cm
:::find $C_n$ per km
:::idea Charge sits on the outside only, so here the real radius counts.
:::step $\ln(D_{eq}/r)$ (actual radius, not $r'$)
$\ln 282.3 = 5.643$
:::step $\fx{C_n = 2\pi\varepsilon_0 / \ln(D_{eq}/r)}$
$55.6\times10^{-12} \div 5.643 = 9.86\times10^{-12}$ F/m
:::step Per km
$9.86\times10^{-9}$ F
:::answer $\ans{C_n \approx 0.0099\ \mu\text{F/km}}$
:::more **Why not r′?** Inside a metal there is no electric field: no charge inside. For L there is current inside and with it flux. This single difference is asked every second year.

**Wrong turns**
- $\ln362.5$: 9.43 nF.
- Line to line value: half: 4.9 nF; to neutral: twice the value between two wires.

**Test with L from before:** $1.18\times10^{-3}\times9.86\times10^{-9} = 1.16\times10^{-11}$: root $3.41\times10^{-6}$: 293 000 km/s ✓.

**Susceptance:** $314\times9.86\times10^{-9} = 3.1$ µS/km.

**Effect of the earth:** image conductors: C rises by some per cent: usually neglected.

**Typical values to keep in mind**

| | overhead line | cable |
|---|---|---|
| X | 0.4 Ω/km | 0.1 Ω/km |
| C | 0.009 to 0.012 µF/km | 0.2 to 0.4 µF/km |
| Z_c | 300 to 400 Ω | 30 to 60 Ω |

**For estimates:** 1 km of 400 kV line gives about 0.55 MVAr.
:::remember **C_n = 2πε₀/ln(D_eq/r). Not r′.**
```

## L and C together: why waves travel at the speed of light

Put the two results side by side (taking $r' \approx r$, since both sit inside a logarithm):

$$L \cdot C = \frac{\mu_0}{2\pi}\ln\frac{D}{r'} \times \frac{2\pi\varepsilon_0}{\ln(D/r)} \approx \mu_0\varepsilon_0$$

The spacing and the radius cancel. So the speed of a wave along the line, $v = 1/\sqrt{LC}$, is about $1/\sqrt{\mu_0\varepsilon_0} = 3\times10^8$ m/s, the speed of light, whatever the line's dimensions. For the line in the examples, $L = 1.18$ mH/km and $C = 9.86$ nF/km give $v = 1/\sqrt{1.18\times10^{-3} \times 9.86\times10^{-9}} \approx 2.93\times10^5$ km/s, just under the speed of light (the small gap is the $r'$ against $r$ difference).

This is also why L and C always move in opposite directions: their product is nearly fixed, so anything that lowers L (bundling, closer spacing) must raise C.

## The earth as a mirror

![The ground acts like a mirror charge −q at the same depth below the surface](fig:c-ps5-image)

The ground is a conductor at zero volts. The field above it is exactly what you would get if the ground were removed and a **mirror charge** $-q$ placed as far below the surface as the wire is above it. That mirror is an extra "other plate" quite close to the wire, so the earth slightly **increases** the capacitance. On a line 15 to 20 m high, with phases a few metres apart, the effect is small, which is why the simple formula is used unless a question asks for the earth effect.

## Charging current

Even with no load connected, the line capacitance draws a current from the sending end, leading the voltage by 90°.

```formula
$$\fx{I_c = V_{ph}\,\omega C_n\ell}\ \text{per phase}$$
It is just $I = V/X_C$ with $X_C = 1/(\omega C)$ for the whole line's capacitance.
```

```example Worked example 4: charging current
A $\given{132\ \text{kV}}$, 50 Hz, 3-phase line is $\given{100\ \text{km}}$ long with $\given{C_n = 0.01\ \mu\text{F/km}}$. Find the charging current per phase.
:::given $V_L = 132$ kV, $C = 0.01 \times 100 = 1\ \mu$F
:::find $I_c$
:::idea The line is a long capacitor and draws current even when empty.
:::step $V_{ph} = V_L/\sqrt3$
$132 \div 1.732 = 76.2$ kV
:::step $\fx{I_c = V_{ph}\omega C}$
$76200 \times 314.16 \times 10^{-6}$
:::step Work it out
$23.9$ A
:::answer $\ans{\approx 24\ \text{A per phase}}$
:::more **A long narrow lake along the road:** it wants to be filled at every half wave.

**Wrong turns**
- 132 kV: 41.5 A.
- C in µF/km not multiplied by 100.
- Divided by ωC.

**Reactive power:** $\sqrt3\times132\times0.0239 = 5.5$ MVAr = $\omega CV_L^2$ ✓.

**What does this current do?** It leads by 90° and flows through the line's own X: at no load the far end stands **higher**: Ferranti: with X = 40 Ω: half of the current on the average: $\frac12\times23.9\times40 = 478$ V: +0.6% of 76.2 kV. At 400 km: 16 times: 10%.

**Rough rule:** rise in % ≈ $\left(\dfrac{l\text{ in km}}{100}\right)^2\times0.6$.

**How strong is it at 400 kV?** About 0.7 A/km: 300 km: 210 A: 145 MVAr: therefore shunt reactors.

**Compare with cable:** the same 24 A are reached after 3 km of 132 kV cable.
:::remember **I_c = ωCV_ph.**
```

Compare this with the cable chapter: a 132 kV cable draws about 7.2 A for every km, this overhead line only about 0.24 A per km. The cable's conductors are millimetres apart with a solid dielectric, the line's are metres apart in air, so the cable's capacitance is about thirty times larger.

```remember
- The **earth** acts like an image conductor below the line; it slightly **increases** C.
- $LC \approx \mu_0\varepsilon_0$, so waves on an overhead line travel at nearly the **speed of light**.
- C **falls** with spacing; L **rises** with spacing.
```

## The reason behind each result

- **GMD and GMR:** inductance is an average of logarithms of distances; that average is the logarithm of the geometric mean.
- **Seven strands give 2.177r:** 49 distances, multiplied and rooted.
- **Bundle formulas:** the GMR definition applied to 2, 3 or 4 sub-conductors; a bigger equivalent radius lowers L and raises C.
- **$C_n = 2\pi\varepsilon_0/\ln(D/r)$:** Gauss's law gives $E \propto 1/x$, so the voltage is a logarithm.
- **Capacitance uses $r$:** charge sits on the surface; no field inside.
- **$C_n = 2C_{ab}$:** the neutral plane is halfway; two equal capacitors in series.
- **Speed of light:** $LC \approx \mu_0\varepsilon_0$, independent of the line's size.
- **Earth raises C:** the mirror charge is a nearby second plate.

## How the exam asks it

```remember
- Inductance uses $r'$ (or GMR); capacitance uses the actual $r$.
- $C_n = 2\pi\varepsilon_0/\ln(D/r)$; line-to-neutral = 2 × line-to-line.
- Bundling: lower L, higher C, lower surge impedance, higher SIL, less corona.
- Charging current $I_c = V_{ph}\omega C$, leading.
- $v = 1/\sqrt{LC} \approx 3\times10^8$ m/s on overhead lines.
```

**Typical GATE-style question:** *"Bundled conductors in EHV lines reduce…"* **Corona loss and line inductance** (and raise the capacitance and SIL).
