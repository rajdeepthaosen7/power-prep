## The permanent magnet moving coil (PMMC) instrument

The PMMC meter is also called the **d'Arsonval movement**. It is the most accurate and most sensitive pointer meter, and it is used for **dc only**.

```definition
**Construction:**
- A strong **permanent magnet** with soft-iron pole pieces, and a fixed soft-iron cylinder (core) between them. The air gap is shaped so the field is **radial** and **uniform**: the coil sides always cut the field at right angles.
- A light rectangular **coil** of fine copper wire wound on an **aluminium former**, free to turn in the gap, carrying the pointer.
- Two **spiral springs** (control) which also lead the current in and out.
- **Damping**: eddy currents in the aluminium former (eddy-current damping).
```

## Deflecting torque

Each coil side of length $l$ (metres) carries current $I$ (amperes) across a flux density $B$ (tesla, Wb/m²). The force on one turn's side is $F = BIl$ newtons. With $N$ turns the force on each side is $NBIl$. The two sides are a distance $d$ apart (the coil's width, also called depth), so the couple is force × arm:

```formula
$$T_d = NBIl\,d = NBIA$$
where $A = l \times d$ is the coil area (m²). With spring control $T_c = k\theta$, at rest $T_d = T_c$:
$$\theta = \frac{NBA}{k}I = (\text{constant})\times I$$
- Deflection is **proportional to current**: the scale is **uniform** (linear).
- $T_d \propto I$ (not $I^2$): reverse the current and the pointer tries to move backwards. So on ac (50 Hz) the torque reverses 100 times a second and the pointer reads the **average**, which for pure ac is **zero**.
```

```example Worked example 1: torque on the coil
A moving coil of a meter has 100 turns, length 10 mm and depth 20 mm. It is in a uniform radial flux density of 200 mT and carries 50 mA. Find the torque.
:::given $\given{N = 100}$, $\given{l = 10\ \text{mm}}$, $\given{d = 20\ \text{mm}}$, $\given{B = 0.2\ \text{T}}$, $\given{I = 0.05\ \text{A}}$
:::find $T_d$
:::step Area in m² (1 mm = $10^{-3}$ m).
$A = 10 \times 10^{-3} \times 20 \times 10^{-3} = 200 \times 10^{-6} = 2 \times 10^{-4}\ \text{m}^2$
:::step $N \times B$.
$100 \times 0.2 = 20$
:::step $\times I$.
$20 \times 0.05 = 1$
:::step $\times A$. $\fx{T_d = NBIA}$
$1 \times 2 \times 10^{-4} = 2 \times 10^{-4}\ \text{N m}$
:::step In micro-newton metres ($10^{-6}$).
$2 \times 10^{-4} = 200 \times 10^{-6}$
:::answer $\ans{T_d = 200\ \mu\text{N m}}$
```

## What a PMMC meter reads

Because $\theta \propto I$ and the pointer cannot follow fast changes, a PMMC meter shows the **average (dc) value** of whatever flows through it:

```formula
- PMMC reading $= \dfrac{1}{T}\displaystyle\int_0^T v\,dt$ = average = the **area under one period divided by the period**.
- Any sine term averages to zero over its period.
```

```example Worked example 2: PMMC on an odd waveform
A periodic voltage rises as a ramp from 0 to 10 V in 0–10 ms, is −5 V from 10 to 12 ms, and +5 V from 12 to 20 ms; then it repeats. What does a PMMC voltmeter read?
:::given period $\given{T = 20}$ ms
:::find average voltage
:::step Area of the ramp (a triangle: half × base × height).
$\tfrac12 \times 10 \times 10 = 50$ V ms
:::step Area of the −5 V part (base 12 − 10 = 2 ms).
$-5 \times 2 = -10$ V ms
:::step Area of the +5 V part (base 20 − 12 = 8 ms).
$5 \times 8 = 40$ V ms
:::step Total area.
$50 - 10 + 40 = 80$ V ms
:::step Divide by the period.
$80/20 = 4$ V
:::answer $\ans{\text{PMMC reads } 4\ \text{V}}$
```

## Advantages and disadvantages

```remember
| Advantages | Disadvantages |
|---|---|
| Uniform scale | **dc only** (reads zero on pure ac) |
| Very sensitive, very low power consumption | Costlier than moving iron |
| High torque-to-weight ratio, high accuracy | Ageing of the magnet and springs |
| Efficient eddy-current damping | Friction and temperature errors |
| Little effect of stray fields (own strong field) | |
| Range easily extended with shunts and multipliers | |
```

## Swamping resistance: temperature compensation

Copper's resistance rises with temperature (about 0.4 % per °C), so a meter's coil current for a given voltage would fall when it gets hot. A **swamping resistance** of **manganin** (an alloy whose resistance hardly changes with temperature) is put **in series** with the copper coil. It is several times larger than the coil, so the total resistance changes very little: this **minimises the effect of temperature variation**. The same is done in a moving-coil ammeter: the manganin swamp resistance is put in series with the milliammeter coil before the shunt (the shunt is also manganin).

## Rectifier-type meters (PMMC on ac)

To measure ac with the sensitive PMMC meter, a **rectifier** is put before it. The meter then reads the **average of the rectified wave**, but the scale is marked in **rms of a sine wave**.

```formula
For a sine wave of peak $V_m$:
- rms $= V_m/\sqrt2 = 0.707V_m$; average of a **full-wave** rectified sine $= 2V_m/\pi = 0.637V_m$.
- **Form factor** $= \dfrac{\text{rms}}{\text{average}} = \dfrac{0.707}{0.637} = 1.11$. **Peak (crest) factor** $= \dfrac{\text{peak}}{\text{rms}} = \sqrt2 = 1.414$. Form factor × peak factor $= \dfrac{\text{peak}}{\text{average}}$.
- Full-wave rectifier meter: dc current through the meter $= \dfrac{0.9\,V_{rms}}{R}$ (since $0.637/0.707 = 0.9$).
- Half-wave rectifier meter: average over the whole period is half: $\dfrac{0.45\,V_{rms}}{R}$.
- The scale reads $1.11 \times$ (average of the full-wave rectified wave). **Correct only for sine waves**; for other shapes there is a **form-factor error**.
```

```example Worked example 3: half-wave rectifier voltmeter
A half-wave rectifier-type ac voltmeter is fed with a 20 V rms sine wave. What is the equivalent dc (average) output voltage?
:::given $\given{V_{rms} = 20}$ V, half-wave
:::find average voltage
:::step Peak value.
$V_m = \sqrt2 \times 20 = 28.28$ V
:::step Average of a half-wave rectified sine. $\fx{V_{av} = V_m/\pi}$
$28.28/3.14 = 9.0$ V
:::answer $\ans{9\ \text{V}}$
Quick way: $0.45 \times 20 = 9$ V.
```

```example Worked example 4: an average-reading meter on a triangular wave
An average-reading meter reads 10 V for a triangular wave that is symmetric about the time axis (GATE 2009 takes the reading as the true average of the rectified wave). What will a true-rms meter read?
:::given average (of the rectified triangle) $\given{10}$ V
:::find rms
:::step For a triangle of peak $V_m$, average of the rectified wave is half the peak.
$V_m/2 = 10$
:::step Multiply both sides by 2.
$V_m = 20$ V
:::step rms of a triangle. $\fx{V_{rms} = V_m/\sqrt3}$
$20/\sqrt3 \approx 11.5$ V
:::answer $\ans{20/\sqrt3\ \text{V}}$
Form factor of a triangle $= (V_m/\sqrt3)/(V_m/2) = 2/\sqrt3 = 1.155$, a bit more than a sine's 1.11.
```

## How the exam asks it

- PMMC: $T_d = NBIA$, $\theta \propto I$, uniform scale, dc only, reads average.
- Eddy-current damping; springs carry current; manganin swamping resistor for temperature.
- Pure ac on PMMC: zero. Rectifier meter: reads $1.11 \times$ average; full wave $0.9V_{rms}$, half wave $0.45V_{rms}$.
- Form factor 1.11 (sine), $2/\sqrt3$ (triangle), 1 (square).

**Typical GATE-style question:** A PMMC ammeter is connected in a circuit carrying a pure 50 Hz sinusoidal current of 5 A rms. It reads (A) 5 A (B) 4.5 A (C) 0 A (D) 7.07 A. Answer: (C), because a PMMC reads the average, which is zero for pure ac.
