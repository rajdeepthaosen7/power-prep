## The idea: a circuit that remembers

Press the bell button: it rings. Let go: it stops. The bell remembers nothing. Now press the button in a lift. You let go, and the lamp in the button **stays on**, until the lift comes. Something in there has kept one fact: "this button was pressed".

All gates of the last chapter are like the bell. Take away the input, and the output is gone. A computer that forgets every number at once would be of no use. So we ask: **how can a circuit made of gates keep one bit?** The whole chapter grows out of the answer.

## Combinational versus sequential

```definition
- **Combinational circuit:** the output depends only on the inputs **now**.
- **Sequential circuit:** the output depends on the inputs now **and on what is stored**. What is stored is called the **state**.
```

## The basic memory: two inverters

The trick is very simple: **let the output feed itself.** Put two inverters in a loop. Suppose the first output is 1. The second makes 0 of it and gives this to the first. The first makes 1. That is what we began with, so everything agrees, and it stays so for ever. Now suppose the first output is 0. The second gives 1, the first gives 0. That agrees as well.

So there are **two stable states**, and the loop stays in the one in which it is. It stores one bit. It is called **bistable**.

![Two inverters in a loop: both states keep themselves alive](fig:ad3-loop)

**Its limitation:** we cannot get in. There is no input to tell it which state to take. We need a door.

## SR latch (with NOR gates)

Take a NOR gate in the place of each inverter. A NOR with a 0 on its second input is just an inverter, so with both extra inputs at 0 we have the old loop. But a 1 on the extra input forces the output of that gate to 0, whatever the loop says. Now we have two buttons:

- $S = 1$ (set) forces $\bar Q = 0$, and then $Q$ becomes 1.
- $R = 1$ (reset) forces $Q = 0$.
- Both 0: the loop holds what it has.

![The SR latch: S and R push the loop into one of its two states](fig:ad3-sr)

| S | R | next Q | |
|---|---|---|---|
| 0 | 0 | Q | hold |
| 0 | 1 | 0 | reset |
| 1 | 0 | 1 | set |
| 1 | 1 | not allowed | both outputs 0 |

**Why is 11 not allowed?** Both gates are forced to 0. So $Q$ and $\bar Q$ are equal, which is already nonsense. Worse is what comes next: if both buttons are let go at the same moment, both gates want to become 1, and it is a matter of chance which one wins.

With **NAND** gates it is the same with everything turned over: a **0** pushes, and 00 is the forbidden pair.

## Latch versus flip-flop

The latch hears its inputs all the time. In a large circuit that is dangerous: signals arrive at slightly different moments, and the latch would swallow every wrong value on the way. We want it to look only when all is ready. So we add a **clock**, a line that goes up and down in a steady beat, and let the inputs in only through two gates that the clock opens.

This **gated latch** is better, but the door is open for the whole time the clock is high. Whatever changes in that time still gets through. The final answer is to look only at **one instant**: the moment the clock goes up (or down).

```definition
- **Latch:** level-sensitive. It follows its inputs as long as the enable is high.
- **Flip-flop:** edge-triggered. It looks at its inputs only at the **edge** of the clock. At all other times it is deaf.
```

A latch is a window that stays open for a while. A flip-flop is a camera: click, and only that instant counts.

![The latch follows D while the clock is high; the flip-flop takes D only at the edge](fig:ad3-latch-ff)

## The four flip-flops

Each one was made because the one before had a fault.

1. **SR**: set and reset. Fault: 11 is not allowed.
2. **D**: give $S = D$ and $R = \bar D$, so 11 can never happen. It simply copies $D$ at the edge. This is the one used in registers.
3. **JK**: use the forbidden case for something good. Send the outputs back to the input gates: $S = J\bar Q$, $R = KQ$. Now $S$ and $R$ can never both be 1, because $Q$ and $\bar Q$ are not both 1. And with $J = K = 1$ it does the opposite of what it has: it **toggles**.
4. **T**: tie $J = K = T$. With $T = 1$ it toggles at each edge, with $T = 0$ it holds. This is the one for counters.

**The equations need not be learnt.** They say the same in letters. Take the SR: "the next $Q$ is 1 if I set, or if it was 1 and I do not reset": $Q^+ = S + \bar RQ$. Put $S = J\bar Q$ and $R = KQ$ into it and simplify: $Q^+ = J\bar Q + \bar KQ$. For $J = K = T$: $Q^+ = T\bar Q + \bar TQ = T\oplus Q$.

```formula
| Flip-flop | Next state | In words |
|---|---|---|
| **SR** | $Q^+ = S + \bar RQ$, $SR = 0$ | set, reset, hold |
| **D** | $Q^+ = D$ | copy |
| **JK** | $Q^+ = J\bar Q + \bar KQ$ | set, reset, hold, toggle |
| **T** | $Q^+ = T\oplus Q$ | toggle if $T = 1$ |
```

**The other way round: excitation.** When you design a circuit you know what the flip-flop **should** do, and ask which inputs make it do so.

```remember
| Q goes | D | T | J K |
|---|---|---|---|
| 0 to 0 | 0 | 0 | 0 × |
| 0 to 1 | 1 | 1 | 1 × |
| 1 to 0 | 0 | 1 | × 1 |
| 1 to 1 | 1 | 0 | × 0 |
```

The × in the JK column means "does not matter". For example 0 to 1: you may set ($J = 1, K = 0$) or toggle ($J = K = 1$). Both have $J = 1$, so $K$ is free.

## Converting flip-flops

You have one type and need another. The method is always the same: write what the new one should do as $Q^+$, and ask what input makes the old one do it.

```example Worked example 1: what does this circuit do? (GATE 2005)
A D flip-flop gets $D = X\oplus Q$. As what does it work?
:::given $\given{D = X\oplus Q}$
:::find the type
:::idea A D flip-flop does what $D$ says. So put $D$ in the place of $Q^+$ and read.
:::step Next state.
$Q^+ = X\oplus Q$
:::step $X = 0$: $Q^+ = Q$. $X = 1$: $Q^+ = \bar Q$.
hold, toggle
:::answer $\ans{\text{a T flip-flop with input } X}$
:::more **An XOR is a switch "invert or not":** X decides whether Q comes back as it is or turned over.

**Wrong turns**
- "D flip-flop, so a delay": the feedback changes its character.
- XNOR instead: then X = 0 toggles: T = X̄: the usual second option.

**Table**

| X | Q | D = Q⁺ |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**Method for all such circuits:** write Q⁺ = D = formula, put in the values of the input, name what remains: Q hold, Q̄ toggle, 0 reset, 1 set.

**Other feedbacks:** D = X + Q: once 1, always 1: "set and keep"; D = XQ: once 0, always 0; D = XQ̄: 0, or a pulse train.

**Use:** T flip-flop with enable: heart of every synchronous counter: T₀ = 1, T₁ = Q₀, T₂ = Q₁Q₀.

**With X = 1** for ever: frequency ÷ 2.
:::remember **From D to T: $D = T\oplus Q$. From D to JK: $D = J\bar Q + \bar KQ$.**
```

```example Worked example 2: JK from T (GATE 2014)
Make a JK flip-flop from a T flip-flop. Find $T$.
:::given $\given{Q^+ = J\bar Q + \bar KQ}$ is wanted
:::find $T$
:::idea $T$ must be 1 exactly when $Q$ is to change.
:::step If $Q = 0$, it changes when $J = 1$.
$J\bar Q$
:::step If $Q = 1$, it changes when $K = 1$.
$KQ$
:::step Join them. The product of sums form is the same function.
$T = J\bar Q + KQ = (J + Q)(K + \bar Q)$
:::answer $\ans{T = J\bar Q + KQ = (J + Q)(K + \bar Q)}$
:::more **T is a question: "Do you want to change?"** J is asked when Q is 0, K when Q is 1.

**Wrong turns**
- T = JQ + KQ̄: exchanged: compare with the D formula JQ̄ + K̄Q: there K̄, here K.
- T = J + K.

**By XOR:** T = Q ⊕ Q⁺ = Q ⊕ (JQ̄ + K̄Q): Q = 0: J; Q = 1: K ✓: general: T = Q ⊕ D.

**Check the four lines:** J = K = 0: 0 hold ✓; 1, 1: Q̄ + Q = 1 ✓ toggle; 1, 0: Q̄: changes only if 0 ✓ set; 0, 1: Q ✓.

**The product form** (J + Q)(K + Q̄) = JK + JQ̄ + KQ: JK is superfluous (consensus) ✓: GATE gave this form to confuse.

**Conversions to know**

| from → to | logic |
|---|---|
| D → T | D = T ⊕ Q |
| D → JK | D = JQ̄ + K̄Q |
| JK → D | J = D, K = D̄ |
| JK → T | J = K = T |
| T → D | T = D ⊕ Q |
:::remember **T asks only: does it change?**
```

```example Worked example 3: a strange flip-flop from a JK (GATE 2003)
An XY flip-flop: 00 gives 1, 01 holds, 10 toggles, 11 gives 0. Make it from a JK.
:::given $\given{XY: 00 \to 1,\ 01 \to Q,\ 10 \to \bar Q,\ 11 \to 0}$
:::find $J$ and $K$
:::idea For each line write the $J$ and $K$ that do the same. Then look for a simple rule.
:::step Set, hold, toggle, reset.
$JK = 10, 00, 11, 01$
:::step $J$ is 1, 0, 1, 0: the opposite of $Y$. $K$ is 0, 0, 1, 1: the same as $X$.
$J = \bar Y$, $K = X$
:::answer $\ans{J = \bar Y,\quad K = X}$
:::more **A menu in a foreign language:** the dishes are the same four.

**Wrong turns**
- J = Y: line 00 "gives 1" → J must be 1 ✓ Ȳ.
- K = X̄.
- 01 and 10 exchanged.

**Why are there never don't-cares here?** JK could use them: set: J = 1, K = × or 0? For "set" from any Q: Q = 0 needs J = 1; Q = 1 needs K = 0: both fixed as both Q can occur ✓.

**Characteristic equation:** Q⁺ = JQ̄ + K̄Q = ȲQ̄ + X̄Q: from this too J = Ȳ, K = X can be read directly: write the K-map of Q⁺ with X, Y, Q, group so that each group contains Q or Q̄: quick and always works.

**With a D flip-flop:** D = ȲQ̄ + X̄Q.

**Test one line:** XY = 11: J = 0, K = 1: reset ✓ 0.

**Such invented flip-flops** (AB, PN, MN) appear in most years: always the same two-step way.
:::remember **Translate line by line into set, hold, toggle, reset.**
```

```example Worked example 4: halving the frequency
A rising-edge D flip-flop has $\bar Q$ joined to $D$. The clock is 10 kHz. Find the frequency at $Q$.
:::given $\given{D = \bar Q},\ \given{f = 10\ \text{kHz}}$
:::find $f_Q$
:::idea At each rising edge $Q$ turns over. One full wave of $Q$ needs two turns.
:::step Two clock periods for one period of $Q$.
$10/2$
:::answer $\ans{5\ \text{kHz}}$
:::more **A door that opens at one push and closes at the next:** one full open-close needs two pushes.

**Wrong turns**
- 20 kHz.
- 10: "each edge": only the **rising** ones count; there are 10,000 of them a second.
- Duty the same as the clock's: Q has exactly 50%, whatever the clock's duty is: used to make a clean clock.

**n in a row:** f/2ⁿ: watch crystal 32,768 Hz → 15 stages → 1 Hz ✓.

**Condition:** delay of the flip-flop must be longer than the hold time: else D changes too early: mostly built in.

**With a latch** instead of an edge-triggered one: Q̄ → D while the clock is high: it swings as fast as it can: "race around": the reason for master-slave and edge triggering: a classical theory question.

**Phase:** Q changes at each rising edge; a second one with falling edges gives the same frequency shifted by 90°.
:::remember **Toggle = divide by 2.** All counters are built on this line.
```

```example Worked example 5: before and after the edge (GATE 2024)
$D = X\oplus Y\oplus Q$ with $X = 1$, $Y = 0$, and now $Q = 1$. Find $D$ and $Q$ after one clock.
:::given $\given{X = 1,\ Y = 0,\ Q = 1}$
:::find $D$ and $Q$ after the edge
:::idea Three moments: $D$ from the old $Q$; the edge; $D$ again from the new $Q$.
:::step Before.
$D = 1\oplus0\oplus1 = 0$
:::step At the edge.
$Q = 0$
:::step After. The gates see the new $Q$.
$D = 1\oplus0\oplus0 = 1$
:::answer $\ans{D = 1,\ Q = 0}$
:::more **A photo at the moment of the flash:** before it people may move, after it too, only the flash counts.

**Wrong turns**
- D = 0 as the final answer: this was before.
- Q = 1.
- X ⊕ Y ⊕ Q read as OR.

**If the clock goes on:** Q: 1, 0, 1, 0: as X ⊕ Y = 1: toggle; with X = Y: hold: so it is a T flip-flop with T = X ⊕ Y ✓ (example 1).

**What circuit is this really?** Sum output of a serial adder/parity checker: Q remembers the parity of all bits so far: X alone: parity of a stream.

**Timing sketch:** D(old) stable → set-up time → edge → Q new after t_pd → D new after t_xor. Max. frequency: 1/(t_pd + t_xor + t_setup).

**In exam** they ask "just after the clock": mark which moment: write two columns, "before" and "after", each time.
:::remember **Old value in, click, new value out.**
```

```example Worked example 6: two flip-flops on one clock (GATE 2016)
Both start at 0. Flip-flop A has $J = K = 1$. Flip-flop B has $J = K = \bar Q_A$. Find the next state.
:::given $\given{Q_AQ_B = 00},\ \given{J_A = K_A = 1},\ \given{J_B = K_B = \bar Q_A}$
:::find next $Q_AQ_B$
:::idea All flip-flops look at the **same instant**, and at that instant $Q_A$ is still the old one.
:::step A toggles.
$Q_A = 1$
:::step B saw $\bar Q_A = 1$, the old value, so it toggles too.
$Q_B = 1$
:::answer $\ans{Q_AQ_B = 11}$
:::more **A group photo:** everyone looks at how the others stood **before** the flash.

**Wrong turns**
- 10: B looks at the new Q̄_A = 0: that would be a ripple thought.
- 01.

**Going on:** 11: Q̄_A = 0: B holds; A → 0: 01; then Q̄_A = 1: B → 0, A → 1: 10; then A → 0, B holds: 00: cycle in Q_BQ_A: 00, 11, 10, 01: a **down** counter ✓ as T_B = Q̄_A.

**With Q_A instead:** up counter: 00, 01, 10, 11.

**Hold time in real life:** it works only because Q_A changes a little later than the edge: clock skew (B gets its clock later) can destroy it: a serious theme in chip design.

**Writing style that avoids errors:** a row for the present state with all J, K; then the next row: never change one bit in the same row.
:::remember **In a common-clock circuit everybody uses the old values.**
```

## Race-around condition

Take a **level**-triggered JK with $J = K = 1$. The clock goes high and $Q$ toggles. But the outputs are led back to the input gates, and the door is still open. So the new $Q$ comes in and toggles it again, and again, as long as the clock stays high. When it falls, nobody knows where it stops. This is the **race-around** condition.

It needs all of these: feedback from the output, $J = K = 1$, and a clock pulse longer than the delay of the flip-flop. The simple SR latch has no such feedback, so it has no race-around (GATE 2012).

```watchout
**Three cures:** make the pulse shorter than the delay (hard to do), use **edge triggering**, or use a **master-slave** JK.
```

**Master-slave** is like an airlock with two doors. The master takes the input while the clock is high. The slave is closed at that time. When the clock falls, the master closes and the slave opens and shows the result. Both doors are never open together, so the new output cannot run back.

## Timing terms

A camera needs a still subject. If you move at the moment of the click, the picture is blurred.

- **Setup time:** $D$ must be still for this time **before** the edge.
- **Hold time:** and for this time **after** it.
- **Propagation delay:** from the edge until the output has changed.

So the clock can not be as fast as we like. The output must change ($t_{pd}$), pass through the gates ($t_{gate}$), and be still before the next edge ($t_{setup}$):

$$T_{min} = t_{pd} + t_{gate} + t_{setup}$$

## The reason behind each result

```remember
- **Memory = feedback:** an output that keeps itself alive.
- **11 not allowed in SR:** both sides are forced to the same value.
- **D** solves it by an inverter, **JK** by feedback, **T** is a JK with one input.
- **Edge:** so that only one instant counts.
- **Race-around:** feedback while the door is open.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- The two outputs of a flip-flop are complements.
- $J = K = 1$ toggles. Latch: level. Flip-flop: edge.
- Two inverters in a loop: bistable.
- Race-around: JK, level-triggered, long pulse. Cure: master-slave or edge.
```

### What GATE asks

```remember
- What does a flip-flop with some gates do? Put the gates into $Q^+$.
- Conversion of one type into another.
- State after one or a few clock pulses, with the **old** values.
- Frequency at the output.
```

**Typical GATE-style question:** A JK flip-flop with J = K = 1 is clocked. Its output (A) stays the same (B) resets to 0 (C) sets to 1 (D) toggles. Answer: (D)
