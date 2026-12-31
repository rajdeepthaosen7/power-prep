By now we can measure almost anything electrical. But a power station also needs to know the temperature of a bearing, the pressure in a pipe, the bending of a beam and the position of a valve. Building a new kind of meter for each would be endless. The better idea: **turn everything into a voltage or a resistance first**, and then use the meters and bridges we already have. The part that does the turning is a **transducer**.

## What is a transducer?

A transducer changes a physical quantity into an electrical signal. For each one in this lesson, ask three questions: what goes in, what comes out, and **why** does the one change the other?

One division comes first. Squeeze a gas-lighter crystal and it gives a spark all by itself. It makes its own voltage: it is **active**. A strain gauge only changes its **resistance**. Leave it on the table and nothing happens; you must send a current through it to notice the change. It is **passive**.

```definition
- **Active** (makes its own voltage): **thermocouple, piezoelectric crystal, tachogenerator, solar (photovoltaic) cell**.
- **Passive** (needs a supply; its R, L or C changes): **strain gauge, RTD, thermistor, LVDT, capacitive transducer**.
- **Primary and secondary**: the first one feels, the second one converts. A Bourdon tube bends with pressure (primary) and moves the core of an LVDT (secondary).
```

## Strain gauge

Pull a rubber band: it gets longer **and** thinner. A metal wire does the same, only by an amount too small to see. A longer, thinner wire has more resistance, because $R = \rho l/A$. So glue a fine wire onto a beam. When the beam stretches, the wire stretches with it, and its resistance tells you how much.

![Strain gauge](fig:me6-gauge)

**Strain** is stretch divided by length, $\varepsilon = \Delta l/l$. The **gauge factor** says how strongly the resistance answers.

Where does its value come from? When the wire is 1 % longer, that alone gives 1 % more resistance: the "1" in the formula. It also gets thinner on both sides, which gives $2\nu$ more ($\nu$ is Poisson's ratio, about 0.3 for metals). The total is about 1.6, and a small change of the metal's own resistivity brings it to about **2**. In a semiconductor the resistivity changes far more, so $G$ is 100 or higher, but it also changes with temperature.

```formula
$$G = \frac{\Delta R/R}{\varepsilon} = 1 + 2\nu + \frac{\Delta\rho/\rho}{\varepsilon}, \qquad \Delta R = G\,R\,\varepsilon$$
Metal gauges: $G \approx 2$. Semiconductor gauges: 100 to 200.
```

```example Change of resistance
:::given
$G = 2$, $R = 120$ Ω, strain $\varepsilon = 10^{-6}$.
:::find
$\Delta R$.
:::idea A wire that is stretched gets longer and thinner, so its resistance grows a very little.
:::step $\Delta R = GR\varepsilon = 2\times120\times10^{-6}$
$2.4\times10^{-4}$ Ω
:::answer
**$\Delta R = 24\times10^{-5}$ Ω**, tiny, so a **Wheatstone bridge** is used, with a dummy gauge for temperature compensation.
:::more **A rubber band pulled by a hair's breadth:** longer and thinner, both raise the resistance.

**Wrong turns**
- 120 · 10⁻⁶ = 1.2 · 10⁻⁴: gauge factor forgotten.
- ε and stress mixed: stress = E · ε first divided by E ✓.
- ΔR/R given as ΔR.

**Where does G = 2 come from?** G = 1 + 2ν: length gives 1, thinning 2 · 0.3 = 0.6: 1.6; the rest is a change of the material itself ✓. Semiconductor gauges: 100 to 200: far more sensitive, but temperature disturbs them.

**How small is it?** 0.00024 in 120: a normal ohmmeter is blind; a bridge at 5 V gives V · Gε/4 = 2.5 µV ✓: instrumentation amplifier.

**Bridge outputs**

| active gauges | output |
|---|---|
| 1 | V G ε/4 |
| 2 | V G ε/2 |
| 4 | V G ε |

✓ the likely follow-up.

**Dummy gauge:** same temperature, no strain: in the neighbour arm: heat cancels ✓.

**With real load:** steel at 100 MPa: ε = 5 · 10⁻⁴: ΔR = 0.12 Ω.
:::remember **ΔR/R = G·ε.**
```

How can anyone notice 0.00024 Ω in 120 Ω? Not with an ohmmeter. Put the gauge in one arm of a **Wheatstone bridge** that is balanced with no load. Then only the **change** shows up: $\Delta V \approx \dfrac{E}{4}\cdot\dfrac{\Delta R}{R}$ (chapter 2).

One trap is left. The gauge also gets warmer and changes its resistance for the wrong reason. So a second, equal gauge that is **not** stretched, a **dummy gauge**, is put in the next arm. Both warm up equally, and the bridge does not see it.

```remember
Strain gauge → resistance change → **Wheatstone bridge**, with a **dummy gauge** against temperature. Metal: $G \approx 2$.
```

## LVDT (linear variable differential transformer)

Now measure a **movement** of a millimetre or less, without friction. The idea: a transformer whose coupling you can change by moving its core.

![LVDT](fig:me6-lvdt)

A primary coil in the middle is fed with ac. On its two sides sit two equal secondaries. A soft-iron core slides inside, touching nothing.

- Core in the **centre**: both secondaries get equal flux, so $V_1 = V_2$. They are joined **in series opposition**, so the output is zero. This is the **null** position.
- Core moved **left**: secondary 1 gets more, secondary 2 gets less. The output $V_1 - V_2$ grows in proportion to the movement.
- Core moved **right**: the same size, but now $V_2$ is bigger, so the output is turned by **180°**.

So the **size** tells how far, and the **phase** tells which way. Nothing rubs, so it lasts for years and notices the smallest movement. It measures displacement directly, and force or pressure when these move a spring or a diaphragm first.

```remember
**LVDT**: measures **linear displacement**. Two secondaries in **series opposition**; their voltages **vary unequally** with the core's position. Null at the centre; phase flips by 180° through the null. No friction, high resolution.
```

```example Sensitivity of an LVDT with an amplifier (APSC)
An LVDT gives 2 mV for a movement of 1 mm. Its output goes through an amplifier of gain 500 to a 0–2 V voltmeter. Find the sensitivity.
:::given $\given{2}$ mV for $\given{1}$ mm, gain $\given{500}$
:::find sensitivity in V/mm
:::idea Simply go through the chain: movement → mV → times gain → volts.
:::step Voltage after the amplifier.
$2 \times 500 = 1000$ mV $= 1$ V
:::step Per millimetre.
$1/1 = 1$ V/mm
:::answer $\ans{1\ \text{V/mm}}$
The LVDT alone gives 2 mV/mm, but that is not among the options. AEGCL 2023 and Forest Ranger 2025 both mean the whole chain. The 2 V meter can then show up to 2 mm.
:::more **A whisper passed on through a microphone:** movement speaks in millivolts, the amplifier in volts.

**Wrong turns**
- 2 mV/mm: only the first link ✓.
- 500 V/mm.
- 2 V/1 mm: full scale of the meter taken as the output.

**With a scale:** 2 V on 100 divisions: 1 V = 50 divisions per mm ✓: if one can read a fifth of a division: resolution 1/250 mm = 4 µm: the usual next part.

**How does an LVDT work?** One primary, two secondaries wound against each other: iron core in the middle: equal and opposite: 0; moved: difference grows straight with the way ✓.

**Which side?** Size tells how far, **phase** tells the direction: phase-sensitive detector ✓ MCQ.

**Good:** no friction, endless resolution, robust. **Bad:** needs AC (50 Hz to 20 kHz), stray fields, small residual voltage at zero ✓.

**Rule for chains:** sensitivities multiply, errors (small, in percent) add ✓.

**Neighbours:** potentiometer (contact), strain gauge (tiny ways), piezo (only changing forces).
:::remember **Sensitivities in a chain multiply.**
```

## Temperature transducers

Three sensors, three different ideas.

![Three temperature sensors](fig:me6-temp)

**RTD (resistance temperature detector).** A metal's resistance rises with temperature, as we saw with the PMMC's copper coil. There it was a nuisance; here it is the signal. **Platinum** is used because its line is almost straight and it does not corrode. It is accurate, but the change is small, about 0.4 % per °C.

**Thermistor.** In a semiconductor, heat frees more carriers, so the resistance **falls**, and it falls fast. It is very sensitive, but its curve is far from straight, and its range is small.

**Thermocouple.** Join two different metals and heat the joint. A small voltage appears that depends on the temperature **difference** between the hot joint and the cold end (the **Seebeck effect**). It needs no supply. It is tiny, tough, and works up to about 1800 °C. Because it feels a difference, the cold end's temperature must be known or corrected for.

```remember
| Sensor | With heat | Good | Weak point |
|---|---|---|---|
| **RTD** (platinum) | R rises, $R_T = R_0(1 + \alpha T)$ | most accurate, linear | small change, slow |
| **Thermistor** | R **falls** (NTC) | most sensitive | not linear, small range |
| **Thermocouple** | makes a voltage (Seebeck) | widest range, **active** | small voltage, cold junction |
```

## Other transducers

- **Piezoelectric crystal** (quartz). Squeeze it and charge appears on its faces. The charge leaks away in a moment, so it is good only for **changing** force, pressure and vibration, never for a steady load.
- **Capacitive.** $C = \varepsilon A/d$. Move a plate or change what is between the plates, and $C$ changes: displacement, liquid level, humidity. At the edges the field bulges out (**fringing**) and spoils the straight line; a **guard ring** round the plate cures it.
- **Hall effect.** Send a current through a thin strip in a magnetic field, and a voltage appears across its width. It measures the field $B$, and so a dc or ac current without cutting the wire (clamp meter).
- **Light sensors.** LDR: resistance falls in light (passive). Solar cell: gives a voltage (active).
- **Tachogenerator.** A tiny generator on a shaft: voltage ∝ speed (active).

```remember
Piezoelectric: **active**, only **dynamic** (changing) force. Capacitive: fringing is reduced by a **guard ring**. Hall: magnetic field and current.
```

## How the exam asks it

- $\Delta R = GR\varepsilon$: $2 \times 120 \times 10^{-6} = 24\times10^{-5}$ Ω.
- LVDT: displacement; secondary voltages vary unequally; null at the centre.
- Active: thermocouple, piezoelectric, tachogenerator, solar cell.
- LVDT with amplifier: 2 mV × 500 = 1 V for 1 mm.

**Typical GATE-style question:** An LVDT is used to measure (A) temperature (B) linear displacement (C) pressure directly (D) flow. Answer: (B)
