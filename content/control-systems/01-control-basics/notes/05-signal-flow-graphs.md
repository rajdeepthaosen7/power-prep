## A lighter drawing: the signal flow graph

A **signal flow graph** (SFG) carries the same information as a block diagram, drawn with dots and arrows only. Its great advantage is **Mason's gain formula**, which gives the overall transfer function in one step, without redrawing.

```definition
- **Node** (a small circle): a signal (a variable). The signal at a node = **sum of all signals arriving** at it.
- **Branch:** an arrow from one node to another, with a **gain (transmittance)** written on it. The signal arriving = gain × signal at the starting node.
- **Input node (source):** only outgoing branches. **Output node (sink):** only incoming branches (a unit branch is often added to make one).
- **Path:** a chain of branches followed in the arrow direction, passing through no node twice.
- **Forward path:** a path from the input node to the output node. **Forward path gain** $P_k$ = product of its branch gains.
- **Loop:** a path that starts and ends at the same node, passing no other node twice. **Loop gain** $L$ = product of its branch gains.
- **Non-touching loops:** loops that share **no node**.
```

A block diagram turns into an SFG by making every signal (each summing point output and each take-off point) a node and every block a branch; a minus sign at a summing point goes into the branch gain (for example $-H$).

## Mason's gain formula

```formula
$$\fx{T = \frac{C(s)}{R(s)} = \frac{1}{\Delta}\sum_k P_k\,\Delta_k}$$

- $P_k$ = gain of the $k$-th forward path.
- $\Delta$ (the graph determinant) $= 1 - (\text{sum of all loop gains}) + (\text{sum of gain products of all pairs of non-touching loops}) - (\text{sum over all triples of non-touching loops}) + \dots$
- $\Delta_k$ = the value of $\Delta$ for the part of the graph **not touching** the $k$-th forward path (remove every loop that touches path $k$, then work out $\Delta$ again). If every loop touches path $k$, $\Delta_k = 1$.
```

**Signs:** loop gains are put in **with their own signs**. A negative feedback loop has a negative loop gain (for example $-GH$), so $1 - (-GH) = 1 + GH$, the familiar denominator.

```example Worked example 1: Mason's formula for a simple loop
Check Mason's formula on a single negative feedback loop: $R \to$ node $E$ (gain 1), $E \to C$ (gain $G$), $C \to E$ (gain $-H$).
:::given one forward path, one loop
:::find $C/R$
:::step Forward path $R \to E \to C$.
$P_1 = 1 \times G = G$
:::step Loop $E \to C \to E$.
$L_1 = G \times (-H) = -GH$
:::step Determinant (one loop, no pairs).
$\Delta = 1 - L_1 = 1 + GH$
:::step The loop touches the forward path.
$\Delta_1 = 1$
:::step Mason.
$T = \dfrac{P_1\Delta_1}{\Delta} = \dfrac{G}{1 + GH}$ ✓
:::answer $\ans{T = \dfrac{G}{1 + GH}}$, the same as the block-diagram rule.
```

```example Worked example 2: two forward paths and four loops
Nodes in a row: $U \to n_1$ (gain 1), $n_1 \to n_2$ (gain $\tfrac1s$), $n_2 \to n_3$ (gain $\tfrac1s$), $n_3 \to Y$ (gain 1). Extra branches: $n_2 \to n_3$ with gain 2 (a second, parallel branch), $n_3 \to n_2$ with gain $-3$, and $n_3 \to n_1$ with gain $-1$. Find $Y/U$.
:::given branches as listed
:::find $T = Y/U$
:::step Forward paths ($n_2 \to n_3$ can use either branch).
$P_1 = 1 \cdot \tfrac1s \cdot \tfrac1s \cdot 1 = \tfrac{1}{s^2}$
$P_2 = 1 \cdot \tfrac1s \cdot 2 \cdot 1 = \tfrac{2}{s}$
:::step Loops through $n_2 \to n_3 \to n_2$ (two, one for each $n_2 \to n_3$ branch).
$L_1 = \tfrac1s \cdot (-3) = -\tfrac3s$
$L_2 = 2 \cdot (-3) = -6$
:::step Loops through $n_1 \to n_2 \to n_3 \to n_1$.
$L_3 = \tfrac1s \cdot \tfrac1s \cdot (-1) = -\tfrac{1}{s^2}$
$L_4 = \tfrac1s \cdot 2 \cdot (-1) = -\tfrac2s$
:::step Every loop passes through $n_2 \to n_3$, so no two loops are non-touching.
$\Delta = 1 - (L_1 + L_2 + L_3 + L_4) = 1 + \tfrac3s + 6 + \tfrac{1}{s^2} + \tfrac2s = 7 + \tfrac5s + \tfrac{1}{s^2}$
:::step Both forward paths touch every loop.
$\Delta_1 = \Delta_2 = 1$
:::step Mason, then multiply top and bottom by $s^2$.
$T = \dfrac{\tfrac{1}{s^2} + \tfrac2s}{7 + \tfrac5s + \tfrac{1}{s^2}} = \dfrac{1 + 2s}{7s^2 + 5s + 1}$
:::answer $\ans{\dfrac{Y}{U} = \dfrac{2s + 1}{7s^2 + 5s + 1}}$
**Check:** at $s \to 0$ (DC), $T \to 1$; the outer loop has gain $-1$ around integrators, so in steady state $Y$ follows $U$. ✓
```

![The signal flow graph of Worked example 2: U → n1 → n2 → n3 → Y with gains 1, 1/s, 1/s, 1; a parallel branch 2 from n2 to n3; feedback −3 from n3 to n2 and −1 from n3 to n1](fig:ct1-sfg-example)

```example Worked example 3: non-touching loops
An SFG has one forward path $P_1 = G_1G_2G_3G_4$ and three loops: $L_1 = -G_1H_1$, $L_2 = -G_3H_3$ (these two share no node), and $L_3 = -G_2G_3H_2$ (it touches both). All loops touch the forward path. Find $T$.
:::given $P_1$, $L_1$, $L_2$, $L_3$; $L_1$ and $L_2$ non-touching
:::find $T$
:::step Sum of loop gains.
$L_1 + L_2 + L_3 = -G_1H_1 - G_3H_3 - G_2G_3H_2$
:::step Pairs of non-touching loops: only $L_1L_2$.
$L_1L_2 = (-G_1H_1)(-G_3H_3) = G_1G_3H_1H_3$
:::step Determinant.
$\Delta = 1 + G_1H_1 + G_3H_3 + G_2G_3H_2 + G_1G_3H_1H_3$
:::step $\Delta_1 = 1$ (all loops touch the path).
$T = \dfrac{G_1G_2G_3G_4}{\Delta}$
:::answer $\ans{T = \dfrac{G_1G_2G_3G_4}{1 + G_1H_1 + G_3H_3 + G_2G_3H_2 + G_1G_3H_1H_3}}$
```

```watchout
- Do not forget the **parallel** branches: each one makes its own forward paths and loops.
- A pair of loops counts only if they share **no node at all**.
- $\Delta_k$ is 1 only when **every** loop touches path $k$; otherwise keep the loops that do not touch it.
- A signal flow graph is used to find the **transfer function**. It does not by itself tell stability, controllability or observability.
```

## How the exam asks it

- Node = signal (sum of incoming), branch = gain. Paths, loops, non-touching loops.
- $T = \frac{1}{\Delta}\sum P_k\Delta_k$; $\Delta = 1 - \sum L + \sum(\text{pairs of non-touching}) - \dots$
- Loop gains carry their signs; negative feedback loops are negative.

**Typical GATE-style question:** A graph has one forward path of gain $G_1G_2$ and two touching loops $-G_1H_1$ and $-G_2H_2$. Mason's formula gives (A) $G_1G_2/(1+G_1H_1+G_2H_2)$ (B) $G_1G_2/(1+G_1H_1+G_2H_2+G_1G_2H_1H_2)$ (C) $G_1G_2$ (D) $G_1G_2/(1-G_1H_1)$. Answer: (A), touching loops give no product term.
