## Filters: passing some frequencies, stopping others

```definition
A **filter** passes signals in one band of frequencies (the **pass band**) and weakens others (the **stop band**). The **cut-off frequency** $f_c$ is where the gain falls to $1/\sqrt2$ (−3 dB) of its pass-band value.
- **Low-pass (LPF):** passes below $f_c$.
- **High-pass (HPF):** passes above $f_c$.
- **Band-pass (BPF):** passes between $f_L$ and $f_H$.
- **Band-stop (BSF, notch):** stops between $f_L$ and $f_H$.
- **All-pass:** passes all, only shifts phase (topic 4).
```

## Why active filters

A **passive** filter uses only R, L and C. An **active** filter adds an op-amp. Its advantages:

```remember
- **No inductors needed** (inductors are bulky, costly, lossy and pick up magnetic noise, especially at low frequencies). Op-amp + R + C can do the same job.
- It can give **gain** in the pass band.
- Very high input and very low output impedance, so stages can be cascaded without loading each other.
- Drawbacks: needs a power supply; limited by the op-amp's bandwidth (not for very high frequencies).
```

## First-order active low-pass filter

Inverting amplifier with $R_1$ at the input and $R_f$ **in parallel with** $C$ in the feedback.
- At low frequency $C$ is an open circuit: gain $= -R_f/R_1$.
- At high frequency $C$ shorts $R_f$: feedback impedance → 0, gain → 0.

```formula
$$H(j\omega) = -\frac{R_f/R_1}{1 + j\omega R_fC}, \qquad f_c = \frac{1}{2\pi R_fC}$$
```

```example Output at 2 kHz
:::given
Input 1 kΩ; feedback 1 kΩ ∥ 0.1 µF; $v_i = 2\sin(2\pi\cdot2000t)$.
:::find
Output amplitude.
:::idea At high frequency the capacitor lets the feedback through and the gain falls.
:::step $f_c = 1/(2\pi\times1000\times0.1\times10^{-6})$
$1/(6.283\times10^{-4}) = 1592$ Hz
:::step $f/f_c = 2000/1592$
$1.256$
:::step $|H| = \dfrac{1}{\sqrt{1 + 1.256^2}}$
$\dfrac{1}{\sqrt{2.578}} = \dfrac{1}{1.606} = 0.623$
:::step Output
$2\times0.623 = 1.25$ V
:::answer
About 1.25 V. Sense check: just above $f_c$ the gain must be a little below 0.707 ✓.
:::remember **f_c = 1/2πRC, there 0.707.**
```

## Combining filters

```remember
- **Cascading** (one after the other) an LPF with cut-off $f_L$ and an HPF with cut-off $f_H$: a frequency must pass **both**. If $f_H < f_L$, the result is a **band-pass** from $f_H$ to $f_L$. Example: LPF 30 Hz + HPF 20 Hz → passes 20–30 Hz.
- **Adding** (in parallel, outputs summed) an LPF ($f_L$) and an HPF ($f_H$) with $f_L < f_H$ → frequencies between are stopped → **band-stop**.
```

## Oscillators: amplifiers that feed themselves

An **oscillator** makes a sine wave with no input. It is an amplifier whose output is fed back to its input **in phase** (positive feedback) through a frequency-selective network, so the signal keeps itself going at one frequency.

```definition
**Barkhausen criterion:** a circuit oscillates steadily at the frequency where
1. the **loop gain** $|A\beta| = 1$, and
2. the total **phase shift** round the loop is 0° (or 360°).
(In practice $|A\beta|$ is set slightly above 1 to start the oscillation, and amplitude is limited by non-linearity.)
```

## Wien-bridge oscillator

The feedback network is a **series RC** ($R_1$, $C_1$) followed by a **parallel RC** ($R_2$, $C_2$) to ground, feeding the **+** input of a non-inverting amplifier ($R_3$ feedback, $R_4$ to ground).

The RC network gives **zero phase shift** at one frequency, and there its gain is

$$\beta = \frac{1}{1 + \dfrac{R_1}{R_2} + \dfrac{C_2}{C_1}}$$

```formula
$$\omega_0 = \frac{1}{\sqrt{R_1C_1R_2C_2}}, \qquad \text{oscillation (bridge balance): } \frac{R_3}{R_4} = \frac{R_1}{R_2} + \frac{C_2}{C_1}$$
Equal $R$ and equal $C$: $f_0 = \dfrac{1}{2\pi RC}$, $\beta = \dfrac13$, so the amplifier gain must be **3** ($R_3 = 2R_4$).
```

```example Wien bridge with equal parts
:::given
$R = 10$ kΩ, $C = 10$ nF (both pairs equal).
:::find
Frequency and amplifier gain needed.
:::idea The bridge sends back a third of the output, in step, at one frequency only. The amplifier must make this good.
:::step $RC = 10^4\times10^{-8}$
$10^{-4}$ s
:::step $f_0 = 1/(2\pi\times10^{-4})$
$1592$ Hz
:::step $\beta = 1/3$ → gain $1/\beta$
$3$
:::answer
About 1.6 kHz; gain 3 ($R_3/R_4 = 2$).
:::remember **f = 1/2πRC, gain 3.**
```

## Other oscillators

```formula
| Oscillator | Frequency | Gain needed | Range |
|---|---|---|---|
| Wien bridge | $\dfrac{1}{2\pi RC}$ | 3 | audio |
| RC phase shift (3 RC sections, 60° each) | $\dfrac{1}{2\pi RC\sqrt6}$ | 29 | audio |
| Colpitts (tapped C) | $\dfrac{1}{2\pi\sqrt{LC_{eq}}}$, $C_{eq} = \dfrac{C_1C_2}{C_1 + C_2}$ | | radio |
| Hartley (tapped L) | $\dfrac{1}{2\pi\sqrt{(L_1 + L_2)C}}$ | | radio |
| Crystal | crystal's resonance | | most **stable** |
```

## How the exam asks it

```remember
- Active filters need no inductors; can give gain.
- LPF: $R_f \parallel C$ in feedback, $f_c = 1/2\pi R_fC$.
- Cascade LPF($f_L$) + HPF($f_H < f_L$) → band-pass.
- Barkhausen: $|A\beta| = 1$, phase 0°.
- Wien: $f = 1/2\pi RC$, gain 3; balance $R_3/R_4 = R_1/R_2 + C_2/C_1$. Phase shift: gain 29.
```

```watchout
- Cascaded LPF + HPF is band-**pass**, not band-stop.
- The general Wien frequency has a square root of the product of all four.
```

**Typical GATE-style question:** In a Wien-bridge oscillator the frequency of oscillation is (A) 1/(2πRC) (B) 1/(2π√6 RC) (C) 1/(RC) (D) 2πRC. Answer: (A)
