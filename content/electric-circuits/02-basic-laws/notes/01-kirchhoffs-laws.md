## What this chapter does

Chapter 1 gave the rule of each element on its own: $v = iR$ for a resistor, $i = C\,dv/dt$ for a capacitor, $v = L\,di/dt$ for an inductor, and the rules of ideal sources. It also gave a first look at Kirchhoff's laws.

A rule for one element is not enough to solve a circuit. We also need rules for **how the elements are joined**. Think of a town's water pipes. Knowing how much each pipe resists the flow is not enough; you also need to know where the pipes meet and how the water shares out at each joint. Kirchhoff's two laws are exactly these "joining" rules.

In this chapter we use the two laws fully, and then build from them the quick methods that turn a big network into a small one: series and parallel, voltage and current dividers, source transformation, star–delta, bridges, symmetry and ladders. Most APSC circuit questions are solved with exactly these tools, in under a minute, without a calculator. Every one of these tools is just KCL and KVL used cleverly, so this first lesson is the base of the whole chapter.

## The words we need

Before the laws, we need names for the parts of a drawing.

![Nodes, branches and loops in a small circuit](fig:c2-node-loop)

```definition
- **Branch:** one element (or one series string of elements treated together) between two nodes.
- **Node:** a point where two or more branches meet. **All wire joined together without any element in between is one node**, however long it is drawn.
- **Loop:** any closed path that starts at a node and comes back to it without passing through any node twice.
- **Mesh:** a loop that has no other loop inside it (a "window" of the drawing).
- **Essential node:** a node where three or more branches meet. Currents can split only at essential nodes.
```

Why is a long wire only one node? An ideal wire has zero resistance. By Ohm's law the voltage across it is (current) × 0 = 0, so **every point on one piece of wire is at the same potential**. The drawing may bend the wire round many corners, but electrically it is one point stretched out. This is the most common trap in "find the equivalent resistance" questions.

![The same wire, bent round many corners, is still one node: all blue wire is one node, all red wire is another](fig:c2-one-node)

```example Counting nodes in a long drawing
A source and three resistors are all connected between one long top wire and one long bottom wire. The drawing has eight corners in its wires.
:::given
One top wire, one bottom wire, four elements (V, R1, R2, R3) each joining the two wires.
:::find
The number of nodes, branches and meshes.
:::idea A wire is one point, however long and bent. Colour each wire: the number of colours is the number of nodes.
:::step Points joined by plain wire are one node: the whole top wire
node 1
:::step The whole bottom wire
node 2
:::step Each element is one branch
$1 + 3 = 4$ branches
:::step Windows in the drawing (between V and R1, R1 and R2, R2 and R3)
$3$ meshes
:::answer
**2 nodes**, 4 branches, 3 meshes. The eight corners do not matter: a corner is not a node.
Sense check: all four elements have the same two ends, so they are all in parallel. That is only possible if there are just two nodes ✓.
:::remember **Corners are not nodes.**
```

## Kirchhoff's Current Law (KCL) in full

Stand at a road junction and count cars. Over one hour, the cars that drive in must equal the cars that drive out, because cars do not pile up inside the junction or vanish there. Water at a pipe joint behaves the same way. KCL says the same thing about electric charge at a node.

**Deriving KCL from conservation of charge.**

1. Let $q$ be the charge (in coulombs, C) sitting at the node.
2. A current is charge flowing per second ($1\text{ A} = 1\text{ C/s}$). In a short time $\Delta t$, the charge that flows in is $(\text{sum of currents in})\times\Delta t$, and the charge that flows out is $(\text{sum of currents out})\times\Delta t$.
3. Charge is never created or destroyed. So the change in the node's charge is
$$\Delta q = (\textstyle\sum i_{\text{in}} - \sum i_{\text{out}})\,\Delta t$$
4. A node is only a metal joint. It is not a capacitor: it has no plates and no room to store charge. So $\Delta q = 0$ at every moment.
5. Divide by $\Delta t$: $\sum i_{\text{in}} - \sum i_{\text{out}} = 0$.

```formula
**KCL:** at any node, at every instant,
$$\sum i_{\text{in}} = \sum i_{\text{out}} \qquad\text{or, the same thing,}\qquad \sum i_{\text{leaving}} = 0$$
(currents entering count as negative "leaving" currents). It comes from **conservation of charge**.
```

KCL holds for any waveform, DC or AC, and at every instant, because the reasoning used nothing about how the current changes with time.

### Working with arrows and signs

Each branch current has a **reference arrow**. The arrow is a guess of direction that we draw before solving. The value written next to it may come out negative.

- A current of $-4$ A with its arrow **into** the node is really 4 A **leaving** the node. A minus sign just means "the real flow is opposite to the arrow".
- Write KCL using the arrows as drawn: (sum of values with arrows in) = (sum of values with arrows out). **Keep the signs of the values.** Do not "correct" an arrow before writing the equation.

![KCL at one node with one negative value: write the arrows as drawn and keep the signs](fig:c2-kcl-node)

```example A node with a negative current
At a node: $i_1 = 2$ A (arrow in), $i_2 = 3$ A (arrow out), $i_3 = -4$ A (arrow in), and $i_4$ (arrow out).
:::given
$\given{i_1 = 2}$ A in, $\given{i_2 = 3}$ A out, $\given{i_3 = -4}$ A in.
:::find
$\find{i_4}$ (arrow out), and the real direction of branch 4.
:::idea Keep the arrows as drawn and put the numbers in with their signs. A minus in the answer only says: really the other way.
:::step Sum of arrows in
$2 + (-4) = -2$
:::step Sum of arrows out
$3 + i_4$
:::step KCL: in = out
$-2 = 3 + i_4$
:::step Take 3 to the other side
$i_4 = -2 - 3 = \ans{-5\text{ A}}$
:::answer
$i_4 = -5$ A. The real current in branch 4 is **5 A into** the node.
Sense check with real directions: really in: 2 A (branch 1) + 5 A (branch 4) = 7 A. Really out: 3 A (branch 2) + 4 A (branch 3) = 7 A ✓.
:::remember **Arrows stay, numbers carry the sign.**
```

### KCL for a closed surface (cut set)

KCL is not only for a single point. Draw any closed boundary around part of a circuit: one node, several nodes, or a whole box of components. **The total current leaving the boundary is zero.** This "generalised KCL" often finds a current in one line, with no node equations.

**Why it is true.** Write KCL (sum leaving = 0) for every node inside the boundary and add all these equations.

- A branch that lies **fully inside** the boundary joins two inside nodes. Its current leaves one of them and enters the other. So in the sum it appears once with + and once with −, and **cancels**.
- A branch that **crosses** the boundary has only one end inside. Its current appears only once, and does not cancel.

So the added equation says: (sum of currents in the crossing wires, taken as leaving) = 0. Charge cannot pile up inside the box, just as cars cannot pile up inside a junction.

![A closed boundary around Network 1: inside currents cancel, so the currents in the three crossing wires add to zero](fig:c2-kcl-surface)

```example Three wires between two networks
Two networks are joined by only three wires. From network 1 to network 2, wire 1 carries 3 A and wire 2 carries $-1$ A.
:::given
$\given{3}$ A and $\given{-1}$ A from left to right in two of the wires.
:::find
$\find{i_3}$, the current from left to right in the third wire.
:::idea Put a bag round one network. Three wires cross it, and their sum must be zero.
:::step Draw a boundary round network 1. Sum leaving = 0
$3 + (-1) + i_3 = 0$
:::step Add the known values
$2 + i_3 = 0$
:::step Solve
$i_3 = \ans{-2\text{ A}}$
:::answer
$i_3 = -2$ A from left to right, that is, **2 A from right to left**.
Sense check: whatever goes into network 2 must come back out of it, so the three wires must add to zero ✓.
:::remember **What goes in must come out.**
```

The next example is a classic GATE idea. Look for it whenever two parts of a circuit are joined by only two or three paths.

```example Only two paths between two halves (GATE 2012 type)
Two networks are joined by only two paths. The top path is a 2 Ω resistor from A (left) to B (right). The bottom path, from C (left) to D (right), is a 1 Ω resistor in parallel with a 2 A current source whose arrow points from C to D. We are told $V_A - V_B = 6$ V.
:::given
$\given{V_A - V_B = 6}$ V across the top $\given{2\ \Omega}$; bottom: $\given{1\ \Omega}$ in parallel with $\given{2}$ A (C to D).
:::find
$\find{V_C - V_D}$.
:::idea Do not try to look inside the networks. Only two paths join them, so the current that goes over at the top must come back at the bottom.
:::step Current in the top 2 Ω, from A to B (left to right)
$6 / 2 = 3$ A
:::step Boundary round the whole left network: 3 A leaves at the top, so 3 A must come back through the bottom pair, right to left
$3$ A from D to C (bottom pair together)
:::step The source pushes 2 A from C to D (left to right). For a net 3 A from D to C, the 1 Ω must carry
$3 + 2 = 5$ A from D to C
:::step Current flows from higher to lower potential in a resistor, so D is higher than C by
$5\times1 = 5$ V
:::step So
$V_C - V_D = \ans{-5\text{ V}}$
:::answer
$V_C - V_D = -5$ V. Nothing else inside either network (its sources and resistors) mattered.
Sense check: net current across the cut: 3 A out at the top; at the bottom 5 A in through the 1 Ω and 2 A out through the source, net 3 A in ✓.
:::remember **Cut the picture between the halves and use KCL.**
```

## Kirchhoff's Voltage Law (KVL) in full

Walk around a hill. You climb some slopes and go down others. When you come back to the place where you started, you are at exactly the same height. All your climbs together must equal all your descents together.

Electric **potential** is the "height" of a point in a circuit. Potential (in volts, V) is the energy that one coulomb of charge has at that point: 1 V = 1 joule per coulomb. A voltage between two points is a **difference** of potential, like a difference in height.

**Deriving KVL.**

1. Each point in the circuit has one potential, just as each spot on the hill has one height.
2. Walk round a loop from point P and back to P. Each element you pass changes the potential by some amount (up or down).
3. The total change = (potential at the end) − (potential at the start) = $V_P - V_P = 0$.
4. So the changes add to zero: the rises equal the drops.

The same idea in terms of energy: carry 1 C of charge once round the loop. It gains energy in some elements (sources) and gives it up in others (resistors). It ends where it started with the same energy, so the gains equal the losses. KVL comes from **conservation of energy**.

```formula
**KVL:** around any closed loop, at every instant,
$$\sum v = 0 \qquad\text{or}\qquad \text{sum of rises} = \text{sum of drops}$$
It comes from **conservation of energy** (potential has one value at each point).
```

### The walking rule

Walk round the loop in one direction (say clockwise) and add up what you meet:

- Going from − to + across an element is a **rise**: write it with +.
- Going from + to − is a **drop**: write it with −.
- Through a resistor **in the direction of its current**, you go from + to −: a drop of $IR$. Against the current: a rise of $IR$.

Why does current enter a resistor at its + end? A resistor only uses up energy (it turns it into heat). Charge loses energy as it passes through, so it must go from high potential to low potential, like water flowing downhill. The end where current enters is therefore the higher (+) end.

![Walking clockwise round a loop: one rise (green) and three drops (red)](fig:c2-kvl-walk)

![The potential along the walk: up 24 V in the source, then down 10, 6 and 8 V, back to the starting height](fig:c2-kvl-levels)

```example One loop: the missing drop, and a power check
One loop has a 24 V source and three resistors in series. The loop current is 2 A. The drops across two of the resistors are 10 V and 6 V.
:::given
Source $\given{24}$ V, drops $\given{10}$ V and $\given{6}$ V, current $\given{2}$ A.
:::find
The third drop $\find{V_3}$, and a check that power supplied = power used.
:::idea The source lifts 24 V, the three resistors take it down again. Two drops are known; the rest is the third.
:::step KVL: rises = drops
$24 = 10 + 6 + V_3$
:::step Add the known drops
$10 + 6 = 16$
:::step Subtract
$V_3 = 24 - 16 = \ans{8\text{ V}}$
:::step Power given by the source, $P = VI$
$24\times2 = 48$ W
:::step Power taken by the three resistors
$10\times2 + 6\times2 + 8\times2 = 20 + 12 + 16$
:::step Add
$48$ W
:::answer
The third drop is **8 V**. Power check: 48 W supplied = 48 W used ✓.
The power check is the energy form of KVL: multiply "24 = 10 + 6 + 8" by the common current 2 A and you get "48 = 20 + 12 + 16".
:::remember **KVL times the current = power balance.**
```

### KVL along an open path (finding the voltage between two points)

KVL also gives the voltage between two points A and B that are not joined by any element. Imagine the gap between them as an invisible element with voltage $V_{AB} = V_A - V_B$ across it. Now "gap + any path from B to A" is a closed loop, and KVL applies.

The practical rule: **start at B, walk to A along any path, and add the rises (subtract the drops).** The total is $V_A - V_B$. Every path gives the same answer (each point has one height), so choose the path with the fewest unknowns.

```example Voltage between two nodes
Measured from ground, node a is at 12 V and node c is at −3 V.
:::given
$\given{V_a = 12}$ V, $\given{V_c = -3}$ V (both from ground).
:::find
$\find{V_{ac}}$.
:::idea Both heights are measured from the same ground. Subtract them, as with a hill and a cellar.
:::step $V_{ac}$ means $V_a - V_c$
$12 - (-3)$
:::step Subtracting a negative adds
$12 + 3 = \ans{15\text{ V}}$
:::answer
$V_{ac} = 15$ V: a is 15 V higher than c. Like heights: 12 m above sea level is 15 m above a point 3 m below sea level ✓.
:::remember **V_ac = V_a − V_c.**
```

```example Walking from B to A
From B to A the path has: a 5 V source, crossed from its − to its + terminal; then a 2 Ω resistor that carries 1 A from A towards B.
:::given
Source $\given{5}$ V (− to +), resistor $\given{2\ \Omega}$ carrying $\given{1}$ A from A to B.
:::find
$\find{V_A - V_B}$.
:::idea Walk from B to A and note each climb. Through the source from − to +: up. Against the current in a resistor: up too, since current runs downhill.
:::step The source, − to +: a rise
$+5$ V
:::step In the resistor, current flows from A to B, so A is its + end. Walking from B to A goes from − to +: a rise of $IR$
$+1\times2 = +2$ V
:::step Add the rises
$5 + 2 = \ans{7\text{ V}}$
:::answer
$V_A - V_B = 7$ V. Sense check: current flows from A to B through the resistor, so A must be the higher point ✓.
:::remember **Against the current: +IR. With it: −IR.**
```

## How many independent equations?

For a connected circuit with $b$ branches and $n$ nodes, how many **different** equations do the two laws give? Equations that are just sums of others give no new information.

**KCL gives $n - 1$.** Every branch joins two nodes. Its current leaves one of them and enters the other. If you add the KCL equations ("sum leaving = 0") of all $n$ nodes, every branch current appears once as + and once as −, so the sum is $0 = 0$. That means the last node's equation is already contained in the others. Drop it: $n - 1$ independent KCL equations are left.

**KVL gives $b - n + 1$.** Build the circuit one branch at a time. First join all $n$ nodes with the fewest branches possible and **no loop** (like the branches of a tree). That takes $n - 1$ branches. Each remaining branch, when you add it, closes exactly **one new loop**. So the number of new loops is $b - (n - 1) = b - n + 1$. For a flat drawing, this equals the number of meshes (windows).

**Element laws give $b$**: one $v$–$i$ rule per branch.

```formula
| Equations | How many | Why |
|---|---|---|
| KCL (independent) | $n - 1$ | the $n$-th node's equation is the sum of the others |
| KVL (independent) | $b - n + 1$ | a tree uses $n - 1$ branches; each extra branch closes one loop |
| element ($v$–$i$) laws | $b$ | one per branch |
| **Total** | $2b$ | enough for the $2b$ unknowns (a current and a voltage in every branch) |
```

Chapter 3 (node and mesh analysis) builds on these counts.

```example Counting equations
A connected circuit has 6 branches and 4 nodes.
:::given
$\given{b = 6}$, $\given{n = 4}$.
:::find
The number of independent KCL and KVL equations.
:::idea A tree that joins all nodes uses n − 1 branches: so many node rules. Each further branch closes one new loop: so many loop rules.
:::step KCL: $n - 1$
$4 - 1 = \ans{3}$
:::step KVL: $b - n + 1$
$6 - 4 + 1 = \ans{3}$
:::step Total with the element laws: $3 + 3 + 6$
$12 = 2\times6$ ✓
:::answer
3 KCL and 3 KVL equations. The total, 12, matches the 12 unknowns (6 currents and 6 voltages).
:::remember **KCL n − 1, KVL b − n + 1.**
```

## Ideal sources and the two laws

From Chapter 1, keep these two tools ready. They follow straight from what an ideal source fixes and what it leaves free:

- An ideal current source fixes its **current**, not its voltage. So the **voltage across a current source** is found by **KVL** round a loop that contains it.
- An ideal voltage source fixes its **voltage**, not its current. So the **current through a voltage source** is found by **KCL** at one of its nodes.

A dependent source (a source whose value depends on a voltage or current elsewhere in the circuit) is written into KVL or KCL like any other source. Its value is simply an expression instead of a number.

```example Single loop with a dependent source
One loop carries a clockwise current $i$. Walking clockwise you meet: a 12 V source (− to +), a 4 Ω resistor, a dependent voltage source of value $2V_o$ (crossed from its − to its +), a 4 V source (crossed from + to −), and a 6 Ω resistor. $V_o$ is the voltage across the 6 Ω, marked + at the end where the clockwise current enters.
:::given
$\given{12}$ V rise, $\given{4\ \Omega}$, dependent rise $\given{2V_o}$, $\given{4}$ V drop, $\given{6\ \Omega}$ with $V_o$.
:::find
$\find{i}$ and $\find{V_o}$.
:::idea First write the controller with the loop current ($V_o = 6i$). Then the loop has only one unknown.
:::step Express $V_o$ through $i$: current enters the + end of the 6 Ω, so
$V_o = 6i$
:::step KVL clockwise (rises +, drops −)
$12 - 4i + 2V_o - 4 - 6i = 0$
:::step Put $V_o = 6i$, so $2V_o = 12i$
$12 - 4i + 12i - 4 - 6i = 0$
:::step Collect numbers: $12 - 4$
$8$
:::step Collect $i$ terms: $-4i + 12i - 6i$
$2i$
:::step So
$8 + 2i = 0$
:::step Solve
$i = -8/2 = \ans{-4\text{ A}}$
:::step Then
$V_o = 6\times(-4) = \ans{-24\text{ V}}$
:::answer
$i = -4$ A: the current is really **4 A anticlockwise**. A negative answer is not an error; it just means the current flows against the chosen arrow.
Check with KVL as rises = drops: rises $12 + 2V_o = 12 - 48 = -36$; drops $4i + 4 + 6i = -16 + 4 - 24 = -36$ ✓.
:::remember **Dependent source: replace the controller first.** A minus: it runs the other way.
```

## Power balance as a check

In every complete circuit, **total power delivered = total power absorbed** (Chapter 1). This is not a new law: multiply each KVL term by the loop current and you get it, as in the 24 V example above. After solving, check it. It catches sign mistakes quickly.

## Without a calculator

- Find a current by KCL on a **big boundary** before writing node equations.
- For $V_{AB}$, pick the path through **sources and known currents** only.
- Signs first, numbers later: decide which way current must flow from the physics, then do the arithmetic.

## How the exam asks it

```remember
- Plain wire = one node, however many corners it has (zero resistance means zero voltage along it).
- KCL: sum in = sum out at a node, from conservation of **charge**. It also holds for any closed boundary (inside currents cancel in pairs).
- KVL: rises = drops round any loop, from conservation of **energy** (each point has one potential).
- Voltage between two points: walk from B to A along any path, add rises, subtract drops; the answer is $V_A - V_B$.
- Independent equations: $n - 1$ KCL, $b - n + 1$ KVL.
- Current through a voltage source: by KCL. Voltage across a current source: by KVL.
- Power balance (delivered = absorbed) is the quickest check of any answer.
```

```watchout
- Write KCL with the arrows as drawn and keep the signs of the values. A negative value means the current flows against its arrow.
- A corner in a wire is not a node; a dot (or a T-joint) is.
- In a resistor, current enters the + end. Walking with the current is a drop, against it a rise.
```

**Typical GATE-style question:** At a node, currents of 3 A and 5 A enter and 2 A leaves through one branch. The current in the fourth branch is (A) 6 A leaving (B) 6 A entering (C) 10 A leaving (D) 0. Answer: (A), since in = out gives $3 + 5 = 2 + i$, so $i = 6$ A leaving.
