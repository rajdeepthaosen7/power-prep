## Sources controlled by another voltage or current

An independent source has a fixed value: 12 V is 12 V whatever happens. A **dependent** (controlled) source is a source whose value is set by a voltage or current **somewhere else in the circuit**. Turn up the controlling quantity and the source turns up with it, in strict proportion.

Why do we need such a thing? Because many real devices work this way. A transistor lets a small base current control a much larger collector current. An op-amp makes an output voltage that is a large multiple of a tiny input voltage. A generator's output voltage is set by its field current. None of these can be drawn with R, L, C and fixed sources alone. A dependent source is the simplest element that captures "this quantity **controls** that one".

Think of a tap and a hose. Your hand on the tap (the **control**) uses almost no energy, yet it sets how much water flows out of the hose. The water's energy comes from the mains pressure, not from your hand. A dependent source is the hose; the controlling voltage or current is your hand.

Dependent sources are drawn as a **diamond**, so you never confuse them with the circle of an independent source.

## The four kinds

The output can be a voltage or a current, and the control can be a voltage or a current. Two times two gives four kinds.

![The four dependent sources. A controlling voltage vx or current ix somewhere in the circuit sets the value of a diamond-shaped source: VCVS (μ·vx), CCVS (r·ix), VCCS (g·vx) and CCCS (β·ix).](fig:c1-four-dependent)

| Name | Output | Controlled by | Rule | Unit of the gain |
|---|---|---|---|---|
| VCVS (voltage-controlled voltage source) | voltage | a voltage $v_x$ | $v = \mu\,v_x$ | none |
| CCVS (current-controlled voltage source) | voltage | a current $i_x$ | $v = r\,i_x$ | ohm (transresistance) |
| VCCS (voltage-controlled current source) | current | a voltage $v_x$ | $i = g\,v_x$ | siemens (transconductance) |
| CCCS (current-controlled current source) | current | a current $i_x$ | $i = \beta\,i_x$ | none |

The unit of each gain is not something to learn by heart: it follows from the rule. The gain is output divided by control.

- VCVS: volts ÷ volts, so $\mu$ has **no unit**. It is a voltage gain, like an amplifier's "×100".
- CCVS: volts ÷ amperes = **ohms**. It is called a **transresistance** ("trans" because the current and voltage are at different places, unlike an ordinary resistance).
- VCCS: amperes ÷ volts = **siemens**. It is a **transconductance**. A transistor's small-signal model uses one.
- CCCS: amperes ÷ amperes, **no unit**. It is a current gain, like a transistor's $\beta$.

```definition
A **dependent source** is an ideal voltage or current source whose value is a fixed multiple of a voltage or current elsewhere in the circuit. Symbol: a **diamond**, with + and − for a voltage output or an arrow for a current output.
- A dependent **voltage** source behaves exactly like an ideal voltage source (it fixes its voltage; its current is set by the circuit), only its value is $\mu v_x$ or $r\,i_x$ instead of a fixed number.
- A dependent **current** source behaves like an ideal current source (it fixes its current; its voltage is set by the circuit).
```

```example Reading off a dependent source's value
:::given
In a circuit, the voltage across a certain resistor is $\given{v_x = 0.2\ \text{V}}$ and the current in a certain wire is $\given{i_x = 3\ \text{mA}}$.
:::find
The value of (a) a VCVS with $\mu = 50$, (b) a CCVS with $r = 2\ \text{k}\Omega$, (c) a VCCS with $g = 0.04$ S, (d) a CCCS with $\beta = 100$.
:::idea A controlled source is a servant: it looks at one voltage or current and gives a fixed multiple of it. First see **what** controls, then multiply.
:::step (a) $v = \mu v_x$
$v = 50\times0.2 = 10$ V
:::step (b) $v = r\,i_x$
$v = 2000\times0.003 = 6$ V
:::step (c) $i = g\,v_x$
$i = 0.04\times0.2 = 0.008$ A $= 8$ mA
:::step (d) $i = \beta\,i_x$
$i = 100\times3 = 300$ mA
:::answer
$\ans{10\ \text{V},\ 6\ \text{V},\ 8\ \text{mA},\ 300\ \text{mA}}$. Units check: kΩ × mA = V, and S × V = A.
:::more **How to read the names:** the first pair tells **what controls**, the last pair **what comes out**: V-C-**V**-S: controlled by a voltage, gives a voltage. C-C-**V**-S: current controlled **voltage** source. Read it from the end: "voltage source, current controlled".

**Wrong turns**
- 2 kΩ × 3 mA = 6000: both prefixes must be used, or none: k × m = 1.
- Reading β = 100 as 100 A.

**Real things behind them**

| type | example |
|---|---|
| VCVS | op-amp, voltage amplifier |
| CCVS | dc generator (field current gives voltage) |
| VCCS | MOSFET ($g_m$) |
| CCCS | transistor (β) |

**In drawings** they are diamonds, independent sources circles. When you set sources to zero (Thevenin, superposition), the circles go, the diamonds **stay**.
:::remember **μ, β: plain numbers. r in Ω, g in S.**
```

### A real device drawn with a dependent source

Here is how an amplifier looks as a circuit model. The input terminals see a resistance $r_{in}$. The output is a VCVS of value $\mu v_{in}$, with a small output resistance $r_{out}$ in series, feeding the load.

![An amplifier model. The input source sees only the resistance r_in. The voltage v_in across it sets a VCVS μ·v_in on the output side, which feeds the load through r_out.](fig:c1-amplifier-model)

Look at what joins the two sides: **no wire**. Nothing flows from the input to the output. The input only **sets the value** of the output source. The energy delivered to the load comes from the amplifier's power supply, which is not drawn: the diamond stands for it. This is the whole point of a dependent source.

```example Gain of a simple amplifier model
:::given
In the model above, $\given{v_{in} = 0.05\ \text{V}}$, $\given{\mu = 200}$, $\given{r_{out} = 10\ \Omega}$ and $\given{R_L = 90\ \Omega}$.
:::find
The load voltage.
:::idea The amplifier makes 200 times the small input, but part of it is lost inside in its own resistance. So first multiply, then divide by the divider rule.
:::step Value of the VCVS
$\mu v_{in} = 200\times0.05 = 10$ V
:::step Divider between $r_{out}$ and $R_L$
$v_L = 10\times\dfrac{90}{10 + 90}$
:::step Simplify
$v_L = 9$ V
:::answer
$\ans{v_L = 9\ \text{V}}$, an overall voltage gain of $9/0.05 = 180$. A small control voltage produced a large output, with the energy coming from the supply.
:::more **A strong voice through a narrow door:** the amplifier makes 10 V, but a tenth stays at its own door (10 of 100 Ω).

**Wrong turns**
- 10 V: loss forgotten.
- $10\times\dfrac{10}{100} = 1$ V: that is the part that is lost.

**What makes a good voltage amplifier?** Large input resistance (it does not load the source) and small output resistance (it loses nothing at the door). An op-amp comes near to both.

**Change one thing:** load 10 Ω instead of 90: 5 V: half. With 9990 Ω: 9.99 V.

**Power:** out: $9^2/90 = 0.9$ W. In: nearly nothing. The energy comes from the supply, which is not drawn. That is meant when one says: an amplifier is **active**.
:::remember **Gain first, then the loss at the output.**
```

## Rules that still apply

A dependent source is an ideal source in every way except that its value is not fixed. So all the connection rules of ideal sources from the previous lesson still hold:

- A dependent voltage source in parallel with another voltage source must have **exactly the same** voltage, with the same polarity.
- A dependent current source in series with another current source must carry **exactly the same** current, in the same direction around the loop.
- A dependent voltage source in parallel with a current source, or a dependent current source in parallel with a voltage source, is always fine.

These rules decide whether a circuit with dependent sources is **realizable** (possible) at all. With an independent pair, "different values" simply means "not allowed". With a dependent source the value contains a gain, so the rule turns into an **equation for the gain**: only one value of the gain makes the circuit possible.

![Four two-element loops. A 5 V source in parallel with a VCVS k·Vs needs k = 1 (same polarity) or k = −1 (reversed polarity). A 2 A source and a CCCS β·Is in one loop need β = −1 if both arrows point up, or β = +1 if they point opposite ways.](fig:c1-realizable)

```example Parallel voltage sources must agree
:::given
A $\given{5\ \text{V}}$ independent source (+ at top) is in parallel with a VCVS $\given{v = k\,V_s}$, where $V_s$ is the 5 V source's own voltage.
:::find
The allowed $k$ (a) when the VCVS is drawn with + at the top, (b) with + at the bottom.
:::idea Two voltage sources side by side must agree, or there is a contradiction. So ask what k makes the servant say the same as the master.
:::step Parallel ⇒ same voltage, top measured against bottom
(a) $k\times5 = 5$
:::step Solve
$k = 1$
:::step (b) The VCVS gives the top $-kV_s$ against the bottom
$-k\times5 = 5 \Rightarrow k = -1$
:::answer
$\ans{(a)\ k = 1;\ (b)\ k = -1}$. Any other $k$ makes two parallel voltage sources disagree, and the circuit is impossible.
:::more **Two bosses, one table:** both want to fix the same voltage. If they say the same, fine; if not, war: endless current in the ideal picture, a fire in the real one.

**Wrong turns**
- In (b) also k = 1: the sign of the drawing forgotten.
- "Any k is allowed, as it depends on $V_s$": $V_s$ is fixed at 5 V.

**What current does each give, if k = 1?** It cannot be said: any division fits: the circuit is allowed, but the answer is not unique.

**Two real batteries in parallel** (12 V and 11 V): their inner resistances take up the difference: a balancing current flows: $\dfrac{1}{r_1 + r_2}$. So never put an old and a new battery side by side.

**The partner rule:** current sources in **series** must be equal.
:::remember **V sources in parallel: equal, with sign.**
```

```example Series current sources must agree round the loop
:::given
A $\given{2\ \text{A}}$ independent current source $I_s$ and a CCCS $\given{i = \beta I_s}$ form a loop of just two elements.
:::find
The allowed $\beta$ (a) when both arrows point **up**, (b) when one points up and the other down.
:::idea In one loop there is only one current. Trace it once round, then see whether each arrow goes with it or against it.
:::step Two elements in one loop carry one loop current
Going round, the current goes **up** through one element and **down** through the other
:::step (a) Both arrows up: the CCCS arrow is against the loop direction
$\beta I_s = -I_s \Rightarrow \beta = -1$
:::step (b) Arrows opposite: both agree with the loop direction
$\beta I_s = I_s \Rightarrow \beta = +1$
:::answer
$\ans{(a)\ \beta = -1;\ (b)\ \beta = +1}$. Always trace the loop before comparing arrows.
:::more **Walk round once.** Two elements in a ring, one left, one right. The current goes up on the left and must come **down** on the right. So if both arrows point up, one of them is against the walk.

**Wrong turns**
- "Both point up, so they agree: β = +1": this is the trap. Up on both sides is not the same direction in a ring: like two people in a round dance who both look north.
- Forgetting that 2 A is fixed.

**Check (a):** β = −1: the CCCS gives −2 A up = 2 A down ✓: closes the ring.

**The same with voltages in parallel:** there no walk is needed: top to top.

**What about the voltage across them?** Not fixed: any value is possible: put a resistor across and it decides.
:::remember **Trace the loop first, arrows afterwards.**
```

```example A voltage source with a VCCS
:::given
An independent voltage source $\given{V_D}$ in parallel with a VCCS $\given{i = g V_D}$.
:::find
Which values of $g$ are allowed.
:::idea The voltage source fixes only the voltage, the current source only the current: they never quarrel.
:::step The voltage is fixed by $V_D$
The VCCS has no voltage of its own to argue about
:::step The current is fixed by the VCCS
KCL gives the voltage source's current: it absorbs the difference
:::answer
$\ans{\text{any } g}$. A voltage source and a current source in parallel never clash. The same holds for a current source with a dependent voltage source across it.
:::more **No quarrel:** one says "5 V", the other says "3 A": they speak about different things.

**The four pairings**

| | in series | in parallel |
|---|---|---|
| V and V | fine | must be equal |
| I and I | must be equal | fine |
| V and I | fine | fine |

So only two boxes have a condition. Learn these two.

**Wrong turns**
- Thinking that a dependent source always gives a condition: only in the two boxes.

**What does the pair look like from outside?** V beside I: only V counts (the current source is swallowed). V in series with I: only I counts. So such a pair can be simplified before anything else.

**Current of the voltage source here:** with nothing else connected: exactly $gV_D$, for any g.
:::remember **V beside I: always allowed.**
```

## How to solve a circuit with a dependent source

The method is the same as for any circuit, with one extra line:

1. Treat the dependent source as an ideal source of unknown value ($4i_x$, $0.3v$, …).
2. Write KVL or KCL as usual.
3. Add one more equation: the **control equation**, which says what $i_x$ or $v_x$ is in terms of the circuit's unknowns.
4. Solve.

![Left: a loop with a 12 V source, a 2 ohm resistor carrying ix and a CCVS 4·ix. Right: a node with a 2 A source, a 5 ohm resistor with voltage v and a VCCS 0.3·v.](fig:c1-dep-loop)

```example A loop with a CCVS
:::given
A $\given{12\ \text{V}}$ source, a $\given{2\ \Omega}$ resistor and a CCVS $\given{4\,i_x}$ in one loop. $i_x$ is the loop current, flowing out of the source's + end, through the resistor, and into the + end of the CCVS.
:::find
$i_x$, and the power of each element.
:::idea The loop current also controls the source. A voltage 4i that stands against i acts just like a 4 Ω resistor. So add 2 and 4.
:::step KVL round the loop: rise in the source = drops
$12 = 2i_x + 4i_x$
:::step Solve
$6i_x = 12 \Rightarrow i_x = 2$ A
:::step Resistor
$p_R = 2^2\times2 = 8$ W absorbed
:::step CCVS: voltage $4\times2 = 8$ V, current enters its +
$p = 8\times2 = 16$ W absorbed
:::step Source: current leaves its +
$12\times2 = 24$ W delivered
:::answer
$\ans{i_x = 2\ \text{A}}$; $24 = 8 + 16$ ✓. Here the CCVS absorbs power, just like a $4\ \Omega$ resistor would: a CCVS controlled by its **own** current acts as a resistance $r$.
:::more **Why like a resistor?** For the loop it does not matter **what** makes the voltage $4i$. A 4 Ω resistor also has $v = 4i$. The two cannot be told apart from outside.

**Wrong turns**
- $12 = 2i - 4i$: gives −6 A: the mark of the CCVS read wrongly. The current enters its **+**: a drop.
- If it really were the other way round (leaving at +): the CCVS acts as **−4 Ω**: $12 = -2i$: −6 A: it drives. So the sign of the mark decides between load and source.

**Change one thing:** controlled by another current (not its own): then the trick does not work: write the equation in full.

**For Thevenin:** in such a circuit $R_{th}$ is found with a test source, not by "killing" the CCVS.
:::remember **CCVS with its own current = a resistor of r ohms.**
```

```example A node with a VCCS
:::given
A $\given{2\ \text{A}}$ source feeds a node that has a $\given{5\ \Omega}$ resistor (voltage $v$, + at the top) and a VCCS of $\given{0.3\,v}$ pointing down, both to the reference node.
:::find
$v$ and the power of each element.
:::idea The same at a node: a current 0.3v that leaves the node acts like a conductance of 0.3 S beside the resistor.
:::step KCL at the top node: in = out
$2 = \dfrac{v}{5} + 0.3v$
:::step Collect
$2 = 0.5v \Rightarrow v = 4$ V
:::step Resistor
$p_R = 4^2/5 = 3.2$ W absorbed
:::step VCCS: $0.3\times4 = 1.2$ A flowing down, entering its + end
$p = 4\times1.2 = 4.8$ W absorbed
:::answer
$\ans{v = 4\ \text{V}}$; source delivers $2\times4 = 8$ W $= 3.2 + 4.8$ ✓. A VCCS controlled by its **own** voltage acts as a conductance $g$, here $1/0.3 \approx 3.33\ \Omega$.
:::more **The conductance view:** 5 Ω = 0.2 S; VCCS = 0.3 S; together 0.5 S: $v = 2/0.5 = 4$ V ✓.

**Wrong turns**
- Killing the VCCS: $2\times5 = 10$ V.
- Arrow up instead of down: $2 + 0.3v = 0.2v$: v = −20 V: then it feeds the node: a strange result, but correct for that drawing. With 0.2 it would even have no solution.

**The transistor in disguise:** a MOSFET with gate joined to drain is just this: a current $g_mv$ through its own voltage: it acts as a resistor $\dfrac{1}{g_m}$. In amplifiers this "$1/g_m$" appears again and again: at the source of a common-gate stage, in the current mirror.

**Units:** $\text{A} = \text{S}\times\text{V}$ ✓.
:::remember **VCCS with its own voltage = a conductance g.**
```

## Power of a dependent source

Use the passive sign convention exactly as before: absorbed power $= vi$ when current enters the + terminal. A dependent source can absorb or deliver power. It is an **active** element: it can deliver net energy, which models the energy coming from the power supply of a real transistor or op-amp. (If its control were arranged so that it always absorbed power, it would behave like a resistor, as the last two examples showed. When its control makes it deliver power, it behaves as a "negative resistance", which no passive element can do.)

```example Power of a CCCS
:::given
A CCCS $\given{i = 0.25\,i_x}$, with $\given{i_x = 8\ \text{A}}$, pushes its current upward, and the voltage across it is $\given{6\ \text{V}}$ with + at the top.
:::find
The power it absorbs or delivers.
:::idea First the size from its controller, then the direction: does the current come out of +?
:::step Value of the source
$i = 0.25\times8 = 2$ A, upward
:::step Upward current leaves the + (top) terminal
the source is delivering
:::step Power
$p = 6\times2 = 12$ W
:::answer
$\ans{\text{delivers } 12\ \text{W}}$ (absorbed power $= -12$ W).
:::more **Two questions, one after the other:** (1) how large? The controller says: 0.25 × 8 = 2 A. (2) giving or taking? Look only at the source itself: arrow and its own + mark.

**Wrong turns**
- $6\times8 = 48$ W: used the controlling current.
- "Dependent sources take power, since they are not real sources": they can do both. Here it gives.

**Change one thing:** if $i_x$ turns round (−8 A): the source gives −2 A upward = 2 A downward: it goes in at +: takes 12 W. So the controller decides on the direction too.

**In power balance** every dependent source must be counted, with its sign. If a sum of powers does not close, look first whether you left out a diamond.
:::remember **Out at +: gives. The controller's current is not its own.**
```

```watchout
The **control** quantity ($i_x$ or $v_x$) is not the source's own current or voltage, unless the circuit happens to make them the same. Use the source's **own** voltage and current for its power. In the CCCS example the 8 A control current plays no part in the power; only the 2 A output and the 6 V across the source do.
```

## One warning for later chapters

When you use superposition or find a Thevenin resistance (Chapter 4), you "switch off" **independent** sources only (voltage source → short, current source → open). **Dependent sources are never switched off**, because they are not inputs: they are part of the circuit's behaviour, like a resistor. A dependent source's value is zero only when its control is zero, and that is for the circuit to decide, not for you.

```remember
- Four kinds: VCVS ($\mu$), CCVS ($r$, Ω), VCCS ($g$, S), CCCS ($\beta$). Diamond symbol. Gain unit = output unit ÷ control unit.
- Same behaviour and same connection rules as ideal sources; the rules turn into an equation for the gain.
- Solve with KVL/KCL plus the control equation.
- Active; never switched off in superposition or Thevenin.
```

## Summary of this section

- Four kinds: VCVS ($\mu$), CCVS ($r$, Ω), VCCS ($g$, S), CCCS ($\beta$). Diamond symbol.
- A dependent voltage source acts like an ideal voltage source; a dependent current source like an ideal current source.
- Realizability: parallel voltage sources must match; series current sources must match (watch the arrow directions around the loop). A voltage source with a current source is always fine, for any gain.
- They model devices in which a small control sets a large output (transistors, op-amps, amplifiers, machines); the energy comes from a supply the diamond stands for.
- Dependent sources are active elements and are never switched off in superposition or Thevenin.

## How the exam asks it

The usual questions: name the unit of a gain (transresistance in ohms, transconductance in siemens), decide which gain makes a two-element circuit realizable, find the power of a dependent source, or say what happens to a dependent source in superposition.

**Typical GATE-style question:** In superposition and in finding $R_{th}$, a dependent source is (A) shorted (B) opened (C) kept as it is (D) replaced by its internal resistance. Answer: (C).
