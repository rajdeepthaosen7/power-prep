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
:::remember **Between R_s and R_s + R_p.**
```

**For interest: the voltage falls by the same factor in every section.** In an infinite ladder, each node looks into the same resistance $R$ as the input. So each section is the same divider: the voltage at the next node is the voltage at this node times
$$\frac{R_p \parallel R}{R_s + R_p \parallel R} = \frac{R - R_s}{R}$$
(the bottom is $R$ itself, from the self-similarity equation). For $R_s = R_p = 1$ Ω this is $0.618/1.618 \approx 0.38$: each node has about 38% of the voltage of the node before it. The voltage dies away in a geometric series, rung by rung.

## Without a calculator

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
