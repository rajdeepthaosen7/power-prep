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
:::more **Like bus stops on one road:** a long road with eight bends is still one road. Only when you must pass through an element do you reach a new point.

**Wrong turns**
- 8 nodes: every corner counted.
- 4 nodes: each element's two ends counted once more.
- 4 meshes: the outer edge counted as a window too. It is a loop, not a mesh.

**Check with the formula:** meshes = b − n + 1 = 4 − 2 + 1 = 3 ✓. If your count does not fit, look again.

**How many loops are there in all?** Any two of the four elements make a loop: 6. Only 3 of them are independent.

**Change one thing:** put a small resistor into the top wire between R1 and R2. The top wire is now two nodes: n = 3, b = 5, meshes still 3 ✓.

**Practical habit:** before any circuit question write one letter on each node, the same letter everywhere along a wire. Half of all "tricky" drawings turn into plain series and parallel after this.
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
:::more **A bank account:** "deposit −4" is just a withdrawal of 4. The form (the arrow) stays, the sign does the work.

**Wrong turns**
- Turning the arrow of $i_3$ outwards **and** keeping the minus: $2 = 3 - 4 + i_4$, so +3 A. Turn the arrow or keep the minus, never half of each.
- Ignoring the minus: also +3 A. This is the usual wrong option.
- Answer "5 A out": the minus of the result forgotten.

**Second way: all arrows out.** Out: $-2 + 3 - (-4) + i_4 = 0$, so $5 + i_4 = 0$ ✓. Write "sum leaving = 0" always in the same way and you never think about directions.

**Change one thing:** $i_3 = +4$ A in: $i_4 = 6 - 3 = 3$ A out.

**Where you meet it:** in node equations you never know the true directions at the start. You assume, calculate, and let the signs tell you. A minus in the answer is information, not a mistake.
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
:::more **A fenced garden with three gates:** if nobody stays inside, those who enter must leave. What happens in the garden is of no interest.

**Wrong turns**
- 2 A from left to right: 3 − 1 = 2 taken as the answer. It must be **brought back**, so −2.
- "One cannot say without knowing the networks": KCL holds for a whole region, not only for a point.

**Two special cases that GATE likes**
- Only **one** wire joins two networks: its current is zero, always. A single ground wire is the usual picture.
- Only **two** wires: equal and opposite. This is a port.

**In daily life:** the earth-leakage breaker (RCCB) uses exactly this. Phase and neutral pass through one ring. If their sum is not zero, some current goes back another way, perhaps through a person, and it trips at 30 mA.

**In three-phase:** three wires without a neutral: $i_a + i_b + i_c = 0$ at every moment, balanced or not.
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
:::more **Two bridges over a river:** 3 people a minute go east over the north bridge. So 3 a minute must come back west over the south bridge. On the south bridge a conveyor belt carries 2 east, so 5 must walk west.

**Wrong turns**
- $V_C - V_D = +5$: current from D to C means **D** is higher.
- 1 V or −1 V: $3 - 2$ instead of $3 + 2$: the source works against the needed direction, so the resistor must carry more.
- −6 V: "both paths have the same voltage": A, C are different points.

**Formula version:** current from C to D: $\dfrac{V_C - V_D}{1} + 2 = -3$, so $V_C - V_D = -5$ ✓ in one line.

**Change one thing:** without the 2 A source: −3 V. With the source turned round: $x - 2 = -3$: −1 V.

**The lesson:** as soon as two networks hang on two wires or paths, cut there. The unknown insides cannot disturb you.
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
:::more **A walk in the hills:** up 24 m, down 10, down 6: how far down is it still to the start? 8 m.

**Wrong turns**
- 24 + 16 = 40 V: the drops added to the rise.
- Dividing 24 V by three: the drops are equal only for equal resistors.

**More from the same numbers:** the resistors are 5, 3 and 4 Ω, together 12 Ω, and 24/12 = 2 A ✓. So one circuit gives three independent checks: KVL, Ohm's law, power.

**Change one thing:** add a 6 V battery that opposes: rises 24, drops 10 + 6 + V₃ + 6: V₃ = 2 V. This battery takes 12 W: it is being charged.

**Which check is best in an exam?** The power balance: it uses every number of the circuit once. If given power = used power, nearly every sign and value is right.

**General name:** Tellegen's theorem: the sum of $v\,i$ over all branches is zero, for any circuit.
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
:::more **Stairs in a house:** third floor and cellar: from +12 to −3 you climb 15 steps, not 9.

**Wrong turns**
- 9 V: 12 − 3: the minus of −3 lost.
- −15 V: this is $V_{ca}$, the order turned round.

**Read the letters as an order:** $V_{ac}$ = red lead on a, black lead on c. Swap the leads and the meter shows −15 V.

**Chains:** $V_{ac} = V_{ab} + V_{bc}$: the middle letter falls out like in a chain. With b at 5 V: 7 + 8 = 15 ✓. This is KVL written with letters.

**Change one thing:** move the ground: put it on c. Then $V_c = 0$, $V_a = 15$ V. All node voltages change by 3 V, but every **difference** stays. So you may put the ground where it is most convenient: usually at the bottom wire or at the − end of a source.

**In electronics:** a supply of ±15 V has 30 V between its two ends for just this reason.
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
:::more **Rule for walking:** a source: look only at its signs, not at the current. A resistor: look only at the current, not at any signs of sources.

**Wrong turns**
- 3 V: the resistor taken as a drop (+5 − 2). You walk **against** the current, so you climb.
- −7 V: that is $V_B - V_A$.
- Judging the source by the current direction: a battery keeps its + end whether it gives or takes current.

**Short formula:** $V_A = V_B + 5 + 2\times1$: start with the known end and add each step until you arrive.

**Change one thing:** current 1 A from B to A instead: 5 − 2 = 3 V. With 2.5 A in this direction: 0 V: A and B at the same height although a battery stands between them.

**Which one is it in life?** The current enters the battery at its + end, so the 5 V battery is being **charged**: terminal voltage 7 V = E + Ir. In the other case it delivers: E − Ir = 3 V. The two battery formulas are nothing but this walk.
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
:::more **Why n − 1 and not n?** Write KCL at all four nodes and add them: every current appears once as out and once as in, so the sum is 0 = 0. The fourth equation says nothing new.

**Wrong turns**
- 4 KCL equations.
- KVL = number of loops in the drawing (there may be 7): only the independent ones count.
- KVL = b − n = 2: the +1 forgotten.

**Draw one:** a triangle with a point in its middle, joined to all corners: 4 nodes, 6 branches, 3 windows ✓. It is the bridge circuit.

**In a flat drawing** the independent loops are just the windows. So for exams: count windows.

**What do the methods save?** Not 12 equations but 3: nodal analysis solves the KCL ones, mesh analysis the KVL ones. If there were 5 nodes and 6 branches: nodal 4, mesh 2: then mesh is quicker. This count is the first step of the next chapter.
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
:::more **A microphone in front of its own loudspeaker:** the dependent source hears $V_o$ and helps the current that makes $V_o$. Here it helps so strongly (12i against 10i of drops) that the total resistance becomes $10 - 12 = -2$ Ω: so the current runs backwards.

**In one line:** net independent push 12 − 4 = 8 V, resistance −2 Ω: $i = -4$ A ✓.

**Wrong turns**
- Dependent source set to zero or left out: $i = 0.8$ A.
- $V_o = -6i$: look at the +: the current enters there, so +6i.
- Dependent source as a drop: $8 - 22i = 0$: 0.36 A.

**Power check:** 12 V source: −48 W given, so it takes 48 W. Dependent source: $-48\times(-4) = 192$ W given. The 4 V source: current leaves its + end now: gives 16 W. Resistors: $16\times10 = 160$ W. $192 + 16 = 208 = 160 + 48$ ✓.

**What to learn:** a dependent source can deliver power: a transistor does it from its battery.
:::remember **Dependent source: replace the controller first.** A minus: it runs the other way.
```

## Power balance as a check

In every complete circuit, **total power delivered = total power absorbed** (Chapter 1). This is not a new law: multiply each KVL term by the loop current and you get it, as in the 24 V example above. After solving, check it. It catches sign mistakes quickly.

## Without a calculator
<!-- gate: skip -->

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
