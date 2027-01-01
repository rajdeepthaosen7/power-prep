## Why dividers save time

Most exam questions do not ask for every current and voltage in a circuit. They ask for **one** of them: the voltage across one resistor, or the current in one branch. The two divider rules give that one answer in one line, without finding everything else first. Both are just Ohm's law plus the series or parallel rule from lesson 2, so we derive them first and then use them.

![Voltage divider (left) and current divider (right)](fig:c2-dividers)

## The voltage divider

Two resistors $R_1$ and $R_2$ in **series** across a voltage $V$. We want the voltage $V_1$ across $R_1$ alone.

**Deriving it.**

1. Series: the same current flows in both, and the total resistance is $R_1 + R_2$. So $I = \dfrac{V}{R_1 + R_2}$.
2. Ohm's law for $R_1$ alone: $V_1 = IR_1$.
3. Put in $I$: $V_1 = \dfrac{V}{R_1 + R_2}\times R_1$.

```formula
**Voltage divider** (resistors in series):
$$V_1 = V\,\frac{R_1}{R_1 + R_2}, \qquad V_2 = V\,\frac{R_2}{R_1 + R_2}$$
For $n$ resistors in series: $V_k = V\,\dfrac{R_k}{R_1 + R_2 + \dots + R_n}$
```

In words: **the voltage divides in the ratio of the resistances.** The bigger resistor takes the bigger share. The fraction $R_1/(R_1 + R_2)$ is "my resistance out of the total resistance".

Why should this be so? Think of water pushed through a long pipe made of sections, some narrow and some wide. The pressure falls steadily along the pipe, and it falls most in the narrow (high-resistance) sections, where the friction is largest. Draw the potential along a series string against "ohms passed so far" and you get a straight line: equal ohms always eat equal volts, because the current is the same everywhere.

![Potential along a series string of 2, 3 and 5 Ω across 20 V: a straight line, so each resistor's share is in proportion to its ohms](fig:c2-potential-steps)

```example Voltage across one resistor
80 Ω and 20 Ω are in series across 25 V.
:::given
$\given{R_1 = 80\ \Omega}$, $\given{R_2 = 20\ \Omega}$, $\given{V = 25}$ V.
:::find
$\find{V_{80}}$ and $\find{V_{20}}$.
:::idea The voltage is shared like the ohms. 80 of 100 ohms get 80% of the volts.
:::step Total resistance: $80 + 20$
$100\ \Omega$
:::step Fraction for the 80 Ω: $80/100$
$0.8$
:::step $V_{80} = 25\times0.8$
$\ans{20\text{ V}}$
:::step $V_{20} = 25 - 20$ (KVL)
$\ans{5\text{ V}}$
:::answer
20 V and 5 V. Ratio check: $80 : 20 = 4 : 1$, and $20 : 5 = 4 : 1$ ✓.
:::more **Sharing a bill by size:** whoever has 80 of 100 shares pays 80%.

**Wrong turns**
- 5 V for the 80 Ω: the **other** resistor on top: this is the rule for current, not for voltage.
- 25 × 80 / 20: divided by the other instead of by the sum.

**Without the formula:** current 25/100 = 0.25 A; 0.25 × 80 = 20 V ✓. The divider is only Ohm's law done twice.

**With three resistors** the same rule holds: my ohms over all ohms.

**Where you meet it**
- a potentiometer: the slider divides one resistor in two parts
- the bias of a transistor: 12 V, 47 kΩ and 10 kΩ: 2.1 V
- multimeters: series resistor and coil
- in ac with impedances: the same formula with complex numbers

**When is it not allowed?** If something draws current from the middle point. Then put that load in parallel with the lower resistor first: example 4.
:::remember **My ohms ÷ all ohms.**
```

```example All resistors halved
$n$ identical resistors $R$ are in series across a d.c. voltage $V$. Every resistor is then replaced by one of value $R/2$.
:::given
$n$ equal resistors, first $\given{R}$ each, then $\given{R/2}$ each, supply $\given{V}$.
:::find
The voltage across each resistor after the change.
:::idea If everybody becomes half, the shares stay the same. Only the current changes.
:::step Divider for one resistor out of $n$ equal ones: $V\times\dfrac{R}{nR}$
$V/n$
:::step After halving: $V\times\dfrac{R/2}{n\cdot R/2}$
$V/n$ (the $R/2$ cancels)
:::answer
Still $\ans{V/n}$. The share depends only on the **ratio** of the resistances, and halving all of them keeps every ratio. Only the current changes (it doubles).
:::more **Everybody's height halved in a photo:** nobody becomes taller compared with the others.

**Wrong turns**
- V/2n: "half the resistance, half the voltage": true only if the **current** stayed the same. It doubles.
- 2V/n.

**Proof without any formula:** n equal resistors must share V equally, whatever their value. So V/n before and after.

**What does change?** Current: $\dfrac{V}{nR} \to \dfrac{2V}{nR}$. Power of each: doubles: $\dfrac{(V/n)^2}{R/2}$.

**Change one thing:** only **one** of them is halved: its share is $\dfrac{0.5}{n - 0.5}V$, less than V/n, and all others get a little more: $\dfrac{1}{n - 0.5}V$.

**Use in exams:** if the question asks for a ratio, a voltage share or a transfer function without load, you may scale all resistors to easy numbers: 47 kΩ and 94 kΩ become 1 and 2.
:::remember **A share depends on ratios only.**
```

### Capacitors divide the other way

Two capacitors $C_1$ and $C_2$ in series across $V$. Series capacitors carry the same current for the same time, so they hold the **same charge** $Q$ (lesson 2). Then:

1. Each voltage is $V_1 = Q/C_1$, $V_2 = Q/C_2$.
2. KVL: $V = \dfrac{Q}{C_1} + \dfrac{Q}{C_2} = Q\,\dfrac{C_1 + C_2}{C_1C_2}$, so $Q = V\,\dfrac{C_1C_2}{C_1 + C_2}$.
3. Then $V_1 = \dfrac{Q}{C_1} = V\,\dfrac{C_2}{C_1 + C_2}$.

```formula
**Capacitive divider** (in series, starting uncharged):
$$V_1 = V\,\frac{C_2}{C_1 + C_2}, \qquad V_2 = V\,\frac{C_1}{C_1 + C_2}$$
The **smaller** capacitor takes the **larger** voltage.
```

This is natural once you remember that a capacitor's "opposition" goes as $1/C$: a small capacitor fills up to a high voltage with only a little charge.

```example A capacitive divider
2 µF and 6 µF capacitors, uncharged, are connected in series across 80 V.
:::given
$\given{C_1 = 2}$ µF, $\given{C_2 = 6}$ µF, $\given{V = 80}$ V.
:::find
$\find{V_1}$ across the 2 µF.
:::idea Both hold the same charge, and the smaller one rises higher for it. So the **other** one goes on top.
:::step The other capacitor goes on top: $C_2/(C_1 + C_2) = 6/(2 + 6)$
$0.75$
:::step $V_1 = 80\times0.75$
$\ans{60\text{ V}}$
:::step $V_2 = 80 - 60$
$20$ V
:::answer
60 V across the 2 µF, 20 V across the 6 µF. Check the charges: $2\times60 = 120$ µC and $6\times20 = 120$ µC, equal as series capacitors must be ✓.
:::more **Two glasses, one narrow, one wide, the same amount of water:** it stands higher in the narrow one. Charge is the water, voltage the height.

**Wrong turns**
- 20 V: own C on top: the resistor rule.
- Equal voltages, "because in series": equal **charge**.

**Way through the charge:** $C_{eq} = \dfrac{2\times6}{8} = 1.5$ µF; $Q = 1.5\times80 = 120$ µC; $V_1 = 120/2 = 60$ V ✓.

**The condition:** both uncharged at the start. If one had a voltage before, the charges are not equal: then use KVL with the start values.

**Energy:** $\frac12\times2\times60^2 = 3600$ µJ and $\frac12\times6\times20^2 = 1200$ µJ: the small one stores more.

**In practice:** insulator strings are such dividers: the disc next to the line gets the most voltage. A capacitive voltage transformer (CVT) uses a small C on top and a large C below to bring 220 kV down to some kV.
:::remember **C divider: the other C ÷ sum.**
```

### A loaded divider

A divider is often used to make a smaller voltage for something else: a lamp, a meter, an amplifier input. That "something" is a **load** resistance $R_L$ across $R_2$. The load is in **parallel** with $R_2$, so the divider is changed:

1. Replace $R_2$ by $R_2 \parallel R_L$.
2. Divide as before: $V_{out} = V\,\dfrac{R_2 \parallel R_L}{R_1 + R_2 \parallel R_L}$.

Since $R_2 \parallel R_L$ is smaller than $R_2$ (parallel is smaller than the smallest), the lower part's share falls. **A load always lowers the output voltage.** The effect is small only when $R_L$ is much larger than $R_2$, which is why a good voltmeter has a very high resistance.

![A divider before and after a load is connected: the lower half becomes 10 kΩ in parallel with 10 kΩ = 5 kΩ, so the output falls from 6 V to 4 V](fig:c2-loaded-divider)

```example Loading a divider
10 kΩ and 10 kΩ in series across 12 V. A 10 kΩ load is then connected across the lower one.
:::given
$\given{R_1 = R_2 = 10}$ kΩ, $\given{V = 12}$ V, $\given{R_L = 10}$ kΩ.
:::find
$\find{V_{out}}$ without and with the load.
:::idea The load lies beside the lower resistor and makes that part smaller. So its share of the voltage falls.
:::step No load: $12\times10/20$
$6$ V
:::step With load, lower part: $10 \parallel 10$ (equal pair: half)
$5$ kΩ
:::step Total: $10 + 5$
$15$ kΩ
:::step $V_{out} = 12\times5/15$
$\ans{4\text{ V}}$
:::answer
The output falls from 6 V to 4 V when the load is connected.
:::more **Two people carry a sack, and a third one leans on one of them:** the lower part becomes "weaker" and gives way.

**Wrong turns**
- 6 V: "the divider gives half": only without load.
- Adding the load in series: 30 kΩ: also 4 V here by chance! ($12\times10/30$.) With other numbers it is wrong: load 5 kΩ: right is 3 V, this way gives 2.4 V.

**Thevenin way:** open voltage 6 V, inner resistance 10 ∥ 10 = 5 kΩ: with 10 kΩ load: $6\times\dfrac{10}{15} = 4$ V ✓. For several loads this is much quicker: 1 kΩ: 1 V; 100 kΩ: 5.71 V.

**Rule of design:** the divider's own current should be about ten times the load's current. Then the voltage falls by less than 10%.

**Why not always small resistors, then?** They waste power: 100 Ω + 100 Ω on 12 V: 0.72 W all the time. So real supplies use a regulator chip instead of a divider.
:::remember **Loading a divider lowers its output.**
```

```example A voltmeter that loads the circuit
Two 50 Ω resistors in series are across 100 V. A voltmeter of resistance 50 Ω is connected across the lower resistor.
:::given
$\given{50}$ Ω and $\given{50}$ Ω across $\given{100}$ V; meter $\given{50\ \Omega}$.
:::find
The meter reading.
:::idea A voltmeter is a resistor too. Here it is as small as the thing it measures, so it changes the circuit while measuring.
:::step The true voltage (no meter): $100\times50/100$
$50$ V
:::step With the meter, lower part: $50 \parallel 50$
$25\ \Omega$
:::step Total: $50 + 25$
$75\ \Omega$
:::step Reading $= 100\times25/75$
$\ans{33.3\text{ V}}$
:::answer
The meter reads about 33.3 V instead of the true 50 V. A meter whose resistance is not much larger than the circuit's resistances changes what it measures.
:::more **A thick thermometer in a small cup of tea** cools the tea while measuring it.

**Wrong turns**
- 50 V: an ideal meter.
- $100\times\dfrac{50}{150}$: 33.3: right by luck (load in series): the same coincidence as before with three equal resistors.

**By Thevenin:** 50 V behind 25 Ω; meter 50 Ω: $50\times\dfrac{50}{75} = 33.3$ ✓. Error: −33%.

**How good must a meter be?** Error ≈ $\dfrac{R_{th}}{R_{th} + R_m}$: for 1%: $R_m$ about 100 times $R_{th}$: here 2.5 kΩ. A digital meter with 10 MΩ is good up to circuits of 100 kΩ.

**Two meters in turn:** first across the upper, then across the lower: 33.3 + 33.3 = 66.7 V, not 100: a well-known puzzle: "why do the readings not add up?" Because each reading changed the circuit.

**The ammeter is the opposite:** it must be very small.
:::remember **Meter resistance: at least 100 times larger.**
```

## The current divider

Two resistors $R_1$ and $R_2$ in **parallel**, with a total current $I$ entering. We want $I_1$, the current in $R_1$.

**Deriving it.**

1. Parallel: both have the same voltage, and the combination is $R_1 \parallel R_2 = \dfrac{R_1R_2}{R_1 + R_2}$. So $V = I\,\dfrac{R_1R_2}{R_1 + R_2}$.
2. Ohm's law for $R_1$: $I_1 = \dfrac{V}{R_1}$.
3. Put in $V$: $I_1 = \dfrac{I}{R_1}\cdot\dfrac{R_1R_2}{R_1 + R_2}$. The $R_1$ cancels: $I_1 = I\,\dfrac{R_2}{R_1 + R_2}$.

```formula
**Current divider** (two resistors in parallel):
$$I_1 = I\,\frac{R_2}{R_1 + R_2}, \qquad I_2 = I\,\frac{R_1}{R_1 + R_2}$$
Note the **cross-over**: the current in $R_1$ has $R_2$ on top.
```

**The current divides in the inverse ratio of the resistances**: the smaller resistor takes the larger current. Two water pipes side by side between the same two tanks: the wider pipe (smaller resistance) carries more water. The cross-over is what makes "smaller $R$, bigger share" come out right: $I_1$ is big when the **other** resistor $R_2$ is big.

**With conductances it looks like the voltage divider.** For any number of branches in parallel, the common voltage is $V = I/G_{total}$ (with $G = 1/R$, lesson 2). Each branch takes $I_k = G_kV$. So
$$I_k = I\,\frac{G_k}{G_1 + G_2 + \dots}$$
"My conductance out of the total conductance", exactly the mirror of the voltage divider. Use this form for three or more branches, where the cross-over form does not work.

```formula
**Current divider, any number of branches:**
$$I_k = I\,\frac{G_k}{G_1 + G_2 + \dots + G_n}, \qquad G = \frac1R$$
```

```example Two branches
12 A enters a 4 Ω and a 2 Ω in parallel.
:::given
$\given{I = 12}$ A, $\given{R_1 = 4\ \Omega}$, $\given{R_2 = 2\ \Omega}$.
:::find
$\find{I_4}$ and $\find{I_2}$.
:::idea Two roads: more cars take the easier one. The share of one branch has the resistance of the **other** on top.
:::step Cross-over for the 4 Ω: $12\times\dfrac{2}{4 + 2}$
$12\times\dfrac{2}{6}$
:::step Multiply
$\ans{4\text{ A}}$
:::step The rest goes through the 2 Ω: $12 - 4$ (KCL)
$\ans{8\text{ A}}$
:::answer
4 A in the 4 Ω, 8 A in the 2 Ω. Check: both have the same voltage, $4\times4 = 16$ V and $8\times2 = 16$ V ✓.
:::more **Two counters in a shop:** the clerk at one is twice as fast, so he serves twice as many people.

**Wrong turns**
- 8 A in the 4 Ω: own resistance on top: the voltage rule used for currents.
- 6 A each.

**By voltage:** 4 ∥ 2 = 1.333 Ω; × 12 = 16 V; 16/4 = 4 A ✓. If you are unsure of the formula, take this way: it cannot go wrong.

**By ratio:** 1 : 2 of 12 A: 4 and 8 ✓. For two branches this is the fastest.

**Limits:** if one branch is 0 Ω, it takes everything: $12\times\dfrac{2}{0 + 2} = 12$ ✓ for the 0 Ω branch. Such a test tells at once whether you put the right resistor on top.

**In ac:** the same with impedances, and the two currents can each be **larger** than the total when L and C are in parallel: resonance.
:::remember **I divider: the other R ÷ sum.**
```

```example Three branches, by conductances
9.75 A enters three parallel branches of 4 Ω, 2 Ω and 8 Ω.
:::given
$\given{I = 9.75}$ A; $\given{4}$, $\given{2}$, $\given{8}$ Ω in parallel.
:::find
$\find{I_8}$, the current in the 8 Ω.
:::idea With three roads "the other one" does not work any more. Use conductances: each takes its part of the total ease.
:::step Conductances in eighths of a siemens: $\tfrac14 = \tfrac28$, $\tfrac12 = \tfrac48$, $\tfrac18$
$2, 4, 1$ eighths
:::step Total: $2 + 4 + 1$
$7$ eighths
:::step The 8 Ω's share: $1$ eighth out of $7$
$\tfrac17$
:::step $I_8 = 9.75\times\tfrac17$
$\dfrac{9.75}{7} = \dfrac{39}{28} \approx \ans{1.39\text{ A}}$
:::answer
About 1.39 A. The 8 Ω, the largest resistor, takes the smallest share ✓.
:::more **Three roads:** each takes a share by its width. "The other one" makes no sense with two others.

**Wrong turns**
- $9.75\times\dfrac{4 + 2}{14}$: the sum of the others on top: a made-up formula.
- Pair by pair wrongly: allowed is: 4 ∥ 2 = 1.333; then the two-branch rule: $9.75\times\dfrac{1.333}{9.333} = 1.39$ ✓.

**All three:** 2, 4, 1 parts of 7: 2.79, 5.57 and 1.39 A: sum 9.75 ✓.

**Voltage:** 1.39 × 8 = 11.1 V.

**How to do it in the head:** take the least common multiple of the resistors (8), divide it by each resistor: 2, 4, 1. These are the shares. For 3, 4, 6: LCM 12: 4, 3, 2.

**Where it comes back:** in the next lesson the same circuit appears after a source transformation. And in power systems parallel transformers share the load by their admittances.
:::remember **G of the branch ÷ total G.**
```

## Using power ratios (very common in APSC and GATE)

Power can be shared out without finding any current at all.

- **Series** (same current): $P = I^2R$ with $I$ the same, so **$P$ is in proportion to $R$**. If one resistor's power $P_1$ is known, another's is $P_1\,\dfrac{R_2}{R_1}$.
- **Parallel** (same voltage): $P = V^2/R$ with $V$ the same, so **$P$ is in proportion to $1/R$**.

Heat in calories per second is just power in another unit, so the same ratios hold.

```example Heat shared in a series pair
A 4 Ω and a 12 Ω are in series. The 4 Ω dissipates 8 W.
:::given
$\given{4\ \Omega}$: $\given{8}$ W; in series with $\given{12\ \Omega}$.
:::find
$\find{P_{12}}$.
:::idea Same current in both, so the heat goes with the ohms: three times the ohms, three times the heat.
:::step Series: $P$ in proportion to $R$. Ratio $12/4$
$3$
:::step $P_{12} = 8\times3$
$\ans{24\text{ W}}$
:::answer
24 W. Check: $I^2 = 8/4 = 2$, so $P_{12} = 2\times12 = 24$ W ✓.
:::more **One rope, two knots:** the same pull goes through both. The rougher knot gets hotter.

**Wrong turns**
- 2.67 W: 8/3: the parallel rule.
- 72 W: ratio squared: the current is common, so R appears once.

**Everything from one number:** $I^2 = 2$, I = 1.414 A; voltages 5.66 V and 17 V; total 32 W = 2 × 16 ✓. For the power ratio you never needed the ugly root.

**Change one thing:** the 12 Ω replaced by 4 Ω at the same supply voltage (22.6 V): current rises to 2.83 A: each gets 32 W: so the 4 Ω heats up four times. Changing one resistor changes the others too!

**In a house:** a bad contact in series with a heater: 0.5 Ω at 10 A: 50 W in one tiny screw: it glows. Series heat goes where the resistance is: that is how fires begin.
:::remember **Series: P ∝ R.**
```

```example Heat in a mixed group (GATE 2016 type)
A 4 Ω and a 6 Ω are in series, and this pair is in parallel with a 5 Ω. The 5 Ω produces 10 calories of heat per second.
:::given
Branch 1: $\given{4} + \given{6}$ Ω; branch 2: $\given{5\ \Omega}$ with $\given{10}$ cal/s.
:::find
Heat in the $\find{4\ \Omega}$.
:::idea Two steps: first share between the branches (same voltage: 1/R), then inside the branch (same current: R).
:::step The two branches are in parallel, so they have the same $V$. For the 5 Ω, $V^2 = P\times R$ (in heat units)
$V^2 = 10\times5 = 50$
:::step Heat in the 4 + 6 branch: $V^2/10$
$50/10 = 5$ cal/s
:::step Inside that branch (series) heat goes as $R$: the 4 Ω's share is $4/(4 + 6)$
$0.4$
:::step Heat in the 4 Ω: $5\times0.4$
$\ans{2\text{ cal/s}}$
:::answer
2 calories per second. Sense check: the 6 Ω gets $5 - 2 = 3$ cal/s, and $2 : 3 = 4 : 6$ ✓.
:::more **Two rooms, then two people in one room:** first share between the rooms, then inside.

**Wrong turns**
- 8 cal/s: 10 × 4/5: the 4 Ω compared directly with the 5 Ω: neither the same voltage nor the same current.
- 12.5: 10 × 5/4.

**In currents:** the 5 Ω branch has twice the current of the 10 Ω branch. 5 Ω: $4x\cdot5 = 20x = 10$; 4 Ω: $x\cdot4 = 2$ ✓ (x = square of the smaller current).

**One formula:** $\dfrac{P_4}{P_5} = \left(\dfrac{I_1}{I_2}\right)^2\dfrac45 = \dfrac14\times\dfrac45 = \dfrac15$ ✓.

**Units:** calories or watts: a ratio does not care. In watts: 10 cal/s = 42 W.

**General method for mixed groups:** go down the tree: at each fork ask "same V or same I?" Write the shares on the drawing: total 15 : 10 to the 5 Ω, 5 to the branch, of which 2 and 3.
:::remember **Between branches 1/R, inside a branch R.**
```

## Finding an unknown resistor

Many questions give one current and ask for a resistor. Work **backwards** with Ohm's law, KCL and KVL, one element at a time, starting from the element whose current or voltage you know.

![Working back from the known current in R; the coloured values check the option R = 7 Ω](fig:c2-unknown-r)

```example An unknown resistor from one current
A 100 V source feeds a 12 Ω series resistor, followed by a 14 Ω in parallel with $R$. The current in $R$ is 4 A.
:::given
$\given{100}$ V, $\given{12\ \Omega}$ in series, $\given{14\ \Omega} \parallel R$, $\given{I_R = 4}$ A.
:::find
$\find{R}$.
:::idea Only R is unknown. Say every current with R, then let the voltages add to 100. In an exam try the options: the right one fits at once.
:::step Voltage across the parallel pair (Ohm's law for $R$)
$4R$
:::step Current in the 14 Ω
$4R/14$
:::step Source current (KCL)
$4 + 4R/14$
:::step KVL: $100 = 12\times(\text{source current}) + 4R$
$100 = 48 + \dfrac{48R}{14} + 4R$
:::step Take 48 across: $100 - 48$
$52 = \dfrac{48R}{14} + 4R$
:::step Write $4R$ as $\dfrac{56R}{14}$ and add
$52 = \dfrac{104R}{14}$
:::step Solve: $R = 52\times14/104$
$R = 14/2 = \ans{7\ \Omega}$
:::answer
$R = 7$ Ω.
Faster: **test the options.** With $R = 7$: pair voltage $4\times7 = 28$ V; current in 14 Ω is $28/14 = 2$ A; total 6 A; drop in 12 Ω is $6\times12 = 72$ V; $72 + 28 = 100$ ✓.
:::more **Follow the known footprint:** the 4 A is the only known current. From it one can say everything with R.

**Second way, by balance:** the source current is $\dfrac{100 - V}{12}$, where V = 4R is the pair's voltage: $\dfrac{100 - V}{12} = \dfrac{V}{14} + 4$. Multiply by 84: $700 - 7V = 6V + 336$: V = 28 V, R = 7 ✓. With the node voltage as unknown, no product appears: shorter.

**Wrong turns**
- $R = \dfrac{100 - 12\times4}{4} = 13$: the current of the 14 Ω forgotten.
- 14 Ω in series.

**Is there more than one answer?** With a given **power** instead of a current there often is: a quadratic. With a current only one.

**Testing options in 20 seconds:** 7 Ω: 28 V, 2 A, 6 A, 72 V: sum 100 ✓. Start with a middle option: if the sum comes out too large, R must be smaller. In GATE questions of the number type you need the algebra.
:::remember **From the known current outward: V, I, total I, total V.**
```

## Without a calculator
<!-- gate: skip -->

- Divider answers are fractions of the supply: write the ratio first (80 : 20 = 4 : 1, so 4/5 of 25 V).
- For three or more parallel branches, write conductances over a common denominator (eighths, twelfths) and count.
- For unknown resistors, put each option back in; one fits in a few seconds.
- Check: in a voltage divider each part is less than $V$; in a current divider each part is less than $I$.

## How the exam asks it

```remember
- Voltage divider (series): $V_k = V\dfrac{R_k}{\sum R}$; bigger $R$, bigger share; scaling every $R$ changes nothing.
- Capacitors in series: $V_1 = V\dfrac{C_2}{C_1 + C_2}$; the smaller $C$ takes the larger voltage.
- A load across a divider lowers the output: replace the lower resistor by its parallel combination with the load.
- Current divider (parallel, two branches): $I_1 = I\dfrac{R_2}{R_1 + R_2}$ (cross-over); smaller $R$, bigger share.
- Many branches: $I_k = I\dfrac{G_k}{\sum G}$.
- Power: series $P$ in proportion to $R$; parallel $P$ in proportion to $1/R$.
```

```watchout
- Do not use the voltage-divider form for a current divider: the current divider has the **other** resistor on top.
- The cross-over form works for **two** branches only; for more, use conductances.
- A meter or load across a divider changes the voltage it measures.
```

**Typical GATE-style question:** A 10 A current splits between 4 Ω and 6 Ω in parallel. The current in the 4 Ω resistor is (A) 4 A (B) 6 A (C) 5 A (D) 2.4 A. Answer: (B), the smaller resistor takes the larger share, $10 \times 6/10$.
