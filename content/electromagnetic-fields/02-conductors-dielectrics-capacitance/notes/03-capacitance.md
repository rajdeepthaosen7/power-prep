A capacitor is two conductors that hold equal and opposite charge, and its capacitance just says how much charge it holds per volt. Every formula here comes from the same three steps: assume a charge Q, find E with Gauss's law, then find the voltage between the plates. C = Q / V.

## Capacitance

```definition
**Capacitance** of two conductors carrying $+Q$ and $-Q$ with potential difference $V$:
$$C = \frac{Q}{V}$$
It depends only on the geometry and the dielectric, not on $Q$ or $V$.
**Method:** assume $Q$ → find $\vec E$ (Gauss) → find $V = -\int\vec E\cdot d\vec l$ → $C = Q/V$.
```

## Standard capacitors

```formula
| Geometry | Capacitance |
|---|---|
| Parallel plates (area $A$, gap $d$) | $C = \dfrac{\varepsilon A}{d}$ |
| Coaxial cable (radii $a < b$, length $L$) | $C = \dfrac{2\pi\varepsilon L}{\ln(b/a)}$ |
| Concentric spheres ($a < b$) | $C = \dfrac{4\pi\varepsilon ab}{b - a}$ |
| Isolated sphere (radius $a$) | $C = 4\pi\varepsilon a$ |
| Two-wire line (radius $a$, spacing $d \gg a$), per metre | $C = \dfrac{\pi\varepsilon}{\ln(d/a)}$ |
```

## Energy stored

```formula
$$W = \frac12CV^2 = \frac12QV = \frac{Q^2}{2C}$$
Energy density in the field: $w = \frac12\varepsilon E^2 = \frac12\vec D\cdot\vec E$ (J/m³).
```

```example Energy in a small capacitor
:::given
Plate area 100 mm², spacing 0.1 mm, air ($\varepsilon_0 = 8.85\times10^{-12}$ F/m), 100 V.
:::find
Stored energy.
:::idea Large plates and a small gap store more. Get everything into metres first.
:::step Convert units
$A = 10^{-4}$ m², $d = 10^{-4}$ m
:::step $C = \varepsilon_0A/d$
$8.85\times10^{-12}$ F
:::step $W = \frac12CV^2 = \frac12\times8.85\times10^{-12}\times100^2$
$4.425\times10^{-8}$ J
:::answer
**44.25 nJ.**
:::remember **C = εA/d, W = ½CV².** 1 mm² = 10⁻⁶ m².
```

## Capacitors with more than one dielectric

```remember
- Dielectric layers **stacked across the gap** (the field passes through one after the other): **series** capacitors. $D$ is the same in all layers, so $E$ is larger in the layer with smaller $\varepsilon$.
- Dielectrics **side by side** (each touching both plates): **parallel** capacitors; same $V$ and same $E$ in each.
```

```example Layered capacitor
:::given
Gap $d$: outer layers $\varepsilon_1$ (thickness $d/4$ each), middle slab $\varepsilon_2$ (thickness $d/2$). 10 V applied; 2 V across each outer layer.
:::find
$\varepsilon_1 : \varepsilon_2$.
:::idea The layers lie one behind the other, so the same D goes through all. The weaker material takes the larger field.
:::step Voltage across the middle slab
$10 - 2 - 2 = 6$ V
:::step Fields: $E_1 = 2/(d/4)$, $E_2 = 6/(d/2)$
$E_1 = 8/d$, $E_2 = 12/d$
:::step Same $D$: $\varepsilon_1E_1 = \varepsilon_2E_2$ → $\varepsilon_1/\varepsilon_2 = E_2/E_1$
$12/8 = 1.5$
:::answer
**$\varepsilon_1 : \varepsilon_2 = 3 : 2$.**
:::remember **ε₁E₁ = ε₂E₂, E = V/thickness.**
```

```example Coaxial capacitor with a sector replaced
:::given
Coaxial capacitor with $\varepsilon_{r1} = 2$; a quarter (90° sector, full length) is replaced by $\varepsilon_{r2}$; capacitance doubles.
:::find
$\varepsilon_{r2}$.
:::idea A slice of cake runs from the inner to the outer wire: such slices are in parallel. So average the ε by angle.
:::step Sectors are in parallel: $C \propto \frac34\varepsilon_{r1} + \frac14\varepsilon_{r2}$
$1.5 + \varepsilon_{r2}/4$
:::step Must equal twice the original ($2\times2$)
$1.5 + \varepsilon_{r2}/4 = 4$
:::step Solve
$\varepsilon_{r2} = 10$
:::answer
**$\varepsilon_{r2} = 10$.**
:::remember **Sectors: parallel. Rings: series.**
```

```example Half the gap filled
:::given
Air capacitor $C_0$ (gap $d$); half the **gap thickness** is filled with a dielectric of relative permittivity $\varepsilon_r$.
:::find
New capacitance.
:::idea Half the gap filled makes two layers in series. The empty half still limits, so it can never more than double.
:::step Two layers in series: $C_a = \dfrac{\varepsilon_0A}{d/2} = 2C_0$, $C_b = \dfrac{\varepsilon_r\varepsilon_0A}{d/2} = 2\varepsilon_rC_0$
series
:::step $C = \dfrac{C_aC_b}{C_a + C_b} = \dfrac{4\varepsilon_rC_0^2}{2C_0(1 + \varepsilon_r)}$
$\dfrac{2\varepsilon_rC_0}{1 + \varepsilon_r}$
:::answer
**$C = \dfrac{2\varepsilon_r}{1 + \varepsilon_r}C_0$** (between $C_0$ and $2C_0$).
:::remember **Gap filled = series, area filled = parallel.**
```

## How the exam asks it

```remember
- Parallel plate: $C = \varepsilon A/d$. Coaxial: $C = 2\pi\varepsilon L/\ln(b/a)$. Isolated sphere: $C = 4\pi\varepsilon_0 R$.
- Energy $W = \tfrac12 CV^2$; energy density $\tfrac12\varepsilon E^2$.
- Dielectrics side by side: capacitors in parallel; layered between the plates: in series.
```

**Typical GATE-style question:** If the plate separation of a parallel-plate capacitor is halved and its area doubled, its capacitance becomes (A) the same (B) double (C) four times (D) half. Answer: (C)
