## Active filters

An **active filter** uses an op-amp with $R$ and $C$. It needs **no inductors**, can give gain, and its output does not load the next stage.

```formula
| Feedback / input network | Filter |
|---|---|
| $R_f \parallel C$ in feedback, $R_1$ at input | **low-pass** (at high $f$, $C$ shorts the feedback → gain 0); $f_c = 1/(2\pi R_fC)$ |
| $C$ in series with $R_1$ at input, $R_f$ feedback | **high-pass** |
| both | band-pass |
```

```example Gain at 2 kHz
:::given
Inverting: input 1 kΩ; feedback 1 kΩ ∥ 0.1 µF; $v_i = 2\sin(2\pi\cdot2000t)$.
:::find
Output amplitude.
:::step Reactance of C
$X_C = \dfrac{1}{2\pi\times2000\times0.1\times10^{-6}} = 796\ \Omega$
:::step Parallel magnitude: product
$1000\times796 = 796000$
:::step Parallel magnitude: $\sqrt{R^2+X_C^2}$
$\sqrt{1000^2 + 796^2} = 1278$
:::step $|Z_f|$
$796000/1278 = 623\ \Omega$
:::step Gain
$623/1000 = 0.623$
:::step Output
$2\times0.623 = 1.25$ V
:::answer
About 1.25 V. Check: $f_c = 1.59$ kHz, and 2 kHz is just above it, so the gain is a little below 0.707 ✓.
```

```remember
- **Cascading** (series) a low-pass ($f_L$) and a high-pass ($f_H$): only frequencies passing **both** survive. If $f_H < f_L$ → **band-pass** from $f_H$ to $f_L$ (LPF 30 Hz + HPF 20 Hz → pass 20–30 Hz).
- **Adding** (parallel paths, summed) a low-pass and a high-pass with $f_L < f_H$ → **band-stop** (notch).
- An **all-pass** (phase-shift) filter: gain 1 at every frequency, only the phase changes. First-order lag version $H = \dfrac{1-sRC}{1+sRC}$: phase from 0° to −180°.
```

## Oscillators

```definition
**Barkhausen criterion:** a circuit oscillates at the frequency where the loop gain $A\beta = 1$ (magnitude 1, total phase 0° or 360°).
```

```formula
| Oscillator | Frequency | Gain needed |
|---|---|---|
| **Wien bridge** (equal $R$, $C$) | $f = \dfrac{1}{2\pi RC}$ | amplifier gain $= 3$ |
| Wien bridge (general $R_1C_1$ series, $R_2C_2$ parallel) | $\omega = \dfrac{1}{\sqrt{R_1C_1R_2C_2}}$ | $1 + \dfrac{R_3}{R_4} = 1 + \dfrac{R_1}{R_2} + \dfrac{C_2}{C_1}$ |
| RC phase shift (3 sections) | $f = \dfrac{1}{2\pi RC\sqrt6}$ | gain $= 29$ |
| Colpitts | $f = \dfrac{1}{2\pi\sqrt{LC_{eq}}}$ | |
| Hartley | $f = \dfrac{1}{2\pi\sqrt{L_{eq}C}}$ | |
```

```remember
- Wien bridge balance: $\dfrac{R_3}{R_4} = \dfrac{R_1}{R_2} + \dfrac{C_2}{C_1}$ (this is "gain − 1").
- Wien and RC oscillators are for **audio** frequencies; LC (Colpitts, Hartley) and crystal for **radio** frequencies. Crystal = most stable.
```

```watchout
- Cascaded LPF + HPF gives band-**pass**, not band-stop.
- The Wien frequency has a **square root** of the product $R_1C_1R_2C_2$.
```
