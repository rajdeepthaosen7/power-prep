## The idea: a capacitor that opens and shuts with frequency

For slow signals a capacitor is a gap. For fast ones it is a wire. Put it at the right place and the circuit treats low and high tones differently: a **filter**. For nearly every filter question you need no formula. **Look at the two ends:** what happens at $f = 0$, what at $f = \infty$?

## Filters: passing some frequencies, stopping others

```definition
**Cut-off frequency** $f_c$: the gain has fallen to $1/\sqrt2$ of its full value (−3 dB: half the power).
- **Low-pass:** passes below $f_c$. **High-pass:** passes above.
- **Band-pass:** passes a band. **Band-stop (notch):** stops a band.
- **All-pass:** passes everything, only turns the phase.
```

## Why active filters

A passive filter has only R, L and C. An active one has an op-amp too.

```remember
- **No coils.** At low frequency coils are large, heavy and expensive. Op-amp, R and C do the same.
- **Gain** is possible.
- High input, low output resistance: stages in a row don't disturb each other.
- Limits: it needs a supply, and it does not work at very high frequency.
```

## First-order active low-pass filter

Inverting amplifier, $R_1$ at the input, $R_f$ parallel to $C$ in the feedback.

- $f = 0$: $C$ is a gap. Gain $-R_f/R_1$.
- $f = \infty$: $C$ is a wire. The feedback is a short, gain 0. **Low-pass.**

```formula
$$H = -\frac{R_f/R_1}{1 + j\omega R_fC}, \qquad f_c = \frac1{2\pi R_fC}$$
```

```example Worked example 1: output at 2 kHz (GATE 2015)
1 kΩ at the input, 1 kΩ parallel to 0.1 µF in the feedback. $v_i = 2\sin(2\pi\cdot2000t)$. Find the output amplitude.
:::given $\given{1\ \text{k}\Omega},\ \given{0.1\ \mu\text{F}},\ \given{2\ \text{V}},\ \given{2\ \text{kHz}}$
:::find $|V_o|$
:::idea How far above the corner are we?
:::step Corner.
$1/(2\pi\times10^{-4}) = 1592$ Hz
:::step Ratio.
$2000/1592 = 1.256$
:::step Gain.
$1/\sqrt{1 + 1.256^2} = 0.623$
:::answer $\ans{|V_o| = 1.25\ \text{V}}$
:::more **A door that gets heavy above 1.6 kHz.**

**Wrong turns**
- 2 V.
- 2/(1 + 1.256) = 0.89: added without squares ✓.
- 1.41: at the corner.

**Finish:** 2 · 0.623 = 1.25 V ✓.

**Phase:** −180° − 51.5° = 128.5° ✓: inverting plus lag.

**By impedance:** X_C = 796 Ω; 1000 ∥ −j796 = 623 Ω ✓ same number.

**At 20 kHz:** 0.16 V; at 100 Hz 2 V.

**For half the voltage:** f = √3 · 1592 = 2757 Hz ✓.

**R_f = 10 kΩ:** gain 10, corner 159 Hz: gain × corner stays ✓.

**Second order (Sallen-Key):** −40 dB per decade: for sharper needs.

**Why active at all?** Gain, no loading, no coils ✓.

**Corner in rad/s** 10⁴ ✓: numbers chosen for that.
:::remember **At the corner 0.707. A bit above it, a bit less.**
```

```example Worked example 2: C in series with R₁ (GATE 2012)
The input goes through $C$ and $R_1$ in series to −. $R_2$ is the feedback. Which filter is it?
:::given $C$ in series with the input
:::find type
:::idea The two ends.
:::step $f = 0$: gap, no input.
0
:::step $f = \infty$: wire.
$-R_2/R_1$
:::answer $\ans{\text{high-pass with corner } 1/(R_1C)}$
:::more **A river with a dam that only waves can pass.**

**Wrong turns**
- Low-pass: capacitor "always low-pass".
- Corner 1/(R₂C) ✓: R₂ only sets the gain.
- Band-pass: needs a second C.

**Transfer:** −sR₂C/(1 + sR₁C) ✓.

**With C across R₂ too:** band-pass between 1/(R₁C₁) and 1/(R₂C₂) ✓: the natural next question.

**As R₁ → 0:** differentiator.

**Audio:** removes dc offset: C = 1 µF, R₁ = 10 kΩ: 16 Hz ✓.

**dc bias current** still flows through R₂.

**Two-ends test**

| f = 0 | f = ∞ | type |
|---|---|---|
| 0 | const | high-pass |
| const | 0 | low-pass |
| 0 | 0 | band-pass |
| const | const | band-stop or all-pass |

✓ solves each such question.
:::remember **C in series with the input: high-pass. C across the feedback: low-pass.**
```

```example Worked example 3: don't trust the look (GATE 2008)
$v_i$ goes through $R_A$ to − and through $R_A$ to +. $R_B$ from + to ground. $R_B$ parallel to $C$ in the feedback. Which filter?
:::given a difference amplifier with the same signal at both inputs
:::find type
:::idea The two ends, not the position of $C$.
:::step $f = 0$: difference of two equal signals.
0
:::step $f = \infty$: $C$ is a wire, a follower of +.
$\dfrac{R_B}{R_A + R_B}$
:::answer $\ans{\text{high-pass}}$
:::more **A trick mask:** the capacitor sits where low-pass filters have it, but the circuit is another.

**Wrong turns**
- Low-pass ✓ the trap.
- All-pass: needs other resistor ratio.
- Gain −R_B/R_A at 0.

**Transfer:** v₊ = v_i R_B/(R_A + R_B); output = K · sCR_B/(1 + sCR_B) · v_i with K = R_B/(R_A + R_B) ✓: corner 1/(R_BC).

**Check f = 0:** bridge condition: difference of equal signals: 0 ✓.

**What if the lower R_B were missing (+ directly at v_i)?** f = 0: −R_B/R_A + 1 + R_B/R_A = 1; f = ∞: 1: always 1: wire ✓ fun.

**First-order all-pass:** R-C divider at +, equal resistors at −: size 1, phase turns ✓: worth knowing.

**Habit:** never name a filter by its look: calculate the two ends.
:::remember **"C in the feedback, so low-pass" is the trap.**
```

## Combining filters

```remember
- **One after the other:** a tone must get through **both**. Low-pass 30 Hz and high-pass 20 Hz: 20 to 30 Hz pass: **band-pass**.
- **Side by side, added:** a tone needs only **one** of them. Low-pass at $f_1$ and high-pass at $f_2 > f_1$: what lies between finds no way: **band-stop**.
```

![In a row both must agree, side by side one is enough](fig:ad7-filters)

## Oscillators: amplifiers that feed themselves

A microphone near its loudspeaker howls. A small noise goes in, comes out louder, and enters again. If once round the loop it comes back **with the same size and in step**, it goes on for ever. That is an oscillator. A network that depends on frequency takes care that this is true for only **one** tone.

```definition
**Barkhausen:** steady oscillation where
1. $|A\beta| = 1$ (same size after one round),
2. phase round the loop 0° or 360° (in step).
```

If $|A\beta|$ is larger, the oscillation grows. If smaller, it dies. So real circuits start a little above 1, and something (a lamp, diodes) brings it down to 1.

**Where does the first signal come from?** From the noise that is in every resistor. It contains all frequencies. The loop picks out its own.

## Wien-bridge oscillator

$R_1, C_1$ in series from the output to +, then $R_2, C_2$ parallel to ground. $C_1$ stops low tones, $C_2$ shorts high ones. In between one frequency gets through best, and there the phase is exactly 0.

**Derive it.** $\beta = \dfrac{Z_2}{Z_1 + Z_2} = \dfrac1{1 + Z_1/Z_2}$, with $Z_1 = R_1 + \dfrac1{j\omega C_1}$ and $\dfrac1{Z_2} = \dfrac1{R_2} + j\omega C_2$. Multiply out:

$$\frac{Z_1}{Z_2} = \frac{R_1}{R_2} + \frac{C_2}{C_1} + j\left(\omega R_1C_2 - \frac1{\omega R_2C_1}\right)$$

In step means: no imaginary part. That gives the frequency. What is left gives $\beta$, and the amplifier must make up for it: $1 + \dfrac{R_3}{R_4} = \dfrac1\beta$.

```formula
$$\omega_0 = \frac1{\sqrt{R_1R_2C_1C_2}}$$
$$\frac{R_3}{R_4} = \frac{R_1}{R_2} + \frac{C_2}{C_1}$$
Equal parts: $f_0 = \dfrac1{2\pi RC}$, $\beta = \dfrac13$, gain **3**.
```

```example Worked example 4: Wien with equal parts
$R = 10$ kΩ, $C = 10$ nF. Find the frequency and the gain needed.
:::given $\given{RC = 10^{-4}\ \text{s}}$
:::find $f_0$, gain
:::idea A third comes back.
:::step Frequency.
$1/(2\pi\times10^{-4}) = 1592$ Hz
:::answer $\ans{1.6\ \text{kHz},\ \text{gain } 3\ (R_3 = 2R_4)}$
:::more **A swing that needs a push of just the right size:** 3: less and it dies, more and it hits the ceiling.

**Wrong turns**
- 1/(2πRC√6): the phase shift type (gain 29) ✓.
- Gain 2: R₃/R₄ = 2, gain = 3.
- 10 kHz.

**Why ⅓?** At f₀ series Z = R(1 − j), parallel Z = R(1 − j)/2: ratio ½ : 1½ ✓; phase 0.

**Table**

| oscillator | f₀ | gain |
|---|---|---|
| Wien | 1/2πRC | 3 |
| RC phase shift | 1/(2π√6 RC) | 29 |
| Colpitts | 1/2π√(LC_s) | C₂/C₁ |

✓.

**How is the amplitude held?** Lamp or thermistor or diodes in the gain branch: hotter → less gain ✓.

**Unequal parts:** gain 1 + R₁/R₂ + C₂/C₁.

**Barkhausen:** loop gain 1, loop phase 0 ✓.
:::remember **1/2πRC and 3.**
```

## Other oscillators
<!-- gate: skip -->

**RC phase shift.** An inverting amplifier already turns by 180°. Three RC sections must turn by the other 180°. The calculation gives $\omega = \dfrac1{\sqrt6RC}$, and there only $\dfrac1{29}$ gets through, so the gain must be 29. (Each section loads the one before, which is why it is not simply 60° and $\left(\frac12\right)^3$.)

**LC oscillators.** At radio frequency a coil and a capacitor swing by themselves, the energy going to and fro. The amplifier only replaces the losses.

**Crystal.** A piece of quartz vibrates mechanically, with hardly any loss. So its frequency is extremely stable: every watch has one.

```remember
| Oscillator | Frequency | Gain |
|---|---|---|
| Wien bridge | $\dfrac1{2\pi RC}$ | 3 |
| RC phase shift | $\dfrac1{2\pi\sqrt6RC}$ | 29 |
| Colpitts (tapped C) | $\dfrac1{2\pi\sqrt{LC_{eq}}}$, $C_1, C_2$ in series | |
| Hartley (tapped L) | $\dfrac1{2\pi\sqrt{(L_1 + L_2)C}}$ | |
| Crystal | its own | most stable |
```

Square and triangle waves are made in another way: with a comparator. See the next lesson.

## The reason behind each result

```remember
- **Test the two ends:** C is a gap, then a wire.
- **In a row: and. Side by side: or.**
- **Barkhausen:** the signal must meet itself again unchanged.
- **Wien gain 3:** the network gives back a third.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Barkhausen criterion. Frequency of Wien and phase shift oscillators.
- Most stable oscillator: crystal.
```

### What GATE asks

```remember
- Type of filter, amplitude at a frequency.
- Low-pass and high-pass combined.
- Balance of the Wien bridge with unequal parts.
```

**Typical GATE-style question:** In a Wien-bridge oscillator the frequency of oscillation is (A) 1/(2πRC) (B) 1/(2π√6 RC) (C) 1/(RC) (D) 2πRC. Answer: (A)
