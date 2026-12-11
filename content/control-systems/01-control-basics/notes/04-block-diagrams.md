## Pictures of systems

A **block diagram** shows a system as boxes joined by arrows. Each box holds a transfer function; the signal coming out of a box is the signal going in multiplied by that transfer function. Large systems are drawn this way, and then **reduced** step by step to a single box, $C(s)/R(s)$.

```definition
Four parts make up every block diagram:
- **Block:** a box with $G(s)$ inside: output $= G(s) \times$ input.
- **Arrow (signal line):** carries a signal in the direction of the arrow.
- **Summing point** (a circle): adds or subtracts its inputs, each with the sign written next to it. Output $= \pm$ input 1 $\pm$ input 2.
- **Take-off point** (a dot on a line): the same signal is sent along two or more lines. Taking a signal off does not change it.
```

## The three basic rules

```formula
**1. Blocks in series (cascade):** $G_1$ then $G_2$ → one block $G_1G_2$.

**2. Blocks in parallel** (same input, outputs added): → $G_1 \pm G_2$.

**3. Feedback loop:** forward block $G$, feedback block $H$, input $R$, output $C$:
$$\fx{\frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}} \quad \text{(negative feedback)} \qquad \frac{C}{R} = \frac{G}{1 - GH} \quad \text{(positive feedback)}$$
$G(s)H(s)$ is the **loop gain** (open-loop transfer function). With $H = 1$ (**unity feedback**): $\dfrac{C}{R} = \dfrac{G}{1 + G}$.
```

![A single feedback loop: R(s) enters a summing point (+), the error E(s) passes through G(s) to give C(s), and C(s) is fed back through H(s) to the summing point (−)](fig:ct1-feedback-loop)

**Where the loop formula comes from** (derive it once, then use it):

```example Worked example 1: deriving the feedback formula
Show that a negative feedback loop gives $C/R = G/(1 + GH)$, and find the error $E/R$.
:::given forward block $G$, feedback block $H$, summing point $E = R - HC$
:::find $C/R$ and $E/R$
:::step Output of the forward block.
$C = G\,E$
:::step Error from the summing point.
$E = R - H\,C$
:::step Put $E$ into the first line.
$C = G(R - HC) = GR - GHC$
:::step Collect the $C$ terms.
$C + GHC = GR$
$C(1 + GH) = GR$
$\dfrac{C}{R} = \dfrac{G}{1 + GH}$
:::step Error: $E = C/G$.
$\dfrac{E}{R} = \dfrac{1}{G} \times \dfrac{G}{1 + GH} = \dfrac{1}{1 + GH}$
:::answer $\ans{\dfrac{C}{R} = \dfrac{G}{1 + GH},\quad \dfrac{E}{R} = \dfrac{1}{1 + GH}}$
**Memory aid:** "forward over one plus loop".
```

## Moving summing points and take-off points

When loops overlap, we first move a summing point or a take-off point so that the loops separate. The rule is always: **the signals at every output must stay the same.**

```remember
| Move | What to add |
|---|---|
| Summing point from **after** a block $G$ to **before** it | put $\dfrac{1}{G}$ in the other input line |
| Summing point from **before** $G$ to **after** it | put $G$ in the other input line |
| Take-off point from **after** $G$ to **before** it | put $G$ in the taken-off line |
| Take-off point from **before** $G$ to **after** it | put $\dfrac{1}{G}$ in the taken-off line |

Two summing points next to each other can be swapped or merged into one. Do not move a summing point past a take-off point (or the reverse) without care: the signals change.
```

**Usual order of work:** (1) combine blocks in series, (2) combine blocks in parallel, (3) close the inner (minor) loops with $G/(1 \pm GH)$, (4) move summing and take-off points to separate overlapping loops, then repeat.

```example Worked example 2: an inner loop inside an outer loop
In the diagram, $R$ goes through a summing point (+), block $G_1$, a second summing point (+), block $G_2$, block $G_3$ to $C$. $C$ is fed back through $H_2$ to the second summing point (−). The signal between $G_2$ and $G_3$ is fed back through $H_1$ to the first summing point (−). Find $C/R$.
:::given forward $G_1G_2G_3$; loop through $H_2$: $G_2G_3H_2$; loop through $H_1$: $G_1G_2H_1$
:::find $C/R$
:::step The loops overlap ($G_2$ is in both), so move the $H_1$ take-off point from before $G_3$ to after it: add $1/G_3$.
feedback path 1 becomes $\dfrac{H_1}{G_3}$ taken from $C$
:::step Close the inner loop ($G_2G_3$ with $H_2$).
$\dfrac{G_2G_3}{1 + G_2G_3H_2}$
:::step Outer loop: forward $G_1 \times$ that, feedback $H_1/G_3$.
loop gain $= G_1 \times \dfrac{G_2G_3}{1 + G_2G_3H_2} \times \dfrac{H_1}{G_3} = \dfrac{G_1G_2H_1}{1 + G_2G_3H_2}$
:::step Feedback formula.
$\dfrac{C}{R} = \dfrac{G_1G_2G_3/(1 + G_2G_3H_2)}{1 + G_1G_2H_1/(1 + G_2G_3H_2)}$
multiply top and bottom by $(1 + G_2G_3H_2)$:
$\dfrac{C}{R} = \dfrac{G_1G_2G_3}{1 + G_2G_3H_2 + G_1G_2H_1}$
:::answer $\ans{\dfrac{C}{R} = \dfrac{G_1G_2G_3}{1 + G_1G_2H_1 + G_2G_3H_2}}$
**Pattern to recognise:** forward product over (1 + sum of the loop gains) when every loop touches every other loop and the forward path. Mason's formula (next topic) gives this in one line.
```

![The diagram of Worked example 2: R(s) → summing point → G1 → summing point → G2 → G3 → C(s); H2 from C(s) back to the second summing point; H1 from between G2 and G3 back to the first summing point](fig:ct1-two-loops)

## Several inputs

With two inputs (a reference $R$ and a disturbance $D$), use **superposition**: find $C$ due to $R$ with $D = 0$, then $C$ due to $D$ with $R = 0$, and add. For a loop with $G_1$ before the point where $D$ enters and $G_2$ after it (unity feedback):
$$C = \frac{G_1G_2}{1 + G_1G_2}R + \frac{G_2}{1 + G_1G_2}D$$
A large $G_1$ makes the disturbance term small: feedback rejects disturbances (Topic 6).

## How the exam asks it

- Series: multiply. Parallel: add. Loop: $\dfrac{G}{1 \pm GH}$ (+ for negative feedback). Error: $\dfrac{E}{R} = \dfrac{1}{1 + GH}$.
- Moving a summing point past $G$ backwards adds $1/G$; moving a take-off point past $G$ backwards adds $G$ (and the reverse for forwards).
- Order: series, parallel, inner loops, then move points.
- Several inputs: superposition.

**Typical GATE-style question:** With $G = 10/(s+1)$ in the forward path and $H = 0.5$ in negative feedback, the closed-loop DC gain is (A) 10 (B) 1.67 (C) 2 (D) 0.5. Answer: (B), $10/(1+5)$.
