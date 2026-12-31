## The whole chapter on one page

### The chain of ideas

1. An output that feeds itself **remembers**: two inverters in a loop.
2. Give it two buttons: the **SR latch**. Fault: 11.
3. Let it look only at the **edge** of a clock: the flip-flop.
4. **D** copies, **JK** also toggles, **T** only toggles.
5. Toggle = divide by 2. A row of them is a **counter**.
6. A row of D's is a **shift register**. Bend it round: ring and Johnson.
7. Flip-flops for the state and gates for the next state: any **state machine**.
8. An RC and two marks make the **clock** itself.

![The chapter as one map](fig:ad3-map)

### Formulas

```formula
- $Q^+$: SR $S + \bar RQ$; D $D$; JK $J\bar Q + \bar KQ$; T $T\oplus Q$.
- $D = T\oplus Q$; $T = J\bar Q + KQ$.
- Ripple counter $f_{max} = 1/(n\,t_{pd})$; synchronous $T_{min} = t_{pd} + t_{gate} + t_{setup}$.
- MOD-$N$: $2^n \ge N$, $f/N$; cascade multiplies.
- Synchronous up: $T_k = Q_{k-1}\cdots Q_1Q_0$.
- Ring $n$, Johnson $2n$.
- $t = RC\ln\dfrac{V_f - V_{start}}{V_f - V_{end}}$. 555: $0.693(R_A + R_B)C$, $0.693R_BC$, mono $1.1RC$.
```

### Facts that are asked again and again

```remember
- Excitation of JK: 0×, 1×, ×1, ×0.
- $J = x$, $K = \bar x$ is a D flip-flop.
- Race-around: level-triggered JK with 11. Cure: edge or master-slave.
- Rising-edge ripple counter with $Q$ as clock counts down.
- Mealy: $n$ states for an $n$-bit pattern. Moore: $n + 1$.
```

### Traps

```watchout
- With a common clock use the **old** values of all outputs.
- Asynchronous clear at $N$: MOD-$N$. Synchronous clear at $N$: MOD-$(N + 1)$.
- NAND latch: 0 pushes, 00 is forbidden.
- Large number of clocks: only the rest after division counts.
- Overlap: after a hit do not begin from zero.
```
