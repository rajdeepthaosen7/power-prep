## Why we choose node voltages as the unknowns

Picture a town's water supply: several tanks, each at its own height, joined by pipes. Water flows through a pipe from the higher tank to the lower one, and how much flows depends only on the **difference** in height between its two ends and on how narrow the pipe is. If you know the height of every tank, you know the flow in every pipe.

A circuit is the same. Each node has a **voltage** (its "height"), and the current in a resistor joining two nodes depends only on the **difference** of their voltages:

$$i = \frac{V_a - V_b}{R}\qquad\text{(flowing from } a \text{ to } b)$$

So if we find the voltage of every node, **every** current in the circuit follows from Ohm's law in one line. That is the whole idea of **nodal analysis**: make the node voltages the unknowns.

Two pleasant surprises come with this choice.

**1. KVL takes care of itself.** Go round any loop, say through nodes 1, 2, 3 and back to 1. The voltages across the branches are $(V_1 - V_2)$, $(V_2 - V_3)$ and $(V_3 - V_1)$. Add them: everything cancels and the sum is zero. So every KVL equation is satisfied automatically, whatever the node voltages are. We never need to write one.

**2. Only N − 1 equations are needed.** Only KCL is left to write. From lesson 1, a circuit with $N$ nodes has exactly $N - 1$ independent KCL equations. And we need only $N - 1$ voltages, because voltage is always measured **from** somewhere: we pick one node as the zero, just as heights are measured from the ground floor.

```definition
- **Reference node (ground, datum):** one node chosen to be at 0 V. Marked with the ground symbol. Choose the node with the most elements on it (usually the bottom wire), or the node where most voltage sources end.
- **Node voltage** $V_k$ (volt): the voltage of node $k$ measured from the reference node.
- **Nodal analysis:** take the $N - 1$ node voltages as the unknowns and write **KCL** at each non-reference node, with every branch current written through node voltages.
```

## Writing KCL at a node, step by step

The cleanest way is the **"all currents leaving"** rule. At node $k$, write every branch current as **leaving** the node, and set their sum to zero. A resistor $R$ from node $k$ to node $j$ carries, leaving node $k$,

$$\frac{V_k - V_j}{R}$$

You never have to guess which way the current really flows. If it really flows **into** node $k$, then $V_j > V_k$ and the number simply comes out negative. The same rule written at node $j$ gives $(V_j - V_k)/R$, the same current seen from the other end.

A current source is even easier: its current is given. If its arrow points **away** from the node, it is a current leaving (+); if it points **into** the node, it is a current entering (put it on the right-hand side).

```formula
**Nodal analysis, the steps**
1. Choose the reference node (0 V). Name the other node voltages $V_1, V_2, \dots$
2. At each non-reference node $k$: $\displaystyle\sum_{\text{branches}}\frac{V_k - V_{\text{other end}}}{R} = \sum(\text{source currents entering node } k)$
3. Solve the $N - 1$ equations. Then any branch current $= (V_a - V_b)/R$.
```

![Example 1: the reference node is the bottom wire; red arrows show the three currents written as leaving node 1](fig:ec3-nodal-steps)

In the picture, the left end of the 2 Ω resistor sits on the + terminal of the 10 V source, whose − terminal is on the reference wire. So that end is at 10 V, and the current leaving node 1 through the 2 Ω is $(V_1 - 10)/2$.

```example Two-node circuit
:::given
A 10 V source in series with 2 Ω feeds node 1; 4 Ω from node 1 to ground; 4 Ω from node 1 to node 2; a 2 A source into node 2; 4 Ω from node 2 to ground (figure above).
:::find
$\find{V_1}$ and $\find{V_2}$.
:::idea Only two heights are unknown. At each node write: all currents going out add up to what the source brings in. Each current is height difference ÷ resistance.
:::step KCL at node 1, all currents leaving
$\dfrac{V_1 - 10}{2} + \dfrac{V_1}{4} + \dfrac{V_1 - V_2}{4} = 0$
:::step Multiply every term by 4 (the LCM of 2 and 4)
$2(V_1 - 10) + V_1 + (V_1 - V_2) = 0$
:::step Open the bracket
$2V_1 - 20 + V_1 + V_1 - V_2 = 0$
:::step Collect terms
$4V_1 - V_2 = 20$ ... (i)
:::step KCL at node 2: leaving through the two 4 Ω resistors = 2 A entering
$\dfrac{V_2 - V_1}{4} + \dfrac{V_2}{4} = 2$
:::step Multiply by 4
$V_2 - V_1 + V_2 = 8$
:::step Collect terms
$-V_1 + 2V_2 = 8$ ... (ii)
:::step From (ii)
$V_1 = 2V_2 - 8$
:::step Put this into (i)
$4(2V_2 - 8) - V_2 = 20$
:::step Open the bracket
$8V_2 - 32 - V_2 = 20$
:::step Collect
$7V_2 = 52$
:::step Divide
$V_2 = 52/7 = 7.43$ V
:::step Back into $V_1 = 2V_2 - 8$: $2\times52/7 = 104/7$, and $104/7 - 56/7$
$V_1 = 48/7 = 6.86$ V
:::answer
$\ans{V_1 = 6.86\ \text{V}}$, $\ans{V_2 = 7.43\ \text{V}}$.
Check node 2: 2 A enters; leaving: $(7.43 - 6.86)/4 + 7.43/4 = 0.14 + 1.86 = 2$ A ✓.
Sense check: $V_2$ is higher than $V_1$ because the 2 A source pumps current into node 2, so the middle 4 Ω carries a small current from node 2 to node 1.
:::remember **Assume all currents leave; the signs do the rest.**
```

## The "by inspection" method: the conductance matrix

Write the same KCL with **conductance** instead of resistance. Conductance $G = 1/R$, unit siemens (S): a 4 Ω resistor has $G = 0.25$ S. Then the current leaving node $k$ towards node $j$ is $G(V_k - V_j)$.

Now look at KCL at node 1 of any circuit and **collect the terms**. Every conductance touching node 1 multiplies $V_1$ (with +). Every conductance going from node 1 to another node $j$ also multiplies $V_j$ (with −). Conductances going to ground only multiply $V_1$, since ground is 0 V. So the equation always has this shape:

$$\big(\text{sum of all } G \text{ touching node 1}\big)V_1 \;-\; \big(G \text{ between 1 and 2}\big)V_2 \;-\;\dots \;=\; \text{source current entering node 1}$$

Do this at every node and stack the equations. For two nodes:

$$\begin{bmatrix}G_{11} & G_{12}\\ G_{21} & G_{22}\end{bmatrix}\begin{bmatrix}V_1\\ V_2\end{bmatrix} = \begin{bmatrix}I_1\\ I_2\end{bmatrix}$$

```formula
**Nodal equations by inspection** (circuits with independent sources only):
- $G_{kk}$ (**self-conductance**) $=$ sum of **all** conductances connected to node $k$. Always positive.
- $G_{kj}$ (**mutual conductance**) $= -$(sum of conductances connected **directly** between nodes $k$ and $j$). Zero if no element joins them.
- $I_k$ $=$ sum of source currents **entering** node $k$. A voltage source $V_s$ in series with $R$ counts as a current source $V_s/R$ (source transformation, Chapter 2).
$$[G][V] = [I], \qquad G_{kj} = G_{jk}\ \text{(symmetric)}$$
```

**Why is the matrix symmetric?** The resistor between nodes $k$ and $j$ appears in node $k$'s equation as $-G$ times $V_j$, and in node $j$'s equation as $-G$ times $V_k$: the same number in both places. This is true only when the circuit has resistors and independent sources. A **dependent** source breaks the symmetry (we will see it below), and then you must go back to plain KCL.

```example Example 1 again, by inspection
:::given
The same circuit: 10 V with 2 Ω into node 1; 4 Ω node 1 to ground; 4 Ω between nodes 1 and 2; 4 Ω node 2 to ground; 2 A into node 2.
:::find
$V_1$, $V_2$ by the conductance matrix and Cramer's rule.
:::idea The same equations can be read straight off the drawing. Diagonal: all conductances at the node. Beside it: minus the one between the two nodes.
:::step $G_{11}$: 2 Ω, 4 Ω, 4 Ω touch node 1
$0.5 + 0.25 + 0.25 = 1$ S
:::step $G_{22}$: the two 4 Ω resistors touch node 2
$0.25 + 0.25 = 0.5$ S
:::step $G_{12} = G_{21}$: only the middle 4 Ω joins them
$-0.25$ S
:::step $I_1$: the 10 V source with 2 Ω acts as a current source entering node 1
$10/2 = 5$ A
:::step $I_2$: the 2 A source enters node 2
$2$ A
:::step Determinant $\Delta = G_{11}G_{22} - G_{12}G_{21}$
$1\times0.5 - (-0.25)(-0.25) = 0.5 - 0.0625 = 0.4375$
:::step Cramer: $V_1 = (I_1G_{22} - G_{12}I_2)/\Delta$
$(5\times0.5 + 0.25\times2)/0.4375 = 3/0.4375$
:::step Divide ($0.4375 = 7/16$)
$V_1 = 3\times16/7 = 48/7 = 6.86$ V
:::step Cramer: $V_2 = (G_{11}I_2 - G_{21}I_1)/\Delta$
$(1\times2 + 0.25\times5)/0.4375 = 3.25\times16/7 = 52/7 = 7.43$ V
:::answer
Same answers, $\ans{6.86\ \text{V}}$ and $\ans{7.43\ \text{V}}$, with no algebra: the matrix was written just by looking at the circuit.
Multiply the first row by 4: $4V_1 - V_2 = 20$, exactly equation (i) of the first method ✓.
:::remember **G matrix: own ones plus, shared ones minus.**
```

The method pays off on bigger circuits, where writing each KCL by hand is slow.

![A three-node circuit; nodes 1 and 3 are not joined directly, so their mutual conductance is zero](fig:ec3-nodal-3node)

```example Three nodes by inspection
:::given
9 A into node 1; 1 Ω from each node to ground; 2 Ω between nodes 1 and 2; 2 Ω between nodes 2 and 3; 6 A into node 3 (figure above).
:::find
$V_1$, $V_2$, $V_3$.
:::idea Three nodes, the same reading. Clear the halves first, then put rows 1 and 3 into row 2.
:::step Self-conductances: node 1 (1 Ω, 2 Ω), node 2 (2 Ω, 1 Ω, 2 Ω), node 3 (2 Ω, 1 Ω)
$G_{11} = 1.5,\ G_{22} = 2,\ G_{33} = 1.5$ S
:::step Mutual: 1-2 and 2-3 have 2 Ω each; 1-3 have nothing
$G_{12} = G_{23} = -0.5,\ G_{13} = 0$
:::step Write the three rows
$1.5V_1 - 0.5V_2 = 9;\quad -0.5V_1 + 2V_2 - 0.5V_3 = 0;\quad -0.5V_2 + 1.5V_3 = 6$
:::step Multiply each row by 2 to clear the halves
$3V_1 - V_2 = 18;\quad -V_1 + 4V_2 - V_3 = 0;\quad -V_2 + 3V_3 = 12$
:::step From row 1 and row 3
$V_1 = \dfrac{18 + V_2}{3},\quad V_3 = \dfrac{12 + V_2}{3}$
:::step Put both into row 2, and multiply it by 3
$-(18 + V_2) + 12V_2 - (12 + V_2) = 0$
:::step Collect
$10V_2 - 30 = 0$
:::step Solve
$V_2 = 3$ V
:::step Back-substitute
$V_1 = 21/3 = 7$ V, $\quad V_3 = 15/3 = 5$ V
:::answer
$\ans{V_1 = 7\ \text{V},\ V_2 = 3\ \text{V},\ V_3 = 5\ \text{V}}$.
Check node 2: in from node 1: $(7 - 3)/2 = 2$ A; in from node 3: $(5 - 3)/2 = 1$ A; out to ground: $3/1 = 3$ A; $2 + 1 = 3$ ✓.
:::remember **No resistor between two nodes: 0.**
```

## Voltage sources in nodal analysis

A current source fits nodal analysis perfectly: its current goes straight into KCL. A voltage source is awkward, because it fixes a **voltage**, and the current through an ideal voltage source can be anything the rest of the circuit demands (Chapter 1). There are three cases.

**Case 1: a voltage source in series with a resistor.** Treat the pair as one branch. If the far end of the resistor sits on the + side of a source $V_s$ that goes to ground, the branch current leaving node $k$ is $(V_k - V_s)/R$, as in Example 1. Or convert the pair to a current source $V_s/R$.

**Case 2: a voltage source between a node and the reference.** Then that node's voltage is **known**: it equals the source voltage (with its sign). One unknown is gone and one equation is saved. Do **not** write KCL at that node.

```example A node fixed by a source
:::given
A 12 V source (+ at top) connects node 1 to ground directly. 2 Ω from node 1 to node 2; two 4 Ω resistors from node 2 to ground.
:::find
$V_2$.
:::idea Node 1 is held at 12 V by the source, so nothing is unknown there. One node, one equation.
:::step Node 1 is fixed by the source
$V_1 = 12$ V (no equation needed)
:::step KCL at node 2, all leaving
$\dfrac{V_2 - 12}{2} + \dfrac{V_2}{4} + \dfrac{V_2}{4} = 0$
:::step Multiply by 4
$2V_2 - 24 + V_2 + V_2 = 0$
:::step Collect
$4V_2 = 24$
:::answer
$\ans{V_2 = 6\ \text{V}}$, from **one** equation. Sense check: the two 4 Ω in parallel make 2 Ω, equal to the series 2 Ω, so the 12 V divides equally ✓.
:::remember **V source to ground: that node is known.**
```

**Case 3: a voltage source between two non-reference nodes.** This needs a new idea, the **supernode**.

## The supernode: why and how

Look at the circuit below. Between nodes 1 and 2 sits an ideal 4 V source. Try writing KCL at node 1: the current through the source, call it $i$, must be written down, but it is not $(V_1 - V_2)/R$, since the source has no resistance. $i$ is a **new unknown**. KCL at node 2 also contains this same $i$.

![A voltage source between two non-reference nodes; the dashed box (the supernode) encloses both nodes and the source](fig:ec3-supernode)

**Way 1 (honest but long).** Keep $i$ as an extra unknown. Then there are three unknowns ($V_1$, $V_2$, $i$) and three equations: KCL at node 1, KCL at node 2, and the source equation $V_1 - V_2 = 4$.

**Way 2 (the supernode).** Notice that $i$ **leaves** node 1 and **enters** node 2. So if you **add** the two KCL equations, $i$ appears once with + and once with −, and cancels. What is left is KCL for the closed surface drawn round both nodes and the source (Chapter 2: KCL holds for any closed surface). The unknown current never crosses that surface, so it never appears. This surface is the **supernode**.

So we need just two equations for the two unknowns:
1. **KCL for the supernode**: all currents leaving the box = all currents entering it.
2. **The source equation**: $V_1 - V_2 = 4$ (the + terminal is at node 1).

It is like a pump between two tanks inside one building: you do not know how fast the pump runs, but you do know the total water entering the building must equal the total leaving it, and you know the pump keeps one tank exactly 4 m above the other.

```formula
**Supernode** (voltage source $V_s$ between non-reference nodes $a$ (+) and $b$):
1. KCL for the closed surface round $a$, $b$ and the source: $\sum(\text{currents leaving the supernode}) = \sum(\text{source currents entering it})$
2. Constraint: $V_a - V_b = V_s$
The source current does not appear. Each voltage source removes one KCL equation.
```

```example A supernode
:::given
6 A into node 1; 2 Ω from node 1 to ground; a 4 V source from node 1 (+) to node 2; 2 Ω from node 2 to ground (figure above).
:::find
$V_1$, $V_2$ and the current $i$ through the 4 V source.
:::idea Nobody knows the current through a voltage source between two nodes. So put both nodes in one bag; the source's current stays inside.
:::step Constraint from the source
$V_1 = V_2 + 4$
:::step KCL for the supernode: 6 A enters; the two 2 Ω resistors carry current out
$6 = \dfrac{V_1}{2} + \dfrac{V_2}{2}$
:::step Multiply by 2
$12 = V_1 + V_2$
:::step Put in $V_1 = V_2 + 4$
$12 = V_2 + 4 + V_2 = 2V_2 + 4$
:::step Solve
$2V_2 = 8$, so $V_2 = 4$ V
:::step Then
$V_1 = 4 + 4 = 8$ V
:::step Now $i$, from plain KCL at node 1 alone: 6 A in, $V_1/2$ down, $i$ out through the source
$i = 6 - 8/2 = 6 - 4 = 2$ A (from node 1 to node 2)
:::answer
$\ans{V_1 = 8\ \text{V},\ V_2 = 4\ \text{V},\ i = 2\ \text{A}}$.
Check node 2: 2 A arrives through the source, $V_2/2 = 2$ A leaves through its resistor ✓.
:::remember **Supernode: one KCL + V₁ − V₂ = E.**
```

```watchout
- Inside a supernode, an element **in parallel** with the voltage source (say a resistor straight across it) carries a current that never crosses the boundary. It does not appear in the supernode KCL. Its current is simply $V_s/R$.
- A voltage source **with a series resistor** is just a branch, not a supernode.
- If one end of the source is the reference node, it is not a supernode at all: the other node's voltage is simply known (Case 2).
- Never write KCL at node 1 alone with the source current treated as zero.
```

## Dependent sources

A dependent source (Chapter 1) is a source whose value is set by some other voltage or current in the circuit. The method does not change. Two extra moves:

1. While writing KCL, treat the dependent source as if it were an ordinary source of value, say, $4I$.
2. Then write the **controlling quantity** ($I$ here) in terms of the node voltages, and put it in. This adds no new unknown.

![A current-controlled voltage source 4I, where I is the current in the 2 Ω resistor](fig:ec3-nodal-dep)

```example Nodal with a dependent voltage source
:::given
A 12 V source feeds node X through 2 Ω; $I$ is the current in this 2 Ω, flowing towards X. A 1 A source pushes current up into X. From X, a 3 Ω resistor goes to a dependent source $4I$ (+ at top) whose other end is ground (figure above).
:::find
$\find{I}$ and $V_X$.
:::idea The source is controlled by I, so first say I with node voltages. Then it is ordinary KCL.
:::step Write the controlling current through the node voltage
$I = \dfrac{12 - V_X}{2}$, so $V_X = 12 - 2I$
:::step The top of the dependent source is at $4I$. Current leaving X through 3 Ω
$\dfrac{V_X - 4I}{3}$
:::step KCL at X: current in = current out
$I + 1 = \dfrac{V_X - 4I}{3}$
:::step Multiply by 3
$3I + 3 = V_X - 4I$
:::step Put in $V_X = 12 - 2I$
$3I + 3 = 12 - 2I - 4I$
:::step Collect
$3I + 6I = 12 - 3$, so $9I = 9$
:::step Solve
$I = 1$ A, $\ V_X = 12 - 2\times1 = 10$ V
:::answer
$\ans{I = 1\ \text{A}}$, $V_X = 10$ V.
Check: the 3 Ω carries $(10 - 4)/3 = 2$ A out of X, and $1 + 1 = 2$ A comes in ✓. Forgetting the 1 A source is the usual slip; it gives a wrong $I$.
:::remember **Controller first in terms of node voltages.**
```

### Why the matrix is no longer symmetric

Take a dependent **current** source and watch what happens to the "by inspection" pattern.

```example A dependent current source spoils the symmetry
:::given
6 A into node 1; 2 Ω from node 1 to ground; 2 Ω between nodes 1 and 2; 4 Ω from node 2 to ground; and a dependent current source of $0.125V_1$ that draws current out of node 2 to ground.
:::find
$V_1$, $V_2$, and the matrix form.
:::idea A controlled current source belongs in the KCL like any other. As it follows only V₁, the matrix is no longer the same on both sides of its diagonal.
:::step KCL at node 1: 6 A in
$6 = \dfrac{V_1}{2} + \dfrac{V_1 - V_2}{2}$
:::step Multiply by 2
$12 = 2V_1 - V_2$ ... (i)
:::step KCL at node 2: all leaving, the dependent source included
$\dfrac{V_2 - V_1}{2} + \dfrac{V_2}{4} + 0.125V_1 = 0$
:::step Multiply by 8
$4V_2 - 4V_1 + 2V_2 + V_1 = 0$
:::step Collect
$-3V_1 + 6V_2 = 0$, so $V_1 = 2V_2$
:::step Into (i)
$12 = 4V_2 - V_2 = 3V_2$, so $V_2 = 4$ V, $V_1 = 8$ V
:::step Matrix form (rows before multiplying)
$\begin{bmatrix}1 & -0.5\\ -0.375 & 0.75\end{bmatrix}\begin{bmatrix}V_1\\V_2\end{bmatrix} = \begin{bmatrix}6\\0\end{bmatrix}$
:::answer
$\ans{V_1 = 8\ \text{V},\ V_2 = 4\ \text{V}}$.
The off-diagonal entries are $-0.5$ and $-0.375$: **not equal**. The $0.125V_1$ term moved into row 2 only. So with dependent sources, write plain KCL (or write the matrix for the resistors and then add the dependent terms by hand).
Check node 2: in from node 1: $(8 - 4)/2 = 2$ A; out: $4/4 = 1$ A plus the dependent source's $0.125\times8 = 1$ A ✓.
:::remember **Dependent source: matrix not symmetric.**
```

A typical exam twist asks for the value of a dependent source's gain that makes some voltage zero. The trick: **put the given condition in first**; the circuit then becomes much simpler.

```example Find the gain that makes a node voltage zero
:::given
An 8 V source feeds node $V_x$ through 1 Ω. 2 Ω from $V_x$ to ground; 2 Ω from $V_x$ to node $V_y$; a 1 A source into $V_y$; from $V_y$ a 4 Ω resistor to a dependent source $\beta V_x$ (+ at top) whose other end is ground.
:::find
$\find{\beta}$ that makes $V_y = 0$.
:::idea The result is given (V_y = 0), the gain is asked. Put the zero in first: then every current is quickly known, and the gain comes last.
:::step Put $V_y = 0$ first. KCL at $V_x$: current in through 1 Ω = currents out through the two 2 Ω
$\dfrac{8 - V_x}{1} = \dfrac{V_x}{2} + \dfrac{V_x - 0}{2}$
:::step The right side is $V_x/2 + V_x/2$
$8 - V_x = V_x$
:::step Solve
$V_x = 4$ V
:::step Current into $V_y$ from the 2 Ω: $(4 - 0)/2$; plus the 1 A source
$2 + 1 = 3$ A
:::step All of it must leave through the 4 Ω to the dependent source
$\dfrac{0 - \beta V_x}{4} = 3$
:::step Put $V_x = 4$
$\dfrac{-4\beta}{4} = 3$, so $-\beta = 3$
:::answer
$\ans{\beta = -3}$.
Sense check: to pull 3 A **out** of a node at 0 V, the far end of the 4 Ω must sit **below** zero: $\beta V_x = -12$ V ✓. A sign slip gives $+3$, the usual wrong option.
:::remember **Start from what is given, not from the source.**
```

## Doing it fast without a calculator

- **Clear fractions first.** Multiply each node equation by the LCM of its resistances before collecting terms. (Example 1: multiply by 4.)
- **Look for free unknowns.** Every voltage source tied to the reference fixes a node voltage. Every supernode saves an equation.
- **Use Cramer's rule for two unknowns.** $V_1 = (I_1G_{22} - G_{12}I_2)/\Delta$ with $\Delta = G_{11}G_{22} - G_{12}^2$.
- **Check with one KCL** at a node you did not use, or with power balance.

```remember
- Nodal analysis: unknowns are the $N - 1$ node voltages; write KCL only; KVL is automatic.
- Current leaving node $k$ through $R$ to node $j$: $(V_k - V_j)/R$.
- By inspection: $G_{kk}$ = sum of conductances at node $k$; $G_{kj} = -$(conductance between $k$ and $j$); $I_k$ = source current entering node $k$. Symmetric only without dependent sources.
- Voltage source to reference: node voltage known, one equation fewer.
- Voltage source between two non-reference nodes: supernode = KCL round both nodes + $V_a - V_b = V_s$.
- Dependent source: write it like a normal source, then express its controlling variable in node voltages.
- Nodal suits circuits with many parallel branches and current sources.
```

## How the exam asks it

```remember
- "Number of nodal equations": $(N - 1)$ minus the number of voltage sources (each, to ground or as a supernode, removes one).
- "Find a node voltage or a current" with one or two non-reference nodes: write KCL, clear fractions, solve.
- "Value of a dependent-source gain for a given condition": put the condition in first.
- "Current through a voltage source": find the node voltages first, then KCL at one end of the source.
```

**Typical GATE-style question:** A circuit has 5 nodes (one of them the reference). One voltage source joins a node to the reference and another joins two non-reference nodes. The number of independent nodal equations needed is (A) 4 (B) 3 (C) 2 (D) 1. Answer: (C), $4 - 2 = 2$.
