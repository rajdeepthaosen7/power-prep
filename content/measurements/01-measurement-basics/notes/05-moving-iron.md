The PMMC is a fine instrument, but it is delicate, costly, and blind to ac. In a power station almost everything is ac, and meters on a panel get shaken and overloaded. The industry wanted something cheap and tough that works on ac. The answer was to throw away both the magnet and the moving coil, and let the current's own field pull on a plain piece of **iron**.

## The moving-iron (MI) instrument

There are two ways to make iron move, and both start from one **fixed coil** that carries the current.

![The two kinds of moving-iron meter](fig:me1-mi-build)

**Attraction type.** Bring iron near a coil that carries current and the coil sucks it in. Pivot the iron at one end, fix a pointer to it, and the pointer shows how hard the pull is.

**Repulsion type.** Put two iron pieces inside the coil. The coil magnetises **both the same way**, so their N ends sit side by side and their S ends sit side by side. Like poles repel, so they push apart. One piece is fixed; the other carries the pointer. If the irons are flat strips along the radius, it is the **radial vane** type. If they are curved pieces, one inside the other, it is the **concentric (co-axial) vane** type. The radial vane type is the most **sensitive** of all moving-iron meters and has the most **linear** scale.

Now the important question: **what happens when the current reverses?**

- Attraction: the coil's poles swap, and so do the poles it makes in the soft iron. It still attracts.
- Repulsion: both irons swap their poles together. They still repel.

The push never changes direction. So the same meter works on **dc and ac**. That was the whole aim. ("Soft" iron is used because it gains and loses its magnetism easily, 100 times a second.)

The coil is fixed, so no current has to pass through the springs. The wire can be thick, and the meter survives rough use. Control is by springs. Damping is by **air friction**, because this field is weak and a damping magnet would upset it.

```remember
- Moving iron works on **both dc and ac**: reverse the current and the force keeps its direction.
- Attraction type, repulsion type (radial vane: **most sensitive and most linear**; concentric vane).
- Fixed coil, spring control, **air-friction** damping. Cheap and rugged.
```

## Deflecting torque

How strong is the push? The pull needs two things: a magnet (the coil) and a magnetised iron. The current makes the coil's field, **and** the same current magnetises the iron. Double the current and both double. Two times two is **four** times the force. So $T_d \propto I^2$.

The exact formula comes from energy. A coil of inductance $L$ stores $\tfrac12LI^2$. When the iron moves further in, $L$ rises, because iron helps the flux. The torque is how fast this stored energy changes with angle:

```formula
$$T_d = \frac12 I^2\,\frac{dL}{d\theta}\qquad \Big(\text{N m, with } \tfrac{dL}{d\theta}\text{ in H/rad}\Big)$$
With a spring, $T_c = k\theta$, so at rest:
$$\theta = \frac{I^2}{2k}\,\frac{dL}{d\theta}$$
- Current doubled: force **four** times.
```

Because $\theta$ goes with $I^2$, the scale is not uniform. Suppose 10 A gives 90°. Then 5 A gives a quarter of that, about 22°, and 2 A gives under 4°. The low readings are **crowded together** at the start. By shaping the iron, so that $dL/d\theta$ gets smaller as $\theta$ grows, makers open up the scale.

```example Worked example 1: rate of change of inductance
A moving-iron ammeter produces a full-scale torque of 240 μN m with a deflection of 120° at 10 A. Find $dL/d\theta$ at full scale.
:::given $\given{T_d = 240 \times 10^{-6}}$ N m, $\given{I = 10}$ A
:::find $dL/d\theta$
:::idea The iron is pulled to where the inductance is larger. How fast L grows gives the torque.
:::step Formula rearranged. $\fx{dL/d\theta = 2T_d/I^2}$
$\dfrac{2 \times 240 \times 10^{-6}}{10^2}$
:::step Top.
$480 \times 10^{-6}$
:::step Divide by 100.
$4.8 \times 10^{-6}$ H/rad
:::answer $\ans{4.8\ \mu\text{H/rad}}$
The 120° is not needed: the torque already gives it.
:::more **Look at the size:** 4.8 µH per radian: tiny: the coil has perhaps 100 µH, and it changes only by some µH from zero to full scale.

**Wrong turns**
- $\dfrac{T}{I^2}$ without the 2.
- Dividing by 120°.

**Per degree:** 0.084 µH.

**What follows for the scale?** $\theta = \dfrac{I^2}{2k}\dfrac{dL}{d\theta}$: if dL/dθ were constant, the scale would be quadratic: crowded at the beginning. By shaping the iron one makes it nearly even in the upper part.

**Why ac and dc?** I²: the direction does not matter: average torque ∝ average of i²: true rms ✓.

**Errors of this type:** hysteresis (reads differently going up and down on dc), stray fields, frequency (the coil's own inductance in a voltmeter), heating.
:::remember **T = ½I² dL/dθ.** The angle is only there to confuse.
```

```example Worked example 2: deflection from an inductance law
The inductance of a moving-iron ammeter is $L = (10 + 3\theta - \tfrac14\theta^2)$ μH, $\theta$ in radians. The spring constant is $25 \times 10^{-6}$ N m/rad. Find the deflection for 5 A.
:::given $\given{L = 10 + 3\theta - \theta^2/4}$ μH, $\given{k = 25}$ μN m/rad, $\given{I = 5}$ A
:::find $\theta$
:::idea The needle stops where the pull of the iron equals the pull of the spring.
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
:::more **In micro-units everything stays small and whole:** µH/rad × A² = µN·m ✓. So write "all in µ" and forget the powers of ten.

**Wrong turns**
- Derivative of $\frac14\theta^2$: $\frac12\theta$ ✓, not $\frac14\theta$.
- Dropping the θ on the left: 37.5/25 = 1.5 rad: the usual wrong option.
- Degrees: 1.2 rad = 69°.

**Check:** left: $12.5\times(3 - 0.6) = 30$; right: $25\times1.2 = 30$ ✓. Always put the result back: ten seconds.

**At 10 A:** $50(3 - 0.5\theta) = 25\theta$: θ = 3 rad? $150 = 50\theta$ ✓: four times the torque, but only 2.5 times the deflection: the scale is less than quadratic: that is what the −θ²/4 is for.
:::remember **½I² dL/dθ = kθ.**
```

## Reading of an MI meter: rms

On ac the push is always one way, but it throbs: strong at each peak and nothing at each zero. The heavy pointer cannot follow, so it settles at the **average of $i^2$**. The scale is marked with the square root of that. And "the square **root** of the **mean** of the **square**" is exactly the **rms** value.

For a current with a dc part and several sine parts, square each part and add. A sine of peak $I_m$ has rms $I_m/\sqrt2$, so it gives $I_m^2/2$.

```formula
For $i = I_0 + I_1\sin\omega t + I_2\sin2\omega t + \dots$ (peaks $I_1, I_2$):
$$I_{rms} = \sqrt{I_0^2 + \frac{I_1^2}{2} + \frac{I_2^2}{2} + \dots}$$
- **MI** reads this rms value; a **PMMC** in the same wire reads only $I_0$.
- A minus sign or a phase angle in a sine term does not matter: it is squared.
- Ramp, triangle or saw-tooth of peak $V_m$ (from zero): rms $= V_m/\sqrt3$. Square wave: rms = peak.
```

```example Worked example 3: PMMC and MI in series
A current $i = 18 + 10\sin\omega t + 7\sin2\omega t$ A passes through a PMMC and a moving-iron ammeter in series. Find both readings.
:::given $\given{I_0 = 18}$, $\given{I_1 = 10}$, $\given{I_2 = 7}$ A (peaks)
:::find PMMC and MI readings
:::idea The PMMC only sees the steady part. The moving iron feels the square, so everything.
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
:::more **Two eyes:** the PMMC eye sees only the calm level of the sea; the moving-iron eye sees the waves too.

**Wrong turns**
- $18 + 10 + 7$.
- $18^2 + 10^2 + 7^2$ without halves: 21.8.
- rms of the parts first: 18, 7.07, 4.95, then plain sum: 30.

**Other instruments in the same circuit:** hot wire and electrodynamic: 20 A (rms). Rectifier type: average of |i|: since i never gets negative (18 > 17): 18 × 1.11 = 20 (by chance!).

**Without dc:** PMMC zero, MI 8.6 A. A popular trap: "a PMMC in an ac circuit shows zero", though it may burn.

**The ac part alone:** $\sqrt{398.5 - 324} = 8.63$ ✓.
:::remember **MI: √(I₀² + I₁²/2 + I₂²/2).**
```

```example Worked example 4: saw-tooth on an MI voltmeter
A saw-tooth voltage rises from 0 to 100 V in 20 ms, falls to 0 and repeats. What does an MI voltmeter read?
:::given ramp $0 \to \given{100}$ V, period $\given{20}$ ms
:::find rms
:::idea A moving-iron meter shows rms. A ramp's rms is its peak over √3.
:::step For a ramp $v = 100\,t/T$, the average of $v^2$ is one-third of the peak squared.
$\dfrac{100^2}{3} = \dfrac{10\,000}{3}$
:::step Square root.
$\dfrac{100}{\sqrt3}$
:::step $\sqrt3 \approx 1.732$.
$100/1.732 \approx 57.7$ V
:::answer $\ans{\approx 57.7\ \text{V}}$
:::more **Compare the readings on this voltage**

| instrument | shows |
|---|---|
| moving iron | 57.7 |
| PMMC | 50 |
| rectifier type (scale for sines) | 55.5 |
| peak meter | 100 |

**Wrong turns**
- 70.7: for a sine.
- Period and frequency (50 Hz) used: not needed.

**Where does the third come from?** $\int_0^1x^2dx = \frac13$. The place where it is needed again and again: ripple of choppers, magnetising current, triangle generator.

**A saw-tooth from −50 to +50:** rms $50/\sqrt3 = 28.9$; PMMC 0.

**A small doubt:** the coil of a real MI voltmeter has inductance: for the sharp edges of a saw-tooth it reads a little too low. In the exam: ideal.
:::remember **Saw-tooth and triangle: V_m/√3.**
```

```watchout
The **needle's angle** goes with the square, but the **printed numbers** already allow for that. A moving-iron voltmeter that takes 1 mA at 100 V has 100 kΩ. At 0.5 mA the voltage is 50 V, and the meter reads **50 V**, not 25 V. (The needle is at a quarter of its full swing, and the maker has printed 50 there.)
```

## Errors of moving-iron meters

Iron brought us ac. Iron also brings most of this meter's faults. Follow each from its cause.

**Hysteresis.** Iron keeps a little of its magnetism. On dc, bring the current **down** from 10 A to 5 A and the iron is still slightly magnetised from before, so the push is a bit stronger than it should be. The meter reads **higher on the way down** than on the way up. Cure: a nickel-iron alloy with a thin hysteresis loop, worked at low flux.

**Stray fields.** The meter's own field is weak, so a cable or magnet nearby can change the reading. Cure: an iron case as a shield.

**Heating.** The coil is copper and it warms up. In a voltmeter its resistance then rises, the current falls and the meter reads **low**. Cure: make most of the resistance manganin (swamping). This meter also uses more power than a PMMC, because it must make its own field. A low-range voltmeter is worst: the ampere-turns needed are the same, but there are few volts to push them.

**Frequency.** The coil has inductance, so its reactance $\omega L$ grows with frequency. In a voltmeter that means less current, so it reads **low** at high frequency. Eddy currents in nearby metal parts make it worse. Cure: a small **capacitor across part of the series resistance**. Its lead cancels the coil's lag.

### Up to what frequency is it safe?

Here two numbers are in use, and you should know both.

- Ordinary books say that an uncompensated moving-iron meter is good only at power frequencies, up to about **125 Hz**.
- With the capacitor compensation above, the range goes up to a few kHz. APSC asked this in the UTO 2025 paper with the options 1000 Hz, 5 kHz, 1500 Hz and 2000 Hz, and its official key says **5 kHz**.

So if 125 Hz is among the options, the question means the plain meter. If the options are in kilohertz, as in that paper, follow the key: 5 kHz.

```remember
- **Hysteresis** (dc): reads **higher for descending** values. Cure: nickel-iron alloy.
- **Stray field**: iron shield. **Self-heating**: a voltmeter reads low.
- **Frequency**: $\omega L$ and eddy currents make a voltmeter read low; cure is a capacitor across part of the series resistance. Limit: about 125 Hz without compensation (books); **5 kHz** in the APSC UTO 2025 key.
- More power taken than a PMMC, most of all in a **low-range voltmeter**.
```

```example Worked example 5: self-heating error
An MI instrument with full-scale current 100 mA is made into a 250 V voltmeter with a series resistance of zero temperature coefficient. The coil is 320 Ω at 20 °C and rises to 369 Ω after carrying 100 mA for a long time. Find the error when 250 V is applied continuously.
:::given $\given{I_{fs} = 0.1}$ A, $\given{V = 250}$ V, coil $\given{320 \to 369\ \Omega}$
:::find % error
:::idea The coil warms up and its resistance grows, so less current flows and it reads low. The large series resistor hides most of it.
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
:::more **The large resistor protects:** the coil alone changes by 15%; but it is only an eighth of the whole: so 2% remain.

**Wrong turns**
- $\dfrac{49}{320} = 15\%$.
- Sign: more resistance → less current → reads **low**.

**What is meant by "zero temperature coefficient"?** Manganin: does not change: called swamping resistance. The larger its share, the better: on the 500 V range only 1% error, on 50 V (500 Ω in all) nearly 10%: low ranges suffer most.

**Short time measurement:** cold: no error. So press the button, read, release.

**Quick estimate:** ΔR/R = 49/2500 = 1.96% ✓.

**Is the deflection proportional to the current?** In an MI meter to I², but its scale is marked for this: so the **reading** goes with I ✓.
:::remember **Error ≈ ΔR/R_total.**
```

## PMMC and moving iron side by side

| | PMMC | Moving iron | Why |
|---|---|---|---|
| What makes the field | permanent magnet | the current itself | |
| Torque | $\propto I$ | $\propto I^2$ | in MI the current does both jobs |
| Works on | dc only | dc and ac | $I^2$ is never negative |
| Reads | average | rms | the pointer averages $i$ or $i^2$ |
| Scale | uniform | crowded at the start | $\theta \propto I$ or $I^2$ |
| Damping | eddy current | air friction | strong field or weak field |

## How the exam asks it

- $T_d = \frac12 I^2\,dL/d\theta$. Current doubled, force four times.
- dc and ac; reads rms; scale crowded at the start; air damping.
- $18 + 10\sin\omega t + 7\sin2\omega t$: PMMC 18 A, MI about 20 A.
- Reads higher for descending values. Radial vane repulsion type: most sensitive, most linear.

**Typical GATE-style question:** The scale of a moving-iron meter is (A) uniform (B) cramped at the start (square law) (C) logarithmic (D) cramped at the end. Answer: (B)
