On a dc line you need no wattmeter. Read the voltmeter, read the ammeter, multiply. When ac came, engineers did the same and got answers that made no sense: a motor running light seemed to take several hundred watts, yet the coal burnt at the power station said it took almost none. Volts times amperes was no longer the power. This lesson finds out why, and then builds a meter that gets it right.

## What power is in an AC circuit

In a dc circuit $V$ and $I$ stay still, so $P = VI$. In an ac circuit both keep changing, and with a motor or a coil they do not change **together**: the current comes a little after the voltage.

At any instant the power is $p = v \times i$. When $v$ and $i$ have the same sign, energy goes into the load. When they have opposite signs, for a short part of each cycle, the load gives energy **back**. The bill, the heat and the work depend on what is left over: the **average**.

For $v = V_m\sin\omega t$ and $i = I_m\sin(\omega t - \phi)$, the product rule for sines gives two parts:

```formula
$$p = vi = \frac{V_mI_m}{2}\left[\cos\phi - \cos(2\omega t - \phi)\right]$$
$$P_{avg} = \frac{V_mI_m}{2}\cos\phi = VI\cos\phi \quad(V, I \text{ rms})$$
```

The first part, $\cos\phi$, is steady. The second swings up and down at **twice** the supply frequency (100 Hz on 50 Hz mains) and averages to zero. So the meter we need must do two jobs: **multiply** $v$ and $i$ at every instant, and then **average** the result.

## The dynamometer (electrodynamic) wattmeter

We have already met a meter that multiplies. In chapter 1, the dynamometer's torque was the product of the currents in its two coils, $i_1i_2$, and its heavy pointer took the average. As an ammeter we sent the same current through both coils. Now do something smarter: let one coil feel the load's **current** and let the other feel the load's **voltage**.

![The two coils of a wattmeter in the circuit](fig:me3-wattmeter)

- **Current coil (CC).** The fixed coil, made of a few turns of thick wire, in **series** with the load. Its field follows the load current $i$.
- **Pressure coil (PC)**, or potential coil. The moving coil, made of many turns of fine wire with a **big resistor in series**, connected **across** the load. Its current is $v/R_p$, so it follows the load voltage $v$.

The torque is (field of the CC) × (current of the PC), which goes with $i \times v$: the power at that instant. The moving part is far too heavy to follow a 100 Hz swing, so it settles where the spring balances the **average** torque. And the average of $v \times i$ is $VI\cos\phi$. The meter does in one stroke what the voltmeter and ammeter could not do.

```definition
- **CC**: fixed, series, thick wire. **PC**: moving, across the load, fine wire + large series resistance.
- Reads the **average active power** $VI\cos\phi$: not the peak, not the reactive power.
- Works on **ac and dc** (both coils reverse together). Scale nearly **uniform**, because the deflection goes with power itself.
- Spring control, **air-friction** damping (a damping magnet would disturb the weak field).
```

## Why the pressure coil is highly resistive

The PC must feel the voltage, and nothing else. If its circuit had much inductance, its current would lag the voltage, and the meter would multiply $i$ by a voltage that is a little late. So a large **non-inductive** resistance (several kΩ) is put in series, to make the coil's own small inductance unimportant.

The inductance is made small, but it is never zero. So the right words are "**highly resistive**", not "purely resistive". The little that is left causes the main error of the next lesson.

## What exactly the wattmeter reads

A wattmeter does not know which load you had in mind. It simply multiplies

```remember
**(voltage across its PC) × (current through its CC) × cos(angle between those two)**.

To find any reading, follow the two coils. Never guess from the picture.
```

```example Follow the coils
:::given
Two loads $Z_1$ and $Z_2$ are in series. The current coil carries the series current $I$. The pressure coil is connected across $Z_2$ only.
:::find
What does the meter read?
:::idea A wattmeter only knows two things: the current through its thick coil and the voltage across its thin one. Follow the wires.
:::step Current in CC
$I$ (same through $Z_1$ and $Z_2$)
:::step Voltage on PC
$V_2$, the voltage across $Z_2$
:::step Reading
$V_2I\cos(\text{angle of } Z_2)$
:::answer
The power consumed by $Z_2$.
:::more **A judge who hears two witnesses:** he multiplies what he is told, whatever it belongs to.

**Wrong turns**
- Power of Z₁ + Z₂: this would need the pressure coil across both.
- Current of the pressure coil thought important.
- cos of the total angle instead of Z₂'s angle.

**Other wirings**

| pressure coil across | reading |
|---|---|
| Z₁ | power of Z₁ |
| both | total power |
| a point where current is not the CC's | something without meaning |

**In the exam** the odd wirings are asked: current coil in line 1, pressure coil between lines 2 and 3: reads V_L I_L sin φ: **reactive** power (× √3 = total Q): by the same rule: find the two phasors, take the angle between.

**Sign:** if the angle is above 90°, the needle goes backward: reverse one coil and count it negative.

**Numbers:** 100 V on Z₂, 5 A, 60°: 250 W.
:::remember **Reading = V_pc · I_cc · cos of the angle between.**
```

### If the pointer goes the wrong way

Sometimes the pointer tries to go below zero. The torque is a product, so reversing **one** of the two coils turns it round. Reversing both changes nothing. Either coil will do, but the PC carries only a few milliamperes, so it is easier and safer to swap. The JE PHE 2025 key gives this answer: change the **potential coil**. (Many books reverse the current coil in the two-wattmeter test. The result is the same.)

## Power with harmonics

Suppose the voltage has a third harmonic and the current has a third and a fifth. Which pairs give power? Take two swings of different speeds and multiply them. As often as they agree in sign, they disagree, so over a full cycle the product averages to **zero**. Only a voltage and a current of the **same** frequency work together.

```formula
$$P = \sum_n V_nI_n\cos\phi_n \quad(\text{rms, same order } n)\qquad\text{or with peaks } \tfrac12\sum E_nI_n\cos\phi_n$$
```

```example Harmonics in v and i
:::given
$v = E_1\sin\omega t + E_3\sin3\omega t$; $i = I_1\sin(\omega t - \phi_1) + I_3\sin(3\omega t - \phi_3) + I_5\sin5\omega t$.
:::find
Average power.
:::idea Only partners of the same frequency make average power. The 5th harmonic current has no voltage partner.
:::step 1st harmonic pair
$\tfrac12E_1I_1\cos\phi_1$
:::step 3rd harmonic pair
$\tfrac12E_3I_3\cos\phi_3$
:::step 5th harmonic current has no 5th harmonic voltage
contributes 0
:::answer
$P = \tfrac12\left[E_1I_1\cos\phi_1 + E_3I_3\cos\phi_3\right]$.
:::more **Dancers make a pair only if they follow the same music.**

**Wrong turns**
- E₁I₃ terms counted: over a period they average to zero.
- RMS values with the ½ as well.
- 5th term ½ · 0 forgotten to be written as 0, or guessed as I₅²R.

**DC too:** if v has 10 V dc and i 2 A dc: + 20 W: no ½.

**Example:** v = 100 sin ωt + 20 sin 3ωt; i = 10 sin(ωt − 60°) + 2 sin(3ωt): ½(100 × 10 × 0.5) + ½ × 40 = 270 W.

**And the pf?** P/(V_rms I_rms): I₅ makes I_rms larger and so the pf smaller, although it brings no power: distortion.

**Does a wattmeter show it rightly?** A dynamometer type yes, as it forms the true average; a rectifier or moving-iron pair with cos φ no.

**In the grid** the voltage is nearly a pure sine: so harmonics of the current carry (almost) no power: only the fundamental counts: P = V·I₁·cos φ₁: base of rectifier calculations.
:::remember **Same frequency only, ½ V_m I_m cos φ.**
```

## How the exam asks it

- AC power = average of $vi$ $= VI\cos\phi$; the 100 Hz part averages out.
- Reads average active power, on ac and dc.
- PC: highly **resistive** (not purely, not inductive).
- Reading = PC voltage × CC current × cos(angle between them).
- Down-scale reading: change over the potential coil.

**Typical GATE-style question:** A dynamometer wattmeter reads V I cos φ where φ is the angle between (A) V and the pressure-coil current (B) the voltage across the pressure coil and the current in the current coil (C) the two coil fluxes in space (D) supply and load voltage. Answer: (B)
