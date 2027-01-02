## Why we choose mesh currents as the unknowns

Nodal analysis (lesson 2) made the node voltages the unknowns and wrote KCL. Mesh analysis does the opposite: it makes **currents** the unknowns and writes **KVL**. Each idea is the mirror image of the other, and it pays to see why both work.

Look at a flat (planar) circuit drawing. It is made of **windows**, the small closed openings with no wire inside them. Each window is a **mesh**. Now imagine that each window has its own **conveyor belt** running round its edge, always clockwise. The speed of the belt is the **mesh current**.

- A branch on the **outer edge** belongs to only one window, so only one belt runs through it. Its current **is** that mesh current.
- A branch **shared** by two windows has two belts running through it, in **opposite** directions (both are clockwise in their own window, so in the shared branch one goes down while the other goes up). The real current is the **difference** of the two mesh currents.

![Two meshes with clockwise mesh currents I1 and I2; the shared 3 Ω carries the difference I1 − I2](fig:ec3-mesh-belts)

Two pleasant surprises come with this choice, just as in nodal analysis.

**1. KCL takes care of itself.** At any node, each mesh current that comes in along one branch goes out along another branch of the same window. Every belt that enters a junction also leaves it. So every KCL equation is satisfied automatically, whatever the mesh currents are.

**2. Only B − N + 1 equations are needed.** Only KVL is left to write. From lesson 1, a planar circuit has exactly $B - N + 1$ meshes, and that is also the number of independent KVL equations. One unknown per mesh, one equation per mesh.

```definition
- **Mesh:** a loop of a planar circuit with no other branch inside it (a "window" of the drawing).
- **Mesh current** $I_k$ (ampere): an imaginary current flowing round the edge of mesh $k$, taken **clockwise** for every mesh.
- **Branch current:** on an outer branch, the mesh current itself; on a branch shared by meshes $j$ and $k$, the **difference** $I_j - I_k$ (in the direction of $I_j$).
- **Mesh analysis:** take the $B - N + 1$ mesh currents as unknowns and write **KVL** round each mesh. It works only for **planar** circuits.
```

## Writing KVL round a mesh, step by step

Walk round mesh $k$ in the direction of its own current $I_k$ (clockwise). Use the walking rule of Chapter 2: **sum of voltage drops = sum of voltage rises**.

- **A resistor on the edge of mesh $k$ only:** its current, in your walking direction, is $I_k$, so the drop is $R\,I_k$.
- **A resistor shared with mesh $j$:** in your walking direction its current is $I_k - I_j$ (your belt forward, the neighbour's belt backward). The drop is $R(I_k - I_j)$.
- **A voltage source:** walking from its − to its + terminal is a **rise** (put it on the rise side); from + to − is a drop.

```formula
**Mesh analysis, the steps**
1. Check the circuit is planar. Mark a clockwise current $I_1, I_2, \dots$ in every window.
2. Round each mesh $k$: $\displaystyle\sum R_{\text{own}}\,I_k + \sum R_{\text{shared}}(I_k - I_j) = \sum(\text{source rises met while walking with } I_k)$
3. Solve the $B - N + 1$ equations. A shared branch carries the difference of its two mesh currents.
```

```example Two meshes
:::given
Mesh 1: a 10 V source (+ at top), 2 Ω, and the shared 3 Ω. Mesh 2: the shared 3 Ω and 6 Ω (figure above).
:::find
The mesh currents $\find{I_1}$ and $\find{I_2}$.
:::idea Imagine a current circling in each window. In the shared resistor both flow, against each other, so the difference counts.
:::step Mesh 1: walking clockwise, up through the source (− to +) is a rise of 10 V; drops in 2 Ω and in the shared 3 Ω
$10 = 2I_1 + 3(I_1 - I_2)$
:::step Open the bracket
$10 = 2I_1 + 3I_1 - 3I_2$
:::step Collect
$5I_1 - 3I_2 = 10$ ... (i)
:::step Mesh 2: no source; drops in the shared 3 Ω and in 6 Ω
$0 = 3(I_2 - I_1) + 6I_2$
:::step Collect
$-3I_1 + 9I_2 = 0$, so $I_1 = 3I_2$
:::step Put into (i)
$5\times3I_2 - 3I_2 = 10$
:::step Collect
$15I_2 - 3I_2 = 12I_2 = 10$
:::step Solve
$I_2 = 10/12 = 0.833$ A
:::step Then
$I_1 = 3\times0.833 = 2.5$ A
:::answer
$\ans{I_1 = 2.5\ \text{A}}$, $\ans{I_2 = 0.833\ \text{A}}$. The 3 Ω carries $I_1 - I_2 = 1.667$ A downwards.
Check by reduction: the source sees $2 + (3\parallel6) = 2 + 2 = 4$ Ω, so $10/4 = 2.5$ A ✓. Also $3\times1.667 = 5$ V $= 6\times0.833$ ✓ (the 3 Ω and 6 Ω are in parallel).
:::more **Two roundabouts that share one street:** on the shared street cars of both go in opposite directions: only the difference counts.

**Wrong turns**
- $3(I_1 + I_2)$: only if one mesh current is drawn anticlockwise.
- $3(I_1 - I_2)$ in both meshes: in the second mesh it is $3(I_2 - I_1)$: "my own current first" in each mesh.
- Giving $I_1 = 2.5$ as the current of the 3 Ω.

**By inspection:** $\begin{bmatrix}5 & -3 \\ -3 & 9\end{bmatrix}$, right side (10, 0): Δ = 45 − 9 = 36: $I_1 = 90/36 = 2.5$, $I_2 = 30/36 = 0.833$ ✓.

**Are mesh currents real?** Only on the outer branches: there an ammeter shows them. Inside, the meter shows differences.

**Power:** 10 × 2.5 = 25 W; $2.5^2\times2 + 1.667^2\times3 + 0.833^2\times6 = 12.5 + 8.33 + 4.17$ ✓.

**Change one thing:** 3 Ω → 0: mesh 2 gets nothing: I₂ = 0, I₁ = 5 A ✓ from the same equations.
:::remember **Own R · I minus shared R · neighbour's I.**
```

## The "by inspection" method: the resistance matrix

Collect the terms of the mesh equation just as we did for nodes. Round mesh $k$:

- every resistor on mesh $k$, shared or not, multiplies $I_k$ (with +);
- every resistor shared with mesh $j$ also multiplies $I_j$ (with −, because the neighbour's clockwise current runs backwards through it).

So each equation has the shape

$$\big(\text{sum of all } R \text{ round mesh } k\big)I_k \;-\; \big(R \text{ shared with mesh } j\big)I_j \;-\;\dots \;=\; \text{source rises in mesh } k$$

```formula
**Mesh equations by inspection** (all mesh currents clockwise, independent sources only):
- $R_{kk}$ (**self-resistance**) $=$ sum of **all** resistances round mesh $k$. Always positive.
- $R_{kj}$ (**mutual resistance**) $= -$(resistance **shared** by meshes $k$ and $j$). Zero if they share nothing.
- $V_k$ $=$ algebraic sum of source voltages round mesh $k$: $+$ if the source pushes **with** $I_k$ (you walk from − to +), $-$ if against.
$$[R][I] = [V], \qquad R_{kj} = R_{jk}\ \text{(symmetric)}$$
```

**Why symmetric?** The resistor shared by meshes $k$ and $j$ shows up as $-R$ times $I_j$ in mesh $k$'s equation and as $-R$ times $I_k$ in mesh $j$'s equation: the same number. As with nodes, a **dependent** source breaks this.

For the two-mesh example: $R_{11} = 2 + 3 = 5$, $R_{22} = 3 + 6 = 9$, $R_{12} = -3$, $V_1 = 10$, $V_2 = 0$. That is $5I_1 - 3I_2 = 10$ and $-3I_1 + 9I_2 = 0$, exactly what we wrote by walking ✓.

![Three meshes: the 12 V source helps I1; the 2 V source (+ at the bottom of the right branch) helps I3](fig:ec3-mesh-3)

```example Three meshes by inspection
:::given
Mesh 1: 12 V (+ at top) on the left, 2 Ω on top, shared 2 Ω with mesh 2. Mesh 2: 1 Ω on top, shared 2 Ω with mesh 3. Mesh 3: right branch with 4 Ω and a 2 V source whose + is at the bottom (figure above).
:::find
$I_1$, $I_2$, $I_3$.
:::idea Three windows, three circling currents. The table can be read off: own resistances plus, shared ones minus, sources as a rise when walking clockwise.
:::step Self-resistances: mesh 1 (2 + 2), mesh 2 (2 + 1 + 2), mesh 3 (2 + 4)
$R_{11} = 4,\ R_{22} = 5,\ R_{33} = 6$ Ω
:::step Mutual: meshes 1-2 share 2 Ω, meshes 2-3 share 2 Ω, meshes 1-3 share nothing
$R_{12} = R_{23} = -2,\ R_{13} = 0$
:::step Sources: walking clockwise in mesh 1, up through the 12 V from − to +
$V_1 = +12$
:::step In mesh 3, walking clockwise goes **down** the right branch, from the 2 V source's − (top) to its + (bottom): a rise
$V_3 = +2$, and $V_2 = 0$
:::step Write the rows
$4I_1 - 2I_2 = 12;\quad -2I_1 + 5I_2 - 2I_3 = 0;\quad -2I_2 + 6I_3 = 2$
:::step Halve rows 1 and 3
$2I_1 - I_2 = 6;\quad -I_2 + 3I_3 = 1$
:::step From these
$I_1 = \dfrac{6 + I_2}{2},\quad I_3 = \dfrac{1 + I_2}{3}$
:::step Put both into row 2
$-(6 + I_2) + 5I_2 - \dfrac{2(1 + I_2)}{3} = 0$
:::step Multiply by 3
$-18 - 3I_2 + 15I_2 - 2 - 2I_2 = 0$
:::step Collect
$10I_2 = 20$, so $I_2 = 2$ A
:::step Back-substitute
$I_1 = 8/2 = 4$ A, $\quad I_3 = 3/3 = 1$ A
:::answer
$\ans{I_1 = 4\ \text{A},\ I_2 = 2\ \text{A},\ I_3 = 1\ \text{A}}$.
Check mesh 1 by walking: drops $2\times4 = 8$ V and $2\times(4 - 2) = 4$ V; $8 + 4 = 12$ V = the source ✓.
Check mesh 3: shared 2 Ω carries $I_3 - I_2 = -1$ A, a drop of $-2$ V; 4 Ω drops $4$ V; total $2$ V = the source rise ✓.
:::more **Three neighbours in a row:** the outer two do not touch: a zero in the corner of the table.

**Wrong turns**
- Sign of the 2 V source: −2: then other numbers. Rule: walking clockwise, **leaving** through + means a rise: plus on the right side.
- $R_{22} = 4$: only the two shared ones counted, the 1 Ω forgotten: it is 5.
- All sources plus.

**A shorter way for a chain:** from the right: mesh 3: $I_3 = \dfrac{1 + I_2}{3}$; put into mesh 2, then into mesh 1: always one unknown less: like folding a ladder.

**Power check:** 12 × 4 + 2 × 1 = 50 W; resistors: 2·16 + 2·(4 − 2)² + 1·4 + 2·(2 − 1)² + 4·1 = 32 + 8 + 4 + 2 + 4 = 50 ✓.

**For ac** just write Z instead of R: the same table. **With mutual inductance** extra terms ±jωM come beside the diagonal: then inspection needs care with the dots.
:::remember **R matrix: like the G matrix, with ohms.**
```

## Current sources in mesh analysis

A voltage source fits mesh analysis perfectly: its voltage goes straight into KVL. A current source is awkward, because it fixes a **current**, and the **voltage across** an ideal current source can be anything the rest of the circuit demands (Chapter 1). This is the exact mirror of the voltage-source problem in nodal analysis. Again there are cases.

**Case 1: a current source on an outer branch (in one mesh only).** Only one belt runs through it, so that mesh current is **known**: $I_k = \pm I_s$ (+ if the source arrow points the same way as the clockwise $I_k$). One unknown is gone. Do **not** write KVL for that mesh (it would bring in the unknown voltage of the source).

```example A mesh current fixed by a source
:::given
The two-mesh circuit of the first figure, but the 6 Ω on the right is replaced by a 1 A current source pointing **down** (the same way as the clockwise $I_2$ on that side).
:::find
$I_1$.
:::idea A current source on the outer edge says what its window current is. One unknown less.
:::step Mesh 2 has the source on its outer edge
$I_2 = 1$ A (no equation needed)
:::step KVL round mesh 1
$10 = 2I_1 + 3(I_1 - 1)$
:::step Open and collect
$10 = 5I_1 - 3$
:::step Solve
$5I_1 = 13$, so $I_1 = 2.6$ A
:::answer
$\ans{I_1 = 2.6\ \text{A}}$, from **one** equation. The shared 3 Ω carries $2.6 - 1 = 1.6$ A.
:::more **A conveyor belt on the outer edge:** it moves 1 A, whatever happens: so the roundabout on this side is fixed.

**Wrong turns**
- KVL round mesh 2: the voltage of the current source is unknown: do not write it.
- $I_2 = -1$: if the source pointed up: then $10 = 2I_1 + 3(I_1 + 1)$: 1.4 A.

**By nodal:** $\dfrac{V - 10}{2} + \dfrac V3 + 1 = 0$: 5V = 24: V = 4.8 V; $I_1 = 5.2/2 = 2.6$ ✓: also one equation.

**Voltage across the source afterwards:** 4.8 V, the same as over the 3 Ω. Power: 1 A flows from + to − through it: it **takes** 4.8 W. So a current source may be a load, like a battery being charged.

**A resistor in series with the current source** (say 6 Ω kept): $I_1$ does not change; only the voltage of the source: 4.8 − 6 = −1.2 V: now it gives 1.2 W.

**Counting rule:** every current source saves the mesh method one equation.
:::remember **I source on the edge: mesh current known.**
```

**Case 2: a current source shared by two meshes.** This needs the mirror of the supernode: the **supermesh**.

## The supermesh: why and how

In the circuit below, a 2 A source sits in the branch shared by meshes 1 and 2. Try writing KVL round mesh 1: you must include the voltage across the current source, call it $v$, and $v$ is a **new unknown**. KVL round mesh 2 contains the same $v$.

![A current source shared by two meshes; the supermesh is the outer loop that goes round both meshes and leaves out the source's branch](fig:ec3-supermesh)

**The trick.** Walking clockwise, mesh 1 goes **down** through the shared branch and mesh 2 goes **up** through it. So $v$ appears in the two equations with **opposite signs**. **Add** the two KVL equations and $v$ cancels. What is left is KVL round the **outer** loop, the path round both meshes that never passes through the current source. That big loop is the **supermesh**.

So we need two equations for the two unknowns:
1. **KVL round the supermesh** (the outer boundary of both meshes, with each mesh current used in its own part of the path).
2. **The source equation:** the current source fixes the **difference** of the two mesh currents in its branch.

Think of two roundabouts that share one stretch of road, with a traffic officer on that stretch who lets through exactly 2 cars a minute. You do not know how hard the officer is working (the voltage $v$), but you do know the difference of the two flows on that stretch, and the outer ring road still has to obey the usual rule.

```formula
**Supermesh** (current source $I_s$ shared by meshes $a$ and $b$):
1. KVL round the outer loop of meshes $a$ and $b$, leaving out the source's branch.
2. Constraint: (mesh current along the source arrow) $-$ (the other mesh current) $= I_s$.
The source voltage does not appear. Each current source removes one KVL equation.
```

```example A supermesh
:::given
Mesh 1: 20 V (+ at top) on the left and 2 Ω on top. The shared middle branch is a 2 A source pointing **up**. Mesh 2: 3 Ω on top and 1 Ω on the right (figure above).
:::find
$I_1$, $I_2$ and the voltage $v$ across the current source.
:::idea Nobody knows the voltage of a current source that is shared by two windows. So walk round the outside of both, where it does not stand.
:::step In the middle branch, clockwise $I_2$ goes up and clockwise $I_1$ goes down. The source pushes 2 A up
$I_2 - I_1 = 2$
:::step KVL round the outside: up through the 20 V (a rise), drops in 2 Ω (carrying $I_1$), 3 Ω and 1 Ω (carrying $I_2$)
$20 = 2I_1 + 3I_2 + 1\times I_2$
:::step Collect
$20 = 2I_1 + 4I_2$
:::step Put in $I_2 = I_1 + 2$
$20 = 2I_1 + 4I_1 + 8$
:::step Collect
$6I_1 = 12$, so $I_1 = 2$ A
:::step Then
$I_2 = 2 + 2 = 4$ A
:::step Now $v$ (top of the source relative to bottom), from the right-hand path: 3 Ω and 1 Ω carry 4 A
$v = (3 + 1)\times4 = 16$ V
:::answer
$\ans{I_1 = 2\ \text{A},\ I_2 = 4\ \text{A}}$, $v = 16$ V.
Check from the left-hand path: $20 - 2\times2 = 16$ V ✓ (both paths from the bottom wire to the top of the source must give the same voltage).
:::more **Two gardens with a common fence of unknown height:** walk round both together: the fence does not come into it.

**Wrong turns**
- A term "2 × something" for the current source in KVL.
- $I_1 - I_2 = 2$: the arrow points **up**: against $I_1$: gives $20 = 6I_2 + 4$: 2.67 and 4.67 A.
- Only the outer KVL without the source's rule: two unknowns, one equation.

**By nodal in one line:** top middle node v: $\dfrac{v - 20}{2} + \dfrac v4 = 2$: 3v = 48: v = 16 ✓. A supermesh always means: nodal is probably shorter.

**Power:** 20 V × 2 A = 40 W; source 2 A × 16 V = 32 W: total 72. Resistors: 8 + 16 × 4 = 72 ✓.

**The mirror image:** supermesh ↔ supernode; current source between meshes ↔ voltage source between nodes; $I_2 - I_1 = 2$ ↔ $V_1 - V_2 = E$. If you know one, you know both: this is called duality.
:::remember **Supermesh: one KVL outside + the source's own rule.**
```

```watchout
- In a supermesh, write KVL round the **outer** loop only. Do not also write the separate KVL of mesh 1 or mesh 2 (each contains the unknown $v$).
- An element **in series** with the current source (inside the shared branch) does not appear in the supermesh KVL: the loop never passes through that branch.
- Get the constraint's sign from the picture: which mesh current runs **along** the source arrow in that branch?
```

## Dependent sources

The two moves are the same as in nodal analysis: treat the dependent source like an ordinary one while writing KVL, then write its controlling quantity in terms of the mesh currents.

![A dependent voltage source 2Ix, where Ix is the current down the shared 2 Ω](fig:ec3-mesh-dep)

```example Mesh with a dependent voltage source
:::given
Mesh 1: 12 V (+ at top) and 2 Ω on top. Shared: 2 Ω, with $I_x$ its current downwards. Mesh 2: 1 Ω on top and, on the right, a dependent source $2I_x$ with its **+ at the bottom** (figure above).
:::find
$I_1$, $I_2$ and $I_x$.
:::idea The controller $I_x$ is the difference of the two window currents. Write that first; then only two unknowns are left.
:::step The controlling current in mesh currents: down the shared branch, $I_1$ goes down and $I_2$ goes up
$I_x = I_1 - I_2$
:::step Mesh 1
$12 = 2I_1 + 2(I_1 - I_2)$
:::step Collect and halve
$4I_1 - 2I_2 = 12$, so $2I_1 - I_2 = 6$ ... (i)
:::step Mesh 2, walking clockwise: drop in 1 Ω, then down the right branch from − to + of the dependent source (a rise of $2I_x$), then up the shared 2 Ω
$1\times I_2 + 2(I_2 - I_1) = 2I_x$
:::step Put in $I_x = I_1 - I_2$
$I_2 + 2I_2 - 2I_1 = 2I_1 - 2I_2$
:::step Collect all terms on the left
$5I_2 - 4I_1 = 0$, so $I_2 = 0.8I_1$
:::step Into (i)
$2I_1 - 0.8I_1 = 1.2I_1 = 6$
:::step Solve
$I_1 = 5$ A, $\ I_2 = 0.8\times5 = 4$ A
:::step The controlling current
$I_x = 5 - 4 = 1$ A, so the dependent source is $2$ V
:::answer
$\ans{I_1 = 5\ \text{A},\ I_2 = 4\ \text{A},\ I_x = 1\ \text{A}}$.
Check mesh 2: drops $1\times4 + 2\times(4 - 5) = 4 - 2 = 2$ V = rise of the 2 V dependent source ✓.
In matrix form the rows are $4I_1 - 2I_2 = 12$ and $-4I_1 + 5I_2 = 0$: the off-diagonal entries $-2$ and $-4$ are **not equal**, because the dependent source added $-2I_1$ and $+2I_2$ to row 2 only.
:::more **The boss sits in the shared street:** so what he reports is a difference: $I_1 - I_2$.

**Wrong turns**
- Dependent source with + at the top: then a drop: $3I_2 - 2I_1 = -2I_1 + 2I_2$: $I_2 = 0$: quite another answer. So read the drawing twice.
- $I_x = I_1 + I_2$.
- $2I_x$ taken as 2 A.

**By nodal:** middle top node V: $I_x = V/2$; $\dfrac{V - 12}{2} + \dfrac V2 + \dfrac{V + 2I_x}{1} = 0$: with $2I_x = V$: $V - 6 + 2V = 0$: V = 2 V ✓: $I_x = 1$: one equation instead of two.

**Power:** 12 × 5 = 60 W given; dependent source: 4 A × 2 V = 8 W given; resistors: 50 + 2 + 16 = 68 ✓.

**Rule for dependent sources in both methods:** first sentence of your solution: the controller in terms of the unknowns. After it, they behave like ordinary sources.
:::remember **Controller first in terms of mesh currents.**
```

## Nodal or mesh? Count the equations first

Both methods give the same answers; the only question is **which is less work**. From lesson 1, and from what sources do in each method:

```formula
$$\text{Nodal equations} = (N - 1) - (\text{number of voltage sources})$$
$$\text{Mesh equations} = (B - N + 1) - (\text{number of current sources})$$
Count every element, sources included, as a branch. Each voltage source fixes a node voltage or forms a supernode; each current source fixes a mesh current or forms a supermesh. Pick the smaller count.
```

![Three resistors in parallel after R1: nodal needs one equation, mesh needs three](fig:ec3-choose)

In the circuit above, $N = 3$ (the top-left corner, the top wire, the bottom wire) and $B = 5$ (V, R1, R2, R3, R4). Nodal: $3 - 1 - 1 = 1$ equation, for $V_A$, because the top-left node is fixed by the source. Mesh: $5 - 3 + 1 = 3$ equations. Nodal wins by far.

```example The two-mesh circuit by nodal analysis
:::given
The first circuit of this lesson: 10 V, 2 Ω, then 3 Ω and 6 Ω in parallel.
:::find
$I_1$ and $I_2$ again, by nodal analysis, and compare the work.
:::idea The same circuit has two unknown window currents but only one unknown height. So nodal is half the work.
:::step Count: $N = 3$ (the source top, the middle top node, the bottom), $B = 4$, one voltage source
nodal: $3 - 1 - 1 = 1$ equation; mesh: $4 - 3 + 1 = 2$ equations
:::step KCL at the middle top node, voltage $V$, all leaving
$\dfrac{V - 10}{2} + \dfrac{V}{3} + \dfrac{V}{6} = 0$
:::step Multiply by 6
$3V - 30 + 2V + V = 0$
:::step Collect
$6V = 30$, so $V = 5$ V
:::step Mesh currents from the node voltage: $I_1$ flows in the 2 Ω, $I_2$ in the 6 Ω
$I_1 = \dfrac{10 - 5}{2} = 2.5$ A, $\quad I_2 = \dfrac{5}{6} = 0.833$ A
:::answer
The same $\ans{2.5\ \text{A}}$ and $\ans{0.833\ \text{A}}$, with one equation instead of two. Counting first saved half the work.
:::more **The same mountain, two paths:** look at the map before you start.

**When is nodal shorter?** Many parallel branches, few nodes; current sources; one end grounded; op-amps and transistors. **When is mesh shorter?** Long chains of series elements, voltage sources with series resistors, two or three windows.

**Wrong turns**
- Counting all three nodes: the source top is known (10 V), the bottom is zero.
- Mesh for a drawing with crossing wires: not planar: mesh is not allowed; nodal always is.

**No equation at all is better still:** 3 ∥ 6 = 2: divider: 5 V ✓. So the true order is: (1) reduce, (2) transform, (3) count, (4) nodal or mesh.

**From node voltages to everything else** is only Ohm's law; from mesh currents too. So after solving, any other question on the circuit takes seconds: read both parts of a linked question before you choose the method.
:::remember **Count before you start.**
```

```example Choosing by counting
:::given
A planar circuit has $N = 6$ nodes and $B = 10$ branches, including 2 voltage sources and 1 current source.
:::find
How many equations each method needs, and which to use.
:::idea Each voltage source saves nodal an equation, each current source saves mesh one. Count both and take the smaller.
:::step Nodal
$(6 - 1) - 2 = 5 - 2 = 3$
:::step Mesh
$(10 - 6 + 1) - 1 = 5 - 1 = 4$
:::answer
Nodal needs $\ans{3}$, mesh needs $\ans{4}$: choose **nodal**.
:::more **Two queues at the counter:** count the people before you join one.

**Wrong turns**
- Nodal: 6 − 1 = 5: sources not subtracted.
- Mesh: subtracting the voltage sources: each method profits from its **own** kind: nodal ← voltage sources, mesh ← current sources.
- B − N = 4 without +1: 3 after subtraction: a tie that does not exist.

**Does a dependent source save an equation?** Yes, a dependent voltage source also fixes a voltage relation (supernode): the count is the same; but its controller must be written as one extra small relation.

**A voltage source with a series resistor:** if you treat the pair as one branch, there is one node and one branch less: 5 nodes, 9 branches: then N is already smaller, and this source must not be subtracted once more.

**For large networks** (load flow with thousands of buses) nodal always wins: few neighbours per bus, matrix full of zeros. That is why power engineers speak of Y-bus and seldom of loops.
:::remember **Nodal: N − 1 − V sources. Mesh: B − N + 1 − I sources.**
```

Some rules of thumb that follow from the counting:

- **Many parallel branches, many current sources, or a non-planar circuit:** nodal.
- **Long series loops with voltage sources:** mesh.
- **Asked for a node voltage:** nodal gives it directly. **Asked for a current in a series loop:** mesh gives it directly.

## The two methods are mirror images

Every idea of nodal analysis has a twin in mesh analysis. This pairing is called **duality**. Learn one column and you have learnt the other.

```remember
| Nodal analysis | Mesh analysis |
|---|---|
| Unknowns: node voltages | Unknowns: mesh currents |
| Writes KCL; KVL is automatic | Writes KVL; KCL is automatic |
| $N - 1$ equations | $B - N + 1$ equations (planar only) |
| Conductance matrix: $G_{kk}$ = sum at node, $G_{kj} = -$shared | Resistance matrix: $R_{kk}$ = sum round mesh, $R_{kj} = -$shared |
| Current source: fits directly | Voltage source: fits directly |
| Voltage source to reference: node voltage known | Current source on outer edge: mesh current known |
| Voltage source between two nodes: **supernode** | Current source between two meshes: **supermesh** |
| Unknown current through the voltage source cancels | Unknown voltage across the current source cancels |
```

```remember
- Mesh currents are clockwise; a shared branch carries the difference.
- Self-resistance = sum round the mesh; mutual resistance = $-$(shared resistance); symmetric without dependent sources.
- Source term: $+V$ if walking from − to + along the mesh current.
- Current source on an outer branch fixes that mesh current; shared current source: supermesh = KVL round the outer loop + constraint on the difference of the two mesh currents.
- Dependent source: write as a normal source, then express its controlling variable in mesh currents.
- Nodal equations $= (N - 1) - $ voltage sources; mesh equations $= (B - N + 1) - $ current sources. Choose the smaller.
- Calculator-free: multiply each equation by the LCM first; use Cramer's rule for two unknowns.
```

```watchout
- Mesh analysis works only for **planar** circuits. For a non-planar one, use nodal analysis (or fundamental loops from a tree, lesson 1).
- A mesh current is not always a real branch current: on a shared branch the real current is the difference.
- With a current source in a mesh, never write KVL through it without including its unknown voltage; use the known mesh current or a supermesh.
```

## How the exam asks it

```remember
- "Number of mesh equations": $B - N + 1$ for a planar circuit, minus one for each current source.
- "Find a current" in a two- or three-window circuit: clockwise mesh currents, KVL by inspection, solve.
- "Current source shared by two meshes": supermesh; the constraint is the difference of the mesh currents.
- "Which method needs fewer equations?": count both, sources included.
```

**Typical GATE-style question:** A planar circuit has 5 nodes and 8 branches. Mesh analysis needs (A) 3 equations (B) 4 equations (C) 5 equations (D) 8 equations. Answer: (B), $8 - 5 + 1 = 4$.
