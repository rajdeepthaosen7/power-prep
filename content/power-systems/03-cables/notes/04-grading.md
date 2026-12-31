## Why grading is needed

In a plain cable the stress is high near the core and low near the sheath. The insulation near the sheath is hardly used, while the insulation near the core decides the thickness. **Grading** makes the stress more even, so a thinner cable (or a higher voltage) is possible.

Picture a team where one person carries most of the load while the others stroll. The team can only go as fast as that one tired person allows. In a cable the insulation next to the core is that person: it sets the limit, while the outer insulation is barely stressed (lesson 3: $g_{\max}/g_{\min} = R/r$). Grading shares the load out.

There are two methods: **capacitance grading** and **intersheath grading**.

## Capacitance grading

```definition
The insulation is made of layers of different permittivity, with the **highest permittivity next to the core** and lower permittivity outwards ($\varepsilon_1 > \varepsilon_2 > \varepsilon_3$).
```

**Why it works.** The flux density $D = q/(2\pi x)$ depends only on the charge and the radius; it does not care what material it passes through. The stress is $g = D/\varepsilon$. So in a layer of **high** $\varepsilon$ the same flux makes **less** stress. Put the high-$\varepsilon$ material where the flux is most crowded, next to the core, and the peak comes down there.

**The equal-peak rule.** In each layer the stress is highest at its inner radius (smallest $x$). For layer 1 (from $r$) and layer 2 (from $r_1$):

$$g_{1,\max} = \frac{q}{2\pi\varepsilon_1 r}, \qquad g_{2,\max} = \frac{q}{2\pi\varepsilon_2 r_1}$$

Making these equal gives $\varepsilon_1 r = \varepsilon_2 r_1$. Each layer then reaches the same safe peak, so every layer works hard.

![Stress across the insulation: ungraded falls steadily from the core; with two graded layers the stress jumps back up to the same peak at r1, so the area under the curve (the voltage carried) is larger](fig:c-ps3-grading-stress)

The area under the stress curve is the voltage, because voltage is stress added up across the thickness. The graded curve has the same peak but more area: **the same cable now carries more voltage**.

```formula
- In a layer of permittivity $\varepsilon$, $g = \dfrac{q}{2\pi\varepsilon x}$. So a larger $\varepsilon$ near the core brings the stress down there.
- Ideal: $\varepsilon \propto 1/x$ gives a perfectly uniform stress (not possible in practice).
- For the same maximum stress in every layer: $\varepsilon_1 r = \varepsilon_2 r_1 = \varepsilon_3 r_2$, where $r_1, r_2$ are the inner radii of layers 2 and 3.
- The potential difference across each layer: $V_k = g_{\max}\,r_{k-1}\ln\dfrac{r_k}{r_{k-1}}$; the total working voltage is the sum.
```

```example Worked example 2: how much more voltage grading buys
:::given
Core radius 1 cm, sheath radius 2.5 cm, safe peak stress 60 kV/cm. Graded cable: inner layer $\varepsilon_r = 5$ up to 1.25 cm, outer layer $\varepsilon_r = 4$ (from example 1). Ungraded cable: one material, same size. Take $\ln 1.25 = 0.223$, $\ln 2 = 0.693$, $\ln 2.5 = 0.916$.
:::find
Safe working voltage of each.
:::idea In a plain cable only the innermost layer works hard. Grading lets the outer ones work too.
:::step Ungraded: $V = g_{\max}\,r\ln(R/r)$
$60 \times 1 \times 0.916 = 55.0$ kV
:::step Graded, layer 1: peak 60 at $r = 1$
$V_1 = 60 \times 1 \times \ln 1.25 = 13.4$ kV
:::step Graded, layer 2: peak 60 at $r_1 = 1.25$
$V_2 = 60 \times 1.25 \times \ln 2 = 52.0$ kV
:::step Add the layers
$13.4 + 52.0 = 65.4$ kV
:::answer
Grading raises the safe voltage from **55 kV** to about **65 kV**, nearly 19% more, from the same size of cable.
:::more **A relay team:** when the first runner gets tired, a fresh one takes over at the right place.

**Wrong turns**
- ln(2.5/1) in the second layer: it begins at 1.25: ln 2 ✓.
- ε put into V = g·r·ln: not needed once the peak stress is given for each layer.
- 65.4 as rms: 60 was a peak: rms 46 kV.

**Why does it work?** After 1.25 cm the stress in the first material has fallen to 48. The new material with smaller ε lets it jump up to 60 again: a saw-tooth instead of a falling curve. The area under the curve (= voltage) grows.

**With three layers:** still more area: an infinite number of layers would give constant stress: $V = g(R - r) = 90$ kV: the upper limit. Two layers reached 65.

**Why is it rare?** Few materials with different ε, equal strength and long life; the layers slide with heat. In XLPE cables one uses a single, very clean material.
:::remember **V = Σ g·r·ln: each layer from its own inner radius.**
```

## Intersheath grading

```definition
One kind of insulation is used, but thin **metallic intersheaths** are placed inside it. Each intersheath is held at a fixed potential (from taps on a transformer) between the core voltage and zero, so each layer carries only part of the voltage.
```

![Intersheath grading: metal intersheaths held at 2V/3 and V/3 split the insulation into layers that each carry only part of the voltage](fig:c-ps3-intersheath)

**Why it works.** Each intersheath is a metal cylinder held at a fixed voltage, so it acts as the "sheath" for the layer inside it and the "core" for the layer outside it. Each layer is then a small cable of its own, carrying only its share of the voltage. Its stress formula starts afresh at its own inner radius: $g = V_k / (r_{k-1}\ln(r_k/r_{k-1}))$. By choosing the intersheath voltages, the peak in every layer can be made equal.

```example Worked example 3: one intersheath
:::given
A 66 kV cable (core to sheath) has core radius 1 cm and sheath radius 2.5 cm. One intersheath is placed at 1.5 cm. Take $\ln 1.5 = 0.405$ and $\ln(2.5/1.5) = 0.511$.
:::find
The voltage to hold the intersheath at, so the two layers have equal peak stress, and that peak.
:::idea A thin metal tube held at a chosen voltage makes both layers bear equally.
:::step Peak in each layer: $V_a / (1 \times 0.405)$ and $V_b / (1.5 \times 0.511)$
Equal peaks mean $V_a / 0.405 = V_b / 0.766$
:::step With $V_a + V_b = 66$
$V_a = 66 \times \dfrac{0.405}{0.405 + 0.766} = 22.8$ kV, $V_b = 43.2$ kV
:::step Peak stress
$22.8 / 0.405 = 56.3$ kV/cm
:::answer
The intersheath is held at **43.2 kV** (66 − 22.8). The peak stress falls from **72 kV/cm** (ungraded, lesson 3 example 2) to about **56 kV/cm**.
:::more **A stair landing:** instead of one steep flight two easier ones.

**Wrong turns**
- 33/33: equal **voltages**: then the peaks are 81 and 43 kV/cm: worse than without: the inner layer is the narrow one and must get less.
- ln(2.5) in the outer layer.

**Where should the landing be?** The best place gives a still lower peak: $V = g(r\ln\frac{r_1}{r} + r_1\ln\frac{R}{r_1})$: here 1.171 g. At $r_1 = 1.6$: 0.470 + 0.714 = 1.184: 55.7: hardly better: the place is not critical.

**How is it held at 43.2 kV?** By a tap on the transformer. It carries charging current: a thin tube may get hot or be damaged: therefore rarely built. In exams it lives on.

**Compare:** capacitance grading: different materials, no extra supply. Intersheath: one material, extra supply. This table is a two-mark question.

**Check:** outer peak: 43.2/0.766 = 56.4 ✓.
:::remember **V_a/(r ln) = V_b/(r₁ ln), V_a + V_b = V.**
```

```remember
- With intersheaths, the stress pattern restarts in each layer: the maximum stress in each layer is at its inner surface.
- Drawbacks: the intersheaths carry charging currents and can be damaged while laying; keeping each at the right potential is costly. So intersheath grading is rarely used in practice.
- Drawbacks of capacitance grading: few materials with suitable and stable $\varepsilon_r$.
- Modern high-voltage cables rely on pressure (oil or gas) and better insulation (XLPE) instead of grading.
```

```example Worked example 1: two-layer capacitance grading
A cable has a core of radius 1 cm and two insulation layers: inner $\varepsilon_r = 5$, outer $\varepsilon_r = 4$. The maximum stress must be the same in both layers. Find the radius where the outer layer starts.
:::given $\given{r = 1\ \text{cm}},\ \given{\varepsilon_1 = 5},\ \given{\varepsilon_2 = 4}$
:::find $r_1$
:::idea The high ε goes inside, where the field crowds.
:::step Equal maximum stress: $\varepsilon_1 r = \varepsilon_2 r_1$.
$5 \times 1 = 4 \times r_1$
:::answer $\ans{r_1 = 1.25\ \text{cm}}$
:::more **Where does $\varepsilon r$ come from?** At the border the flux density is the same: $D = \dfrac{\lambda}{2\pi r}$; stress = D/ε: so $g = \dfrac{\lambda}{2\pi\varepsilon r}$: equal peaks: εr equal ✓.

**Wrong turns**
- $4\times1 = 5r_1$: 0.8 cm: inside the core: impossible: a good warning sign.
- The better insulator (small ε) inside: just wrong: there the stress would be highest.

**If the safe stresses differ:** $\varepsilon_1g_1r = \varepsilon_2g_2r_1$: usual next form in State papers: put the product εg largest **inside**.

**Three layers with ε = 5, 4, 3:** $r_1 = 1.25$, $r_2 = \dfrac53 = 1.67$ cm: always relative to the first product 5.

**Voltage then?** Example 1 ✓.

**With dc** the resistivity decides the stress, not ε: capacitance grading does nothing. And as ρ changes with temperature, a warm core moves the peak stress outwards to the sheath: a known oddity of HVDC cables.
:::remember **ε₁r = ε₂r₁ (same safe stress).**
```

```watchout
- In capacitance grading the **highest** permittivity goes **next to the core**.
- Grading evens out the stress; it does not reduce the capacitance or the charging current.
- In an intersheath cable the voltage given in the question is usually to be **shared** between the layers; each intersheath's voltage to earth is the sum of the layers outside it.
```

## Summary of this topic

- Grading evens the stress so the insulation is used better: the same peak with more area under the stress curve means more voltage.
- $D = q/2\pi x$ in every layer, $g = D/\varepsilon$, so high $\varepsilon$ goes where $D$ is crowded.
- Capacitance grading: layers with $\varepsilon$ falling outwards; equal $g_{\max}$ needs $\varepsilon_1 r = \varepsilon_2 r_1 = \ldots$
- Intersheath grading: metal intersheaths at set potentials; costly, rarely used.

## How the exam asks it

```remember
- Grading makes the stress more even, so a thinner cable can carry the same voltage.
- Capacitance grading: higher permittivity near the core.
- Intersheath grading: metal sheaths kept at set voltages.
```

**Typical GATE-style question:** *"In capacitance grading, the material with the highest permittivity is placed…"* **Nearest the conductor.**
