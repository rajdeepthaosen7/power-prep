## The idea: look at what you do, and correct it

Close your eyes and try to draw a straight line. It gets crooked. Open them, and it is straight, although your hand is no better. You **see** the error and correct it.

An amplifier alone draws with its eyes shut. Its gain changes with heat, with the piece, with the load. **Negative feedback** opens its eyes: a part of the output is brought back and compared with the input. The amplifier then works on the difference.

![Feedback: a part of the output is subtracted from the input](fig:ad6-fb)

## The gain with feedback

Three lines, read off the picture:

1. The part brought back: $x_f = \beta x_o$.
2. The amplifier sees only the difference: $x_d = x_i - \beta x_o$.
3. It amplifies this: $x_o = A(x_i - \beta x_o)$.

Bring $x_o$ to one side: $x_o(1 + A\beta) = Ax_i$.

```formula
$$A_f = \frac{A}{1 + A\beta}$$
If $A\beta\gg1$: $\quad A_f\approx\dfrac1\beta$
```

$A\beta$ is the **loop gain**: the gain once round the loop. Look at the second formula: **$A$ is gone!** The gain is set only by $\beta$, and $\beta$ is made of two resistors. So a wild, changing amplifier becomes an exact one. We pay with gain, and gain is cheap.

```example Worked example 1: a wild amplifier gets tame
$A = 1000$, $\beta = 0.01$. Then $A$ falls to 500. Find $A_f$ before and after.
:::given $\given{A = 1000 \to 500},\ \given{\beta = 0.01}$
:::find $A_f$
:::idea Put both in.
:::step Before.
$1000/11 = 90.9$
:::step After.
$500/6 = 83.3$
:::answer $\ans{90.9 \to 83.3}$
:::more **A wild horse with a good rider:** half its strength gone, and the pace hardly changes.

**Wrong turns**
- A/(1 − Aβ).
- 100 for both: the ideal 1/β.
- 50% → 45.

**Rule for small changes:** relative change ÷ (1 + Aβ): 11 ✓; for the large jump of 50% the direct way is needed.

**More loop gain:** A = 100,000: 99.9 → 99.8 ✓: op-amps.

**What is paid?** Gain: 1000 → 91: one more stage. Harold Black drew this on a newspaper on a ferry in 1927: telephone amplifiers had drifted too much.

**All gifts divide or multiply by the same 11:** distortion ÷ 11, bandwidth × 11, resistances × or ÷ 11 ✓.

**What feedback does not cure:** noise that comes in with the signal.

**Danger:** if the phase turns by 180° while Aβ is still 1: oscillator ✓ link to stability.
:::remember **A fell by 50 %, A_f only by 8 %.**
```

## What else we win

**Stability.** Differentiate $A_f$ with respect to $A$ and divide by $A_f$:

$$\frac{dA_f}{A_f} = \frac{1}{1 + A\beta}\,\frac{dA}{A}$$

Every small change is divided by $1 + A\beta$. The same is true of distortion and of noise that arise **inside** the amplifier.

**Bandwidth.** Let $A = \dfrac{A_0}{1 + jf/f_H}$. Put it into $A_f$ and multiply above and below by $1 + jf/f_H$:

$$A_f = \frac{A_0}{1 + A_0\beta + jf/f_H} = \frac{A_0/(1 + A_0\beta)}{1 + jf/[f_H(1 + A_0\beta)]}$$

The gain is divided by $1 + A_0\beta$, the bandwidth is **multiplied** by it. Their product stays the same.

```formula
$$\text{gain}\times\text{bandwidth} = \text{constant}$$
```

```example Worked example 2: bandwidth
An amplifier has a gain of 1000 and a bandwidth of 10 kHz. With feedback the gain shall be 50. Find the new bandwidth.
:::given $\given{1000},\ \given{10\ \text{kHz}},\ \given{A_f = 50}$
:::find $BW_f$
:::idea The product stays.
:::step Product.
$1000\times10\ \text{kHz} = 10$ MHz
:::step Divide by the new gain.
$10\ \text{MHz}/50$
:::answer $\ans{200\ \text{kHz}}$
:::more **A blanket of fixed area:** shorter but wider.

**Wrong turns**
- 10 kHz/20.
- 10 · 50 = 500 kHz.
- 190 kHz: (20 − 1).

**1 + Aβ = 20:** β = 0.019 ✓.

**Why does it hold?** One pole: A = A₀/(1 + jf/f_b): with feedback the pole moves to f_b(1 + A₀β) ✓.

**Rise time:** 0.35/200 kHz = 1.75 µs against 35 µs.

**Two stages of 50 each:** 2500 with 200 · 0.64 = 129 kHz ✓: better than one stage with 2500 (4 kHz): a favourite follow-up.

**Lower cut-off frequency** goes down by 20 too: f_L/20.

**Op-amp 741:** 1 MHz: gain 100: 10 kHz ✓ the same law.

**Not valid** with several poles close together: peaks arise.
:::remember **20 times less gain, 20 times more bandwidth.**
```

## Input and output resistance

Don't learn the table. Ask two questions.

### 1. How is it joined at the input?

- **Series:** the feedback voltage stands **against** the source, as someone who pushes back at the door. For the same current you must push harder. The source feels a **larger** resistance. In letters: the amplifier gets $v_d$, the source needs $v_i = v_d(1 + A\beta)$ for the same current. So $R_{in}(1 + A\beta)$.
- **Shunt:** the feedback draws an extra **current** from the source. More current for the same voltage: a **smaller** resistance, $R_{in}/(1 + A\beta)$.

### 2. What does it watch at the output?

- **Voltage:** when a load pulls the voltage down, the amplifier sees it and pushes against it. The voltage hardly gives way, as with an ideal voltage source: **small** $R_{out}/(1 + A\beta)$.
- **Current:** it defends the current. Like an ideal current source: **large** $R_{out}(1 + A\beta)$.

```remember
**Series: × (1 + Aβ). Shunt: ÷ (1 + Aβ).** At the input and at the output. (To watch a voltage you connect **across** the output: shunt. To watch a current you stand **in** its way: series.)

| Name (output, input) | $R_{in}$ | $R_{out}$ | It becomes a good |
|---|---|---|---|
| Voltage-series | ↑ | ↓ | voltage amplifier |
| Current-series | ↑ | ↑ | voltage to current |
| Voltage-shunt | ↓ | ↓ | current to voltage |
| Current-shunt | ↓ | ↑ | current amplifier |
```

```example Worked example 3: a current amplifier (GATE 2019)
A current-controlled current source has $R_{in} = 10\ \Omega$ and $R_{out} = 100$ kΩ. It gets negative feedback with loop gain 9. Find the new output impedance.
:::given $\given{100\ \text{k}\Omega},\ \given{A\beta = 9}$
:::find $R_{out,f}$
:::idea Its output is a current. So the feedback watches the current: series.
:::step Factor.
$1 + 9 = 10$
:::step Multiply.
$100\times10$
:::answer $\ans{1000\ \text{k}\Omega}$
:::more **A stubborn tap:** delivers its litres whatever the counter-pressure.

**Wrong turns**
- 10 kΩ: divided.
- 900 kΩ: × 9.
- 100 Ω for the input.

**Table of the four families**

| amplifier | R_in | R_out |
|---|---|---|
| voltage | × | ÷ |
| current | ÷ | × |
| transconductance | × | × |
| transresistance | ÷ | ÷ |

✓ one thought is enough: feedback always makes it **more ideal**.

**Ideal current amplifier:** input 0, output endless.

**Gain:** ÷ 10.

**Sampling names:** output current sampled "in series", input mixed "in shunt": shunt-series ✓.

**Real circuit:** two transistors with R from the second emitter to the first base.

**Loop gain 9 or 1 + Aβ = 9?** Read: "loop gain" = Aβ ✓.
:::remember **Good current source: large. R_in falls to 1 Ω.**
```

```example Worked example 4: more feedback (GATE 2013)
The output **voltage** is sampled, and $v_f = kv_{out}$ is subtracted in **series** from the input. $k$ is increased. What happens to the impedances?
:::given voltage watched, series at the input
:::find $R_{in}$, $R_{out}$
:::idea Two questions, two answers.
:::step Series at the input.
$R_{in}$ rises
:::step Voltage at the output.
$R_{out}$ falls
:::answer $\ans{R_{in}\uparrow,\ R_{out}\downarrow}$
:::more **A better listener and a stronger speaker:** takes nothing from the source, gives freely to the load.

**Wrong turns**
- Both rise.
- Reversed.
- "k small, so nothing changes."

**Why R_in rises:** the feedback voltage stands against the input voltage: less is left over the input: less current ✓.

**Why R_out falls:** if a load pulls the output down, feedback falls, the amplifier pushes more: the droop shrinks ✓.

**Factor:** 1 + kA for both.

**Limits:** k → ∞: gain 1/k; ideal voltage amplifier.

**Example:** op-amp follower: k = 1: R_in 10¹¹, R_out 0.001 Ω ✓.

**Formula version:** R_in(1 + kA), R_out/(1 + kA): the question comes with words, with numbers or with graphs.

**Two keywords suffice:** "series in" → up; "voltage out" → down.
:::remember **What we want from a voltage amplifier.**
```

### How to recognise the type in a circuit

```remember
- Does the feedback begin **directly at the output node**? It watches the voltage. Otherwise (at an emitter or source resistor in the way of the output current): the current.
- Does it end **at the same node as the signal** (the base)? Shunt. At another node (the emitter)? Series.
```

```example Worked example 5: name it (GATE 2004)
A CE stage has a resistor $R_F$ from the collector to the base. $R_E$ is bypassed. The output is at the collector. Which feedback is it?
:::given $R_F$ from collector to base
:::find the type
:::idea Where does it begin, where does it end?
:::step Begins at the output node.
watches the voltage: shunt
:::step Ends at the base, where the signal comes in.
shunt
:::answer $\ans{\text{shunt-shunt (voltage-shunt)}}$
:::more **Follow the wire:** where does it start, where does it end?

**Wrong turns**
- Voltage-series: the end is not in the emitter.
- Current-series: that would be R_E.
- "Positive": the CE stage turns the sign: negative ✓.

**Test by shorting:** set v_o = 0: feedback gone → voltage sampled ✓; set i_o = 0 and feedback gone → current sampled. For the input: does it land on the same node as the signal? shunt; on another terminal (emitter)? series ✓.

**Four standard pictures**

| circuit | type |
|---|---|
| R_F collector to base | voltage-shunt |
| R_E unbypassed, output at collector | current-series |
| follower | voltage-series |
| second emitter to first base | current-shunt |

✓.

**Effect here:** both resistances fall, gain ≈ R_F/R_S.

**Op-amps:** inverting = voltage-shunt, non-inverting = voltage-series ✓.
:::remember **R_E would be current-series, but it is bypassed.** The emitter follower is voltage-series with β = 1.
```

## When the correction comes too late

Each stage delays the signal a little. At high frequency the delay can reach half a period. Then the part that comes back no longer subtracts: it **adds**. If the loop gain is still 1 at this frequency, the circuit keeps itself going without any input. It has become an **oscillator**.

```formula
Oscillation (Barkhausen): $\quad |A\beta| = 1\ $ and the phase once round the loop is $360°$.
```

An unwanted oscillation is a fault. A wanted one is a signal generator. You will meet it in the chapter on op-amps.

## The reason behind each result

```remember
- **$A_f\approx1/\beta$:** the amplifier only makes the difference small; the resistors decide.
- **Gain × bandwidth constant:** both are changed by the same factor $1 + A\beta$.
- **Series raises:** someone pushes back. **Shunt lowers:** someone draws current too.
- **Watching the voltage makes a voltage source, watching the current a current source.**
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $A_f = A/(1 + A\beta)$ with numbers.
- Advantages of negative feedback: stable gain, bandwidth, less distortion.
```

### What GATE asks

```remember
- Type of feedback in a circuit.
- Change of the input and output impedance.
```

**Typical GATE-style question:** An amplifier with open-loop gain 1000 has negative feedback with β = 0.01. The closed-loop gain is about (A) 1000 (B) 100 (C) 91 (D) 10. Answer: (C), because 1000 / (1 + 10) ≈ 91.
