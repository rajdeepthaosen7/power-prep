## Why grading is needed

In a plain cable the stress is high near the core and low near the sheath. The insulation near the sheath is hardly used, while the insulation near the core decides the thickness. **Grading** makes the stress more even, so a thinner cable (or a higher voltage) is possible.

There are two methods: **capacitance grading** and **intersheath grading**.

## Capacitance grading

```definition
The insulation is made of layers of different permittivity, with the **highest permittivity next to the core** and lower permittivity outwards ($\varepsilon_1 > \varepsilon_2 > \varepsilon_3$).
```

```formula
- In a layer of permittivity $\varepsilon$, $g = \dfrac{q}{2\pi\varepsilon x}$. So a larger $\varepsilon$ near the core brings the stress down there.
- Ideal: $\varepsilon \propto 1/x$ gives a perfectly uniform stress (not possible in practice).
- For the same maximum stress in every layer: $\varepsilon_1 r = \varepsilon_2 r_1 = \varepsilon_3 r_2$, where $r_1, r_2$ are the inner radii of layers 2 and 3.
- The potential difference across each layer: $V_k = g_{\max}\,r_{k-1}\ln\dfrac{r_k}{r_{k-1}}$; the total working voltage is the sum.
```

## Intersheath grading

```definition
One kind of insulation is used, but thin **metallic intersheaths** are placed inside it. Each intersheath is held at a fixed potential (from taps on a transformer) between the core voltage and zero, so each layer carries only part of the voltage.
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
:::step Equal maximum stress: $\varepsilon_1 r = \varepsilon_2 r_1$.
$5 \times 1 = 4 \times r_1$
:::answer $\ans{r_1 = 1.25\ \text{cm}}$
```

```watchout
- In capacitance grading the **highest** permittivity goes **next to the core**.
- Grading evens out the stress; it does not reduce the capacitance or the charging current.
```

## Summary of this topic

- Grading evens the stress so the insulation is used better.
- Capacitance grading: layers with $\varepsilon$ falling outwards; equal $g_{\max}$ needs $\varepsilon_1 r = \varepsilon_2 r_1 = \ldots$
- Intersheath grading: metal intersheaths at set potentials; costly, rarely used.

## How the exam asks it

```remember
- Grading makes the stress more even, so a thinner cable can carry the same voltage.
- Capacitance grading: higher permittivity near the core.
- Intersheath grading: metal sheaths kept at set voltages.
```

**Typical GATE-style question:** *"In capacitance grading, the material with the highest permittivity is placed…"* **Nearest the conductor.**
