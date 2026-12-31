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
