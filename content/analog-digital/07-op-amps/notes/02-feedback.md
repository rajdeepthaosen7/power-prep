## What feedback is

**Feedback** means taking a part of the output and sending it back to the input.

```definition
- **Negative feedback:** the fed-back signal **opposes** the input. It lowers the gain but makes it stable and exact, widens the bandwidth, reduces distortion and noise, and changes the input and output resistances in useful ways. Used in all amplifiers.
- **Positive feedback:** the fed-back signal **adds** to the input. It makes the circuit unstable: it latches to a rail (Schmitt trigger) or oscillates (oscillators).
```

## The closed-loop gain

Let $A$ be the amplifier gain and $\beta$ the fraction of the output fed back. With negative feedback:

```formula
$$A_f = \frac{A}{1 + A\beta} \quad\xrightarrow{A\beta\gg1}\quad A_f \approx \frac{1}{\beta}$$
$A\beta$ = **loop gain**.
```

So when $A$ is huge, the gain depends **only on $\beta$**, i.e. only on the feedback resistors, not on the op-amp. That is the whole point.

```example Gain from β
:::given
Non-inverting amplifier: output → 2 kΩ → (−) input → 1 kΩ → ground.
:::find
$\beta$ and the closed-loop gain.
:::idea A third of the output is sent back and must equal the input. So the output is three times the input.
:::step Fraction of $v_o$ at the − input (divider)
$\beta = \dfrac{1}{1 + 2} = \dfrac13$
:::step $A_f \approx 1/\beta$
$3$
:::answer
Gain 3 $= 1 + 2/1$ ✓ (the non-inverting formula of topic 3).
:::remember **A_f = 1/β.**
```

## Is it negative or positive? Trace the loop

Follow a small rise of the output once round the loop and see whether it comes back **opposing** itself.

```remember
- Feedback from the output to the **− input** through resistors/capacitors → **negative**.
- Feedback to the **+ input** → **positive**, unless another **inverting** stage sits in the loop. Count the inversions: an even number in total (counting the op-amp's own − input as one) → negative feedback.
```

```example Feedback through a second op-amp
:::given
Op-amp 1 has $v_i$ on its − input. Its output goes to op-amp 2, an inverter (gain −1), whose output is $v_o$. $v_o$ comes back through a divider ($R_2$ on top, $R_1$ to ground) to the **+** input of op-amp 1.
:::find
Type of feedback and $v_o$.
:::idea Go round the loop once: does the change come back against itself? The second op-amp turns the sign.
:::step Suppose $v_o$ rises: the + input of op-amp 1 rises
op-amp 1 output rises
:::step Op-amp 2 inverts it
$v_o$ falls → opposes the original rise
:::step So the loop is negative: virtual short holds, $v_+ = v_-$
$\dfrac{R_1}{R_1 + R_2}v_o = v_i$
:::answer
$v_o = \left(1 + \dfrac{R_2}{R_1}\right)v_i$. Seeing "feedback to +" and answering "saturation" is the trap.
:::remember **Count the inversions, do not look at + or −.**
```

```example Buffer built from two op-amps
:::given
Op-amp 1: $V_{in}$ on +. Its output is $V_{out}$. Op-amp 2 is a voltage follower of $V_{out}$, and its output goes back to the − input of op-amp 1.
:::find
What the circuit is.
:::idea The follower only passes the output on. So the first op-amp makes the output equal to the input.
:::step The follower gives $V_{out}$ to the − input
$v_- = V_{out}$
:::step Negative feedback → virtual short
$V_{out} = V_{in}$
:::answer
A **buffer** (unity-gain follower).
:::remember **Full feedback = buffer.**
```

## The four types of negative feedback

Name a feedback circuit by two questions:
1. What is **sampled** at the output? **Voltage** (feedback network across the output, in parallel) or **current** (feedback network in series with the load).
2. How is it **mixed** at the input? As a **voltage** (feedback signal in series with the input signal) or as a **current** (fed into the input node, in parallel).

```formula
| Type (sampled–mixed) | Also called | Input R | Output R | Stabilises | Example |
|---|---|---|---|---|---|
| **Voltage–voltage** | series–shunt | ↑ raised | ↓ lowered | voltage gain | **non-inverting amplifier** |
| Voltage–current | shunt–shunt | ↓ | ↓ | transresistance | inverting amplifier |
| Current–voltage | series–series | ↑ | ↑ | transconductance | emitter resistor stage, V→I converter |
| Current–current | shunt–series | ↓ | ↑ | current gain | |
```

```remember
- **Series** mixing at the input raises input R; **shunt** mixing lowers it.
- Sampling **voltage** lowers output R (good voltage source); sampling **current** raises it (good current source).
- The non-inverting amplifier: divider across the output (voltage sampled), fed-back voltage in series with the input at the − terminal (voltage mixed) → **voltage–voltage**.
```

## How the exam asks it

```remember
- $A_f = A/(1 + A\beta) \approx 1/\beta$.
- Negative feedback: stable exact gain, wider bandwidth, less distortion.
- Trace the loop and count inversions to tell negative from positive.
- Type = sampled (V/I) – mixed (V/I); non-inverting amp = voltage–voltage.
```

```watchout
- Feedback reaching the + input is not always positive: check for an inverter in the loop.
- Series mixing raises $R_{in}$ — not the other way round.
```

**Typical GATE-style question:** An op-amp non-inverting amplifier uses which type of negative feedback? (A) voltage-series (B) current-series (C) voltage-shunt (D) current-shunt. Answer: (A)
