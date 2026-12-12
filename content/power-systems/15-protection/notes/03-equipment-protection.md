## Differential protection: the main idea

```definition
**Differential (Merz–Price) protection:** compares the current **entering** a protected unit with the current **leaving** it. In health (or for a fault outside the unit) the two are equal, and the relay operating coil carries zero. For an **internal** fault, the difference flows through the operating coil and the relay trips.
```

CTs of the same ratio are placed at both ends of the unit. Their secondaries are joined so that the healthy currents circulate between the CTs, and only the difference goes through the operating coil.

```formula
$$I_{\text{operating coil}} = \frac{|I_1 - I_2|}{\text{CT ratio}}$$
```

```example Current in the operating coil
:::given
An alternator winding has an internal high-resistance earth fault. Current at the line end $= 250$ A, at the neutral end $= 220$ A (both in phase). CTs of ratio 400/5 A at both ends.
:::find
Operating coil current.
:::step Difference of primary currents
$250 - 220 = 30$ A
:::step Refer to the CT secondary
$30\times\dfrac{5}{400} = 0.375$ A
:::answer
**0.375 A** flows in the operating coil.
```

**Percentage (biased) differential relay:** CTs never match perfectly, and during a heavy through-fault a small error current flows through the operating coil. To avoid false trips, a **restraining coil** carries the average through current. The relay operates only when the difference exceeds a set **percentage** of the through current.

```remember
- Differential protection is used for **generators, transformers, large motors and bus bars**.
- In a biased relay, bias $= \dfrac{\text{operating coil current}}{\text{restraining coil current}}$.
```

![Merz–Price differential protection](fig:c-ps15-diff)

## Generator (alternator) protection

| Abnormal condition | Protection |
|---|---|
| Stator winding fault (phase or earth) | **Differential** protection |
| Unbalanced loading / unbalanced faults | **Negative sequence relay** |
| Loss of excitation (field failure) | **Offset mho relay** |
| Rotor earth fault | Rotor earth fault relay |
| Motoring (prime mover fails) | Reverse power relay |
| Over-speed, over-voltage, over-heating | dedicated relays |

**Why the negative sequence relay?** Unbalanced stator currents contain a negative-sequence part. It makes a magnetic field rotating **backwards** at synchronous speed, so relative to the rotor it moves at $2N_s$. It induces **double-frequency (100 Hz) currents** in the rotor surface and wedges, causing dangerous heating. The relay limits $I_2^2t$.

```formula
For a **line-to-line fault**: $I_1 = -I_2 = \dfrac{I_f}{\sqrt3}$, $I_0 = 0$. So $|I_2| = \dfrac{I_f}{\sqrt3}$.
```

```example Negative sequence relay pick-up
:::given
Negative sequence relay plug setting 0.2 A, CT ratio 5:1.
:::find
Smallest line-to-line fault current that operates it.
:::step Primary negative-sequence current needed
$0.2\times5 = 1$ A
:::step For an LL fault $I_f = \sqrt3|I_2|$
$\sqrt3\times1 = 1.732$ A
:::answer
**1.732 A.**
```

**Loss of excitation:** when the field fails, the machine runs as an induction generator and draws large reactive power from the grid. The impedance seen at its terminals moves into the **negative reactance** region. An **offset mho relay** (a mho circle shifted down along the −X axis) detects this. This is the most common relay for loss of field.

## Transformer protection

| Fault | Protection |
|---|---|
| Internal winding faults (phase–phase, phase–earth) | **Percentage differential** |
| Incipient faults (slow insulation breakdown, core heating, oil level falling) | **Buchholz relay** |
| Over-current, through faults | over-current, earth fault relays |
| Over-fluxing | V/f relay |

```definition
**Buchholz relay:** a gas-operated relay fitted in the pipe between the main tank and the **conservator** of an oil-immersed transformer.
- A **slow** internal fault decomposes the oil and makes gas. The gas collects at the top of the relay, the oil level drops, the upper float tilts → **alarm**. This **anticipates** a major fault.
- A **severe** fault makes a surge of oil towards the conservator → the lower float (flap) tilts → **trip**.
```

```watchout
- Buchholz relay can be used **only** on oil-immersed transformers with a conservator (usually above about 500 kVA).
- In transformer differential protection, CTs on the star side are connected in delta and on the delta side in star, to correct the **30° phase shift** and remove zero-sequence current.
- **Magnetising inrush** current at switch-on flows only in the primary and looks like an internal fault. Relays use **second-harmonic restraint** to block tripping.
```

## Bus bar and feeder protection

- **Bus bars:** differential protection (current summation) or frame leakage.
- **Feeders and large bus bars:** distance and differential relays; radial feeders use graded overcurrent relays; translay relays are a pilot-wire form for feeders.

## How the exam asks it

```remember
- Differential protection: relay current = $I_1 - I_2$; **percentage (biased)** differential stops false trips from CT mismatch.
- Transformer: magnetising **inrush** is rich in **2nd harmonic**, used to block the trip.
- **Buchholz relay**: gas-operated, for oil-filled transformers (above about 500 kVA), detects incipient faults.
- Star-delta transformer: CTs connected **delta on the star side, star on the delta side**.
- Generator: stator earth fault, loss of excitation, negative sequence (unbalanced load), reverse power.
```

**Typical GATE-style question:** *"Harmonic restraint in transformer differential protection uses the… harmonic."* **Second.**
