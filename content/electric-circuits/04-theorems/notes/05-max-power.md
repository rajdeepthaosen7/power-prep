## The question

A source with internal resistance $R_s$ (or any circuit reduced to its Thevenin form $V_{Th}$, $R_{Th}$) feeds a load $R_L$. Which load gets the **most power**?

- If $R_L$ is very small, a big current flows, but the voltage across the load is tiny → little power.
- If $R_L$ is very large, the voltage across it is nearly $V$, but the current is tiny → little power.

So somewhere in between there is a best value.

## Deriving the condition

```formula
$$I = \frac{V}{R_s + R_L}, \qquad P_L = I^2R_L = \frac{V^2R_L}{(R_s + R_L)^2}$$
```

Make $P_L$ largest by setting $dP_L/dR_L = 0$:

$$\frac{(R_s+R_L)^2 - R_L\cdot2(R_s+R_L)}{(R_s+R_L)^4} = 0 \ \Rightarrow\ R_s + R_L - 2R_L = 0 \ \Rightarrow\ R_L = R_s$$

```definition
**Maximum power transfer theorem (DC):** A load gets maximum power when its resistance **equals the Thevenin (source) resistance**: $R_L = R_{Th}$. Then
$$P_{max} = \frac{V_{Th}^2}{4R_{Th}}$$
```

```example Table of load power
:::given
$V = 12$ V, $R_s = 3\ \Omega$.
:::find
Load power for $R_L$ = 1, 3, 9 Ω.
:::step $R_L = 1$: $I = 12/4 = 3$ A
$P = 9\times1 = 9$ W
:::step $R_L = 3$: $I = 12/6 = 2$ A
$P = 4\times3 = 12$ W
:::step $R_L = 9$: $I = 12/12 = 1$ A
$P = 1\times9 = 9$ W
:::answer
Most power (12 W $= 12^2/(4\times3)$ ✓) at $R_L = R_s = 3\ \Omega$.
```

![Load power peaks at RL = Rth, where efficiency is only 50 %](fig:ec4-maxpower)

## Efficiency at maximum power

At $R_L = R_s$, the same current flows through both equal resistances, so they take **equal** power:

```remember
- Efficiency at maximum power transfer = **50 %**: half the power is lost inside the source.
- So if a load gets 30 W at maximum power transfer, the source **generates 60 W**.
- Power systems never work this way (they want high efficiency, so $R_L \gg R_s$). Electronics and communication circuits (amplifier to speaker, antenna to receiver) do, because there the signal power matters most.
```

## AC sources

Now the source has impedance $Z_s = R_s + jX_s$.

```formula
| Load allowed | Best load | Maximum power |
|---|---|---|
| Any complex $Z_L$ | $Z_L = Z_s^* = R_s - jX_s$ (**complex conjugate**: reactances cancel) | $\dfrac{V_{rms}^2}{4R_s}$ |
| Pure resistance only | $R_L = \lvert Z_s\rvert = \sqrt{R_s^2 + X_s^2}$ | less than above |
```

Why the conjugate: with $X_L = -X_s$ the circuit is at resonance, the reactances cancel, and we are back to the DC problem with $R_L = R_s$.

```example Resistive load on a complex source
:::given
$Z_s = 4 + j3\ \Omega$; the load must be purely resistive.
:::find
Best $R_L$.
:::step $|Z_s|^2 = 4^2 + 3^2$
$25$
:::step Square root
$5\ \Omega$
:::answer
$R_L = 5\ \Omega$ = the magnitude of $Z_s$. (Not 4 Ω, the real part, and not $4 - j3$, which is not resistive.)
```

## When the source side can be changed

The theorem answers "which **load**?" for a **fixed** source. If instead the **load is fixed** and we can change a resistance on the **source side**, the answer is different: make the source resistance as **small as possible**.

```example Variable resistor across the series resistor
:::given
10 V source → 6 Ω in series → 3 Ω load. A variable $R$ is connected across the 6 Ω.
:::find
$R$ for maximum load power.
:::step The load is fixed; more load current means more load power
we want the smallest series resistance
:::step $R = 0$ shorts the 6 Ω
series resistance $= 0$
:::step Load voltage
$10$ V → $P = 10^2/3 = 33.3$ W
:::answer
$R = 0$. (Using "$R_L = R_s$" here would be wrong.)
```

## Variable resistance with a fixed reactance

```remember
- $V$ feeds a variable $R$ in series with a fixed $X$: $P = \dfrac{V^2R}{R^2 + X^2}$, largest at $R = |X|$, giving $P_{max} = \dfrac{V^2}{2|X|}$.
- As $R$ goes from 0 to ∞, the current phasor $I = V/(R + jX)$ traces a **semicircle** of diameter $V/X$ (at $R = 0$, $I = V/X$ at 90°; at $R = \infty$, $I = 0$).
```

## How the exam asks it

```remember
- DC: $R_L = R_{Th}$, $P_{max} = V_{Th}^2/4R_{Th}$, efficiency 50 %.
- AC, any load: $Z_L = Z_s^*$. AC, resistive load: $R_L = |Z_s|$.
- Fixed load, variable source resistance → make it zero.
- Current locus with variable $R$ and fixed $X$: semicircle, diameter $V/X$.
```

```watchout
- Load power at maximum transfer is half of the power **generated**.
- Resistive load on a complex source: use the magnitude $|Z_s|$.
```

**Typical GATE-style question:** A source of 20 V with 5 Ω internal resistance feeds a variable load. The maximum power is (A) 80 W (B) 40 W (C) 20 W (D) 10 W. Answer: (C), $20^2/(4 \times 5)$.
