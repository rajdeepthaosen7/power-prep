## The problem with dependent sources

A **dependent (controlled) source** gives a voltage or current that depends on some other current or voltage in the circuit (Chapter 1, topic 9). It is drawn as a **diamond**. For example, a current-controlled voltage source $v = 3i_1$ gives 3 volts for every ampere of the current $i_1$ flowing somewhere else in the circuit. The number 3 here has the unit volts per ampere, that is, ohms.

There are four kinds:

```definition
| Name | Gives | Controlled by | Example | Unit of the number |
|---|---|---|---|---|
| VCVS (voltage-controlled voltage source) | a voltage | a voltage $v_x$ | $10\,v_x$ | none |
| CCVS (current-controlled voltage source) | a voltage | a current $i_x$ | $3\,i_x$ | Ω |
| VCCS (voltage-controlled current source) | a current | a voltage $v_x$ | $0.2\,v_x$ | S (siemens) |
| CCCS (current-controlled current source) | a current | a current $i_x$ | $99\,i_b$ | none |
```

They are the models of transistors and op-amps, so they come up all the time.

When we find $R_{Th}$ by the quick method, we switch off the **independent** sources and combine resistors. A dependent source spoils this, for two reasons: we must **not** switch it off, and once it stays, it cannot be "combined" like a resistor by series–parallel rules. This lesson shows why, and what to do instead.

## Why you must never switch off a dependent source

An independent source is a **cause** from outside: someone set it to 12 V, and it stays 12 V. A dependent source is not a cause. It only **reacts** to a current or voltage inside the circuit, the way a resistor reacts ($v = Ri$: no current, no voltage). If every independent source is zero, every current is zero, and the dependent source gives zero by itself. It is part of how the circuit **behaves**, like a resistor, not part of what **drives** it.

Let us prove it with numbers: solve a circuit directly, then by superposition done right, then by superposition done wrong.

```example Superposition with a dependent source
:::given
A 20 V source with 4 Ω in series feeds node A. A 4 A current source pushes current into A. From A to ground: a 2 Ω resistor carrying $i_x$ (downward), and a dependent current source that draws $0.5\,i_x$ from A to ground.
:::find
$i_x$ directly, by superposition (keeping the dependent source), and by the wrong way (killing it).
:::idea A dependent source is a servant: it works whenever its master is there. If you send it home in superposition, the answer is wrong.
:::step Direct: KCL at A (out through 4 Ω + out through 2 Ω + out through the dependent source = 4 A in), with $i_x = V_A/2$
$\dfrac{V_A - 20}{4} + \dfrac{V_A}{2} + 0.5\times\dfrac{V_A}{2} = 4$
:::step Collect: $0.25V_A + 0.5V_A + 0.25V_A$
$1.0\,V_A - 5 = 4$
:::step Solve
$V_A = 9$ V, so $i_x = 9/2 = 4.5$ A
:::step Superposition, 20 V alone (4 A opened, dependent source kept): KCL at A
$\dfrac{V_A - 20}{4} + \dfrac{V_A}{2} + \dfrac{V_A}{4} = 0$
:::step Collect
$1.0\,V_A - 5 = 0$, so $V_A = 5$ V
:::step Its $i_x$
$5/2 = 2.5$ A
:::step Superposition, 4 A alone (20 V shorted, dependent source kept): KCL at A
$\dfrac{V_A}{4} + \dfrac{V_A}{2} + \dfrac{V_A}{4} = 4$
:::step Collect
$1.0\,V_A = 4$, so $V_A = 4$ V
:::step Its $i_x$
$4/2 = 2$ A
:::step Add
$2.5 + 2 = 4.5$ A ✓
:::step The wrong way: 20 V alone with the dependent source removed: divider $20\times\dfrac{2}{4+2}$
$V_A = 6.67$ V
:::step Its $i_x$
$6.67/2 = 3.33$ A
:::step 4 A alone with the dependent source removed: share of the 2 Ω (divider with 4 Ω)
$i_x = 4\times\dfrac{4}{6} = 2.67$ A
:::step Wrong total
$3.33 + 2.67 = 6$ A ✗
:::answer
$i_x = 4.5$ A. Keeping the dependent source in each sub-circuit gives the right answer; removing it gives 6 A, which is simply wrong.
:::more **A shadow:** if you send the person home, the shadow goes too; you cannot send the shadow home alone.

**Shorter equation:** the dependent source takes $0.5i_x = 0.25V_A$: like a resistor of 4 Ω. So the 2 Ω and the "4 Ω" and the real 4 Ω: total 1 S: $V_A = 5 + 4 = 9$ V ✓. A dependent source that depends on its **own** voltage may always be replaced by a resistor.

**Wrong turns**
- 6 A, as shown.
- 0.5i_x taken as 0.5 A.
- 20/4 forgotten on the right side.

**Shares per source:** 2.5 A from the 20 V, 2 A from the 4 A: $i_x = 0.125V + 0.5I$: ready for any other values.

**In exams nodal is faster** than superposition here (one equation against two). Superposition with dependent sources is asked mostly as a concept: "which sources are switched off?" → only the independent ones.

**In amplifiers** the same: for the small-signal picture the battery is shorted, but $\beta i_b$ stays.
:::remember **Switch off only independent sources.**
```

![Superposition with a dependent source: in each one-source circuit the 0.5 ix source stays; only the independent 20 V and 4 A sources are switched off](fig:ec4-dep-keep)

## How to find $R_{Th}$ then

Remember the line from lesson 3: at the terminals, $V = V_{oc} - R_{Th}I$. $R_{Th}$ is its **slope**. Two ways to get the slope still work:

**1. $V_{oc}/I_{sc}$.** Find the two ends of the line with every source in place (independent and dependent). Slope = $V_{oc}/I_{sc}$.

**2. Test source.** Switch off only the **independent** sources. Now $V_{oc} = 0$: the line passes through the origin, and $V = -R_{Th}I$. One point on a line through the origin gives its slope. So push a known current into terminal a (say 1 A, or a symbol $I$) and find the voltage $V$ it needs. Then $R_{Th} = V/I$. (Pushing current **in** is the same as drawing $-I$ out, which is why the minus sign disappears.) Or apply a test voltage $V$ and find the current $I$ it drives in.

![Test-source method: switch off the independent sources only, keep the dependent source, push a test current I into terminal a and find the voltage V; then Rth = V / I](fig:ec4-test-source)

```formula
| Method | How | When |
|---|---|---|
| **$V_{oc}/I_{sc}$** | find the open-circuit voltage and the short-circuit current with all sources (independent and dependent) in place; $R_{Th} = V_{oc}/I_{sc}$ | when the circuit has independent sources |
| **Test source** | switch off only the independent sources; apply a test current $I_t$ (or voltage $V_t$) at a–b; find the other; $R_{Th} = V_t/I_t$ | always works; the only way if there is no independent source |
```

## Worked example: a CCVS in the path

![Left: open circuit, the dependent source's controlling current ix is zero, so Vth = 5 A × 10 ohm = 50 V. Right: test current I into a gives ix = I and V = 2I + 3I + 10I = 15I](fig:ec4-dep-thevenin)

```example Thevenin with a dependent source (control = terminal current)
:::given
A 5 A current source and a 10 Ω resistor are in parallel between node P and ground (b). From P, a 2 Ω resistor and a dependent voltage source $3i_x$ are in series up to terminal a. $i_x$ is the current flowing **into** terminal a and down through 2 Ω, the source and 10 Ω. The source's voltage $3i_x$ adds to the drop in the same direction as the 2 Ω drop.
:::find
$V_{Th}$ and $R_{Th}$ at a–b.
:::idea For R_Th one cannot simply look, because the servant works on. So push a test current in and see how much voltage it needs.
:::step Open circuit: nothing flows into a
$i_x = 0$, so the dependent source gives $3\times0 = 0$ V and the 2 Ω has no drop
:::step All 5 A flows through 10 Ω
$V_P = 5\times10 = 50$ V
:::step $V_{Th} = V_a = V_P$
$50$ V
:::step Test source: open the 5 A source (keep the $3i_x$ source!), push a test current $I$ into a
$i_x = I$
:::step Voltage at a = sum of the drops along the path to ground
$V = 2I + 3I + 10I$
:::step Add
$V = 15I$
:::step Slope
$R_{Th} = V/I = 15\ \Omega$
:::answer
50 V in series with 15 Ω. If you wrongly switch off the dependent source you get only $2 + 10 = 12\ \Omega$.
:::more **A door with a spring that pushes back the harder you press:** it feels stiffer than it is: the servant adds 3 Ω.

**Seen at once:** a dependent voltage source $3i_x$ carrying just $i_x$ in the direction of the drop **is** a 3 Ω resistor: 2 + 3 + 10 = 15 ✓. If it helped instead: 2 − 3 + 10 = 9 Ω.

**Wrong turns**
- 12 Ω.
- $V_{Th} = 50 + 3i_x$ with $i_x = 5$: the 5 A do not flow in the terminal branch.

**Short-circuit check:** joined a-b: $i_x = -I_{sc}$; $I_{sc} = \dfrac{50}{15} = 3.33$ A: through 2 Ω, the source and against 10 Ω: P at 5 × 3.33 = 16.7 V: 50 − 10 × 3.33 = 16.7 ✓.

**Why is one volt or one ampere a good test?** With I = 1 A the voltage is the resistance itself.

**Most power:** $\dfrac{50^2}{60} = 41.7$ W at 15 Ω.
:::remember **R_Th = V_test/I_test.**
```

Now a twist: what if the controlling current is **not** the terminal current? Then the dependent source is alive even with the terminals open. GATE 2021 asked exactly this shape.

```example Thevenin when the control current flows inside
:::given
A 4 A current source and a 5 Ω resistor are in parallel between node P and ground (b); $i_1$ is the current **down through the 5 Ω**. From P, a dependent voltage source $2i_1$ (+ on the side away from P) and then a 1 Ω resistor lead to terminal a.
:::find
$V_{Th}$, $R_{Th}$, and a check by $V_{oc}/I_{sc}$.
:::idea With the output open, the control current still flows inside, so the servant adds its part to V_Th as well.
:::step Open circuit: no current in the 1 Ω or the dependent source, so all 4 A goes down the 5 Ω
$i_1 = 4$ A
:::step Voltage of P
$V_P = 5\times4 = 20$ V
:::step The dependent source is alive: it adds $2i_1$
$2\times4 = 8$ V
:::step No drop in the 1 Ω
$V_{Th} = 20 + 8 = 28$ V
:::step Test source: open the 4 A source, push $I$ into a. It must go down the 5 Ω
$i_1 = I$
:::step Climb from ground to a: up the 5 Ω, up the dependent source, up the 1 Ω
$V = 5I + 2I + 1I = 8I$
:::step Slope
$R_{Th} = 8\ \Omega$
:::step Check: short a–b. Call the short-circuit current $I_{sc}$ (from P through the source and 1 Ω to a, then to b). KCL at P
$4 = i_1 + I_{sc}$
:::step KVL from ground through P to a ($V_a = 0$)
$5i_1 + 2i_1 - 1\times I_{sc} = 0$
:::step So
$I_{sc} = 7i_1$
:::step Put into KCL
$4 = i_1 + 7i_1 = 8i_1$
:::step Solve
$i_1 = 4/8 = 0.5$ A, so $I_{sc} = 7\times0.5 = 3.5$ A
:::step $V_{oc}/I_{sc}$
$28/3.5 = 8\ \Omega$ ✓
:::answer
28 V in series with 8 Ω, found two ways. Killing the dependent source would give $5 + 1 = 6\ \Omega$ and 20 V: both wrong.
:::more **A servant whose master sits in another room:** he works even if nobody stands at the door (open output).

**Wrong turns**
- $V_{Th} = 20$: servant killed.
- Test current: $i_1 = I$ ✓ only since the 4 A source is open; if another resistor stood beside the 5 Ω, only a share.
- Sign of $2i_1$: + away from P: adds.

**Compare the last two examples:** there the control was the terminal current: zero at open output, no share in $V_{Th}$. Here the control flows inside: share in both. Ask this question first: "is the control zero when the output is open?"

**A useful trick:** 5 Ω and $2i_1$ together act like 7 Ω for the output voltage: $V_{Th} = 4\times7 = 28$ ✓, $R_{Th} = 7 + 1$ ✓.

**In transistor circuits** just this: emitter resistor and $\beta i_b$: resistances look (1 + β) times larger or smaller. Next example.
:::remember **Check: V_oc/I_sc must give the same R.**
```

## A dependent source that acts like a resistor

Look at the last step of the first example: the dependent source $3i_x$, with $i_x$ the current **through the source itself**, behaved exactly like a **3 Ω resistor** ($v = 3i$ is Ohm's law with $R = 3$). This picture saves a lot of algebra.

```remember
- A CCVS $v = k\,i_x$ where $i_x$ is the current **through the source itself** (in the direction that makes it a drop) acts like a resistance of $k$ ohms.
- A VCCS $i = g\,v_x$ where $v_x$ is the voltage **across the source itself** acts like a conductance $g$ (resistance $1/g$).
- A dependent source can make $R_{Th}$ **negative** (the network can give out power).
- A network with **only** dependent sources and resistors has $V_{Th} = 0$: it is just a resistance (which may be negative).
```

The same idea explains the transistor "emitter follower" trick, which GATE likes. A CCCS of $\beta i_b$ adds $\beta$ times the current of a path to that path, so the path passes $(\beta + 1)$ times the current a plain resistor would. It then looks $(\beta + 1)$ times **smaller**.

```example A CCCS that shrinks a resistance
:::given
Between node 1 and node 2: a 200 Ω resistor; a path of 5 kΩ in which current $i_b$ flows from node 2 into node 1; and a dependent current source $49\,i_b$ that pushes current from node 2 into node 1.
:::find
The resistance seen between nodes 1 and 2.
:::idea For each unit that goes through the 5 kΩ, the servant takes 49 more. So the path looks fifty times easier.
:::step Apply a test voltage $V$ at node 1 (node 2 = 0 V). Current in the 5 kΩ path, from 2 to 1
$i_b = -\dfrac{V}{5000}$
:::step The path and the source together carry $(1 + 49)i_b$ from 2 into 1, so the current leaving node 1 through them is
$50\times\dfrac{V}{5000} = \dfrac{V}{100}$
:::step Current leaving node 1 through 200 Ω
$\dfrac{V}{200}$
:::step Total test current
$I = \dfrac{V}{100} + \dfrac{V}{200} = \dfrac{3V}{200}$
:::step $R = V/I$
$\dfrac{200}{3} = 66.7\ \Omega$
:::answer
66.7 Ω. The 5 kΩ path looks like $5000/50 = 100\ \Omega$, and 100 Ω in parallel with 200 Ω is 66.7 Ω ✓. Ignoring the source would give about 192 Ω.
:::more **One worker calls 49 friends:** seen from outside, 50 people carry: the load per call is 50 times smaller.

**Wrong turns**
- 5000/49 = 102 Ω: the own current forgotten: 1 + 49.
- 5000 × 50: that is seen from the **base** side.
- 200 ∥ 5000 = 192.

**The two-way rule:** resistances in the base branch look (1 + β) times **smaller** from the emitter; resistances in the emitter branch look (1 + β) times **larger** from the base. The whole transistor chapter lives from it: input resistance of an amplifier, output resistance of the emitter follower: $\dfrac{r_\pi + R_s}{1 + \beta}$.

**Direction matters:** if the dependent source pushed the other way: (1 − 49): $-\dfrac{5000}{48} = -104$ Ω: negative: the circuit would be unstable. So always check that both currents go the same way.

**Number check:** V = 1 V: 10 mA + 5 mA = 15 mA: 66.7 ✓.
:::remember **R divided by (1 + β).**
```

## Negative Thevenin resistance

A normal network's line **falls**: draw more current, and the terminal voltage drops. With a dependent source the line can **rise**. Push current in, and the voltage goes **down**: the network is helping the current along instead of resisting it. That is a negative resistance.

![Positive Rth: the line falls as current is drawn. Negative Rth: the line rises, because the network pushes extra current out instead of resisting](fig:ec4-neg-rth)

```example A negative resistance
:::given
A 5 Ω resistor is connected across terminals a–b. A dependent current source pushes $0.3\,v_{ab}$ amperes **into** terminal a (from b), where $v_{ab}$ is the voltage of a above b.
:::find
$R_{Th}$.
:::idea The servant pushes in more than the resistor takes away. So current comes out against the voltage: a resistance below zero.
:::step No independent source, so use a test voltage $V$ at a–b. Current taken by the 5 Ω
$V/5 = 0.2V$
:::step The dependent source supplies into a
$0.3V$
:::step Test current that must be pushed in = what the resistor takes − what the source already supplies
$I = 0.2V - 0.3V = -0.1V$
:::step $R_{Th} = V/I$
$\dfrac{V}{-0.1V} = -10\ \Omega$
:::answer
$-10\ \Omega$. The dependent source pushes in more current than the resistor can take, so the network sends current back out.
:::more **A generous neighbour:** you ask for 2, he brings 3: you even have one left to give away.

**Wrong turns**
- +10: direction of the source.
- $5 \parallel\dfrac{1}{0.3} = 2$ Ω: as if the source **took** current: then $I = 0.5V$.

**As a resistor:** the source is $-3.33$ Ω; in parallel with 5: $\dfrac{5\times(-3.33)}{5 - 3.33} = -10$ ✓.

**Is that possible in reality?** Yes: tunnel diode, op-amp circuits, an arc lamp: voltage falls while current rises. They feed oscillators: the negative resistance replaces the loss of the coil. Energy comes from a battery hidden behind the "dependent source".

**Limits:** with 0.2v: exactly infinite resistance: an ideal current source of 0 A.

**With a capacitor across it:** τ = −10C: a growing exponential: unstable: a two-mark idea.

**In maximum power questions** with negative $R_{Th}$ the formula $V^2/4R$ is not valid.
:::remember **Negative R: the source gives energy.**
```

A negative resistance gives out power, so it needs a hidden energy supply: the battery of the transistor or op-amp that the dependent source models. Oscillators use it to cancel the losses of a tuned circuit.

```remember
- Only dependent sources inside (no independent source): $V_{oc} = 0$ and $I_{sc} = 0$, so $V_{oc}/I_{sc} = 0/0$ tells nothing. Use the **test source**.
- $R_{Th} < 0$ is possible only with dependent sources. A passive network (only R, L, C) always has $R_{Th} \ge 0$.
```

## An op-amp as a current source

Thevenin/Norton thinking also explains an op-amp circuit: a load placed **inside** the feedback loop of an op-amp, with a resistor $r$ from the − input to ground. Two facts about an ideal op-amp (with negative feedback) are used: no current enters its inputs, and its two inputs sit at the same voltage (the "virtual short").

![Op-amp current source: the divider sets the + input, the virtual short copies it across r, so the current V+ / r flows through the load whatever the load is](fig:ec4-opamp-cs)

```example Op-amp current source
:::given
$V$ is divided by $R_1$ and $R_2$ and fed to the + input. The load is in the feedback path (output to − input); a resistor $r$ goes from the − input to ground.
:::find
What the circuit is, seen by the load.
:::idea The op-amp holds both inputs at the same height. So the voltage on r is fixed, and with it the current, and all of it comes through the load.
:::step + input voltage (divider; no current enters the input)
$V_+ = \dfrac{R_2}{R_1 + R_2}V$
:::step Virtual short: the − input is also at $V_+$, so the voltage across $r$ is
$V_+$
:::step Current in $r$
$I = \dfrac{V_+}{r}$
:::step No current enters the − input, so the current in $r$ must come through the load
$I_{load} = \dfrac{R_2}{R_1 + R_2}\cdot\dfrac{V}{r}$
:::answer
The load current does not depend on the load: the circuit is a **current source** of $\dfrac{R_2V}{(R_1+R_2)r}$ (Norton form with $R_N = \infty$). It is also called a voltage-to-current converter.
:::more **A water pump with a governor:** it opens the valve until exactly the wanted flow runs, whatever hose is attached.

**Wrong turns**
- Voltage follower or amplifier: the output **voltage** depends on the load here, the current not.
- Load current through $R_1$, $R_2$: they are at the other input.

**Numbers:** V = 10 V, $R_1 = R_2$, r = 1 kΩ: 5 mA. With a load of 1 kΩ: output 10 V; with 2 kΩ: 15 V: at a supply of 12 V the op-amp would stick at 12: the current source has a limit (compliance): a practical question.

**How to recognise it:** ask what is held fixed: here the voltage on r. All that hangs in the feedback path gets the same current. If the load hung at the output to ground, a voltage source.

**Where used:** 4 to 20 mA signals in power stations; LED drivers; the constant charging current of a capacitor for a straight saw-tooth.

**$R_N = \infty$** is the sign of a current source, $R_{Th} = 0$ that of a voltage source.
:::remember **Load in the feedback path: current source.**
```

## How the exam asks it

```remember
- Never switch off a dependent source; it stays in every sub-circuit.
- $R_{Th} = V_{oc}/I_{sc}$, or by test source $V_t/I_t$ (independent sources off, dependent kept).
- Open circuit: a dependent source controlled by the terminal current is dead ($i_x = 0$); one controlled by an inside current is alive.
- CCVS controlled by its own current → acts as a resistance $k$; a $\beta i_b$ CCCS makes a path look $(\beta + 1)$ times smaller.
- Only dependent sources → $V_{Th} = 0$; $R_{Th}$ can be negative.
- Load inside an op-amp's feedback loop → current source $V_+/r$.
```

```watchout
- With a test source, the controlling variable ($i_x$, $v_x$) must be written in terms of the test current or voltage.
- Watch the sign: an opposing dependent source subtracts and can give a negative resistance.
- Killing the dependent source gives the "lazy" option that examiners always put in the choices.
```

**Typical GATE-style question:** To find $R_{th}$ of a circuit with only dependent sources, you (A) short all sources (B) apply a test source and find $V_t/I_t$ (C) use $V_{oc}/I_{sc}$, which is always defined (D) open all sources. Answer: (B); here $V_{oc} = I_{sc} = 0$.
