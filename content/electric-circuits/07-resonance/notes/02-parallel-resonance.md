Parallel resonance is the mirror image. Now the L and C currents cancel each other, so the line current is as small as possible and the circuit's impedance is as large as possible. A tank circuit at resonance looks almost like an open circuit to the supply.

## Ideal parallel LC (tank) circuit

```formula
Admittance: $$Y = \frac{1}{R} + j\left(\omega C - \frac{1}{\omega L}\right)$$
Resonance when $\omega C = \dfrac{1}{\omega L}$: $$\omega_0 = \frac{1}{\sqrt{LC}}$$
```

```remember
At parallel resonance (ideal):
- **Admittance minimum** → **impedance maximum** (infinite for pure L ∥ C).
- **Line current minimum** (zero for pure L ∥ C), in phase with voltage, pf = 1.
- A large current circulates between L and C: $I_L = I_C = Q\,I_{line}$ (**current magnification**). That is why it is called a **tank** circuit.
- **Below** $f_0$: the inductor's current dominates → network is **inductive**. **Above** $f_0$: capacitive.
- Pure L ∥ C impedance: $Z = \dfrac{j\omega L}{1 - \omega^2LC}$ — rises from 0 at DC to ∞ at $\omega_0$ (inductive), then comes back from $-j\infty$ towards 0 (capacitive).
```

## Practical tank circuit (coil with resistance R in parallel with C)

```formula
$$\omega_0 = \sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$$
Impedance at resonance (dynamic impedance): $$Z_D = \frac{L}{CR}$$
```

```example Dynamic impedance
:::given
Coil $L = 0.25$ mH with $R = 10$ Ω, in parallel with $C = 100$ pF.
:::find
Resonant frequency and dynamic impedance.
:::step $\dfrac{1}{LC} = \dfrac{1}{0.25\times10^{-3}\times100\times10^{-12}}$
$4\times10^{13}$
:::step $\dfrac{R^2}{L^2} = \dfrac{100}{6.25\times10^{-8}}$
$1.6\times10^{9}$ (negligible)
:::step $\omega_0 \approx \sqrt{4\times10^{13}}$
$6.32\times10^6$ rad/s → $f_0 = 1.007$ MHz
:::step $Z_D = \dfrac{L}{CR} = \dfrac{0.25\times10^{-3}}{100\times10^{-12}\times10}$
$250$ kΩ
:::answer
**$f_0 \approx 1$ MHz, $Z_D = 250$ kΩ.**
```

## Q and bandwidth (parallel)

```formula
$$Q = \frac{f_0}{BW}, \qquad Q = \omega_0CR_p = \frac{R_p}{\omega_0L}$$ ($R_p$ = parallel resistance)
```

```example Q from bandwidth
:::given
Network resonant at 150 kHz with bandwidth 600 Hz.
:::find
Q.
:::step $Q = f_0/BW = 150000/600$
$250$
:::answer
**Q = 250.**
```

## Series versus parallel resonance

| | Series | Parallel |
|---|---|---|
| Impedance at $f_0$ | minimum ($R$) | maximum ($L/CR$) |
| Current at $f_0$ | maximum | minimum |
| Magnification | voltage ($QV$) | current ($QI$) |
| Below $f_0$ | capacitive | inductive |
| Above $f_0$ | inductive | capacitive |
| Called | acceptor circuit | rejector circuit |

## How the exam asks it

```remember
- Ideal tank: $\omega_0 = 1/\sqrt{LC}$, $Z \to \infty$, line current minimum.
- Practical tank: $\omega_0 = \sqrt{\dfrac{1}{LC} - \dfrac{R^2}{L^2}}$; dynamic impedance $= L/(CR)$.
- Series: acceptor (Z min); parallel: rejector (Z max).
```

**Typical GATE-style question:** At resonance, a parallel LC tank circuit offers (A) zero impedance (B) maximum impedance (C) impedance equal to R (D) capacitive impedance. Answer: (B).
