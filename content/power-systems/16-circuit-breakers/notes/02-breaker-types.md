## Classification

Circuit breakers are named after the **medium** in which the arc is put out.

## 1. Oil circuit breakers (OCB)

The contacts sit in transformer oil. The arc **decomposes the oil** and forms a gas bubble, mostly **hydrogen** (about 70 %). Hydrogen has high thermal conductivity, so it cools the arc; the gas pressure also pushes fresh oil into the gap.

- **Bulk oil** breakers: a big tank full of oil; the oil also insulates live parts from the earthed tank.
- **Minimum oil** breakers: small arc chamber of oil, insulated from earth by porcelain; much less oil.

```watchout
Drawbacks of oil: fire risk, oil gets carbonised and must be replaced, not suitable for frequent operation.
```

## 2. Air-blast circuit breakers (ABCB)

A blast of high-pressure air (20–30 bar) blows the arc out and sweeps away ionised gas. Fast, no fire risk, suitable for **frequent operation** and EHV. Drawbacks: needs a compressor plant, noisy, and prone to **current chopping**.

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

```watchout
SF$_6$ liquefies at low temperature and high pressure (heaters may be needed), must be kept dry (moisture forms corrosive products), and is a strong greenhouse gas, so leaks must be avoided.
```

## 4. Vacuum circuit breakers (VCB)

The contacts are in a sealed bottle at a very low pressure ($10^{-7}$ to $10^{-5}$ torr). There is almost no gas to ionise, so the arc is made only of **metal vapour** from the contacts. At current zero the vapour condenses within microseconds, and the gap regains its strength **very fast**.

```remember
- Best up to about **33 kV** (medium voltage).
- Long life, silent, no fire risk, little maintenance.
- Excellent for **capacitor bank switching** (no restrikes).
- Drawback: current chopping with small inductive currents → use surge suppressors.
```

## 5. Air-break breakers and MCBs

Used at low voltage. The arc is lengthened by **arc runners** and split in **arc chutes** (high resistance method).

## Low-voltage protective devices

| Device | Protects against |
|---|---|
| **Fuse** | overcurrent and short circuit; rating in **amperes** |
| **MCB** (miniature circuit breaker) | overload (thermal) and short circuit (magnetic) |
| **MCCB** (moulded case) | same as MCB, larger currents |
| **ELCB / RCCB** | **earth leakage** only (imbalance between phase and neutral currents); does **not** trip on plain overcurrent |

```definition
**Fuse:** a short piece of wire that melts when the current exceeds a safe value for a certain time. The material should have low melting point, low resistivity and should not oxidise: **silver**, tin–lead alloy, copper.
- **Fusing factor** $= \dfrac{\text{minimum fusing current}}{\text{current rating}}$ (always more than 1).
- HRC (high rupturing capacity) fuses can break very large fault currents.
```

## Isolators and earthing switches

```definition
**Isolator (disconnector):** a switch that opens a circuit **only under no-load** condition. It has no arc-quenching ability. It is used to isolate equipment for maintenance after the breaker has opened.
```

```remember
**Order of operation while opening:** open **circuit breaker** → open **isolator** → close **earthing switch**.
**While closing:** open earthing switch → close isolator → close circuit breaker.
Interlocks prevent opening an isolator while the breaker is closed.
```

## Surge protection

```definition
**Lightning (surge) arrester:** connected between line and earth at the terminals of transformers and substations. At normal voltage it is an open circuit; when a surge comes, its non-linear resistor (ZnO / SiC) conducts and **diverts the surge to earth**. So it is a **surge diverter**. It protects **terminal equipment against travelling surges**.
```

- **Earth (ground) wire** above the line protects it against **direct lightning strokes**.
- **Surge absorber** (e.g. Ferranti surge absorber) absorbs and dissipates surge energy, flattening the wave front.

## How the exam asks it

```remember
- Bulk oil, minimum oil, air blast, **SF₆** (EHV, electronegative gas), **vacuum** (up to 33 kV, best for frequent switching).
- SF₆ is electronegative: it grabs free electrons, so the gap recovers quickly.
- Isolators are operated **off load** only.
- Surge arresters (lightning arresters) clip overvoltages to earth.
```

**Typical GATE-style question:** *"For a 400 kV substation, the most suitable breaker is…"* **SF₆ circuit breaker.**
