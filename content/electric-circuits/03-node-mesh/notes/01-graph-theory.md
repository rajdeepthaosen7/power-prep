## Count before you write

In Chapter 2 we solved small circuits by joining resistors in series and parallel. Many circuits cannot be reduced that way (a bridge is the classic example). For those we write Kirchhoff's equations and solve them. Before writing a single equation, a good student asks one question:

**How many equations do I need, and how many of them are really different?**

Too few, and the circuit cannot be solved. Too many, and you waste ten minutes in an exam with no calculator, only to find that one equation was the sum of two others.

The answer does not depend on whether an element is a resistor, a capacitor or a source. It depends only on **how the elements are joined**: which element connects which junction. So in this lesson we throw away everything except the joining pattern. What is left is called the **graph** of the circuit. From the graph alone we will find:

- how many independent **KCL** (current) equations a circuit has, and **why**;
- how many independent **KVL** (voltage) equations it has, and **why**;
- three matrices (incidence, tie-set, cut-set) that write these equations in a tidy, automatic way;
- how many different **trees** a graph has.

Lessons 2 and 3 then use these counts to choose between nodal analysis and mesh analysis.

## From circuit to graph

Take any circuit. Do two things:

1. Replace every element (resistor, inductor, capacitor, source) by a plain line. Each line is a **branch**.
2. Keep every joining point as a dot. Each dot is a **node**.

That drawing is the **graph** of the circuit. Look at the bridge below: five resistors and a source. Its graph has the same four nodes and the same six joins, but no element symbols.

![A bridge circuit (left) and its graph (right): each element becomes one line, each joining point stays a dot](fig:ec3-circuit-to-graph)

A graph can be bent and stretched in any way you like. As long as the same nodes are joined by the same branches, it is the **same graph**. Think of a city's metro map: the stations and the lines between them matter; the exact shape of the drawing does not.

```definition
- **Node:** a point where two or more elements meet. All wire joined together without any element between is **one** node, however long it is drawn.
- **Junction (essential node, principal node):** a node where **three or more** elements meet. A plain corner joining only two elements is not a junction.
- **Branch:** one element (or a series string of elements) between two nodes. In GATE questions every element, sources included, counts as a branch unless the question says otherwise.
- **Graph:** the drawing of nodes and branches only. **Connected graph:** you can walk from any node to any other node along branches.
- **Oriented (directed) graph:** each branch carries an arrow, the reference direction of its current.
- **Planar graph:** it can be drawn on paper with no two branches crossing.
- **Degree of a node:** the number of branches that meet at it.
```

Two small facts follow at once. Each branch has two ends, so when you add up the degrees of all nodes, every branch is counted twice: **sum of degrees = 2B**. And in a **complete graph**, where every pair of $N$ nodes is joined by exactly one branch, the number of branches is the number of pairs, $B = N(N-1)/2$. Our bridge is a complete graph with $N = 4$: $B = 4\times3/2 = 6$ ✓.

```example Counting nodes, junctions and branches
:::given
The bridge circuit in the figure above (five resistors and one voltage source).
:::find
Number of nodes, junctions and branches.
:::idea A node is a point where elements meet, a branch is one element. Count both slowly on the drawing.
:::step Mark every joining point: the left corner, the top, the right corner, the bottom
$N = 4$ nodes
:::step Count elements at each node: node 1 has R1, R4 and the source; node 2 has R1, R2, R3; node 3 has R2, R5 and the source; node 0 has R3, R4, R5
each node has 3 elements, so all 4 are junctions
:::step Count the elements, source included
$B = 5 + 1 = 6$ branches
:::answer
$\ans{N = 4}$ nodes, all 4 of them junctions, and $\ans{B = 6}$ branches.
Sense check: sum of degrees $= 3\times4 = 12 = 2\times6$ ✓. If the drawing had a plain corner in a wire (only two elements meeting), it would be a node but **not** a junction. That is the usual trap in "count the junctions" questions.
:::more **Handshakes:** six handshakes use twelve hands. Each branch has two ends, so the degrees add up to 2B.

**Wrong turns**
- 5 branches: the voltage source forgotten. Some questions say "source with its series resistor is one branch": then count accordingly and say so.
- More nodes: corners counted.

**Two languages:** a **simple** node joins two elements, a **junction** (principal node) three or more. Nodal analysis needs only the junctions: at a simple node the same current just goes on.

**Change one thing:** put a resistor in series with the source: a new simple node: N = 5, B = 7; junctions still 4. Meshes: 7 − 5 + 1 = 3, as before ✓. So such additions do not make the circuit harder.

**In a graph** only the skeleton counts: resistor, coil or source: each is a line. An ideal voltage source is sometimes shorted and a current source opened before drawing the graph: then the numbers become smaller. Read the definition in the question.
:::remember **Check: the degrees add up to twice the branches.**
```

## Trees, twigs and links

Now a key idea. From the graph, pick some branches so that:

- every node is touched (no node is left out),
- everything picked stays in **one connected piece**, and
- there is **no closed loop**.

Such a set of branches is called a **tree**. The name fits: a real tree joins all its leaves to the trunk through branches, and no branch ever grows back into another to make a ring.

![Which of these are trees? Only (a) and (b): (c) has a loop and misses node 3, (d) is in two pieces](fig:ec3-tree-test)

```definition
- **Tree:** a connected sub-graph that touches **all** nodes and has **no closed loop**.
- **Twig (tree branch):** a branch that is in the chosen tree.
- **Link (chord):** a branch that is **not** in the tree.
- **Co-tree:** the set of all links (the "rest" of the graph).
A graph has many trees; any one of them may be used.
```

### Why a tree always has N − 1 twigs

Build a tree one twig at a time and watch the nodes.

- Start at any one node. 1 node is reached, 0 twigs used.
- Add a twig. It must touch the part already built (to stay connected), and its other end must be a **new** node (if both ends were already reached, the twig would close a loop). So every twig brings **exactly one new node**.
- Keep going until all $N$ nodes are reached. The first node came free; each of the other $N - 1$ nodes cost one twig.

![Growing a tree: each new twig brings exactly one new node](fig:ec3-tree-grow)

So **every tree of a connected graph has exactly $N - 1$ twigs**, whatever its shape. The remaining branches are links:

$$\text{links} = B - (N - 1) = B - N + 1$$

Now add **one** link back to the tree. Both its ends are already joined through the tree, so it closes **exactly one** loop: the link plus the tree path between its two ends. Add another link and it closes another loop, which contains its own new link. So each link stands for one loop.

```formula
For a connected graph with $N$ nodes and $B$ branches:
$$\text{Twigs} = N - 1, \qquad \text{Links} = L = B - N + 1$$
```

![The bridge graph, one tree (blue, 3 twigs) and its links (red dashed, 3 links)](fig:ec3-graph)

## How many equations are really independent?

Let us now answer the question we started with, with reasons.

### KCL: only N − 1 node equations are independent

Write KCL at every one of the $N$ nodes, as "sum of currents leaving = 0". Now add all $N$ equations together. Every branch joins two nodes, so its current **leaves one node** (appears with +) and **enters the other** (appears with −). In the grand total every branch current cancels, and you get $0 = 0$.

That means one of the $N$ equations is just the others added up (with a minus sign): it carries no new information. Throw away the equation of one node, the **reference node**, and $N - 1$ equations remain.

Are these $N - 1$ really all different? Use the tree. If you know the current in every link, KCL fixes every twig current: go to a node at a tip of the tree (where only one twig meets), and that twig's current is forced by the links there; then move inwards, one node and one twig at a time. Each of the $N - 1$ equations fixes a different twig current, so none of them can be a copy of the others.

### KVL: only B − N + 1 loop equations are independent

Use the same tree, this time for voltages. The twigs touch every node and form no loop, so there is exactly one path along twigs between any two nodes. The twig voltages can therefore be chosen freely: no KVL equation ties them together, because KVL needs a closed loop and the tree has none.

Now each link joins two nodes that are already connected through the tree. KVL around "link + tree path" **fixes** the link's voltage. There is one such loop per link, and each loop contains a link that no other of these loops has. So these loops give $B - N + 1$ equations that are surely different from one another. Any other loop in the circuit gives an equation that is a combination of these.

### The count checks out

Every branch has one unknown current (once you know its current, the element law, such as $v = iR$, gives its voltage). So we need $B$ equations in all, and indeed

$$\underbrace{(N - 1)}_{\text{KCL}} + \underbrace{(B - N + 1)}_{\text{KVL}} = B$$

```formula
- Independent **node (KCL)** equations $= N - 1$ = number of twigs.
- Independent **loop (KVL)** equations $= B - N + 1$ = number of links.
- In a **planar** graph the number of meshes (windows of the drawing) is also $B - N + 1$.
```

**Why do the windows match?** Draw a planar graph one branch at a time, starting from a single node. A branch that reaches a new node adds a node but no window (it acts like a twig). A branch that joins two nodes already drawn cuts an existing region into two, adding one window (it acts like a link). So windows = links = $B - N + 1$. (This is Euler's formula for flat drawings.) Our bridge graph has 3 windows and $6 - 4 + 1 = 3$ ✓.

```example Branches from nodes and loops
:::given
A graph has $\given{N = 8}$ nodes and $\given{5}$ independent loops.
:::find
$\find{B}$, the number of branches.
:::idea A tree joins all nodes with N − 1 branches. Each branch beyond it closes one loop.
:::step Independent loops = links
$L = B - N + 1$
:::step Put in the numbers
$5 = B - 8 + 1$
:::step Simplify the right side
$5 = B - 7$
:::step Add 7 to both sides
$B = 12$
:::answer
$\ans{B = 12}$ branches.
Check: twigs $= N - 1 = 7$, links $= 5$, total $7 + 5 = 12$ ✓. The usual wrong answer, 13, comes from $B = L + N$, forgetting the "−1".
:::more **Roads between villages:** 8 villages need 7 roads to be connected. Each further road closes a round trip: 5 round trips: 12 roads.

**Wrong turns**
- 13: −1 forgotten.
- 11: −2.
- 40: multiplied.

**Test the formula on something small:** a triangle: N = 3, B = 3: L = 1 ✓. If you ever doubt the +1 or −1, draw a triangle.

**Turned round:** how many nodes has a graph with 12 branches and 5 loops? $N = B - L + 1 = 8$ ✓.

**If the network is in two separate pieces** (joined only by a transformer's magnetic field): L = B − N + 2: one more for each piece.

**Where you meet it:** in GATE as a one-mark number question; in programs that count unknowns; in chemistry the same formula counts rings in a molecule. It is Euler's formula for flat drawings: N − B + windows = 1.
:::remember **L = B − N + 1.**
```

```example Links in a circuit
:::given
The bridge circuit of the first figure: $N = 4$, $B = 6$ (the source counted as a branch).
:::find
Number of twigs, links (chords), node equations and loop equations.
:::idea Twigs are the branches of the tree, links are the rest. Twigs give node equations, links give loop equations.
:::step Twigs
$N - 1 = 4 - 1 = 3$
:::step Links
$B - N + 1 = 6 - 4 + 1 = 3$
:::answer
3 twigs and $\ans{3}$ links; 3 independent KCL equations and 3 independent KVL equations.
Here both counts happen to be 3. Do not mix up the two formulas: with $B = 7$ the links would be 4 while the twigs stay 3.
:::more **The skeleton and the extra bones:** three twigs hold all four nodes together; the three links could be cut without any node falling off.

**Wrong turns**
- Twigs 4, as there are 4 nodes.
- Links = number of windows of a drawing with crossings: only right for flat drawings.

**Why KCL goes with twigs:** cutting **one** twig (with the links that cross) separates the graph into two parts: one cut-set, one KCL. **Why KVL goes with links:** adding one link to the tree closes exactly one loop: one tie-set, one KVL.

**So the least number of unknowns:** either 3 twig voltages (all other voltages follow) or 3 link currents (all other currents follow).

**Change one thing:** the source is an ideal voltage source: one twig voltage is known: only 2 node equations are left. That is the reason for the counting rule at the end of this chapter.
:::remember **Twigs N − 1, links B − N + 1.**
```

## Writing the equations by matrices

For a big network, engineers (and computers) write KCL and KVL as matrices. GATE asks about their **size**, their **entries** and simple facts about them, so we build each one on the bridge graph.

First, put an arrow on each branch (the reference direction of its current), number the branches, and choose a tree. For the matrices we use a different tree from the figure above, a "path" tree $1 - 0 - 2 - 3$, because it shows the general case better.

![The oriented bridge graph used for all three matrices; tree T2 is blue, links are red](fig:ec3-oriented)

### 1. The incidence matrix A (which branch touches which node)

Make a table with one **row per node** and one **column per branch**. Fill each cell with:

- $+1$ if the branch arrow **leaves** that node,
- $-1$ if the branch arrow **enters** that node,
- $0$ if the branch does not touch that node.

For our graph (columns b1 to b6):

| node | b1 | b2 | b3 | b4 | b5 | b6 |
|---|---|---|---|---|---|---|
| 1 | +1 | 0 | 0 | +1 | 0 | +1 |
| 2 | −1 | +1 | +1 | 0 | 0 | 0 |
| 3 | 0 | −1 | 0 | 0 | +1 | −1 |
| 0 | 0 | 0 | −1 | −1 | −1 | 0 |

This full $N\times B$ table is the **complete incidence matrix** $A_a$. Look at any column: a branch leaves one node and enters one node, so every column has exactly one $+1$ and one $-1$, and **every column adds up to zero**. So the four rows add up to a row of zeros: one row is not needed. This is the same "$N$ equations, only $N - 1$ independent" fact, now seen in the table.

Strike out the row of the reference node (node 0). What is left is the **reduced incidence matrix** $A$, of size $(N - 1)\times B$.

Now read one row as an equation. Row 1 says: currents in b1, b4, b6 leave node 1. Multiply each entry by its branch current and add: $I_1 + I_4 + I_6 = 0$. That is exactly KCL at node 1. So all the node equations together are

$$A\,\mathbf I_b = 0$$

where $\mathbf I_b$ is the column of the six branch currents.

### 2. The tie-set matrix B (fundamental loops)
<!-- gate: skip -->

Each link, with the tree path between its ends, makes one loop called a **fundamental loop** or **tie-set**. Give each loop the direction of its own link. Make one **row per link (loop)** and one **column per branch**:

- $+1$ if the branch is in the loop and its arrow **agrees** with the loop direction,
- $-1$ if it is in the loop and points **against** it,
- $0$ if it is not in the loop.

![The three fundamental loops of tree T2: each is one link (red) plus the tree path between its ends (blue)](fig:ec3-tiesets)

Take the loop of link b1. Go along b1 from node 1 to node 2. The tree path back from 2 to 1 is $2 \to 0 \to 1$: along b3 (which points $2\to0$, so it agrees: $+1$), then along b4 backwards (b4 points $1\to0$ but we walk $0\to1$: $-1$). Row: $+1, 0, +1, -1, 0, 0$. The other two loops are found the same way (see the figure).

Read the row as KVL: $V_1 + V_3 - V_4 = 0$, that is, "voltage of b1 plus voltage of b3 equals voltage of b4". That must be true: going from node 1 to node 0 directly (b4) or through node 2 (b1 then b3) gives the same voltage. So

$$B\,\mathbf V_b = 0$$

(Books use the letter $B$ both for this matrix and for the number of branches. The sentence always tells you which one is meant.)

The tie-set matrix is $(B - N + 1)\times B$ (one row per link). Notice also: in the **link columns** (b1, b5, b6) each row has a single $+1$ in its own link and $0$ in the others, because each fundamental loop contains only its own link.

**Branch currents from loop currents.** Imagine a current flowing round each fundamental loop ($I_{L1}$, $I_{L5}$, $I_{L6}$). Every branch current is then a sum of these loop currents, and the same matrix, read column by column, gives it: $\mathbf I_b = B^{T}\mathbf I_L$ ($B^T$ is the matrix turned on its side). For example, column b4 has $-1$ in loops b1 and b6, so $I_4 = -I_{L1} - I_{L6}$. This is the idea behind mesh analysis in lesson 3.

### 3. The cut-set matrix Q (fundamental cut-sets)
<!-- gate: skip -->

Remove **one twig** from the tree. The tree falls into two groups of nodes. The branches that run between the two groups form a **cut-set**: cut them all and the graph falls into two pieces. The cut-set made by removing one twig contains that twig and some links, but no other twig. It is called a **fundamental cut-set**, and it takes the direction of its twig.

![The three fundamental cut-sets of tree T2: remove one twig, and the cut-set is every branch joining the two groups of nodes](fig:ec3-cutsets)

Make one **row per twig** and one **column per branch**: $+1$ if the branch crosses the cut in the same direction as the twig, $-1$ if the opposite way, $0$ if it does not cross. For twig b3 ($2\to0$), the two groups are $\{2, 3\}$ and $\{1, 0\}$, and "positive" means from $\{2,3\}$ to $\{1,0\}$. Branches b3 and b5 go that way ($+1$); b1 and b6 come the other way ($-1$). Row: $-1, 0, +1, 0, +1, -1$.

Read it: $-I_1 + I_3 + I_5 - I_6 = 0$, i.e. the total current flowing from the group $\{2,3\}$ to the group $\{1,0\}$ is zero. That is **KCL for a closed surface** (Chapter 2) drawn round one group. So

$$Q\,\mathbf I_b = 0$$

The cut-set matrix is $(N - 1)\times B$ (one row per twig). In the twig columns each row has a single $+1$ (its own twig). And a cut-set that circles just one node is simply that node's KCL: twig b4's row, $+1, 0, 0, +1, 0, +1$, is the same as row 1 of $A$.

```formula
| Matrix | One row per | Size | Equation | Identity part sits in |
|---|---|---|---|---|
| Reduced incidence $A$ | node except reference | $(N - 1)\times B$ | KCL: $A\,\mathbf I_b = 0$ | (none in general) |
| Tie-set $B$ | link (fundamental loop) | $(B - N + 1)\times B$ | KVL: $B\,\mathbf V_b = 0$ | link columns |
| Cut-set $Q$ | twig (fundamental cut-set) | $(N - 1)\times B$ | KCL: $Q\,\mathbf I_b = 0$ | twig columns |

Rank of $A$ and of $Q$ $= N - 1$; rank of $B$ $= B - N + 1$. All entries are $+1$, $-1$ or $0$.
```

One more fact links the last two. A loop that crosses a cut-set going out must cross it again coming back, and the two crossings carry opposite signs, so they cancel: $Q\,B^T = 0$. Check one pair from the figures, the cut of b3 with the loop of b1: $(-1)(+1) + (+1)(+1) = 0$ ✓.

```example Sizes of the matrices
:::given
A connected graph has $\given{N = 4}$ nodes and $\given{B = 7}$ branches.
:::find
The size of the reduced incidence matrix, the tie-set matrix and the cut-set matrix.
:::idea Each matrix has a column for every branch. Its rows are nodes (without the reference), links or twigs.
:::step Rows of A: nodes minus the reference
$N - 1 = 3$, so $A$ is $3\times7$
:::step Rows of the tie-set matrix: links
$B - N + 1 = 7 - 4 + 1 = 4$, so it is $4\times7$
:::step Rows of the cut-set matrix: twigs
$N - 1 = 3$, so $Q$ is $3\times7$
:::answer
$A$: $\ans{3\times7}$; tie-set: $\ans{4\times7}$; cut-set: $\ans{3\times7}$.
Check: $3 + 4 = 7$ = number of branches, as it must be (twigs + links = branches).
:::more **Reading the names:** incidence = "which branch touches which node"; tie-set = "which branch lies in which loop"; cut-set = "which branch crosses which cut".

**Wrong turns**
- 4 × 7 for A: that is the **complete** incidence matrix; the reduced one has one row less, because the rows add up to zero.
- Tie-set and cut-set exchanged.

**Rank:** A: 3, tie-set: 4, cut-set: 3: all full. Complete incidence matrix: also only 3 = N − 1: a favourite one-mark question.

**What stands inside?** Only +1, −1, 0. In A each column has at most two entries: +1 where the branch leaves, −1 where it arrives.

**What can one do with it?** $A\,i = 0$ is KCL; $B\,v = 0$ is KVL; and $A\,B^T = 0$ (with the same order of branches): asked in GATE as an orthogonality statement. The node matrix is $Y = A\,Y_b\,A^T$: exactly how load-flow programs build the Y-bus.
:::remember **A and cut-set: N − 1 rows. Tie-set: links.**
```

## How many trees does a graph have?
<!-- gate: skip -->

Sometimes GATE asks for the number of possible trees. Here are three ways, from simplest to most general.

**1. List them (small graphs).** A tree has $N - 1$ twigs. List every way of choosing $N - 1$ branches, then strike out the choices that contain a loop.

**2. A matrix shortcut (any graph).** Multiply the reduced incidence matrix by its own transpose. The result $AA^T$ has a simple pattern: on the diagonal, the **degree** of each node; off the diagonal, **minus the number of branches** joining that pair of nodes. Then

$$\text{number of trees} = \det\left(AA^{T}\right)$$

The proof (the "matrix-tree theorem") is beyond GATE level. Use the result, and check it on a small graph, as below, to trust it.

**3. Complete graph.** When every pair of $N$ nodes is joined by one branch, the count has a closed form (Cayley's formula): $N^{N-2}$. Check it on a triangle ($N = 3$): its trees are any two of its three sides, so 3 trees, and $3^{3-2} = 3$ ✓.

```example Trees of a triangle with a doubled side
:::given
Three nodes 1, 2, 3. Nodes 1 and 2 are joined by **two** branches (a and b); branch c joins 2 and 3; branch d joins 3 and 1. So $N = 3$, $B = 4$.
:::find
The number of trees, by listing and by $\det(AA^T)$.
:::idea A tree must join all three nodes without a loop. With so few branches just list the pairs and drop the one that makes a loop.
:::step Each tree has $N - 1 = 2$ twigs. Ways to choose 2 branches out of 4
$\dfrac{4\times3}{2} = 6$
:::step Which pair makes a loop? Only a with b (both join 1 and 2)
$6 - 1 = 5$ trees
:::step Matrix way: take node 3 as reference. Degree of node 1 (a, b, d) and of node 2 (a, b, c)
$3$ and $3$
:::step Branches between nodes 1 and 2
$2$, so the off-diagonal entry is $-2$
:::step $AA^T = \begin{bmatrix}3 & -2\\ -2 & 3\end{bmatrix}$; its determinant
$3\times3 - (-2)\times(-2) = 9 - 4 = 5$
:::answer
$\ans{5}$ trees, by both methods ✓.
:::more **Three villages, two of them with two roads between them:** keep just two roads so that all are connected. Five ways.

**List:** ac, ad, bc, bd, cd ✓ (ab is the bad one).

**Wrong turns**
- 6: the loop pair not taken out.
- 3: as for a simple triangle: the doubled side counted once.
- Off-diagonal −1 instead of −2: 9 − 1 = 8.

**A second counting way:** trees of the triangle, each with its number of choices: side 1-2 (2 ways) with c, with d: 4; c with d: 1: together 5 ✓. This works whenever only some sides are doubled.

**Why does the determinant count trees?** With all branches of 1 S the node matrix is $AA^T$. Its determinant is the sum over all trees of the product of their conductances: with 1 S each tree gives 1. So with real conductances the same sum is the Δ in Cramer's rule: here $G_aG_c + G_aG_d + G_bG_c + G_bG_d + G_cG_d$.
:::remember **Number of trees = det(AAᵀ).**
```

```example Trees of the bridge graph
:::given
The bridge graph: 4 nodes, every pair joined by one branch (a complete graph).
:::find
The number of trees.
:::idea If every node is joined to every other, there is a ready formula.
:::step Complete graph formula $N^{N-2}$
$4^{4-2} = 4^2 = 16$
:::step Check by the matrix: every node has degree 3, every pair has one branch between them
$AA^T = \begin{bmatrix}3 & -1 & -1\\ -1 & 3 & -1\\ -1 & -1 & 3\end{bmatrix}$
:::step Expand along the first row: $3(3\times3 - 1) - (-1)(-3 - 1) + (-1)(1 + 3)$
$3\times8 - 4 - 4$
:::step Add
$24 - 8 = 16$
:::answer
$\ans{16}$ trees. The two trees drawn in this lesson, the "star" round node 2 and the "path" $1 - 0 - 2 - 3$, are two of these 16.
:::more **Four villages, each joined to each:** $4^2$: 16 ways to keep only three roads.

**Sorted:** 4 stars (one node joined to all others) and 12 paths (4 × 3 × 2 × 1 ÷ 2): 16 ✓. A nice way to remember that nothing is missing.

**Wrong turns**
- $\binom63 = 20$: all choices of 3 branches: 4 of them are triangles that leave one node out: 20 − 4 = 16 ✓: a third way!
- $N^N$ or $2^N$ = 16: the second is right by chance.

**Table**

| complete graph | branches | trees |
|---|---|---|
| 3 nodes | 3 | 3 |
| 4 nodes | 6 | 16 |
| 5 nodes | 10 | 125 |

**When the graph is not complete:** the formula is not allowed: use $\det(AA^T)$ or count choices minus loops. One branch taken from the 4-node graph: 8 trees (by symmetry each branch lies in half of the 16: $16\times\frac36 = 8$ use it).
:::remember **Complete graph: N^(N−2). Four nodes: 16.**
```

Two more quick counts, by reasoning alone: a single closed ring of $B$ branches has $B$ trees (remove any one branch and the rest is a tree), and two nodes joined by $k$ parallel branches have $k$ trees (keep any one of them).

```remember
- Tree: connected, touches all $N$ nodes, no loop. Twigs $= N - 1$; links (chords) $= B - N + 1$.
- Independent KCL equations $= N - 1$; independent KVL equations $= B - N + 1$ = links = meshes of a planar graph.
- Junction = node with three or more elements; a two-element corner is not one.
- Sum of degrees $= 2B$. Complete graph: $B = N(N-1)/2$ branches and $N^{N-2}$ trees.
- Number of trees of any graph $= \det(AA^T)$.
- $A$: $(N - 1)\times B$; tie-set: $(B - N + 1)\times B$; cut-set: $(N - 1)\times B$.
```

## Which method needs fewer equations?

The counts above already tell you how much work each method of the next two lessons will be:

- **Nodal analysis** (lesson 2) takes the $N - 1$ node voltages as unknowns: $N - 1$ equations.
- **Mesh analysis** (lesson 3) takes the $B - N + 1$ mesh currents as unknowns: $B - N + 1$ equations. It needs a planar circuit.

Sources make the work even smaller. A voltage source between a node and the reference **fixes** that node's voltage, so one node unknown disappears. A current source in a branch that belongs to only one mesh **fixes** that mesh current, so one mesh unknown disappears. Choose the method with **fewer** equations left. Lesson 3 practises this choice.

```watchout
- Twigs are $N - 1$; links are $B - N + 1$. Do not swap them.
- In "count the junctions" questions, all wire with no element between is one node, and corners joining just two elements do not count.
- Mesh analysis (windows) needs a planar circuit. The tie-set (fundamental loop) method works for any graph.
- The number of trees of a complete graph is $N^{N-2}$, not $N^{N-1}$ or $2^N$.
```

## How the exam asks it

```remember
- "Number of links / chords / independent loops / mesh equations": $B - N + 1$.
- "Number of twigs / tree branches / node equations": $N - 1$.
- "Size of the reduced incidence or cut-set matrix": $(N - 1)\times B$; "of the tie-set matrix": $(B - N + 1)\times B$.
- "Number of trees of a complete graph with $n$ nodes": $n^{n-2}$; of any graph: $\det(AA^T)$.
- "Number of junctions": count only the nodes where three or more elements meet.
```

**Typical GATE-style question:** A connected graph has 6 nodes and 10 branches. The number of links is (A) 4 (B) 5 (C) 6 (D) 16. Answer: (B), $10 - 6 + 1 = 5$.
