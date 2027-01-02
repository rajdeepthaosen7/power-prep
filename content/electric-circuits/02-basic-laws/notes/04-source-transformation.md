## One real source, two pictures

Connect a lamp to a car battery and measure the battery's terminal voltage. Switch on more lamps, and the terminal voltage drops a little. The more current you draw, the lower it goes. A real source is not an ideal source: some of its voltage is used up inside it.

If you measure carefully you find three things:

- With nothing connected (open circuit, zero current), the terminals show the full voltage. Call it $E$ (volts).
- With the terminals shorted (zero voltage), a certain largest current flows. Call it $I_{sc}$ (amperes, "short-circuit current").
- In between, the terminal voltage $V$ falls in a **straight line** as the load current $I$ rises.

Chapter 1 showed two circuits that behave exactly like this. Here we prove that they are the same thing seen from outside, and then use that as a **tool to simplify circuits**.

![The two models of a real source: voltage form (E in series with R) and current form (I in parallel with R)](fig:c2-source-models)

**Voltage form: $E$ in series with $R$.** A load current $I$ flows out of terminal a. KVL from b to a: rise $E$ in the source, drop $RI$ in the resistor. So
$$V = E - RI$$

**Current form: $I_s$ in parallel with $R$.** The source pushes $I_s$ into the top node. KCL there: part of it, $V/R$, goes down through $R$, and the rest, $I$, goes out to the load. So $I_s = \dfrac{V}{R} + I$. Multiply by $R$ and rearrange:
$$V = RI_s - RI$$

**When are they the same?** Both are straight lines of $V$ against $I$. Two straight lines are the same line when they have the same slope and the same starting value.

- Same slope: $-R$ in both. So the **same $R$** must appear in both forms (in series in one, in parallel in the other).
- Same starting value (at $I = 0$): $E = RI_s$, that is, $I_s = E/R$.

![Both forms give the same straight line of terminal voltage against load current: same open-circuit voltage, same short-circuit current](fig:c2-source-line)

```formula
**Source transformation:**
$$E \text{ in series with } R \quad\Longleftrightarrow\quad I_s = \frac{E}{R} \text{ in parallel with } R$$
Both have open-circuit voltage $E = I_sR$ and short-circuit current $I_s = E/R$.
```

Rules, each with its reason:

- The **same $R$** appears in both forms (series in one, parallel in the other): it sets the slope of the line.
- The current source arrow points towards the terminal that was **+** of the voltage source. Reason: the voltage form pushes current out of its + terminal into a load; the current form must push it out of the same terminal.
- Both forms have the same open-circuit voltage ($E = I_sR$) and the same short-circuit current ($I_s = E/R$).
- They are equivalent **only for the outside circuit**. The power lost inside $R$ is not the same in the two forms. On open circuit, for example, the voltage form carries no current and wastes nothing, while the current form drives all of $I_s$ round through its own $R$.
- An **ideal** voltage source (no series $R$) cannot be transformed: $I_s = E/0$ would be infinite. An **ideal** current source (no parallel $R$, that is, $R$ infinite) cannot be transformed either: $E = I_s\times\infty$ would be infinite.

```example Voltage form to current form
Change 15 V in series with 4 Ω into a current source.
:::given
$\given{E = 15}$ V, $\given{R = 4\ \Omega}$ in series.
:::find
The equivalent $\find{I_s}$ in parallel with $R$.
:::idea Two boxes are the same for the outside if they give the same current when shorted and the same voltage when open. Shorted, the first gives E/R; the resistor is not changed.
:::step $I_s = E/R = 15/4$
$\ans{3.75\text{ A}}$
:::step $R$ stays the same, now in parallel
$4\ \Omega$
:::answer
3.75 A in parallel with 4 Ω, arrow towards the old + terminal. Check: a short across either form draws 3.75 A; either form on open circuit shows $3.75\times4 = 15$ V ✓.
:::more **Two shops with the same goods and the same prices:** for the customer there is no difference, whatever happens in the store room.

**Wrong turns**
- 60 A: 15 × 4.
- Resistor left in series with the current source: it must move **beside** it.
- Arrow away from the old +: current must leave where the + was.

**Test with any load, say 6 Ω:** voltage form: 15/10 = 1.5 A. Current form: $3.75\times\dfrac{4}{10} = 1.5$ ✓.

**When is it impossible?** An ideal voltage source without resistor (R = 0) has no current form: 15/0. An ideal current source without a parallel resistor has no voltage form.

**What is it good for?** Many branches meet at one node: turn all into current form and add. A long chain: turn into voltage form and add. Which way depends on what stands next to the source.

**For dependent sources too,** but never swallow the element that controls them.
:::remember **E in series with R → E/R beside R.**
```

```example Current form to voltage form
Change a 6 A source in parallel with 5 Ω into a voltage source.
:::given
$\given{I_s = 6}$ A, $\given{R = 5\ \Omega}$ in parallel.
:::find
The equivalent $\find{E}$ in series with $R$.
:::idea Backwards: left open, the 6 A must all go through the 5 Ω and make 30 V there. That is the voltage of the other box.
:::step $E = I_sR = 6\times5$
$\ans{30\text{ V}}$
:::answer
30 V in series with 5 Ω, with + at the terminal the arrow pointed to.
:::more **The open box:** 6 A run round inside and make 30 V at the terminals. That is all the outside can see.

**Wrong turns**
- 1.2 V: 6/5.
- 5 Ω left in parallel: then the voltage source would fix 30 V and the 5 Ω would do nothing.

**Test:** short circuit: 30/5 = 6 A ✓.

**Change one thing:** a second resistor of 20 Ω in parallel with the source: first put 5 ∥ 20 = 4 Ω together, then transform: 24 V with 4 Ω. Always collect parallel resistors **before** changing the form.

**A chain in GATE style:** 6 A ∥ 5 Ω, then 5 Ω in series, then a 10 Ω load: 30 V with 10 Ω in all; load current 30/20 = 1.5 A: three steps in the head.

**Real life:** a solar cell is nearly a current source with a large parallel resistance; a battery is nearly a voltage source with a small series one. Both can be written both ways, but one form is always the natural one.
:::remember **I beside R → I·R in series with R.**
```

```example Same outside, different inside
A 10 V source in series with 2 Ω is replaced by its equivalent 5 A source in parallel with 2 Ω. A 3 Ω load is connected in each case.
:::given
Voltage form $\given{10}$ V, $\given{2\ \Omega}$; current form $\given{5}$ A, $\given{2\ \Omega}$; load $\given{3\ \Omega}$.
:::find
Load current, and the power lost in the internal 2 Ω, for each form.
:::idea The two boxes are twins only from outside. Inside, the currents are different, so the heat inside is different too.
:::step Voltage form: $I = 10/(2 + 3)$
$2$ A
:::step Loss inside: $I^2R = 2^2\times2$
$8$ W
:::step Current form: current divider, load's share $= 5\times\dfrac{2}{2 + 3}$
$2$ A (same)
:::step Internal 2 Ω carries $5 - 2$
$3$ A
:::step Loss inside: $3^2\times2$
$18$ W
:::answer
The load gets 2 A (12 W) from both forms, but the internal losses are **8 W** and **18 W**. Equivalent outside, not inside.
:::more **The same salary, different expenses:** from outside both families look alike.

**How different can it be?** With an open terminal: voltage form: no loss at all. Current form: $5^2\times2 = 50$ W burn all the time. With a short: 50 W and 0 W. Just the opposite.

**Wrong turns**
- "Equivalent, so equal loss."
- Efficiency calculated from the transformed circuit: 12/20 = 60% for the voltage form, 12/30 = 40% for the current form.

**Rule:** after a transformation, everything **outside** the box is right: load current, load voltage, load power. For questions about the original resistor or source go back to the original drawing.

**How to find the original current afterwards:** take the terminal voltage (6 V), put it on the old circuit: $(10 - 6)/2 = 2$ A: ✓.

**The same warning holds for Thevenin and Norton:** their resistor is not a real thing you could touch.
:::remember **Transform for the load, never for the loss inside.**
```

## Why it helps

Elements combine easily only in matching pairs: series elements add, parallel elements add. A "source in series with a resistor" sitting in parallel with other branches is awkward. Transform it, and it becomes a current source in parallel with a resistor. Now **current sources in parallel simply add**, and **resistors in parallel combine**. A long chain becomes one source and one resistor.

The rule of thumb:
- Branches in **parallel** with each other? Use the **current form** (things in parallel add as currents).
- Elements in **series** in one loop? Use the **voltage form** (things in series add as voltages).

![Example: (a) as given; (b) the 15 V and 4 Ω turned into 3.75 A and 4 Ω; (c) the two current sources added](fig:c2-transform-steps)

```example One node fed by two sources
A 15 V source with 4 Ω in series feeds a node X. From X to ground there are: a 2 Ω resistor, a 6 A current source feeding X, and a 3 Ω + 5 Ω path.
:::given
$\given{15}$ V with $\given{4\ \Omega}$; $\given{2\ \Omega}$; $\given{6}$ A into X; $\given{3} + \given{5}$ Ω.
:::find
$\find{I_5}$, the current in the 5 Ω.
:::idea A voltage source and a current source feed the same point. Turn the first into a current source; then currents simply add and one divider is left.
:::step Transform 15 V with 4 Ω: $15/4$
$3.75$ A in parallel with 4 Ω (panel b)
:::step Current sources in parallel add: $3.75 + 6$
$9.75$ A into X (panel c)
:::step The 3 Ω + 5 Ω path in series
$8\ \Omega$
:::step Now 9.75 A divides among 4 Ω, 2 Ω, 8 Ω. Conductances in eighths: $2, 4, 1$; total
$7$ eighths
:::step Share of the 8 Ω path: $9.75\times\tfrac17$
$\dfrac{39}{28} \approx \ans{1.39\text{ A}}$
:::answer
About 1.39 A through the 5 Ω (it is in series with the 3 Ω, so the 8 Ω path's current is the 5 Ω's current). This is the same divider as in lesson 3.
:::more **Four streams into one lake:** as currents they simply add; then the lake drains through all pipes.

**By nodal analysis as a check:** $\dfrac{V - 15}{4} + \dfrac V2 + \dfrac V8 = 6$; × 8: $2V - 30 + 4V + V = 48$: V = 78/7 = 11.14 V; /8 = 1.39 A ✓. The same work: transformation is nodal analysis in pictures.

**Wrong turns**
- 15 V added to 6 A.
- The 4 Ω forgotten after the transformation: it now stands beside the others and takes current: shares 4 : 1 of 5 instead of 1 of 7.
- 3 + 5 treated as two branches.

**Current in the original 4 Ω:** go back: $(15 - 11.14)/4 = 0.96$ A, not the 2.79 A of the transformed picture.

**Hint for choosing:** current sources already there and branches side by side: current form. That is the case here.
:::remember **Many branches on one node: make them all current sources.**
```

```example Two current sources become one loop
A 5 A current source in parallel with 4 Ω forms the left end, and a 10 A source in parallel with 6 Ω forms the right end; both current sources feed the top wire. A 5 Ω resistor joins the two top nodes; the bottom wire is common.
:::given
Left: $\given{5}$ A ∥ $\given{4\ \Omega}$; right: $\given{10}$ A ∥ $\given{6\ \Omega}$; middle $\given{5\ \Omega}$.
:::find
The current in the $\find{5\ \Omega}$.
:::idea Two ends with current sources and a resistor between. As voltage sources everything becomes one loop, and one loop is easy.
:::step Left end to voltage form: $5\times4$
$20$ V in series with 4 Ω, + at the top
:::step Right end: $10\times6$
$60$ V in series with 6 Ω, + at the top
:::step Now one loop. Both + ends face the top, so the sources oppose: net push $60 - 20$
$40$ V
:::step Total resistance round the loop: $4 + 5 + 6$
$15\ \Omega$
:::step $I = 40/15$
$\ans{2.67\text{ A}}$
:::answer
About 2.67 A through the 5 Ω, flowing from the 10 A (stronger) side towards the 5 A side.
:::more **Two pumps facing each other through one pipe:** the stronger one wins, only the difference moves water.

**Wrong turns**
- 80 V: sources added: both + ends are up, so round the loop one is walked from − to +, the other from + to −.
- 15 A − 5 A and divider: no, the resistors 4 and 6 Ω take part of the currents.
- 4 and 6 Ω in parallel: they are in different ends.

**Node voltages:** left 20 + 2.67 × 4 = 30.7 V, right 60 − 2.67 × 6 = 44 V: difference 13.3 = 2.67 × 5 ✓.

**Back in the original:** 4 Ω carries 30.7/4 = 7.67 A = 5 + 2.67 ✓: a nice check.

**Change one thing:** the right source turned round: 20 + 60 = 80 V: 5.33 A.

**No current in the middle** if both ends have the same open voltage: 5 × 4 = 10 × R: R = 2 Ω: like a balanced bridge.
:::remember **In a chain: make them all voltage sources.**
```

## Millman's theorem: many sources in parallel

A common pattern: several branches, each "$E_k$ in series with $R_k$", all connected between the **same two nodes**. (Think of several batteries, each with its own internal resistance, charging one bus.) We want the voltage $V$ between the two nodes.

![Several source branches between the same two nodes; each branch sends (E_k − V)/R_k into the top node](fig:c2-millman)

**Deriving it with KCL.** Take the bottom node as 0 V and the top node as $V$. Take each $E_k$ with its + towards the top node.

1. In branch $k$, the resistor $R_k$ has $E_k$ at its lower end and $V$ at its upper end. So the voltage across it is $E_k - V$, and the current it sends **up** into the top node is $\dfrac{E_k - V}{R_k}$.
2. KCL at the top node: all these currents together (plus any current sources $I_j$ feeding the node) must add to zero:
$$\sum_k \frac{E_k - V}{R_k} + \sum_j I_j = 0$$
3. Write $G_k = 1/R_k$ and open the bracket: $\sum E_kG_k - V\sum G_k + \sum I_j = 0$.
4. Solve for $V$.

```formula
**Millman's theorem:**
$$V = \frac{\dfrac{E_1}{R_1} + \dfrac{E_2}{R_2} + \dots + \sum I_j}{\dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots} = \frac{\sum E_kG_k + \sum I_j}{\sum G_k}$$
$E_k$ positive when its + faces the top node; $I_j$ positive when it feeds the top node.
```

It is just source transformation done for all branches at once: each branch becomes a current source $E_k/R_k$ in parallel with $R_k$; the current sources add (the top line); the resistors combine in parallel (the bottom line gives $1/R_{parallel}$); and $V = (\text{total current})\times R_{parallel}$.

Special branches:
- A branch that is **only a resistor** has $E = 0$. It adds to the bottom, not the top.
- A **current source** branch adds its current directly to the top. It adds nothing to the bottom (an ideal current source has infinite resistance, so zero conductance).

**Sense check.** When every branch has a voltage source and there are no current sources, $V$ is a **weighted average** of the $E_k$ (weights $G_k$). So it must lie between the smallest and the largest $E_k$.

```example Four batteries and a load (Millman)
Four branches, each a battery with a series resistor: 200 V with 50 Ω, 160 V with 40 Ω, 100 V with 25 Ω, 80 V with 20 Ω; and a fifth branch of 20 Ω only. All + terminals face the top bus.
:::given
$\given{200/50}$, $\given{160/40}$, $\given{100/25}$, $\given{80/20}$ (V/Ω), and $\given{20\ \Omega}$ alone.
:::find
The bus voltage $\find{V}$ and the current in the plain 20 Ω.
:::idea Every battery tries to push the bus to its own voltage; the easier its path, the stronger its word. The bus settles at the fair mean.
:::step Each battery branch gives $E/R$: $200/50$, $160/40$, $100/25$, $80/20$
$4$ A each
:::step Top: $4\times4$
$16$ A
:::step Bottom: $\tfrac1{50} + \tfrac1{40} + \tfrac1{25} + \tfrac1{20} + \tfrac1{20}$
$0.02 + 0.025 + 0.04 + 0.05 + 0.05$
:::step Add
$0.185$ S
:::step $V = 16/0.185$
$\approx \ans{86.5\text{ V}}$
:::step Plain 20 Ω: $86.5/20$
$\approx \ans{4.32\text{ A}}$
:::answer
About 86.5 V on the bus and 4.32 A in the 20 Ω load. (Not a weighted average of the batteries here, because the plain 20 Ω branch pulls the voltage down.)
:::more **A committee:** each member wants his own voltage and has as many votes as siemens. The plain resistor votes for 0 V.

**Without the plain resistor:** 16/0.135 = 118.5 V: a true weighted mean between 80 and 200 ✓. With it: 86.5.

**Wrong turns**
- Plain 20 Ω left out below.
- The mean of the four voltages: 135 V.
- Signs: a battery with its + at the bottom comes in with a minus on top.

**Single battery currents:** $\dfrac{200 - 86.5}{50} = 2.27$; 1.84; 0.54; $\dfrac{80 - 86.5}{20} = -0.32$ A: the 80 V battery is being **charged**. Sum 4.32 ✓ = load current.

**So mixing old and new batteries in parallel is bad:** the weaker one eats from the others.

**Dual form:** current sources in series, each with a parallel resistor: $I = \dfrac{\sum IR}{\sum R}$.

**In three-phase:** the shift of the star point without a neutral is just this formula with complex numbers.
:::remember **Millman: sum of E/R ÷ sum of 1/R.** A plain resistor counts only below.
```

```example Two sources and one middle resistor
8 V with 12 Ω and 2 V with 8 Ω, both + towards node M, and an 8 Ω from M to the bottom node N.
:::given
$\given{8}$ V, $\given{12\ \Omega}$; $\given{2}$ V, $\given{8\ \Omega}$; $\given{8\ \Omega}$ alone.
:::find
$\find{V_M}$ and the current in the middle 8 Ω.
:::idea The same mean with two batteries and a plain resistor. Choose a common denominator and the fractions disappear.
:::step Work in 24ths: $\tfrac1{12} = \tfrac{2}{24}$, $\tfrac18 = \tfrac{3}{24}$
unit $= \tfrac1{24}$ S
:::step Top: $8\times\tfrac{2}{24} + 2\times\tfrac{3}{24}$
$\tfrac{16}{24} + \tfrac{6}{24} = \tfrac{22}{24}$
:::step Bottom: $\tfrac{2}{24} + \tfrac{3}{24} + \tfrac{3}{24}$
$\tfrac{8}{24}$
:::step $V_M$ = top ÷ bottom (the 24ths cancel)
$22/8 = \ans{2.75\text{ V}}$
:::step Middle 8 Ω: $2.75/8$
$\approx \ans{0.34\text{ A}}$ from M to N
:::answer
$V_M = 2.75$ V; about 0.34 A flows down the middle 8 Ω.
:::more **The bus asks three neighbours:** 8 V with a weak voice, 2 V with a stronger one, and 0 V with the same: the result lies at 2.75 V: above 2, far below 8.

**Wrong turns**
- $\dfrac{8 + 2}{2} = 5$ V.
- Middle resistor forgotten: 22/5 = 4.4 V.

**Battery currents:** $(8 - 2.75)/12 = 0.4375$ A out of the first; $(2 - 2.75)/8 = -0.094$ A: the second is being charged. Sum 0.344 = middle ✓.

**With mesh analysis** two equations; Millman: one fraction. Whenever a circuit has only **two** principal nodes, Millman is the fastest tool.

**The trick with 24ths:** multiply top and bottom by the least common multiple of the resistors: top 2 × 8 + 3 × 2 = 22; bottom 2 + 3 + 3 = 8. Written in one line.

**Change one thing:** second battery turned round: (16 − 6)/8 = 1.25 V.
:::remember **Work in 24ths: top 22, bottom 8.**
```

```example A quick Millman
Three branches between the same two nodes: 12 V with 3 Ω, 6 V with 6 Ω (both + towards the top), and a 6 Ω resistor alone.
:::given
$\given{12/3}$, $\given{6/6}$ (V/Ω), and $\given{6\ \Omega}$.
:::find
$\find{V}$ of the top node.
:::idea Add what each source would push into a short, then divide by all conductances.
:::step Top: $12/3 + 6/6$
$4 + 1 = 5$ A
:::step Bottom: $\tfrac13 + \tfrac16 + \tfrac16$ (in sixths: $2 + 1 + 1$)
$\tfrac46 = \tfrac23$ S
:::step $V = 5\div\tfrac23 = 5\times\tfrac32$
$\ans{7.5\text{ V}}$
:::answer
7.5 V. Sense check: it lies below the larger source (12 V), and the plain resistor pulls it down, as it should ✓.
:::more **One line in the exam:** multiply all by 6: top: 2 × 12 + 1 × 6 = 30; bottom: 2 + 1 + 1 = 4: 7.5 ✓.

**Wrong turns**
- 10 V: plain resistor left out (30/3).
- 9 V: mean of 12 and 6.

**Is the sense check strict?** The value must lie between the lowest (0 V of the plain branch) and the highest (12 V). An answer outside is surely wrong. The branch with the smallest resistance pulls the strongest, but the result need not be closest to it (here 7.5 V is nearer to 6 V).

**Currents:** $(12 - 7.5)/3 = 1.5$ A, $(6 - 7.5)/6 = -0.25$ A, $7.5/6 = 1.25$ A: 1.5 = 0.25 + 1.25 ✓.

**A current source as an extra branch** (say 2 A into the node): simply add 2 to the top: 7/0.667 = 10.5 V; a resistor in series with it would not count below.

**With a capacitor branch in dc steady state:** infinite resistance: neither above nor below.
:::remember **The plain resistor pulls the voltage down.**
```

## Without a calculator
<!-- gate: skip -->

- Look for "$E$/$R$" pairs that give equal or round currents (200/50 = 160/40 = 4 A).
- Work with conductances in a common unit: for 12 Ω and 8 Ω, use $\tfrac1{24}$ S as the unit.
- Check the result lies between the smallest and the largest source voltage when every branch has a source (a weighted average must).
- Parallel branches: current form. One loop: voltage form.

## How the exam asks it

```remember
- $E$ in series with $R$ ⇔ $E/R$ in parallel with the **same** $R$; arrow towards the old + terminal.
- Equivalent only for the outside circuit; the internal losses differ.
- Ideal sources (no $R$) cannot be transformed.
- Millman: $V = \dfrac{\sum E_kG_k + \sum I_j}{\sum G_k}$ for branches across the same two nodes; a plain resistor adds only to the bottom, a current source only to the top.
```

```watchout
- Do not change $R$ when transforming: series $R$ in one form becomes parallel $R$ in the other, same value.
- Get the arrow direction from the + terminal; a wrong arrow flips the sign of everything after.
- Do not use the transformed circuit to find the power **inside** the source.
```

**Typical GATE-style question:** A 5 A current source in parallel with 4 Ω becomes (A) 20 V in series with 4 Ω (B) 1.25 V in series with 4 Ω (C) 20 V in parallel with 4 Ω (D) 5 V in series with 4 Ω. Answer: (A), $E = I_sR = 5\times4$.
