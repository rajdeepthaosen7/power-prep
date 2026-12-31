## The idea: wiggle a half-open gate

The Q point holds the gate half open: a steady current flows. Now add a small signal at the base, a few millivolts. The base voltage wiggles, the collector current wiggles with it, and the current makes a **large** wiggle of voltage over $R_C$. That is amplification.

The trick for the calculation: **look only at the wiggles**. The steady part is already done (bias). For the wiggles, a voltage that never changes is the same as ground.

```remember
**The signal picture of a circuit:**
- $V_{CC}$ is ground (it doesn't wiggle).
- Large capacitors are wires.
- The transistor is replaced by its small model.
```

## The small model of a transistor

**How strongly does the current follow the voltage?** $I_C = I_Se^{V_{BE}/V_T}$. Differentiate:

$$g_m = \frac{dI_C}{dV_{BE}} = \frac{I_C}{V_T}$$

At 1 mA: $1/26 = 38$ mA for each volt. It depends only on the current, not on the piece you bought. 

**What does the source feel at the base?** The base current is $\beta$ times smaller than the collector current, so $i_b = g_mv_{be}/\beta$. The resistance is

$$r_\pi = \frac{v_{be}}{i_b} = \frac{\beta}{g_m}$$

**And looking into the emitter?** There the whole current flows, so the resistance is only $r_e = 1/g_m = 26\ \text{mV}/I_C$: 26 Ω at 1 mA. (The same as the $r_d$ of a diode.) And $r_\pi = \beta r_e$: again the rule "base sees $\beta$ times more".

![The small model: a resistor at the base and a current source commanded by the base voltage](fig:ad6-pi)

```formula
$$g_m = \frac{I_C}{V_T}, \qquad r_\pi = \frac\beta{g_m}, \qquad r_e\approx\frac1{g_m}$$
```

## Common emitter: the gain, step by step

1. $v_i$ is at the base, the emitter at ground: $v_{be} = v_i$.
2. The current source draws $g_mv_i$.
3. It comes through $R_C$. More current, larger drop, so the collector goes **down**: $v_o = -g_mv_iR_C$.

```formula
$$A_v = -g_mR_C = -\frac{\beta R_C}{r_\pi}$$
```

The minus sign is the 180° phase shift: input up, output down.

**With a load** $R_L$ joined through a capacitor: for the signal it is parallel to $R_C$. Use $R_C\parallel R_L$.

### An emitter resistor that is not bypassed

Then the emitter follows the base, and most of $v_i$ sits over $R_E$: the signal current is about $v_i/R_E$ (exactly $v_i/(R_E + r_e)$). This same current goes through $R_C$:

```formula
$$A_v = -\frac{R_C}{R_E + r_e} \approx -\frac{R_C}{R_E}$$
```

Less gain. But now it is a ratio of two resistors, and neither $\beta$ nor heat matters. A **bypass capacitor** over $R_E$ gives both: for dc $R_E$ is there and holds the Q point, for the signal it is short-circuited and the gain is large.

```example Worked example 1: gain at a given current
$I_C = 2$ mA, $R_C = 3$ kΩ, $V_T = 25$ mV, emitter bypassed. Find the gain.
:::given $\given{2\ \text{mA}},\ \given{3\ \text{k}\Omega}$
:::find $A_v$
:::idea First $g_m$ from the current.
:::step Transconductance.
$2/25 = 0.08$ S
:::step Times $R_C$.
$0.08\times3000 = 240$
:::answer $\ans{A_v = -240}$
:::remember **It is also: dc drop over R_C divided by V_T** (6 V over 25 mV).
```

```example Worked example 2: input resistance (GATE 2004)
The base has two bias resistors of 10 kΩ. $R_E$ is bypassed. $\beta = 50$, $g_m = 10$ mS. Find $R_{in}$.
:::given $\given{10,\ 10\ \text{k}\Omega},\ \given{\beta = 50},\ \given{g_m = 10\ \text{mS}}$
:::find $R_{in}$
:::idea For the signal the supply is ground: all three lie side by side.
:::step Base resistance.
$50/10\ \text{mS} = 5$ kΩ
:::step Parallel.
$10\parallel10\parallel5$
:::answer $\ans{R_{in} = 2.5\ \text{k}\Omega}$
:::remember **Don't forget the bias resistors.**
```

```example Worked example 3: is it bypassed? (GATE 2014)
A CE stage has 10 kΩ from the source to the base, $R_C = 10$ kΩ, $R_E = 1$ kΩ with a bypass capacitor, $h_{fe} = 100$. Find the mid-band gain. The base resistance itself is small.
:::given $\given{R_S = 10\ \text{k}\Omega},\ \given{R_C = 10\ \text{k}\Omega},\ \given{\beta = 100}$
:::find $|A_v|$
:::idea Bypassed: the emitter is at ground. The base current is set by the 10 kΩ.
:::step Base current.
$i_b = v_i/10\text{k}$
:::step Collector current through 10 kΩ.
$v_o = 100\,i_b\times10\text{k}$
:::answer $\ans{|A_v| = 100}$
:::remember **10 would be R_C/R_E: right only without the capacitor.**
```

```example Worked example 4: feedback from the collector (GATE 2012)
A signal comes through 10 kΩ to the base. 100 kΩ go from the collector to the base. $R_C = 12$ kΩ, $\beta = 100$. Find $|A_v|$.
:::given $\given{R_S = 10\ \text{k}\Omega},\ \given{R_F = 100\ \text{k}\Omega}$
:::find $|A_v|$
:::idea The gain of the transistor alone is large, so the base hardly moves. What comes in through $R_S$ must leave through $R_F$.
:::step Equal currents.
$v_i/10 = -v_o/100$
:::answer $\ans{|A_v|\approx10}$
:::remember **You will see the same with the op-amp: R_F/R_S.**
```

## The three ways to connect it

One terminal is common to input and output. All three follow from the same model.

**Common collector (emitter follower).** Input at the base, output at the **emitter**. The emitter simply follows the base, 0.7 V lower. So the gain is about 1 and there is no turn-over. What is it good for? Its input feels $(\beta + 1)R_E$, very much, and its output has only about $r_e$, very little. It is a **buffer**: it can drive a heavy load without troubling the source.

**Common base.** Input at the **emitter**, base at ground. Push the emitter up: $v_{be}$ gets smaller, less current, the collector goes up. So no turn-over, and the gain is $+g_mR_C$. But the source must deliver the whole current: input resistance only $r_e$, current gain about 1. It is used at high frequency, because the capacitance between collector and base doesn't lie between output and input here.

```remember
| | Voltage gain | Current gain | $R_{in}$ | $R_{out}$ | Phase |
|---|---|---|---|---|---|
| **CE** | high | high | medium | medium | **180°** |
| **CB** | high | about 1 | **low** | high | 0° |
| **CC** | about 1 | high | **high** | **low** | 0° |
```

```example Worked example 5: from the base (GATE 2010)
10 V feeds the base through 10 kΩ and the collector through 50 Ω. $R_E = 100\ \Omega$, output at the emitter, $\beta = 100$, $V_{BE} = 0.7$ V. Find $V_o$.
:::given $\given{10\ \text{k}\Omega},\ \given{100\ \Omega},\ \given{\beta = 100}$
:::find $V_o$
:::idea From the base, 100 Ω look like 10 kΩ. So 9.3 V fall over two equal parts.
:::step Half of it.
$9.3/2 = 4.65$ V
:::step Test: collector at $10 - 46.5\ \text{mA}\times50 = 7.7$ V.
active, right
:::answer $\ans{V_o = 4.65\ \text{V}}$
:::remember **Emitter resistor × β, seen from the base.**
```

```example Worked example 6: into the emitter (GATE 2018)
The base goes through 10 kΩ to a fixed voltage. The emitter is joined to terminal a, with 1 kΩ from a to b (ground). $\beta = 100$, $V_{BE}$ constant. Find the Thevenin resistance at a-b.
:::given $\given{10\ \text{k}\Omega},\ \given{1\ \text{k}\Omega},\ \given{\beta = 100}$
:::find $R_{Th}$
:::idea Looking into the emitter, 10 kΩ are 101 times smaller.
:::step Seen from the emitter.
$10000/101 = 99\ \Omega$
:::step Parallel to 1 kΩ.
$99\parallel1000$
:::answer $\ans{R_{Th} = 90.1\ \Omega}$
:::remember **This is why a follower has a low output resistance.**
```

A **transformer** also changes impedances. What is the difference? The transformer only exchanges volts for amperes, $P_{out} = P_{in}$. The follower keeps the voltage and multiplies the current: $P_{out} > P_{in}$, with power from the supply (GATE 2009).

## Power stages: how much of the supply reaches the load?

- **Class A:** the Q point is in the middle, current flows all the time, also without a signal. At best 25 % (with a transformer 50 %).
- **Class B (push-pull):** an npn delivers the positive half, a pnp the negative half. Without a signal no current. 
- **Class AB:** a small bias keeps both just open, so that the gap of 0.7 V around zero (**crossover distortion**) vanishes.

**Efficiency of class B.** In each half the same current flows from the supply $V_{CC}$ and through the load with the peak $V_p$. Load: mean of $V_pI_p\sin^2$ = $\dfrac{V_pI_p}2$. Supply: $V_{CC}$ × mean current $\dfrac{2I_p}\pi$. Divide:

```formula
$$\eta = \frac\pi4\,\frac{V_p}{V_{CC}} \qquad (\text{at most } 78.5\ \%)$$
```

```example Worked example 7: a square wave (GATE 2007)
A push-pull follower on ±10 V drives 10 Ω. The input is a square wave of ±7 V. Find the efficiency.
:::given $\given{\pm10\ \text{V}},\ \given{\pm7\ \text{V}}$, drop 0.7 V
:::find $\eta$
:::idea The output is constant in each half. So no sine and no π: just out over in.
:::step Output.
$7 - 0.7 = 6.3$ V
:::step Same current from 10 V.
$6.3/10$
:::answer $\ans{\eta = 63\ \%}$
:::remember **Square wave: V_out/V_supply. Sine: times π/4.**
```

## Frequency response: why the gain falls at both ends

![Gain against frequency: coupling capacitors cut the low end, small stray capacitances the high end](fig:ad6-bode)

- **Low frequency:** coupling and bypass capacitors are no longer wires. They block. The gain falls.
- **High frequency:** the tiny capacitances of the junctions (some pF) become wires to ground. The gain falls.
- **In between (mid band)** the gain is flat.
- A **direct-coupled** amplifier has no coupling capacitors. So it stays flat **down to dc** (GATE 2005).

The capacitance between collector and base is the worst one. Its one end moves by $v_i$, the other by $-|A|v_i$. So its voltage is $(1 + |A|)v_i$, and it draws as much current as a capacitor $(1 + |A|)$ times larger. This is the **Miller effect**.

## Decibels

A chain of stages multiplies gains: $20\times50\times0.8$. Logarithms turn this into a sum. So we count gains in decibels. The word is defined for **power**:

$$\text{dB} = 10\log\frac{P_2}{P_1}$$

And since $P\propto V^2$ at the same resistance, and $\log V^2 = 2\log V$, for voltages the 10 becomes 20.

```formula
Power: $10\log\dfrac{P_2}{P_1}$. Voltage or current: $20\log\dfrac{V_2}{V_1}$.
```

```remember
Power: × 2 = 3 dB, × 10 = 10 dB. Voltage: × 2 = 6 dB, × 10 = 20 dB. Half power = −3 dB = voltage × 0.707.
```

```example Worked example 8: from dB to volts
Voltage gain 15 dB, input 0.8 V. Find the output.
:::given $\given{15\ \text{dB}},\ \given{0.8\ \text{V}}$
:::find $V_2$
:::idea Go back with ten to the power.
:::step Factor.
$10^{15/20} = 5.62$
:::step Times the input.
$0.8\times5.62$
:::answer $\ans{4.5\ \text{V}}$
:::remember **Voltage: divide by 20.**
```

```example Worked example 9: cable loss (GATE 2022)
Only 5 % of the power reaches the end of a cable. Find the loss in dB.
:::given $\given{P_2/P_1 = 0.05}$
:::find loss
:::idea A twentieth: a tenth (10 dB) and a half (3 dB).
:::step Logarithm.
$10\log20 = 13$
:::answer $\ans{13\ \text{dB}}$
:::remember **Power: 10 log.**
```

## The reason behind each result

```remember
- **$g_m = I_C/V_T$:** the slope of an exponential is proportional to its height.
- **Minus sign of CE:** more current, more drop over $R_C$.
- **$-R_C/R_E$:** the same current runs through both.
- **Follower:** the emitter is tied to the base by a fixed 0.7 V.
- **Gain falls at low frequency by large capacitors, at high frequency by small ones.**
```

## How the exam asks it

### What APSC asks

```remember
- CE, CB, CC: gains, resistances, phase.
- Class A, B, AB: efficiency and crossover distortion.
- Decibels.
```

### What GATE asks

```remember
- Mid-band gain with or without bypass.
- Resistance seen at the base or the emitter.
- Efficiency of push-pull.
```

**Typical GATE-style question:** An unbypassed emitter resistor in a CE amplifier (A) raises the gain (B) lowers the gain and makes it stable (C) has no effect on the signal (D) turns the phase by 90°. Answer: (B)
