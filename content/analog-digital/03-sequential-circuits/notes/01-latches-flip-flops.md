A gate forgets everything the moment its inputs change. A flip-flop remembers: it holds one bit until the clock tells it to look again. Every counter, register and memory is built from these one-bit memories, and almost every exam question here is just reading a truth table carefully, one clock edge at a time.

## Combinational versus sequential

```definition
- **Combinational circuit:** output depends only on the **present** inputs (adders, MUX).
- **Sequential circuit:** output depends on present inputs **and past history** (stored state). It needs **memory** elements: latches and flip-flops.
```

## The basic memory: two inverters

Two inverters in a loop (output of each feeding the other) have **two stable states**: (Q = 1, Q̄ = 0) or (Q = 0, Q̄ = 1). This is a **bistable multivibrator** — it stores one bit. Adding inputs to set or reset it gives a latch.

## SR latch (with NOR gates)

| S | R | $Q^+$ | |
|---|---|---|---|
| 0 | 0 | $Q$ | hold |
| 0 | 1 | 0 | reset |
| 1 | 0 | 1 | set |
| 1 | 1 | — | **forbidden** (both outputs 0; final state unpredictable) |

With NAND gates the inputs are active-low ($\bar S$, $\bar R$): 00 is forbidden.

## Latch versus flip-flop

```definition
- **Latch:** level-sensitive — output follows the inputs whenever the enable (clock) is **high**.
- **Flip-flop:** **edge-triggered** — output changes only at the rising (or falling) **edge** of the clock.
```

## The four flip-flops

```formula
| Flip-flop | Characteristic equation | Behaviour |
|---|---|---|
| **SR** | $Q^+ = S + \bar RQ$ ($SR = 0$) | set / reset / hold |
| **D** | $Q^+ = D$ | copies D at the edge (delay) |
| **JK** | $Q^+ = J\bar Q + \bar KQ$ | like SR, but J = K = 1 **toggles** |
| **T** | $Q^+ = T\oplus Q$ | T = 1 toggles, T = 0 holds |
```

```remember
**Excitation tables** (inputs needed for a transition $Q \to Q^+$):
| $Q \to Q^+$ | D | T | J K |
|---|---|---|---|
| 0 → 0 | 0 | 0 | 0 × |
| 0 → 1 | 1 | 1 | 1 × |
| 1 → 0 | 0 | 1 | × 1 |
| 1 → 1 | 1 | 0 | × 0 |
```

## Converting flip-flops

```example D flip-flop as a T flip-flop
:::given
A D flip-flop with $D = X\oplus Q$.
:::find
What it acts as.
:::idea Feeding back Q lets the D flip-flop decide between "stay" and "turn over".
:::step X = 0: $D = Q$
$Q^+ = Q$ (hold)
:::step X = 1: $D = \bar Q$
$Q^+ = \bar Q$ (toggle)
:::answer
**A T flip-flop** with input X.
:::remember **D = T ⊕ Q makes a T.**
```

```example Frequency divider
:::given
Rising-edge D flip-flop with $\bar Q$ fed back to D; clock 10 kHz.
:::find
Frequency at Q.
:::idea At each rising edge it turns over; for a full cycle it must turn twice.
:::step Each rising edge: $Q^+ = \bar Q$
toggles once per clock cycle
:::step Two clock cycles make one Q cycle
$10/2$
:::answer
**5 kHz** (divide by 2).
:::remember **Toggle = divide by 2.**
```

```example Clocking a D flip-flop with feedback logic
:::given
$D = X\oplus Y\oplus Q$ with $X = 1$, $Y = 0$; present $Q = 1$.
:::find
$D$ and $Q$ after one clock.
:::idea First D from the old Q, then the clock, then D again from the new Q.
:::step Before the clock: $D = 1\oplus0\oplus1$
$0$
:::step At the edge Q takes D
$Q = 0$
:::step New $D = 1\oplus0\oplus0$
$1$
:::answer
**After the clock: D (= S) = 1, Q = 0.**
:::remember **Old value in, clock, new value out.**
```

## Race-around condition

```watchout
In a **level-triggered JK** flip-flop with J = K = 1, the output toggles; if the clock stays high longer than the propagation delay, the new output goes back to the input and toggles it **again and again** while the clock is high. The final state is unpredictable — the **race-around** condition.
Cures: make the clock pulse width shorter than the propagation delay, use **edge triggering**, or use a **master–slave** JK flip-flop.
```

## Timing terms

- **Setup time:** D must be stable for this time **before** the clock edge.
- **Hold time:** D must stay stable for this time **after** the edge.
- **Propagation delay:** clock edge to output change.

## How the exam asks it

```remember
- SR: S = R = 1 is not allowed. JK: J = K = 1 toggles. D: Q follows D. T: T = 1 toggles.
- Latch is level-triggered; flip-flop is edge-triggered.
- Race-around happens in a level-triggered JK with J = K = 1 when the clock pulse is longer than the propagation delay; a master-slave or edge-triggered JK cures it.
- To make a T flip-flop from a JK, tie J = K = T; a D from a JK: J = D, K = D'.
```

**Typical GATE-style question:** A JK flip-flop with J = K = 1 is clocked. Its output (A) stays the same (B) resets to 0 (C) sets to 1 (D) toggles. Answer: (D)
