Push a swing at just the right rhythm and it goes higher and higher. A circuit with L and C has a rhythm of its own too. At one frequency the inductor's push and the capacitor's push cancel exactly, only R is left, and the current is as large as it can be. That is resonance, and it is how a radio picks one station out of many.

## Series RLC circuit

```formula
$$Z = R + j\left(\omega L - \frac{1}{\omega C}\right), \qquad |Z| = \sqrt{R^2 + (X_L - X_C)^2}$$
```

As frequency rises, $X_L$ rises and $X_C$ falls. At one frequency they are equal.

```definition
**Series resonance:** the condition $X_L = X_C$. Then the reactances cancel, and
$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}$$
```

```remember
At series resonance:
- Impedance is **minimum** and purely resistive: $Z = R$.
- Current is **maximum**: $I_0 = V/R$, and in phase with $V$ → **power factor = 1**.
- $V_L$ and $V_C$ are equal in size and opposite in phase (they cancel), but each can be **much larger** than the supply voltage: $V_L = V_C = QV$. They are 90° out of phase with the supply.
- Below $f_0$ the circuit is capacitive; above $f_0$ it is inductive.
```

## Quality factor

```formula
$$Q = \frac{\omega_0L}{R} = \frac{1}{\omega_0CR} = \frac{1}{R}\sqrt{\frac{L}{C}}$$
$Q$ is also the **voltage magnification** at resonance: $V_L = V_C = QV$.
```

## Bandwidth and half-power frequencies

The current falls to $I_0/\sqrt2$ (power to half) at two frequencies $f_1$ and $f_2$.

```formula
$$BW = f_2 - f_1 = \frac{R}{2\pi L}\ \text{(Hz)} = \frac{f_0}{Q}, \qquad \omega_2 - \omega_1 = \frac RL$$
$$f_0 = \sqrt{f_1f_2}$$ (geometric mean; for high Q, $f_0 \approx \frac{f_1 + f_2}{2}$)
```

```example Voltage across L at resonance
:::given
Series RLC, 10 V supply, resonance at 100 Hz, 3-dB bandwidth 5 Hz.
:::find
Voltage across L at resonance.
:::step $Q = f_0/BW = 100/5$
$20$
:::step $V_L = QV = 20\times10$
$200$ V
:::answer
**200 V** — twenty times the supply.
```

```example Resonant frequency and Q
:::given
$R = 10$ Ω, $L = 0.1$ H, $C = 10$ µF.
:::find
$f_0$, $Q$, bandwidth.
:::step $\sqrt{LC} = \sqrt{0.1\times10\times10^{-6}}$
$10^{-3}$ s
:::step $\omega_0 = 1/\sqrt{LC}$
$1000$ rad/s → $f_0 = 159$ Hz
:::step $Q = \omega_0L/R = 1000\times0.1/10$
$10$
:::step $BW = f_0/Q$
$15.9$ Hz
:::answer
**$f_0 = 159$ Hz, $Q = 10$, BW = 15.9 Hz.**
```

![Series resonance: current peaks at ω0, and the bandwidth sits between the half-power points](fig:ec7-curve)

## Combining Q of lossy parts

Each part's loss adds to the total loss, so the reciprocals of Q add:

```formula
$$\frac{1}{Q} = \frac{1}{Q_L} + \frac{1}{Q_C}$$
```

```example Inductor and capacitor with finite Q
:::given
Inductor Q = 60 in series with a capacitor Q = 240.
:::find
Overall Q.
:::step $\dfrac1Q = \dfrac1{60} + \dfrac1{240}$
$\dfrac{4 + 1}{240} = \dfrac{5}{240}$
:::step Invert
$48$
:::answer
**Q = 48.**
```

```watchout
Series resonance in power systems (e.g. a series capacitor with line inductance) can create dangerous over-voltages across components even though the supply voltage is normal.
```

## How the exam asks it

```remember
- $\omega_0 = 1/\sqrt{LC}$; $Z = R$ (minimum), I maximum, pf = 1.
- $Q = \omega_0L/R = \dfrac{1}{R}\sqrt{L/C}$; BW $= \omega_0/Q = R/L$.
- $\omega_0 = \sqrt{\omega_1\omega_2}$; voltage across L or C at resonance $= QV$.
```

**Typical GATE-style question:** A series RLC has R = 10 Ω, L = 0.1 H, C = 10 µF. The quality factor is (A) 1 (B) 10 (C) 100 (D) 0.1. Answer: (B), $\frac{1}{10}\sqrt{0.1/10^{-5}} = 10$.
