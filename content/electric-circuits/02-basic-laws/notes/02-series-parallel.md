## Two ways to join elements

Lesson 1 gave two laws. This lesson uses them on the two simplest ways of joining elements: **one after the other** (series) and **side by side** (parallel). Think of water pipes. Pipes joined end to end make one long pipe, and the water has to push through all of them. Pipes joined side by side give the water several roads, and it flows more easily. Every result below is KVL or KCL applied to these two pictures; nothing has to be learnt by heart without its reason.

A reminder of the symbols: $V$ is a voltage (volts, V), $I$ a current (amperes, A), $R$ a resistance (ohms, Ω), and Ohm's law is $V = IR$.

![Series: one current, the voltages add. Parallel: one voltage, the currents add](fig:c2-series-parallel)

## Series connection

```definition
Two or more elements are in **series** when they are joined end to end and **no other branch leaves the joints between them**. Then the same current flows through all of them.
```

**Why the same current?** Look at a joint between two series elements. Only two branches meet there. KCL says (current in) = (current out), so the current that leaves the first element is exactly the current that enters the second. Like water in one pipe with no taps on the way: what goes in at one end comes out at the other.

Be careful with the words "no other branch leaves the joint". If a third wire leaves the joint, some current can escape through it, and the two elements are **not** in series any more, however close they look in the drawing.

**Deriving the series rule.** Let the same current $I$ flow through $R_1, R_2, \dots, R_n$. Each drop is $IR_k$ (Ohm's law). KVL round the loop with the source $V$:
$$V = IR_1 + IR_2 + \dots + IR_n = I\,(R_1 + R_2 + \dots + R_n)$$
One resistor $R_{eq}$ that takes the same current from the same $V$ must satisfy $V = IR_{eq}$. Compare the two:

```formula
**Series:**
$$R_{eq} = R_1 + R_2 + \dots + R_n$$
Same current in all; the voltages add: $V = V_1 + V_2 + \dots$
```

Four facts follow directly, each with its reason:

- $R_{eq}$ is **larger than the largest** resistor, because we add positive numbers to it.
- $n$ equal resistors $R$ in series give $nR$.
- With $n$ equal resistors across $V$, the current is $I = V/(nR)$, so each drop is $IR = V/(nR)\times R = V/n$. **The $R$ cancels**: each gets $V/n$ whatever the value of $R$. Halving or doubling every resistor does not change the voltage shares; only the current changes.
- Power in series: $P = I^2R$ and $I$ is the same for all, so **$P$ is in proportion to $R$**: the **larger** resistor takes more power.

```example Three resistors in series
2 Ω, 3 Ω and 5 Ω are in series across 20 V.
:::given
$\given{R_1 = 2}$, $\given{R_2 = 3}$, $\given{R_3 = 5}$ Ω; $\given{V = 20}$ V.
:::find
$\find{R_{eq}}$, $\find{I}$, each voltage and each power.
:::idea One behind the other, everything goes through all three: one current. So add the ohms, find that current, then share.
:::step $R_{eq} = 2 + 3 + 5$
$10\ \Omega$
:::step $I = V/R_{eq} = 20/10$
$2$ A
:::step Voltages $IR$: $2\times2$, $2\times3$, $2\times5$
$4$ V, $6$ V, $10$ V
:::step Check KVL: $4 + 6 + 10$
$20$ V ✓
:::step Powers $I^2R = 4R$: $4\times2$, $4\times3$, $4\times5$
$8$ W, $12$ W, $20$ W
:::answer
$R_{eq} = 10$ Ω, $I = 2$ A, voltages 4, 6, 10 V, powers 8, 12, 20 W. The 5 Ω takes the biggest voltage and the biggest power, as "power in proportion to $R$" says.
:::more **One narrow road with three speed breakers:** every car passes all three. The highest one costs the most time.

**Wrong turns**
- Different currents: 20/2, 20/3, 20/5: each resistor was given the full 20 V. That is parallel.
- Power: $V^2/R$ with 20 V.

**Shortest way:** shares 2 : 3 : 5 of 10 parts: 20 V gives 4, 6, 10 at once. The current is not even needed.

**Total power:** 20 × 2 = 40 = 8 + 12 + 20 ✓.

**Change one thing:** in parallel across 20 V: currents 10, 6.67 and 4 A, powers 200, 133 and 80 W: now the **smallest** resistor is the hottest. A classic question: a 60 W and a 100 W bulb: in parallel the 100 W is brighter, in series the 60 W, because it has the larger resistance.

**Why are houses wired in parallel?** Each device gets the full 230 V and can be switched alone.
:::remember **Series: V and P both go with R.**
```

## Parallel connection

```definition
Two or more elements are in **parallel** when they are connected across the **same pair of nodes**. Then they all have the same voltage.
```

**Why the same voltage?** Two elements across the same two nodes form a loop of just two elements. KVL round that loop says their voltages are equal. In the height picture: both elements start at the same height and end at the same height, so both have the same drop.

**Deriving the parallel rule.** Let the common voltage be $V$. Each branch takes $V/R_k$ (Ohm's law). KCL at the top node: the total current $I$ splits into the branches, so
$$I = \frac{V}{R_1} + \frac{V}{R_2} + \dots = V\left(\frac{1}{R_1} + \frac{1}{R_2} + \dots\right)$$
One resistor $R_{eq}$ taking the same $I$ at the same $V$ has $I = V/R_{eq}$. Compare the two.

It helps to name $1/R$. The **conductance** $G = 1/R$ says how easily a branch lets current through. Its unit is the siemens (S); a 4 Ω resistor has $G = 0.25$ S. In conductances the parallel rule is a plain sum.

```formula
**Parallel:**
$$\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} + \dots \qquad\Longleftrightarrow\qquad G_{eq} = G_1 + G_2 + \dots$$
Same voltage on all; the currents add: $I = I_1 + I_2 + \dots$
```

**Two resistors: product over sum.** Put the two fractions over a common denominator:
$$\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} = \frac{R_2 + R_1}{R_1R_2} \quad\Rightarrow\quad R_{eq} = \frac{R_1R_2}{R_1 + R_2}$$
We write $R_1 \parallel R_2$ for "$R_1$ in parallel with $R_2$". (For three or more, use conductances; product over sum works only for two at a time.)

Now the facts, each with its reason:

- $R_{eq}$ is **smaller than the smallest** resistor. Reason: $G_{eq}$ is the sum of all the conductances, so it is bigger than the biggest single conductance, which belongs to the smallest resistor. In water terms, opening one more pipe can only let **more** water through. This alone often kills two options.
- $n$ equal resistors $R$ in parallel: $G_{eq} = n/R$, so $R_{eq} = R/n$.
- **Ratio shortcuts.** Put $R_2 = kR$ in product over sum: $\dfrac{R\cdot kR}{R + kR} = \dfrac{kR^2}{(1 + k)R} = \dfrac{k}{k + 1}R$. So $R \parallel R = \tfrac12R$, $R \parallel 2R = \tfrac23R$, $R \parallel 3R = \tfrac34R$.
- $R \parallel 0 = 0$: a plain wire across anything shorts it, since all the current takes the zero-resistance road. $R \parallel \infty = R$: an open branch (infinite resistance) takes no current and changes nothing.
- Power in parallel: $P = V^2/R$ and $V$ is the same for all, so **$P$ is in proportion to $1/R$**: the **smaller** resistor takes more power. (The opposite of series. Both are true; they just hold a different quantity fixed.)

```formula
| | Series | Parallel |
|---|---|---|
| Same quantity | current | voltage |
| $n$ equal resistors | $nR$ | $R/n$ |
| Result is | larger than the largest | smaller than the smallest |
| Bigger power goes to | the larger $R$ | the smaller $R$ |
| Shortcuts | | $R \parallel R = \tfrac12R$, $R \parallel 2R = \tfrac23R$, $R \parallel 3R = \tfrac34R$ |
```

```example Three in parallel, by conductances
Find $2 \parallel 3 \parallel 6$ (all in Ω).
:::given
$\given{2}$, $\given{3}$, $\given{6}$ Ω in parallel.
:::find
$\find{R_{eq}}$.
:::idea In parallel each path helps. How well a path lets current through is its conductance; these add.
:::step Conductances: $\tfrac12$, $\tfrac13$, $\tfrac16$ S. Common denominator 6
$\tfrac36 + \tfrac26 + \tfrac16$
:::step Add the tops: $3 + 2 + 1$
$\tfrac66 = 1$ S
:::step $R_{eq} = 1/G_{eq}$
$\ans{1\ \Omega}$
:::answer
$R_{eq} = 1$ Ω, which is smaller than the smallest (2 Ω) ✓.
:::more **Three doors in a hall:** each extra door lets more people out per minute, even a small one. So one more path can only lower the resistance.

**Wrong turns**
- $\dfrac{2\cdot3\cdot6}{2 + 3 + 6} = 3.27$: product over sum works for **two** only.
- 11 Ω: series.
- Answer 1 S written as ohms by luck: do not forget the last step 1/G. With 2 S it would be 0.5 Ω.

**In two steps:** 3 ∥ 6 = 2, then 2 ∥ 2 = 1 ✓. Look for friendly pairs: 3 and 6 → 2; 4 and 12 → 3; 10 and 15 → 6; 20 and 30 → 12.

**Estimate:** with n equal resistors R/n. Here the smallest is 2; the others together are also 2: so 1.

**Current shares:** 3 : 2 : 1 for 2, 3 and 6 Ω: just the tops of the fractions. With 12 A: 6, 4 and 2 A. So the step with the common denominator already gave the current divider.
:::remember **Parallel: less than the smallest.**
```

```example Taking out a common factor
Find $600 \parallel 900$ (Ω).
:::given
$\given{600}$ Ω and $\given{900}$ Ω in parallel.
:::find
$\find{R_{eq}}$.
:::idea 600 and 900 are 300 times 2 and 3. Do the small sum and multiply back.
:::step Both are 300 times a small number
$600 = 300\times2$, $900 = 300\times3$
:::step So $R_{eq} = 300\times(2 \parallel 3)$. Product over sum: $2\times3/(2 + 3)$
$6/5 = 1.2$
:::step Multiply back
$300\times1.2 = \ans{360\ \Omega}$
:::answer
360 Ω. A common factor comes out of a parallel combination just as it does out of a series one, because every resistance in the network is scaled by the same number.
:::more **Counting in packets of 300:** two packets and three packets in parallel make 1.2 packets.

**Wrong turns**
- 1500 Ω: added.
- 1.2 Ω: forgotten to multiply back.
- $300^2\times1.2$: product over sum scales with 300, not with its square, because one 300 cancels.

**Estimate first:** less than 600; equal ones (600 ∥ 600) would give 300, and the other is larger: so between 300 and 600 ✓.

**Handy forms with ratio n:** $R \parallel nR = \dfrac{n}{n + 1}R$: ratio 1.5: 0.6 × 600 = 360 ✓. For n = 2: ⅔; n = 3: ¾; n = 9: 0.9.

**For large ratios:** 600 ∥ 60 000 = 594: the large one hardly matters: within 1%. This is used in transistor circuits all the time: "neglect what is 100 times larger in parallel, and 100 times smaller in series."

**The same trick** works for whole networks: take 300 out of every resistor, solve with small numbers, multiply at the end.
:::remember **Take out the common factor.**
```

```example Two resistors from their series and parallel values
Two resistors give 9 Ω in series and 2 Ω in parallel. Find them.
:::given
$\given{R_1 + R_2 = 9}$, $\given{\dfrac{R_1R_2}{R_1 + R_2} = 2}$.
:::find
$\find{R_1}$, $\find{R_2}$.
:::idea Parallel value times series value is the product of the two. Then look for two numbers with this sum and product.
:::step Parallel × series gives the product: $R_1R_2 = 2\times9$
$R_1R_2 = 18$
:::step Two numbers with sum 9 and product 18: try factor pairs of 18 (1, 18), (2, 9), (3, 6)
$3 + 6 = 9$ ✓
:::answer
$\ans{3\ \Omega}$ and $\ans{6\ \Omega}$. Check: $3 \parallel 6 = 18/9 = 2$ Ω ✓.
:::more **A riddle from school:** sum 9, product 18. The two numbers solve $x^2 - 9x + 18 = 0$: $x = \dfrac{9 \pm \sqrt{81 - 72}}{2} = \dfrac{9\pm3}{2}$: 6 and 3 ✓. Use this when the numbers are not friendly.

**Wrong turns**
- 9 × 2 taken as the sum.
- (2, 9): product 18, but sum 11.
- (4, 5): sum 9, but parallel 2.22.

**Is there always a solution?** Only if series ≥ 4 × parallel: 9 ≥ 8 ✓. Two equal resistors give exactly 4 times. A question with series 7 and parallel 2 would be impossible.

**A practical use:** you have two resistors in a sealed box with three leads and measure ends in series and in parallel: now you know both without opening.

**The same riddle returns:** two capacitors (series and parallel exchanged), the poles of a second-order circuit (sum and product known), eigenvalues of a 2 × 2 matrix from trace and determinant.
:::remember **Sum 9, product 18: 3 and 6.**
```

```example Power shares in parallel
A 2 Ω and a 6 Ω resistor are in parallel. The 2 Ω dissipates 18 W.
:::given
$\given{2\ \Omega}$ with $\given{18}$ W, in parallel with $\given{6\ \Omega}$.
:::find
$\find{P_6}$.
:::idea Side by side both have the same voltage. Three times the resistance lets a third of the current through, so a third of the heat.
:::step Same voltage, so $P$ goes as $1/R$: $P_6 = P_2\times\dfrac{2}{6}$
$18\times\dfrac13$
:::step Divide
$\ans{6\text{ W}}$
:::answer
6 W. Second way: $V^2 = 18\times2 = 36$, so $V = 6$ V, and $P_6 = 36/6 = 6$ W ✓.
:::more **Two taps on one water tank:** the pressure is the same; the wider tap gives more. So less resistance, more power.

**Wrong turns**
- 54 W: 18 × 3: that is the rule for **series**.
- 2 W: ratio squared: $V^2$ is common, so only one R counts.

**Which formula?** Look for what is shared: same V → use $V^2/R$. Same I → use $I^2R$. With this one question you never mix the two rules.

**Everything else:** V = 6 V; currents 3 A and 1 A; total 4 A; total power 24 W = 6 × 4 ✓; $R_{eq} = 1.5$ Ω: $36/1.5 = 24$ ✓.

**Change one thing:** the same two in series with 18 W in the 2 Ω: $I = 3$ A, the 6 Ω gets 54 W and the source must give 24 V.

**At home:** the lamp marked with more watts has the lower resistance: 100 W at 230 V: 529 Ω; 1000 W iron: 53 Ω.
:::remember **Parallel: P ∝ 1/R.**
```

## Finding the equivalent resistance of a network

Work from the end **farthest** from the terminals towards the terminals, combining series and parallel groups step by step. But a drawing can hide its series and parallel groups. Before you start, simplify the drawing:

1. **Name the nodes.** Put a letter at every node. Wire with no element in it is one node (lesson 1). Give the same letter to all points joined by plain wire.
2. **Remove shorted elements.** An element whose two ends are the same node has zero voltage across it (both ends are at one potential), so by Ohm's law it carries no current. Delete it.
3. **Remove dangling elements.** An element connected at only one end has no closed path, so KCL at its free end forces its current to zero. Delete it.
4. **Redraw** with each lettered node as one dot and each element between its two letters. Series and parallel groups now become obvious.
5. **Watch crossings.** Where two wires cross with a small hump (or with no dot), they are **not** connected. A dot means they are.

![Shorted and dangling elements carry no current: after naming the nodes, only the 4 Ω is left between A and B](fig:c2-shorted-dangling)

```example A wire that shorts half the network
From A, a 4 Ω resistor goes to node M. From M to the bottom wire B there are a 6 Ω, a 3 Ω and a plain wire. A 5 Ω also hangs from M with its other end free.
:::given
A–M: $\given{4\ \Omega}$; M–B: $\given{6\ \Omega}$, $\given{3\ \Omega}$ and a plain wire; $\given{5\ \Omega}$ from M to a free end.
:::find
$\find{R_{AB}}$.
:::idea A plain wire makes its two ends one point. What hangs between them carries nothing, and a loose end carries nothing either.
:::step Name nodes: the plain wire joins M to B, so they get the same letter
M = B
:::step The 6 Ω and 3 Ω now have both ends on one node: shorted, delete
(gone)
:::step The 5 Ω has a free end: dangling, delete
(gone)
:::step What is left between A and B
$\ans{4\ \Omega}$
:::answer
$R_{AB} = 4$ Ω. Same result by the rule $R \parallel 0 = 0$: $6 \parallel 3 \parallel 0 = 0$, so $R_{AB} = 4 + 0$ ✓.
:::more **A shortcut across the garden:** once there is a free path, nobody walks through the bushes. And a path that ends at a wall is not used either.

**Wrong turns**
- 6 ∥ 3 = 2, so 4 + 2 = 6 Ω: the plain wire overlooked. This is the main trap.
- Adding the 5 Ω: no current can flow in it, since it cannot get out at the free end.

**What is still true at the loose end?** The free end has the voltage of M: no current, no drop. So a voltmeter there would show $V_M$. That is a frequent second question.

**Change one thing:** cut the plain wire: 4 + 2 = 6 Ω; join the free end of the 5 Ω to B: 4 + (6 ∥ 3 ∥ 5) = 4 + 1.43 = 5.43 Ω.

**A quick search list before each reduction:** (1) plain wire across an element: delete the element; (2) loose end: delete; (3) both ends on the same node: delete; (4) equal potentials: join or cut.
:::remember **Look for shorts and loose ends before any calculation.**
```

```example A network reduced step by step
From A: 1 Ω to node P. Between P and the bottom node S: 3 Ω and 6 Ω. From P: 2 Ω to node Q. Between Q and S: 3 Ω, 6 Ω, and a path of 1 Ω + 1 Ω. From S: 0.8 Ω to B.
:::given
The network in the figure below, panel (a).
:::find
$\find{R_{AB}}$.
:::idea Start at the far end, away from the terminals, and fold the network up step by step towards them. Redraw after each step.
:::step Start farthest from A and B: the three paths from Q to S. $1 + 1$
$2\ \Omega$
:::step $3 \parallel 6$ (product over sum: $18/9$)
$2\ \Omega$
:::step $2 \parallel 2$ (equal pair: half)
$1\ \Omega$ between Q and S (panel b)
:::step Path P → Q → S: $2 + 1$
$3\ \Omega$
:::step Between P and S, first the two resistors: $3 \parallel 6$
$2\ \Omega$
:::step Then with the 3 Ω path through Q: $2 \parallel 3$ (product over sum: $6/5$)
$1.2\ \Omega$ (panel c)
:::step A to B: $1 + 1.2 + 0.8$
$\ans{3\ \Omega}$ (panel d)
:::answer
$R_{AB} = 3$ Ω. Sense check: it must be more than the series parts alone ($1 + 0.8 = 1.8$ Ω) and less than if the P–S part were open, so it is reasonable ✓.
:::more **Folding a paper from the far edge:** you cannot fold the front first, because the rest hangs on it.

**Wrong turns**
- Starting at A: 1 + 3: the 1 Ω is in series with **everything** behind P, not with one resistor.
- Taking 2 Ω and the three paths as parallel: the 2 Ω stands before Q, so it is in series with the whole group.
- Forgetting the 0.8 Ω at the end.

**When are two resistors in series?** Only if the node between them has nothing else attached. **In parallel?** Only if both ends are the same two nodes. Say these two sentences at each step.

**Now walk forward for currents:** with 30 V: 10 A enters; P to S has 12 V: the 3 Ω takes 4 A, the 6 Ω 2 A, the path through Q 4 A. There 4 A × 1 Ω = 4 V is left at Q-S; the 1 + 1 path gets 2 A ✓ (4 + 2 + 4 = 10).

So the redrawn pictures are not waste: you read them backwards for the currents.
:::remember **From the end towards the terminals.**
```

![The same network reduced in stages: (a) as given, (b) Q–S combined, (c) P–S combined, (d) one resistor](fig:c2-reduce-steps)

## Inductors and capacitors

The same two laws give the rules for inductors and capacitors (uncoupled, that is, with no magnetic link between the inductors).

**Inductors** ($v = L\,di/dt$, $L$ in henry, H):
- Series: same current, so $v = L_1\dfrac{di}{dt} + L_2\dfrac{di}{dt} = (L_1 + L_2)\dfrac{di}{dt}$. They **add**, like resistors.
- Parallel: same $v$, and $\dfrac{di}{dt} = \dfrac{v}{L_1} + \dfrac{v}{L_2}$, so $\dfrac{1}{L_{eq}} = \dfrac{1}{L_1} + \dfrac{1}{L_2}$: product over sum, like resistors.

**Capacitors** ($q = Cv$, $C$ in farad, F):
- Parallel: same $v$, so the charges add: $q = C_1v + C_2v = (C_1 + C_2)v$. They **add**. (Two capacitors side by side are like one capacitor with bigger plates.)
- Series: the same current flows for the same time, so each holds the same charge $q$. Then $v = \dfrac{q}{C_1} + \dfrac{q}{C_2}$, so $\dfrac{1}{C_{eq}} = \dfrac{1}{C_1} + \dfrac{1}{C_2}$: product over sum. **The opposite of resistors.**

```formula
| | Series | Parallel |
|---|---|---|
| Resistors, inductors | add | product over sum |
| Capacitors | product over sum | add |
```

```example Capacitors in a mixed group
2 µF and 3 µF are in parallel, and this pair is in series with 5 µF.
:::given
$\given{2}$ µF ∥ $\given{3}$ µF, then in series with $\given{5}$ µF.
:::find
$\find{C_{eq}}$.
:::idea For capacitors the rules are swapped: side by side they add (more plate), in a row they share.
:::step Parallel capacitors add: $2 + 3$
$5$ µF
:::step Series: product over sum, $5\times5/(5 + 5)$
$25/10$
:::step Divide
$\ans{2.5\ \mu\text{F}}$
:::answer
2.5 µF. Sense check: in series the result is smaller than either part (smaller than 5 µF) ✓.
:::more **Why turned round?** Two plates side by side are one bigger plate: more room for charge. One behind the other, the gaps add up: a thicker gap holds less.

**Wrong turns**
- Resistor rules used: 2 ∥ 3 = 1.2, + 5 = 6.2 µF.
- 10 µF: all added.

**Follow the charge with 10 V:** total $Q = 2.5\times10 = 25$ µC. The 5 µF has 25/5 = 5 V, the pair also 5 V. In the pair: 2 × 5 = 10 µC and 3 × 5 = 15 µC: together 25 ✓.

**Who gets the most voltage in series?** The **smallest** capacitor: this decides which one breaks down first.

**The three side by side**

| | series | parallel |
|---|---|---|
| R | add | product/sum |
| L (not coupled) | add | product/sum |
| C | product/sum | add |

So only C is the odd one: remember just this.
:::remember **C is the reverse of R.**
```

## Sources in series and in parallel

- **Voltage sources in series** add with their signs (KVL along the string): 10 V and 4 V in series aiding give 14 V; opposing give 6 V.
- **Current sources in parallel** add with their signs (KCL at their common node): arrows into the same node add; opposite arrows subtract.
- Voltage sources in parallel are allowed **only if equal**. Two different voltages across the same two nodes would break KVL (the two-element loop would not add to zero).
- Current sources in series are allowed **only if equal**. Two different currents forced through one joint would break KCL.

Two "redundant" elements follow from the definition of ideal sources:

- A resistor in **parallel with an ideal voltage source** does not change the voltage seen outside: the source fixes that voltage whatever else is across it. For the outside circuit you may remove it. (It still takes current from the source, so it matters for the **source's** current and power.)
- A resistor in **series with an ideal current source** does not change the current seen outside: the source fixes that current. For the outside circuit you may short it. (It changes the voltage across the source.)

![A resistor across an ideal voltage source, or in series with an ideal current source, changes nothing for the outside circuit](fig:c2-redundant)

```example Current sources feeding one node
A node has a 2.5 A source feeding it, a 2.5 A source and a 5 A source drawing from it, and two 5 Ω resistors from it to the other node (taken as 0 V).
:::given
Into the node: $\given{2.5}$ A. Out of it: $\given{2.5}$ A and $\given{5}$ A. Two $\given{5\ \Omega}$ resistors to the bottom node.
:::find
The voltage $\find{V}$ of the node.
:::idea First balance all sources: what do they push into the node in total? That current must come back through the resistors.
:::step Net current pushed into the node by the sources: $2.5 - 2.5 - 5$
$-5$ A
:::step That current must go down through the resistors: $5 \parallel 5$
$2.5\ \Omega$
:::step $V = I\times R$
$-5\times2.5 = \ans{-12.5\text{ V}}$
:::answer
$V = -12.5$ V: the top node is 12.5 V **below** the bottom one. The resistors carry 5 A **up** (bottom to top), which is what the sources take out of the node.
:::more **A water tank with taps and pumps:** one pump brings 2.5, two pumps take away 7.5: 5 per second are missing. They must flow in through the two pipes from the lake below: so the tank stands lower than the lake.

**Wrong turns**
- +12.5 V: the sign of the net current forgotten.
- 10 A: all three sources added without looking at the arrows.
- 5 + 5 = 10 Ω: the resistors have the same two ends: parallel.

**With KCL:** $\dfrac V5 + \dfrac V5 + 2.5 + 5 - 2.5 = 0$: $0.4V = -5$ ✓.

**Change one thing:** if a 10 V battery were put directly across the two nodes, V would be 10 V, whatever the current sources do.

**Power:** resistors: $2\times\dfrac{12.5^2}{5} = 62.5$ W. The drawing sources give: $12.5\times7.5 = 93.75$; the feeding source **takes** $12.5\times2.5 = 31.25$: difference 62.5 ✓. So a current source may also be a load: look at voltage and arrow together.
:::remember **Add the current sources to one, then V = I · R.**
```

```example A resistor across an ideal source
An ideal 12 V source feeds a 3 Ω load. A 5 Ω resistor is then also connected directly across the same source.
:::given
Ideal $\given{12}$ V, load $\given{3\ \Omega}$, extra $\given{5\ \Omega}$ across the source.
:::find
The current in the 3 Ω, before and after.
:::idea The ideal source keeps its 12 V. The first load does not feel the second one at all.
:::step Before: $12/3$
$4$ A
:::step After: the load still has the source's 12 V across it, so again $12/3$
$\ans{4\text{ A}}$
:::step What did change: the source current, $4 + 12/5$
$4 + 2.4 = 6.4$ A
:::answer
The load current stays 4 A. Only the source's own current rises (to 6.4 A).
:::more **A very big shop:** another customer at the next counter does not slow yours down. An ideal source has endless counters.

**Wrong turns**
- "The current divides, so the 3 Ω gets less": the total current is not fixed; it grows.
- 12/(3 ∥ 5) = 6.4 A given as the load current.

**The mirror image:** a resistor in **series** with an ideal **current** source also has no influence on the rest. Both kinds can be crossed out when only the load is asked. They still change the source's own power: here from 48 to 76.8 W.

**What if the source is real?** With 1 Ω inside: before: 12/4 = 3 A. After: 3 ∥ 5 = 1.875: total 2.875: 4.17 A, terminal voltage 7.83 V, load 2.61 A: now the neighbour **is** felt. At home: the light dims for a moment when the pump starts.

**In Thevenin questions:** such a parallel resistor vanishes: the source is shorted, and with it the resistor.
:::remember **Parallel on an ideal V source: no influence.**
```

## Without a calculator
<!-- gate: skip -->

- Kill options with bounds: series result > largest; parallel result < smallest.
- Use the ratio shortcuts ($R \parallel R$, $R \parallel 2R$, $R \parallel 3R$) and common factors.
- With many equal resistors, count: $n$ in series is $nR$, $n$ in parallel is $R/n$.
- For two unknown resistors from their series and parallel values: product = series × parallel.

## How the exam asks it

```remember
- Series (same current): $R_{eq} = \sum R$, larger than the largest; $n$ equal give $nR$; each of $n$ equal resistors gets $V/n$ whatever $R$ is; $P$ in proportion to $R$.
- Parallel (same voltage): $G_{eq} = \sum G$, smaller than the smallest; two: $R_1R_2/(R_1 + R_2)$; $n$ equal give $R/n$; $P$ in proportion to $1/R$.
- $R \parallel kR = \dfrac{k}{k+1}R$: $R \parallel R = \tfrac12R$, $R \parallel 2R = \tfrac23R$, $R \parallel 3R = \tfrac34R$. $R \parallel 0 = 0$, $R \parallel \infty = R$.
- Inductors combine like resistors; capacitors the opposite way (parallel add).
- Voltage sources in series add; current sources in parallel add. Unequal voltage sources in parallel, or unequal current sources in series, are not allowed.
- Delete shorted elements (both ends on one node) and dangling elements (one end free) before combining.
```

```watchout
- Two elements are in series only if **no other branch** leaves the joint between them.
- A long drawn wire is one node; a crossing with a hump (or no dot) is not a connection.
- A resistor across an ideal voltage source changes the source current only, not what the outside circuit sees.
- Product over sum is for **two** resistors at a time; for three or more add conductances.
```

**Typical GATE-style question:** Three 6 Ω resistors are connected in parallel, and the group is in series with 4 Ω. The total resistance is (A) 6 Ω (B) 22 Ω (C) 2 Ω (D) 10 Ω. Answer: (A), $6/3 + 4 = 2 + 4$.
