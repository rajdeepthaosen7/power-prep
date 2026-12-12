## Why underground cables

In towns, near airports, under rivers and inside power stations, overhead lines are not possible or not safe. There power is sent through **underground cables**.

```formula
| | Overhead line | Underground cable |
|---|---|---|
| Cost | low | 5 to 10 times higher (insulation, laying) |
| Faults | more (lightning, trees, birds, wind) | fewer, but hard to find and slow to repair |
| Capacitance | small | **large** (conductors close together, high $\varepsilon_r$) |
| Charging current | small | large, so long a.c. cables are not possible |
| Inductance | larger | smaller |
| Surge impedance | high (about 400 Ω) | low (about 40 Ω) |
| Safety, look | live wires in the open | out of sight, safe |
| Voltage | any | up to about 66 kV common; above that, special pressure cables |
```

## Parts of a cable

![Cross-section of a single-core cable showing core, insulation, metallic sheath, bedding, armouring and serving](fig:c-ps3-layers)

```definition
From the centre outwards:
1. **Core (conductor):** stranded copper or aluminium; carries the current.
2. **Insulation:** around the core; its thickness depends on the voltage. Impregnated paper, PVC, XLPE or rubber.
3. **Metallic sheath:** lead or aluminium; keeps out **moisture**, gases and chemicals, and is earthed.
4. **Bedding:** jute or paper tape with compound; protects the metallic sheath against **corrosion** and against injury from the armouring.
5. **Armouring:** galvanised steel wires or tape; gives **mechanical protection** while laying and in use.
6. **Serving:** jute layer over the armouring; protects the armouring from the weather and corrosion.
```

```remember
- Insulation must have **high resistivity** (low leakage), **high dielectric strength**, low dielectric loss (low $\tan\delta$), must not absorb moisture, and must withstand high temperature. A **low** specific resistance is wrong for insulation.
- Insulating materials: **impregnated paper** (old, needs a lead sheath as it absorbs moisture), **PVC** (cheap, for low voltage, up to about 1 kV / 3.3 kV), **XLPE** (cross-linked polythene: low loss, high working temperature 90 °C, now used up to the highest voltages), **VIR** (vulcanised India rubber, for wiring).
- Copper: specific gravity about 8.89, tensile strength about 40 kg/mm². Aluminium: specific gravity about 2.71, tensile strength about 15 kg/mm². Aluminium is light and cheap but needs a larger cross-section.
```

## Types of cables

```formula
| Type | Voltage | Key point |
|---|---|---|
| **Belted cable** | up to 11 kV | three cores insulated, then a common "belt" of paper. Field is not purely radial, so stress along the paper layers (tangential stress) causes leakage and breakdown. |
| **Screened (H-type) cable** | 22–66 kV | each core has a metallised paper screen; all screens and the sheath are earthed, so the field is purely **radial**. Also cools better. |
| **S.L. (separate lead) cable** | 22–66 kV | each core has its own lead sheath; no overall sheath; bending is easier. |
| **Oil-filled cable** | above 66 kV | low-viscosity oil under pressure fills the insulation through a duct |
| **Gas-pressure cable** | above 66 kV | nitrogen under pressure presses on the cable |
```

```remember
- In paper cables, small **voids** (air pockets) form when the cable heats and cools. Air in a void breaks down (ionises) at a low voltage and damages the paper. In **oil-filled and gas-pressure cables**, the pressure stops voids from forming. This is why EHT cables are filled with oil under pressure or with gas.
- Laying methods: **direct laying** in a trench (cheap, but hard to repair), **draw-in** through ducts or pipes (easy to add or repair, costly), **solid system** (in troughs filled with bitumen).
```

```watchout
- The bedding is **over the metallic sheath** (under the armouring); the serving is over the armouring.
- Oil or gas pressure is used to **prevent voids**, not to give mechanical strength.
- Belted cables are not used above about 11 kV because of **tangential stress**.
```

## Summary of this topic

- Cables: costly, few faults, large capacitance, low surge impedance.
- Layers: core → insulation → metallic sheath → bedding → armouring → serving.
- Belted (≤ 11 kV), screened H-type and S.L. (22–66 kV), oil-filled and gas-pressure (> 66 kV).
- Pressure cables exist to stop voids.

## How the exam asks it

```remember
- Layers from inside: core, insulation, metallic sheath, bedding, armour, serving.
- Belted cables up to about 11 kV; screened (H-type, SL) up to 66 kV; pressure (oil-filled, gas) above.
```

**Typical GATE-style question:** *"Belted cables are generally used up to…"* **11 kV.**
