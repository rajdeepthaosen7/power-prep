## Why we need two more rules

Each element gives one rule between its own $v$ and $i$: $v = iR$, $i = C\,dv/dt$, $v = L\,di/dt$, $v = V_s$, $i = I_s$. But a circuit is several elements **joined together**, and the element rules say nothing about the joining. We need two more rules about how the elements are **connected**. These are Kirchhoff's laws. Chapters 2 and 3 use them fully (nodal and mesh analysis). Here you need only the simple form, so that you can solve one-node and one-loop questions on elements and sources.

First, two words:

- **Node:** a point where two or more elements meet. All the wire joined to it counts as one node, however long it is, because an ideal wire has no voltage across it.
- **Loop:** any closed path through the circuit that does not pass through the same node twice.

## Kirchhoff's Current Law (KCL)

Picture a junction of water pipes. Water flows in along some pipes and out along others. The joint itself is just metal: it has no tank, so water cannot pile up there. Every litre that arrives each second must leave in the same second.

![Left: at a pipe junction, 5 + 3 litres per second in equals 6 + 2 out. Right: at a circuit node, i1 + i2 = 5 + 3 A in equals i3 + i4 = 6 + 2 A out.](fig:c1-kcl-node)

A node in a circuit is the same. Current is charge per second. Suppose the currents flowing **into** a node add up to more than those flowing **out**. Then charge would build up on the node at the rate

$$\frac{dq_{node}}{dt} = \sum i_{\text{in}} - \sum i_{\text{out}}$$

But a node is only a junction of ideal wires: in a lumped circuit (Lesson 1) it has no room to hold charge. Charge cannot be created or destroyed, and here it cannot be stored, so $dq_{node}/dt = 0$. That gives the law.

```formula
**KCL.** The algebraic sum of the currents leaving a node is zero. Equivalently: total current entering = total current leaving.
$$\sum i_{\text{leaving}} = 0 \qquad\text{or}\qquad \sum i_{\text{in}} = \sum i_{\text{out}}$$
KCL is **conservation of charge** at a point that cannot store charge.
```

Signs: pick a direction for each current (an arrow). If the true current flows the other way, its value simply comes out negative. A current of $-5$ A "in" is 5 A out.

### KCL for a closed surface

The same reasoning works for any **closed surface** (a "supernode" or "cut"): draw a closed boundary around any part of a circuit, even around a whole network. As long as the part inside cannot store net charge, the total current crossing the boundary outward is zero. (A capacitor inside is fine: it holds $+q$ on one plate and $-q$ on the other, so its **net** charge stays zero.)

![A closed surface drawn round box A cuts three wires. The total current leaving through the surface is zero, so 2 + (−5) + i3 = 0 and i3 = 3 A.](fig:c1-kcl-surface)

```example Example 1 (KCL on a closed surface)
:::given
Three wires connect box A to box B. Currents from A to B are $\given{2\ \text{A}}$ in wire 1 and $\given{-5\ \text{A}}$ in wire 2.
:::find
The current from A to B in wire 3.
:::idea Put a bag round a whole box. Nothing piles up inside, so what goes out by some wires must come in by the others.
:::step Surround box A; all three currents point out of the surface
$2 + (-5) + i_3 = 0$
:::step Solve
$i_3 = 0 - 2 + 5$
:::answer
$\ans{i_3 = 3\ \text{A}}$ from A to B. Wire 2 actually carries 5 A from B to A, and wires 1 and 3 carry it back.
:::more **The money bag:** 2 rupees go out, 5 come in, so 3 more must go out, or the bag would fill up. Charge cannot collect in a box.

**Wrong turns**
- $2 + 5 = 7$: minus sign of wire 2 forgotten.
- −3: sign when bringing it to the other side.

**If there were only two wires** between A and B: the currents must be equal and opposite. If only **one** wire: it carries no current at all, whatever is in the boxes. A favourite trap: a drawing with two circuits joined by a single wire, or with one ground: current in it: **zero**.

**Where you meet it:** the neutral wire: $I_N = I_R + I_Y + I_B$: a bag round the load. And differential protection: what goes in must come out; if not, there is a fault inside.
:::remember **KCL holds for any closed bag, not only a point.**
```

### Consequence: series elements carry the same current

Two elements joined at a node with nothing else connected there are **in series**. KCL at that node has only two terms: what enters from one element must leave through the other. So **series elements carry the same current**.

![Left: two resistors in series meet at a node with nothing else attached, so KCL gives the same current i in both. Right: two resistors in parallel form a loop of two elements, so KVL gives v1 = v2.](fig:c1-series-parallel-laws)

## Kirchhoff's Voltage Law (KVL)

Now picture walking round a hilly park and coming back to the gate where you started. You climbed some slopes and went down others. Whatever route you took, once you are back at the gate your total climb equals your total descent: your height at the gate has one value.

Voltage is like height for charge. Each node has one **potential** (one "height"). The voltage across an element is the difference in potential between its two ends. Walk round a loop, adding up these differences, and you arrive back at the node you started from, at the same potential. So the differences must add to zero.

The same fact in energy terms: carry a charge $q$ round the loop. Across each element it gains or loses energy $q\,v$ (Lesson 1: $w = vq$). Back at the start, it is in the same place with the same potential energy, so the gains and losses cancel: $q\sum v = 0$, which gives $\sum v = 0$.

```formula
**KVL.** The algebraic sum of the voltages around any closed loop is zero.
$$\sum v_{\text{around a loop}} = 0$$
KVL is **conservation of energy** (potential has one value at each node).
```

![Left: walk round a loop with a 12 V source and drops of 8 V and 4 V: +12 − 8 − 4 = 0. Right: the potential climbs to 12 V, falls to 4 V, then back to 0 V where the walk began.](fig:c1-kvl-walk)

Practical method: walk round the loop in one direction. Add a voltage when you go from − to + (a **rise**) and subtract it when you go from + to − (a **drop**), or the other way round, but be consistent all the way round. Another way to say it: **sum of rises = sum of drops**.

```example A first KVL loop
:::given
A loop has a $\given{12\ \text{V}}$ source, a resistor with $\given{8\ \text{V}}$ across it, and a second resistor with unknown voltage $v$. Walking clockwise you go up through the source (− to +) and then through both resistors from + to −.
:::find
$v$.
:::idea Walk once round and come back: you are at the same height. So all climbs equal all drops.
:::step Rises = drops
$12 = 8 + v$
:::step Solve
$v = 4$ V
:::answer
$\ans{v = 4\ \text{V}}$. Check by heights: 0 → 12 → 4 → 0, back to the start ✓.
:::more **Mountain walk:** climb 12, go down 8, and you must still go down 4 to be home.

**Wrong turns**
- $v = 12 + 8 = 20$: one drop counted as a climb.
- Choosing a sign rule and changing it on the way.

**A safe way:** use one rule for the whole loop, for example "the sign where I enter": −12 + 8 + v = 0 ✓ the same.

**What if v comes out negative?** Then the real + is at the other end. No reason to start again: the size is right.

**With the current known** (say 2 A): the resistors are 4 Ω and 2 Ω: the larger one has the larger voltage: 8 to 4 ✓.
:::remember **Rises = drops.**
```

### Consequence: parallel elements have the same voltage

Two elements across the same pair of nodes form a loop of just two elements. Walking round it, KVL gives $v_1 - v_2 = 0$. So **parallel elements have the same voltage**.

```remember
- KCL ⇐ charge conservation (a node cannot store charge). Gives: **series ⇒ same current**.
- KVL ⇐ energy conservation (one potential per node). Gives: **parallel ⇒ same voltage**.
- Both laws depend only on how the elements are **connected**, not on what the elements are. They hold for R, L, C, sources, linear or not, at every instant.
```

## Using the laws with ideal sources

Remember from the sources lessons: each ideal source fixes **one** quantity, and the circuit decides the other. Kirchhoff's laws are how the circuit "decides":

- The **voltage across a current source** is found by **KVL** round a loop containing it.
- The **current through a voltage source** is found by **KCL** at one of its nodes.

![One loop: a 6 V source on the left, 3 ohm along the top, a 2 A current source on the right pointing up. With the bottom wire at 0 V, the top-left node is 6 V and the top-right node is 12 V.](fig:c1-loop-example)

```example Example 2 (voltage across a current source)
:::given
One loop contains: an ideal $\given{6\ \text{V}}$ source (+ at the top, on the left), a $\given{3\ \Omega}$ resistor along the top, and an ideal $\given{2\ \text{A}}$ current source on the right with its arrow pointing **up**.
:::find
The voltage across the current source (top with respect to bottom), and a power check.
:::idea The current source fixes the current; its voltage is unknown and must come from walking round the loop. Give each corner its height.
:::step The current source fixes the loop current
2 A up through it, **left** along the top through 3 Ω, **down** through the 6 V source (entering its +)
:::step Ohm's law for the resistor; current flows from + to −, so its right end is higher
$v_R = 2\times3 = 6$ V
:::step Heights, with the bottom wire at 0 V
top-left $= 6$ V; top-right $= 6 + 6 = 12$ V
:::step Power: current source (current leaves its +)
delivers $12\times2 = 24$ W
:::step Resistor and 6 V source (current enters its +)
absorb $2^2\times3 = 12$ W and $6\times2 = 12$ W
:::answer
$\ans{12\ \text{V}}$ across the current source. $24 = 12 + 12$ ✓: the 6 V source is being **charged**.
:::more **The most common mistake here:** "a current source has no voltage, for it only gives current." It has **some** voltage: whatever the loop needs. Here 12 V.

**Heights as a method:** write 0 at the bottom wire, then go round and write each corner's height. The voltage of the current source is then simply the difference of two numbers. Works also in large circuits.

**Wrong turns**
- $6 - 6 = 0$ V: the resistor's drop taken with the wrong direction: the current flows to the **left**, so the right end is higher.
- Believing that the 6 V source must deliver.

**Change one thing:** turn the current source round: 2 A down on the right: the current flows out of the 6 V source: resistor drop to the right: $6 - 6 = 0$ V across the current source: it then gives nothing.
:::remember **Never say 0 V across a current source.**
```

```example Example 3 (KCL with a dependent source)
:::given
At one node, a current $I$ arrives through resistor $R_1$, a CCCS injects $\given{0.5\,I}$ into the node, and the only path out is a resistor carrying $\given{9\ \text{A}}$ away. $R_1$ is fed from an ideal $\given{40\ \text{V}}$ source whose current is this same $I$, leaving its + terminal.
:::find
$I$ and the power supplied by the 40 V source.
:::idea A dependent source is simply one more stream into the node. Write in = out, and put in its rule.
:::step KCL at the node: in = out
$I + 0.5I = 9$
:::step Solve
$1.5I = 9 \Rightarrow I = 6$ A
:::step Source power (current leaves its +)
$40\times6 = 240$ W
:::answer
$\ans{I = 6\ \text{A};\ 240\ \text{W supplied}}$. The dependent source is just one more current in the KCL sum; then add its control rule.
:::more **In words:** the 9 A that leave come from two streams: I and half of I. So one and a half I are 9.

**Wrong turns**
- I = 9: the CCCS forgotten.
- $I - 0.5I = 9$: 18 A: direction of the arrow.
- $40\times9 = 360$ W: the source carries only its own 6 A.

**Is $R_1$ missing?** It is not needed for I here: the 9 A are given. If instead the outer resistor were given (say 2 Ω): $V = 1.5I\times2 = 3I$ and $40 = R_1I + 3I$.

**Seen from the source:** the CCCS makes the outer resistor look 1.5 times as large. In a transistor the same effect gives $(\beta + 1)R_E$: a small emitter resistor looks huge from the base.
:::remember **KCL first, control rule second.**
```

```example Example 4 (a node voltage that makes a branch current zero)
:::given
A node X connects: an ideal $\given{10\ \text{V}}$ source through a resistor of $\given{\alpha\ \Omega}$ (to ground), a $\given{2\ \Omega}$ resistor from X to ground, and an ideal $\given{5\ \text{A}}$ current source feeding X.
:::find
$V_X$, and the power of the 10 V source.
:::idea Look before you calculate: is there a voltage at which one branch carries nothing? At 10 V the source and the node are level, so α does not matter.
:::step KCL at X: currents leaving = 5 A arriving
$\dfrac{V_X - 10}{\alpha} + \dfrac{V_X}{2} = 5$
:::step Try $V_X = 10$ V
first term $= 0$; second term $= 10/2 = 5$ ✓
:::step So the $\alpha$ branch carries
$(10 - 10)/\alpha = 0$ A
:::answer
$\ans{V_X = 10\ \text{V for every}\ \alpha}$; the 10 V source carries no current and supplies **zero** power. Spot such "balance" cases before doing heavy algebra.
:::more **Two lakes at the same height:** join them with a wide or a narrow canal: nothing flows. So α may be anything.

**How do you spot it?** Ask: what would the node voltage be **without** the source branch? $5\times2 = 10$ V. And the source is 10 V as well: so it has nothing to push. If this is so, the branch is dead.

**Wrong turns**
- Giving up because α is unknown.
- "10 V source, so it gives power": no current, no power.

**Where you meet it:** the balanced **Wheatstone bridge**: both ends of the galvanometer are level: its resistance does not matter. The same in ladders of equal resistors: points of equal height may be joined or cut as you like.

**Change one thing:** a source of 12 V: then it delivers, and α matters.
:::remember **Level on both ends: no current, whatever the resistor.**
```

```example Example 5 (element laws + KCL at one node)
:::given
A node has four branches: a $\given{3\ \text{A}}$ current source feeding the node; a resistor branch bringing in $\given{1\ \text{A}}$; a $\given{0.5\ \text{F}}$ capacitor leaving the node, with $\given{v_C = 2\sin4t}$ V (+ at the node); an inductor of $\given{1\ \text{H}}$ leaving the node to ground, with $v_L$ + at the node.
:::find
$i_L$ and $v_L$.
:::idea At each moment the currents balance. The capacitor's comes from the slope of its voltage; what is left goes through the coil.
:::step Capacitor current out of the node, $i_C = C\,dv_C/dt$
$i_C = 0.5\times8\cos4t = 4\cos4t$ A
:::step KCL: in = out
$3 + 1 = 4\cos4t + i_L$
:::step Solve
$i_L = 4 - 4\cos4t$ A
:::step Inductor law, $v_L = L\,di_L/dt$
$v_L = 1\times16\sin4t = 16\sin4t$ V
:::answer
$\ans{i_L = 4 - 4\cos4t\ \text{A},\ v_L = 16\sin4t\ \text{V}}$. KCL holds at every instant, even with sines; each branch keeps its own element law.
:::more **Order of work:** what is known completely? The capacitor: its voltage is given, so its current follows. Then KCL gives the coil's current, and this gives its voltage. Always begin where nothing is missing.

**Wrong turns**
- $\frac{d}{dt}(2\sin4t) = 2\cos4t$: the 4 forgotten.
- Sign at the end: the derivative of $-4\cos4t$ is $+16\sin4t$: two minus signs.
- Giving the node the voltage of the capacitor for the coil as well: here they are marked separately; the branches have other parts in them.

**Look at the size:** the coil's current swings between 0 and 8 A around the steady 4 A ✓: the steady part makes no voltage in the coil.

**In the average:** the capacitor carries no mean current, the coil has no mean voltage: a rule used in every chopper.
:::remember **C: slope of v. L: slope of i. KCL at every instant.**
```

```example Example 6 (KVL with element laws)
:::given
A battery $\given{E}$, a resistor $\given{R}$ and a capacitor $\given{C}$ are in series, carrying current $i$.
:::find
The equation that describes the loop.
:::idea The battery's push is shared by resistor and capacitor. Written with the current it has an integral; one differentiation removes it.
:::step Drops: $v_R = iR$ and $v_C = \frac1C\int i\,dt$
rise $E$ = the two drops
:::step KVL round the loop
$iR + \dfrac1C\displaystyle\int i\,dt = E$
:::step Differentiate once ($E$ is constant, so $dE/dt = 0$)
$R\,\dfrac{di}{dt} + \dfrac{i}{C} = 0$
:::step Divide by $R$
$\dfrac{di}{dt} + \dfrac{1}{RC}\,i = 0$
:::answer
$\ans{iR + \frac1C\int i\,dt = E,\ \text{or}\ \frac{di}{dt} + \frac{i}{RC} = 0}$. Both forms are correct descriptions of the same circuit. This is the starting point of Chapter 5 (transients).
:::more **Read the second form in words:** "the current changes at a speed that is proportional to itself, and always downwards." Such a thing is an exponential: $i = I_0e^{-t/RC}$: like hot tea that cools: fast at first, then slower.

**Wrong turns**
- Differentiating E to something: a constant has slope 0.
- $\tau = R/C$: the units: Ω × F = s ✓.

**The starting value:** an empty capacitor is a wire at first: $I_0 = E/R$.

**In the voltage of the capacitor** instead of the current: $RC\,\dfrac{dv}{dt} + v = E$: often more useful, since v cannot jump.

**The coil's version:** $\dfrac{di}{dt} + \dfrac RLi = \dfrac EL$: $\tau = L/R$.
:::remember **RC loop: τ = RC.**
```

## Power balance in a part of a circuit

KCL and KVL together guarantee a **power balance** (Lesson 2): in a complete circuit, the total power absorbed by all elements is zero; what some deliver, the others absorb. For a **part** of a circuit, the total absorbed need not be zero, since the rest of the circuit exchanges power with it. Find each element's absorbed power with the passive sign convention and add.

```example Example 7 (three batteries at one node)
:::given
Three batteries meet at one node. $\given{7\ \text{A}}$ flows **into** the node through a $\given{40\ \text{V}}$ battery, entering that battery at its + terminal. $\given{4\ \text{A}}$ flows **out** of the node through a $\given{20\ \text{V}}$ battery, entering that battery at its − terminal. The remaining 3 A flows out through a $\given{10\ \text{V}}$ battery, entering at its + terminal.
:::find
The total power absorbed by the three batteries.
:::idea Do each battery alone: current into + takes, into − gives. KCL gives the missing current.
:::step KCL check at the node
$7 = 4 + 3$ ✓
:::step 40 V: current enters + (absorbs)
$+40\times7 = 280$ W
:::step 20 V: current enters − (delivers)
$-20\times4 = -80$ W
:::step 10 V: current enters + (absorbs)
$+10\times3 = 30$ W
:::answer
$\ans{230\ \text{W absorbed}}$ by the three together; the rest of the circuit supplies it.
:::more **A table avoids sign mistakes:**

| battery | current | enters at | power |
|---|---|---|---|
| 40 V | 7 A | + | +280 |
| 20 V | 4 A | − | −80 |
| 10 V | 3 A | + | +30 |

**Wrong turns**
- $280 + 80 + 30 = 390$: "all batteries absorb" or "all deliver".
- Taking 7 A for all of them.

**Which battery is working?** Only the 20 V one. The other two are being charged. So in one node a battery can be a load and its neighbour a source.

**Must the sum be zero?** Only for a complete circuit. Here the wires go on to other parts, which send the 230 W.
:::remember **Power sign by the entry end, never by the kind of element.**
```

## Summary of this section

| Law | Statement | Comes from | Gives |
|---|---|---|---|
| KCL | $\sum i_{\text{leaving}} = 0$ at a node or closed surface | conservation of charge | series ⇒ same current; current in a voltage source |
| KVL | $\sum v = 0$ round a loop | conservation of energy | parallel ⇒ same voltage; voltage across a current source |

Always finish with a power-balance check: total absorbed power of a complete circuit = 0.

## How the exam asks it

Expect a theory line (which conservation law), a one-loop circuit with a current source (find its voltage by KVL), a node with a dependent source (KCL plus the control rule), a closed-surface current, a node with C and L branches (element laws plus KCL), or an RC loop equation.

**Typical GATE-style question:** KCL is a statement of conservation of (A) energy (B) charge (C) flux (D) momentum. Answer: (B); KVL comes from conservation of energy.
