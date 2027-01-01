## The bridge network

![Bridge: four arms P, Q, R, S with a middle branch between C and D](fig:c2-bridge)

Four resistors form a diamond A–C–B–D: $P$ (A–C), $Q$ (C–B), $R$ (A–D), $S$ (D–B). A fifth branch (a resistor, or a galvanometer, which is a sensitive current meter) joins C and D. The supply is connected across A and B.

The middle branch makes the network neither series nor parallel (lesson 5). In general we need star–delta to reduce it. But in one important case the middle branch carries **no current at all**, and the whole problem becomes easy. This lesson finds that case, and then a wider idea behind it: points that **must** be at the same potential.

## The balance condition

Look at the bridge as **two voltage dividers side by side**. The left path A–C–B ($P$ then $Q$) and the right path A–D–B ($R$ then $S$) both run from the same top potential (A) to the same bottom potential (B). Think of two ramps from the same roof down to the same floor. C is a point part-way down the first ramp, D a point part-way down the second. If C and D are at the same height, a ball placed on a plank between them would not roll. The bridge is **balanced** when C and D are at the same potential; then no current flows in the middle branch, whatever it is.

**Derivation 1: by the voltage divider.** Remove the middle branch for a moment. Take B as 0 V and A as $V$. Each path is a plain divider (lesson 3):
$$V_C = V\,\frac{Q}{P + Q}, \qquad V_D = V\,\frac{S}{R + S}$$
Set them equal and cancel $V$:
$$\frac{Q}{P + Q} = \frac{S}{R + S}$$
Cross-multiply: $Q(R + S) = S(P + Q)$, that is, $QR + QS = SP + SQ$. The $QS$ on the left cancels the $SQ$ on the right, leaving $QR = PS$.

**Derivation 2: by the currents.** Suppose the middle current is zero. Then the same current $I_1$ flows through $P$ and $Q$, and the same current $I_2$ through $R$ and $S$. C and D are at the same potential, so:
- the drop from A to C equals the drop from A to D: $I_1P = I_2R$;
- the drop from C to B equals the drop from D to B: $I_1Q = I_2S$.

Divide the first by the second. $I_1$ and $I_2$ cancel: $\dfrac{P}{Q} = \dfrac{R}{S}$. Same result.

```formula
**Balanced bridge:**
$$\frac{P}{Q} = \frac{R}{S} \qquad\Longleftrightarrow\qquad PS = QR$$
**Products of opposite arms are equal.** ($P$ and $S$ do not touch; $Q$ and $R$ do not touch.)
The middle branch then carries **zero current**, whatever its value.
```

Note what does **not** appear in the condition: the supply voltage and the middle element. Balance depends only on the four arms. The same ratio idea, with impedances in place of resistances, is used in AC bridges (Measurements).

```example Finding the fourth arm for balance
In a bridge, $P = 4$ Ω (A–C), $Q = 8$ Ω (C–B), $R = 6$ Ω (A–D). Find $S$ (D–B) for no current in the C–D branch.
:::given
$\given{P = 4}$, $\given{Q = 8}$, $\given{R = 6}$ Ω.
:::find
$\find{S}$.
:::idea Nothing flows in the middle when both mid-points are at the same height. That needs the same ratio on both sides.
:::step Balance: $PS = QR$
$4S = 8\times6$
:::step Multiply
$4S = 48$
:::step Divide by 4
$S = \ans{12\ \Omega}$
:::answer
12 Ω. Ratio check: $P/Q = 4/8 = 0.5$ and $R/S = 6/12 = 0.5$ ✓.
:::more **Two ladders side by side:** if the rungs stand at the same height, a plank between them is level and nothing rolls.

**Wrong turns**
- S = 3 Ω: from $\dfrac{PR}{Q}$: pair the **opposite** arms: P with S, Q with R.
- Thinking that the battery voltage or the galvanometer resistance matters: neither appears.

**With heights:** at 12 V: C is at $12\times\dfrac{8}{12} = 8$ V, D at $12\times\dfrac{12}{18} = 8$ V ✓.

**Change one thing:** S = 6 Ω: D at 6 V: C is higher: current from C to D. So the direction tells whether S is too small or too large: this is how the measuring person turns the knob.

**Exchange battery and galvanometer:** the balance stays: PS = QR is symmetric: a known exam sentence.

**With ac arms:** the same with impedances: then two conditions (size and angle): Maxwell, Hay, Schering.
:::remember **P/Q = R/S.**
```

```example Wheatstone bridge
A Wheatstone bridge is balanced when $P/Q = R/S$. With $P = 1$ kΩ, $Q = 100$ Ω and $S = 47$ Ω, find the unknown $R$.
:::given
$\given{P = 1000}$, $\given{Q = 100}$, $\given{S = 47}$ Ω.
:::find
$\find{R}$.
:::idea The ratio arms say "ten times". So the unknown is ten times the known one.
:::step $R = S\times\dfrac{P}{Q}$
$47\times\dfrac{1000}{100}$
:::step The ratio arm gives 10
$47\times10 = \ans{470\ \Omega}$
:::answer
470 Ω. This is how a Wheatstone bridge measures resistance: the ratio arms $P/Q$ multiply the known $S$.
:::more **A balance with unequal arms:** on the long side a small weight holds a big one: 10 : 1.

**Wrong turns**
- 4.7 Ω: ratio turned round.
- Reading "47 Ω, so R = 47".

**Why is this better than an ohmmeter?** At balance the instrument shows **zero**: it need not be exact, only sensitive. Battery voltage and ageing play no role. The accuracy is that of the three known resistors.

**Accuracy:** each with ±0.1%: R within ±0.3% (limiting errors add in products).

**Range:** about 1 Ω to 100 kΩ. Below 1 Ω the wires and contacts disturb: Kelvin's double bridge. Above 1 MΩ: leakage: megger or loss-of-charge method. This table is asked nearly every year in State exams.

**Highest sensitivity** when all four arms are of similar size.

**In use today:** strain gauges and Pt-100 sensors: a small change of R gives a small voltage in the middle.
:::remember **Unknown = known × ratio.**
```

## What to do with a balanced bridge

Because the middle branch carries no current, you may do either of two things, and both are legal:

- **Remove** it (open it). Reason: it carried zero current, so taking it away changes no KCL equation anywhere. Then $R_{AB} = (P + Q) \parallel (R + S)$.
- **Short** it (join C and D with a wire). Reason: C and D are already at the same potential, so a wire between them has no voltage to drive a current; every current and voltage stays as it was. Then $R_{AB} = (P \parallel R) + (Q \parallel S)$.

Both give the same answer, and the middle resistor's value does not matter. In an exam, a balanced bridge's middle resistor is a **distractor**.

![A balanced bridge (2 × 6 = 4 × 3): opening the middle and shorting it give the same 3.6 Ω](fig:c2-bridge-open-short)

```example All five resistors equal
All five resistors of a bridge are 10 Ω.
:::given
$\given{P = Q = R = S = 10}$ Ω, middle $\given{10\ \Omega}$.
:::find
$\find{R_{AB}}$.
:::idea Equal arms: surely balanced. The middle one sleeps, so take it out.
:::step Balance: $10\times10 = 10\times10$
balanced
:::step Remove the middle: each path $10 + 10$
$20\ \Omega$
:::step Two equal paths in parallel: $20 \parallel 20$
$\ans{10\ \Omega}$
:::answer
10 Ω. Check by shorting the middle: $(10 \parallel 10) + (10 \parallel 10) = 5 + 5 = 10$ Ω ✓.
:::more **Five twins:** the middle one has nothing to do.

**Wrong turns**
- 50 Ω or 2 Ω: all in series or parallel.
- 8 Ω or 12 Ω: middle one counted in somehow.

**The result is R itself:** remember: bridge of five equal: R. With the middle changed to 1 Ω or 1 MΩ: still R.

**Between other corners it is different:** between C and D (the ends of the middle one): 10 ∥ 20 ∥ 20 = 5 Ω. Between A and C: 10 ∥ (rest): the rest: from A by D (10) to the pair D-C 10 and D-B-C 20: 10 + 6.67 = 16.67: 10 ∥ 16.67 = 6.25 Ω. So always ask first: which two terminals?

**Total check by Foster:** the sum of "resistance across each resistor ÷ its R" over all five = nodes − 1 = 3: 4 × 0.625 + 0.5 = 3 ✓: a beautiful check.
:::remember **Balanced: cut or short the middle, same answer.**
```

```example Current in the middle of a balanced bridge (GATE 2009 type)
A bridge has 1 kΩ in all four arms and 2 kΩ in the middle branch, with 6 V across A–B.
:::given
Arms $\given{1}$ kΩ each, middle $\given{2}$ kΩ, $\given{6}$ V.
:::find
The current in the $\find{2\text{ k}\Omega}$.
:::idea Two equal halves on each side, so both mid-points sit at 3 V. Without a difference no current, whatever the resistor.
:::step Balance: $1\times1 = 1\times1$
balanced
:::step So C and D are at the same potential; voltage across the middle
$0$ V
:::step Current $= 0/2\text{ k}$
$\ans{0\text{ mA}}$
:::answer
0 mA. The 2 kΩ value and the 6 V supply are both distractors.
:::more **Two equal seesaws:** the plank between them stays level.

**Wrong turns**
- 6 V/2 kΩ = 3 mA.
- Star-delta with 2 kΩ: gives the same zero after five minutes of work.

**The other currents:** each path 2 kΩ: 3 mA; source 6 mA; the bridge seen from the source: 1 kΩ.

**Change one thing:** one arm becomes 2 kΩ (C-B): open voltage: C at 4 V, D at 3 V: 1 V; Thevenin resistance (1 ∥ 2) + (1 ∥ 1) = 1.167 kΩ; current $\dfrac{1}{1.167 + 2} = 0.316$ mA. This is the general way for a bridge out of balance: Thevenin at the middle branch.

**How to notice it in a drawing that does not look like a bridge?** Name the nodes; look for a branch whose ends are each joined to both source terminals. Then compare the two ratios.

GATE likes to draw the bridge as a square, a triangle or a cube corner.
:::remember **First test the balance; the rest may be a trap.**
```

```example A balanced bridge with unequal arms
Arms 2 Ω (A–C) and 4 Ω (C–B) on one path, 3 Ω (A–D) and 6 Ω (D–B) on the other, middle 5 Ω.
:::given
$\given{P = 2}$, $\given{Q = 4}$, $\given{R = 3}$, $\given{S = 6}$ Ω; middle $\given{5\ \Omega}$.
:::find
$\find{R_{AB}}$.
:::idea The arms are unequal, but the ratio 2 : 4 equals 3 : 6. That is enough for balance.
:::step Products of opposite arms: $2\times6$ and $4\times3$
$12 = 12$: balanced
:::step Open the middle: paths $2 + 4$ and $3 + 6$
$6\ \Omega$ and $9\ \Omega$
:::step $6 \parallel 9 = 54/15$
$\ans{3.6\ \Omega}$
:::step Check by shorting the middle: $2 \parallel 3 = 6/5$ and $4 \parallel 6 = 24/10$
$1.2 + 2.4 = 3.6\ \Omega$ ✓
:::answer
3.6 Ω either way; the 5 Ω does not enter.
:::more **Two staircases of different step height:** 2 : 4 and 3 : 6: after a third of the way both stand at the same level.

**Wrong turns**
- "Arms not equal, so not balanced": then five minutes of star-delta for nothing.
- Adjacent products: 2 × 3 and 4 × 6.

**Which check is quicker?** The ratio on each path: 2/4 = 3/6. Say: "upper to lower".

**Voltages with 18 V:** path currents 3 A and 2 A; C and D both at 12 V ✓.

**Why does opening and shorting give the same?** If two points have the same voltage, a wire between them carries nothing. With or without: no difference. This is true for **every** network, not only for bridges: it is the key for cubes and grids.

**Change one thing:** S = 5 instead of 6: open: 6 ∥ 8 = 3.43; shorted: 1.2 + 2.22 = 3.42: nearly the same: near balance the middle resistor hardly matters: an estimate is enough.
:::remember **The ratio counts, not equal values.**
```

## Voltage between the middle points of an unbalanced bridge

If the bridge is not balanced and the middle is **open** (just two terminals to measure between), each path is still a plain divider. Find each mid-point's potential by the divider and subtract.

```example Open-circuit voltage between the mid-points (ESE 2024 type)
10 V across a bridge. From the + end, the left path is 10 Ω then 20 Ω; the right path is 30 Ω then 40 Ω. A and B are the two mid-points, with nothing between them.
:::given
$\given{10}$ V; left $\given{10}$, $\given{20}$ Ω; right $\given{30}$, $\given{40}$ Ω.
:::find
$\find{V_{AB}}$.
:::idea Two dividers side by side on the same supply. Work out each mid-point alone, then subtract.
:::step Take the − end as 0 V. Left mid-point: the 20 Ω below it, $10\times\dfrac{20}{30}$
$V_A = 6.67$ V
:::step Right mid-point: the 40 Ω below it, $10\times\dfrac{40}{70}$
$V_B = 5.71$ V
:::step Subtract
$V_{AB} = 6.67 - 5.71 \approx \ans{0.95\text{ V}}$
:::answer
About 0.95 V. Without a calculator: $\tfrac23 - \tfrac47 = \tfrac{14 - 12}{21} = \tfrac{2}{21}$, and $10\times\tfrac{2}{21} \approx 0.95$.
:::more **Two lifts in two towers:** each stops at its own height; ask for the difference.

**Wrong turns**
- Upper resistors taken: 3.33 − 4.29 = −0.95: right size, wrong sign: from the + end one measures **downwards**.
- One divider with all four resistors.
- 20 and 40 compared directly.

**With something between A and B:** Thevenin: 0.95 V behind $(10 \parallel 20) + (30 \parallel 40) = 6.67 + 17.14 = 23.8$ Ω. A galvanometer of 76.2 Ω would carry 9.5 mA. This is the usual next question.

**When is $V_{AB} = 0$?** 10/20 = 30/x: x = 60 Ω.

**Without a calculator:** the fraction 2/21 is about 0.095: ten times: 0.95 ✓. In ESE and State exams such fractions are the normal case: practise: 1/7 = 0.143, 1/9 = 0.111, 1/11 = 0.091, 1/21 = 0.048.
:::remember **V_AB = V_A − V_B, both from the − end.**
```

If the middle branch has a resistor and the bridge is unbalanced, use star–delta (lesson 5), Thevenin (Chapter 4) or node analysis (Chapter 3).

## Symmetry: points at the same potential

Balance is a special case of a bigger idea.

```remember
**If two points must be at the same potential, any element between them carries no current, and the two points may be joined or separated as you like.**
```

Why each part is true:
- **No current:** equal potential means zero voltage across the element, and by Ohm's law zero voltage gives zero current.
- **May be separated:** removing an element that carries no current changes no KCL equation.
- **May be joined:** before the wire is added, every current and voltage obeys KCL and KVL. After adding a wire between two equal-potential points, the same set of currents, with zero in the new wire, still obeys every law. A resistive network has only one solution, so nothing changes.

**How to spot equal potentials.** Look for a **mirror line** in the drawing.

1. **Mirror line through both terminals** (A and B lie on the line, and the network looks the same when folded about it). Folding changes nothing, so points that land on each other are at the **same potential**. Join them.
2. **Mirror line half-way between the terminals** (folding swaps A and B, and the network looks the same). Swapping A and B is like swapping the supply's + and −, which turns every potential $v$ into $V - v$ (with B at 0 and A at $V$). A point lying **on** this middle line maps onto itself, so its potential satisfies $v = V - v$, that is, $v = V/2$. **All points on the middle line are at $V/2$**, and may be joined.

```example A crossed square (GATE 2015 type)
A 5 V source is on the left side of a square (top-left corner + at 5 V, bottom-left at 0 V). The top and bottom sides are 1 Ω each, the two diagonals are 1 Ω each (they cross without joining), and a 2 Ω resistor is on the right side.
:::given
Left corners $\given{5}$ V and $\given{0}$ V; sides and diagonals $\given{1\ \Omega}$; right side $\given{2\ \Omega}$.
:::find
The current $\find{i}$ in the 2 Ω.
:::idea Each right corner is pulled by the same resistor towards 5 V and towards 0 V: a tug of war without a winner. Both stand at 2.5 V.
:::step Top-right corner: joined to the 5 V corner (top side) and to the 0 V corner (a diagonal), each by 1 Ω
equal pull both ways
:::step Bottom-right corner: joined to the 0 V corner (bottom side) and to the 5 V corner (the other diagonal), each by 1 Ω
equal pull both ways
:::step With the 2 Ω removed, each right corner is the middle of two equal 1 Ω between 5 V and 0 V: $5\times\tfrac12$
$2.5$ V each
:::step Voltage across the 2 Ω: $2.5 - 2.5$
$0$ V
:::step $i = 0/2$
$\ans{0}$
:::answer
$i = 0$. Both right corners are at 2.5 V, so the 2 Ω has nothing to drive a current, and connecting it changes nothing.
:::more **A hidden bridge:** draw it anew: 5 V on top, 0 V below, in between two paths of 1 Ω + 1 Ω, and the 2 Ω as the plank. Balanced ✓.

**Wrong turns**
- Seeing a joint where the diagonals cross: no dot, no joint.
- Mesh equations with crossing wires: such a drawing has no clean windows; redraw first.
- 5/2 = 2.5 A.

**How to redraw:** write down the list "which node to which node, how much": TR-TL 1, TR-BL 1, BR-BL 1, BR-TL 1, TR-BR 2. From the list the bridge is obvious. The list is a sure tool for every confusing drawing.

**Current from the source:** 5/2 + 5/2 = 5 A; $R_{in} = 1$ Ω.

**Change one thing:** one diagonal 2 Ω (BR-TL): BR at 5 × 1/3 = 1.67 V, TR at 2.5 V: 0.83 V; $R_{th} = 0.5 + 0.667$; i = 0.83/3.17 = 0.26 A.
:::remember **Take out the asked branch and compare its two ends.**
```

![The crossed square: each right corner is tied by equal resistors to 5 V and 0 V, so both sit at 2.5 V and the 2 Ω carries nothing](fig:c2-crossed-square)

```example Square with both diagonals, between adjacent corners
Four equal resistors $R$ form the sides of a square ABCD, and two more $R$ form its diagonals (not joined where they cross). Find the resistance between the adjacent corners A and B. Then put $R = 4$ Ω.
:::given
Six equal resistors $\given{R}$; every corner joined to every other corner.
:::find
$\find{R_{AB}}$.
:::idea C and D are in the same position towards A and B: swap them and nothing changes. So they have equal voltage and the piece between them is useless.
:::step C and D are each joined to A by one $R$ and to B by one $R$. Swapping C and D leaves the network unchanged
$V_C = V_D$
:::step So the C–D resistor carries nothing: remove it. What is left: A–B direct, A–C–B, A–D–B
$R$, $2R$, $2R$
:::step Two equal $2R$ paths in parallel
$R$
:::step In parallel with the direct $R$
$R \parallel R = \ans{R/2}$
:::step With $R = 4$ Ω
$\ans{2\ \Omega}$
:::answer
$R_{AB} = R/2$, which is 2 Ω for 4 Ω resistors. C and D both sit at $V/2$, half-way between A and B.
:::more **Four friends who all know each other:** for A and B the two others are quite equal: nothing passes between them.

**Wrong turns**
- Treating it as a square with a centre joint: then the diagonals would be four halves.
- $R_{AC}$ (diagonal corners) different? Every corner is joined to every other: all six pairs look the same: R/2 for any pair ✓.

**General rule:** complete graph with n nodes: $R_{AB} = \dfrac{2R}{n}$: n = 4: R/2 ✓; n = 3 (triangle): 2R/3 ✓. Good to know for the exam.

**Without the diagonals** (plain square): adjacent: R ∥ 3R = 0.75R; opposite: R.

**With one diagonal only** (A-C): between A and C: R ∥ 2R ∥ 2R = R/2; between B and D: the balanced bridge: R.

**Method for symmetry:** ask "can I swap these points without changing the drawing, while A and B stay where they are?" If yes: same voltage.
:::remember **Symmetry: equal points, no current between them.**
```

![Square with both diagonals: C and D look the same from A and B, so both sit at V/2 and the C–D resistor carries nothing](fig:c2-k4)

### The cube of twelve resistors
<!-- gate: skip -->

Twelve equal resistors $R$ form the edges of a cube. Find the resistance between two **opposite** corners A and B (the ends of the long diagonal through the cube).

**By currents and symmetry.** Push a current $I$ in at A and take it out at B.

1. Three edges leave A. The cube looks the same from each of them (turn the cube about the A–B diagonal by a third of a turn and the three edges swap places). So each carries $I/3$.
2. Each of these three edges ends at a corner (blue in the picture) from which **two** more edges go on towards B. By the same symmetry they share equally: each carries $I/6$. That makes 6 middle edges with $I/6$ each.
3. The three corners next to B (orange) each collect two of these: $2\times I/6 = I/3$, and pass it to B along the last three edges.

Now walk from A to B along any path: one first edge, one middle edge, one last edge. KVL:
$$V_{AB} = R\cdot\frac{I}{3} + R\cdot\frac{I}{6} + R\cdot\frac{I}{3} = \frac{5}{6}IR \quad\Rightarrow\quad R_{AB} = \frac{V_{AB}}{I} = \frac56R$$

**By joining equal potentials.** The same symmetry says the three blue corners are at one potential, and the three orange corners at another. Join each group into a single node. Then A to blue is 3 edges in parallel ($R/3$), blue to orange is 6 edges in parallel ($R/6$), and orange to B is 3 edges in parallel ($R/3$). In series: $R/3 + R/6 + R/3 = 5R/6$. The same answer.

![Cube between opposite corners: the blue corners share one potential and the orange corners another, so the cube folds into R/3 + R/6 + R/3](fig:c2-cube)

```example Cube of 6 Ω resistors
Twelve 6 Ω resistors form the edges of a cube. Find the resistance between diagonally opposite corners.
:::given
Twelve edges of $\given{R = 6\ \Omega}$.
:::find
$\find{R_{AB}}$ across the cube's long diagonal.
:::idea The current splits into 3 equal streams, then 6, then 3 again. Points with the same share are at the same level, so join them.
:::step A to the three blue corners: 3 edges in parallel, $6/3$
$2\ \Omega$
:::step Blue to orange: 6 edges in parallel, $6/6$
$1\ \Omega$
:::step Orange to B: 3 edges in parallel, $6/3$
$2\ \Omega$
:::step In series: $2 + 1 + 2$
$\ans{5\ \Omega}$
:::answer
5 Ω, which is $\tfrac56\times6$ ✓.
:::more **Rain on a roof:** the water goes down three ways, then six, then three.

**By a voltage walk:** current I enters: I/3 in the first edge, I/6 in the second, I/3 in the third: $V = IR\left(\frac13 + \frac16 + \frac13\right) = \frac56IR$ ✓: the shortest proof: one path is enough.

**Wrong turns**
- Three edges in series: 18 Ω: one path only.
- 12 resistors in parallel: 0.5 Ω.

**The three questions about the cube**

| between | R |
|---|---|
| ends of one edge | 7/12 R = 0.583 R |
| across one face | 3/4 R |
| across the body | 5/6 R |

The farther, the larger ✓. For 6 Ω: 3.5, 4.5 and 5 Ω.

**Check with Foster:** 12 edges × 7/12 = 7 = nodes − 1 ✓.

**With capacitors:** the body diagonal gives $\frac65C$: turned round.
:::remember **Cube, far corners: R(⅓ + ⅙ + ⅓) = ⅚R.**
```

**For interest: other pairs of corners.** Two more cube results are sometimes asked; both come from symmetry.
- **Along one edge** (adjacent corners): $\tfrac{7}{12}R$. Reason: push $I$ in at A and take $I/8$ out of each of the 8 corners. The $7I/8$ that leaves A splits equally over its 3 edges, so edge A–B carries $7I/24$. Next push $I/8$ into each corner and take $I$ out at B: edge A–B again carries $7I/24$ in the same direction. Add the two cases (all the $I/8$ parts cancel): $I$ in at A, $I$ out at B, and edge A–B carries $7I/12$. So $V_{AB} = R\cdot 7I/12$ and $R_{AB} = 7R/12$.
- **Across a face diagonal**: $\tfrac34R$. Reason: four corners lie on the middle plane half-way between A and B, so all four are at $V/2$, and the two edges joining them carry nothing. Remove those two edges; what is left is two paths of $2R$ (through the face) and one path of $3R$ (round the back face), all in parallel: $2R \parallel 2R \parallel 3R = R \parallel 3R = \tfrac34R$.

## Without a calculator
<!-- gate: skip -->

- Always test $PS = QR$ first. If it holds, the middle branch disappears.
- Look for mirror symmetry before writing any equation.
- In a balanced bridge the middle element's value is a **distractor**.
- Unbalanced bridge with the middle open: two dividers, then subtract.

## How the exam asks it

```remember
- Bridge P (A–C), Q (C–B), R (A–D), S (D–B): balanced when $PS = QR$ (products of opposite arms); balance does not depend on the supply or the middle element.
- Balanced: middle current zero; open it, $R_{AB} = (P + Q) \parallel (R + S)$, or short it, $R_{AB} = (P \parallel R) + (Q \parallel S)$; both agree.
- Unbalanced, middle open: $V_{CD}$ = difference of two divider voltages.
- Equal-potential points may be joined or separated; an element between them carries nothing.
- Mirror through both terminals: mirror-image points are at equal potential. Mirror half-way between them: points on the middle line are at $V/2$.
- Cube of equal $R$: opposite corners $\tfrac56R$, one edge $\tfrac7{12}R$, face diagonal $\tfrac34R$. Square with both diagonals, adjacent corners: $\tfrac12R$.
```

```watchout
- Do not compute with the middle resistor of a balanced bridge: it carries nothing.
- Check balance with **opposite** arms ($P$ with $S$), not neighbouring arms.
- Symmetry needs the **whole** network (values and connections) to look the same after folding, not just the shape of the drawing.
```

**Typical GATE-style question:** A Wheatstone bridge has arms $P = 2$ Ω (A–C), $Q = 4$ Ω (C–B), $R = 3$ Ω (A–D) and $S = 6$ Ω (D–B), with 10 Ω in the middle branch C–D. The current in the 10 Ω branch is (A) 0 (B) 0.1 A (C) 1 A (D) cannot say. Answer: (A), $2 \times 6 = 4 \times 3$, so the bridge is balanced.
