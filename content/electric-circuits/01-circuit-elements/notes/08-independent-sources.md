## What a source does

R, L and C cannot keep a circuit running on their own. A resistor only turns energy into heat; a capacitor or inductor only stores energy for a while and gives it back. Something has to **supply** the energy in the first place. That element is a **source**.

An **independent source** has a value that does not depend on anything else in the circuit: a battery, a generator, a lab power supply. (A **dependent** source, in the next lesson, has a value set by some other voltage or current in the circuit.)

There are two ideal sources. Each one **fixes one quantity** and leaves the other quantity to the rest of the circuit. Learn each through its v–i rule, exactly as we learned R, L and C through theirs.

![Symbols: a circle with + and − is an ideal voltage source; a circle with an arrow is an ideal current source; diamonds are dependent sources (next lesson).](fig:c1-source-symbols)

## The ideal voltage source

Think of a perfect water pump that always keeps the same pressure difference between its outlet and inlet. Open the tap wide and more water flows; close it and less flows; the pressure stays the same. The **flow** is decided by the pipes, not by the pump.

```definition
An **ideal voltage source** keeps a fixed voltage $V_s$ between its terminals, **whatever current flows through it**.
```

What follows from this one sentence:

- Its terminal voltage is completely independent of the current (and of the load).
- The **current** through it is **not** fixed by the source: it is decided by the circuit connected to it. Join a 10 V source to 5 Ω and the current is 2 A; join it to 2 Ω and the current is 5 A. The source does not mind.
- Its internal resistance is **zero**. A real battery loses some voltage inside itself when it supplies current ($I\times r$). An ideal source loses nothing, so $r = 0$.
- On a graph of $v$ against $i$ it is a **horizontal line** at $v = V_s$: one voltage, every current.
- It can **deliver** power (current leaves its + terminal) or **absorb** power (current enters its + terminal, like a battery being charged). Lesson 2's passive sign convention tells which.
- A voltage source of value zero ($V_s = 0$) keeps $v = 0$ for every current. That is exactly what a **short circuit** (a plain wire) does. So **a zero voltage source is a short circuit.**

![Left: the ideal voltage source is a horizontal line v = Vs; with Vs = 0 the line lies on the i-axis, which is a short circuit. Right: the ideal current source is a vertical line i = Is; with Is = 0 the line lies on the v-axis, which is an open circuit.](fig:c1-ideal-vi)

## The ideal current source

Now think of a perfect gear pump that always pushes the same number of litres per second, however hard it has to push. Narrow pipes make it push harder; wide pipes let it push gently. The **flow** is fixed; the **pressure** it builds is decided by the pipes.

```definition
An **ideal current source** keeps a fixed current $I_s$ through itself, **whatever voltage appears across it**.
```

- The current is completely independent of the voltage.
- The **voltage across** it is decided by the circuit connected to it, and can be positive, negative or zero. Push 2 A through 5 Ω and the source shows 10 V; through 50 Ω it shows 100 V.
- Its internal resistance is **infinite**. (If some current could leak back through an internal resistance, the output would fall as the voltage rose; an ideal source has no such leak, so its parallel resistance is infinite.)
- On a graph of $v$ against $i$ it is a **vertical line** at $i = I_s$.
- A current source of value zero ($I_s = 0$) keeps $i = 0$ for every voltage. That is an **open circuit**. So **a zero current source is an open circuit.**

```remember
- Voltage source: you know its **voltage**; find its **current** from the rest of the circuit. Zero value = **short**. Internal $r = 0$.
- Current source: you know its **current**; find its **voltage** from the rest of the circuit. Zero value = **open**. Internal $r = \infty$.
```

```example A voltage source decides only its voltage
:::given
An ideal $\given{12\ \text{V}}$ source feeds a load. The load is first $\given{4\ \Omega}$, then $\given{3\ \Omega}$.
:::find
The current and the power delivered in each case.
:::idea An ideal voltage source is stubborn about its voltage only. How much current flows is asked by the load.
:::step First load: the source fixes $v = 12$ V
$i = 12/4 = 3$ A
:::step Power delivered
$p = 12\times3 = 36$ W
:::step Second load
$i = 12/3 = 4$ A, $p = 12\times4 = 48$ W
:::answer
$\ans{3\ \text{A, 36 W; then 4 A, 48 W}}$. The voltage never moved; the current and power followed the load.
:::more **The shop with a fixed price:** the price (12 V) is written on the door. How much you buy (current) is your decision.

**Wrong turns**
- "The source gives 3 A": it gives what the load asks for. With 1 Ω: 12 A; with 0.001 Ω: 12 000 A: an ideal source would even do this.
- Smaller resistance, less power: just the opposite: at fixed V the power is $V^2/R$.

**Where is the limit?** In reality the inner resistance: a car battery really gives hundreds of ampere, a small torch cell only a few.

**Forbidden:** a short across an ideal voltage source: 0 V and 12 V at once. In questions such a circuit has "no solution".

**On the graph:** a straight line at the height 12 V, for all currents.
:::remember **V source: load decides I.**
```

```example A current source decides only its current
:::given
An ideal $\given{2\ \text{A}}$ current source drives a $\given{6\ \Omega}$ resistor, then a $\given{15\ \Omega}$ resistor.
:::find
The voltage across the source each time.
:::idea An ideal current source is stubborn about its current only. It pushes as hard as needed.
:::step The source fixes $i = 2$ A; Ohm's law gives $v$
$v = 2\times6 = 12$ V
:::step Second load
$v = 2\times15 = 30$ V
:::answer
$\ans{12\ \text{V, then 30 V}}$. A bigger load makes the current source push harder.
:::more **Strange at first**, because no shop sells a current source. But there are some: a solar cell in bright sun, a welding set (nearly), a transistor, a current transformer.

**Wrong turns**
- "Greater resistance, less current": true with a voltage source. Here the current is fixed and the **voltage** grows.
- Leaving it open: with no path the voltage would grow without end: an ideal current source must never be open. (A voltage source must never be shorted.)

**Power:** $2^2\times6 = 24$ W, then 60 W: a larger R takes **more** power here.

**When it does nothing:** a current source is at rest when it is **shorted**: 0 V, no power. A voltage source is at rest when it is open. Do not mix this up with "set to zero": 0 V means a wire in place of the V source, 0 A means a gap in place of the I source.
:::remember **I source: load decides V.**
```

## Which connections are allowed

Because each ideal source **forces** one quantity, two of them can make demands that clash. Two facts from Lesson 10 decide every case:

- Elements in **parallel** share the **same voltage** (KVL).
- Elements in **series** carry the **same current** (KCL).

![Top row and bottom left: four connections that are not allowed, because two ideal elements demand different values of the same quantity. Bottom middle and right: a voltage source with a current source in parallel or in series is allowed, because each fixes a different quantity.](fig:c1-forbidden)

| Connection | Allowed? | Why |
|---|---|---|
| Two ideal voltage sources of **different** values in **parallel** | ✗ | Parallel elements must have the same voltage (KVL). |
| An ideal voltage source **short-circuited** | ✗ | The short forces $v = 0$, the source forces $v = V_s$. |
| Two ideal current sources of **different** values in **series** | ✗ | Series elements must carry the same current (KCL). |
| An ideal current source **left open** | ✗ | The open forces $i = 0$, the source forces $i = I_s$. |
| Voltage source **in parallel with a current source** | ✓ | The voltage is set by the voltage source; KCL gives the voltage source's current. |
| Voltage source **in series with a current source** | ✓ | The current is set by the current source; KVL gives the current source's voltage. |

The short-circuited voltage source is really the "two voltage sources in parallel" case again, because a short is a 0 V source. The open current source is the "two current sources in series" case again, because an open is a 0 A source. Two **equal** voltage sources in parallel (or equal current sources in series) are allowed but pointless: neither can tell how to share the current (or voltage), so the split is undefined.

Two useful consequences for analysis:

- Anything connected **in parallel with an ideal voltage source** does not change the voltage or current seen by the rest of the circuit. For the outside world it can be removed (it only changes the source's own current).
- Anything connected **in series with an ideal current source** does not change the current delivered to the rest of the circuit. For the outside world it can be removed (it only changes the source's own voltage).

```example A resistor across a voltage source changes nothing outside
:::given
An ideal $\given{10\ \text{V}}$ source has a $\given{5\ \Omega}$ resistor across it, and also feeds a $\given{2\ \Omega}$ load.
:::find
The load current, and the source current.
:::idea The source holds 10 V whatever else hangs on it. So the load does not notice the extra resistor; only the source works more.
:::step The load is across the 10 V source
$i_{load} = 10/2 = 5$ A
:::step The 5 Ω is also across 10 V
$i_5 = 10/5 = 2$ A
:::step KCL at the source terminal
$i_{source} = 5 + 2 = 7$ A
:::answer
$\ans{i_{load} = 5\ \text{A};\ i_{source} = 7\ \text{A}}$. Remove the 5 Ω and the load still gets 5 A; only the source's current changes.
:::more **Two neighbours at the same tap:** if the pressure is really constant, your shower does not notice when the neighbour opens his tap.

**What follows for GATE circuits:** a resistor directly across an ideal voltage source can be **deleted** if the rest of the circuit is asked. It makes the picture easier. But put it back if the current or power **of the source** is asked: 7 A, 70 W.

**Wrong turns**
- $5\parallel2 = 1.43$: then 7 A as load current: that is the source's current.
- Keeping the deletion too long.

**At home:** all devices are in parallel at 230 V: each works as if it were alone. If the lights get dimmer when the motor starts, the source is not ideal: the wires have a resistance.
:::remember **R beside a V source: forget it for the rest.**
```

```example A resistor in series with a current source changes nothing outside
:::given
An ideal $\given{2\ \text{A}}$ current source has $\given{100\ \Omega}$ in series with it, and drives a $\given{3\ \Omega}$ load.
:::find
The load current and the voltage across the current source.
:::idea The source forces 2 A through everything in its line. The extra resistor cannot reduce it.
:::step Series: everything carries 2 A
$i_{load} = 2$ A
:::step KVL round the loop: the source must supply both drops
$v_{source} = 2\times100 + 2\times3$
:::step Add
$v_{source} = 206$ V
:::answer
$\ans{i_{load} = 2\ \text{A};\ v_{source} = 206\ \text{V}}$. The 100 Ω only makes the source push harder.
:::more **Pushing through a narrow pipe:** the pump is told "2 litres per second, whatever it costs". A narrow pipe only makes it work harder.

**What follows for GATE circuits:** a resistor in series with an ideal current source can be **replaced by a wire** if the rest is asked. For the Thevenin equivalent it has no influence at all. A trap: many students count it into $R_{th}$.

**Wrong turns**
- $2\times\dfrac{3}{103}$ or a divider: nothing divides in series.
- Voltage of the source 6 V: only the load.

**Power:** source $206\times2 = 412$ W; 400 in the 100 Ω, 12 in the load ✓.

**The pair to remember:** V source: ignore what is **beside** it. I source: ignore what is **in line** with it.
:::remember **R in series with an I source: forget it for the rest.**
```

## Practical sources

A real battery's voltage falls when it supplies more current. Measure a car battery: 12.6 V with nothing connected, but perhaps 10 V while the starter motor draws hundreds of amperes. The chemicals and plates inside have some resistance, and the current loses a voltage across it before reaching the terminals. Model this as an ideal source **plus** a resistor $r$, the **internal resistance**.

### Practical voltage source: $E$ in series with $r$

Walk from terminal b, up through the ideal source (rise $E$), then through $r$ carrying current $I$ (drop $Ir$), to terminal a. By KVL the terminal voltage is what is left:

$$V = E - I\,r$$

```formula
$$V = E - I\,r$$
$E$ = open-circuit (no-load) voltage, $r$ = internal resistance, $I$ = current delivered from the + terminal.
```

This straight line on the $V$–$I$ graph is the source's **load line**. It cuts the axes at two points that anyone can measure:

- open-circuit voltage $V_{oc} = E$ (when $I = 0$, no drop in $r$),
- short-circuit current $I_{sc} = E/r$ (when the terminals are shorted, $V = 0$).

Its slope is $-r$. So $r = V_{oc}/I_{sc}$: a stiff source (small $r$) has a nearly flat line; a soft source (large $r$) has a steep one.

![Practical source load line, with the load resistance line crossing it at the operating point](fig:c1-load-line)

Connect a load $R_L$. The load has its own rule, $V = IR_L$: a line from the origin with slope $R_L$. The actual current and voltage must satisfy **both** rules at once, so they sit where the two lines cross. That crossing is the **operating point**. Set the two rules equal:

$$E - Ir = IR_L \;\Rightarrow\; E = I(r + R_L)$$

```formula
$$I = \frac{E}{r + R_L} \qquad\qquad V = E\,\frac{R_L}{r + R_L}$$
The second form is the voltage-divider rule: $E$ is shared between $r$ and $R_L$ in proportion to their resistances.
```

```example Terminal voltage of a battery
:::given
A $\given{12\ \text{V}}$ battery with $\given{r = 0.5\ \Omega}$ feeds a $\given{5.5\ \Omega}$ load.
:::find
The current and the terminal voltage.
:::idea A real battery has a small resistor inside. Part of its voltage is lost there as soon as current flows.
:::step $I = E/(r + R_L)$
$I = 12/(0.5 + 5.5) = 12/6 = 2$ A
:::step $V = E - Ir$
$V = 12 - 2\times0.5 = 11$ V
:::answer
$\ans{I = 2\ \text{A},\ V = 11\ \text{V}}$. Check across the load: $2\times5.5 = 11$ V ✓.
:::more **Where is the lost volt?** Inside, as heat: $2^2\times0.5 = 2$ W. The load gets $2\times11 = 22$ W, together 24 = $12\times2$ ✓.

**Wrong turns**
- $V = 12$ V: that is the value without load (E).
- $V = 12 + 1 = 13$: this is right when the battery is being **charged** with 2 A! Then the outside must push against E and r.

**Efficiency:** $11/12 = 92\%$.

**Starting a car:** 200 A at r = 0.01 Ω: 2 V are lost: 10 V left: so the lights get weak. An old battery has a larger r: at 0.03 Ω: 6 V lost: the engine does not turn, although a voltmeter shows 12 V without load. So test a battery **with** load.
:::remember **V = E − Ir.**
```

```example Reading a load line
:::given
A source has the load line $\given{v + 2i = 60}$ ($v$ in volts, $i$ in amperes). It feeds a $\given{3\ \Omega}$ load.
:::find
$V_{oc}$, $I_{sc}$, $r$, and the load current.
:::idea The line of the source is found from two points: no current, no voltage. The load has its own line; where they meet is the answer.
:::step Put $i = 0$
$V_{oc} = 60$ V
:::step Put $v = 0$
$I_{sc} = 60/2 = 30$ A
:::step $r = V_{oc}/I_{sc}$
$r = 60/30 = 2$ Ω
:::step Load rule $v = 3i$ into the load line
$3i + 2i = 60 \Rightarrow i = 12$ A
:::answer
$\ans{V_{oc} = 60\ \text{V},\ I_{sc} = 30\ \text{A},\ r = 2\ \Omega,\ i = 12\ \text{A}}$. Check: $v = 36$ V and $36 + 24 = 60$ ✓.
:::more **Two points and a ruler:** (0 A, 60 V) and (30 A, 0 V). Draw the line. The load $v = 3i$ starts at the origin. They cross at (12, 36).

**Wrong turns**
- r = 2 read from the equation as "−2" or as ½: write it as $v = 60 - 2i$ and compare with $v = E - ri$.
- $i = 60/3 = 20$ A: forgot the 2 Ω.

**More from the same line:** power in the load: $36\times12 = 432$ W. The most one could get: at $R = r = 2$: $\dfrac{60^2}{4\times2} = 450$ W: at half the open voltage and half the short current: (15 A, 30 V): the middle of the line ✓.

**Where you meet it:** any source that you may only look at from outside: Thevenin.
:::remember **Open: i = 0. Short: v = 0.**
```

### Practical current source: $I_s$ in parallel with $r$

A current source can also be imperfect: some of its current leaks back through a resistance across it. At the top terminal, KCL says the source current $I_s$ splits into the leak through $r$ (which is $V/r$) and the current $I$ that goes out to the load:

$$I_s = \frac{V}{r} + I \;\Rightarrow\; I = I_s - \frac{V}{r}$$

Same kind of load line, written the other way. Put $V = 0$: $I_{sc} = I_s$. Put $I = 0$: $V_{oc} = I_s\,r$.

### Converting one into the other (source transformation)

Rearrange the current-source rule by multiplying through by $r$:

$$I r = I_s r - V \;\Rightarrow\; V = I_s r - I r$$

Compare with the voltage-source rule $V = E - Ir$. They are the **same rule** when the resistances are the same and $E = I_s r$. Same rule means same line on the graph, so nothing connected outside can tell the two boxes apart.

![A practical voltage source (E in series with r) and a practical current source (Is in parallel with r) give one and the same load line when E = Is r.](fig:c1-practical-pair)

```formula
$$E = I_s\,r \quad (\text{same } r) \qquad\text{or}\qquad I_s = \frac{E}{r}$$
Voltage source $E$ in series with $r$ ⇔ current source $I_s$ in parallel with $r$. The current arrow points to the terminal that was the + end.
```

Two sources are equivalent at their terminals if and only if they have the **same open-circuit voltage and the same short-circuit current**. Two points fix a straight line, so equal $V_{oc}$ and equal $I_{sc}$ give the same line; then $r = V_{oc}/I_{sc}$ is automatically the same too.

```example Converting a source
:::given
A $\given{24\ \text{V}}$ source in series with $\given{4\ \Omega}$.
:::find
The equivalent current source, and a check.
:::idea Two sources are the same for the outside if they agree when open and when shorted. That fixes I and keeps r.
:::step $I_s = E/r$
$I_s = 24/4 = 6$ A, in parallel with 4 Ω
:::step Check $V_{oc}$ of the current-source model
$V_{oc} = 6\times4 = 24$ V ✓
:::step Check $I_{sc}$ of the voltage-source model
$I_{sc} = 24/4 = 6$ A ✓
:::answer
$\ans{6\ \text{A in parallel with}\ 4\ \Omega}$.
:::more **What is the same, what is not?** For everything **outside** both are the same: same V, same I for each load. **Inside** they differ: without load the voltage source rests (0 W), but the current source heats its own 4 Ω: $6^2\times4 = 144$ W. So never use the changed circuit to ask for the power inside the source.

**Wrong turns**
- Putting the 4 Ω in series with the current source.
- $6 = 24\times4$: multiplied.

**The arrow:** the current source points to the end where the + was.

**When is it useful?** If two such sources are in parallel: turn both into current sources: then simply add currents. In series: turn them into voltage sources: add voltages. So one can clear up many circuits without a single equation.
:::remember **E in series with r ↔ E/r beside r.**
```

```watchout
The two models are equivalent **only for the outside circuit**. The power lost **inside** them is different. With the terminals open, the voltage-source model carries no current and wastes nothing, while the current-source model above pushes 6 A round through its own 4 Ω and wastes $6^2\times4 = 144$ W. Never use a transformed model to find the losses inside the source.
```

An **ideal** voltage source ($r = 0$) has $I_{sc} = \infty$, and an ideal current source ($r = \infty$) has $V_{oc} = \infty$. There is no finite current source that can copy an infinite short-circuit current, so **an ideal voltage source cannot be converted into a current source**, and vice versa.

### When does a source behave as "constant voltage" or "constant current"?

Start from the two operating-point formulas and compare the internal resistance $r$ with the load $R_L$.

- If $r \ll R_L$, then $r + R_L \approx R_L$, and $V = E\,\dfrac{R_L}{r + R_L} \approx E$. Almost all of $E$ appears across the load, and changing the load hardly changes $V$. The source behaves as a **constant-voltage source**. Example: $r = 2$ Ω, $R_L = 2$ kΩ gives $V = E\times2000/2002 \approx 0.999E$.
- If $r \gg R_L$, then $r + R_L \approx r$, and $I = \dfrac{E}{r + R_L} \approx \dfrac{E}{r}$. The current is almost the same whatever the load. The source behaves as a **constant-current source**. Example: $r = 100$ kΩ, $R_L = 100$ Ω gives $I \approx E/100100 \approx E/r$.

![Left: a source with r = 0.2 ohm and two loads, 5 ohm and 10 ohm; the current doubles but V stays near 10 V. Right: a source with r = 10 ohm and loads of 0.5 and 1 ohm; the current hardly changes.](fig:c1-cv-cc)

So a good voltage source has very **low** internal resistance, and a good current source has very **high** internal resistance. The same physical box can act as either, depending on the load it meets.

```example Which kind of source is it?
:::given
A sensor gives $\given{E = 5\ \text{V}}$ with output resistance $\given{r = 50\ \Omega}$. It is read by a meter of $\given{R_L = 10\ \text{k}\Omega}$.
:::find
The voltage read, and how the sensor behaves.
:::idea Compare the inner resistance with the load. If it is tiny, hardly any voltage is lost inside: the load sees a steady voltage.
:::step Divider rule
$V = 5\times\dfrac{10000}{10050}$
:::step Simplify
$V \approx 5\times0.995 = 4.975$ V
:::answer
$\ans{V \approx 4.98\ \text{V}}$: $r$ is 200 times smaller than $R_L$, so the sensor acts as a **constant-voltage** source; the meter sees almost all of $E$.
:::more **In plain numbers:** 50 of 10 050 ohms are inside: half a percent is lost: 5 V → 4.975 V.

**Turn it round:** the same sensor read by a 5 Ω meter: $I = \dfrac{5}{55} = 91$ mA; with 1 Ω: 98 mA; short: 100 mA. The current hardly changes: now it behaves like a **current** source of 100 mA.

So "voltage source" or "current source" is no property of the thing alone: it depends on the load.

**Wrong turns**
- Saying "50 Ω is large, so current source": large against what?
- Loading the sensor with 50 Ω to get "maximum power": then only 2.5 V are read: for measuring one wants the full voltage, not the power.

**The rule in instruments:** voltmeter: large resistance. Ammeter: small.
:::remember **r ≪ R_L: V source. r ≫ R_L: I source.**
```

## A first word on maximum power

From a practical source ($E$, $r$) the load power is

$$P = I^2R_L = \left(\frac{E}{r+R_L}\right)^2R_L$$

At $R_L = 0$ (short) the current is large but the load voltage is zero, so $P = 0$. At $R_L = \infty$ (open) the voltage is $E$ but the current is zero, so $P = 0$ again. Somewhere in between, $P$ is largest. Differentiate with respect to $R_L$ and set the result to zero:

$$\frac{dP}{dR_L} = E^2\,\frac{(r+R_L)^2 - 2R_L(r+R_L)}{(r+R_L)^4} = 0 \;\Rightarrow\; r + R_L = 2R_L \;\Rightarrow\; R_L = r$$

Put $R_L = r$ back: $P_{max} = E^2 r/(2r)^2 = E^2/4r$.

```formula
$$R_L = r \quad\Rightarrow\quad P_{max} = \frac{E^2}{4r}$$
Only for a source that really is a fixed $E$ with a fixed $r$. Chapter 4 proves this in general and extends it.
```

A quick table with $E = 12$ V, $r = 2$ Ω confirms it: $R_L = 1$ Ω gives 16 W, $R_L = 2$ Ω gives 18 W ($= 144/8$), $R_L = 4$ Ω gives 16 W, $R_L = 8$ Ω gives 11.5 W.

For a source that is **not** a simple $E$ and $r$, do not use $R_L = r$ blindly. Draw its actual v–i graph and find the point where $V\times I$ is largest.

![A bench supply's graph: a flat 2 A line up to 12 V, then a vertical 12 V line. Curves of constant power V×I; the supply's graph reaches the highest one at the corner, 12 V and 2 A.](fig:c1-bench-supply)

```example A bench supply with two limits
:::given
A bench supply works as an ideal $\given{2\ \text{A}}$ current source as long as its voltage is below $\given{12\ \text{V}}$, and as an ideal 12 V voltage source otherwise (for any current from 2 A down to 0).
:::find
The load resistance for maximum power, and that power.
:::idea There is no inner resistor here, only two limits. Power V · I is largest where both are at their limit: the corner.
:::step Along the current-source part ($I = 2$ A, $V < 12$ V)
$P = 2V$, which grows as $V$ grows
:::step Along the voltage-source part ($V = 12$ V, $I \le 2$ A)
$P = 12I$, which grows as $I$ grows
:::step Both parts are largest at the corner
$P = 12\times2 = 24$ W
:::step Load that puts the supply at the corner
$R_L = 12/2 = 6$ Ω
:::answer
$\ans{R_L = 6\ \Omega,\ P_{max} = 24\ \text{W}}$ at 12 V and 2 A. There is no internal $r$ here to "match".
:::more **Look at the area:** the power is the rectangle under the working point. Within the box 12 V × 2 A the largest rectangle is the box itself: 24 W.

**Wrong turns**
- $\dfrac{E^2}{4r}$ with some invented r.
- Half of 12 V and half of 2 A: 6 W: this belongs to a sloping line, not to a corner.

**What happens at other loads?** 3 Ω: current limit: 2 A, 6 V: 12 W. 12 Ω: voltage limit: 12 V, 1 A: 12 W. Both sides lower ✓.

**Where you meet it:** a solar panel has a rounded corner of this kind: the MPPT electronics looks for it all day. And the capability of a dc motor: constant torque up to the base speed, then constant power: again a corner.
:::remember **Matching holds only for a real inner resistance.**
```

## The v–i graph of a source with a resistor

Combining a source and a resistor shifts and tilts the line. Write the rule with KCL or KVL first, then sketch it.

- **Current source $I_s$ in parallel with $R$**, terminal current $I$ measured **into** the combination in the same direction as $I_s$ flows inside it. KCL: the current entering splits into the source branch ($I_s$) and the resistor branch ($V/R$), so $I = I_s + V/R$. The graph starts at $I_s$ when $V = 0$ and **rises** with slope $1/R$. It crosses $I = 0$ at $V = -I_sR$.
- **Voltage source $E$ in series with $R$**, current $I$ entering the + end. KVL: $V = E + IR$. A line through $(0, E)$ with slope $R$.

Compare these with the practical-source rules above: there the current was measured **out of** the + end, so the sign of the slope flips. The same box gives a rising or falling line depending only on which way you call the current positive.

```watchout
Always write the rule first, with the current direction marked, then sketch it. Do not guess the graph from the picture: a reversed current arrow turns a rising line into a falling one.
```

```example Graph of a current source with a parallel resistor
:::given
A $\given{3\ \text{mA}}$ current source in parallel with $\given{2\ \text{k}\Omega}$. $I$ enters the top terminal, in the same direction as the source current flows inside.
:::find
The $I$–$V$ rule and two points on its graph.
:::idea At the terminal two currents meet: the steady one of the source and the one of the resistor, which grows with V. Their sum is a straight line. For a line two points are enough.
:::step KCL at the top terminal
$I = 3\ \text{mA} + \dfrac{V}{2\ \text{k}\Omega}$
:::step At $V = 0$
$I = 3$ mA
:::step Where $I = 0$
$V/2\ \text{k}\Omega = -3$ mA $\Rightarrow V = -6$ V
:::answer
$\ans{I = 3\ \text{mA} + V/2\ \text{k}\Omega}$: a straight line through $(0,\ 3\ \text{mA})$ and $(-6\ \text{V},\ 0)$, rising with slope 0.5 mA per volt.
:::more **Read the sign with care:** here I **enters** the terminal. If V is negative enough (−6 V), the resistor takes the whole 3 mA in the other direction and nothing comes from outside.

**Wrong turns**
- +6 V: sign.
- Slope 2 instead of 0.5: the graph is I over V: slope = 1/R.

**With the usual arrow** (current coming out): $I_{out} = -I$: then the source current would point the other way.

**Quick drawing:** mark the two crossings with the axes, use a ruler. Then each option of a "which graph" question can be tested with one point: V = 0.

**Thevenin of the same thing:** 6 V behind 2 kΩ: the size of the crossing on the V axis is the open voltage ✓.
:::remember **V = 0 gives the source current; I = 0 gives the open voltage.**
```

```example Same number, two sources
:::given
A resistor $R$ connected to an ideal current source of $I$ amperes takes $\given{32\ \text{W}}$. Connected to an ideal voltage source of the **same number** of volts it takes $\given{8\ \text{W}}$.
:::find
$R$ and $I$.
:::idea A current source fixes I: heat is I²R. A voltage source fixes V: heat is V²/R. With equal numbers, dividing one by the other leaves only R².
:::step Current source forces the current
$I^2R = 32$
:::step Voltage source forces the voltage ($V = I$ in number)
$I^2/R = 8$
:::step Divide the first by the second
$R^2 = 32/8 = 4 \Rightarrow R = 2$ Ω
:::step Back into $I^2R = 32$
$I^2 = 16 \Rightarrow I = 4$ A
:::answer
$\ans{R = 2\ \Omega,\ I = 4\ \text{A}}$. Check: $16/2 = 8$ W ✓.
:::more **Why two different answers for the same resistor?** Pushing 4 A through 2 Ω costs 32 W. Laying 4 V across 2 Ω gives only 2 A: 8 W.

**Quick rule:** the ratio is $R^2$. Ratio 1: R = 1 Ω: there both are equal. Ratio larger than 1: R larger than 1 Ω.

**Wrong turns**
- $R = 32/8 = 4$: the root forgotten.
- Multiplying the two: $I^4 = 256$: I = 4 ✓: this is even a second way: $I^2R\times\dfrac{I^2}{R} = I^4$.

**Change one thing:** put a second equal resistor in series: with the current source 64 W, with the voltage source 4 W. In parallel: 16 W and 16 W. So the kind of source decides whether "more resistance" means more heat or less.
:::remember **Fixed I: P ∝ R. Fixed V: P ∝ 1/R.**
```

## Summary of this section

| Source | Fixed quantity | Decided by the circuit | Internal r | Zero value acts as |
|---|---|---|---|---|
| Ideal voltage source | $v = V_s$ | its current | 0 | short circuit |
| Ideal current source | $i = I_s$ | its voltage | ∞ | open circuit |

- Not allowed: unequal voltage sources in parallel; unequal current sources in series; a shorted voltage source; an open current source.
- Parallel with a V source, or series with an I source: removable for the outside circuit.
- Practical voltage source: $V = E - Ir$; practical current source: $I = I_s - V/r$; equivalent when $E = I_s r$.
- Equivalent ⇔ same $V_{oc}$ and same $I_{sc}$. Internal losses differ. Ideal sources cannot be converted.
- Operating point: $I = E/(r + R_L)$.
- $r \ll R_L$ ⇒ constant voltage; $r \gg R_L$ ⇒ constant current.
- Maximum power from $E$, $r$: $R_L = r$, $P_{max} = E^2/4r$; for other sources, find the largest $V\times I$ on the real graph.

## How the exam asks it

Expect definitions (what an ideal source keeps fixed, its internal resistance), connection rules (which pairs are impossible), source transformation (same $V_{oc}$ and $I_{sc}$), constant-voltage or constant-current behaviour from $r$ against $R_L$, a load line meeting a resistor, and a supply with a current limit and a voltage limit.

**Typical GATE-style question:** A practical voltage source of 12 V and 2 Ω internal resistance is equivalent to a current source of (A) 6 A with 2 Ω in parallel (B) 6 A with 2 Ω in series (C) 24 A with 2 Ω in parallel (D) 12 A with 1 Ω in parallel. Answer: (A).
