## What corona is

Air is normally an insulator. Near the surface of a high-voltage conductor the electric field is strongest. When this surface field goes above the breakdown strength of air (about **30 kV/cm peak, or 21.1 kV/cm rms**, at normal temperature and pressure), the air around the conductor becomes **ionised** and partly conducting. This is **corona**.

```remember
Signs of corona:
- a faint **violet glow** round the conductors (seen at night);
- a **hissing** (buzzing) sound;
- smell of **ozone**;
- **power loss**, and a non-sinusoidal charging current (rich in third harmonics);
- **radio and TV interference** (radio influence voltage, RIV), and interference with nearby telephone lines.
```

## Critical voltages

```formula
- **Critical disruptive voltage** (corona just starts; no glow yet): $V_d = m_0\,g_0\,\delta\,r\ln\dfrac{d}{r}$ kV (rms, to neutral)
  - $g_0 = 21.1$ kV/cm rms (breakdown strength of air), $r$ = conductor radius (cm), $d$ = spacing (cm);
  - $m_0$ = irregularity factor: 1 for a polished smooth wire, about 0.8–0.87 for stranded conductors;
  - $\delta$ = air density factor $= \dfrac{3.92\,b}{273 + t}$ ($b$ = pressure in cm of mercury, $t$ in °C); $\delta = 1$ at 25 °C and 76 cm.
- **Visual critical voltage** (the glow appears): $V_v = m_v\,g_0\,\delta\,r\left(1 + \dfrac{0.3}{\sqrt{\delta r}}\right)\ln\dfrac{d}{r}$, a little higher than $V_d$.
- **Peek's formula** for the power loss (fair weather):
  $$P = \frac{242.2}{\delta}(f + 25)\sqrt{\frac{r}{d}}\,(V - V_d)^2 \times 10^{-5}\ \text{kW/km/phase}$$
  So the loss is proportional to $(f + 25)$ and to $(V - V_d)^2$.
```

```example Worked example 1: corona loss at another frequency
A line has a corona loss of 1 kW/km per phase at 50 Hz. Find the loss at 60 Hz, all else the same.
:::given $\given{P_{50} = 1\ \text{kW/km/phase}}$
:::find $P_{60}$
:::step Peek: loss $\propto (f + 25)$.
$\dfrac{P_{60}}{P_{50}} = \dfrac{60 + 25}{50 + 25} = \dfrac{85}{75}$
:::step Multiply.
$P_{60} = 1 \times 1.133$
:::answer $\ans{P_{60} \approx 1.13\ \text{kW/km per phase}}$
```

```example Worked example 2: critical disruptive voltage
A three-phase line has conductors of radius 1 cm placed 100 cm apart (equilateral). Take $m_0 = 0.9$, $\delta = 1$ and $\ln 100 = 4.6$. Find the critical disruptive line voltage.
:::given $\given{r = 1\ \text{cm}},\ \given{d = 100\ \text{cm}},\ \given{m_0 = 0.9},\ \given{\delta = 1}$
:::find $V_d$ (line value)
:::step Phase value.
$V_d = 0.9 \times 21.1 \times 1 \times 1 \times \ln 100 = 18.99 \times 4.6 \approx 87.4\ \text{kV}$
:::step Line value $= \sqrt3 \times$ phase value.
$\sqrt3 \times 87.4 \approx 151\ \text{kV}$
:::answer $\ans{V_{d,\text{line}} \approx 151\ \text{kV}}$
```

```remember
- For a fixed spacing $d$, $V_d \propto r\ln(d/r)$. It is largest when $\ln(d/r) = 1$, i.e. **$r = d/e$**.
```

## Factors that affect corona

```formula
| Factor | Effect |
|---|---|
| **Line voltage** | the main cause; no corona below $V_d$, and loss rises as $(V - V_d)^2$ |
| **Conductor size** | larger radius → lower surface gradient → less corona |
| **Spacing** | larger spacing → less corona (but only through $\ln(d/r)$) |
| **Surface condition** | rough, dirty or stranded surface (low $m_0$) → more corona |
| **Atmosphere** | low air density (hills, high temperature) → more corona; rain, fog, snow, smoke → more corona |
| **Frequency and waveform** | loss rises with frequency $(f + 25)$; peaky waveforms raise it |
| **Position** | in a flat (horizontal) arrangement the **middle conductor** has the highest gradient and the most corona |
```

```remember
- The **current** in the conductor (the load) does **not** affect corona; corona depends on **voltage**, not current.
- The **length** of the conductor does not change whether corona starts (it only scales the total loss).
- **Height** above ground has a small effect (it changes the field slightly).
```

## Good and bad effects

```remember
- **Bad**: power loss; ozone corrodes the conductor; radio/TV and telephone interference; non-sinusoidal current and voltage drop.
- **Good**: corona makes the air around the conductor conduct, which increases the effective conductor size and lowers the stress between conductors; it **attenuates (reduces) lightning and switching surges** travelling along the line, acting like a safety valve.
```

## Ways to reduce corona

```remember
- Use **larger-diameter conductors**: ACSR, hollow conductors (more radius for the same metal).
- Use **bundled conductors**: two, three or four sub-conductors per phase. The bundle behaves like one conductor of much larger radius.
- Increase the **spacing** between conductors (limited by tower cost).
- Keep the surfaces **smooth**; avoid sharp points on hardware; fit **corona (grading) rings** at the line end of insulator strings.
```

```formula
| Advantages of bundled conductors |
|---|
| lower surface voltage gradient → **less corona loss and less radio interference** |
| **lower inductive reactance, higher capacitance** (larger GMR) |
| **lower surge impedance** → higher surge impedance loading, more power can be sent |
| **more current-carrying capacity** than one conductor of the same total area (less skin effect, better cooling) |
```

```watchout
- Bundling **reduces** the voltage gradient; an option saying "increased voltage gradient" is not an advantage.
- Corona loss is **more** in hilly areas (thin air), not less.
- Rain **increases** corona loss.
- Bundled conductors are used mainly to **reduce corona**, not to reduce sag or increase mechanical strength.
```

## Summary of this topic

- Corona = ionisation of air near a conductor when the surface field exceeds about 21.1 kV/cm rms.
- $V_d = m_0g_0\delta r\ln(d/r)$; max at $r = d/e$; loss $\propto (f + 25)(V - V_d)^2$.
- More corona: higher voltage, thinner conductor, rough surface, thin or wet air, middle conductor.
- Remedies: bigger diameter, hollow, bundled conductors, more spacing, smooth hardware.

## How the exam asks it

```remember
- Corona: air around the conductor ionises, giving a violet glow, hissing, ozone and loss.
- Disruptive critical voltage $V_c = m_0 g_0 \delta r \ln(d/r)$; visual critical voltage is higher.
- Peek's loss $\propto (f + 25)\sqrt{r/d}\,(V - V_c)^2$.
- Reduce corona with a **larger diameter** or **bundled conductors**; more in bad weather and at high altitude (low air density).
```

**Typical GATE-style question:** *"Bundled conductors are used in EHV lines mainly to…"* **Reduce corona** (and line reactance).
