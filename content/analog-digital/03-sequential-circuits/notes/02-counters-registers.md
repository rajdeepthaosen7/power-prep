## The idea: a row of memories

One flip-flop keeps one bit. Put several in a row and you can keep a whole number. That is a **register**. Now join them so that at every clock pulse the number becomes the next one. That is a **counter**. A digital watch, the display of an energy meter, the program of a processor: all of them count.

## Counters

```definition
- **Modulus (MOD):** how many states the counter goes through before it starts again. With $n$ flip-flops there are at most $2^n$.
- A MOD-$N$ counter **divides the frequency** by $N$, because its last output makes one full wave for $N$ clocks.
```

A clock on the wall is a good picture. The second hand is MOD-60. The minute hand moves on once for each round of the second hand. So for one round of both, $60\times60$ seconds pass. **Counters one after the other: the moduli multiply.**

```remember
- Cascade: moduli **multiply**. MOD-2 and MOD-5 give MOD-10 (GATE 2022, the IC 7490). Three MOD-5: 125.
- Flip-flops for MOD-$N$: the smallest $n$ with $2^n \ge N$. MOD-10 needs 4, MOD-60 needs 6.
```

## Asynchronous (ripple) counter

Write the binary numbers one below the other: 000, 001, 010, 011, 100. Look at the columns. The last bit changes every time. The next one changes only when the last bit goes **from 1 to 0**. The third changes only when the second goes from 1 to 0. In general, **a bit turns over when its right neighbour falls.**

So take flip-flops that toggle ($J = K = 1$) and react to the **falling** edge. Give the clock to the first one only. Connect each output to the clock input of the next. Done. No gates are needed.

![A 3-bit ripple counter counting 0 to 7](fig:ad3-ripple)

If the flip-flops react to the **rising** edge, the same circuit counts **down** (each toggles when its neighbour rises). To count up with rising-edge types, take $\bar Q$ as the clock of the next.

**Its limitation.** From 0111 to 1000 all four bits change, one after the other, like falling dominoes. The last one is ready after $n$ delays. In between, false numbers appear for a moment. The next clock must wait until the last domino has fallen:

```formula
$$f_{max} = \frac{1}{n\,t_{pd}}$$
```

```example Worked example 1: how fast? (GATE 2022)
A 4-stage ripple counter has flip-flops with 20 ns delay. Find the largest clock frequency.
:::given $\given{n = 4},\ \given{t_{pd} = 20\ \text{ns}}$
:::find $f_{max}$
:::idea In the worst case the change runs through all four.
:::step Total delay.
$4\times20 = 80$ ns
:::step One over it.
$1/(80\times10^{-9})$
:::answer $\ans{12.5\ \text{MHz}}$
:::more **A row of dominoes:** the last falls only after all others.

**Wrong turns**
- 50 MHz: one delay: that is right for a **synchronous** counter (plus gates).
- 80 MHz.
- 1/160: two edges.

**Worst change:** 0111 → 1000, 1111 → 0000.

**Before all have settled** wrong numbers appear: 7 → 6 → 4 → 0 → 8: short false codes: a decoder behind it makes needles (glitches): therefore a strobe.

**Modulus and pulses:** 16 states; output frequency at 12.5 MHz: 781 kHz.

**Synchronous of the same parts:** 20 ns + AND gate 10 ns: 33 MHz, for any length with look-ahead.

**Only dividing, not reading?** Then a ripple chain may run faster: each stage only needs its own time: limit is the first flip-flop: a subtle point: divider chains are used at GHz.

**With set-up time given:** add only for synchronous.
:::remember **1/ns gives GHz: $1/80 = 0.0125$ GHz.**
```

### Counting to a number that is not a power of 2

We want 0 to 9 and then 0 again. The simple way: let it run, and when the number 10 (1010) appears, throw it back to 0 at once with the **clear** input. 1010 is the first number with both $Q_3$ and $Q_1$ at 1, so a NAND of these two drives the active-low clear. State 10 lives only for a few nanoseconds, so the counter is MOD-10.

```example Worked example 2: read the reset gate
A 4-bit up counter has $Q_3$ and $Q_2$ on a NAND gate, which drives an asynchronous active-low clear. Find the modulus.
:::given $\given{\text{NAND of } Q_3, Q_2},\ \given{\text{asynchronous clear}}$
:::find MOD
:::idea Which is the first number with both bits at 1?
:::step $Q_3 = 8$ and $Q_2 = 4$.
$1100 = 12$
:::step It is wiped out at once, so the counter shows 0 to 11.
12 states
:::answer $\ans{\text{MOD-12}}$
:::more **A trap door in the 13th step:** whoever steps on it is back at the bottom at once.

**Wrong turns**
- 13.
- 8 + 4 + 1.
- Synchronous clear assumed: 13.
- 1111 or 1110 as first with both bits: smallest is 1100 ✓.

**What is on the wires?** For some ns 1100: a needle at Q₂, after that 0000.

**For MOD-10:** Q₃ and Q₁ (1010) ✓. MOD-6: Q₂, Q₁; MOD-13: three bits: Q₃, Q₂, Q₀.

**Preset instead of clear** (load 0011 at 1111): counts 3 to 15: 13 or 12, again async or sync decides.

**Duty of Q₃** at MOD-12: 8 to 11: 4 of 12: 33%.

**Danger:** if one flip-flop clears faster, the gate opens too early and others are not cleared: a latch in the reset way cures it.

**Cascaded:** MOD-12 × MOD-60: a clock.
:::remember **Asynchronous clear at $N$: MOD-$N$. Synchronous clear at $N$ (it waits for the next clock): MOD-$(N + 1)$.**
```

## Synchronous counter

The cure for the dominoes: give the **same clock to all**. Then all change together. But now each flip-flop must know **beforehand** whether to toggle at the next edge. Look at the columns again, from the other side: a bit toggles at the next step when **all bits to its right are 1** (as 0111 to 1000, or 199 to 200 in decimal). So

$$T_0 = 1, \quad T_1 = Q_0, \quad T_2 = Q_1Q_0, \quad T_3 = Q_2Q_1Q_0$$

The price is some AND gates. The gain is speed: the delay is one flip-flop and the gates, whatever the length.

## Reading counter outputs

```example Worked example 3: the two highest bits (GATE 2021)
A 16-bit synchronous up counter. The two highest bits go to an OR gate with output $Y$. $Y$ is high for 24 ms in each period. Find the clock frequency.
:::given $\given{16\ \text{bits}},\ \given{Y = Q_{15} + Q_{14}},\ \given{24\ \text{ms high}}$
:::find $f_{CLK}$
:::idea The two highest bits show in which quarter of the count we are: 00, 01, 10, 11. OR is 0 only in the first quarter.
:::step $Y$ is high for three quarters of the count.
$\tfrac34\times65536 = 49152$ clocks
:::step These last 24 ms.
$f = 49152/0.024$
:::answer $\ans{f_{CLK} = 2.05\ \text{MHz}}$
:::more **A clock face with four quarters:** the lamp is dark only in the first.

**Wrong turns**
- Half of the period: OR read as one bit.
- ¼: AND.
- 65536/0.024 = 2.73 MHz.

**Period:** 32 ms = 65536/2.048 MHz ✓ 2.048 MHz: a well-known telephone clock: nice number: a sign that you are right.

**With AND:** high ¼ of the time: 8 ms. XOR: 2nd and 3rd quarter: ½: 16 ms. NOR: ¼.

**General:** the top k bits divide the round into 2ᵏ equal parts, in order: read any gate on them as a list of parts.

**Low bits** do the same quickly: Q₁, Q₀ OR: high ¾ of each group of four clocks.

**PWM** generators in micro-controllers: comparison of the counter with a number: duty = number/2ᵏ: the same thought, finer.
:::remember **Top bit: halves. Top two bits: quarters.**
```

```example Worked example 4: a mixed counter (GATE 2015)
FF0 toggles at each clock. Its output $Q_0$ is the clock (falling edge) of FF1 and FF2, with $J_1 = \bar Q_2$, $K_1 = 1$, $J_2 = Q_1$, $K_2 = 1$. After how many clocks does 000 come again?
:::given $\given{J_1 = \bar Q_2,\ K_1 = 1},\ \given{J_2 = Q_1,\ K_2 = 1}$
:::find the modulus
:::idea FF0 alone divides by 2. The pair FF2, FF1 has its own clock $Q_0$. Find its modulus and multiply.
:::step With $K = 1$ the next state is $J\bar Q$: $Q_1^+ = \bar Q_2\bar Q_1$, $Q_2^+ = Q_1\bar Q_2$. Start at $Q_2Q_1 = 00$.
$00 \to 01 \to 10 \to 00$
:::step Three states. Multiply with the 2 of FF0.
$2\times3$
:::answer $\ans{6\ \text{clocks}}$
:::more **A small wheel drives a bigger one:** two worlds with two clocks.

**Wrong turns**
- 8: three flip-flops.
- 3: only the pair.
- All with the same clock.

**Order of states** Q₂Q₁Q₀: 000, 001, 010, 011, 100, 101, 000 ✓ six: the pair changes when Q₀ falls (1 → 0).

**What is the pair?** J₁ = Q̄₂, J₂ = Q₁: the usual MOD-3 (topic 3).

**Unused:** pair 11: Q₁⁺ = 0, Q₂⁺ = 0: goes to 00 ✓ self-starting.

**This is the inside of the 7492:** ÷2 and ÷3 (÷6): 7490: ÷2 and ÷5: "bi-quinary": order of the two parts decides the code: ÷5 first, then ÷2: symmetrical output with 50% duty.

**If the clock of the pair were Q̄₀ or rising edge:** the same modulus, shifted states.

**MOD of a chain** = product: always.
:::remember **Cut the circuit where the clock changes, and multiply.**
```

```example Worked example 5: after 333 clocks (GATE 2015)
Two JK flip-flops on one clock: $J_1 = Q_0$, $K_1 = \bar Q_0$, $J_0 = \bar Q_1$, $K_0 = Q_1$. Start $Q_1Q_0 = 00$. Find the state after 333 clocks.
:::given $\given{J_1 = Q_0,\ K_1 = \bar Q_0,\ J_0 = \bar Q_1,\ K_0 = Q_1}$
:::find state after 333 clocks
:::idea Nobody counts to 333. Find the round, then the rest.
:::step $K$ is always the opposite of $J$. Then a JK is simply a D with $D = J$.
$Q_1^+ = Q_0$, $Q_0^+ = \bar Q_1$
:::step Run it.
$00 \to 01 \to 11 \to 10 \to 00$: round of 4
:::step $333 = 4\times83 + 1$. So only one step counts.
$01$
:::answer $\ans{Q_1Q_0 = 01}$
:::more **A big number is only a small one in disguise:** 333 days later is which weekday?

**Wrong turns**
- 333 mod 4 = 3 (333/4 = 83.25: rest 0.25 × 4 = 1 ✓).
- Order: first Q₁, then Q₀.
- Straight-binary order 00, 01, 10, 11.

**What is it?** A two-bit Johnson counter: 2n = 4 states: Gray order: only one bit changes: two square waves shifted by 90°: "quadrature".

**After 1000 clocks:** rest 0: 00.

**Check of the "JK = D" trick:** J = 1, K = 0: set; J = 0, K = 1: reset ✓.

**In other questions** the start state is not part of the loop: first some steps into the loop, then the rest: subtract them first: a trap.

**All JK questions:** first look for J = K (T) and J = K̄ (D): half of the work falls away.

**Quick calculator:** 333 − 332 = 1.
:::remember **J = x, K = x̄ is a D flip-flop. Large number: use the rest after division.**
```

## Shift registers

Put D flip-flops in a row, each output to the next $D$. At every clock each one takes what its left neighbour had. The whole word moves one place to the right, like people in a queue who all step forward together. (This works only because all use the **old** values.)

![Shift register: every clock moves the word by one place](fig:ad3-shift)

| Type | In | Out | Use |
|---|---|---|---|
| SISO | serial | serial | delay by $n$ clocks |
| SIPO | serial | parallel | receive over one wire |
| PISO | parallel | serial | send over one wire |
| PIPO | parallel | parallel | store |

A shift to the left is multiplication by 2, a shift to the right is division by 2, just as adding or dropping a zero does with 10 in decimal.

```definition
- **Ring counter:** the last output goes back to the first input. Start with a single 1, and it runs round. $n$ flip-flops: **MOD-$n$**.
- **Johnson (twisted ring) counter:** the **inverted** last output goes back. $n$ flip-flops: **MOD-$2n$**.
```

**Why $2n$?** With 3 flip-flops from 000: the inverted 0 pushes in ones: 100, 110, 111. Now the last is 1, so zeros are pushed in: 011, 001, 000. It needs $n$ clocks to fill and $n$ clocks to empty.

![Ring: one 1 runs round. Johnson: fill with ones, then with zeros](fig:ad3-ring)

```example Worked example 6: ring against Johnson (GATE 2017)
A 3-bit ring counter and a 3-bit Johnson counter start together at 100. After how many clocks are they equal again for the first time?
:::given $\given{\text{both start at } 100}$
:::find number of clocks
:::idea Write both lists side by side.
:::step Ring: round of 3.
$100, 010, 001, 100, 010, 001, 100$
:::step Johnson: round of 6.
$100, 110, 111, 011, 001, 000, 100$
:::step Compare place by place. They agree first after 6 steps.
6
:::answer $\ans{6}$
:::more **Two runners on rounds of 3 and 6 minutes,** starting together.

**Wrong turns**
- 18: product.
- 3: ring is back, Johnson not.
- 12.

**Why must one look at the list?** Because both lists contain equal states: 100 and 001: if they came at the same time earlier, that would be the answer: ring 001 at 2, 5; Johnson 001 at 4: no ✓.

**Numbers of states:** ring n, Johnson 2n, binary 2ⁿ: with 3 flip-flops: 3, 6, 8.

**Decoding:** ring: none (each output is a state); Johnson: one 2-input gate per state; binary: n-input gates.

**Unused states:** ring 5, Johnson 2 (101, 010 circle for ever): "lock-out": a start circuit is needed.

**Use:** ring: stepping motors, sequence control; Johnson: 6-pulse firing signals for a three-phase inverter: six states of 60°: exactly fits.
:::remember **3 and 6 meet at 6, unless they agree earlier by chance. So look at the list.**
```

```example Worked example 7: a divider with a NAND (GATE 2018)
Three D flip-flops in a row on one clock. $D_1 = \overline{Q_2Q_3}$. By how much is the frequency divided at $Q_3$?
:::given $\given{D_1 = \overline{Q_2Q_3}},\ D_2 = Q_1,\ D_3 = Q_2$
:::find the modulus
:::idea Start anywhere and walk until a state comes again.
:::step From $Q_1Q_2Q_3 = 100$.
$100 \to 110 \to 111 \to 011 \to 001 \to 100$
:::step Count the states.
5
:::answer $\ans{\text{divides by 5}}$
:::more **Follow the footprints until you reach your own.**

**Wrong turns**
- 6: Johnson (D₁ = Q̄₃).
- 7 or 8.
- 3.

**With start 000:** NAND = 1: 100: then into the loop: 000 is outside: "transient". 010 → 101 → 110 ✓: all find the loop: self-starting.

**Why 5?** NAND of the last two: the ones are shortened by one step: odd division: 2n − 1: general: with D₁ = NAND(Q_(n−1), Q_n): ÷(2n − 1): n = 2: ÷3 ✓; n = 3: ÷5; n = 4: ÷7.

**Output Q₃:** 0, 0, 1, 1, 1: duty 60%; f/5.

**With NOR** instead: also 5, but the zeros and ones exchanged: 40%.

**Where?** Prescalers of radio receivers ÷5/÷6 switchable: choose between Q̄₃ and NAND.

**Check:** no state twice before the end ✓.
:::remember **Few states: write them out. It is quicker and safer than thinking.**
```

## Sequence detectors (state machines)

A lock opens only for the right code. A circuit that watches a stream of bits and says "now!" when a pattern comes is a **sequence detector**. It must remember how much of the pattern has already come. **These "how much so far" are its states.** How to build one is the next lesson.

```example Worked example 8: the pattern 101 with overlap (GATE 2020)
The input is 1,1,0,1,0,0,1,1,0,1,0,1,1,0. The detector gives 1 whenever the last three bits are 101. Overlap is allowed. Find the output, beginning with the third bit.
:::given $\given{\text{pattern } 101},\ \given{\text{overlap allowed}}$
:::find the 12 outputs
:::idea Slide a window of three over the stream. The last 1 of one hit may be the first 1 of the next.
:::step The windows.
110, 101, 010, 100, 001, 011, 110, 101, 010, 101, 011, 110
:::step Write 1 for each 101.
0,1,0,0,0,0,0,1,0,1,0,0
:::answer $\ans{0,1,0,0,0,0,0,1,0,1,0,0}$: three hits, the last two share a bit
:::more **A guard with a window of three:** he never forgets the last two people.

**Wrong turns**
- After a hit starting from zero: 1, 0, 1, 0, 1 gives one hit instead of two.
- Output shifted by one: the first output belongs to bits 1 to 3.
- 14 outputs: with 14 bits only 12 windows.

**State machine:** states "nothing", "1", "10": Mealy: 3 states: output 1 in state "10" with input 1 → next state "1" (overlap!); without overlap → "nothing". Moore: 4 states.

**Flip-flops:** 2.

**With a shift register:** three D's and one AND gate: Q₃·Q̄₂·Q₁: simplest: finite memory.

**Number of hits here:** 3 with, 2 without overlap (bits 8 to 10 are used up, in the rest 0, 1, 1, 0 there is none).

**Which patterns can overlap?** Those whose beginning equals their end: 101, 111, 1001; not 100, 110.

**In networks:** frame markers 01111110.
:::remember **Overlap: do not start afresh after a hit.**
```

## The reason behind each result

```remember
- **Ripple counter:** a bit turns when its right neighbour falls.
- **$n\,t_{pd}$:** the change must run through all stages.
- **Synchronous: $T_k$ = AND of all lower bits:** a bit turns when all bits to its right are 1.
- **Cascade multiplies:** the second moves once for a full round of the first.
- **Johnson $2n$:** $n$ clocks to fill, $n$ to empty.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $n$ flip-flops: up to $2^n$ states. MOD-$N$ divides the frequency by $N$.
- Cascade: moduli multiply.
- Ripple: $f_{max} = 1/(n\,t_{pd})$. Synchronous is faster.
- Ring $n$, Johnson $2n$.
```

### What GATE asks

```remember
- The modulus of a circuit with given $J$, $K$, $D$: write the next-state equations and walk.
- State after many clocks: use the rest after division by the round.
- Outputs of counters with gates: quarters and halves of the count.
- Shift register with XOR feedback: write out the list.
```

**Typical GATE-style question:** A 4-bit Johnson counter has (A) 4 states (B) 8 states (C) 16 states (D) 15 states. Answer: (B)
