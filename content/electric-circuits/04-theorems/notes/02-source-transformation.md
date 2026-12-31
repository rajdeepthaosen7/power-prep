## Ideal sources: what they promise

Every source makes a promise. A **voltage source** promises a voltage. A **current source** promises a current. An **ideal** source keeps its promise no matter what we connect to it.

- An **ideal voltage source** is like a huge water tank whose level never falls. Open one tap or a hundred taps, the pressure at the outlet stays the same. So its voltage $V_s$ (volts) stays fixed whatever current it gives.
- An **ideal current source** is like a pump that pushes a fixed flow of water, say 5 litres per second, whatever the pipe after it. If the pipe is narrow, the pump simply builds up more pressure. So its current $I_s$ (amperes) stays fixed whatever voltage appears across it.

How much resistance is "inside" each? The internal resistance of a source is (change in its voltage) ÷ (change in its current) as the load changes.

- Ideal voltage source: the voltage never changes, so the change is 0, and $R_{int} = 0 \div (\text{any change in current}) = 0$.
- Ideal current source: the current never changes while the voltage can change by any amount, so $R_{int} = (\text{change in voltage}) \div 0 = \infty$.

```definition
- An **ideal voltage source** keeps its voltage fixed whatever current it gives. Internal resistance = **0**.
- An **ideal current source** keeps its current fixed whatever voltage appears across it. Internal resistance = **∞**.
- A **practical voltage source** = ideal $V_s$ in **series** with a resistance $R_s$.
- A **practical current source** = ideal $I_s$ in **parallel** with a resistance $R_p$.
```

## Practical sources and their straight lines

A real battery is not ideal. When it gives more current, its terminal voltage drops a little, because the current also flows through the battery's own internal resistance $R_s$. By KVL, the terminal voltage $V$ is

$$V = V_s - R_sI$$

where $I$ is the current it gives out. Plot $V$ against $I$: a straight line, falling with slope $R_s$.

- At $I = 0$ (terminals open), $V = V_s$. This is the **open-circuit voltage**.
- At $V = 0$ (terminals shorted), $I = V_s/R_s$. This is the **short-circuit current**.

Now a practical current source: an ideal $I_s$ with $R_p$ in parallel. Part of $I_s$ leaks back through $R_p$. If the terminal voltage is $V$, the leak is $V/R_p$ (Ohm's law), so the current reaching the outside is

$$I = I_s - \frac{V}{R_p} \quad\Rightarrow\quad V = I_sR_p - R_pI$$

This is **also** a falling straight line, with slope $R_p$.

![V-I lines at the terminals: an ideal voltage source is a flat line, an ideal current source a vertical line, and a practical source a sloping line that cuts the axes at Voc and Isc](fig:ec4-source-vi)

## Source transformation: why the two forms are the same

The outside world (the load) only "sees" the terminals. It feels one voltage and one current. If two boxes have the **same straight line** of $V$ against $I$, then for every load they give the same $V$ and the same $I$. The load cannot tell them apart.

A straight line is fixed by its two end points. So compare the two ends:

| | Practical voltage source | Practical current source |
|---|---|---|
| Open circuit ($I = 0$) | $V = V_s$ | $V = I_sR_p$ |
| Short circuit ($V = 0$) | $I = V_s/R_s$ | $I = I_s$ |

Make the open-circuit voltages equal: $I_sR_p = V_s$. Make the short-circuit currents equal: $I_s = V_s/R_s$. Put the second into the first: $\dfrac{V_s}{R_s}R_p = V_s$, so $R_p = R_s$. That is the whole rule.

```formula
$$I_s = \frac{V_s}{R}, \qquad V_s = I_sR, \qquad R_p = R_s = R$$
$V_s$ in **series** with $R$ ⇔ $I_s = V_s/R$ in **parallel** with the **same** $R$.
```

![Source transformation: Vs in series with R is the same, at the terminals, as Vs/R in parallel with R; the current arrow points towards the terminal that was +](fig:ec4-transform)

**Which way does the arrow point?** Short the terminals of the voltage-source form. Current comes out of the **+** terminal, goes through the short and returns to −. The current source must push current the same way through the short. So its arrow points **towards the terminal that was +**.

```remember
- Transformation works only for a **practical** source (with its $R$). An ideal voltage source ($R = 0$) would need $I_s = V_s/0$, which is infinite: it has no current-source form. An ideal current source ($R = \infty$) would need $V_s = I_s\times\infty$: it has no voltage-source form.
- The current arrow of the new source points towards the **+** terminal of the old voltage source.
- The two forms are equal **only at the terminals**. Inside, they are different (see the watchout).
```

```watchout
The equivalence is **external only**. With the terminals open, the voltage-source form has no current, so it wastes no power inside. The current-source form still drives $I_s$ round through its own $R$, wasting $I_s^2R$ inside. Never use a transformed source to find power lost **inside** the source.
```

## Using it: transform, combine, transform back

Transformation is useful because it lets us use the easy rules: voltage sources **in series** add, current sources **in parallel** add, and resistors combine as usual. We keep switching form until everything collapses.

![Step by step: two practical voltage sources in parallel become two current sources, which add to 7 A across 1.2 ohm, which becomes 8.4 V in series with 1.2 ohm](fig:ec4-transform-steps)

```example Transform and combine
:::given
Two branches in parallel across terminals a–b: 10 V with 2 Ω in series, and 6 V with 3 Ω in series (both + towards a).
:::find
One equivalent source.
:::idea Two batteries side by side cannot be added directly. As current sources they can; then go back.
:::step First branch → current source
$10/2 = 5$ A in parallel with 2 Ω
:::step Second branch → current source
$6/3 = 2$ A in parallel with 3 Ω
:::step Current sources in parallel, same direction: add
$5 + 2 = 7$ A
:::step Resistors in parallel
$\dfrac{2\times3}{2+3} = \dfrac{6}{5} = 1.2\ \Omega$
:::step Back to a voltage source
$7\times1.2 = 8.4$ V in series with 1.2 Ω
:::answer
8.4 V in series with 1.2 Ω. Sense check: the answer lies between 6 V and 10 V, closer to 10 V because the 10 V branch has the smaller resistance ✓.
:::more **Two taps, one bucket:** as currents they add without thinking.

**Wrong turns**
- 16 V with 5 Ω: series.
- 8 V: the simple mean.
- Weights turned round: $\dfrac{10\times2 + 6\times3}{5} = 7.6$: the **smaller** resistance has the greater weight.

**Weighted mean:** $\dfrac{10\times3 + 6\times2}{5} = 8.4$ ✓.

**Inside current at no load:** (10 − 6)/5 = 0.8 A flows round between the two batteries: they are never quite at rest: 3.2 W wasted: do not leave unequal batteries joined.

**Which load gets the most power?** 1.2 Ω: $\dfrac{8.4^2}{4.8} = 14.7$ W.

**Change one thing:** 6 V turned round: 5 − 2 = 3 A: 3.6 V with 1.2 Ω.

**In series instead:** two current sources with parallel resistors one after another: first turn each into a voltage form, then add. Rule: parallel → current, series → voltage.
:::remember **Parallel: as I sources. Series: as V sources.**
```

```example A load current by repeated transformation
:::given
An 18 V source with 3 Ω in series feeds node A. A 6 Ω resistor goes from A to ground. A 2 A current source pushes current into A from ground. From A, a 2 Ω resistor leads to node B, and a 4 Ω load goes from B to ground.
:::find
The load current.
:::idea Roll the circuit up towards the load: current form when things lie side by side, voltage form when they lie in a row.
:::step 18 V with 3 Ω → current source
$18/3 = 6$ A in parallel with 3 Ω
:::step Now at node A: 6 A and 2 A in parallel, both into A
$6 + 2 = 8$ A
:::step 3 Ω and 6 Ω in parallel
$\dfrac{3\times6}{3+6} = 2\ \Omega$
:::step 8 A with 2 Ω → voltage source
$8\times2 = 16$ V in series with 2 Ω
:::step Series path to the load: 2 Ω + 2 Ω + 4 Ω
$8\ \Omega$
:::step Load current
$16/8 = 2$ A
:::answer
2 A. Check by nodal analysis at A, with the load path $2 + 4 = 6\ \Omega$: $\dfrac{V_A - 18}{3} + \dfrac{V_A}{6} + \dfrac{V_A}{6} = 2$; multiply by 6: $2V_A - 36 + V_A + V_A = 12$, so $V_A = 12$ V and the load current $= 12/6 = 2$ A ✓.
:::more **Rolling up a carpet towards the load.**

**Wrong turns**
- Rolling up the load too: then its current is lost.
- 2 A added to 18 V.
- After the step "16 V with 2 Ω" the old 3 and 6 Ω still kept.

**Same thing by Thevenin:** open at A: $V = \dfrac{6 + 2}{\frac13 + \frac16} = 16$ V, R = 2 Ω ✓: transformation is Thevenin in small steps.

**Voltage at the load:** 8 V; at A: 12 V. Source current: (18 − 12)/3 = 2 A; 6 Ω: 2 A; from the current source 2 A: 2 + 2 = 2 + 2 ✓.

**What load gets the most power?** Seen from B: 4 Ω: so it is already the best one: 16 W.

**How many steps are sensible?** Up to three or four. For a circuit with branches beyond the load on both sides, roll up from both sides. If a **dependent** source is in the way, change to nodal analysis: the controlling branch must not be rolled up.
:::remember **Change the form at each step towards the load.**
```

### Millman's theorem: many sources in parallel

The first example works for any number of branches. Take $n$ branches in parallel, branch $k$ having a source $V_k$ in series with $R_k$. Transform each: a current $V_k/R_k$ in parallel with $R_k$. The currents add to $\sum V_k/R_k$. The conductances ($G = 1/R$, unit siemens) of parallel resistors add to $\sum 1/R_k$. Transform back: voltage = current ÷ conductance.

```formula
**Millman's theorem:**
$$V_{ab} = \frac{\sum V_k/R_k}{\sum 1/R_k}, \qquad R_{eq} = \frac{1}{\sum 1/R_k}$$
(a source with its − towards a counts as negative; a branch with no source has $V_k = 0$ but still adds $1/R_k$ below.)
```

Check with the example above: $\dfrac{10/2 + 6/3}{1/2 + 1/3} = \dfrac{7}{0.8333} = 8.4$ V ✓.

## Combining ideal sources

Ideal sources can still be combined in the simple cases:

- **Voltage sources in series** add, with signs (like batteries in a torch).
- **Current sources in parallel** add, with signs (like two pumps feeding one pipe).
- **Two different ideal voltage sources in parallel** are not allowed: KVL round the little loop would say $10 = 6$. In real life a huge current flows and something burns.
- **Two different ideal current sources in series** are not allowed: KCL at the joint would say $5 = 2$.

## Redundant elements next to ideal sources

Two rules save a lot of work. Both come straight from the promise of the ideal source.

![Left: a resistor across an ideal voltage source does not change the voltage the load sees, so remove it. Right: a resistor in series with an ideal current source does not change the current, so short it](fig:ec4-redundant)

**1. Parallel with an ideal voltage source.** Anything in parallel with an ideal voltage source has the source's voltage across it, fixed. The rest of the circuit still sees that same voltage at the terminals. So the extra element changes **nothing outside**. It only changes how much current the source itself must give.

**2. Series with an ideal current source.** Anything in series with an ideal current source carries the source's current, fixed. The rest of the circuit still receives that same current. So the extra element changes **nothing outside**. It only changes the voltage across the source.

```remember
1. Anything **in parallel with an ideal voltage source** (a resistor, a current source, anything) can be **removed** for the outside circuit. It only changes the current the source supplies.
2. Anything **in series with an ideal current source** (a resistor, a voltage source, anything) can be **replaced by a short** for the outside circuit. It only changes the voltage across the source.
```

```example The redundant resistor
:::given
A 10 Ω resistor is in parallel with an ideal 20 V source, and the pair feeds a 5 Ω load.
:::find
The load current with and without the 10 Ω, and the source current in both cases.
:::idea A resistor straight across an ideal voltage source changes nothing for the others. Cross it out.
:::step The load has the source's 20 V across it in both cases
$20/5 = 4$ A
:::step With the 10 Ω: its own current
$20/10 = 2$ A
:::step Source current with the 10 Ω
$4 + 2 = 6$ A
:::step Source current without it
$4$ A
:::answer
Load current 4 A in both cases: the 10 Ω makes no difference outside. Only the source works harder (6 A instead of 4 A) and gives 40 W more.
:::more **A neighbour at the big river:** he takes his water, you do not notice.

**Wrong turns**
- Current divider with the source current as if it were fixed.
- 10 ∥ 5 used for the load.

**The twin:** resistor in series with an ideal current source: the current is fixed by the source: the resistor only changes the source's voltage.

**When is it NOT redundant?** If the question asks for the source's current, the source's power or this resistor's own power: here 6 A, 120 W, 40 W. So cross it out only for the rest of the circuit.

**In Thevenin:** source shorted → the resistor is shorted as well: vanishes from $R_{Th}$.

**What if the source is dependent but ideal?** The same holds.

**In real life:** the socket at home is nearly ideal: 0.2 Ω inside. A 2 kW heater (8.7 A) lowers it by 1.7 V: hardly seen.
:::remember **Beside a V source or in series with an I source: redundant.**
```

```example Thevenin voltage with a redundant resistor
:::given
A 4 V source has a 3 Ω resistor across it. From its + terminal a 2 Ω resistor goes to node N. A 5 A current source pushes current up into N, returning to the source's − terminal (the bottom wire). A 3 Ω resistor goes from N to output terminal a; the output is open. Find $V_{TH}$, the voltage of a above the bottom wire. (This is the circuit of GATE 2020.)
:::find
$V_{TH}$.
:::idea First cross out what does not matter: the resistor across the source, and the one that carries no current. What is left is one drop.
:::step Output open → no current in the output 3 Ω, so no drop across it
$V_a = V_N$
:::step The 3 Ω across the 4 V source is redundant (rule 1)
ignore it
:::step The 5 A has only one way back: through the 2 Ω to the source's + terminal. Drop across 2 Ω
$5\times2 = 10$ V
:::step Current flows from N towards the source, so N is higher by 10 V
$V_N = 4 + 10 = 14$ V
:::answer
$V_{TH} = 14$ V. Sense check: the current source pushes current "uphill" into N, so N must sit above the 4 V terminal ✓.
:::more **Two decorations and one real step:** examiners hang resistors where they do nothing.

**Wrong turns**
- 5 A through the output 3 Ω as well: it has its own way only through the 2 Ω, and then through the ideal source.
- 4 − 10 = −6 V: direction.
- Voltage divider of 4 V between 2 and 3 Ω.

**$R_{Th}$:** source shorted, current source open: from a: 3 Ω + 2 Ω = 5 Ω (the other 3 Ω is shorted). Norton: 14/5 = 2.8 A.

**With superposition:** 4 V alone: 4 V at N (no current); 5 A alone: 10 V ✓.

**Power of the 4 V source:** 5 A enter at its +; its own 3 Ω takes 1.33 A: so the source takes 3.67 A: 14.7 W: it is charged.

**Reading habit for GATE:** before writing any equation, mark: (1) resistor across V source, (2) resistor in series with I source, (3) open or shorted parts. Often half of the picture is gone.
:::remember **Open output: no current, no drop.**
```

## Voltage sources fix node voltages directly

If ideal voltage sources connect node to node, their values give the node voltages at once, without any equations: just walk from the reference node, adding each source's voltage (up when going − to +, down when going + to −).

```example Node voltages from sources
:::given
With node W as reference: a 100 V source from W to X (X higher); a 20 V source from X to Y (Y higher); a 20 V source from W to Z (Z higher); some resistors across these sources. (GATE 2026.)
:::find
Thevenin voltage and resistance between Y and Z.
:::idea Only sources lie between the points, so just climb from height to height. With the sources shorted all points are one.
:::step Walk W → X
$V_X = 100$ V
:::step Walk X → Y
$V_Y = 100 + 20 = 120$ V
:::step Walk W → Z
$V_Z = 20$ V
:::step $V_{TH} = V_Y - V_Z$
$120 - 20 = 100$ V
:::step Switch off the voltage sources (short them): Y joins X joins W, and Z joins W
Y and Z are shorted together → $R_{TH} = 0$
:::answer
$V_{TH} = 100$ V, $R_{TH} = 0$. The resistors all sit across ideal sources, so they play no part (rule 1).
:::more **Heights on a map:** W is the sea, X 100 m, Y 120 m, Z 20 m.

**Wrong turns**
- Adding: 140 V: signs of the way: from Z to W one goes **down** 20.
- Searching for $R_{Th}$ with the drawn resistors: all are shorted by the ideal sources.
- "R = 0, so infinite current": only if one really shorts Y and Z: then ideal sources fight: not a sensible circuit.

**What does $R_{Th} = 0$ mean?** Any load gets the full 100 V: 10 Ω: 10 A, 1 Ω: 100 A.

**Which source delivers what with a 10 Ω load?** The 10 A flow Z → W → X → Y: 100 V: 1000 W; 20 V (X-Y): 200 W; 20 V (W-Z): current goes from + to −: takes 200 W: total 1000 = $100^2/10$ ✓.

**No Norton form exists,** since the short-circuit current is infinite: an exam sentence: "a network with $R_{Th} = 0$ has no Norton equivalent".
:::remember **Only ideal V sources between: R_Th = 0.**
```

```remember
A dependent source can be transformed in the same way ($k\,i_x$ in series with $R$ ⇔ $k\,i_x/R$ in parallel with $R$), as long as the controlling current or voltage ($i_x$) is not inside the part being transformed, where it would disappear.
```

## How the exam asks it

```remember
- $V_s$ series $R$ ⇔ $V_s/R$ parallel $R$ (same $R$; arrow towards the old +). Reason: same open-circuit voltage and same short-circuit current, so the same straight $V$–$I$ line.
- Ideal $V$ source: $R_{int} = 0$; ideal $I$ source: $R_{int} = \infty$. Ideal sources cannot be transformed.
- Millman: $V = \dfrac{\sum V_k/R_k}{\sum 1/R_k}$.
- Voltage sources in series add; current sources in parallel add. Unequal ideal voltage sources in parallel, or unequal ideal current sources in series, are not allowed.
- Parallel with ideal $V$ source → redundant (remove); series with ideal $I$ source → redundant (short).
- Switching off ideal voltage sources can short nodes together and make $R_{TH} = 0$.
```

```watchout
- Do not include a resistor that sits across an ideal voltage source when finding outside voltages or $R_{TH}$.
- Keep the source direction right when transforming.
- Transformed sources are equal outside only; internal power is different.
```

**Typical GATE-style question:** A 10 Ω resistor is in parallel with an ideal 20 V source, and the pair feeds a load. Removing the 10 Ω resistor changes the load current by (A) 2 A (B) 0 (C) 1 A (D) half. Answer: (B), the ideal source fixes the voltage.
