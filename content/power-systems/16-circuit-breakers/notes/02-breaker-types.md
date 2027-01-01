## Classification

Circuit breakers are named after the **medium** in which the arc is put out. Note 01 showed what that medium has to do after a current zero: take heat out of the gap, remove or capture the charged particles, and then stand up to the restriking voltage. Each medium below does these jobs in its own way, and its strengths and weaknesses follow from that.

## 1. Oil circuit breakers (OCB)

The contacts sit in transformer oil. The arc's heat **decomposes the oil** and forms a gas bubble, mostly **hydrogen** (about 70 %). Hydrogen is the lightest gas, its molecules move fast, and so it carries heat away better than almost any other gas: it cools the arc. The gas pressure also pushes fresh, cool oil into the gap after current zero, and oil is a good insulator, so the gap regains strength quickly. In short, the arc makes its own extinguishing medium.

- **Bulk oil** breakers: a big tank full of oil; the oil also insulates live parts from the earthed tank.
- **Minimum oil** breakers: the oil only quenches the arc, inside a small chamber. Insulation from earth is done by porcelain instead, so far less oil is needed.

```watchout
Drawbacks of oil: fire risk, oil gets carbonised and must be replaced, not suitable for frequent operation.
```

The carbon comes from the same decomposition that makes the hydrogen, so every interruption leaves the oil a little dirtier and weaker.

## 2. Air-blast circuit breakers (ABCB)

A blast of high-pressure air (20–30 bar) blows the arc out and sweeps away ionised gas, replacing it with fresh air. Fast, no fire risk, suitable for **frequent operation** and EHV. Drawbacks: needs a compressor plant, noisy, and prone to **current chopping**. The chopping comes from its very strength: the blast de-ionises so hard that a small current is snuffed out before its natural zero (note 01).

## 3. SF$_6$ circuit breakers

Sulphur hexafluoride gas at a few bar.

```remember
Why SF$_6$ is excellent:
- **Electronegative:** it captures free electrons and forms heavy, slow negative ions, so the gap de-ionises very quickly.
- **Dielectric strength** about 2–3 times that of air at the same pressure.
- **Heat transfer:** high molecular weight (146) **and** low viscosity → excellent convective cooling.
- Non-flammable, chemically stable, no carbon.
- Used for 33 kV up to 765 kV and in **gas-insulated substations (GIS)**.
```

**Why "electronegative" matters.** An arc is kept alive mostly by **free electrons**, because they are light and quick: they carry most of the current and knock new electrons out of gas molecules (an avalanche). An SF$_6$ molecule grabs a free electron and holds on to it. The electron is now part of a heavy ion that moves thousands of times more slowly and cannot start an avalanche. It is like a goalkeeper catching every ball in play: the game (the arc) stops. The same property gives SF$_6$ its high dielectric strength, because avalanches find it hard to start.

```watchout
SF$_6$ liquefies at low temperature and high pressure (heaters may be needed), must be kept dry (moisture forms corrosive products), and is a strong greenhouse gas, so leaks must be avoided.
```

## 4. Vacuum circuit breakers (VCB)

The contacts are in a sealed bottle at a very low pressure ($10^{-7}$ to $10^{-5}$ torr). There is almost no gas to ionise, so the arc is made only of **metal vapour** boiled off the contacts. At current zero, no more vapour is being made; the existing vapour spreads out and condenses on the contacts and a metal shield within microseconds, and the gap is a vacuum again. A vacuum gap is an excellent insulator, so it regains its strength **very fast**.

```remember
- Best up to about **33 kV** (medium voltage).
- Long life, silent, no fire risk, little maintenance.
- Excellent for **capacitor bank switching** (no restrikes).
- Drawback: current chopping with small inductive currents → use surge suppressors.
```

Why not above about 33 kV? A vacuum gap's strength does not grow in proportion to its length, so very high voltages would need several bottles in series.

## 5. Air-break breakers and MCBs
<!-- gate: skip -->

Used at low voltage. The arc is lengthened by **arc runners** and split in **arc chutes** (high resistance method). Every short arc needs a certain minimum voltage to keep burning (mostly dropped near its two ends). Split one arc into ten short arcs in series and the voltage needed goes up about ten times. Once the voltage needed is more than the supply can give, the arc dies.

## Low-voltage protective devices
<!-- gate: skip -->

| Device | Protects against |
|---|---|
| **Fuse** | overcurrent and short circuit; rating in **amperes** |
| **MCB** (miniature circuit breaker) | overload (thermal) and short circuit (magnetic) |
| **MCCB** (moulded case) | same as MCB, larger currents |
| **ELCB / RCCB** | **earth leakage** only (imbalance between phase and neutral currents); does **not** trip on plain overcurrent |

**How an MCB does two jobs.** A bimetal strip bends slowly as it heats ($I^2t$), so a modest overload trips it after seconds or minutes. A magnetic coil pulls the latch at once when the current is many times rated, so a short circuit trips it in milliseconds.

**How an RCCB works.** The phase and neutral wires both pass through one small core. In health, the same current goes out on the phase and returns on the neutral, so their magnetic effects cancel. If some current leaks to earth (perhaps through a person), less comes back on the neutral, the core is magnetised, and the device trips. A heavy load does not upset the balance, which is why an RCCB does not trip on overcurrent.

```definition
**Fuse:** a short piece of wire that melts when the current exceeds a safe value for a certain time. The material should have low melting point, low resistivity and should not oxidise: **silver**, tin–lead alloy, copper.
- **Fusing factor** $= \dfrac{\text{minimum fusing current}}{\text{current rating}}$ (always more than 1).
- HRC (high rupturing capacity) fuses can break very large fault currents.
```

Why low resistivity? A fuse that conducts well can be thin for a given rating, so there is less metal to vaporise and less arc when it blows. Silver is chosen because it does not oxidise, so its rating does not drift over the years.

```example Fusing factor
A fuse rated $\given{10\ \text{A}}$ melts only when the current reaches $\given{14\ \text{A}}$. Find its fusing factor.
:::given rating 10 A, minimum fusing current 14 A
:::find fusing factor
:::idea How much more than its rating does it take until the wire melts?
:::step $14/10$
$1.4$
:::answer $\ans{1.4}$. It carries its rated current safely and blows on a 40 % overload.
:::more **A guard who lets small pushes pass,** but gives way for good at a strong one.

**Wrong turns**
- 10/14 = 0.71: always above 1 ✓.
- 40%.

**Typical:** rewirable (tinned copper) up to 2; HRC 1.1 to 1.5 ✓: so an HRC protects cables better: a cable for 10 A behind a rewirable fuse may carry 20 A for hours: rule: cable at least 1.4 times fuse.

**Law of the wire:** I = k d^(3/2) ✓: double thickness: 2.83 times: one-mark question (Preece).

**Words for HRC**

| | |
|---|---|
| prospective current | peak without the fuse |
| cut-off current | peak really reached |
| pre-arcing + arcing time | total clearing time |

✓.

**Fuse against breaker:** quickest (below 5 ms), cheapest, but one use only, and one phase alone may blow: motor single-phasing ✓.

**Quartz sand** in the HRC body puts the arc out.
:::remember **Fusing factor = melting/rated, always above 1.**
```

## Isolators and earthing switches
<!-- gate: skip -->

```definition
**Isolator (disconnector):** a switch that opens a circuit **only under no-load** condition. It has no arc-quenching ability. It is used to isolate equipment for maintenance after the breaker has opened.
```

Why have both? The breaker can break current, but its contacts are hidden inside a chamber, and a worker cannot see that they are open. The isolator gives a visible air gap, so everyone can see the equipment is cut off. It has no arc control, so it must only open after the breaker has stopped the current.

```remember
**Order of operation while opening:** open **circuit breaker** → open **isolator** → close **earthing switch**.
**While closing:** open earthing switch → close isolator → close circuit breaker.
Interlocks prevent opening an isolator while the breaker is closed.
```

![Switching sequence: breaker first, then isolators, then earth](fig:c-ps16-sequence)

The earthing switch comes last because a dead line can still hold charge (its capacitance) or pick up voltage from a nearby live line. Earthing it makes it safe to touch.

## Surge protection

```definition
**Lightning (surge) arrester:** connected between line and earth at the terminals of transformers and substations. At normal voltage it is an open circuit; when a surge comes, its non-linear resistor (ZnO / SiC) conducts and **diverts the surge to earth**. So it is a **surge diverter**. It protects **terminal equipment against travelling surges**.
```

The trick is the **non-linear** resistor. Zinc oxide has a very high resistance below a certain voltage and a very low one above it. So at normal voltage only a tiny current leaks through. When a surge arrives, the resistance collapses and thousands of amperes flow to earth, yet the voltage across the arrester (and across the transformer beside it) rises only a little. It behaves like a pressure-relief valve on a boiler.

![Zinc oxide arrester: almost no current at normal voltage, huge current with little voltage rise on a surge](fig:c-ps16-arrester)

- **Earth (ground) wire** above the line protects it against **direct lightning strokes**: the strike hits the earth wire first and is led to earth through the towers.
- **Surge absorber** (e.g. Ferranti surge absorber) absorbs and dissipates surge energy, flattening the wave front.

## How the exam asks it

```remember
- Bulk oil, minimum oil, air blast, **SF₆** (EHV, electronegative gas), **vacuum** (up to 33 kV, best for frequent switching).
- SF₆ is electronegative: it grabs free electrons, so the gap recovers quickly.
- Isolators are operated **off load** only.
- Surge arresters (lightning arresters) clip overvoltages to earth.
```

**Typical GATE-style question:** *"For a 400 kV substation, the most suitable breaker is…"* **SF₆ circuit breaker.**
