Every measurement of something that isn't electrical starts with a transducer: a part that turns pressure, strain, movement or heat into a voltage or a change of resistance that a meter can read. Learn each one as a pair (what goes in, what comes out) and whether it needs a supply. That pairing is exactly what the exam asks.

## What is a transducer?

```definition
**Transducer:** a device that converts a physical quantity (displacement, force, temperature, pressure …) into an electrical signal.
- **Active (self-generating):** produces its own voltage — thermocouple, piezoelectric, tachogenerator, photovoltaic cell.
- **Passive:** needs an external supply; changes R, L or C — strain gauge, RTD, thermistor, LVDT, capacitive transducer.
- **Primary / secondary:** e.g. a Bourdon tube (primary) moves an LVDT core (secondary).
```

## Strain gauge

```formula
**Gauge factor:** $$G = \frac{\Delta R/R}{\Delta l/l} = \frac{\Delta R/R}{\varepsilon} = 1 + 2\nu + \frac{\Delta\rho/\rho}{\varepsilon}$$
($\nu$ = Poisson's ratio.) Metal wire/foil gauges: $G \approx 2$; semiconductor gauges: 100–150 (but very temperature-sensitive).
```

```example Change of resistance
:::given
$G = 2$, $R = 120$ Ω, strain $\varepsilon = 10^{-6}$.
:::find
$\Delta R$.
:::step $\Delta R = GR\varepsilon = 2\times120\times10^{-6}$
$2.4\times10^{-4}$ Ω
:::answer
**$\Delta R = 24\times10^{-5}$ Ω** — tiny, so a **Wheatstone bridge** is used, with a dummy gauge for temperature compensation.
```

## LVDT (linear variable differential transformer)

One primary and two identical secondaries on a former; a soft-iron core moves inside.

```remember
- Secondaries are connected in **series opposition**: output $= V_{s1} - V_{s2}$.
- Core at the centre (null): equal secondary voltages → output zero.
- Core moves one way: one secondary voltage rises, the other falls (they **vary unequally**) → output proportional to displacement; **phase** shows the direction (flips 180° through the null).
- Linear over a range; frictionless; high resolution; used for displacement (and via springs, force/pressure).
- Sensitivity in mV per mm (per volt of excitation).
```

![LVDT output against core position: size tells the distance, phase tells the direction](fig:me6-lvdt)

## Temperature transducers

| Sensor | Principle | Notes |
|---|---|---|
| **RTD** (platinum) | resistance rises with temperature, $R_T = R_0(1 + \alpha T)$ | very linear, accurate, −200 to 650 °C |
| **Thermistor** | semiconductor, resistance usually **falls** with temperature (NTC) | very sensitive, non-linear, small range |
| **Thermocouple** | **Seebeck effect**: two different metals, emf ∝ temperature difference between junctions | wide range (up to ~1800 °C), needs cold-junction compensation, active |

```remember
**Thermocouple instruments** (heater + thermocouple + PMMC) read the **true rms** of current at **high frequencies** — used for small RF currents.
```

## Other transducers

- **Piezoelectric** (quartz, Rochelle salt): charge when stressed → **dynamic** force, pressure, acceleration (not static).
- **Capacitive:** $C = \varepsilon A/d$; change $d$, $A$ or $\varepsilon$ → displacement, level, humidity.
- **Hall effect:** voltage across a current-carrying strip in a magnetic field → measures **B** and current (clamp meters).
- **Photo devices:** photoconductive (LDR), photovoltaic (solar cell), photodiode.
- **Tachogenerator:** speed → voltage.

## How the exam asks it

```remember
- **Active** (makes its own voltage): thermocouple, piezoelectric, tachogenerator, solar cell. **Passive**: strain gauge, RTD, thermistor, LVDT, capacitive.
- Gauge factor $G = (\Delta R/R)/\text{strain}$; about 2 for metal gauges.
- LVDT: displacement → ac voltage; null at centre; phase shows direction.
- Piezoelectric: dynamic only. Thermistor: large negative temperature coefficient.
```

**Typical GATE-style question:** An LVDT is used to measure (A) temperature (B) linear displacement (C) pressure directly (D) flow. Answer: (B)
