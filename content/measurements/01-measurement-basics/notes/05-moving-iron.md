## The moving-iron (MI) instrument

The moving-iron meter is the cheap, rugged workhorse for **ac** panel meters, and it works on **dc** too.

```definition
A fixed **coil** carries the current to be measured and makes a magnetic field. A piece of **soft iron** placed in that field moves. Two kinds:
- **Attraction type**: a soft-iron disc is pulled into the coil.
- **Repulsion type**: two iron pieces (vanes) inside the coil are magnetised the same way, so they **repel**; one is fixed, one moves. Repulsion types are **radial vane** or **co-axial (concentric) vane**. The **radial vane** is the most sensitive and has the most linear scale of the moving-iron types.

Control: springs. Damping: **air friction** (the field is weak, an eddy-current magnet would disturb it).
```

## Deflecting torque

The energy stored in the coil's field is $\frac12LI^2$, where $L$ is the coil's inductance (henry). When the iron moves by a small angle $d\theta$, $L$ changes, and the torque is the rate of change of energy with angle:

```formula
$$T_d = \frac12 I^2\frac{dL}{d\theta}\qquad(\text{N m, with } \tfrac{dL}{d\theta} \text{ in H/rad})$$
With spring control $T_c = k\theta$; at rest:
$$\theta = \frac{1}{2k}I^2\frac{dL}{d\theta}$$
- $T_d \propto I^2$: the **direction** of deflection does not depend on the direction of current. So it works on **dc and ac**.
- On ac the pointer follows the average of $i^2$, so the meter reads the **rms** value: $\sqrt{\text{average of } i^2}$.
- The scale is **non-uniform** (cramped at the start, because of $I^2$); careful shaping of the vanes makes it nearly uniform over most of the range.
```

```example Worked example 1: rate of change of inductance
A moving-iron ammeter produces a full-scale torque of 240 μN m with a deflection of 120° at 10 A. Find $dL/d\theta$ at full scale.
:::given $\given{T_d = 240 \times 10^{-6}}$ N m, $\given{I = 10}$ A
:::find $dL/d\theta$
:::step Formula rearranged. $\fx{dL/d\theta = 2T_d/I^2}$
$\dfrac{2 \times 240 \times 10^{-6}}{10^2}$
:::step Top.
$480 \times 10^{-6}$
:::step Divide by 100.
$4.8 \times 10^{-6}$ H/rad
:::answer $\ans{4.8\ \mu\text{H/rad}}$
The 120° is not needed: the torque already gives it.
```

```example Worked example 2: deflection from an inductance law
The inductance of a moving-iron ammeter is $L = (10 + 3\theta - \tfrac14\theta^2)$ μH, $\theta$ in radians. The spring constant is $25 \times 10^{-6}$ N m/rad. Find the deflection for 5 A.
:::given $\given{L = 10 + 3\theta - \theta^2/4}$ μH, $\given{k = 25}$ μN m/rad, $\given{I = 5}$ A
:::find $\theta$
:::step Differentiate.
$\dfrac{dL}{d\theta} = (3 - \tfrac12\theta)$ μH/rad
:::step Torque balance. $\fx{\tfrac12I^2\,dL/d\theta = k\theta}$
$\tfrac12 \times 25 \times (3 - 0.5\theta) = 25\theta$ (all in micro-units)
:::step Left side.
$12.5 \times (3 - 0.5\theta) = 37.5 - 6.25\theta$
:::step Collect $\theta$.
$37.5 = 25\theta + 6.25\theta = 31.25\theta$
:::step Divide.
$\theta = 37.5/31.25 = 1.2$ rad
:::answer $\ans{\theta = 1.2\ \text{rad}}$
```

## Reading of an MI meter: rms

```formula
For $i = I_0 + I_1\sin\omega t + I_2\sin2\omega t + \dots$ (dc + harmonics):
$$I_{rms} = \sqrt{I_0^2 + \frac{I_1^2}{2} + \frac{I_2^2}{2} + \dots}$$
- Each sine term contributes (its peak)²/2, because the rms of $I_m\sin\omega t$ is $I_m/\sqrt2$.
- A **PMMC** meter on the same current reads only $I_0$ (the average).
```

```example Worked example 3: PMMC and MI in series
A current $i = 18 + 10\sin\omega t + 7\sin2\omega t$ A passes through a PMMC and a moving-iron ammeter in series. Find both readings.
:::given $\given{I_0 = 18}$, $\given{I_1 = 10}$, $\given{I_2 = 7}$ A (peaks)
:::find PMMC and MI readings
:::step PMMC: average (sines average to zero).
$18$ A
:::step MI: square of the dc part.
$18^2 = 324$
:::step Squares of the sine parts, halved.
$10^2/2 = 50$ and $7^2/2 = 24.5$
:::step Add.
$324 + 50 + 24.5 = 398.5$
:::step Square root ($20^2 = 400$).
$\sqrt{398.5} \approx 19.96 \approx 20$ A
:::answer $\ans{\text{PMMC } 18\ \text{A},\ \text{MI } 20\ \text{A}}$
The MI meter always reads at least as much as the PMMC meter (rms ≥ average).
```

```example Worked example 4: saw-tooth on an MI voltmeter
A saw-tooth voltage rises from 0 to 100 V in 20 ms, falls to 0 and repeats. What does an MI voltmeter read?
:::given ramp $0 \to \given{100}$ V, period $\given{20}$ ms
:::find rms
:::step For a ramp $v = 100\,t/T$, the average of $v^2$ is one-third of the peak squared.
$\dfrac{100^2}{3} = \dfrac{10\,000}{3}$
:::step Square root.
$\dfrac{100}{\sqrt3}$
:::step $\sqrt3 \approx 1.732$.
$100/1.732 \approx 57.7$ V
:::answer $\ans{\approx 57.7\ \text{V}}$
```

## Errors of moving-iron meters

```remember
- **Hysteresis** in the iron: on dc the reading is **higher for descending** values than for ascending values (the iron keeps some magnetism). Cure: nickel-iron alloy with a narrow hysteresis loop.
- **Stray magnetic fields** (the instrument's own field is weak): cure with a magnetic shield.
- **Frequency error**: the coil's reactance rises with frequency, so an MI **voltmeter** reads low at high frequency (cure: a capacitor across part of the series resistance). Eddy currents also cause frequency error.
- **Temperature**: the coil and spring change; swamping resistance (manganin) helps in voltmeters.
- **Power consumption** is higher than PMMC; for a low-range **voltmeter** it is high, because a strong field (many ampere-turns) is needed whatever the range.
- **Self-heating**: the coil heats up, its resistance rises, the current falls and the meter reads low.
```

```example Worked example 5: self-heating error
An MI instrument with full-scale current 100 mA is made into a 250 V voltmeter with a series resistance of zero temperature coefficient. The coil is 320 Ω at 20 °C and rises to 369 Ω after carrying 100 mA for a long time. Find the error when 250 V is applied continuously.
:::given $\given{I_{fs} = 0.1}$ A, $\given{V = 250}$ V, coil $\given{320 \to 369\ \Omega}$
:::find % error
:::step Total resistance needed (cold).
$250/0.1 = 2500\ \Omega$
:::step Series resistance.
$2500 - 320 = 2180\ \Omega$
:::step Total when hot.
$2180 + 369 = 2549\ \Omega$
:::step Reading is proportional to current, i.e. to $1/R$.
reading $= 250 \times \dfrac{2500}{2549}$
:::step Ratio ($2549 - 2500 = 49$, and $49/2549 \approx 0.0192$).
$\dfrac{2500}{2549} \approx 1 - 0.0192 = 0.981$
:::answer $\ans{\text{reads about } 1.9\%\ \text{low}\ (\approx -1.9\%)}$
```

## How the exam asks it

- $T_d = \frac12 I^2\,dL/d\theta$; works on ac and dc; reads rms; non-uniform scale.
- Attraction and repulsion (radial vane: most sensitive, most linear) types; air-friction damping.
- rms of dc + sines: $\sqrt{I_0^2 + \sum I_m^2/2}$.
- Errors: hysteresis (higher on the way down), stray fields, frequency, temperature, self-heating.

**Typical GATE-style question:** The scale of a moving-iron meter is (A) uniform (B) cramped at the start (square law) (C) logarithmic (D) cramped at the end. Answer: (B)
