A converter is a load on the ac mains, and not a nice one. With a large inductor on the dc side, the current it draws is a set of **rectangular blocks**, not a sine. Two things follow. The current carries **harmonics** (multiples of 50 Hz), which disturb other users of the supply. And the **power factor** is lower than the $\cos\phi$ you would expect, because the harmonics add to the rms current but carry no power. This note shows how to find the power factor, the fundamental and the harmonics of each converter's input current.

## Power factor when the current is not a sine

The supply voltage is a pure sine, $v_s = \sqrt2V_s\sin\omega t$. The current is $i_s = \sqrt2I_1\sin(\omega t - \phi_1) + \sqrt2I_3\sin(3\omega t - \phi_3) + \ldots$

Real power is the average of $v_si_s$. A product of two sines of **different** frequencies averages to zero over a cycle. So only the fundamental of the current, which has the same frequency as the voltage, gives power:

$$P = V_sI_1\cos\phi_1$$

The apparent power uses the **total** rms current, $I = \sqrt{I_1^2 + I_3^2 + I_5^2 + \ldots}$:

$$\text{pf} = \frac{P}{V_sI} = \frac{I_1}{I}\cos\phi_1$$

```formula
$$\text{Power factor} = \underbrace{\frac{I_1}{I}}_{\text{distortion factor}}\times\underbrace{\cos\phi_1}_{\text{displacement factor}}$$
- **Distortion factor** $I_1/I$: how close the current is to a sine (1 for a pure sine).
- **Displacement factor** $\cos\phi_1$: the angle between the voltage and the **fundamental** of the current.
- **Total harmonic distortion** $\text{THD} = \dfrac{\sqrt{I^2 - I_1^2}}{I_1}$, so the distortion factor $= \dfrac{1}{\sqrt{1 + \text{THD}^2}}$.
Peak values may be used instead of rms values in the ratio, as long as all of them are peak.
```

<!-- paper: 2022 -->
```example Worked example 1: power factor from a current with harmonics
:::given
$v(t) = 230\sqrt2\sin\omega t$; $i(t) = 10\sin(\omega t - \pi/3) + 4\sin(3\omega t - \pi/6) + 3\sin(5\omega t - \pi/3)$.
:::find
Input power factor.
:::idea Two losses: the current is not a clean sine, and it comes late.
:::step Distortion factor (peaks)
$\dfrac{10}{\sqrt{10^2 + 4^2 + 3^2}} = \dfrac{10}{11.18} = 0.894$
:::step Displacement factor
$\cos60° = 0.5$ (lagging)
:::step Multiply
$0.894\times0.5 = 0.447$
:::answer
**0.45 lag.** 0.5 is only the displacement factor.
:::more **A late guest who also brings strangers:** both spoil the party.

**Wrong turns**
- 0.5.
- rms of v's harmonics looked for: none.
- 10/(10 + 4 + 3).
- Peaks 10√2? "10 sin": peak 10 ✓ the root cancels.

**Direct:** P = 230 · (10/√2) · 0.5 = 813 W; S = 230 · (11.18/√2) = 1818: 0.447 ✓.

**THD:** 5/10 = 50%: 1/√1.25 = 0.894 ✓: pf = cos φ₁/√(1 + THD²): the other form.

**Lagging?** From the fundamental.

**What can a capacitor repair?** Only the 60°: up to 0.894; harmonics even get worse (resonance): for the rest one needs a filter.

**√125 = 11.18** and 0.894, 0.447: well-known neighbours of √5.
:::remember **pf = (I₁/I)·cos φ₁.**
```

<!-- paper: 2025 -->
```example Worked example 2: a second one, with a 30° shift
:::given
$v(t) = 300\sin\omega t$ V; $i(t) = 10\sin(\omega t - \pi/6) + 2\sin(3\omega t + \pi/6) + \sin(5\omega t + \pi/2)$ A.
:::find
Input power factor.
:::idea The same with other numbers. Peaks may be used, as all have the same √2.
:::step Distortion factor
$\dfrac{10}{\sqrt{100 + 4 + 1}} = 0.976$
:::step Displacement factor
$\cos30° = 0.866$
:::answer
**0.845.** The phase angles of the 3rd and 5th harmonics do not matter.
:::more **Same recipe, less salt.**

**Wrong turns**
- 0.866.
- Signs + π/6 of the third put in.
- 300 needed.

**P** = ½ · 300 · 10 · 0.866 = 1299 W: ½ since peaks ✓.

**THD** = √5/10 = 22.4%.

**In a table:** THD 10%: 0.995; 20%: 0.98; 30%: 0.958; 48%: 0.90; 100%: 0.707: distortion hurts the pf only when it is large; displacement hurts at once.

**Which device is like this?** Three-phase bridge with overlap.

**A cheap meter** measures cos φ₁ (0.866), an energy analyser 0.845: two "power factors": the bill in India uses kWh/kVAh: depends on the meter's method.

**Head:** 10/10.25 ✓ 0.976.
:::remember **I = √(I₁² + I₃² + I₅²).**
```

<!-- paper: 2026 -->
```example Worked example 3: fundamental in phase, but pf below 1
:::given
$v_s = 325\sin(2\pi50t)$ V; $i = 12\sin(2\pi50t) + 9\sin(2\pi150t)$ A.
:::find
Load power factor.
:::idea The fundamental is right in step, but the 3rd harmonic fills the wire without doing work.
:::step Displacement factor
the fundamental is in phase: $\cos0 = 1$
:::step Distortion factor
$\dfrac{12}{\sqrt{12^2 + 9^2}} = \dfrac{12}{15} = 0.80$
:::answer
**0.80.** "In phase" does not mean unity power factor when harmonics flow.
:::more **In step, but with a noisy crowd behind.**

**Wrong turns**
- 1.
- 12/21.
- 0.64: squared: power share.

**3-4-5** ✓.

**P** = ½ · 325 · 12 = 1950 W.

**THD** = 75%: a computer power supply without PFC: exactly such a current: narrow pulses at the peak.

**In a three-phase office:** the third harmonics of three phases add in the neutral: 3 × 9/√2 = 19 A against 10.6 A per phase (rms): neutral hotter than the phases: burnt neutrals in the 1990s: a real story.

**Remedy:** active PFC (boost converter): THD < 5%.

**"Load power factor"** is always P/S ✓.
:::remember **In phase is not yet pf 1.**
```

```example Worked example 4: power factor and active power
:::given
$v_i = 100\sqrt2\sin(100\pi t)$ V; $i_i = 10\sqrt2\sin(100\pi t - \pi/3) + 5\sqrt2\sin(300\pi t + \pi/4) + 2\sqrt2\sin(500\pi t - \pi/6)$ A.
:::find
(i) Input power factor; (ii) active power drawn.
:::idea A sine voltage only makes power with the current of its own frequency.
:::step rms values
$V = 100$ V; $I_1 = 10$ A; $I = \sqrt{100 + 25 + 4} = 11.36$ A
:::step Power factor
$\dfrac{10}{11.36}\times\cos60° = 0.880\times0.5 = 0.44$
:::step Active power (fundamental only)
$P = 100\times10\times\cos60° = 500$ W
:::answer
**(i) 0.44; (ii) 500 W.** The 3rd and 5th harmonic currents carry no power, because the voltage has no 3rd or 5th harmonic.
:::more **Different tunes earn no money together.**

**Wrong turns**
- P = V·I·pf with I₁: right only as VI₁cos φ₁ or VI·pf: 100 × 11.36 × 0.44 = 500 ✓ both.
- Harmonic powers added.
- V = 141.

**Q₁** = 866 VAr; distortion power D = √(1136² − 500² − 866²) = 539 VA: S² = P² + Q² + D²: three-dimensional box: theory question.

**If the voltage also had 5th harmonic** 10 V: adds 10 × 2 × cos(their angle).

**Loss in the line:** ∝ 129 instead of 100: +29% for no benefit.

**THD** = √29/10 = 53.9%.

**NAT tip:** give 0.44 and 500: keep more digits inside.

**Resistance of the wires** at 250 Hz a bit higher: skin.
:::remember **P = V·I₁·cos φ₁.**
```

## Single-phase full converter: square-wave current
<!-- exam: apsc -->

With a constant $I_d$, the supply current is $+I_d$ while T1, T2 conduct ($\alpha$ to $\pi + \alpha$) and $-I_d$ while T3, T4 conduct. It is a **square wave** of height $I_d$, delayed by $\alpha$.

Fourier series of a square wave of height $I_d$: only odd harmonics, peak $\dfrac{4I_d}{n\pi}$. So:

```formula
- Total rms: $I = I_d$.
- Fundamental rms: $I_1 = \dfrac{4I_d}{\pi\sqrt2} = \dfrac{2\sqrt2}{\pi}I_d = 0.9I_d$; the $n$th harmonic is $I_1/n$.
- Distortion factor $= 0.9$; displacement factor $= \cos\alpha$ (the square wave is delayed by $\alpha$).
$$\text{pf} = 0.9\cos\alpha$$
THD $= \sqrt{1/0.9^2 - 1} = 48.3\,\%$.
```

```example Worked example 5: power factor at 30°
:::given
Single-phase fully controlled (thyristor) bridge on 230 V, 50 Hz, delivering a constant, ripple-free 10 A at a firing angle of 30°.
:::find
Power factor at the ac mains.
:::idea The square current gives 0.9, the delay cos α.
:::step Distortion factor of a square wave
$0.9$
:::step Displacement factor
$\cos30° = 0.866$
:::step Multiply
$0.9\times0.866 = 0.78$
:::answer
**0.78.** 0.87 is only $\cos\alpha$ and 0.9 only the distortion factor; the 230 V and 10 A are not needed.
:::more **Two brakes: shape 0.9 and delay.**

**Wrong turns**
- 0.87; 0.9.
- cos 15°: that is the semi-converter's displacement.
- 230, 10 used.

**Semi at 30°:** I₁ = 0.9I cos 15°, I = I√(150/180): pf = 0.9 · 0.966²/0.913 = 0.92: better ✓: usual comparison: 0.78 against 0.92.

**Three-phase full:** 0.955 cos α = 0.827.

**At α = 60°:** 0.45: slow-running dc drives are a plague for the network.

**By power:** V₀ = 207 · 0.866 = 179 V × 10 = 1793/2300 = 0.78 ✓.

**For all full converters:** pf ∝ V_dc: half voltage, half pf: easy to keep.
:::remember **Full converter: 0.9 cos α.**
```

```example Worked example 6: power factor from the output
:::given
Single-phase fully controlled converter on 230 V, 50 Hz, giving 180 V average at a constant 10 A. No source impedance.
:::find
Power factor of the ac mains.
:::idea All power that goes in comes out as V·I.
:::step dc power
$180\times10 = 1800$ W
:::step Apparent power (supply rms current = $I_d$ = 10 A)
$230\times10 = 2300$ VA
:::step pf $= P/S$
$1800/2300 = 0.783$
:::answer
**0.78.** The same as $0.9\cos\alpha$ with $\cos\alpha = 180/207 = 0.870$.
:::more **What comes out must have gone in:** no need to look inside.

**Wrong turns**
- 180/207 = 0.87.
- pf = 0.9 only.
- Losses guessed.

**General and quick:** pf = V_dc/V_s (single-phase, constant I) ✓ 180/230; three-phase: V_dc/(√3 · V_L · 0.816) = V_dc/(1.414V_L).

**With overlap** the method holds, if V_dc is the true one (and the rms slightly smaller).

**With semi-converter:** I_s = I_d√(1 − α/π): V_dc/V_s/√(1 − α/π).

**For a battery load, no L:** power = E·I_avg + R·I_rms².

**α** = 29.6°.

**This way is safer** than memorised pf formulas: P is always known on the dc side, S needs only one rms.
:::remember **pf = V_dcI_dc/(V_sI_dc).**
```

## Single-phase semi-converter: quasi-square current

In a semi-converter the load free-wheels from $0$ to $\alpha$ in each half, and the supply gives **no** current then. So the supply current is $+I_d$ from $\alpha$ to $\pi$, zero to $\pi + \alpha$, $-I_d$ to $2\pi$: a **quasi-square wave** of width $\pi - \alpha$ (see the semi-converter figure in *Single-phase full and semi converters*).

Its fundamental. The wave has half-wave symmetry, so use one half and double:

$$a_1 = \frac{2}{\pi}\int_\alpha^\pi I_d\cos\theta\,d\theta = -\frac{2I_d}{\pi}\sin\alpha, \qquad b_1 = \frac{2}{\pi}\int_\alpha^\pi I_d\sin\theta\,d\theta = \frac{2I_d}{\pi}(1 + \cos\alpha)$$

$$\text{Peak} = \frac{2I_d}{\pi}\sqrt{\sin^2\alpha + (1 + \cos\alpha)^2} = \frac{2I_d}{\pi}\sqrt{2 + 2\cos\alpha} = \frac{2I_d}{\pi}\cdot2\cos\frac{\alpha}{2}$$

and its phase lag is $\tan^{-1}\dfrac{\sin\alpha}{1 + \cos\alpha} = \dfrac{\alpha}{2}$: the middle of the block.

```formula
- Fundamental: peak $\dfrac{4I_d}{\pi}\cos\dfrac{\alpha}{2}$, rms $I_1 = \dfrac{2\sqrt2}{\pi}I_d\cos\dfrac{\alpha}{2} = 0.9I_d\cos\dfrac{\alpha}{2}$.
- Total rms: $I = I_d\sqrt{\dfrac{\pi - \alpha}{\pi}}$ (the current is on for a fraction $(\pi - \alpha)/\pi$ of the time).
- Displacement factor $= \cos\dfrac{\alpha}{2}$: better than a full converter's $\cos\alpha$.
$$\text{pf} = \frac{I_1}{I}\cos\frac{\alpha}{2} = \frac{\sqrt2(1 + \cos\alpha)}{\sqrt{\pi(\pi - \alpha)}}$$
```

```example Worked example 7: fundamental of a semi-converter's current
:::given
Supply current of a semi-converter: quasi-square, height $I_0 = 20$ A, on from $30°$ to $180°$ (and $-20$ A from $210°$ to $360°$).
:::find
rms value of its fundamental.
:::idea A shorter block has a smaller fundamental.
:::step $I_1 = 0.9003I_0\cos(\alpha/2)$
$0.9003\times20\times\cos15°$
:::step Numbers
$18.006\times0.9659 = 17.39$ A
:::answer
**17.39 A.** Using $\cos\alpha$ instead of $\cos(\alpha/2)$ gives 15.59 A.
:::more **A shorter plank makes a smaller wave.**

**Wrong turns**
- 15.59.
- 20 × √(150/180) = 18.26: total rms.
- cos 30/2 mistaken.

**From Fourier:** block of width 180° − α: b₁ = (4I/π) sin(width/2) = (4I/π) cos(α/2) ✓ one formula for all blocks: 120°: sin 60° ✓ 0.78.

**Shift of the fundamental:** centre of the block at 105° instead of 90: α/2 = 15° lag ✓.

**Third harmonic:** (4I/3π)|cos(45°)|: 0.3 · 20 · 0.707 = 4.2 A; vanishes at α = 60° ✓.

**DF** = 17.39/18.26 = 0.952: better than full's 0.9.

**pf** = 0.952 × 0.966 = 0.92 ✓.

**At 90°:** 12.7 A.
:::remember **0.9I cos(α/2).**
```

<!-- paper: 2022 -->
```example Worked example 8: amplitude of the fundamental
:::given
Single-phase semi-converter (two thyristors and two diodes), ripple-free $I_{dc} = 15$ A, delay angle $45°$.
:::find
Amplitude (peak) of the fundamental of the source current.
:::idea "Amplitude" means peak, not rms.
:::step Peak $= \dfrac{4I_d}{\pi}\cos\dfrac{\alpha}{2}$
$\dfrac{4\times15}{\pi}\cos22.5° = 19.10\times0.9239$
:::answer
**17.64 A.** The rms value would be 12.48 A; read "amplitude" as peak.
:::more **Summit or mean height?** Ask what "amplitude" means.

**Wrong turns**
- 12.48.
- 15 × 0.9239.
- 13.5 · cos 45.

**19.1 A** would be at α = 0: larger than 15: the first sine sticks out ✓ 1.27.

**Words:** amplitude = peak; effective = rms; "magnitude" → look at the options.

**In options** both 17.64 and 12.48 stand.

**5th harmonic amplitude:** (4 · 15/5π)|cos(112.5°)| = 1.46 A; 3rd: 6.37 · |cos 67.5°| = 2.44.

**Displacement:** cos 22.5° = 0.924.

**rms total:** 15√(135/180) = 13 A: DF 0.96.

**Best angle for the 3rd to vanish:** 60°; 5th: 36°, 108°.
:::remember **4I/π · cos(α/2).**
```

<!-- paper: 2024 -->
```example Worked example 9: fundamental rms over total rms
:::given
Single-phase half-controlled bridge, ripple-free load current, $\alpha = 60°$.
:::find
Ratio of the rms fundamental to the total rms input current.
:::idea The block of 120° is the same as in the three-phase bridge.
:::step Fundamental
$I_1 = 0.9003I_d\cos30° = 0.7797I_d$
:::step Total rms
$I = I_d\sqrt{(180 - 60)/180} = 0.8165I_d$
:::step Ratio
$0.7797/0.8165 = 0.955$
:::answer
**0.955.** (At $60°$ the block is $120°$ wide, the same shape as a 3-phase line current, which also gives $3/\pi = 0.955$.)
:::more **A block cut to 120° has lost its third voice:** nearly a sine.

**Wrong turns**
- 0.9: full converter.
- 0.866: displacement.
- 0.78: relative to I_d.

**THD:** 31% ✓ √(1/0.955² − 1).

**pf** = 0.955 × cos 30° = 0.827: equal to a three-phase bridge at α = 30° ✓.

**DF against α:**

| α | DF |
|---|---|
| 0 | 0.900 |
| 30° | 0.952 |
| 47° | about 0.96 (best) |
| 60° | 0.955 |
| 90° | 0.900 |

**So the semi-converter's shape is best near 47°.**

**What is left at 60°?** 5, 7, 11, 13.

**Connection of chapters:** single-phase inverter with 120° pulses: same block, same numbers.
:::remember **3/π = 0.955.**
```

## Three-phase full converter: six-step current
<!-- exam: gate -->

Each line current is $+I_d$ for $120°$, zero for $60°$, $-I_d$ for $120°$, zero for $60°$, delayed by $\alpha$. Using the quasi-square result with a block width of $120°$ (that is, the "$\alpha$" of that formula $= 60°$):

```formula
- Fundamental rms: $I_1 = 0.9I_d\cos30° = \dfrac{\sqrt6}{\pi}I_d = 0.78I_d$.
- Total rms: $I = \sqrt{\tfrac23}I_d = 0.816I_d$.
- Distortion factor $= \dfrac{3}{\pi} = 0.955$; THD $= \sqrt{(0.816/0.78)^2 - 1} = 31\,\%$.
- Displacement factor $= \cos\alpha$; $\text{pf} = 0.955\cos\alpha$.
- Harmonics: no even ones and **no triplens**. Orders $n = 6k \pm 1$: 5, 7, 11, 13, ...; size $I_1/n$.
- In general a $p$-pulse converter has input harmonics of order $kp \pm 1$: a 12-pulse converter starts at the 11th.
```

```example Worked example 10: THD and fundamental of a 3-phase converter
:::given
3-phase fully controlled bridge, constant ripple-free load current 10 A, $\alpha = 30°$.
:::find
%THD and the rms fundamental of the input current.
:::idea The line current keeps its shape and only slides with α.
:::step Fundamental
$I_1 = 0.78\times10 = 7.80$ A
:::step Total rms
$I = 0.816\times10 = 8.16$ A
:::step THD
$\dfrac{\sqrt{8.165^2 - 7.797^2}}{7.797} = \dfrac{2.42}{7.80} = 0.31$
:::answer
**31 % and 7.8 A.** $\alpha$ does not change either: it only shifts the current.
:::more **The same coat, only worn later.**

**Wrong turns**
- 0.78 × cos 30°.
- THD 48%: single-phase.
- 2.42/8.16 = 29.6%: divide by the fundamental, not by the total.

**Harmonics:** I₅ = 1.56, I₇ = 1.11, I₁₁ = 0.71 A: = 7.8/n ✓ √(sum) about 2.4.

**What does α change?** Only displacement (cos 30°) and V_dc.

**pf** = 0.955 × 0.866 = 0.827.

**With filter for 5th and 7th:** remaining: √(2.42² − 1.56² − 1.11²) = 1.48 A: 19%; 12-pulse: 15%; 24-pulse: 7.6%.

**Limits:** IEEE 519: 5 to 20% depending on the strength of the network.

**Remember four numbers:** 0.816, 0.78, 0.955, 31%.
:::remember **0.78I, THD 31 %.**
```

```example Worked example 11: lowest harmonic of a six-pulse converter
:::given
Six-pulse thyristor bridge on a balanced 3-phase, 50 Hz source; constant dc current.
:::find
Lowest harmonic in the ac input current.
:::idea Six pulses kill the 3rd and leave 5 and 7.
:::step Orders $6k \pm 1$
5, 7, 11, 13, ...
:::step Lowest
$5\times50 = 250$ Hz
:::answer
**250 Hz.** 300 Hz is the lowest ripple in the **output voltage**, not in the input current.
:::more **A six-step dance tolerates no waltz (3).**

**Wrong turns**
- 150: 3rd: cancels: 120° blocks have none.
- 300.
- 100.

**Sequence:** 5th: negative (runs backward), 7th: positive: both meet in the rotor frame of a generator as 6th: rotor heating.

**p-pulse in general:** current pk ± 1, voltage pk.

**Sizes:** 20%, 14%, 9%, 8%.

**When would the 3rd or 2nd appear?** Unequal firing, unbalanced mains, overlap differences: sign of a fault.

**Filter tuned** to 250 Hz (slightly below: 235), 350, high-pass for the rest: HVDC station.

**In Hz at 60 Hz mains:** 300.

**12-pulse:** 550 Hz.
:::remember **Current: 6k ± 1. Voltage: 6k.**
```

### Converter fed through a star-delta transformer

When the bridge is fed from the **delta** winding of a transformer, the line currents of the delta ($\pm I_o$ blocks of $120°$) are not the winding currents. In a delta, a line current is the difference of two winding currents, and the three winding currents add to zero. Solving gives the winding current $i_{ab} = (i_a - i_b)/3$. It is a **stepped** wave with levels $\pm\tfrac13I_o$ and $\pm\tfrac23I_o$, changing every $60°$.

The star primary carries the winding current scaled by the turns ratio. For a ratio $1:K$ (primary : secondary turns), the primary current is $K$ times the secondary winding current.

```example Worked example 12: input current through a star-delta transformer
:::given
3-phase full converter fed through a star-delta transformer, ratio $1:K$; $\alpha = 30°$; load current constant at 1 p.u.; ideal transformer.
:::find
Shape of the input phase current $I_R$.
:::idea The delta winding splits the current into one third and two thirds.
:::step Delta winding current
steps of $\tfrac13$ and $\tfrac23$ p.u., six steps per cycle
:::step Primary (ratio $1:K$)
multiply by $K$: steps of $K/3$ and $2K/3$
:::answer
**A stepped wave with levels K/3 and 2K/3** (positive $K/3$, $2K/3$, $K/3$ in one half and the same negative in the other). A plain $120°$ block of $2K/3$ would be the line current with no delta winding.
:::more **A crowd let in by two staircases arrives in a gentler flow.**

**Wrong turns**
- 120° block.
- K/√3.
- Levels K and K/2.

**Where do ⅓ and ⅔ come from?** Between two terminals of the delta: one winding directly, two others in series: currents 2 : 1 ✓.

**rms:** √[(4 · (1/3)² + 2 · (2/3)²)/6] = √(12/54) = 0.471 (× K): line 0.816/√3 = 0.471 ✓ good check.

**THD the same 31%:** only phases of the 5th and 7th are turned by 180°: shape different, spectrum sizes equal ✓ surprising.

**Together with a star-star bridge:** 5th and 7th cancel: 12-pulse: THD 15%.

**α** only shifts.

**Same wave as** the phase voltage of a 180° inverter: ⅓, ⅔, ⅓ ✓: one picture for two chapters.
:::remember **Steps nearer to a sine: 12 pulses with a second bridge.**
```

```watchout
- pf $\ne$ displacement factor when the current has harmonics: multiply by $I_1/I$.
- Semi-converter: $\cos(\alpha/2)$ for the displacement, and the total rms falls as $\sqrt{(\pi - \alpha)/\pi}$.
- "Amplitude" means peak: $\sqrt2$ times the rms.
- Input current harmonics of a 6-pulse bridge: 5th and 7th first; output voltage ripple: 6th.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

```remember
- pf $=$ distortion factor $\times$ displacement factor.
- 1-phase full converter: pf $= 0.9\cos\alpha$ (0.78 at $30°$).
- 3-phase full converter: harmonics 5, 7, 11, 13; pf $= 0.955\cos\alpha$.
```

### What GATE asks
<!-- exam: gate -->

```remember
- From a Fourier series: pf $= \dfrac{I_1}{\sqrt{\sum I_n^2}}\cos\phi_1$; power only from the fundamental.
- Semi-converter: $I_1 = 0.9I_d\cos(\alpha/2)$, $I = I_d\sqrt{(\pi - \alpha)/\pi}$.
- 3-phase: $I_1 = 0.78I_d$, $I = 0.816I_d$, THD 31 %.
- Star-delta feed: stepped current $K/3$, $2K/3$.
```
