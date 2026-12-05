## Power with distorted current

If the voltage is a pure sine and the current contains harmonics, **only the fundamental current** carries average (real) power. Each harmonic only adds to the rms current.

```formula
$$P = V_{s}I_{s1}\cos\phi_1 \qquad I_s = \sqrt{I_{s1}^2 + I_{s3}^2 + I_{s5}^2 + \cdots}$$

$$\text{Power factor} = \frac{P}{V_sI_s} = \underbrace{\frac{I_{s1}}{I_s}}_{\text{distortion factor}}\ \times\ \underbrace{\cos\phi_1}_{\text{displacement factor}}$$

$$\text{THD} = \frac{\sqrt{I_s^2 - I_{s1}^2}}{I_{s1}}, \qquad \text{distortion factor} = \frac{1}{\sqrt{1+\text{THD}^2}}$$
```

```example Harmonic current
:::given
$v = 325\sin\omega t$; $i = 12\sin\omega t + 9\sin3\omega t$.
:::find
Power factor.
:::step Only the fundamental gives power (in phase)
$P = \dfrac{325\times12}{2} = 1950$ W
:::step Rms current
$I = \sqrt{(12^2 + 9^2)/2} = \sqrt{112.5} = 10.61$ A
:::step Rms voltage
$325/\sqrt2 = 229.8$ V
:::step Apparent power
$229.8\times10.61 = 2438$ VA
:::step pf
$1950/2438 = 0.8$
:::answer
pf = 0.8 (= $12/15$, the distortion factor, since displacement factor = 1).
```

```remember
If the voltage itself also has harmonics, a harmonic of the **same order** in both $v$ and $i$ does carry power: $P = \sum \frac12V_nI_n\cos\phi_n$.
```

## Square and quasi-square input currents

A converter with a large inductive load draws a **flat-topped** current from the AC supply.

```formula
| Input current shape | Harmonics present | Fundamental rms | Distortion factor |
|---|---|---|---|
| Square wave $\pm I_0$ (1-ph full converter) | odd: 3, 5, 7… | $\dfrac{2\sqrt2}{\pi}I_0 = 0.9I_0$ | $0.9$ |
| Quasi-square, 120° wide (3-ph 6-pulse bridge line current) | $6k\pm1$: **5, 7, 11, 13…** (no 3rd) | $\dfrac{\sqrt6}{\pi}I_d = 0.78I_d$ | $3/\pi = 0.955$ |
| Quasi-square of width $\pi-\alpha$ (1-ph semi) | odd | $\dfrac{2\sqrt2}{\pi}I_0\cos\dfrac\alpha2$ | $\dfrac{2\sqrt2\cos(\alpha/2)}{\pi\sqrt{1-\alpha/\pi}}$ |
```

```remember
- $n$-th harmonic of a square wave $= I_1/n$ (5th = 20 %, 7th = 14.3 % of the fundamental).
- Six-pulse bridge: the line current has **no triplen** harmonics; lowest are 5th and 7th, frequencies 250 Hz and 350 Hz on 50 Hz.
- 3-ph full converter with constant $I_d$: each line current is a **120° quasi-square wave**, positive for 120°, zero for 60°, negative for 120°, zero for 60°.
- Displacement factor: full converter $\cos\alpha$; semi converter $\cos(\alpha/2)$ (that's why the semi converter has the better input pf).
```

```example Semi-converter at α = 60°
:::given
Semi-converter current: height $I_0 = 10$ A, positive from 60° to 180°, negative from 240° to 360°.
:::find
Displacement factor and fundamental rms.
:::step The positive block is centred at
$(60^\circ + 180^\circ)/2 = 120^\circ$
:::step The voltage peak is at $90^\circ$, so the lag is
$120^\circ - 90^\circ = 30^\circ = \alpha/2$
:::step Displacement factor
$\cos30^\circ = 0.866$
:::step Fundamental rms: $0.9\times10$
$9$
:::step Times $\cos(\alpha/2)$
$9\times0.866 = 7.8$ A
:::answer
Displacement factor 0.866, $I_{1} \approx 7.8$ A. Sense check: a narrower block (120° instead of 180°) must have a smaller fundamental than 9 A ✓.
```

```watchout
- Do not add harmonic powers when the voltage is a pure sine.
- Rms of a sine is peak/$\sqrt2$; add rms values **in squares**, never directly.
```
