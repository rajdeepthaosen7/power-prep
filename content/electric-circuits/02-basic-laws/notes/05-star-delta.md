## Why we need star–delta

Lesson 2 reduced networks by finding series and parallel pairs. Some networks have **no** such pair anywhere. The usual example is a **bridge**: four resistors in a diamond A–C–B–D with a fifth resistor across the middle, from C to D.

Check it. Are the A–C and C–B resistors in series? No: a third branch (the middle one) leaves their joint C. Are A–C and A–D in parallel? No: their far ends, C and D, are different nodes. Every pair fails one test or the other. Series and parallel alone cannot reduce this network.

The way out: take a group of three resistors that form one shape, and replace it with three resistors of the other shape that behave the same from outside. After the swap, series and parallel pairs appear, and the network reduces. This lesson derives the swap in both directions, step by step.

## The two shapes

![Delta (left) and its equivalent star (right)](fig:c2-star-delta)

```definition
- **Delta (Δ, also called π):** three resistors forming a triangle between three nodes a, b, c.
- **Star (Y, also called T):** three resistors from a, b, c to one common centre point.

Naming used in this lesson. In the delta, $R_a$ is the side **opposite** node a (between b and c), $R_b$ is opposite b (between c and a), $R_c$ is opposite c (between a and b). In the star, $R_1$ is the arm at node a, $R_2$ at b, $R_3$ at c.
```

The outside circuit touches each shape only at its three terminals a, b, c. It cannot see inside. So if the two shapes give the same voltages and currents at a, b and c, the outside circuit cannot tell them apart, and we may swap one for the other.

**The test we use:** the two shapes are equivalent if the resistance measured between **every pair** of terminals (with the third terminal left open) is the same. There are three pairs, so this gives three equations, and each shape has exactly three resistors to fix, so the three equations decide all three values. (A full proof that matching these three pair resistances makes the two shapes identical under any outside connection uses superposition from Chapter 4. At GATE level, accept the count: three unknowns, three conditions.)

![Measuring between a and b with c open: the delta gives Rc in parallel with (Ra + Rb); the star gives R1 + R2, because R3 carries no current](fig:c2-pair-test)

## Delta to star, fully derived

Write $S$ for the sum of the three delta sides: $S = R_a + R_b + R_c$.

**Step 1: the three pair equations.** Measure between each pair with the third terminal open.

- **Pair a–b** (c open). In the star, the current goes in at a, through $R_1$, through $R_2$, out at b. $R_3$ goes to the open terminal c, so it carries nothing. Star: $R_1 + R_2$. In the delta, there are two roads from a to b: straight through $R_c$, or round through $R_b$ and $R_a$ in series. Delta: $R_c \parallel (R_a + R_b) = \dfrac{R_c(R_a + R_b)}{S}$.
- **Pair b–c** (a open). Star: $R_2 + R_3$. Delta: $R_a \parallel (R_b + R_c) = \dfrac{R_a(R_b + R_c)}{S}$.
- **Pair c–a** (b open). Star: $R_3 + R_1$. Delta: $R_b \parallel (R_c + R_a) = \dfrac{R_b(R_c + R_a)}{S}$.

Set star = delta for each pair and open the brackets on the right:

$$R_1 + R_2 = \frac{R_aR_c + R_bR_c}{S} \qquad (1)$$
$$R_2 + R_3 = \frac{R_aR_b + R_aR_c}{S} \qquad (2)$$
$$R_3 + R_1 = \frac{R_bR_c + R_aR_b}{S} \qquad (3)$$

**Step 2: add all three.** On the left, each star arm appears twice: $2(R_1 + R_2 + R_3)$. On the right, each product appears twice ($R_aR_b$ in (2) and (3), $R_bR_c$ in (1) and (3), $R_aR_c$ in (1) and (2)): $\dfrac{2(R_aR_b + R_bR_c + R_cR_a)}{S}$. Divide by 2:

$$R_1 + R_2 + R_3 = \frac{R_aR_b + R_bR_c + R_cR_a}{S} \qquad (4)$$

**Step 3: subtract to get each arm alone.**

- $R_1$: (4) minus (2). Left: $(R_1 + R_2 + R_3) - (R_2 + R_3) = R_1$. Right: $\dfrac{R_aR_b + R_bR_c + R_cR_a - R_aR_b - R_aR_c}{S} = \dfrac{R_bR_c}{S}$.
- $R_2$: (4) minus (3). Left: $R_2$. Right: $\dfrac{R_aR_b + R_bR_c + R_cR_a - R_bR_c - R_aR_b}{S} = \dfrac{R_cR_a}{S}$.
- $R_3$: (4) minus (1). Left: $R_3$. Right: $\dfrac{R_aR_b + R_bR_c + R_cR_a - R_aR_c - R_bR_c}{S} = \dfrac{R_aR_b}{S}$.

```formula
**Delta to star:**
$$R_1 = \frac{R_bR_c}{R_a + R_b + R_c},\quad R_2 = \frac{R_cR_a}{R_a + R_b + R_c},\quad R_3 = \frac{R_aR_b}{R_a + R_b + R_c}$$
**Rule:** star arm at a node = (product of the two delta sides **touching** that node) ÷ (sum of all three sides).
```

Check the rule against the picture: node a touches the sides $R_b$ (to c) and $R_c$ (to b), and indeed $R_1$ has $R_bR_c$ on top. The side opposite a, $R_a$, does not touch a, and it appears only in the sum.

```example Delta to star (GATE 2004 type)
A delta has $R_a = 20$ Ω (between b and c), $R_b = 10$ Ω (between c and a) and $R_c = 10$ Ω (between a and b).
:::given
$\given{R_a = 20}$, $\given{R_b = 10}$, $\given{R_c = 10}$ Ω.
:::find
The star arms $\find{R_1}$, $\find{R_2}$, $\find{R_3}$.
:::idea To feel the same from outside, each star arm is made of the two delta sides that touch its corner: multiply them, divide by the sum of all three.
:::step Sum of the sides (same bottom for all three arms): $20 + 10 + 10$
$S = 40\ \Omega$
:::step Arm at a: sides touching a are $R_b$ and $R_c$: $10\times10/40$
$R_1 = 100/40 = \ans{2.5\ \Omega}$
:::step Arm at b: sides touching b are $R_c$ and $R_a$: $10\times20/40$
$R_2 = 200/40 = \ans{5\ \Omega}$
:::step Arm at c: sides touching c are $R_a$ and $R_b$: $20\times10/40$
$R_3 = 200/40 = \ans{5\ \Omega}$
:::answer
2.5 Ω, 5 Ω, 5 Ω. Check pair a–b: star $2.5 + 5 = 7.5$; delta $10 \parallel (20 + 10) = 300/40 = 7.5$ ✓.
Without a calculator: node a touches the two 10 Ω sides, so its arm is the smallest; b and c each touch the 20 Ω side and are equal.
:::more **A ring road replaced by a roundabout:** seen from the three towns the travel times must stay the same.

**Wrong turns**
- Dividing by the wrong thing: by 20 or by 3.
- Multiplying the side **opposite** the corner: the arm at a would get 20.
- Star arms larger than the delta sides: impossible: each arm is smaller than both sides at its corner.

**Memory picture:** draw the star inside the delta: each arm lies between two sides: these two are multiplied.

**Quick check with all three pairs:** b-c: star 5 + 5 = 10; delta 20 ∥ 20 = 10 ✓.

**When does one use it?** If in a network no two resistors are in series or parallel: bridge not balanced, square with a diagonal. Then one conversion opens the lock.

**In ac** the same with impedances. For three equal ones: one third. A capacitor bank in delta gives three times the kVAr of the same bank in star: just this factor.
:::remember **Δ → Y: neighbours multiplied ÷ sum.**
```

## Star to delta, fully derived

Now the reverse: we know the star arms $R_1, R_2, R_3$ and want the delta sides. We reuse the three results just found.

**Step 1: divide the delta-to-star results in pairs.** The bottom $S$ cancels each time.

- $\dfrac{R_1}{R_2} = \dfrac{R_bR_c}{R_cR_a} = \dfrac{R_b}{R_a}$, so $R_b = R_a\dfrac{R_1}{R_2}$.
- $\dfrac{R_1}{R_3} = \dfrac{R_bR_c}{R_aR_b} = \dfrac{R_c}{R_a}$, so $R_c = R_a\dfrac{R_1}{R_3}$.

Now every delta side is written through $R_a$ alone.

**Step 2: put these into $R_1 = \dfrac{R_bR_c}{R_a + R_b + R_c}$.** Write $P$ for the sum of the star products two at a time: $P = R_1R_2 + R_2R_3 + R_3R_1$.

- Top: $R_bR_c = R_a\dfrac{R_1}{R_2}\times R_a\dfrac{R_1}{R_3} = \dfrac{R_a^2R_1^2}{R_2R_3}$.
- Bottom: $R_a + R_a\dfrac{R_1}{R_2} + R_a\dfrac{R_1}{R_3}$. Put over the common denominator $R_2R_3$: $R_a\,\dfrac{R_2R_3 + R_1R_3 + R_1R_2}{R_2R_3} = \dfrac{R_aP}{R_2R_3}$.
- Divide top by bottom. The $R_2R_3$ cancels, and one $R_a$ cancels: $R_1 = \dfrac{R_aR_1^2}{P}$.

**Step 3: solve for $R_a$.** Divide both sides by $R_1$: $1 = \dfrac{R_aR_1}{P}$, so $R_a = \dfrac{P}{R_1}$.

Then $R_b = R_a\dfrac{R_1}{R_2} = \dfrac{P}{R_1}\cdot\dfrac{R_1}{R_2} = \dfrac{P}{R_2}$, and in the same way $R_c = \dfrac{P}{R_3}$.

```formula
**Star to delta:** with $P = R_1R_2 + R_2R_3 + R_3R_1$,
$$R_a = \frac{P}{R_1},\quad R_b = \frac{P}{R_2},\quad R_c = \frac{P}{R_3}$$
**Rule:** delta side = (sum of the products of the star arms taken two at a time) ÷ (the star arm **opposite** that side).
```

Remember "opposite": the side $R_a$ (between b and c) is divided by $R_1$, the arm at a, which is the one arm that side does **not** touch.

**The same rule in conductances.** Write each resistance as a conductance $G = 1/R$. Take the side between a and b, $R_c = P/R_3$, so its conductance is $\dfrac{R_3}{P}$. Divide top and bottom by $R_1R_2R_3$: the bottom becomes $\dfrac{P}{R_1R_2R_3} = \dfrac{1}{R_3} + \dfrac{1}{R_1} + \dfrac{1}{R_2} = G_1 + G_2 + G_3$, and the top becomes $\dfrac{1}{R_1R_2} = G_1G_2$. So
$$G_{ab} = \frac{G_1G_2}{G_1 + G_2 + G_3}$$
In conductances, star to delta looks exactly like delta to star does in resistances. The two conversions are mirror images.

```example Star to delta
A star has arms $R_1 = 2$ Ω (to a), $R_2 = 2$ Ω (to b) and $R_3 = 4$ Ω (to c).
:::given
$\given{R_1 = 2}$, $\given{R_2 = 2}$, $\given{R_3 = 4}$ Ω.
:::find
The delta sides, especially $\find{R_{ab}}$.
:::idea Backwards: add the three products once. Each side is that sum divided by the arm **opposite** to it.
:::step Products two at a time: $2\times2$, $2\times4$, $4\times2$
$4$, $8$, $8$
:::step Add
$P = 20$
:::step Side a–b is opposite the arm at c ($R_3 = 4$): $20/4$
$R_{ab} = \ans{5\ \Omega}$
:::step Side b–c is opposite the arm at a ($R_1 = 2$): $20/2$
$R_{bc} = 10\ \Omega$
:::step Side c–a is opposite the arm at b ($R_2 = 2$): $20/2$
$R_{ca} = 10\ \Omega$
:::answer
$R_{ab} = 5$ Ω, $R_{bc} = R_{ca} = 10$ Ω.
Check by going back to a star: sum $5 + 10 + 10 = 25$; arm at a $= R_{ab}R_{ca}/25 = 50/25 = 2$ Ω ✓.
:::more **A picture for the way back:** the side has no contact with the arm opposite it: this one goes below.

**Wrong turns**
- Dividing by the sum (8): the other formula.
- Dividing by an arm that touches the side: gives 10 for a-b.
- A delta side smaller than an arm it touches: it must be larger than both.

**In conductances it looks like the other formula:** $G_{ab} = \dfrac{G_1G_2}{G_1 + G_2 + G_3} = \dfrac{0.5\times0.5}{1.25} = 0.2$ S: 5 Ω ✓. So one formula is enough: Δ → Y with R, Y → Δ with G: "neighbours multiplied over the sum".

**Note:** the star point disappears. This is really node elimination: the same step a computer does when it reduces a network (Kron reduction in power systems).

**A star with n arms** can be changed into a polygon with this G formula too; the way back is only possible for n = 3.
:::remember **Y → Δ: sum of products ÷ opposite arm.**
```

## Special cases to remember

- **All equal.** If every delta side is $R_\Delta$: each star arm is $\dfrac{R_\Delta\times R_\Delta}{3R_\Delta} = \dfrac{R_\Delta}{3}$. If every star arm is $R_Y$: $P = 3R_Y^2$, so each side is $\dfrac{3R_Y^2}{R_Y} = 3R_Y$.
- **Scaling.** Multiply every delta side by $k$. The top of each star formula is a product of two sides, so it becomes $k^2$ times; the bottom is a sum, so it becomes $k$ times. Each star arm becomes $k^2/k = k$ times. In general, **multiplying every resistance in a network by $k$ multiplies every equivalent resistance by $k$.**
- **A star arm is always smaller** than the two delta sides touching its node. (It can be larger than the side opposite.) Reason: $R_1 = \dfrac{R_bR_c}{R_a + R_b + R_c}$ has a bigger bottom than $\dfrac{R_bR_c}{R_b + R_c} = R_b \parallel R_c$, and $R_b \parallel R_c$ is already smaller than both $R_b$ and $R_c$.

```formula
- Equal: $R_Y = \dfrac{R_\Delta}{3}$, $\quad R_\Delta = 3R_Y$.
- Every delta side × $k$ ⇒ every star arm × $k$ (and the other way).
- Star arm < either delta side touching its node.
```

```example Equal resistors
Three 9 Ω resistors in delta are converted to star. Separately, a star of three 4 Ω arms is converted to delta.
:::given
Delta $\given{9, 9, 9}$ Ω; star $\given{4, 4, 4}$ Ω.
:::find
The star arm $\find{R_Y}$ and the delta side $\find{R_\Delta}$.
:::idea If all are equal nothing need be worked out: the star is a third of the delta.
:::step Equal delta to star: $9/3$
$R_Y = \ans{3\ \Omega}$
:::step Equal star to delta: $3\times4$
$R_\Delta = \ans{12\ \Omega}$
:::answer
3 Ω and 12 Ω. Check the first with the formula: $9\times9/27 = 81/27 = 3$ ✓.
:::more **Why three?** Between two corners: delta: $R \parallel 2R = \frac23R$. Star: $2R_Y$. So $R_Y = \frac13R$ ✓. Ten seconds to derive: never guess.

**Wrong turns**
- 27 and 1.33: turned round. Star is the **small** one.
- Factor √3: this belongs to voltages and currents, not to resistances.

**Typical use:** three 9 Ω in delta and three 3 Ω in star on the same three wires: change the delta: 3 Ω star: now two equal stars in parallel: 1.5 Ω per phase. In balanced three-phase questions this is the standard step.

**Power:** the same three resistors in delta take three times the power as in star at the same line voltage. That is why a motor is started in star: a third of the current from the line, a third of the torque.

**With 1 Ω all over the place** (many GATE networks): delta of 1 → star of ⅓.
:::remember **Star small, delta large: 1 : 3.**
```

```example Scaling a delta (GATE 2013 type)
Every element of a delta is multiplied by $k$ ($k > 0$). By what factor do the elements of its equivalent star change?
:::given
Each delta side $\to$ $\given{kR}$.
:::find
The factor for each star arm.
:::idea If every ohm grows k times, every result in ohms must grow k times too. The formula just confirms it.
:::step New top, e.g. for $R_1$: $(kR_b)(kR_c)$
$k^2R_bR_c$
:::step New bottom: $kR_a + kR_b + kR_c$
$k(R_a + R_b + R_c)$
:::step Divide: $k^2/k$
$\ans{k}$ times the old arm
:::answer
Every star arm is multiplied by $k$. Resistive networks scale linearly.
:::more **A map with another scale:** all distances ×k: the shortest way also ×k.

**Wrong turns**
- $k^2$: only the top looked at.
- $\sqrt k$ or 1/k: these are in the options.

**By units:** ohm × ohm ÷ ohm = ohm. Every formula for a resistance must have "one ohm more on top than below": so it scales with k. If your result scales with k², it is wrong. This test needs no calculation at all.

**For other quantities at a fixed voltage:** currents and powers ÷ k; voltages unchanged. At a fixed current: voltages and powers × k.

**With inductors and capacitors** in ac: all **impedances** × k: L → kL, C → C/k. This is impedance scaling in filter design.

**Test with numbers:** 3, 3, 3 → 1; 6, 6, 6 → 2 ✓ k = 2.
:::remember **Ohm in, ohm out: scales with k.**
```

## Using it: an unbalanced bridge, both ways

Before converting, always check whether a bridge is **balanced** (lesson 6). If it is, no conversion is needed. If not, either direction works. We do the same bridge both ways and get the same answer.

![Delta to star: (a) delta A–C–D marked; (b) replaced by a star with centre O; (c) series and parallel finish the job](fig:c2-bridge-reduce)

```example Unbalanced bridge, by delta to star
Between A and B: 10 Ω (A–C), 20 Ω (A–D), 10 Ω (C–D), 30 Ω (C–B), 20 Ω (D–B).
:::given
A–C $\given{10}$, A–D $\given{20}$, C–D $\given{10}$, C–B $\given{30}$, D–B $\given{20}$ (Ω).
:::find
$\find{R_{AB}}$.
:::idea First test the balance. It fails, so turn one triangle of the bridge into a star; then only series and parallel are left.
:::step Check balance: products of opposite arms, $10\times20$ and $30\times20$
$200 \ne 600$: not balanced
:::step Take the delta A–C–D (sides 10, 10, 20). Sum
$10 + 10 + 20 = 40$
:::step Arm at A (sides touching A: 10 and 20): $10\times20/40$
$5\ \Omega$
:::step Arm at C (sides touching C: 10 and 10): $10\times10/40$
$2.5\ \Omega$
:::step Arm at D (sides touching D: 20 and 10): $20\times10/40$
$5\ \Omega$
:::step Path O–C–B: $2.5 + 30$
$32.5\ \Omega$
:::step Path O–D–B: $5 + 20$
$25\ \Omega$
:::step The two paths in parallel: $32.5\times25/(32.5 + 25)$
$812.5/57.5 \approx 14.13\ \Omega$
:::step Add the arm at A: $5 + 14.13$
$R_{AB} \approx \ans{19.1\ \Omega}$
:::answer
$R_{AB} \approx 19.1$ Ω. Sense check: it lies between the "middle open" value $(10 + 30) \parallel (20 + 20) = 40 \parallel 40 = 20$ Ω and the "middle shorted" value $(10 \parallel 20) + (30 \parallel 20) = 6.67 + 12 = 18.67$ Ω, as a real middle resistor must ✓.
:::more **The middle resistor makes trouble:** it is in series with nobody and in parallel with nobody. So either star-delta, or node equations.

**Wrong turns**
- Leaving the 10 Ω out although the bridge is not balanced: 20 Ω: the difference is only 5%, and the wrong option is there.
- After the conversion, still using the old three resistors as well.
- O-C-B: 2.5 + 10.

**Check with 1 V by node voltages:** B = 0: put A = 1 V: C: $\dfrac{1 - C}{10} = \dfrac{C - D}{10} + \dfrac{C}{30}$; D: $\dfrac{1 - D}{20} + \dfrac{C - D}{10} = \dfrac{D}{20}$. From these: 7C − 3D = 3 and 4D − 2C = 1: C = 0.682, D = 0.591. Current: 0.0318 + 0.0205 = 0.0523 A: R = 19.1 ✓.

**The two limits** (middle open, middle shorted) are a very quick estimate: 18.67 to 20: if the options are far apart, you are finished without any conversion.
:::remember **Bridge not balanced: one delta → star.**
```

![Star to delta: (a) the star at C marked; (b) replaced by a delta A–D–B, which falls into parallel pairs](fig:c2-bridge-star-delta)

```example The same bridge, by star to delta
Same bridge. This time convert the **star** at node C (arms C–A 10 Ω, C–D 10 Ω, C–B 30 Ω) into a delta between A, D and B.
:::given
Star at C: to A $\given{10}$, to D $\given{10}$, to B $\given{30}$ (Ω).
:::find
$\find{R_{AB}}$ again.
:::idea The other door to the same room: turn a star at one corner into a delta. The answer must agree, which is a good check.
:::step Products two at a time: $10\times10$, $10\times30$, $30\times10$
$100$, $300$, $300$
:::step Add
$P = 700$
:::step Side A–B is opposite the arm to D (10): $700/10$
$70\ \Omega$
:::step Side D–B is opposite the arm to A (10): $700/10$
$70\ \Omega$
:::step Side A–D is opposite the arm to B (30): $700/30$
$23.33\ \Omega$
:::step New A–D lies in parallel with the old 20 Ω: $20\times23.33/43.33$
$10.77\ \Omega$
:::step New D–B lies in parallel with the old 20 Ω: $20\times70/90$
$15.56\ \Omega$
:::step Path A–D–B: $10.77 + 15.56$
$26.33\ \Omega$
:::step In parallel with the direct 70 Ω: $70\times26.33/96.33$
$R_{AB} \approx \ans{19.1\ \Omega}$
:::answer
The same 19.1 Ω, as it must be: both conversions describe the same network.
:::more **Which door is better?** Δ → Y: one sum, three fractions, then one parallel. Y → Δ: one sum, three fractions, then three parallels. So the first is shorter here.

**When is Y → Δ better?** If the star point has equal arms (just × 3), or if the new sides fall exactly beside existing resistors with friendly numbers.

**Wrong turns**
- Forgetting the direct A-B side of 70 Ω.
- Leaving the node C in the drawing: it is gone.
- Opposite arm mixed up: side A-B: the arm to **D** is not touched ✓.

**Rounding:** keep two decimals more on the way: 10.77 and 15.56; the result to one decimal agrees: 19.13 both times.

**In the exam:** the second way serves as a check only if time is left. Better check: the two limits 18.67 and 20.
:::remember **Take the way with the easier numbers.** Δ → Y is usually shorter.
```

## Without a calculator
<!-- gate: skip -->

- Equal resistors: divide or multiply by 3, nothing more.
- For delta to star, the bottom is the same for all three arms; compute it once.
- For star to delta, the top is the same for all three sides; compute it once.
- Before converting, check if the bridge is **balanced** (next lesson). Then no conversion is needed.

## How the exam asks it

```remember
- Equivalent = same resistance between every pair of terminals (third terminal open).
- Δ → Y: arm = (product of the two sides at that node) ÷ (sum of the three sides).
- Y → Δ: side = (sum of products two at a time) ÷ (the opposite arm).
- In conductances, Y → Δ: $G_{ab} = \dfrac{G_1G_2}{G_1 + G_2 + G_3}$.
- Equal: $R_Y = R_\Delta/3$. Scaling every resistor by $k$ scales the other form by $k$. A star arm is smaller than the two delta sides at its node.
```

```watchout
- Delta to star uses the two sides **touching** the node; star to delta divides by the arm **opposite** the side. Mixing these up is the usual mistake.
- Keep the naming straight: $R_a$ is the delta side opposite a, not the side at a.
- Do not convert a balanced bridge: open or short its middle instead.
```

**Typical GATE-style question:** Three 9 Ω resistors in delta are converted to star. Each star arm is (A) 27 Ω (B) 9 Ω (C) 3 Ω (D) 1 Ω. Answer: (C), $9/3$.
