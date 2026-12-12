Think of a glass of beer. The liquid is the real power P: it does the work. The foam is the reactive power Q: it fills the glass but you can't drink it. The whole glass is the apparent power S. The power triangle is just this picture drawn with a right angle.

## Instantaneous and average power

For $v = V_m\cos(\omega t + \theta_v)$ and $i = I_m\cos(\omega t + \theta_i)$:

```formula
$$p(t) = \frac{V_mI_m}{2}\cos(\theta_v - \theta_i) + \frac{V_mI_m}{2}\cos(2\omega t + \theta_v + \theta_i)$$
The second term averages to zero, so
$$P = \frac{V_mI_m}{2}\cos\phi = V_{rms}I_{rms}\cos\phi, \qquad \phi = \theta_v - \theta_i$$
For a resistor alone: $P = I_{rms}^2R$. Inductors and capacitors absorb **zero** average power.
```

```example Average power from time functions
:::given
$v = 120\sin(314t + 45^\circ)$ V, $i = 10\sin(314t - 10^\circ)$ A.
:::find
Average power.
:::step $\phi = 45^\circ - (-10^\circ)$
$55^\circ$
:::step $P = \frac{120\times10}{2}\cos55^\circ$
$600\times0.5736 = 344$ W
:::answer
**344 W.**
```

```example Power into an impedance
:::given
Current $5\cos(100\pi t + 100)$ A through $(4 - j3)$ Ω.
:::find
Average power.
:::step Only R absorbs: $P = I_{rms}^2R$, $I_{rms} = 5/\sqrt2$
$P = 12.5\times4$
:::answer
**50 W.**
```

## Complex power

```formula
$$\mathbf S = \mathbf V\mathbf I^* = P + jQ, \qquad |\mathbf S| = V_{rms}I_{rms}$$
- $P$ (W): real power; $Q$ (VAR): reactive power; $S$ (VA): apparent power.
- $Q > 0$: inductive (lagging); $Q < 0$: capacitive (leading).
- **Conservation:** total complex power of all loads = complex power from the source (add P's and Q's separately).
```

```remember
**Sign convention (passive):** with current entering the + terminal of an element, $P > 0$ means the element **absorbs** real power, $Q > 0$ means it **absorbs** reactive power. If the current is given leaving the element, reverse it first (add 180°).
```

```example Absorbing or delivering?
:::given
Load voltage $100\angle60^\circ$ V; current from load to source $10\angle-150^\circ$ A.
:::find
Does the load absorb or deliver P and Q?
:::step Current **into** the load: add 180°
$10\angle30^\circ$
:::step $\mathbf S = 100\angle60^\circ\times10\angle-30^\circ$
$1000\angle30^\circ = 866 + j500$
:::answer
**The load absorbs both real (866 W) and reactive (500 VAR) power.**
```

```example Two loads in parallel
:::given
Load 1: 10 kW at 0.8 leading. Load 2: 10 kVA at 0.8 lagging.
:::find
Total complex power.
:::step Load 1: $Q_1 = -10\tan36.87^\circ$
$-7.5$ kVAR → $\mathbf S_1 = 10 - j7.5$
:::step Load 2: $10\angle36.87^\circ$
$8 + j6$
:::step Add
$18 - j1.5$ kVA
:::answer
**$\mathbf S = 18 - j1.5$ kVA** (slightly leading overall; pf = 0.997).
```

![The power triangle: S is the hypotenuse, P the base, Q the height](fig:ec8-power)

## Power factor

```formula
$$\text{pf} = \cos\phi = \frac PS = \frac{P}{\sqrt{P^2 + Q^2}}$$
Correction capacitor: $Q_C = P(\tan\phi_1 - \tan\phi_2)$, $C = \dfrac{Q_C}{\omega V^2}$.
```

```example Capacitor size
:::given
Load 10 kW at 0.6 lagging on 230 V, 50 Hz; correct to unity.
:::find
Capacitance.
:::step $Q = 10\tan53.13^\circ$
$13.33$ kVAR
:::step $C = \dfrac{13330}{314.16\times230^2}$
$802$ µF
:::answer
**About 800 µF.**
```

## Maximum power transfer (AC)

```formula
- Load impedance free: $Z_L = Z_{th}^*$, $P_{max} = \dfrac{|V_{th}|^2}{4R_{th}}$ (rms).
- Load purely resistive: $R_L = |Z_{th}|$.
```

## How the exam asks it

```remember
- $\mathbf S = \mathbf V\mathbf I^* = P + jQ$.
- $Q > 0$ inductive (lagging); $Q < 0$ capacitive (leading).
- Capacitor to correct pf from $\phi_1$ to $\phi_2$: $Q_C = P(\tan\phi_1 - \tan\phi_2)$.
```

**Typical GATE-style question:** A load takes 3 kW and 4 kVAR. Its apparent power and power factor are (A) 7 kVA, 0.43 (B) 5 kVA, 0.6 (C) 5 kVA, 0.8 (D) 1 kVA, 0.75. Answer: (B).
