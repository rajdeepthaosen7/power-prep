A square-wave inverter has two faults. Its output voltage is fixed by the dc supply ($0.9V_{dc}$ for a full bridge), and its harmonics are large (the 3rd is a third of the fundamental). This note shows how the **same four switches**, switched in a smarter pattern, fix both: first with one pulse per half cycle, then by moving two legs against each other, and finally with **sinusoidal pulse-width modulation (PWM)**, the method almost every modern inverter uses.

## Why the voltage must be controlled
<!-- exam: apsc -->

Three everyday reasons:
- **The battery voltage changes.** A UPS battery drops from about 13 V to 10.5 V per 12 V block as it discharges, but the load still wants 230 V.
- **A motor needs voltage in step with frequency.** To run an induction motor slower, we lower the frequency; then the voltage must fall in proportion (constant $V/f$), or the motor's iron saturates.
- **The load wants a sine wave.** Harmonics heat motors, make noise and upset other equipment.

We could control the dc voltage before the inverter (a controlled rectifier or a chopper), but that needs a second converter. It is neater to control the voltage **inside** the inverter, by choosing **how long** each pulse lasts. That is pulse-width control.

## Single-pulse modulation

### How the bridge makes the zero level

A full bridge can give three output levels, not just two:
- S1 and S2 on: $v_{AB} = +V_{dc}$.
- S3 and S4 on: $v_{AB} = -V_{dc}$.
- **S1 and S3 on** (both top switches): A and B are both on the + rail, so $v_{AB} = 0$. (S4 and S2, both bottom switches, also give 0.)

So in each half cycle we can apply $+V_{dc}$ for only part of the time and **zero** for the rest. If the pulse is placed in the **middle** of the half cycle, with width $2d$, we get the **quasi-square** (single-pulse) wave. (With an inductive load, during the zero interval the current keeps circulating through one switch and the diode of the other switch on the same rail; the supply is simply bypassed.)

![Quasi-square output: a pulse of width 2d centred in each half cycle, zero elsewhere; dashed, its fundamental](fig:pe5-quasi)

### The harmonics of a single pulse

**Fourier series.** The wave is $+V$ from $\frac\pi2 - d$ to $\frac\pi2 + d$, zero elsewhere in the first half cycle, and the mirror image below in the second. It is odd and has half-wave symmetry, so again only odd sine terms:
$$b_n = \frac2\pi\int_{\pi/2 - d}^{\pi/2 + d}V\sin n\theta\,d\theta = \frac{2V}{n\pi}\left[\cos n\left(\tfrac\pi2 - d\right) - \cos n\left(\tfrac\pi2 + d\right)\right]$$
Using $\cos(A - B) - \cos(A + B) = 2\sin A\sin B$ with $A = n\pi/2$, $B = nd$:
$$b_n = \frac{4V}{n\pi}\sin\frac{n\pi}{2}\sin nd$$
For odd $n$, $\sin\frac{n\pi}{2} = \pm1$, so the size of the $n$th harmonic is
$$V_{n,peak} = \frac{4V}{n\pi}\sin nd, \qquad V_{1,rms} = \frac{4V}{\pi\sqrt2}\sin d = 0.9V\sin d$$

Check the ends: $d = 90°$ (pulse width 180°) gives $\sin d = 1$, the square wave again; $d = 0$ gives nothing. In between, **the width sets the voltage.**

**rms of the whole wave.** The wave is at $\pm V$ for $2d$ out of every $\pi$:
$$V_{rms} = V\sqrt{\frac{2d}{\pi}}$$

Many papers describe the same pulse another way:
- by the **zero gap** $\theta$ (or $\sigma$) at the start and end of each half cycle: the pulse runs from $\theta$ to $\pi - \theta$, so $d = 90° - \theta$ and $\sin d = \cos\theta$, giving $V_{1,peak} = \dfrac{4V}{\pi}\cos\theta$;
- by the **conduction angle** $\alpha = 2d$: $V_{1,peak} = \dfrac{4V}{\pi}\sin\dfrac\alpha2$.

```formula
$$V_{n,peak} = \frac{4V_{dc}}{n\pi}\sin nd \qquad V_{1,rms} = 0.9V_{dc}\sin d \qquad V_{rms} = V_{dc}\sqrt{\frac{2d}{\pi}}$$
- Pulse width $2d$, centred in the half cycle. Zero gap $\theta$ at each end: $d = 90° - \theta$.
- Harmonic $n$ is **removed** when $\sin nd = 0$, that is $nd = 180°$: pulse width $2d = \dfrac{360°}{n}$.
- 3rd removed at $2d = 120°$; 5th removed at $2d = 72°$ (or $144°$).
```

```example Worked example 1: a 120° pulse from 300 V
:::given
A single-phase full-bridge VSI is fed from a 300 V battery. A pulse of 120° duration is used in each half cycle.
:::find
The rms value of the fundamental component of the output voltage.
:::idea A narrower pulse holds a smaller fundamental.
:::step Half width
$2d = 120°$, so $d = 60°$, $\sin60° = 0.866$
:::step Fundamental rms
$0.9 \times 300 \times 0.866 = 270 \times 0.866$
:::answer
**234 V.** (The full square wave would give 270 V. As a bonus, $\sin(3 \times 60°) = 0$: a 120° pulse has no 3rd harmonic.)
:::remember **V₁ = 0.9V sin d, width 2d.** 120°: no 3rd.
```

```example Worked example 2: pulse width for a 75 % fundamental
:::given
A single-phase full-bridge VSI is controlled by unipolar PWM with one pulse per half cycle. The fundamental rms must be 75 % of the dc voltage.
:::find
The pulse width in degrees.
:::idea The same formula backward.
:::step Equation
$0.9\sin d = 0.75$, so $\sin d = 0.833$
:::step Angle
$d = 56.4°$
:::answer
Pulse width $2d = $ **112.8°** (official range 111 to 115). Forgetting to double $d$ gives the trap 56.4°.
:::remember **Do not forget to double d.**
```

```example Worked example 3: conduction angle 120° on a 1 V wave
:::given
An inverter's output is $+1$ V for a conduction angle $\alpha$ centred in the positive half cycle, $-1$ V for $\alpha$ centred in the negative half cycle, zero elsewhere. $\alpha = 120°$.
:::find
The rms fundamental of the output.
:::idea Read: is the peak asked or the rms?
:::step Peak
$\dfrac{4}{\pi}\sin\dfrac{120°}{2} = 1.273 \times 0.866 = 1.10$ V
:::step rms
$1.10/\sqrt2$
:::answer
**0.78 V.** (1.10 V is the peak, a trap option.)
:::remember **Peak (4V/π) sin(α/2), rms 0.9V sin(α/2).**
```

```example Worked example 4: zero gap for a modulation index of 0.8
:::given
A full bridge fed by 325 V dc makes a symmetric quasi-square wave: zero up to $\theta$, $+325$ V from $\theta$ to $\pi - \theta$, zero to $\pi + \theta$, $-325$ V to $2\pi - \theta$. The modulation index is defined as (peak of the fundamental of $v_{ab}$) ÷ (dc voltage).
:::find
$\theta$ for a modulation index of 0.8.
:::idea Here the zero piece θ is given instead of the width.
:::step Fundamental peak with a zero gap
$\dfrac{4V}{\pi}\cos\theta$
:::step Set the ratio
$\dfrac4\pi\cos\theta = 0.8$, so $\cos\theta = 0.2\pi = 0.628$
:::answer
$\theta = $ **51.07°** (official range 50 to 52). The 325 V does not matter: only the ratio does.
:::remember **cos θ, as d = 90° − θ.**
```

```example Worked example 5: THD of a 150° pulse
:::given
A single-phase VSI in single-pulse mode with a pulse width of 150° in each half cycle. THD $= \dfrac{\sqrt{V_{rms}^2 - V_1^2}}{V_1}$, with $V_1$ the fundamental rms.
:::find
The THD of the output.
:::idea The rms of the pulse needs only its width, the fundamental the sine.
:::step Whole rms
$V_{rms}^2 = V^2 \times \dfrac{150}{180} = 0.833V^2$
:::step Fundamental
$V_1 = 0.9V\sin75° = 0.9 \times 0.966 V = 0.870V$, so $V_1^2 = 0.756V^2$
:::step THD
$\dfrac{\sqrt{0.833 - 0.756}}{0.870} = \dfrac{0.278}{0.870} = 0.319$
:::answer
About **32 %**, the option **31.83 %**. (Less than the square wave's 48 %: the gaps take out some harmonics.)
:::remember **V_rms = V√(2d/π).**
```

### Removing a chosen harmonic

Since harmonic $n$ is proportional to $\sin nd$, we can **kill** any one harmonic by choosing $nd = 180°$. The everyday picture: the pulse then contains a whole number of full cycles of that harmonic, so its positive and negative halves cancel inside the pulse.

```example Worked example 6: pulse width with no 5th harmonic
:::given
The quasi-square output of Worked example 3, with conduction angle $\alpha$.
:::find
The $\alpha$ for which there is no 5th harmonic.
:::idea The harmonic is gone when it fits a whole number of times into the pulse.
:::step Condition
$\sin\dfrac{5\alpha}{2} = 0$, so $\dfrac{5\alpha}{2} = 180°$
:::answer
$\alpha = $ **72°**. (Also $\dfrac{5\alpha}{2} = 360°$, $\alpha = 144°$, works; 120° removes the 3rd instead.)
:::remember **nα/2 = 180°: α = 360°/n.**
```

```example Worked example 7: 3rd harmonic when the 5th is removed by 144°
:::given
A single-phase inverter in single-pulse PWM, pulse width $2d$ centred in each half cycle. The 5th harmonic is absent with a pulse width of 144°.
:::find
$V_{o3}/V_{o1\,max}$, where $V_{o1\,max}$ is the largest possible fundamental (full square wave).
:::idea Watch what one compares with: the fundamental now, or the largest possible.
:::step Check
$d = 72°$; $\sin(5 \times 72°) = \sin360° = 0$
:::step Third harmonic
$V_{o3} = \dfrac{4V}{3\pi}|\sin216°| = \dfrac{4V}{\pi} \times \dfrac{0.588}{3}$
:::step Ratio
$\dfrac{V_{o3}}{4V/\pi} = \dfrac{0.588}{3} = 0.196$
:::answer
**19.6 %.** (Dividing by the fundamental at this width, $\sin72° = 0.951$, gives 20.6 %: read which fundamental the question means.)
:::remember **V_n = (4V/nπ) sin nd.**
```

```example Worked example 8: 5th harmonic when the 3rd is removed
:::given
A single-phase inverter from 100 V dc is controlled by a quasi-square scheme: the output is zero for an angle $\sigma$ on each side of every zero crossing and $\pm100$ V in between. $\sigma$ is set to remove the 3rd harmonic entirely.
:::find
The 5th harmonic as a percentage of the fundamental.
:::idea The zero piece of 60° makes the pulse 120° and kills the 3rd.
:::step With a zero gap
$d = 90° - \sigma$, and for odd $n$ the size of harmonic $n$ is proportional to $\dfrac{|\cos n\sigma|}{n}$
:::step Remove the 3rd
$\cos3\sigma = 0$: $\sigma = 30°$ (a 120° pulse)
:::step Ratio
$\dfrac{|\cos150°|/5}{\cos30°} = \dfrac{0.866/5}{0.866} = \dfrac15$
:::answer
**20.00 %.** (Same as a square wave's 5th: with a 120° pulse $\sin5d = \sin300°$ has the same size as $\sin d = \sin60°$.)
:::remember **|sin 5d| = |sin d| → 1/5 stays.**
```

## Phase-shift control of the two legs

There is another way to make the same quasi-square wave, and it is how many full bridges are actually run. Let **each leg** make its own square wave: S1 on for half a period, then S4; S3 on for half a period, then S2. Measured from the − rail (call it 0), pole A is at $V_{dc}$ for half a period and at 0 for the other half; so is pole B. Now **delay leg B** by an angle $\varphi$.

![Two pole voltages, each a square wave between 0 and Vdc, leg B delayed by φ; their difference is a pulse of width φ in each half cycle](fig:pe5-phase)

The load voltage is the difference, $v_{AB} = v_{A0} - v_{B0}$:
- where both poles are high, or both low: 0;
- where A is high and B is still low (a stretch of width $\varphi$): $+V_{dc}$;
- half a period later, where B is high and A is already low: $-V_{dc}$.

So $v_{AB}$ is a quasi-square wave with pulse width $2d = \varphi$. Turning the phase shift from 0 to 180° turns the output from zero to the full square wave. Each switch still conducts for exactly half a period, which keeps the gate drive simple.

$$V_{AB,rms} = V_{dc}\sqrt{\frac{\varphi}{\pi}} \qquad V_{1,peak} = \frac{4V_{dc}}{\pi}\sin\frac{\varphi}{2}$$

```example Worked example 9: rms of the pole-to-pole voltage
:::given
An inverter from a dc source $V_s$: pole voltage $v_{10}$ is $V_s$ from 0 to $\pi$ and 0 from $\pi$ to $2\pi$; $v_{20}$ is the same wave delayed by $\varphi$.
:::find
The rms value of $v_{12}$.
:::idea The two legs differ only while one is ahead of the other.
:::step The difference
$v_{12} = +V_s$ for $\varphi$, 0 for $\pi - \varphi$, $-V_s$ for $\varphi$, 0 for $\pi - \varphi$
:::step Mean square
$\dfrac{V_s^2 \times 2\varphi}{2\pi} = V_s^2\dfrac{\varphi}{\pi}$
:::answer
$V_{12,rms} = V_s\sqrt{\dfrac{\varphi}{\pi}}$, option **(b)**.
:::remember **Width φ: V_s√(φ/π).** Phase shift control.
```

The same reasoning tells you the pole voltage when the switches of one leg are both off and only a diode can carry the current. A pole connects to whichever rail its conducting device (switch or diode) leads to, and **the current direction decides which diode conducts**.

```example Worked example 10: the node voltage of one leg with a sinusoidal current
:::given
A single-phase VSI with a split supply (two capacitors C, midpoint O). Leg A: S1 (top) and S3 (bottom); leg B: S2 (top) and S4 (bottom); each switch has an anti-parallel diode. Gate pulses: S1 and S4 from $\theta$ to $\pi - \theta$; S2 and S3 from $\pi + \theta$ to $2\pi - \theta$. The load current $i_L$ (out of A into the load) is sinusoidal and zero at $0, \pi, 2\pi$: positive from 0 to $\pi$.
:::find
The waveform of $v_{AO}$.
:::idea With no gate signal the current itself picks the diode, and this fixes the voltage.
:::step 0 to θ (no gate signal on leg A, $i_L > 0$)
the current leaves A, so it must come up through the diode of S3 from the − rail: $v_{AO} = -V_{DC}/2$
:::step θ to π − θ
S1 is on: $v_{AO} = +V_{DC}/2$
:::step π − θ to π
S1 off, $i_L$ still positive: the diode of S3 again, $-V_{DC}/2$
:::step π to π + θ ($i_L < 0$, flowing into A)
it goes up through the diode of S1 to the + rail: $+V_{DC}/2$
:::step π + θ to 2π − θ, then to 2π
S3 on: $-V_{DC}/2$; then the diode of S1: $+V_{DC}/2$
:::answer
$v_{AO}$ is never zero: $-V_{DC}/2$, then $+V_{DC}/2$ from $\theta$ to $\pi - \theta$, $-V_{DC}/2$ to $\pi$, $+V_{DC}/2$ to $\pi + \theta$, $-V_{DC}/2$ to $2\pi - \theta$, $+V_{DC}/2$ to $2\pi$: option **(D)**. (A single leg has no zero level; only a pair of legs can make a zero.)
:::remember **Current into A → top diode (+); out of A → bottom diode (−).**
```

## Notches inside the half cycle

Instead of a gap at each end of the half cycle, the switches can cut a **notch** (a short reversed pulse) inside it. With two notches placed symmetrically, there are two angles to choose, so we can set the fundamental **and** remove a harmonic at the same time. This idea, **selective harmonic elimination**, is used in large drives.

For any wave with quarter-wave symmetry, the fundamental peak is
$$b_1 = \frac4\pi\int_0^{\pi/2}v(\theta)\sin\theta\,d\theta$$
so we add up each flat piece: a level $V$ between angles $a$ and $b$ gives $\frac{4V}{\pi}(\cos a - \cos b)$.

```example Worked example 11: angle of the reversed pulse
:::given
One period of an inverter output: $+100$ V from 0 to $\alpha$, $-100$ V from $\alpha$ to $180° - \alpha$, $+100$ V from $180° - \alpha$ to $180°$, and the mirror image below in the second half. $60° < \alpha < 90°$. The rms fundamental is 50 V.
:::find
$\alpha$.
:::idea Add up the pieces of a quarter wave with their signs.
:::step Quarter wave (0 to 90°)
$+100$ V from 0 to $\alpha$, $-100$ V from $\alpha$ to 90°
:::step Fundamental peak
$\dfrac{400}{\pi}\left[(1 - \cos\alpha) - (\cos\alpha - 0)\right] = \dfrac{400}{\pi}(1 - 2\cos\alpha)$
:::step Set it to $50\sqrt2 = 70.7$ V
$1 - 2\cos\alpha = \dfrac{70.7\pi}{400} = 0.555$, so $\cos\alpha = 0.222$
:::answer
$\alpha = $ **77.2°** (official range 76.5 to 78.0).
:::remember **(4V/π)(1 − 2cos α).**
```

## Multiple-pulse modulation
<!-- exam: apsc -->

Cut each half cycle into **several** equal pulses instead of one, all of the same width. A triangular carrier compared with a flat (dc) reference makes this pattern: wherever the reference is above the carrier, the switch is on.
- More pulses, each narrower: the output voltage is set by the total width.
- The lowest harmonics become smaller and the main harmonics move up to around (number of pulses × 2) times the output frequency.

It is a step towards the real answer: make the pulses **unequal**, wide where a sine wave is high and narrow where it is low.

## Sinusoidal pulse-width modulation

### How the switches are told when to turn on

In **sinusoidal PWM (SPWM)** the control circuit compares two signals:
- a **reference** (modulating) sine wave $v_r$ at the output frequency we want (say 50 Hz), and
- a **carrier**, a triangle wave at a much higher frequency (say 5 kHz), swinging between $+V_c$ and $-V_c$.

The rule for one leg: **when the sine is above the triangle, the upper switch is on; when it is below, the lower switch is on.** Near the peak of the sine, the sine is above the triangle most of the time: the pulses are wide. Near zero, they are half and half. In the negative half, the pulses are mostly negative.

![Sine-triangle PWM: the reference sine, the triangular carrier, and the pole voltage made of pulses whose width follows the sine](fig:pe5-spwm)

### Modulation index and the fundamental

**What the pole voltage is on average.** Look at one carrier period, so short that the sine is almost constant at a value $v_r$ during it. The triangle rises from $-V_c$ to $+V_c$ and falls back, so the fraction of the period for which $v_r$ is above it is
$$D = \frac{v_r + V_c}{2V_c}$$
(at $v_r = V_c$ it is 1, at $v_r = 0$ it is $\frac12$, at $v_r = -V_c$ it is 0). The pole is at $+V_{dc}/2$ for $D$ of the time and $-V_{dc}/2$ for the rest, so its average over the carrier period is
$$\frac{V_{dc}}{2}D - \frac{V_{dc}}{2}(1 - D) = \frac{V_{dc}}{2}(2D - 1) = \frac{V_{dc}}{2}\cdot\frac{v_r}{V_c}$$
So the local average of the pole voltage **follows the reference sine**, scaled by $V_{dc}/(2V_c)$. That local average is the fundamental (the carrier-frequency ripple is the harmonics).

```definition
**Amplitude modulation index** $m_a = \dfrac{\hat V_r}{\hat V_c}$ = peak of the reference ÷ peak of the carrier.
**Frequency modulation ratio** $m_f = \dfrac{f_c}{f_r}$ = carrier frequency ÷ output frequency.
```

With $v_r = m_a V_c\sin\omega t$, the pole voltage's fundamental is $m_a\dfrac{V_{dc}}{2}\sin\omega t$:

```formula
$$\text{Half bridge (pole to midpoint): } V_{1,peak} = m_a\frac{V_{dc}}{2} \qquad \text{Full bridge (bipolar or unipolar): } V_{1,peak} = m_aV_{dc}$$
- Valid for $m_a \le 1$ (**linear range**): the fundamental is proportional to $m_a$.
- $m_a > 1$ (**overmodulation**): some carrier crossings are lost, the output moves towards the square wave, and the fundamental grows more slowly, up to $\frac4\pi\frac{V_{dc}}{2}$ (half bridge) at most.
- The output frequency is the **reference** frequency; the carrier frequency only sets where the harmonics are.
- Careful with "$V_{dc}$": in a half bridge drawn with two sources of $V_{DC}$ each, the pole swings between $\pm V_{DC}$, so then $V_{1,peak} = m_aV_{DC}$.
```

```example Worked example 12: the 100 Hz current of a half bridge
:::given
A half bridge with two 250 V halves ($\pm250$ V at the pole). T1 and T2 switch in a complementary way by sinusoidal PWM; modulating voltage $0.8\sin(200\pi t)$ V; triangular carrier of peak 1 V at 5 kHz. Load: $R = 12\ \Omega$ in series with an inductance of 16 Ω reactance at 100 Hz.
:::find
The peak of the 100 Hz component of the load current.
:::idea PWM is an amplifier: the wanted sine, times m and half the DC.
:::step Modulation index
$m_a = 0.8/1 = 0.8$
:::step Fundamental at 100 Hz
$200\pi t = 2\pi \times 100t$; peak $0.8 \times 250 = 200$ V
:::step Impedance at 100 Hz
$|12 + j16| = 20\ \Omega$
:::answer
$200/20 = $ **10 A**.
:::remember **V_peak = m·V_dc/2.** Then AC circuit at that f.
```

```example Worked example 13: dc voltage of a half bridge feeding R-L
:::given
A half-bridge VSI drawn with two sources $V_{DC}$ in series (the pole swings between $+V_{DC}$ and $-V_{DC}$) supplies $R = 40\ \Omega$ in series with $L = \dfrac{0.3}{\pi}$ H at 50 Hz, by sinusoidal PWM with $M = 0.6$. The load takes 1.44 kW at 50 Hz.
:::find
$V_{DC}$.
:::idea Work back from the watts: current, voltage, peak, DC.
:::step Reactance
$X = 2\pi \times 50 \times \dfrac{0.3}{\pi} = 30\ \Omega$; $|Z| = \sqrt{40^2 + 30^2} = 50\ \Omega$
:::step Current from the power
$I^2 \times 40 = 1440$, so $I = 6$ A rms
:::step Fundamental voltage
$6 \times 50 = 300$ V rms, peak $300\sqrt2$ V
:::step Modulation
$300\sqrt2 = 0.6V_{DC}$
:::answer
$V_{DC} = 500\sqrt2$ V, option **(C)**. (Taking the swing as $\pm V_{DC}/2$ gives $1000\sqrt2$, the trap.)
:::remember **First ask: how far does the pole swing?**
```

### Where the harmonics go

The pulses still make harmonics, but they now sit in groups **around the carrier frequency and its multiples**: at $m_f$, $m_f \pm 2$, $2m_f \pm 1$, and so on. With $m_f = 100$ the first big harmonic is near the 100th. Two good results follow:
- the low-order harmonics (3rd, 5th, 7th) are almost gone, so the motor sees a near-sine current;
- the high-frequency harmonics are removed by a **small** inductor or LC filter, because an inductor's reactance is $100$ times larger at the 100th harmonic.

The price is more switching per second, hence more switching loss. $m_f$ is usually chosen an **odd** integer so that the output keeps half-wave symmetry (no even harmonics).

### Bipolar and unipolar switching

In a full bridge, the two legs can be driven in two ways:
- **Bipolar:** compare one sine with the carrier; S1, S2 switch together and S3, S4 together. The output jumps between $+V_{dc}$ and $-V_{dc}$.
- **Unipolar:** leg A compares $+v_r$ with the carrier and leg B compares $-v_r$. The output goes between $+V_{dc}$ and 0 in the positive half, and between $-V_{dc}$ and 0 in the negative half.

![Bipolar PWM jumps between plus and minus Vdc; unipolar PWM uses plus Vdc and zero, then minus Vdc and zero](fig:pe5-uni)

| | Bipolar | Unipolar | Why |
|---|---|---|---|
| Output levels | $+V_{dc}, -V_{dc}$ | $+V_{dc}, 0, -V_{dc}$ | unipolar uses the zero level (both top or both bottom switches on) |
| Fundamental peak | $m_aV_{dc}$ | $m_aV_{dc}$ | in both, the average follows the sine |
| First harmonic group | near $f_c$ | near $2f_c$ | the two legs' carrier harmonics cancel in unipolar |
| Filtering | harder | easier | smaller steps, higher ripple frequency |

```example Worked example 14: output of an LC filter after a unipolar PWM bridge
:::given
A single-phase full-bridge VSI at 50 Hz output uses unipolar PWM with switching frequency 50 kHz and modulation index 0.7. $V_{in} = 100$ V dc. The bridge output $V_R$ feeds a series $L = 9.55$ mH, then $C = 63.66$ µF in parallel with $R = 5\ \Omega$.
:::find
The amplitude of the fundamental of $V_o$ (across R).
:::idea For 50 Hz the filter is almost open, and the 50 kHz do not get through.
:::step Bridge output
$V_{R1,peak} = 0.7 \times 100 = 70$ V
:::step Reactances at 50 Hz
$X_L = 3.0\ \Omega$, $X_C = 50\ \Omega$
:::step R parallel with C
$\dfrac{5(-j50)}{5 - j50} = 4.95 - j0.495\ \Omega$, size 4.975 Ω
:::step Whole impedance
$4.95 + j(3.0 - 0.495) = 4.95 + j2.505$, size 5.548 Ω
:::step Divider
$70 \times \dfrac{4.975}{5.548}$
:::answer
About **62.8 V** (official range 60 to 64). The 50 kHz ripple is removed by the filter; only the 50 Hz part reaches R.
:::remember **Unipolar full bridge: m·V_dc. Then a divider.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Single pulse of 120°: $0.9V_{dc}\sin60°$ (APGCL 2023: 234 V from 300 V, a copy of GATE 2016).
- Why PWM: to control the voltage inside the inverter and to push the harmonics to high frequency, where a small filter removes them.
- Which harmonic a pulse width removes ($2d = 360°/n$).

```remember
- Single pulse: $V_1 = 0.9V_{dc}\sin d$ (width $2d$); with a zero gap $\theta$: $\frac{4V}{\pi}\cos\theta$ peak.
- 120° pulse: no 3rd harmonic. 72° (or 144°): no 5th.
- SPWM: $m_a = \hat V_r/\hat V_c$; half bridge $V_{1m} = m_aV_{dc}/2$, full bridge $m_aV_{dc}$.
```

### What GATE asks
<!-- exam: gate -->

- Pulse width or zero angle for a given fundamental (always double $d$ at the end).
- Harmonic ratios with one harmonic removed (keep the $\frac1n$; read which fundamental is in the ratio).
- THD from $V_{rms}^2 - V_1^2$.
- Phase-shifted legs and the pole voltage set by the current direction.
- SPWM with a load or a filter: modulation index → fundamental → impedance at that frequency.

```watchout
- In a half bridge drawn as "two sources $V_{DC}$", the pole swings $\pm V_{DC}$, not $\pm V_{DC}/2$.
- PWM puts **high-order** harmonics on the **ac** side (around the carrier frequency), not low-order ones; the dc side sees ripple at the switching frequency.
- PWM is used to cut the low-order harmonics so that only **modest filtering** is needed.
```
