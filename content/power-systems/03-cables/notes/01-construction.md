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

### Why a cable has so much more capacitance

Every row of that table follows from one fact: in a cable, the "other plate" is very close. In an overhead line the conductors are metres apart with air between them. In a cable the earthed sheath is a centimetre or two from the core, with insulation of relative permittivity 3 to 4 in between.

Capacitance per metre goes as $\dfrac{\varepsilon_r}{\ln(\text{spacing}/\text{radius})}$ (chapter 5 for lines, lesson 3 here for cables). Compare a typical case:

- **Overhead line:** radius 1 cm, spacing 4 m: $\ln(400) \approx 6$, with $\varepsilon_r = 1$.
- **Cable:** core radius 1 cm, sheath 2 cm: $\ln(2) \approx 0.7$, with $\varepsilon_r = 3.5$.

$$\frac{C_\text{cable}}{C_\text{line}} \approx \frac{3.5 / 0.7}{1 / 6} = 30$$

About thirty times more capacitance per kilometre. And the conductors are close together, so the loop that the magnetic field threads is small: the **inductance is smaller**. The surge impedance $\sqrt{L/C}$, with $L$ down and $C$ up a lot, drops from about 400 Ω to about 40 Ω.

```example Why long a.c. cables do not work
:::given
A 132 kV cable has a capacitance of 0.3 μF/km. Its conductor can carry 700 A.
:::find
How many kilometres of cable use up the whole current rating in charging current alone.
:::idea A cable is a long capacitor. It draws current even with no load, more with every km.
:::step Phase voltage
$132 / \sqrt3 = 76.2$ kV
:::step Charging current per km, $I = \omega C V$
$314 \times 0.3 \times 10^{-6} \times 76\,200 = 7.2$ A per km
:::step Length that uses 700 A
700 / 7.2 = 97 km
:::answer
After about **100 km** the cable is full of its own charging current and can carry no load at all. Long submarine links therefore use **d.c.** (chapter 17), where there is no steady charging current.
:::more **A long garden hose that drinks:** before the first drop comes out at the end, the hose itself has to be filled, a hundred times a second.

**Wrong turns**
- 132 kV: line voltage: 56 km.
- $\dfrac{V}{\omega C}$.

**How much of the rating is lost at half the length?** 48 km: 350 A charging current, at right angles to the load current: $\sqrt{700^2 - 350^2} = 606$ A remain for load: only 13% less. So the trouble grows slowly at first and then suddenly.

**Compare with a line in the air:** 0.01 µF/km: 0.24 A/km: 30 times less: there 100 km is nothing.

**Helps:** reactors at both ends take half of the charging current each: twice the length is possible.

**Real life:** wind farms far out at sea: up to about 80 km ac, beyond that dc.

**Reactive power:** 97 km × 7.2 A: $\sqrt3\times132\times0.7 = 160$ MVAr: a cable network in a city raises the voltage at night.
:::remember **I_c = ωCV per km. Long: use DC.**
```

## Parts of a cable

![Cross-section of a single-core cable showing core, insulation, metallic sheath, bedding, armouring and serving](fig:c-ps3-layers)

Each layer is there to protect the layer inside it from one particular enemy. Read the list from the inside out and ask "what is this one guarding against?".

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

**Why the sheath must keep out water.** Paper insulation is made of fibres that soak up water like blotting paper, and wet paper conducts. A pinhole in the sheath lets moisture creep along the cable and slowly ruin its insulation from the inside. That is why the old paper cables needed a continuous lead sheath, and why the bedding is there to stop the sheath corroding through.

## Why voids are dangerous

![An air void in paper insulation: the flux density is the same in both, so the field in the air is εr times the field in the paper](fig:c-ps3-void)

Paper cables heat up under load and cool at night. The impregnating compound expands and shrinks with the temperature, and when it shrinks it can leave tiny **voids** (air pockets) behind.

A void sits **in series** with the paper around it, in the path of the field. Across a boundary like this, the electric flux density $D = \varepsilon E$ is the same on both sides (the same lines of flux pass through both). So

$$\varepsilon_\text{air} E_\text{air} = \varepsilon_\text{paper} E_\text{paper} \quad\Rightarrow\quad E_\text{air} = \varepsilon_r\,E_\text{paper} \approx 3.5\,E_\text{paper}$$

So the void gets a field **3.5 times stronger** than the paper around it, and air is also much weaker than paper: it breaks down at about 30 kV/cm. The void ionises at a voltage the paper would easily stand. Each little discharge chars the paper at the walls of the void, the void grows, and in months or years the insulation fails. This slow failure is called **partial discharge**.

The cure is to stop voids forming: fill the cable with oil under pressure (any gap fills with oil, not air), or press on it with gas so the gaps are squeezed shut. XLPE, being a solid plastic with no compound to shrink, avoids the problem in a different way.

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

![Belted cable: part of the field runs along the paper layers; screened cable: each core is in an earthed screen, so the field is purely radial](fig:c-ps3-belted-screened)

**Why belted cables stop at 11 kV.** In a belted cable the three cores share one belt, so the field between two cores does not just run straight out from each core: some of it runs **along** the paper tapes (tangential stress). Paper is strong **across** its layers but weak **along** them, because the boundaries between tapes are full of tiny gaps where current can creep. At low voltage this does not matter; above about 11 kV the creeping leakage heats and breaks down the paper. The screened (H-type) cable wraps each core in its own earthed metal screen, so each core's field runs straight out to its own screen, purely radial, and only ever crosses the paper.

```remember
- In paper cables, small **voids** (air pockets) form when the cable heats and cools. Air in a void breaks down (ionises) at a low voltage and damages the paper. In **oil-filled and gas-pressure cables**, the pressure stops voids from forming. This is why EHT cables are filled with oil under pressure or with gas.
- Laying methods: **direct laying** in a trench (cheap, but hard to repair), **draw-in** through ducts or pipes (easy to add or repair, costly), **solid system** (in troughs filled with bitumen).
```

```watchout
- The bedding is **over the metallic sheath** (under the armouring); the serving is over the armouring.
- Oil or gas pressure is used to **prevent voids**, not to give mechanical strength.
- Belted cables are not used above about 11 kV because of **tangential stress**.
- The field in a void is **higher** than in the paper around it (by the factor $\varepsilon_r$), not lower.
```

## Summary of this topic

- Cables: costly, few faults, large capacitance, low surge impedance.
- Layers: core → insulation → metallic sheath → bedding → armouring → serving.
- Belted (≤ 11 kV), screened H-type and S.L. (22–66 kV), oil-filled and gas-pressure (> 66 kV).
- Cable capacitance is about 30 times a line's: close sheath, $\varepsilon_r \approx 3.5$. Charging current fills a long a.c. cable, so long links use d.c.
- A void takes $\varepsilon_r$ times the field of the paper and breaks down first; pressure cables exist to stop voids.
- Belted cables have tangential stress along the paper; screened cables make the field radial.

## How the exam asks it

```remember
- Layers from inside: core, insulation, metallic sheath, bedding, armour, serving.
- Belted cables up to about 11 kV; screened (H-type, SL) up to 66 kV; pressure (oil-filled, gas) above.
```

**Typical GATE-style question:** *"Belted cables are generally used up to…"* **11 kV.**
