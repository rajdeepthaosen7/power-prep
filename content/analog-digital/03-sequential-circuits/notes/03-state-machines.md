## The idea: a map of states

In the last lesson the circuit was given and we found the sequence. Now we go the other way: **we want a sequence, and must find the circuit.** This is the real work of a designer, and GATE asks parts of it.

The tool is a drawing. Make a circle for each state and an arrow for each clock pulse, with the input written on it. This **state diagram** is a map: stand in a circle, look at the input, follow the arrow.

## From diagram to circuit

There are only four steps, and no new idea in them:

1. Draw the **state diagram** and give each state a binary number.
2. Write the table: present state, input, **next state**.
3. For each flip-flop ask what its input must be (excitation). For a **D** flip-flop this is the easiest: $D$ **is** the next state.
4. Simplify each input with a K-map.

![Any state machine: flip-flops keep the state, gates calculate the next one](fig:ad3-machine)

```example Worked example 1: a Gray-code counter (GATE 2021)
Three D flip-flops must run through $Q_2Q_1Q_0$ = 000, 001, 011, 010, 110, 111, 101, 100 and again. Find $D_1$.
:::given the wanted sequence
:::find $D_1$
:::idea $D_1$ is the middle bit of the **next** state. So look for the states whose follower has a 1 in the middle.
:::step Followers with middle bit 1: 011, 010, 110, 111. They come after
$001, 011, 010, 110$
:::step Join 001 and 011: $Q_2 = 0$ and $Q_0 = 1$ stay.
$\bar Q_2Q_0$
:::step Join 010 and 110: $Q_1 = 1$ and $Q_0 = 0$ stay.
$Q_1\bar Q_0$
:::answer $\ans{D_1 = \bar Q_2Q_0 + Q_1\bar Q_0}$
:::more **D is a wish for tomorrow:** look at tomorrow's list and mark it at today's row.

**Wrong turns**
- Rows with Q₁ = 1 **now**: 011, 010, 110, 111.
- Joining 011 and 010 as well: allowed, but superfluous (consensus Q̄₂Q₁).
- Binary order assumed.

**The others:** D₂ = Q₁Q̄₀ + Q₂Q₀; D₀ = Q₂Q₁ + Q̄₂Q̄₁ = Q₂ ⊙ Q₁ ✓ XNOR.

**Check with 111:** next 101: D₁ = 0·1 + 1·0 = 0 ✓.

**No unused states:** all 8 are in the round.

**Why Gray?** Only one flip-flop changes at each clock: little current, no glitches, safe when read by another clock: pointer of FIFO memories.

**With T flip-flops:** T₁ = Q₁ ⊕ D₁: 1 only in rows 001 and 111: T₁ = Q̄₂Q̄₁Q₀ + Q₂Q₁Q₀.

**Way of work for any counter:** table: present | next | inputs; K-map; unused states test.
:::remember **D = next state. Collect the rows where it is 1.**
```

```example Worked example 2: a MOD-3 counter with JK
Two JK flip-flops must count 00, 01, 10, 00. Find the inputs.
:::given $\given{Q_1Q_0: 00 \to 01 \to 10 \to 00}$, state 11 never comes
:::find $J_1, K_1, J_0, K_0$
:::idea Use the excitation table. Every × is a gift.
:::step $Q_0$ goes 0→1, 1→0, 0→0.
$J_0 = 1, ×, 0$ and $K_0 = ×, 1, ×$
:::step $J_0$ is 1 in state 00 and 0 in state 10.
$J_0 = \bar Q_1$, $K_0 = 1$
:::step $Q_1$ goes 0→0, 0→1, 1→0.
$J_1 = 0, 1, ×$ and $K_1 = ×, ×, 1$
:::answer $\ans{J_1 = Q_0,\ K_1 = 1,\ J_0 = \bar Q_1,\ K_0 = 1}$
:::more **A don't-care is a free joker:** play it where it makes the hand simplest.

**Wrong turns**
- J₀ = 1: then 10 → 11.
- K's calculated with gates though 1 is enough.
- Excitation table wrong: 0→0: 0×; 0→1: 1×; 1→0: ×1; 1→1: ×0.

**Check:** 00: J₀ = 1: → 01 ✓; 01: J₁ = 1, K₀ = 1 → 10 ✓; 10: J₀ = 0, K₁ = 1 → 00 ✓.

**With D:** D₁ = Q₀ (·Q̄₁ or joker), D₀ = Q̄₁Q̄₀: one gate: JK needs none: this is the reason why JK was loved in the time of single chips.

**Duty:** Q₁: ⅓, Q₀: ⅓.

**50% duty with ÷3?** Needs both clock edges: a further flip-flop.

**MOD-3 × MOD-2** = 6 ✓ as in topic 2, example 4: now you see where its J's came from.

**11 → 00** ✓ safe.
:::remember **Unused states are "don't care", too.** Check at the end that 11 does not trap the counter: here $11 \to 00$. Good.
```

## A sequence detector, step by step

We want a circuit that gives 1 when the last three bits were 101, with overlap. What must it remember? Only how much of the pattern has come:

- **A:** nothing useful yet.
- **B:** the last bit was 1.
- **C:** the last two bits were 10.

Now go through the arrows:

- From **A**: 1 brings us to B; 0 leaves us in A.
- From **B**: 0 brings us to C; another 1 leaves us in B (the new 1 may be the beginning).
- From **C**: 1 completes 101. Output 1. And where to go? This last 1 can begin a new pattern, so to **B**. A 0 gives 100, useless: back to A.

![State diagram for 101 with overlap; the arrows show input / output](fig:ad3-101)

Without overlap the only change is: after a hit go to A.

```remember
- **Mealy machine:** the output stands on the **arrow**; it depends on the state and the input. It answers at once and needs fewer states.
- **Moore machine:** the output stands in the **circle**; it depends only on the state. It needs one more state here ("101 has come") and answers one clock later, but it is free of short false pulses.
- A pattern of $n$ bits: Mealy $n$ states, Moore $n + 1$.
```

```example Worked example 3: read a small machine (GATE 2012 idea)
A D flip-flop is fed by a 2:1 MUX with select $A$: input 0 is $\bar Q$, input 1 is $Q$. Describe its state diagram.
:::given $\given{D = \bar A\bar Q + AQ}$
:::find the arrows
:::idea Put $D$ in the place of the next state and look at the two values of $A$.
:::step $A = 1$: $D = Q$.
it stays, in both states
:::step $A = 0$: $D = \bar Q$.
it changes, in both states
:::answer $\ans{A = 1:\ \text{stay};\ A = 0:\ \text{change}}$
:::more **A coin on the table:** A = 1: leave it; A = 0: turn it.

**Wrong turns**
- "MUX with Q̄ at 0, so A = 0 resets".
- Arrows drawn with exchanged labels.

**State diagram:** two circles; loops labelled 1 at both; arrows both ways labelled 0 ✓: GATE shows four such pictures: test one arrow (A = 0 from 0 → 1) and one loop.

**D = Ā Q̄ + AQ = A ⊙ Q** ✓ XNOR: compare example 1 of the first lesson (XOR: T = X).

**Number of arrows:** states × input values = 4: a drawing with fewer is incomplete.

**With two inputs** at the MUX's select: 4 choices: hold, load, shift left, shift right: universal shift register 74194: exactly this with 4:1 MUX.

**Outputs:** Moore: written in the circle; Mealy: on the arrow "input/output".
:::remember **It is a T flip-flop with $T = \bar A$.**
```

```example Worked example 4: which states never change? (GATE 2023)
$B = \overline{A + A}$, $D = B\oplus C$. A right flip-flop has input $D$ and output $C$. A left flip-flop has input $C$, and its $\bar Q$ output is $A$. Which $ABCD$ stays the same at every clock?
:::given $\given{B = \bar A},\ \given{D = B\oplus C},\ \given{C^+ = D},\ \given{A^+ = \bar C}$
:::find $ABCD$ as a decimal number
:::idea "Does not change" means next state = present state. That gives equations.
:::step $C = D$ and $A = \bar C$, so $B = \bar A = C$.
$D = B\oplus C = C\oplus C = 0$
:::step So $D = C = B = 0$ and $A = 1$.
$ABCD = 1000$
:::answer $\ans{8}$
:::more **A place where the wind stands still:** wherever you throw the leaf, there it stays.

**Wrong turns**
- Simulating all 16: possible, but only C and A are memories: 4 states: quick too.
- B = A + A = A: the NOR inverts ✓.
- 0001 read from the wrong end.

**By simulation:** state (A, C): D = Ā ⊕ C; C⁺ = D; A⁺ = C̄: (1,0): D = 0: C⁺ = 0, A⁺ = 1 ✓ fixed. (0,0): D = 1 → (1,1) → D = 1 → (0,1) → D = 0 → (0,0): a round of three.

**So** four states: one fixed point and a loop of 3: a MOD-3 counter that can hang itself up in 1000: a lock-out example ✓.

**Method in equations:** memory equations with ⁺ taken away: A = C̄, C = Ā ⊕ C: from the second Ā = 0 ✓ at once: A = 1, C = 0.

**The same idea in analog:** equilibrium: dx/dt = 0.
:::remember **A fixed point: put next = present and solve.**
```

## The reason behind each result

```remember
- **States = what must be remembered**, nothing more.
- **$D$ = next state**, so D flip-flops are the easiest to design with.
- **Overlap:** after a hit, ask which part of the pattern is already there.
- **Mealy has fewer states:** it also uses the input.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Moore: output from the state only. Mealy: from state and input.
- State diagram: circles are states, arrows are clock steps.
```

### What GATE asks

```remember
- The logic for one flip-flop input of a given sequence.
- The state diagram of a given small circuit.
- Output list of a sequence detector.
```

**Typical GATE-style question:** The least number of flip-flops for a state machine with 9 states is (A) 3 (B) 4 (C) 8 (D) 9. Answer: (B)
