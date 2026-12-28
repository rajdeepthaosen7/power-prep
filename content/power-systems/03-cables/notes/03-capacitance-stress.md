## Capacitance of a single-core cable

The core and the earthed sheath are two metal cylinders, one inside the other, with insulation between them. That is exactly a capacitor, rolled up: a **cylindrical capacitor**.

**Deriving it.** Put a charge $q$ on each metre of the core. By symmetry the field points straight outwards. Gauss's law over a cylinder of radius $x$ and length 1 m (area $2\pi x$) gives

$$D = \frac{q}{2\pi x}, \qquad g = \frac{D}{\varepsilon} = \frac{q}{2\pi\varepsilon x}$$

The voltage between core and sheath is the field added up across the insulation:

$$V = \int_r^R \frac{q}{2\pi\varepsilon x}\,dx = \frac{q}{2\pi\varepsilon}\ln\frac{R}{r}$$

Capacitance is charge per volt, so per metre $C = q/V = 2\pi\varepsilon / \ln(R/r)$. Multiply by the length for the whole cable. The per-km number comes from putting in $\varepsilon_0$ and 1000 m and changing to $\log_{10}$: $\dfrac{2\pi \times 8.854 \times 10^{-12} \times 1000}{2.303} = 0.0241 \times 10^{-6}$ F.

```formula
- $C = \dfrac{2\pi\varepsilon_0\varepsilon_r\,l}{\ln(R/r)}$ farad; per km: $C = \dfrac{0.0241\,\varepsilon_r}{\log_{10}(R/r)}\ \mu\text{F/km}$
- Charging current: $I_c = \omega C V$, with $V$ the voltage between core and sheath (the phase voltage on a three-phase system).
- A cable's capacitance is far higher than an overhead line's (conductor and sheath very close, $\varepsilon_r$ of 3 to 4).
```

```example Worked example 1: capacitance and charging current
A single-core cable, 4 km long, has core radius 0.75 cm, sheath inner radius 1.5 cm and $\varepsilon_r = 3.5$. It works at 6.6 kV (core to sheath), 50 Hz. Find $C$ and the charging current. Take $\ln 2 = 0.693$.
:::given $\given{l = 4000\ \text{m}},\ \given{r = 0.75\ \text{cm}},\ \given{R = 1.5\ \text{cm}},\ \given{\varepsilon_r = 3.5},\ \given{V = 6.6\ \text{kV}}$
:::find $C$, $I_c$
:::idea Two tubes, one in the other: the thinner the gap, the more capacitance.
:::step $2\pi\varepsilon_0\varepsilon_r l = 2\pi \times 8.854 \times 10^{-12} \times 3.5 \times 4000$.
$= 7.79 \times 10^{-7}$
:::step Divide by $\ln(R/r) = \ln 2 = 0.693$.
$C = 1.12 \times 10^{-6}\ \text{F} = 1.12\ \mu\text{F}$
:::step Charging current.
$I_c = 2\pi \times 50 \times 1.12 \times 10^{-6} \times 6600 = 2.33\ \text{A}$
:::answer $\ans{C \approx 1.12\ \mu\text{F},\ I_c \approx 2.3\ \text{A}}$
:::remember **C = 2πεl/ln(R/r), I = ωCV_ph.**
```

## Dielectric stress

**Dielectric stress** (electric field) at a point in the insulation = potential gradient there, in kV/cm. We already have both pieces from the capacitance working: $g = \dfrac{q}{2\pi\varepsilon x}$ and $\dfrac{q}{2\pi\varepsilon} = \dfrac{V}{\ln(R/r)}$. Put one into the other:

![Dielectric stress against distance x from the centre: largest at the core surface (x = r), smallest at the sheath (x = R)](fig:c-ps3-stress)

```formula
- Stress at radius $x$: $g = \dfrac{V}{x\ln(R/r)}$, so $g \propto \dfrac{1}{x}$.
- **Maximum** at the **core surface** ($x = r$): $g_{\max} = \dfrac{V}{r\ln(R/r)}$
- **Minimum** at the **sheath** ($x = R$): $g_{\min} = \dfrac{V}{R\ln(R/r)}$
- $\dfrac{g_{\max}}{g_{\min}} = \dfrac{R}{r}$
```

**Why largest at the core.** The same flux leaves every metre of the core, but near the core it is squeezed through a small circumference; further out it spreads over a bigger circle. Like water from a sprinkler: drenching next to the nozzle, a light mist further out. So the insulation next to the core works hardest, and it decides how thick the insulation must be. The outer insulation is under-used (lesson 4 is about fixing that).

```example Worked example 2: maximum and minimum stress
A cable has core diameter 2 cm and sheath inner diameter 5 cm. It works at 66 kV between core and sheath. Take $\ln 2.5 = 0.916$.
:::given $\given{r = 1\ \text{cm}},\ \given{R = 2.5\ \text{cm}},\ \given{V = 66\ \text{kV}}$
:::find $g_{\max}$, $g_{\min}$
:::idea The same flux crowds on the small core and spreads at the sheath.
:::step At the core.
$g_{\max} = \dfrac{66}{1 \times 0.916} = 72.1\ \text{kV/cm}$
:::step At the sheath ($R/r = 2.5$ times smaller).
$g_{\min} = \dfrac{72.1}{2.5} = 28.8\ \text{kV/cm}$
:::answer $\ans{g_{\max} \approx 72\ \text{kV/cm},\ g_{\min} \approx 29\ \text{kV/cm}}$
:::remember **g_max = V/(r ln(R/r)) at the core; ÷ R/r at the sheath.**
```

## Most economical conductor size

For a given voltage $V$ and a safe maximum stress $g_{\max}$, we want the **smallest overall size** (sheath radius $R$), because that needs the least insulation and the smallest sheath.

![Overall radius R against core radius r for a fixed voltage and safe stress: too thin a core needs very thick insulation, too fat a core is big itself; the best is R = e r](fig:c-ps3-econ-size)

There is a tug of war:

- **Thin core:** the stress at its surface, $V/(r\ln(R/r))$, is very high, so we need a lot of insulation to bring it down. $R$ is large.
- **Fat core:** the stress is easy to handle, but the core itself is already big. $R$ is large again.

So somewhere in between, $R$ is smallest. Solve the stress formula for $R$: $\ln(R/r) = \dfrac{V}{r\,g_{\max}}$, so $\ln R = \ln r + \dfrac{V}{r\,g_{\max}}$. Set its slope to zero:

$$\frac{d(\ln R)}{dr} = \frac{1}{r} - \frac{V}{r^2 g_{\max}} = 0 \quad\Rightarrow\quad r = \frac{V}{g_{\max}}$$

and then $\ln(R/r) = 1$, so $R = e\,r$.

```formula
- From $g_{\max} = \dfrac{V}{r\ln(R/r)}$: $R = r\,e^{V/(r\,g_{\max})}$. This is smallest when $\ln\dfrac{R}{r} = 1$, i.e. $\dfrac{R}{r} = e = 2.718$.
- Then $r = \dfrac{V}{g_{\max}}$: conductor diameter $d = \dfrac{2V}{g_{\max}}$, sheath (overall) diameter $D = e\,d = 2.718\,d$.
- Insulation thickness $= R - r = 1.718\,r$.
- If $d$ worked out this way is too small to carry the current, a bigger conductor is used (current rating comes first).
```

```example Worked example 3: economical size
Find the most economical conductor diameter and sheath diameter for a single-core cable working at 50 kV, if the dielectric strength of the insulation is 40 kV/cm (both taken as the same kind of value, here rms).
:::given $\given{V = 50\ \text{kV}},\ \given{g_{\max} = 40\ \text{kV/cm}}$
:::find $d$, $D$
:::idea A thin core crowds the field, a thick one leaves little insulation. The best is in between.
:::step Economical condition $R/r = e$ gives $d = 2V/g_{\max}$.
$d = \dfrac{2 \times 50}{40} = 2.5\ \text{cm}$
:::step Sheath diameter.
$D = e \times 2.5 = 6.8\ \text{cm}$
:::answer $\ans{d = 2.5\ \text{cm},\ D = 2.5e \approx 6.8\ \text{cm}}$
:::remember **R/r = e, r = V/g_max.**
```

```watchout
- Use $V$ and $g_{\max}$ of the **same kind**: both rms or both peak. If the question gives a working voltage and a dielectric strength without saying, use them as given.
- Stress is largest at the **core**, not at the sheath. That is why the insulation next to the core is most likely to fail.
- $\ln(R/r)$ uses radii (or the ratio of diameters, which is the same); $R$ is the sheath's **inner** radius.
```

## Summary of this topic

- Gauss: $g = q/(2\pi\varepsilon x)$; add it up across the insulation for $V$; $C = q/V$.
- $C = \dfrac{2\pi\varepsilon l}{\ln(R/r)}$; $I_c = \omega CV$.
- $g = \dfrac{V}{x\ln(R/r)}$; largest at the core, $g_{\max}/g_{\min} = R/r$.
- Economical size: $R/r = e$, $d = 2V/g_{\max}$, $D = ed$.

## How the exam asks it

```remember
- $C = \dfrac{2\pi\varepsilon_0\varepsilon_r}{\ln(R/r)}$ per metre.
- Stress $g = \dfrac{V}{x\ln(R/r)}$: highest at the **conductor surface**, lowest at the sheath.
- Most economical size: $\ln(R/r) = 1$, so $R/r = e = 2.718$.
```

**Typical GATE-style question:** *"In a single-core cable, the dielectric stress is maximum at…"* **The surface of the conductor.**
