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
:::more **The more current, the more sensitive the valve.**

**Wrong turns**
- 0.08 · 3 = 0.24: kΩ.
- + sign: the output falls when the input rises ✓.
- V_T = 0.7.

**Shortcut:** 6 V/25 mV = 240 ✓: so with a 12 V supply no more than about 300 to 400 per stage.

**Load of 3 kΩ connected:** 1.5 kΩ: −120: halves.

**R_E of 100 Ω not bypassed:** 3000/(12.5 + 100) = −26.7: tame, but the same for each transistor ✓.

**r_e = V_T/I = 12.5 Ω:** gain = R_C/r_e: the engineer's way of thinking.

**Largest input:** about 5 mV: more and the exponential curve distorts.

**Temperature:** V_T = kT/q grows: gain −0.3% per °C.

**Input resistance:** β · 12.5 = 1.25 kΩ for β = 100.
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
:::more **Three doors side by side:** the crowd flows through all.

**Wrong turns**
- 5 kΩ: only r_π.
- 25 kΩ: sum.
- One 10 kΩ taken as "up to the supply: does not count": the supply stands still for signals: it is ground ✓.

**r_π = β/g_m** ✓; I_C = g_m V_T = 0.25 mA.

**If R_E = 1 kΩ were not bypassed:** 5 + 51 = 56 kΩ: R_in = 4.6 kΩ: now the bias resistors rule ✓.

**Meaning:** a source with 2.5 kΩ of its own loses half of its voltage: gain halved: matching thought.

**Coupling capacitor for 20 Hz:** C = 1/(2π · 20 · 2.5 k) = 3.2 µF ✓ typical follow-up.

**How to get a large R_in?** Follower in front, or bootstrapping, or MOSFET.

**Output resistance** is R_C, not touched by these three.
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
:::more **The capacitor decides:** one little part changes 10 into 100.

**Wrong turns**
- 10.
- g_m R_C: r_π not given: "small" is the hint ✓.
- 1000 = β · R_C/R_E.

**Without the capacitor:** i_b = v/(10 + 101 · 1) = v/111: gain 100 · 10/111 = 9 ✓ near R_C/R_E = 10.

**Sign:** −100.

**From which frequency on is it bypassed?** The capacitor must be small against what the emitter sees: R_E ∥ (R_S + r_π)/(β + 1) = 1000 ∥ 100 = 91 Ω, not against 1 kΩ ✓: with 100 µF: 17.5 Hz.

**Why have R_E at all?** dc stability: feedback for dc, none for signals: having both.

**Mid-band** = coupling capacitors shorted, tiny transistor capacitances open ✓: three words, one picture: bathtub upside down.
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
:::more **A seesaw with the base as its fixed point.**

**Wrong turns**
- 100 · 12/10 = 120.
- 12/10.
- 100/12.

**How exact?** r_π and bias matter: transistor gain without feedback: about g_m · 12 k ∥ 100 k: some hundreds: error a few percent: about 9 to 10 ✓: "nearest".

**Another way, Miller:** R_F looks at the base like 100 k/(1 + A): with A = 400: 250 Ω: base almost at ground: "virtual ground" ✓.

**Input resistance:** 10 kΩ + 0.2; **output** resistance falls too.

**dc:** the same resistor sets the bias (collector feedback, bjt example 8) ✓ one part, two jobs.

**Type:** shunt-shunt: transresistance: v_o/i = −100 kΩ.

**If R_F = 1 MΩ:** formula says 100: not true any more: A must be much larger than the wanted gain ✓.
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
:::more **Two equal partners share the voltage,** though one is called 100 Ω and the other 10,000.

**Wrong turns**
- 9.3 V: base resistor ignored.
- 9.3 · 100/10,100 = 0.09: not multiplied.
- Saturation assumed because of large current.

**Exactly with 101:** 9.3 · 10.1/20.1 = 4.67 ✓ inside the range.

**Current:** 46.5 mA; I_B = 0.465 mA.

**When would it saturate?** Collector 10 − 50 I, emitter 100 I: distance 0.2: I = 65 mA: not reached ✓. With R_B = 1 kΩ: I = 9.3/(110) = 84 mA wanted: saturated: then V_o about 6.5 V.

**A follower is an impedance changer:** gain 1, current × 100.

**Output resistance:** 10 k/101 ∥ 100 = 50 Ω.

**Heat:** (7.7 − 4.65) · 46.5 mA = 0.14 W.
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
:::more **The other end of the telescope:** what was large looks small.

**Wrong turns**
- 10 k ∥ 1 k = 909 Ω.
- 101 · 10 k.
- 1 kΩ: only the visible one.

**Test:** press 1 mA into a: emitter takes 0.91 mA less, base share 9 µA: 10 kΩ · 9 µA = 90 mV ✓.

**"V_BE constant"** means r_e = 0; else add V_T/I: 25 Ω at 1 mA.

**Two rules, always the pair:**
- from the base: R_E × (β + 1)
- from the emitter: R_B ÷ (β + 1) ✓

**Darlington:** twice: 10,000 times: follower with 1 Ω from 10 kΩ.

**In a regulated supply** the pass transistor is such a follower: output resistance small, voltage steady ✓.

**Thevenin voltage:** about V_B − 0.7 with the small drop. Asked in the longer version.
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
:::more **A lift that runs always between the same two floors:** the wasted height is constant.

**Wrong turns**
- π/4 · 0.63 = 49.5%: sine formula.
- 70%: drop of 0.7 forgotten.
- 6.3²/10².

**Powers:** I = 0.63 A; out 3.97 W; in 6.3 W; in the transistors 2.33 W ✓.

**Sine of 7 V peak:** 49.5%.

**Best cases:** class B sine 78.5%, square 100% ✓: from this came class D: a square wave with changing width + filter: over 90%: every phone and Bluetooth box.

**Dead zone:** near zero both are off (±0.7 V): crossover distortion with a sine; with a square hardly visible ✓.

**Class A:** 25% (R load), 50% (transformer) at the most.

**Largest heat in class B (sine)** is not at full output but at 2/π = 64% of it ✓ an MCQ.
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
:::more **An echo scale:** each 20 dB one zero more.

**Wrong turns**
- 10^(1.5) = 31.6: power formula.
- 0.8 + 15.
- 0.8 · 15 = 12.

**By steps:** 15 dB = 20 − 5: ×10 ÷ 1.78 = 5.62; or 6 + 6 + 3 = 2 · 2 · 1.41 = 5.65 ✓ no calculator.

**In dBV:** 0.8 V = −1.94 dBV; +15 = 13.06 dBV ✓.

**Power gain** is also 15 dB if both resistances are equal: factor 31.6 ✓ why there are two formulas: P ~ V².

**Chain:** gains in dB are added: three stages of 15: 45 dB: 178.

**Half-power point:** −3 dB: voltage 0.707.

**Negative dB:** −15: 0.142 V.

**Memory card:** 3 dB = ×2 power, 10 dB = ×10 power, 6 and 20 for voltage.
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
:::more **From 100 litres 5 arrive.**

**Wrong turns**
- 10 log 0.95 = 0.22: the lost part used.
- 20 log 20 = 26.
- −13 given as loss: "loss of 13 dB" is positive ✓.

**By steps:** ÷10 (10 dB), ÷2 (3 dB) ✓ no calculator.

**Voltage at the end:** √0.05 = 22%.

**Per length:** cable of 100 m: 0.13 dB/m: after 200 m: 26 dB: 0.25% ✓ dB add, factors multiply.

**An amplifier of +13 dB** brings it back to the same power, but with noise.

**Compare:** fibre 0.2 dB/km: after 65 km the same 13 dB ✓: this is why the world is wired with glass.

**To ask back:** "which part is lost?" 95% = 13 dB; 99% = 20 dB; 50% = 3 dB.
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
<!-- gate: skip -->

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
