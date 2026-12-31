## A lighter drawing: the signal flow graph

A block diagram has boxes, circles and dots. Drawing and redrawing it during a reduction takes time, and every move risks a mistake. In 1953 S. J. Mason suggested a lighter drawing, the **signal flow graph** (SFG), with only **dots and arrows**. It carries exactly the same information. Its great gift is **Mason's gain formula**, which gives the overall transfer function in one step, with no redrawing at all.

Think of a city map. A block diagram is a detailed map with every building drawn. A signal flow graph is the metro map: just stations (dots) and lines (arrows). For finding your way, the metro map is quicker.

## Nodes and branches

![Left: a block G between x1 and x2 becomes a branch of gain G from node x1 to node x2. Right: node x3 receives a·x1 and b·x2, so x3 = a x1 + b x2; its outgoing branch c does not change x3](fig:ct1-sfg-node-rule)

Two rules run the whole graph:

1. **A branch multiplies.** A branch of gain $G$ from node $x_1$ to node $x_2$ sends $G\,x_1$ to $x_2$. (Same as a block.)
2. **A node adds what comes in.** The value of a node is the **sum of all signals arriving** at it. Branches **leaving** a node do not change it; they just carry copies onward. (So every node is a summing point and a take-off point at once.)

```definition
- **Node** (a small circle): a signal (a variable). The signal at a node = **sum of all signals arriving** at it.
- **Branch:** an arrow from one node to another, with a **gain (transmittance)** written on it. The signal arriving = gain × signal at the starting node. Signals flow only in the arrow's direction.
- **Input node (source):** only outgoing branches. **Output node (sink):** only incoming branches (a unit branch is often added to make one).
- **Path:** a chain of branches followed in the arrow direction, passing through no node twice.
- **Forward path:** a path from the input node to the output node. **Forward path gain** $P_k$ = product of its branch gains.
- **Loop:** a path that starts and ends at the same node, passing no other node twice. **Loop gain** $L$ = product of its branch gains. (A **self-loop** is a single branch from a node back to itself.)
- **Non-touching loops:** loops that share **no node**.
```

## From a block diagram to a signal flow graph

![A single-loop block diagram and its signal flow graph: nodes R, E, C and an output copy of C; branches 1, G, 1, and a feedback branch −H from C back to E](fig:ct1-bd-to-sfg)

The recipe:

1. Make a **node** for the input, for the output, for every summing-point output, and for every signal between blocks.
2. Make every **block** a **branch** with the block's gain.
3. Put the **sign** of a summing-point input into the branch gain. The feedback $H$ entering with a "−" becomes a branch of gain $-H$.
4. A take-off point needs nothing special: just draw several branches leaving the same node.
5. If the output node has branches leaving it (feedback), add a **unit branch** to a fresh output node, so that the output is a pure sink.

Check the single loop above with the node rule: node $E$ receives $1\cdot R$ and $-H\cdot C$, so $E = R - HC$; node $C$ receives $G\cdot E$, so $C = GE$. These are exactly the equations of the block diagram (topic 4, Worked example 1).

## Paths and loops: learning to see them

Let us draw the SFG of the two-loop block diagram of topic 4 (Worked example 3). Name the signals: $e_1$ leaves the first summing point, $e_2$ leaves the second, $x$ is between $G_2$ and $G_3$, $c$ is the output.

![(a) The forward path R → e1 → e2 → x → c → C in blue, gain G1G2G3. (b) Loop L1 = −G2G3H2 in red and loop L2 = −G1G2H1 in green; the G2 branch belongs to both loops](fig:ct1-sfg-paths-loops)

- **Forward path:** follow the arrows from $R$ to $C$ without visiting a node twice. Only one: $P_1 = 1\cdot G_1\cdot G_2\cdot G_3\cdot 1 = G_1G_2G_3$.
- **Loops:** start at a node, follow arrows, come back. From $e_2$: $e_2 \to x \to c \to e_2$, gain $L_1 = G_2G_3(-H_2)$. From $e_1$: $e_1 \to e_2 \to x \to e_1$, gain $L_2 = G_1G_2(-H_1)$.
- **Do they touch?** Both pass through $e_2$ and $x$. They **touch**.

## Mason's gain formula

```formula
$$\fx{T = \frac{C(s)}{R(s)} = \frac{1}{\Delta}\sum_k P_k\,\Delta_k}$$

- $P_k$ = gain of the $k$-th forward path.
- $\Delta$ (the graph determinant) $= 1 - (\text{sum of all loop gains}) + (\text{sum of gain products of all pairs of non-touching loops}) - (\text{sum over all triples of non-touching loops}) + \dots$
- $\Delta_k$ = the value of $\Delta$ for the part of the graph **not touching** the $k$-th forward path (remove every loop that touches path $k$, then work out $\Delta$ again). If every loop touches path $k$, $\Delta_k = 1$.
```

**Signs:** loop gains are put in **with their own signs**. A negative feedback loop has a negative loop gain (for example $-GH$), so $1 - (-GH) = 1 + GH$, the familiar denominator.

The formula looks like a spell. It is not. Each part can be seen from things we already know.

### Why "1 − (sum of loops)": one loop

For a single loop with forward gain $G$ and branch $-H$, the loop gain is $L = -GH$, and topic 4 gave $T = \frac{G}{1 + GH} = \frac{G}{1 - L}$. So the denominator is "1 minus the loop gain". Signs are already inside $L$.

### Why only the sum, when loops touch

In topic 4, Worked example 3, the two **touching** loops gave

$$T = \frac{G_1G_2G_3}{1 + G_1G_2H_1 + G_2G_3H_2} = \frac{P_1}{1 - (L_1 + L_2)}$$

Just "1 minus the sum", no product term. Mason agrees: $\Delta = 1 - (L_1 + L_2)$ because there is **no pair of non-touching loops**, and $\Delta_1 = 1$ because both loops touch the forward path. Same answer, in one line instead of four redrawings.

### Why a product term, when loops do not touch

Now put two loops **one after the other**, sharing no node.

![Two separate feedback loops in series and their signal flow graph: loop L1 = −G1H1 on the left and loop L2 = −G2H2 on the right; multiplying out (1 + G1H1)(1 + G2H2) produces the product term G1H1G2H2](fig:ct1-mason-cascade)

Block-diagram reduction: each loop closes on its own, and the two results are in series, so they multiply:

$$T = \frac{G_1}{1 + G_1H_1}\times\frac{G_2}{1 + G_2H_2} = \frac{G_1G_2}{(1 + G_1H_1)(1 + G_2H_2)} = \frac{G_1G_2}{1 + G_1H_1 + G_2H_2 + G_1H_1G_2H_2}$$

With $L_1 = -G_1H_1$ and $L_2 = -G_2H_2$, the bottom is $1 - L_1 - L_2 + L_1L_2$. **That last term is the "pair of non-touching loops" term.** It appears because the two loops act **independently**: each divides the signal by its own $(1 - L)$, and independent divisions multiply. Two touching loops share a node, so they are not independent and give no product.

Three loops that are all separate from each other would give $(1 - L_1)(1 - L_2)(1 - L_3)$, and multiplying out produces $-L_1L_2L_3$. That is where the "− triples" term, and the alternating signs, come from.

### Why $\Delta_k$: a path that a loop cannot reach

![Two forward paths: P1 = G1G2 (blue) passes through the loop L1 = −G2H1 (red) on nodes b and c; P2 = G3 (green) jumps from R straight to the output and touches no loop](fig:ct1-delta-k)

Here the loop $L_1$ sits on path $P_1$ only. Path $P_2$ jumps over it. Common sense (and block-diagram reduction) says the answer is "the looped path, plus the jumping path":

$$T = \frac{G_1G_2}{1 + G_2H_1} + G_3$$

But Mason puts the **same** $\Delta = 1 + G_2H_1$ under everything. To stop that $\Delta$ from wrongly dividing $P_2$, the numerator gives $P_2$ the factor $\Delta_2 = 1 + G_2H_1$, which cancels it:

$$T = \frac{G_1G_2\cdot1 + G_3(1 + G_2H_1)}{1 + G_2H_1} = \frac{G_1G_2}{1 + G_2H_1} + G_3 \ \checkmark$$

So $\Delta_k$ = "the part of $\Delta$ made of loops that path $k$ never meets". It cancels their effect on that path.

**Honest note:** the full proof writes one equation per node and solves them by Cramer's rule (determinants); $\Delta$ is that determinant. It is beyond what GATE asks, so we stop at the reasons above.

## Using Mason's formula: the recipe

1. List every **forward path** and its gain $P_k$. Look for parallel branches: each gives its own path.
2. List every **loop** and its gain $L_i$ (with signs).
3. Find all **pairs** (then triples) of loops that share **no node**; multiply their gains.
4. Write $\Delta = 1 - \sum L_i + \sum L_iL_j - \dots$
5. For each path, cross out the loops it touches and write $\Delta_k$ from the rest (often just 1).
6. $T = \frac{\sum P_k\Delta_k}{\Delta}$. Check it with a limit (DC gain, or put one gain to zero).

```example Worked example 1: Mason's formula for a simple loop
Check Mason's formula on a single negative feedback loop: $R \to$ node $E$ (gain 1), $E \to C$ (gain $G$), $C \to E$ (gain $-H$).
:::given
One forward path, one loop.
:::find
$C/R$.
:::idea Mason: all ways through over all loops.
:::step Forward path $R \to E \to C$
$P_1 = 1\times G = G$
:::step Loop $E \to C \to E$
$L_1 = G\times(-H) = -GH$
:::step Determinant (one loop, no pairs)
$\Delta = 1 - L_1 = 1 + GH$
:::step The loop touches the forward path
$\Delta_1 = 1$
:::step Mason
$T = \dfrac{P_1\Delta_1}{\Delta} = \dfrac{G}{1 + GH}$
:::answer
$\ans{T = \dfrac{G}{1 + GH}}$, the same as the block-diagram rule ✓.
:::more **Why test a formula on something known?** If it gives the old result, you have understood its signs. Note: in a flow graph there are no minus circles: the minus is written **into the branch** (−H). So Δ = 1 − (sum of loops), and with −GH this becomes 1 + GH.

**Wrong turns**
- Turning the sign twice: $1 - GH$.
- Counting the input branch as a loop.

**Words you need:** path: from R to C, no node twice. Loop: back to its start, no node twice. Touching: at least one node in common.

**From a block diagram to a graph:** signals become dots, blocks become arrows. After each summing circle a dot, after each take-off a dot. With some practice you can apply Mason directly on the block diagram.

**Positive feedback:** the branch is +H: $\dfrac{G}{1 - GH}$ ✓ by the same rule.
:::remember **T = ΣP_kΔ_k/Δ, Δ = 1 − loops.**
```

```example Worked example 2: two forward paths and four loops
Nodes in a row: $U \to n_1$ (gain 1), $n_1 \to n_2$ (gain $\tfrac1s$), $n_2 \to n_3$ (gain $\tfrac1s$), $n_3 \to Y$ (gain 1). Extra branches: $n_2 \to n_3$ with gain 2 (a second, parallel branch), $n_3 \to n_2$ with gain $-3$, and $n_3 \to n_1$ with gain $-1$. Find $Y/U$.
:::given
Branches as listed (picture below).
:::find
$T = Y/U$.
:::idea First list the ways, then the loops, then ask which loops do not touch.
:::step Forward paths ($n_2 \to n_3$ can use either branch)
$P_1 = 1\cdot\tfrac1s\cdot\tfrac1s\cdot1 = \tfrac{1}{s^2}$
$P_2 = 1\cdot\tfrac1s\cdot2\cdot1 = \tfrac{2}{s}$
:::step Loops through $n_2 \to n_3 \to n_2$ (two, one for each $n_2 \to n_3$ branch)
$L_1 = \tfrac1s\cdot(-3) = -\tfrac3s$
$L_2 = 2\cdot(-3) = -6$
:::step Loops through $n_1 \to n_2 \to n_3 \to n_1$ (again two)
$L_3 = \tfrac1s\cdot\tfrac1s\cdot(-1) = -\tfrac{1}{s^2}$
$L_4 = \tfrac1s\cdot2\cdot(-1) = -\tfrac2s$
:::step Every loop passes through $n_2$ and $n_3$, so no two loops are non-touching
$\Delta = 1 - (L_1 + L_2 + L_3 + L_4)$
$= 1 + \tfrac3s + 6 + \tfrac{1}{s^2} + \tfrac2s$
$= 7 + \tfrac5s + \tfrac{1}{s^2}$
:::step Both forward paths touch every loop
$\Delta_1 = \Delta_2 = 1$
:::step Mason
$T = \dfrac{\tfrac{1}{s^2} + \tfrac2s}{7 + \tfrac5s + \tfrac{1}{s^2}}$
:::step Multiply top and bottom by $s^2$
$T = \dfrac{1 + 2s}{7s^2 + 5s + 1}$
:::answer
$\ans{\dfrac{Y}{U} = \dfrac{2s + 1}{7s^2 + 5s + 1}}$
**Check:** at $s \to 0$ (DC), $T \to 1$; the outer loop of gain $-1$ around the integrators forces $Y$ to follow $U$ in steady state ✓.
:::more **Careful lists win:** two parallel branches double the ways. Between $n_2$ and $n_3$ one can add them at once: $\dfrac1s + 2$. Then there is only one path $\dfrac1s\left(\dfrac1s + 2\right)$ and two loops: $-3\left(\dfrac1s + 2\right)$ and $-\dfrac1s\left(\dfrac1s + 2\right)$. The same result with half the work ✓. So first simplify parallel branches.

**Wrong turns**
- Forgetting the loops through the second branch: the 6 is then missing.
- Loops $L_1$ and $L_2$ taken as non-touching: both contain $n_2$.

**High frequency:** $T\to\dfrac{2}{7s}$: check: way $\dfrac2s$, loop −6: $\dfrac{2/s}{7}$ ✓.

**Poles:** $7s^2 + 5s + 1$: $\dfrac{-5\pm\sqrt{-3}}{14}$: on the left ✓.
:::remember **All touching: Δ = 1 − sum.**
```

![The signal flow graph of Worked example 2: U → n1 → n2 → n3 → Y with gains 1, 1/s, 1/s, 1; a parallel branch 2 from n2 to n3; feedback −3 from n3 to n2 and −1 from n3 to n1](fig:ct1-sfg-example)

```example Worked example 3: non-touching loops
An SFG has one forward path $P_1 = G_1G_2G_3G_4$ and three loops: $L_1 = -G_1H_1$, $L_2 = -G_3H_3$ (these two share no node), and $L_3 = -G_2G_3H_2$ (it touches both). All loops touch the forward path. Find $T$.
:::given
$P_1$, $L_1$, $L_2$, $L_3$; $L_1$ and $L_2$ non-touching (picture below).
:::find
$T$.
:::idea Two loops that share no node also count as a product.
:::step Sum of loop gains
$L_1 + L_2 + L_3 = -G_1H_1 - G_3H_3 - G_2G_3H_2$
:::step Pairs of non-touching loops: only $L_1L_2$
$L_1L_2 = (-G_1H_1)(-G_3H_3) = G_1G_3H_1H_3$
:::step Determinant: $1 - (\text{sum}) + (\text{pair})$
$\Delta = 1 + G_1H_1 + G_3H_3 + G_2G_3H_2 + G_1G_3H_1H_3$
:::step All loops touch the path
$\Delta_1 = 1$
$T = \dfrac{G_1G_2G_3G_4}{\Delta}$
:::answer
$\ans{T = \dfrac{G_1G_2G_3G_4}{1 + G_1H_1 + G_3H_3 + G_2G_3H_2 + G_1G_3H_1H_3}}$
Sense check: put $H_2 = 0$; the graph becomes two separate loops in series, and the answer becomes $\frac{G_1}{1 + G_1H_1}\cdot G_2\cdot\frac{G_3}{1 + G_3H_3}\cdot G_4$, which multiplies out to the same thing ✓.
:::more **Why the product with plus?** Two separate loops in series: $(1 + a)(1 + b) = 1 + a + b + ab$: the last term is just this product. In Mason it is written in advance.

**Wrong turns**
- Minus before the pair: pairs: **plus**, triples: minus: the signs alternate.
- Counting $L_1L_3$: they share a node.

**How to find non-touching loops surely:** write the nodes of each loop: $L_1$: {1, 2}, $L_2$: {3, 4}, $L_3$: {2, 3}. Common number: touching. No common one: a pair.

**Test with ones:** all G and H = 1: $\Delta = 1 + 1 + 1 + 1 + 1 = 5$: T = 0.2.

**In exams** one of the options always lacks the last term: it is for those who forget non-touching loops.
:::remember **+ product of non-touching pairs.**
```

![Signal flow graph with loop L1 = −G1H1 on nodes a, b, loop L2 = −G3H3 on nodes c, d, and loop L3 = −G2G3H2 on nodes b, c, d; L1 and L2 are non-touching, L3 touches both](fig:ct1-sfg-nontouching)

```example Worked example 4: a path that bypasses a loop
In the $\Delta_k$ picture above put $G_1 = 4$, $G_2 = \dfrac1s$, $H_1 = 2$, $G_3 = 1$. Find $T$ by Mason, then check by blocks.
:::given
$P_1 = G_1G_2 = \dfrac4s$, $P_2 = G_3 = 1$, one loop $L_1 = -G_2H_1 = -\dfrac2s$.
:::find
$T$.
:::idea The path that jumps over the loop keeps the loop in its own factor.
:::step Determinant
$\Delta = 1 - L_1 = 1 + \dfrac2s$
:::step Path 1 touches the loop
$\Delta_1 = 1$
:::step Path 2 does not touch the loop: keep it
$\Delta_2 = 1 + \dfrac2s$
:::step Numerator $P_1\Delta_1 + P_2\Delta_2$
$\dfrac4s + 1 + \dfrac2s = 1 + \dfrac6s$
:::step Divide, then multiply top and bottom by $s$
$T = \dfrac{1 + 6/s}{1 + 2/s} = \dfrac{s + 6}{s + 2}$
:::step Check by blocks: looped path plus jumping path
$\dfrac{4/s}{1 + 2/s} + 1 = \dfrac{4}{s + 2} + 1 = \dfrac{4 + s + 2}{s + 2} = \dfrac{s + 6}{s + 2}$ ✓
:::answer
$\ans{T = \dfrac{s + 6}{s + 2}}$. Forgetting $\Delta_2$ would give $\frac{s + 4}{s + 2}$, a classic wrong option.
:::more **What does $\Delta_2$ mean?** The second way does not go through the loop. So its signal must come out unchanged: P₂·Δ₂/Δ = 1·1 ✓: the loop factor cancels. That is the reason for the rule: understand it once and you will never forget it.

**Wrong turns**
- $\Delta_2 = 1$: the classic: $\dfrac{s + 4}{s + 2}$.
- Setting $\Delta_1 = \Delta$ too.

**How to find $\Delta_k$:** cover all nodes of path k with your hand. The loops that you can still see whole stay in $\Delta_k$.

**Check with limits:** s → ∞: only the direct way: 1 ✓. s → 0: $\frac62 = 3$: loop part $\frac{4}{2} = 2$ plus 1 ✓.

**A zero is born:** at −6: again from two parallel ways.
:::remember **Δ_k = Δ without the loops touched by path k.**
```

```watchout
- Do not forget the **parallel** branches: each one makes its own forward paths and loops.
- A pair of loops counts only if they share **no node at all**. Sharing even one node = touching.
- $\Delta_k$ is 1 only when **every** loop touches path $k$; otherwise keep the loops that do not touch it.
- Put each loop gain in **with its sign**; do not add an extra minus for "negative feedback".
- A signal flow graph is used to find the **transfer function**. It does not by itself tell stability, controllability or observability.
```

## How the exam asks it

```remember
- Node = signal (sum of incoming), branch = gain. Paths, loops, non-touching loops (no common node).
- $T = \frac{1}{\Delta}\sum P_k\Delta_k$; $\Delta = 1 - \sum L + \sum(\text{pairs of non-touching}) - \sum(\text{triples}) + \dots$
- Touching loops: sum only. Separate loops act independently, so their gains multiply: that gives the pair term.
- $\Delta_k$: $\Delta$ of the loops that path $k$ does not touch; it cancels their effect on that path.
- Loop gains carry their signs; negative feedback loops are negative.
- Block diagram → SFG: summing-point outputs become nodes, blocks become branches, minus signs go into the gains.
```

**Typical GATE-style question:** A graph has one forward path of gain $G_1G_2$ and two touching loops $-G_1H_1$ and $-G_2H_2$. Mason's formula gives (A) $\frac{G_1G_2}{1+G_1H_1+G_2H_2}$ (B) $\frac{G_1G_2}{1+G_1H_1+G_2H_2+G_1G_2H_1H_2}$ (C) $G_1G_2$ (D) $\frac{G_1G_2}{1-G_1H_1}$. Answer: (A). Touching loops give no product term; (B) would be right only if the loops did not touch.
