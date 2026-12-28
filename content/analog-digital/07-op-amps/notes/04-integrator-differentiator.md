## Replacing resistors by impedances

The inverting amplifier formula works with any impedances, not only resistors:

```formula
$$\frac{V_o(s)}{V_i(s)} = -\frac{Z_f(s)}{Z_1(s)}, \qquad Z_R = R,\ Z_C = \frac{1}{sC},\ Z_L = sL$$
```

Putting a capacitor in place of one of the resistors gives two very useful circuits.

## The integrator

Input resistor $R$, feedback capacitor $C$.

```example Derive the integrator
:::given
$Z_1 = R$, $Z_f = 1/(sC)$.
:::find
$v_o(t)$.
:::idea The input current fills the capacitor. Steady filling makes a steady ramp.
:::step Transfer function $-Z_f/Z_1$
$-\dfrac{1}{sRC}$
:::step $1/s$ means integration in time
$v_o = -\dfrac{1}{RC}\int v_i\,dt$
:::answer
The output is the (inverted) integral of the input. In plain words: the input current $v_i/R$ charges the capacitor, and the output is the capacitor voltage with a minus sign.
:::remember **v_o = −(1/RC)∫v_i dt.**
```

```remember
- Frequency response: $|H(j\omega)| = \dfrac{1}{\omega RC}$ → falls at **20 dB/decade** (a low-pass behaviour); phase +90° (i.e. −90° from the integration, then −180° from inversion: net +90°).
- A square-wave input gives a **triangular** output; a sine gives a cosine.
- At DC the gain is infinite (the capacitor is an open circuit), so any DC input or offset drives the output into **saturation**. Practical integrators add a large resistor across $C$.
```

![An integrator turns a square wave into a triangle wave](fig:ad7-integ)

## The differentiator

Input capacitor $C$, feedback resistor $R$.

```formula
$$\frac{V_o}{V_i} = -sRC \qquad v_o = -RC\frac{dv_i}{dt}, \qquad |H(j\omega)| = \omega RC$$
```

```remember
- The gain **rises linearly with frequency** (+20 dB/decade). So the differentiator amplifies **high-frequency noise** badly and can be unstable. Practical ones add a small resistor in series with $C$.
- A triangular input gives a **square** output.
```

```example Differentiator output
:::given
$R = 10$ kΩ, $C = 0.1\ \mu$F; input ramps up at 2 V/ms.
:::find
Output.
:::idea A steadily rising input pushes a steady current through the capacitor.
:::step $RC = 10^4\times10^{-7}$
$10^{-3}$ s
:::step $dv_i/dt$
$2000$ V/s
:::step $v_o = -RC\,dv_i/dt$
$-10^{-3}\times2000 = -2$ V
:::answer
A steady −2 V while the input ramps.
:::remember **v_o = −RC·dv_i/dt. Ramp in, flat out.**
```

## The all-pass filter (phase shifter)

Combine an inverting path and a non-inverting path so that the gain magnitude stays 1 but the phase changes with frequency.

Circuit: $V_{in}$ goes to the − input through $R_1$ with an equal $R_1$ as feedback; $V_{in}$ also goes to the + input through $R$, with $C$ from the + input to ground.

```example Derive the all-pass
:::given
The circuit above.
:::find
$V_o/V_{in}$ and its phase range.
:::idea Numerator and denominator are equally long at each frequency; only their angles differ.
:::step + input: an RC divider (C to ground)
$V_+ = V_{in}\dfrac{1}{1 + sRC}$
:::step Equal $R_1$'s: $V_o = 2V_- - V_{in}$, and $V_- = V_+$
$V_o = \dfrac{2V_{in}}{1 + sRC} - V_{in}$
:::step Common denominator
$V_o = V_{in}\dfrac{2 - 1 - sRC}{1 + sRC} = V_{in}\dfrac{1 - sRC}{1 + sRC}$
:::step Magnitude: $|1 - j\omega RC| = |1 + j\omega RC|$
$1$ at every frequency
:::step Phase $= -2\tan^{-1}(\omega RC)$
$0^\circ$ at $\omega = 0$, $-90^\circ$ at $\omega = 1/RC$, $-180^\circ$ as $\omega \to \infty$
:::answer
$H = \dfrac{1 - sRC}{1 + sRC}$; gain 1, phase from 0 to 180° (maximum shift 180°). Swapping $R$ and $C$ gives the phase-lead version.
:::remember **All-pass: gain 1, phase −2 tan⁻¹ωRC.**
```

## How the exam asks it

```remember
- $-Z_f/Z_1$ works with any impedances.
- Integrator: $-\frac{1}{RC}\int v_i\,dt$; gain falls with frequency; saturates on DC.
- Differentiator: $-RC\,dv_i/dt$; gain **rises linearly** with frequency; noisy.
- All-pass: $\frac{1 - sRC}{1 + sRC}$; |gain| = 1; phase 0 → 180°.
```

```watchout
- Do not mix up the two: capacitor in **feedback** = integrator; capacitor at the **input** = differentiator.
- An all-pass does not change the amplitude at any frequency.
```

**Typical GATE-style question:** A square wave is applied to an op-amp integrator. The output is (A) a square wave (B) a triangular wave (C) a sine wave (D) spikes. Answer: (B)
