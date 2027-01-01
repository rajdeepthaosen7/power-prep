## The idea: does the news help or hinder?

The output is led back to the input. Two things can happen.

- The part that comes back works **against** the change. The circuit calms down and holds its value. **Negative feedback.**
- It works **with** the change. A small change grows, and the circuit runs to a rail or swings for ever. **Positive feedback.**

A thermostat is the first kind: too warm, heating off. A microphone in front of its own loudspeaker is the second: a small noise becomes a howl.

## What feedback is

```definition
- **Negative feedback:** opposes the change. Gives a stable, exact gain, more bandwidth, less distortion. Used in every amplifier.
- **Positive feedback:** adds to the change. Used in Schmitt triggers (it snaps) and in oscillators (it swings).
```

## The closed-loop gain

Let $\beta$ be the part of the output that comes back. The amplifier sees $v_i - \beta v_o$. So $v_o = A(v_i - \beta v_o)$, and

```formula
$$A_f = \frac{A}{1 + A\beta} \approx \frac1\beta \quad (A\beta\gg1)$$
```

The proof, and what else feedback changes, is in the lesson "Negative feedback" of the transistor chapter. For an op-amp $A$ is so large that $\dfrac1\beta$ is practically exact.

```example Worked example 1: gain from β
From the output 2 kΩ lead to the − input, and from there 1 kΩ to ground. The signal is at +. Find $\beta$ and the gain.
:::given $\given{2\ \text{k}\Omega},\ \given{1\ \text{k}\Omega}$
:::find $\beta$, $A_f$
:::idea The divider sends a third back. This third must equal the input.
:::step Divider.
$\beta = 1/3$
:::answer $\ans{A_f = 3}$
:::more **A reporter who tells only a third of the truth:** so the output must be three times as large, till his report fits.

**Wrong turns**
- 2: R_f/R₁ of the inverting type.
- β = 1/2.
- −3.

**With real gain A = 1000:** 3/(1 + 3/1000) = 2.991 ✓.

**Input resistance:** practically endless; output resistance ÷ (Aβ) ✓.

**β = 1:** follower; **β = 0.01:** gain 100.

**Bandwidth:** 1 MHz · β = 333 kHz ✓.

**Is only the ratio important?** Yes, but: too small resistors load the op-amp (5 mA), too large ones pick up noise: 1 to 100 kΩ ✓.

**Change:** a capacitor across the 2 kΩ: gain falls to 1 at high f (not to 0) ✓ MCQ.

**β from the output's view:** switch off v_i (ground +): same circuit for inverting and non-inverting: same β ✓.
:::remember **1/β = 1 + 2/1, the non-inverting formula.**
```

## Is it negative or positive? Trace the loop

Looking only at the sign of the input where the wire ends is not enough when there are two op-amps. **Walk once round the loop.** Suppose the output rises a little. Follow this rise through everything until you are back at the output. Does it come back as a fall? Negative. As a rise? Positive.

![Walk once round the loop: one turn-over makes it negative](fig:ad7-loop)

```remember
**Count the turn-overs in the loop** (each passage through a − input is one). **Odd: negative feedback. Even or none: positive.**
```

```example Worked example 2: back to the plus input, and still negative
Op-amp 1 has $v_i$ at its − input. Its output goes to an inverter with gain −1, whose output is $v_o$. From $v_o$ a divider ($R_2$ on top, $R_1$ to ground) leads to the + input of op-amp 1. Find $v_o$.
:::given one turn-over in the loop: the inverter
:::find $v_o$
:::idea Trace it: does the change come back against itself?
:::step $v_o$ rises, + rises, output of op-amp 1 rises.
rise
:::step The inverter turns it over.
$v_o$ falls: negative
:::step So the virtual short holds.
$\dfrac{R_1}{R_1 + R_2}v_o = v_i$
:::answer $\ans{v_o = \left(1 + \dfrac{R_2}{R_1}\right)v_i}$
:::more **A message passed through two hands: one of them turns it over.**

**Wrong turns**
- "Fed to +, so positive: saturates" ✓: the trap.
- −(1 + R₂/R₁).
- Gain counted twice.

**Finish:** v₊ = v_i: v_o · R₁/(R₁ + R₂) = v_i: v_o = (1 + R₂/R₁) v_i ✓: positive sign.

**Rule:** count the turn-overs around the loop: odd = negative ✓.

**Why build it so?** Op-amp 1 output = −v_o: one gets both signs: balanced output ✓.

**The danger:** two op-amps in the loop: two lags: may swing at high frequency ✓.

**Method in general:** assume a small rise at one point, walk round, look what comes back ✓ 15 seconds: do this before any calculation.

**Transistor in the loop** (CE stage turns over): regulator circuits: the op-amp's + is then the feedback input ✓.
:::remember **"Feedback to plus" alone proves nothing.**
```

```example Worked example 3: the same without the inverter (GATE 2014)
Now the divider comes from an output that has not been turned over, and it ends at the + input. What is the output?
:::given no turn-over in the loop
:::find $v_o$
:::idea A rise comes back as a rise.
:::step It grows until it hits something.
the rail
:::answer $\ans{+V_{sat}\ \text{or}\ -V_{sat}}$
:::more **A microphone before its own loudspeaker:** it howls up to the limit.

**Wrong turns**
- Formula 1 + R₂/R₁.
- 0: a possible but unstable balance: like a pencil on its tip ✓.

**Which rail?** Depends on the start and the input: v_i at −: large positive → −V_sat ✓. It is a Schmitt trigger: switching points ±βV_sat.

**Example:** β = 0.1, ±12 V: ±1.2 V ✓.

**Mathematically** the equation gives a finite value: 1/(1 − Aβ): nonsense for a system that is not stable ✓: algebra does not know stability.

**Test questions:** "Find v_o" with + and − exchanged in the drawing: look twice at the signs ✓: examiners do it on purpose.

**Both feedbacks present:** the stronger one decides: β₋ > β₊: stable ✓ (negative resistance circuit).

**Used in:** oscillators, memory cells.
:::remember **All gain formulas are void here.**
```

```example Worked example 4: a buffer in disguise (GATE 2025)
Op-amp 1 has $V_{in}$ at +. Its output is $V_{out}$. A follower copies $V_{out}$ to the − input of op-amp 1. What is the circuit?
:::given full output led back to −
:::find function
:::idea A copy is as good as the original.
:::step The − input is at $V_{out}$, and the virtual short holds.
$V_{out} = V_{in}$
:::answer $\ans{\text{a buffer}}$
:::more **A mirror behind a mirror:** the picture remains true.

**Wrong turns**
- "Two op-amps: gain 2."
- Integrator.
- Positive feedback: follower does not turn over; ends at −: negative ✓.

**What is the second op-amp for?** Takes no current from the output line: remote sensing ✓: voltage measured far away at the load.

**If the follower had gain 2:** V_out = V_in/2 ✓: the inverse of what lies in the feedback: general law: G = 1/β.

**So with a divider, a squarer, a multiplier in the feedback** one gets multiplier, root, divider ✓: square rooter: x² in the loop.

**A diode/transistor in the feedback:** logarithm ✓.

**Speed:** the added lag may cause ringing.

**Exam time:** 20 seconds if one follows the signal; five minutes if one writes all equations.
:::remember **Don't count op-amps. Follow the signal.**
```

## The four types of negative feedback

Two questions give the name.

1. **What is watched at the output?** The **voltage** (network across the output) or the **current** (network in the way of the load current).
2. **What is given back at the input?** A **voltage** in series with the signal, or a **current** into the same node.

```remember
| Watched, given back | Other name | $R_{in}$ | $R_{out}$ | Example |
|---|---|---|---|---|
| **Voltage, voltage** | voltage-series | ↑ | ↓ | **non-inverting amplifier** |
| Voltage, current | voltage-shunt | ↓ | ↓ | inverting amplifier |
| Current, voltage | current-series | ↑ | ↑ | voltage to current converter |
| Current, current | current-shunt | ↓ | ↑ | current amplifier |
```

**Why is the inverting amplifier "current"?** Its feedback resistor ends at the same node at which the signal current arrives. There currents are compared. In the non-inverting amplifier the signal sits at +, the feedback at −: two different points, so voltages are compared.

```example Worked example 5: name it (GATE 2009)
In a non-inverting amplifier the divider lies across the output, and its tap goes to −. Name the feedback.
:::given divider across the output, tap at −, signal at +
:::find type
:::idea Finger on the wire: where does it begin, where does it end?
:::step Begins across the output.
voltage
:::step Ends at another point than the signal.
voltage
:::answer $\ans{\text{voltage-voltage (voltage-series)}}$
:::more **Two questions, two answers:** what is measured? how is it mixed?

**Wrong turns**
- Voltage-shunt: this is the inverting amplifier ✓.
- Current-series: load as part of the divider path.

**The four op-amp pictures**

| circuit | type |
|---|---|
| non-inverting | voltage-series |
| inverting | voltage-shunt |
| V to I, load floating in the feedback, signal at + | current-series |
| current amplifier | current-shunt |

✓.

**What follows here:** R_in up, R_out down ✓: by 1 + Aβ.

**Two naming habits:** "series-shunt" names input first, "voltage-series" output first ✓: GATE's options mix them: read the words, not the order.

**Voltage-voltage** = voltage in and out: ideal: endless and zero.

**Test by short:** load shorted: feedback dies: voltage sensing ✓.
:::remember **Same node: current. Other node: voltage.**
```

## The reason behind each result

```remember
- **$1/\beta$:** the op-amp makes the returned part equal to the input.
- **Odd number of turn-overs = negative:** the news comes back reversed.
- **Series raises, shunt lowers the resistance:** someone pushes back, or someone draws along.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Advantages of negative feedback. $A_f = A/(1 + A\beta)$.
```

### What GATE asks

```remember
- Negative or positive in circuits with two op-amps.
- The type of feedback.
```

**Typical GATE-style question:** An op-amp non-inverting amplifier uses which type of negative feedback? (A) voltage-series (B) current-series (C) voltage-shunt (D) current-shunt. Answer: (A)
