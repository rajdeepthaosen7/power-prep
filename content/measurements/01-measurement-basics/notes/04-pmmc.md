Around 1820 Oersted saw a compass needle move when a current flowed near it. People soon made meters that way: a fixed coil and a small moving magnet. They worked, but the moving magnet was weak, and the earth's field or a passing iron trolley could move it too.

Then someone turned the idea around. Let the magnet be **fixed**, so it can be big and strong, and let the light **coil** move. That is the permanent magnet moving coil meter, or **PMMC**. It is also called the **d'Arsonval movement**, after the scientist who made it popular. It is still the most accurate and most sensitive pointer meter we have.

## The permanent magnet moving coil (PMMC) instrument

![How a PMMC meter is built](fig:me1-pmmc-build)

Read the first picture from the outside in. Every part is there for a reason.

1. **Permanent magnet, N and S.** It gives a strong field all the time, so a tiny current is enough to push the coil. A strong field also makes stray fields from outside unimportant.
2. **Soft-iron pole pieces with hollow faces, and a round soft-iron core.** They leave a thin, even gap. Flux enters and leaves iron nearly at right angles, so in this gap it runs straight across, like the spokes of a wheel. We call it a **radial field**. Wherever the coil turns, its sides always cut the field squarely.
3. **The coil.** Many turns of fine copper wire on a light frame. It turns around the core, with its two sides in the gap.
4. **The aluminium frame (former).** It holds the wire, and it is also a brake, as we will see.
5. **Two spiral springs.** They push back, and they carry the current in and out (second picture).
6. **The pointer.** Light aluminium.

## Deflecting torque

Send a current $I$ through the coil. In the picture it comes out of the page on the left side and goes into the page on the right side.

A wire of length $l$ (metres) carrying $I$ (amperes) across a field $B$ (tesla) feels a force $F = BIl$. The field is the same on both sides, but the currents are opposite, so the left side is pushed **up** and the right side is pushed **down**. The coil turns.

Now add it up, one step at a time:

- One wire: force $BIl$.
- $N$ turns, so $N$ wires on each side: force $NBIl$ on each side.
- The two sides are a distance $d$ apart (the width of the coil), so the turning effect is force × distance: $NBIl \times d$.
- $l \times d$ is just the area $A$ of the coil.

So $T_d = NBIA$. The spring pushes back with $T_c = k\theta$. The pointer stops where they are equal.

```formula
$$T_d = NBIA \qquad (A = l \times d \text{ in m}^2)$$
$$k\theta = NBIA \ \Rightarrow\ \theta = \frac{NBA}{k}\,I$$
```

Look at what this small formula says.

- $N$, $B$, $A$ and $k$ are all fixed, so $\theta \propto I$. Double the current, double the angle. The scale has **equal divisions**: it is **uniform** (linear). This is thanks to the radial field; without it $B$ would change with angle.
- $I$ appears to the first power. Reverse the current and the torque **reverses**: the pointer tries to go below zero.

```example Worked example 1: torque on the coil
A moving coil of a meter has 100 turns, length 10 mm and depth 20 mm. It is in a uniform radial flux density of 200 mT and carries 50 mA. Find the torque.
:::given $\given{N = 100}$, $\given{l = 10\ \text{mm}}$, $\given{d = 20\ \text{mm}}$, $\given{B = 0.2\ \text{T}}$, $\given{I = 0.05\ \text{A}}$
:::find $T_d$
:::idea Each side of the coil is pushed; more turns, more field, more area, more turning.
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
:::more **Where does the coil stop?** With a spring of 2 µN·m per degree: $200/2 = 100°$. So torque alone does not say anything about the reading: the spring is the other half of the instrument.

**Wrong turns**
- mm² → m² with $10^{-3}$.
- × 2 for two sides: is already inside: $2\times\dfrac d2$.

**Sensitivity:** 100° for 50 mA: 2° per mA. For a microammeter: more turns of thinner wire, a stronger magnet, a weaker spring.

**The three torques:** deflecting (here), controlling (spring, also leads the current in), damping (eddy currents in the aluminium frame: it comes for free).

**Why radial field?** So that the torque does not depend on the angle: scale with equal steps.

**Even 200 µN·m** is little: the weight of a postage stamp on a lever of 5 cm: hence jewelled bearings.
:::remember **T = NBIA, with A = l·d in m².**
```

### Where the damping comes from

When the coil turns, its aluminium frame moves in the strong field, so eddy currents flow round the frame and oppose the motion. The brake is free: no extra part is needed. This is **eddy-current damping**.

## What a PMMC meter reads

Now feed it 50 Hz ac. The current reverses 100 times a second, so the push reverses 100 times a second. The coil is far too heavy to follow. It is like someone pushing and pulling a parked truck very quickly: the truck stays where it is. The pointer settles at the **average** push.

For a pure sine the + half and the − half are equal, so the average is **zero**, and the pointer rests at zero even though a dangerous voltage may be there. That is why a PMMC is for **dc only**.

If the current is dc plus ac, the ac part averages out and the meter shows only the dc part. A current $3 + 4\sqrt2\sin314t$ A reads 3 A.

```formula
- PMMC reading = **average** value $= \dfrac{\text{area under one period}}{\text{period}}$.
- Every sine or cosine term gives zero. Pure ac: reads **0**.
```

```example Worked example 2: PMMC on an odd waveform
A periodic voltage rises as a ramp from 0 to 10 V in 0–10 ms, is −5 V from 10 to 12 ms, and +5 V from 12 to 20 ms; then it repeats. What does a PMMC voltmeter read?
:::given period $\given{T = 20}$ ms
:::find average voltage
:::idea The heavy coil cannot follow; it settles at the average. So count areas with their sign and divide by the time.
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
:::more **Draw and shade:** three simple areas. Down is minus.

**Wrong turns**
- Average of the three averages: $(5 - 5 + 5)/3$: the times are different.
- rms: what a **moving-iron** meter shows: $\sqrt{\frac{1}{20}\left(\frac{100}{3}\times10 + 25\times2 + 25\times8\right)} = \sqrt{29.2} = 5.4$ V: this is the usual second half of the question.
- Rectified average (with the −5 turned up): 5 V: for a rectifier instrument.

**So one waveform, three meters, three readings:** 4, 5.4 and 5 (× 1.11 = 5.55 if the scale is made for sines).

**At low frequency** (say 0.2 Hz) the needle would really follow and swing to and fro.
:::remember **PMMC = average.**
```

## Advantages and disadvantages

You can now explain every line of this table yourself. Try it with the third column covered.

```remember
| PMMC | Fact | Why |
|---|---|---|
| Good | uniform scale | radial field: $\theta \propto I$ |
| Good | most sensitive, takes very little power | strong magnet, so a tiny current is enough |
| Good | accurate, high torque-to-weight ratio | strong field, light coil |
| Good | stray fields matter little | its own field is much stronger |
| Good | good damping | eddy currents in the aluminium former |
| Bad | **dc only** | torque reverses with the current |
| Bad | costly; magnet and springs age | fine parts, strong magnet |
```

## Swamping resistance: temperature compensation

There is one weakness left. The coil is copper, and copper's resistance rises by about 0.4 % for every °C. Use a PMMC as a voltmeter on a hot day and its resistance is higher, so less current flows, and it reads low.

We cannot stop copper from doing this. But we can **drown** the change. Put a much larger resistance of **manganin** in series with the coil. Manganin is an alloy whose resistance hardly changes with temperature. Suppose the coil is 10 Ω and we add 90 Ω of manganin. A 20 °C rise adds 8 % to the coil: 0.8 Ω. Out of 100 Ω that is only 0.8 %. The change is swamped, and that gives the resistor its name: **swamping resistance**.

```remember
**Swamping resistance**: **manganin**, in **series** with the copper coil. Its job is to reduce the effect of **temperature** change (not stray fields, not hysteresis).
```

## Rectifier-type meters (PMMC on ac)

Engineers did not want to give up this sensitive meter just because the supply is ac. So they asked: the trouble is that the negative half cancels the positive half; what if we **turn the negative half over**? Four diodes in a bridge do exactly that. Now every hump pushes the same way.

![What a PMMC feels before and after a rectifier](fig:me1-rectifier)

But a new problem appears. The meter still feels the **average**, $0.637V_m$. We want the **rms**, $0.707V_m$. For a sine wave the second is always 1.11 times the first, so the maker simply prints numbers 1.11 times bigger on the scale. This ratio, rms ÷ average, is the **form factor**.

The trick has a price. It is right **only for a sine wave**. A square wave has form factor 1, so the meter shows 1.11 times too much, 11 % high.

```formula
Sine wave of peak $V_m$:
- rms $= 0.707V_m$; average of the full-wave rectified wave $= 2V_m/\pi = 0.637V_m$.
- **Form factor** = rms ÷ average: sine **1.11**, square 1, triangle $2/\sqrt3 = 1.155$. **Peak factor** = peak ÷ rms: sine 1.414.
- DC the meter sees: **full wave** $0.9V_{rms}$; **half wave** $0.45V_{rms}$ ($= V_m/\pi$).
- Scale reading $= 1.11 \times$ (average of the rectified wave): right only for a **sine**.
```

```example Worked example 3: half-wave rectifier voltmeter
A half-wave rectifier-type ac voltmeter is fed with a 20 V rms sine wave. What is the equivalent dc (average) output voltage?
:::given $\given{V_{rms} = 20}$ V, half-wave
:::find average voltage
:::idea Only every second half wave gets through.
:::step Peak value.
$V_m = \sqrt2 \times 20 = 28.28$ V
:::step Average of a half-wave rectified sine. $\fx{V_{av} = V_m/\pi}$
$28.28/3.14 = 9.0$ V
:::answer $\ans{9\ \text{V}}$
Quick way: $0.45 \times 20 = 9$ V.
:::more **The numbers to know**

| | average |
|---|---|
| half wave | 0.318 Vm = 0.45 Vrms |
| full wave | 0.637 Vm = 0.9 Vrms |

**Wrong turns**
- $20/\pi = 6.37$: peak forgotten.
- 18 V: full wave.

**What follows for the voltmeter?** With the same meter movement the half-wave type needs a smaller series resistor on ac: sensitivity on ac = 0.45 × that on dc. A meter of 1000 Ω/V dc has only 450 Ω/V on ac: 10 V range: 4.5 kΩ in all instead of 10 kΩ. This is the exam question that uses this example.

**The scale** is marked in rms: average × 2.22: right only for sines. With a square wave of 20 V: average 10 V, shown 22.2: 11% too high.
:::remember **Half wave: V_m/π = 0.45 V_rms. Full wave: 0.9.**
```

```example Worked example 4: an average-reading meter on a triangular wave
An average-reading meter reads 10 V for a triangular wave that is symmetric about the time axis (GATE 2009 takes the reading as the true average of the rectified wave). What will a true-rms meter read?
:::given average (of the rectified triangle) $\given{10}$ V
:::find rms
:::idea From the average to the peak, from the peak to the rms, each by the shape of the wave.
:::step For a triangle of peak $V_m$, average of the rectified wave is half the peak.
$V_m/2 = 10$
:::step Multiply both sides by 2.
$V_m = 20$ V
:::step rms of a triangle. $\fx{V_{rms} = V_m/\sqrt3}$
$20/\sqrt3 \approx 11.5$ V
:::answer $\ans{20/\sqrt3\ \text{V}}$
Form factor of a triangle $= (V_m/\sqrt3)/(V_m/2) = 2/\sqrt3 = 1.155$, a bit more than a sine's 1.11.
:::more **Two bridges:** average → peak → rms. Each bridge depends on the shape:

| wave | average/peak | rms/peak |
|---|---|---|
| sine | 0.637 | 0.707 |
| triangle | 0.5 | 0.577 |
| square | 1 | 1 |

**Wrong turns**
- × 1.11: 11.1 V: for sines.
- Reading 10 V taken as already multiplied by 1.11: some books do it: then the true average is 9.0 and rms 10.4. The exam says "average-reading": take 10 as average.

**Error of an ordinary rectifier meter** (scale for sines) on this wave: it would show 11.1 instead of 11.55: −3.8%.

**Why does it matter?** Magnetising currents, dimmer voltages, inverter outputs: none is a sine. "True rms" on a multimeter costs more, but tells the truth.
:::remember **Triangle: average V_m/2, rms V_m/√3.**
```

## How the exam asks it

- PMMC: $T_d = NBIA$, $\theta \propto I$, **uniform (linear) scale**, dc only, reads the average. Name: d'Arsonval movement.
- Pure ac on a PMMC: zero. A moving-iron meter beside it still shows the rms.
- Swamping resistor: manganin, series, for temperature.
- Rectifier meter: full wave $0.9V_{rms}$, half wave $0.45V_{rms}$; form factor 1.11.

**Typical GATE-style question:** A PMMC ammeter is connected in a circuit carrying a pure 50 Hz sinusoidal current of 5 A rms. It reads (A) 5 A (B) 4.5 A (C) 0 A (D) 7.07 A. Answer: (C), because a PMMC reads the average, which is zero for pure ac.
