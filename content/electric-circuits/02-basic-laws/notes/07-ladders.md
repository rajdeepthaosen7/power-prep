## The ladder network

A **ladder** is a chain of repeated sections. Each section has a **series** element (along the top rail) and a **shunt** element (from the top rail down to the bottom rail). Drawn out, it looks like a ladder lying on its side: the two rails are the sides, and the shunt elements are the rungs.

![A ladder: series elements along the top, shunt elements down to the bottom rail](fig:c2-ladder)

Ladders are everywhere: a long cable or power line is a ladder of tiny series resistances and shunt leakages; attenuators (circuits that cut a signal down in steps) and digital-to-analog converters are ladders too. In the exam, ladders come in two kinds: **finite** ladders (find $R_{in}$, or the voltage at the far end) and **infinite** ladders (find $R_{in}$). Both are solved by one idea: **work from the end that is easy**.

Symbols: $R_s$ is the series resistor of a section, $R_p$ the shunt (parallel) resistor, and $R_{in}$ the resistance seen at the input terminals.

## A finite ladder: start from the far end

Look at a ladder from the input. Every element seems tangled with every other one. Now look from the **far end**. The last shunt and the last series element are plainly in series (nothing else leaves the joint between them). Combine them, and the result sits plainly in parallel with the next shunt. Combine again, and the result is in series with the next series element. The ladder **folds up** one rung at a time, like rolling up a mat from its far end.

1. Start with the element **farthest from the input**.
2. Combine it with the next element: series or parallel, whichever it is.
3. Repeat until you reach the input.

![A finite ladder folded up from the far end, one rung at a time](fig:c2-ladder-fold)

```example Input resistance of a two-section ladder
From the input: a 2 Ω series, a 3 Ω shunt, a 1 Ω series and a 6 Ω shunt (last).
:::given
$\given{2}$ series, $\given{3}$ shunt, $\given{1}$ series, $\given{6}$ shunt (Ω).
:::find
$\find{R_{in}}$.
:::idea At the input everything hangs together, but at the far end the last two are simply in series. Start there and fold towards the input.
:::step Far end: the 1 Ω series leads only into the 6 Ω shunt, so they are in series: $1 + 6$
$7\ \Omega$ (panel b)
:::step This 7 Ω hangs across the same two rails as the 3 Ω shunt: parallel, $3\times7/(3 + 7)$
$21/10 = 2.1\ \Omega$ (panel c)
:::step In series with the first 2 Ω: $2 + 2.1$
$R_{in} = \ans{4.1\ \Omega}$ (panel d)
:::answer
$R_{in} = 4.1$ Ω. Bounds check: more than the first series resistor (2 Ω), less than 2 Ω + 3 Ω = 5 Ω (the most the rest could add, since the rest is in parallel with 3 Ω) ✓.
:::more **A chain of dependents:** the last one hangs only on the one before him. So you begin with him.

**Wrong turns**
- 2 + 3 + 1 + 6 = 12.
- From the front: 2 + 3 = 5: the 2 Ω and 3 Ω are not in series: at their joint the 1 Ω also leaves.
- 1 Ω and 6 Ω in parallel with 3 Ω separately.

**One line, read from inside out:** $2 + \dfrac{1}{\frac13 + \dfrac{1}{1 + 6}}$: a continued fraction. On the calculator: 6 + 1 = 7 → 1/x → + 1/3 → 1/x → + 2 = 4.1 ✓. This is the quickest way for long ladders.

**Forward for currents:** 41 V: 10 A; at the node 21 V: 7 A in the 3 Ω, 3 A in the rest; at the end 18 V.

**Where are ladders real?** A feeder with houses along the street: series = wire, shunt = house. A long line: series impedance, shunt capacitance. R-2R converters in electronics.
:::remember **Fold from the far end.**
```

```example Another finite ladder
From the input: a 5 Ω series, a 12 Ω shunt, a 2 Ω series and a 4 Ω shunt (last).
:::given
$\given{5}$ series, $\given{12}$ shunt, $\given{2}$ series, $\given{4}$ shunt (Ω).
:::find
$\find{R_{in}}$.
:::idea The same folding. If one resistor is double the other, two thirds of the smaller one is the answer.
:::step Far end in series: $2 + 4$
$6\ \Omega$
:::step In parallel with 12 Ω ($R \parallel 2R = \tfrac23\times6$)
$4\ \Omega$
:::step Add the first series 5 Ω
$R_{in} = \ans{9\ \Omega}$
:::answer
9 Ω. The ratio shortcut $R \parallel 2R = \tfrac23R$ (lesson 2) saved the product over sum.
:::more **Look for doubles and equals:** 6 and 12 → 4; 6 and 6 → 3; 6 and 3 → 2. With these three you can fold most exam ladders in the head.

**Wrong turns**
- 5 + 12 + 2 + 4 = 23.
- 12 ∥ 4 = 3, + 2 + 5 = 10: the 2 Ω skipped.

**Output with 18 V:** current 2 A; node: 18 − 10 = 8 V; the far path: 8/6 = 1.333 A; last 4 Ω: 5.33 V. Power check: $4\times5 + \dfrac{64}{12} + \dfrac{64}{6} = 20 + 5.33 + 10.67 = 36 = 18\times2$ ✓.

**Change one thing:** last shunt open: 5 + 12 = 17 Ω (the 2 Ω hangs loose). Last shunt shorted: 5 + (12 ∥ 2) = 6.71 Ω. The true 9 lies between ✓: open and short give limits for any unknown load at the end.

These two values are also the start of two-port parameters: open- and short-circuit tests.
:::remember **R ∥ 2R = ⅔R.**
```

### Working backwards for voltages (the "assume 1 V" trick)

Now the question is different: a voltage is applied at the input; find the voltage at the far end. The forward way is to find $R_{in}$, then the input current, then divide again and again. There is a quicker way that needs only additions.

**Why it works: a resistive network is linear.** Every element obeys $V = IR$, a straight-line rule. So if you double the source, every current and every voltage in the network doubles: double the push, double every flow. In general, if the input is multiplied by $k$, every voltage and current is multiplied by $k$.

So we may **pretend**. Assume a convenient value at the far end (1 V or 1 A), walk back to the input with Ohm's law and KCL, and see what input that needs. Then scale everything by
$$k = \frac{\text{actual input}}{\text{input you got}}$$

![Assume 1 V across the last shunt and walk back to the input: the numbers grow 1, 2, 3, 5 and need no division](fig:c2-ladder-backward)

```example Output of a 1 Ω ladder, by assuming 1 V
Ladder: 1 Ω series, 1 Ω shunt, 1 Ω series, 1 Ω shunt (last), fed with 13 V.
:::given
All four resistors $\given{1\ \Omega}$; input $\given{13}$ V.
:::find
The voltage $\find{V_{out}}$ across the last shunt.
:::idea Forward one would have to find many currents. Backward it is only counting: suppose 1 V at the end, walk to the input, then scale.
:::step Assume 1 V across the last shunt. Its current: $1/1$
$1$ A
:::step The series 1 Ω before it carries the same 1 A; its drop: $1\times1$
$1$ V
:::step Middle node (KVL): $1 + 1$
$2$ V
:::step Middle shunt current: $2/1$
$2$ A
:::step First series 1 Ω carries both (KCL): $1 + 2$
$3$ A
:::step Its drop: $3\times1$
$3$ V
:::step Input needed: $2 + 3$
$5$ V
:::step Real input is 13 V: scale factor $13/5$
$k = 2.6$
:::step Real output: $1\times2.6$
$V_{out} = \ans{2.6\text{ V}}$
:::answer
2.6 V. Check by the forward way: $R_{in} = 1 + 1 \parallel (1 + 1) = 1 + \tfrac23 = \tfrac53$ Ω; input current $13\div\tfrac53 = 7.8$ A; middle node $13 - 7.8 = 5.2$ V; last shunt gets half of that, $2.6$ V ✓.
:::more **Climbing backwards from the summit:** at the top there is only one path. Every step down gives exactly one number.

**Pattern:** 1, 1, 2, 3, 5: the Fibonacci numbers! Voltage and current take turns. For three sections: 8, 13: ratio 13 : 1. So with 13 V a three-section ladder gives 1 V. GATE has used this.

**Wrong turns**
- 13/4 = 3.25 V: equal sharing.
- 13 × ½ × ½: each section taken as a divider by two: the second section loads the first.
- Reading the scale the wrong way: 5 V in gives 1 V out: so 13 → 2.6.

**Why is assuming allowed?** The circuit is linear: double the input, double everything. With a diode inside it would be forbidden.

**All other answers too:** source current 3 × 2.6 = 7.8 A ✓ from the same table: one table, every question.
:::remember **Assume 1, walk back, scale.**
```

```example A 2 Ω ladder fed with 15 V
Ladder: 2 Ω series, 2 Ω shunt, 2 Ω series, 2 Ω shunt (last), fed with 15 V.
:::given
All four resistors $\given{2\ \Omega}$; input $\given{15}$ V.
:::find
$\find{V_{out}}$ across the last shunt.
:::idea The same walk with 2 Ω. The voltages come out the same as before, because only ratios matter.
:::step Assume 1 V at the end. Last shunt current: $1/2$
$0.5$ A
:::step Series drop before it: $0.5\times2$
$1$ V
:::step Middle node: $1 + 1$
$2$ V
:::step Middle shunt current: $2/2$
$1$ A
:::step First series current: $0.5 + 1$
$1.5$ A
:::step Its drop: $1.5\times2$
$3$ V
:::step Input needed: $2 + 3$
$5$ V
:::step Scale: $15/5$
$k = 3$
:::step Real output: $1\times3$
$V_{out} = \ans{3\text{ V}}$
:::answer
3 V. Notice the ratio input : output is 5 : 1 for **any** ladder of four equal resistors of this shape, whatever their value, because scaling every resistor changes no ratio (lesson 3).
:::more **Same shape, same shares:** if all are doubled, only the currents are halved.

**Wrong turns**
- 1.5 V: "resistors doubled, so half the voltage".
- Source current 1.5 A: that belongs to the assumed 5 V; real: 1.5 × 3 = 4.5 A.

**$R_{in}$ as a check:** 2 + 2 ∥ 4 = 3.333 Ω: 15/3.333 = 4.5 A ✓.

**Table for equal ladders**

| sections | V_in : V_out | R_in |
|---|---|---|
| 1 | 2 : 1 | 2 R |
| 2 | 5 : 1 | 1.667 R |
| 3 | 13 : 1 | 1.625 R |
| endless | falls by 2.618 per section | 1.618 R |

So $R_{in}$ settles very quickly: from the third section on nobody at the input notices what stands behind. That is the idea of the endless ladder in the next examples, and also of a long transmission line: its input shows the characteristic impedance.
:::remember **Equal resistors: always 5 : 1 for two sections.**
```

## The infinite ladder

If the ladder goes on forever, we cannot start from the far end, because there is none. But an endless ladder has a beautiful property: **cut off the first section, and what is left is the same endless ladder.** One rung fewer out of infinitely many is still infinitely many. So the part after the first section has the same input resistance $R$ as the whole ladder.

![An infinite ladder is one section followed by the same infinite ladder, so R = Rs + (Rp ∥ R)](fig:c2-infinite-self)

**Deriving the equation.** Let one section be a series $R_s$ then a shunt $R_p$, and let the whole ladder have input resistance $R$.

1. Replace "everything after the first section" by its resistance, $R$. It sits across the rails, in parallel with the first shunt $R_p$.
2. The first series $R_s$ is in series with that combination:
$$R = R_s + (R_p \parallel R) = R_s + \frac{R_pR}{R_p + R}$$
3. Multiply both sides by $(R_p + R)$: $R(R_p + R) = R_s(R_p + R) + R_pR$.
4. Open the brackets: $RR_p + R^2 = R_sR_p + R_sR + R_pR$.
5. The $RR_p$ on the left cancels the $R_pR$ on the right: $R^2 = R_sR_p + R_sR$.
6. Bring everything to one side:
$$R^2 - R_sR - R_sR_p = 0$$
7. Quadratic formula: $R = \dfrac{R_s \pm \sqrt{R_s^2 + 4R_sR_p}}{2}$. The square root is bigger than $R_s$, so the minus sign would give a negative resistance, which is impossible. Take the plus sign.

```formula
**Infinite ladder** (series $R_s$ first, then shunt $R_p$, repeating):
$$R = R_s + (R_p \parallel R) \quad\Rightarrow\quad R^2 - R_sR - R_sR_p = 0 \quad\Rightarrow\quad R = \frac{R_s + \sqrt{R_s^2 + 4R_sR_p}}{2}$$
Bounds: $R_s < R < R_s + R_p$.
```

**Why the bounds.** $R = R_s + (R_p \parallel R)$, and the parallel part is more than 0 but less than $R_p$ (parallel is smaller than the smallest). So $R$ lies between $R_s$ and $R_s + R_p$. These two numbers alone often kill two options.

```example Infinite ladder with Rs = 2 Ω, Rp = 1 Ω
Every section has a 2 Ω series resistor followed by a 1 Ω shunt.
:::given
$\given{R_s = 2\ \Omega}$, $\given{R_p = 1\ \Omega}$.
:::find
$\find{R_{in}}$.
:::idea An endless ladder without its first section is still endless: it looks the same. So put R itself in place of the rest.
:::step Equation: $R^2 - R_sR - R_sR_p = 0$ with $R_s = 2$, $R_sR_p = 2$
$R^2 - 2R - 2 = 0$
:::step Quadratic formula: $R = \dfrac{2 + \sqrt{4 + 8}}{2}$
$\dfrac{2 + \sqrt{12}}{2}$
:::step $\sqrt{12} = 2\sqrt3$, then divide by 2
$R = 1 + \sqrt3$
:::step $\sqrt3 \approx 1.732$
$R \approx \ans{2.73\ \Omega}$
:::answer
$1 + \sqrt3 \approx 2.73$ Ω. Bounds check: between $R_s = 2$ and $R_s + R_p = 3$ ✓.
:::more **A hotel with endless rooms:** take one away, still endless.

**Wrong turns**
- $1 - \sqrt3$: negative: thrown away: a resistance of passive parts cannot be negative.
- $R = R_s + R_p = 3$: one section only.
- $R = R_s \parallel (R_p + R)$: a ladder that begins with a shunt.

**Test:** 2 + (1 ∥ 2.732) = 2 + 0.732 = 2.732 ✓. Always test: ten seconds.

**By walking:** one section: 3; two: 2 + (1 ∥ 3) = 2.75; three: 2 + (1 ∥ 2.75) = 2.733: with a calculator: press the same keys three times and you have the answer without any quadratic.

**How much of the voltage reaches the next section?** $\dfrac{0.732}{2.732} = 0.268$ per section.

**The formula to keep:** $R = \dfrac{R_s + \sqrt{R_s^2 + 4R_sR_p}}{2}$. If a return wire also has a resistor in each section, add it to $R_s$.
:::remember **R = R_s + (R_p ∥ R).**
```

```example The same ladder, but starting with a shunt (GATE 2016 type)
Ladder A is the infinite ladder of the last example (2 Ω series first, then 1 Ω shunt, repeating). Ladder B is the same, but with a 1 Ω **shunt** placed at the input first, in front of ladder A.
:::given
$\given{R_A = 1 + \sqrt3}$ Ω; ladder B = 1 Ω shunt, then ladder A.
:::find
$\find{R_B}$ in terms of $R_A$.
:::idea Behind the first shunt stands the whole old ladder, with its known R. Just put 1 Ω beside it.
:::step Everything after the first 1 Ω shunt is exactly ladder A, connected across the same two rails
$R_B = 1 \parallel R_A$
:::step Product over sum
$R_B = \dfrac{1\times R_A}{1 + R_A} = \dfrac{R_A}{1 + R_A}$
:::step Value: $2.73/3.73$
$R_B \approx \ans{0.73\ \Omega}$
:::answer
$R_B = \dfrac{R_A}{1 + R_A} \approx 0.73$ Ω, so $R_B < R_A$. A shunt at the input can only lower the resistance (parallel is smaller than the smallest).
:::more **A new door in front of a known house:** the house itself is not calculated again.

**Wrong turns**
- $R_B = R_A$: "both endless, so equal": the first element decides.
- $R_B = R_A + 1$.
- Calculating a new quadratic: possible: $R_B = 1 \parallel (2 + R_B)$: $R_B^2 + 2R_B - 2 = 0$: $-1 + \sqrt3 = 0.732$ ✓: the same, a good check.

**A nice relation:** $R_A = 2 + R_B$ ✓ (2.732 = 2 + 0.732): because ladder A is 2 Ω followed by ladder B. This gives the answer without a fraction: $R_B = R_A - 2$.

**How the options are written:** "R_B in terms of R_A": $\dfrac{R_A}{1 + R_A}$ is one of them; if none fits, try the other form.

**Half elements:** if the first series resistor is $R_s/2$ (T-section): $R = R_A - R_s/2 = \sqrt3$: this is the characteristic resistance of the ladder.
:::remember **Use what you already have.**
```

```example All sections equal: the golden ratio
Every series and every shunt resistor is $R$. Find the input resistance $R_{in}$.
:::given
$\given{R_s = R_p = R}$.
:::find
$\find{R_{in}}$ as a multiple of $R$.
:::idea With all equal, only the multiple x is unknown. Taking R out leaves a small quadratic.
:::step Write $R_{in} = xR$. The equation becomes $x^2R^2 - R\cdot xR - R\cdot R = 0$; divide by $R^2$
$x^2 - x - 1 = 0$
:::step Quadratic formula
$x = \dfrac{1 + \sqrt{1 + 4}}{2} = \dfrac{1 + \sqrt5}{2}$
:::step $\sqrt5 \approx 2.236$
$x \approx 1.618$
:::answer
$R_{in} = \dfrac{1 + \sqrt5}{2}R \approx 1.618R$, the golden ratio. For 1 Ω resistors, $R_{in} \approx 1.618$ Ω.
:::more **Why the golden ratio?** $R_{in} = R + (R \parallel R_{in})$: $x = 1 + \dfrac{x}{1 + x}$, and this is the same as $x^2 = x + 1$: the equation of the golden ratio.

**Wrong turns**
- $\dfrac{\sqrt5 - 1}{2} = 0.618$: this is the ladder that begins with a **shunt**.
- 2R or 1.5R: a few sections only.
- The minus root: −0.618.

**Convergence:** 2, 1.667, 1.625, 1.619: Fibonacci numbers divided: 2/1, 5/3, 13/8, 34/21.

**With capacitors all C** (series first): $C_{in} = 0.618\,C$: since capacitors behave like 1/R.

**With inductors:** 1.618 L.

**Memorise the pair:** series first 1.618, shunt first 0.618. They differ by exactly 1 ✓ (R in front). For GATE this saves two minutes; the question comes back every few years in new clothes.
:::remember **Golden ratio: 1.618 R.**
```

```example Testing options instead of solving
An infinite ladder has a 1 Ω series resistor followed by a 2 Ω shunt in every section. Options: (A) 1 Ω (B) 2 Ω (C) 3 Ω (D) 1.5 Ω.
:::given
$\given{R_s = 1\ \Omega}$, $\given{R_p = 2\ \Omega}$.
:::find
$\find{R_{in}}$.
:::idea In an exam: limit first, then try. R must be more than the first resistor and less than the first two together.
:::step Bounds: between $R_s$ and $R_s + R_p$
between 1 and 3: (A), (C) out
:::step Test (B) in $R = R_s + (R_p \parallel R)$: right side $= 1 + (2 \parallel 2)$
$1 + 1 = 2$ ✓
:::answer
$R_{in} = \ans{2\ \Omega}$, option (B). The quadratic agrees: $R^2 - R - 2 = 0$ factors as $(R - 2)(R + 1) = 0$.
:::more **Try before you calculate:** the equation $R = R_s + (R_p \parallel R)$ is a lock; the options are four keys.

**Try the others to see the difference:** 1.5: right side 1 + (2 ∥ 1.5) = 1.857: larger than 1.5: so the true R is higher. 3: 1 + 1.2 = 2.2: lower. So the answer is between: 2 ✓. Even without an exact key you know in which direction to look.

**Wrong turns**
- Option 1.5 taken as "the middle between 1 and 2".
- $R_s$ and $R_p$ exchanged: that gives 2.73.

**Friendly numbers:** $R_s = 1, R_p = 2$ → 2; $R_s = 1, R_p = 6$ → 3; $R_s = 2, R_p = 4$ → 4; $R_s = 3, R_p = 6$ → 6. Pattern: 1 : 2 gives $R_p$ itself. Examiners choose these so that the root is whole.

**For number-type questions** without options use the quadratic, or repeat the calculator way until the digits stop changing. Three times is enough only when $R_p$ is small: here it gives 3, 2.2, 2.05, still not 2.
:::remember **Between R_s and R_s + R_p.**
```

**For interest: the voltage falls by the same factor in every section.** In an infinite ladder, each node looks into the same resistance $R$ as the input. So each section is the same divider: the voltage at the next node is the voltage at this node times
$$\frac{R_p \parallel R}{R_s + R_p \parallel R} = \frac{R - R_s}{R}$$
(the bottom is $R$ itself, from the self-similarity equation). For $R_s = R_p = 1$ Ω this is $0.618/1.618 \approx 0.38$: each node has about 38% of the voltage of the node before it. The voltage dies away in a geometric series, rung by rung.

## Without a calculator
<!-- gate: skip -->

- For an infinite ladder, **do not solve the quadratic**: use the bounds, then test the options in $R = R_s + R_p \parallel R$. The right option satisfies it.
- Bounds: $R_s < R_{in} < R_s + R_p$ for a ladder starting with a series element.
- For finite ladders, the "assume 1 V at the end" trick needs only additions.
- A shunt placed at the input of a known ladder: just put it in parallel.

## How the exam asks it

```remember
- Finite ladder: fold from the far end (series, then parallel, then series ...).
- Output of a ladder: assume 1 V (or 1 A) at the far end, walk back, then scale by (actual input) ÷ (input you got). Works because the network is linear.
- Infinite ladder: one section + the same ladder: $R = R_s + R_p \parallel R$, so $R^2 - R_sR - R_sR_p = 0$, positive root.
- Equal sections ($R_s = R_p = R$): $R_{in} = \tfrac{1 + \sqrt5}{2}R \approx 1.618R$.
- A ladder that starts with a shunt $R_p$ in front of a known ladder $R_A$: $R_{in} = R_p \parallel R_A$.
```

```watchout
- Fold a finite ladder from the **far** end, not from the input.
- In the infinite ladder equation, the part after the first section goes in **parallel with the shunt**, not in series with it.
- Reject the negative root of the quadratic.
- Check whether the ladder starts with a series element or a shunt: the two give different answers.
```

**Typical GATE-style question:** An infinite ladder has 1 Ω in each series arm and 1 Ω in each shunt arm. The input resistance is (A) 1 Ω (B) 2 Ω (C) $(1+\sqrt5)/2$ Ω (D) $\sqrt5$ Ω. Answer: (C), from $R = 1 + R/(1+R)$.
