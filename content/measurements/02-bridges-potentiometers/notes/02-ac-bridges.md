## The general AC bridge

The Wheatstone idea works with AC too: four impedances $Z_1$–$Z_4$, an AC source, and an AC detector (headphones, vibration galvanometer, electronic null detector). At balance:

```formula
$$Z_1Z_4 = Z_2Z_3 \quad\Rightarrow\quad |Z_1||Z_4| = |Z_2||Z_3| \ \text{ and } \ \theta_1 + \theta_4 = \theta_2 + \theta_3$$
```

Because both the **magnitude** and the **angle** must balance, an AC bridge needs **two** adjustments. Equating real parts and imaginary parts gives two equations: one gives the unknown L or C, the other its resistance (loss).

```remember
- The two balance conditions are best made **independent** of each other (adjusting one does not upset the other) and **independent of frequency** (then the source frequency does not matter).
- Opposite arms should contain opposite kinds of reactance, or adjacent arms the same kind, so that the angles can balance.
```

## Which bridge measures what

```formula
| Bridge | Measures | Notes |
|---|---|---|
| **Maxwell's inductance** (L compared with standard L) | inductance | |
| **Maxwell's inductance–capacitance** | inductance (medium Q, 1–10) | uses a standard capacitor; balance independent of frequency |
| **Hay's** | inductance of **high-Q** coils (Q > 10) | R in series with C; balance depends slightly on frequency |
| **Anderson's** | inductance (precise), wide range of Q | modified Maxwell |
| **Owen's** | inductance (incremental inductance of iron-cored coils) | |
| **Heaviside–Campbell** (Campbell's) | **mutual inductance** | |
| **De Sauty's** | capacitance (lossless capacitors only) | simple, no loss balance |
| **Schering** | **capacitance and its loss angle (tan δ)**; testing insulators, cables, bushings at high voltage | |
| **Wien's** | **frequency** (also capacitance) | balance depends on frequency; also used in oscillators and harmonic distortion analysers |
```

## Maxwell's inductance–capacitance bridge

Unknown coil ($L_1$, $R_1$) in arm 1; arm 2: $R_2$; arm 3: $R_3$; arm 4: $R_4$ in **parallel** with $C_4$.

```formula
$$L_1 = R_2R_3C_4, \qquad R_1 = \frac{R_2R_3}{R_4}, \qquad Q = \omega C_4R_4$$
```

```example Maxwell bridge
:::given
$R_2 = 1000\ \Omega$, $R_3 = 500\ \Omega$, $C_4 = 0.5\ \mu$F, $R_4 = 1000\ \Omega$.
:::find
$L_1$ and $R_1$.
:::step $L_1 = 1000\times500\times0.5\times10^{-6}$
$0.25$ H
:::step $R_1 = \dfrac{1000\times500}{1000}$
$500\ \Omega$
:::answer
$L_1 = 0.25$ H, $R_1 = 500\ \Omega$.
```

## Schering bridge and tan δ

A real capacitor has a small loss, shown as a resistance. The angle by which its current falls short of leading by 90° is the **loss angle** δ; **dissipation factor** $D = \tan\delta$. Good insulation has very small tan δ (0.001–0.01). The Schering bridge measures both C and tan δ, which is why it is used to **test capacitors and high-voltage insulation**.

```formula
$$C_1 = C_2\frac{R_4}{R_3}, \qquad \tan\delta = \omega C_4R_4$$
```

## Wien's bridge

Arm 1: $R_1$ in series with $C_1$; arm 2: $R_2$ in parallel with $C_2$; arms 3, 4 resistors. Balance gives

```formula
$$\omega = \frac{1}{\sqrt{R_1R_2C_1C_2}}, \qquad\text{equal parts: } f = \frac{1}{2\pi RC}$$
```

So it **measures frequency**; with a known frequency it can find a capacitance.

## How the exam asks it

```remember
- AC balance: $Z_1Z_4 = Z_2Z_3$ — magnitudes and angles.
- L: Maxwell (medium Q), Hay (high Q), Anderson. M: Heaviside–Campbell.
- C: De Sauty (lossless), **Schering** (C + tan δ, insulation testing). Frequency: **Wien**.
```

```watchout
- Wien's bridge → frequency, not inductance.
- Hay's bridge → high-Q coils; Maxwell's → medium-Q.
```

**Typical GATE-style question:** The Schering bridge is used to measure (A) inductance and Q (B) capacitance and dielectric loss (tan δ) (C) frequency (D) mutual inductance. Answer: (B)
