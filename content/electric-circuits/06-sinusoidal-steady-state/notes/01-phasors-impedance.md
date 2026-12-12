In an AC circuit everything wiggles: voltage and current rise and fall fifty times a second. Writing the sine curves out every time would be slow.

A phasor is a shortcut. Since every voltage and current in the circuit has the same frequency, we only need two numbers for each one: how big (the rms value) and how far ahead or behind it is (the angle). Draw it as an arrow, and AC problems become simple arithmetic with arrows.

## Sinusoids and their values

```formula
$v(t) = V_m\sin(\omega t + \theta)$, $\omega = 2\pi f$.
- **RMS value:** $V = \dfrac{V_m}{\sqrt2} = 0.707V_m$
- **Average (over a half cycle):** $V_{avg} = \dfrac{2V_m}{\pi} = 0.637V_m$
- **Form factor** $= \dfrac{V_{rms}}{V_{avg}} = 1.11$; **peak (crest) factor** $= \dfrac{V_m}{V_{rms}} = 1.414$
- $\dfrac{V_{avg}}{V_{rms}} = \dfrac{2\sqrt2}{\pi} = 0.9$
```

## Phasors

```definition
**Phasor:** a complex number that carries the **rms magnitude** and the **phase angle** of a sinusoid of known frequency: $v(t) = V_m\cos(\omega t + \theta) \ \leftrightarrow\ \mathbf V = \dfrac{V_m}{\sqrt2}\angle\theta$.
Always write both quantities as the **same** function (both cosines or both sines) before comparing angles.
```

```formula
Useful conversions: $\sin\theta = \cos(\theta - 90^\circ)$, $\cos\theta = \sin(\theta + 90^\circ)$.
Rectangular ↔ polar: $a + jb = r\angle\phi$, $r = \sqrt{a^2 + b^2}$, $\phi = \tan^{-1}(b/a)$.
```

```example Writing a current phasor
:::given
$v = 100\sqrt2\cos(100\pi t)$ V (reference), $i = 10\sqrt2\sin(100\pi t + 45^\circ)$ A.
:::find
Current phasor.
:::step Change sine to cosine: $\sin(\theta + 45^\circ) = \cos(\theta + 45^\circ - 90^\circ)$
$\cos(\theta - 45^\circ)$
:::step RMS magnitude $= 10\sqrt2/\sqrt2$
$10$ A
:::answer
**$\mathbf I = 10\angle-45^\circ$ A** (current lags by 45°: an R–L load).
```

![How current sits against voltage in R, L and C](fig:ec6-phasors)

## Impedance

```formula
| Element | Impedance | Voltage vs current |
|---|---|---|
| R | $R$ | in phase |
| L | $jX_L = j\omega L$ | V **leads** I by 90° |
| C | $-jX_C = \dfrac{1}{j\omega C}$ | V **lags** I by 90° |
Series: $Z = Z_1 + Z_2 + \ldots$; parallel: $\dfrac1Z = \dfrac1{Z_1} + \dfrac1{Z_2} + \ldots$ (admittance $Y = 1/Z = G + jB$).
```

```remember
- $X_L \propto f$ (inductor: short at DC, open at very high $f$).
- $X_C \propto \dfrac1f$ (capacitor: open at DC, short at very high $f$). Halving $f$ **doubles** $X_C$.
- All DC circuit laws (KVL, KCL, Thevenin, superposition) work with phasors and impedances.
```

```example Total impedance from currents
:::given
$\mathbf V = 3 + j4$ V across two parallel impedances with currents $1 + j1$ A and $0.2 - j0.6$ A.
:::find
Total impedance.
:::step Total current
$\mathbf I = 1.2 + j0.4$ A
:::step $Z = \mathbf V/\mathbf I$: multiply top and bottom by $1.2 - j0.4$
$\dfrac{(3 + j4)(1.2 - j0.4)}{1.44 + 0.16}$
:::step Numerator: $3.6 - j1.2 + j4.8 + 1.6$
$5.2 + j3.6$
:::step Divide by 1.6
$3.25 + j2.25$ Ω
:::answer
**$Z = 3.25 + j2.25$ Ω.**
```

```example Capacitor loading a signal generator
:::given
Source with internal resistance 50 Ω at 1 kHz; open-circuit 10 V p-p; with a capacitor across it, 8 V p-p.
:::find
Capacitance.
:::step Divider (phasor): $\dfrac{X_C}{\sqrt{50^2 + X_C^2}} = 0.8$; square both sides
$X_C^2 = 0.64(2500 + X_C^2)$
:::step $0.36X_C^2 = 1600$
$X_C = 66.67$ Ω
:::step $C = \dfrac{1}{2\pi fX_C} = \dfrac{1}{2\pi\times1000\times66.67}$
$2.39\times10^{-6}$ F
:::answer
**C = 2.39 µF.**
```

```watchout
Voltages across R and C (or L) do **not** add arithmetically: they are 90° apart. Use $V = \sqrt{V_R^2 + (V_L - V_C)^2}$ in a series circuit.
```

## How the exam asks it

```remember
- RMS $= 0.707V_m$; average (half cycle) $= 0.637V_m$; form factor 1.11; crest factor 1.414.
- R: in phase; L: I lags 90°; C: I leads 90°.
- $Z = R + j(X_L - X_C)$, $X_L = \omega L$, $X_C = 1/(\omega C)$.
```

**Typical GATE-style question:** A sinusoid has a peak value of 100 V. Its rms value is (A) 63.7 V (B) 70.7 V (C) 100 V (D) 141.4 V. Answer: (B).
