## Why we need network theorems

With KCL, KVL, nodal and mesh analysis (Chapters 2 and 3) we can solve any circuit. But very often we do not want **everything**. We want **one** current. Or we want to know what happens when **one** resistor (the load) is changed again and again, like a fan regulator being turned. Solving the whole circuit every time is slow and boring.

**Network theorems** are short cuts for such jobs. They are not new laws of nature. Each one is a clever use of KCL, KVL and Ohm's law. And almost all of them rest on one simple property of ordinary circuits: **linearity**. So we start there.

## What "linear" means

Think of a water tap that is "fair". If you double the pressure, double the water comes out. If you halve the pressure, half the water comes out. No pressure, no water. A resistor behaves like this fair tap: $v = Ri$. Double the voltage, and the current doubles.

Draw the voltage across an element against the current through it. For a resistor you get a **straight line through the origin**. For a diode you get a curve: almost no current up to about 0.7 V, then a sudden rise. Doubling the voltage on a diode does **not** double the current.

![v-i graphs: a resistor is a straight line through the origin, so doubling v doubles i; a diode is a curve, so doubling v does not double i](fig:ec4-linear-vi)

```definition
An element is **linear** if its voltage–current relation is a straight line through the origin, so that "twice the cause gives twice the effect". Examples: $v = Ri$ (resistor), $v = L\,di/dt$ (inductor), $i = C\,dv/dt$ (capacitor), and dependent sources like $v = k\,i_x$ (a fixed number $k$ times some current $i_x$).
A **linear circuit** contains only linear elements and independent sources.
```

(The inductor and capacitor are linear too: if the current wave is doubled, its slope $di/dt$ is doubled, so $v = L\,di/dt$ is doubled.)

A linear circuit obeys two rules. Here "response" means any current or voltage we want to find, and "source" means an independent voltage or current source that drives the circuit.

```definition
1. **Homogeneity (scaling):** multiply every source by a number $k$ → every voltage and current in the circuit is multiplied by $k$.
2. **Additivity:** the response to two sources acting together = the sum of the responses to each source acting alone.
Together these two rules are called the **principle of superposition**. A circuit (or system) that obeys both is **linear**.
```

```remember
- A diode, a transistor, an iron-cored coil that saturates, a lamp whose filament resistance rises as it heats: these are **non-linear**, and superposition fails for them.
- In MCQs, "homogeneity and superposition apply to …" expects **linear time-invariant** systems. (Strictly, linearity alone is enough: a linear time-variant system also obeys superposition. A non-linear system never does.)
```

```example Homogeneity
:::given
In a resistive circuit with one source, a 10 V source makes 2 A flow in resistor $R$.
:::find
Current in $R$ if the source becomes 25 V.
:::idea In a linear circuit everything grows together. 2.5 times the source, 2.5 times every current; no resistor needs to be known.
:::step Scale factor of the source
$25/10 = 2.5$
:::step Every current scales by the same factor
$2\times2.5 = 5$ A
:::answer
5 A. We did not need to know any resistor value. Sense check: 2.5 times the push, 2.5 times the flow ✓.
:::more **A recipe for 4 people cooked for 10:** everything × 2.5. No one asks how the salt works.

**Wrong turns**
- 2 + 15 = 17 or 2 + 1.5: added instead of scaled.
- Power scaled by 2.5 too: power goes with the **square**: 6.25 times.

**When is scaling not allowed?**
- There is a second source that stays as it was: then only **its own share** stays.
- A diode or a lamp whose resistance changes.
- A dependent source is no problem: it scales too.

**Change one thing:** source turned round: −2.5 times: −5 A: just the sign.

**The clever use:** you may choose the answer first: suppose the last resistor has 1 A, walk back to the source, then scale (ladder lesson). And in the laboratory: test a 400 V machine at 40 V and multiply the currents by ten, as long as the iron is not saturated: saturation is where linearity ends in real machines.
:::remember **One source: just scale.**
```

## Why a linear circuit obeys superposition

Let us not just believe the additivity rule. Let us **see** it come out of a real circuit.

Take this circuit (it is drawn in the first panel of the superposition picture further below): a 12 V source with a 4 Ω resistor feeds node A. A 3 A current source also pushes current into node A. A 2 Ω resistor goes from A to the bottom wire (ground, 0 V). Call the voltage of node A $V_A$ (in volts).

Write KCL at node A: current leaving through 4 Ω + current leaving through 2 Ω = current coming in from the 3 A source.

$$\frac{V_A - 12}{4} + \frac{V_A}{2} = 3$$

Now solve it slowly, and **keep the 12 and the 3 separate**. Move the source terms to the right:

$$V_A\left(\frac14 + \frac12\right) = \frac{12}{4} + 3 \quad\Rightarrow\quad \frac34\,V_A = \frac{12}{4} + 3$$

Multiply both sides by $\frac43$:

$$V_A = 12\times\frac13 \;+\; 3\times\frac43 = 4 + 4 = 8\ \text{V}$$

Look at the answer. It is **one number times the 12 V source, plus another number times the 3 A source**. The first part (4 V) does not care about the 3 A at all. If the 3 A source were zero, only this part would be left. So the first part is exactly "the answer with the 12 V source acting alone". In the same way, the second part (4 V) is "the answer with the 3 A source acting alone".

This is not luck. In a linear circuit, every KCL, KVL and Ohm's-law equation is made only of "a number times an unknown" added together, plus the source values. Solving such equations never squares anything and never multiplies two unknowns together. So every answer always comes out in the same form:

$$\text{response} = a_1\times(\text{source 1}) + a_2\times(\text{source 2}) + \dots$$

where $a_1, a_2$ are fixed numbers set by the resistors. Put all sources except one to zero, and only that source's term is left. That is the **superposition theorem**. Homogeneity is visible in the same line: double every source, and every term doubles.

### What "a source set to zero" looks like

A source that gives zero must be replaced by an element that gives zero of the same thing:

- A **voltage source** of 0 V keeps zero voltage between its ends whatever current flows. That is exactly what a plain wire does. So a voltage source switched off = **short circuit**.
- A **current source** of 0 A lets zero current through whatever voltage appears. That is exactly what a break in the wire does. So a current source switched off = **open circuit**.

![Switching off sources: an ideal voltage source becomes a wire, an ideal current source becomes a gap; any internal resistance stays in place](fig:ec4-kill-sources)

If a practical source has internal resistance, only the **ideal** part becomes zero. The resistance is a real part of the circuit, so it **stays**.

**Dependent sources are never switched off.** A dependent source is not a "cause" from outside. Its value is decided by a current or voltage inside the circuit, just as a resistor's voltage is decided by its own current ($v = Ri$). In the equations it sits on the left side, with the unknowns, not on the right side with the sources. So it stays in every sub-circuit. (Lesson 4 shows what goes wrong if you remove it.)

```definition
**Superposition theorem:** In a linear circuit with **more than one independent source**, the current (or voltage) in any element equals the **algebraic sum** (sum with signs) of the currents (or voltages) produced by each independent source acting **alone**, with all other independent sources switched off.
Switching off: ideal voltage source → **short**; ideal current source → **open**; internal resistances stay; **dependent sources stay**.
```

## Using superposition, step by step

1. Keep one independent source. Switch off all other independent sources.
2. Find the wanted current or voltage in this simpler circuit. Mark its direction with an arrow.
3. Repeat for each independent source in turn.
4. **Add** the results with signs: same direction adds, opposite direction subtracts.

The picture shows the circuit we solved above, split into its two "one source" circuits.

![Superposition: the full circuit, then the 12 V source alone (3 A source opened) and the 3 A source alone (12 V source shorted); the 2 A and 2 A in the 2 ohm resistor add to 4 A](fig:ec4-super-split)

```example Two sources, one resistor
:::given
The circuit in the picture: 12 V source with 4 Ω in series feeding node A; a 3 A current source into A; 2 Ω from A to ground.
:::find
Current in the 2 Ω resistor.
:::idea Let each source work alone and send the other home: a voltage source at home is a wire, a current source at home is a gap. Then add.
:::step 12 V alone (3 A source opened): one loop, 4 Ω and 2 Ω in series
$4 + 2 = 6\ \Omega$
:::step Loop current
$12/6 = 2$ A, downward in the 2 Ω
:::step 3 A alone (12 V source shorted): the 3 A splits between 2 Ω and 4 Ω (current divider: share of one branch = total × the other resistance ÷ sum)
share of 2 Ω $= 3\times\dfrac{4}{4+2}$
:::step Multiply
$3\times\dfrac{4}{6} = 2$ A downward
:::step Same direction, so add
$2 + 2 = 4$ A
:::answer
4 A downward in the 2 Ω. Check with the nodal answer above: $V_A = 8$ V, and $8/2 = 4$ A ✓. Also look at the 4 Ω: with 12 V alone it carries 2 A towards A; with 3 A alone it carries 1 A away from A. Net $2 - 1 = 1$ A towards A, and indeed $(12 - 8)/4 = 1$ A ✓.
:::more **Two people push a cart:** note what each does alone, then add.

**Wrong turns**
- Voltage source left in as a gap (opened) or current source as a wire: just turned round. Think: 0 V = wire, 0 A = gap.
- Divider for the 3 A with 2 Ω on top: 1 A: that is the share of the 4 Ω.
- Powers added: $2^2\times2 + 2^2\times2 = 16$ W, but the truth is $4^2\times2 = 32$ W.

**Is superposition the quickest way here?** No: one node, one equation: $\dfrac{V - 12}{4} + \dfrac V2 = 3$: V = 8. It pays when the question asks for "the share of each source" or when the sources have different frequencies: then it is the **only** way.

**Change one thing:** the 3 A source turned round: 2 − 2 = 0 A: V_A = 0: the 12 V source delivers 3 A, and all of it goes into the current source. Such zero cases are favourite exam questions: "for which I is the current zero?"
:::remember **V off: short. I off: open.**
```

```example Two voltage sources: signs matter
:::given
A 10 V source with 2 Ω in series feeds node A from the left. A 4 V source with 2 Ω in series feeds node A from the right. Both sources have their + side towards A. A 4 Ω resistor goes from A down to ground.
:::find
Current in the 4 Ω resistor. Then the same if the 4 V source is turned round.
:::idea Each battery alone pushes its share down. If one is turned round, its share comes from below and must be taken away.
:::step 10 V alone (4 V shorted): resistance seen by the 10 V source $= 2 + (2\parallel4)$
$2\parallel4 = \dfrac{2\times4}{2+4} = 1.333\ \Omega$
:::step Total
$2 + 1.333 = 3.333\ \Omega$
:::step Current from the 10 V source
$10/3.333 = 3$ A
:::step Share going down the 4 Ω (divider with the 2 Ω)
$3\times\dfrac{2}{2+4} = 1$ A down
:::step 4 V alone (10 V shorted): the circuit is the mirror image, so the source again sees 3.333 Ω
$4/3.333 = 1.2$ A
:::step Share going down the 4 Ω
$1.2\times\dfrac{2}{6} = 0.4$ A down
:::step Both down: add
$1 + 0.4 = 1.4$ A
:::step 4 V turned round: its share now flows **up** the 4 Ω, so subtract
$1 - 0.4 = 0.6$ A down
:::answer
1.4 A down; 0.6 A down if the 4 V source is reversed. Check by nodal analysis: $\dfrac{V-10}{2} + \dfrac{V-4}{2} + \dfrac{V}{4} = 0$; multiply by 4: $2V - 20 + 2V - 8 + V = 0$, so $5V = 28$, $V = 5.6$ V, and $5.6/4 = 1.4$ A ✓.
:::more **Two brothers carrying water to the same bucket:** if one turns round, he takes away.

**Wrong turns**
- 14 V in one loop: the sources are not in series.
- 3 + 1.2 = 4.2 A: source currents added instead of their shares.
- Reversed: 1.4 → −1.4: only **one** source is turned.

**Millman:** $V = \dfrac{10/2 + 4/2}{\frac12 + \frac12 + \frac14} = \dfrac{7}{1.25} = 5.6$ V ✓; reversed: $\dfrac{5 - 2}{1.25} = 2.4$ V: 0.6 A ✓. Quickest.

**What does the 4 V battery do?** $(4 - 5.6)/2 = -0.8$ A: it is charged by the 10 V one. In superposition: 1.2 A out (own) minus 2 A in (from the other): −0.8 ✓: the shares of one branch may have different signs.

**The factor per volt:** 0.1 A for each volt of either source: $I = 0.1V_1 + 0.1V_2$: now any pair of voltages takes two seconds: 24 V and −6 V: 1.8 A. This is the thought of the next example.
:::remember **Add with signs.**
```

### The "black box" question

Because every response is $a_1 \times$ (source 1) $+ a_2 \times$ (source 2), we can find $a_1$ and $a_2$ from two measurements, without seeing inside the circuit. Exams love this.

```example Linear black box
:::given
A linear circuit has two sources $V_1$ and $V_2$. With $V_1 = 10$ V and $V_2 = 0$, the current in a branch is 2 A. With $V_1 = 0$ and $V_2 = 10$ V, it is 1 A.
:::find
The current when $V_1 = 20$ V and $V_2 = -10$ V.
:::idea The box is closed, but it is linear. Each volt of V₁ gives so many amperes, each volt of V₂ so many. Two tests tell both numbers.
:::step The current must be $I = a_1V_1 + a_2V_2$. The first test gives $a_1$
$a_1 = 2/10 = 0.2$ A per volt
:::step The second test gives $a_2$
$a_2 = 1/10 = 0.1$ A per volt
:::step Part from $V_1$
$0.2\times20 = 4$ A
:::step Part from $V_2$
$0.1\times(-10) = -1$ A
:::step Add
$4 + (-1) = 3$ A
:::answer
3 A. Sense check: doubling $V_1$ doubles its 2 A to 4 A; reversing $V_2$ reverses its 1 A; $4 - 1 = 3$ ✓.
:::more **A shop with two goods:** two bills tell you both prices; then you can calculate any shopping basket.

**Wrong turns**
- 2 + 1 = 3 by chance the same number: with other values it fails: test V₁ = 20, V₂ = 10: 5 A.
- −10 V treated as +10.

**If the box has its own source inside:** $I = a_1V_1 + a_2V_2 + b$: then **three** tests are needed: the third with both at zero. GATE likes this: "with V = 0 the current is 1 A, with V = 10 it is 3 A; for V = 25?" b = 1, a = 0.2: 6 A. Scaling 3 × 2.5 = 7.5 would be wrong.

**Tests that mix both:** (10, 10) → 4 A, (10, −5) → 1 A: two equations: $10a_1 + 10a_2 = 4$, $10a_1 - 5a_2 = 1$: $a_2 = 0.2$, $a_1 = 0.2$.

**In control:** this is the transfer function idea: output = sum of (gain × input).
:::remember **I = a₁V₁ + a₂V₂.**
```

```remember
- Superposition is used when a circuit has **several independent sources** (voltage and/or current). With a single source there is nothing to superpose.
- Any response of a linear circuit $= a_1 S_1 + a_2 S_2 + \dots$ (each $S$ is a source value, each $a$ a fixed number).
```

## Superposition does not work for power

Power in a resistor is $P = I^2R$. It depends on the **square** of the current. A square is not "a number times the current", so power is not linear, and adding powers is wrong.

Let us see exactly what goes wrong. Say source 1 alone gives current $i_1$ in a resistor $R$, and source 2 alone gives $i_2$. Both together give $i_1 + i_2$ (currents **do** add). The power is

$$P = R(i_1 + i_2)^2 = \underbrace{R\,i_1^2}_{P_1} + \underbrace{R\,i_2^2}_{P_2} + \underbrace{2R\,i_1i_2}_{\text{extra}}$$

The first two terms are the powers of the sources acting alone. But there is an **extra cross term** $2Ri_1i_2$. It is positive when the currents are in the same direction (they help each other) and negative when they oppose. So **add the currents first, then square**.

![P = I squared R is a parabola: 2 W at current i1 and 8 W at 2 i1, but at the total current 3 i1 the power is 18 W, not 2 + 8 = 10 W](fig:ec4-power-parabola)

From $P_1 = Ri_1^2$ we get $i_1 = \sqrt{P_1/R}$, and in the same way $i_2 = \sqrt{P_2/R}$. Then $P = R(i_1 \pm i_2)^2 = (\sqrt{P_1} \pm \sqrt{P_2})^2$. The $R$ cancels, so we do not even need its value.

```formula
$$P_{total} = \left(\sqrt{P_1} \pm \sqrt{P_2}\right)^2$$
(+ when the two currents are in the same direction, − when opposite. DC or the same frequency only.)
```

```example Power from each source alone
:::given
Resistor $R$ takes 2 W with source $V$ alone and 8 W with source $I$ alone; both currents flow in the same direction.
:::find
Power with both sources.
:::idea Currents may be added, powers not, because power goes with the square. Go back to the currents, add, and square again.
:::step Current from $V$ alone
$i_1 = \sqrt{2/R}$
:::step Current from $I$ alone
$i_2 = \sqrt{8/R} = \sqrt{4\times2/R} = 2\sqrt{2/R} = 2i_1$
:::step Total current (currents do add)
$i_1 + 2i_1 = 3i_1$
:::step Power goes with current squared: 3 times the current gives $3^2 = 9$ times the power of $i_1$ alone
$P = 9\times2 = 18$ W
:::step Same by the formula
$(\sqrt2 + \sqrt8)^2 = (1.414 + 2.828)^2 = 4.243^2 = 18$ W
:::answer
18 W, **not** 2 + 8 = 10 W. If the currents were opposite: total $2i_1 - i_1 = i_1$, so $P = 2$ W.
:::more **Two people push together:** the cart becomes three times as fast, its energy nine times.

**Wrong turns**
- 10 W: powers added.
- $\sqrt2 + \sqrt8 = 4.24$ given as the power: square it.
- Opposite: 8 − 2 = 6 W.

**In the head:** 2 : 8 = 1 : 4, so currents 1 : 2; together 3: 9 × 2 = 18 ✓; opposite: 1: 2 W ✓.

**The two possible answers** 18 and 2 always lie on both sides of the simple sum 10: difference $\pm2\sqrt{P_1P_2} = \pm8$ ✓. This cross term is what "adding powers" forgets.

**When may powers be added?** If the cross term has the average zero: different frequencies, or dc with ac: next example. Or for two currents of the same frequency with 90° between them.

**The same in sound and light:** two loudspeakers with the same tone may be four times as loud, or silent.
:::remember **P = (√P₁ ± √P₂)².**
```

### The one case where powers do add: different frequencies

Suppose the two currents have **different frequencies**, for example a DC current and a 50 Hz current, or 50 Hz and 150 Hz. The cross term $2Ri_1i_2$ is then a wave that is positive half the time and negative half the time. Over a long time its **average is zero**. Heating depends on the average power, so

$$P_{avg} = P_1 + P_2 \quad(\text{different frequencies only})$$

```example DC plus AC in one resistor
:::given
A 2 Ω resistor carries a DC current of 3 A and, at the same time, a 50 Hz current of 4 A (rms).
:::find
The average power and the rms value of the total current.
:::idea DC and AC have different rhythms: once they help, once they hinder, and on average it cancels. Only then the powers add.
:::step Power of the DC part
$3^2\times2 = 18$ W
:::step Power of the AC part (the rms value gives the average power)
$4^2\times2 = 32$ W
:::step Different frequencies: the cross term averages to zero, so add
$18 + 32 = 50$ W
:::step rms of the total: $I_{rms}^2\times2 = 50$
$I_{rms}^2 = 25$
:::step Square root
$I_{rms} = 5$ A
:::answer
50 W and 5 A rms. Note that $3 + 4 = 7$ A would be wrong: the two parts add like the sides of a right triangle, $\sqrt{3^2 + 4^2} = 5$ ✓.
:::more **A steady wind and a swing:** the swing gains with the wind as much as it loses against it.

**Wrong turns**
- 7 A and 98 W.
- 4 A as a peak: then rms 2.83: 16 W: read "rms" or "peak".
- $18 + 32$ also when both parts are dc: no: then $7^2\times2$.

**What do the meters show?** PMMC: 3 A (average). Moving iron and hot wire: 5 A. This is the usual second question.

**General:** $I_{rms} = \sqrt{I_0^2 + I_1^2 + I_2^2}$ and so on with the rms value of each frequency. For $i = 3 + 4\sqrt2\sin\omega t + 2\sqrt2\sin3\omega t$: $\sqrt{9 + 16 + 4} = 5.39$ A.

**With different impedances:** each frequency has its own X: calculate the current for each frequency separately, then add the powers. That is how harmonic questions are solved.

**Ripple:** ac part ÷ dc part = 4/3 = 1.33.
:::remember **Different frequencies: powers add, rms as √(a² + b²).**
```

```watchout
- Superposition works with AC too. Sources of the **same** frequency: add their phasors. Sources of **different** frequencies: find each response separately (each with its own reactances, since $X_L = \omega L$ changes with frequency) and add them as **time functions**, never as phasors.
- Powers never add for DC + DC or for the same frequency. They do add (as averages) for different frequencies.
```

## Two more theorems that come from the same ideas

### Reciprocity theorem

Put a voltage source at one place in a resistor network and an ammeter (zero resistance) at another place. Now **swap** them. The ammeter reads the **same** current.

![Reciprocity: a 10 V source at the left and an ammeter at the right read 1.25 A; swap them and the reading is still 1.25 A](fig:ec4-reciprocity)

Why? A resistor works the same in both directions: the same resistor that lets current go from node 1 to node 2 lets it go from node 2 to node 1 just as easily. Because of this, the "transfer" from place 1 to place 2 equals the transfer from place 2 to place 1. (The full proof uses the fact that the nodal equations have a symmetric table of conductances; that is beyond GATE, so take the reason in words.) A dependent source breaks this symmetry, because it pushes in one direction only.

```definition
**Reciprocity theorem:** In a linear, bilateral (works the same both ways), passive network with a **single** source, the ratio (response at place 2) / (source at place 1) stays the same when the source and the response are swapped. It holds for a voltage source with a current response (ammeter), or for a current source with a voltage response (voltmeter).
It does **not** hold if the network has dependent sources (transistor models, op-amps) or non-linear elements.
```

```example Checking reciprocity
:::given
A T-network: left arm 2 Ω, middle arm (to the bottom wire) 4 Ω, right arm 4 Ω. Case 1: 10 V at the left, an ammeter shorting the right end. Case 2: 10 V at the right, the ammeter at the left.
:::find
The ammeter reading in both cases.
:::idea Swap source and ammeter: the reading stays the same, though the circuit looks quite different from the other side.
:::step Case 1: resistance seen by the source $= 2 + (4\parallel4)$
$2 + 2 = 4\ \Omega$
:::step Source current
$10/4 = 2.5$ A
:::step Share in the right arm (the two 4 Ω split it equally)
$2.5\times\dfrac{4}{4+4} = 1.25$ A
:::step Case 2: resistance seen by the source $= 4 + (4\parallel2)$
$4\parallel2 = \dfrac{4\times2}{6} = 1.333\ \Omega$, so total $5.333\ \Omega$
:::step Source current
$10/5.333 = 1.875$ A
:::step Share in the left arm (2 Ω, divider with 4 Ω)
$1.875\times\dfrac{4}{4+2} = 1.25$ A
:::answer
1.25 A both times, even though the source currents (2.5 A and 1.875 A) are different ✓.
:::more **A valley with an echo:** A hears B as loudly as B hears A, although the valley looks different from each side.

**Why?** The resistance matrix is symmetric: $R_{12} = R_{21}$. $I_2 = \dfrac{V_1R_{12}}{\Delta}$: exchange 1 and 2: the same.

**Wrong turns**
- Expecting equal **source** currents.
- Exchanging a voltage source and a **voltmeter**: not the theorem. Allowed pairs: V source ↔ ammeter, or I source ↔ voltmeter.
- Directions forgotten: they are exchanged too.

**Use:** case 2 was not necessary: 1.25 A at once. And GATE's form: "10 V at port 1 gives 1.25 A in port 2. Now 40 V stand at port 2: current at port 1?" 5 A: reciprocity plus scaling.

**Not reciprocal:** circuits with dependent sources, transistors, op-amps, diodes, gyrators.

**In two-port language:** $z_{12} = z_{21}$, $AD - BC = 1$: next chapters.
:::remember **Reciprocity: one source, only R, L, C.**
```

### Tellegen's theorem: power always balances
<!-- gate: skip -->

Superposition fails for power, but power is never lost. In **any** circuit, the power delivered by some branches equals the power absorbed by the others.

Why? Give every node a voltage $e$ (measured from ground). A branch from node $a$ to node $b$ has voltage $v = e_a - e_b$ and carries current $i$ from $a$ to $b$. Its absorbed power is $(e_a - e_b)\,i$. Add this over all branches and collect the terms node by node. Node $a$ appears as $e_a$ times (the sum of all currents **leaving** node $a$). By KCL that sum is zero. So every node gives zero, and the total is zero.

```definition
**Tellegen's theorem:** For any circuit, with every branch voltage $v_k$ and current $i_k$ taken with the passive sign convention (current entering the + end),
$$\sum_{\text{all branches}} v_k\,i_k = 0$$
It uses **only KCL and KVL**, so it holds for linear, non-linear and time-varying elements alike. It is the law of conservation of power for circuits.
```

Check it on our first circuit ($V_A = 8$ V): the 12 V source sends 1 A out of its + end, so it delivers $12\times1 = 12$ W. The 3 A source has 8 V across it and delivers $8\times3 = 24$ W. The 4 Ω absorbs $1^2\times4 = 4$ W, and the 2 Ω absorbs $4^2\times2 = 32$ W. Delivered $12 + 24 = 36$ W = absorbed $4 + 32 = 36$ W ✓.

## How the exam asks it

```remember
- Linear = homogeneity + additivity = superposition.
- Any response $= a_1S_1 + a_2S_2 + \dots$, so two measurements fix a two-source "black box".
- Switch off: voltage source → short; current source → open; internal resistances stay; dependent sources stay.
- Add currents/voltages with signs; never add powers (DC or same frequency). $P = (\sqrt{P_1} \pm \sqrt{P_2})^2$.
- Different frequencies: average powers add; rms $= \sqrt{I_1^2 + I_2^2}$.
- Reciprocity: linear, bilateral, passive, single source; fails with dependent sources.
- Tellegen: $\sum v_ki_k = 0$; needs only KCL and KVL; true for any network.
```

```watchout
- A current source is switched off by **opening** it, not shorting it.
- Do not switch off a dependent source.
- Do not add powers; add currents first, then square.
- Superposition with AC: same frequency → phasors; different frequencies → add in the **time domain**.
```

**Typical GATE-style question:** A circuit has two sources. With only source 1, the current in R is 2 A; with only source 2, it is −3 A. With both, the current is (A) 5 A (B) −1 A (C) 1 A (D) −5 A. Answer: (B), $2 + (-3) = -1$ A.
