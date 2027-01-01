## Chapter 2 at a glance

The whole chapter grew out of two laws. KCL (charge is conserved) and KVL (energy is conserved) gave the series and parallel rules; those gave the dividers; the dividers gave the bridge balance; matching what the outside circuit sees gave source transformation and star–delta; and "the rest looks the same" gave the infinite ladder. The picture below is the order in which to use the tools on any "reduce this network" question.

![Which tool when: a step-by-step plan for reducing a resistive network](fig:c2-summary-flow)

### Kirchhoff's laws

```remember
- **KCL:** at a node (or across any closed boundary), current in = current out. From conservation of charge. Use the arrows as drawn and keep the signs of the values.
- **KVL:** around any loop, rises = drops. From conservation of energy. Voltage between two points = sum of rises along **any** path from one to the other.
- One wire with no element in it = **one node**, however it is drawn.
- Counts: $n - 1$ independent KCL equations, $b - n + 1$ independent KVL equations.
- Current through a voltage source: by KCL. Voltage across a current source: by KVL.
- Power delivered = power absorbed: use it as a check.
```

### Series and parallel

![Series: same current, voltages add. Parallel: same voltage, currents add](fig:c2-series-parallel)

```formula
| | Series | Parallel |
|---|---|---|
| Same quantity | current | voltage |
| Resistors | $R_1 + R_2$ | $\dfrac{R_1R_2}{R_1 + R_2}$ |
| Result is | > largest | < smallest |
| Power share | in proportion to $R$ | in proportion to $1/R$ |
| Capacitors | $\dfrac{C_1C_2}{C_1 + C_2}$ | $C_1 + C_2$ |
```

```remember
- $n$ equal: $nR$ in series, $R/n$ in parallel. $R \parallel 2R = \tfrac23R$, $R \parallel 3R = \tfrac34R$.
- Delete shorted elements (both ends on one node) and dangling elements (one end free).
- Inductors combine like resistors.
- Voltage sources in series add; current sources in parallel add. A resistor across an ideal voltage source (or in series with an ideal current source) changes nothing outside.
```

### Dividers

```formula
- Voltage divider: $V_1 = V\dfrac{R_1}{R_1 + R_2}$ (bigger $R$, bigger share).
- Current divider: $I_1 = I\dfrac{R_2}{R_1 + R_2}$ (cross-over; smaller $R$, bigger share). For many branches use $I_k = I\,G_k/\sum G$.
- Capacitors in series: $V_1 = V\dfrac{C_2}{C_1 + C_2}$ (smaller $C$, bigger voltage).
```

```remember
- A load across a divider lowers its output: replace the lower resistor by its parallel combination with the load.
- Equal scaling of every resistor changes no divider share.
```

### Source transformation and Millman

```formula
- $E$ in series with $R$ ⇔ $E/R$ in parallel with $R$ (arrow towards the old + terminal).
- Millman: $V = \dfrac{\sum E_kG_k + \sum I_k}{\sum G_k}$ for branches across the same two nodes.
```

### Star–delta

![Delta (left) and its equivalent star (right)](fig:c2-star-delta)

```formula
- Δ → Y: arm = (product of the two sides at that node) ÷ (sum of the three sides): $R_1 = \dfrac{R_bR_c}{R_a + R_b + R_c}$.
- Y → Δ: side = (sum of products two at a time) ÷ (opposite arm): $R_a = \dfrac{R_1R_2 + R_2R_3 + R_3R_1}{R_1}$.
- Equal: $R_Y = R_\Delta/3$. Scaling by $k$ scales the other form by $k$.
```

### Bridges, symmetry, ladders

```formula
- Balance: $PS = QR$ (products of opposite arms). Then the middle branch carries zero current; open it or short it.
- Infinite ladder: $R = R_s + R_p \parallel R$ ⇒ $R^2 - R_sR - R_sR_p = 0$ ⇒ $R = \dfrac{R_s + \sqrt{R_s^2 + 4R_sR_p}}{2}$.
```

```remember
- Points that symmetry forces to the same potential may be joined; any element between them carries nothing. Points on the middle line between the terminals sit at $V/2$.
- Cube of equal $R$: opposite corners $\tfrac56R$, one edge $\tfrac7{12}R$, face diagonal $\tfrac34R$.
- Finite ladder: combine from the far end; for voltages assume 1 V (or 1 A) at the end and scale.
- Equal-section infinite ladder: $\tfrac{1 + \sqrt5}{2}R \approx 1.618R$.
```

## Common traps

```watchout
- Treating a long drawn wire as several nodes.
- Missing a crossover hump (no connection) or a dot (connection).
- Using the voltage-divider formula for a current divider (forgetting the cross-over).
- Keeping a resistor in parallel with an ideal voltage source when finding what the outside circuit sees (it changes the source current only).
- In a balanced bridge, computing with the middle resistor: it is a distractor.
- Checking balance with neighbouring arms instead of opposite arms.
- Sign of a current given as negative: it flows against its arrow.
- Star–delta: "touching" sides for Δ → Y, "opposite" arm for Y → Δ.
```

## Working without a calculator
<!-- gate: skip -->

- **Bounds first:** series > largest, parallel < smallest. Two options usually fall at once.
- **Ratios:** 80 : 20 = 4 : 1, so 4/5 of the voltage. Power ratios need no current at all.
- **Test options** for unknown resistors and infinite ladders: put the option back in and check one line.
- **Use conductances** for three or more parallel branches; pick a common denominator (for 4, 2 and 8 Ω use eighths: 2 + 4 + 1 = 7 eighths).
- **Check balance and symmetry** before any algebra.

## How the exam asks it

Almost every question in this chapter is one of five kinds: a KCL/KVL "find one value" question (often with a closed boundary), an equivalent-resistance network (name the nodes first), a divider or power-ratio question, a bridge or symmetry question (test balance first), or a ladder (far end, or self-similarity).

**Typical GATE-style question:** Twelve 6 Ω resistors form the edges of a cube. The resistance between two diagonally opposite corners is (A) 6 Ω (B) 5 Ω (C) 3 Ω (D) 7.5 Ω. Answer: (B), $\tfrac56\times6$.
