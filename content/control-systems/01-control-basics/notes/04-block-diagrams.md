## Pictures of systems

A real control system has many parts: an amplifier, a motor, a gear box, a sensor. Each part has its own transfer function (topic 3). We want **one** transfer function for the whole system, $C(s)/R(s)$, from the reference $R$ to the output $C$.

A **block diagram** is the map that shows how the parts are connected. Each part is a box; arrows show which signal goes where. Then we **reduce** the map, step by step, until only one box is left. It is like simplifying a resistor network: series and parallel parts are combined until one equivalent resistance remains.

## The four parts of every block diagram

![The four parts: a block (output = G times input), an arrow carrying a signal one way, a summing point (output A − B for signs + and −), and a take-off point that copies a signal](fig:ct1-bd-parts)

```definition
- **Block:** a box with a transfer function $G(s)$ inside. Output $= G(s)\times$ input. (This works because $C(s) = G(s)R(s)$ in the s-domain, topic 3.)
- **Arrow (signal line):** carries a signal in the direction of the arrow only. A signal never flows backwards along an arrow.
- **Summing point** (a circle): adds or subtracts its inputs, each with the sign written next to it. Output $= \pm$ input 1 $\pm$ input 2.
- **Take-off point** (a dot on a line): the same signal is sent along two or more lines. Taking a signal off does **not** change it or weaken it (it is information, not water).
```

The last point matters. A take-off point is not like a pipe junction, where the flow splits in two. It is like a photocopy: both lines carry the **full** signal. This is because a signal here is a measurement or a voltage read by a high-impedance input, which takes almost no power.

## The three basic rules

### Rule 1: blocks in series multiply

Signal $X$ enters $G_1$; out comes $G_1X$. That enters $G_2$; out comes $G_2(G_1X)$.

$$\text{output} = G_2G_1X \quad\Rightarrow\quad \text{one block } G_1G_2$$

(Order does not matter for single-input blocks, since $G_1G_2 = G_2G_1$.)

### Rule 2: blocks in parallel add

The same $X$ enters $G_1$ and $G_2$ (a take-off point copies it). Their outputs $G_1X$ and $G_2X$ meet at a summing point with signs $+$ and $\pm$:

$$\text{output} = G_1X \pm G_2X = (G_1 \pm G_2)X \quad\Rightarrow\quad \text{one block } G_1 \pm G_2$$

### Rule 3: a feedback loop gives $\dfrac{G}{1 + GH}$

![The three basic rules: series blocks become G1G2, parallel blocks become G1 ± G2, a feedback loop becomes G/(1 + GH)](fig:ct1-series-parallel-loop)

The loop is the heart of the subject, so we derive it carefully. Name the signals in the standard loop:

![A single feedback loop: R(s) enters a summing point (+), the error E(s) passes through G(s) to give C(s), and C(s) is fed back through H(s) to the summing point (−)](fig:ct1-feedback-loop)

- $R$: reference input; $C$: output.
- $E$: the signal leaving the summing point, called the **error** (or actuating signal).
- $G$: the **forward-path** transfer function (controller and plant together).
- $H$: the **feedback-path** transfer function (the sensor). The fed-back signal is $B = HC$.

```example Worked example 1: deriving the feedback formula
Show that a negative feedback loop gives $C/R = G/(1 + GH)$, and find the error $E/R$.
:::given
Forward block $G$, feedback block $H$, summing point $E = R - HC$.
:::find
$C/R$ and $E/R$.
:::idea Go once round the loop and write what each point is. Then collect C.
:::step Output of the forward block
$C = G\,E$
:::step Error from the summing point
$E = R - H\,C$
:::step Put $E$ into the first line
$C = G(R - HC)$
$C = GR - GHC$
:::step Collect the $C$ terms on the left
$C + GHC = GR$
$C(1 + GH) = GR$
$\dfrac{C}{R} = \dfrac{G}{1 + GH}$
:::step Error: from $C = GE$, $E = C/G$
$\dfrac{E}{R} = \dfrac{1}{G}\times\dfrac{G}{1 + GH} = \dfrac{1}{1 + GH}$
:::answer
$\ans{\dfrac{C}{R} = \dfrac{G}{1 + GH},\quad \dfrac{E}{R} = \dfrac{1}{1 + GH}}$
**Memory aid:** "forward over one plus loop". With positive feedback the summing point adds, $E = R + HC$, and the same steps give $\frac{G}{1 - GH}$.
:::more **In plain words:** what goes in is weakened by its own echo. The stronger the echo (GH), the more the output is ruled by the feedback: for large GH: $\dfrac{G}{GH} = \dfrac1H$: G has disappeared!

**Wrong turns**
- $\dfrac{G}{1 - GH}$ for negative feedback: the sign is turned **once**: minus at the circle, plus below.
- $\dfrac{GH}{1 + GH}$: this is C·H/R.

**Try numbers:** G = 10, H = 1: 0.909; error 0.091: together 1 ✓ (for H = 1: C + E = R).

**Positive feedback** with GH = 1: endless: that is an oscillator: output without input. With GH < 1 it only raises the gain.

**This formula carries the whole subject:** put $1 + GH = 0$ and you have stability; put s = 0 and you have the error; put $s = j\omega$ and you have Nyquist.
:::remember **G/(1 + GH), error 1/(1 + GH).**
```

```formula
**1. Series (cascade):** $G_1$ then $G_2$ → one block $G_1G_2$.

**2. Parallel** (same input, outputs added): → $G_1 \pm G_2$.

**3. Feedback loop:** forward block $G$, feedback block $H$:
$$\fx{\frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}} \quad \text{(negative feedback)} \qquad \frac{C}{R} = \frac{G}{1 - GH} \quad \text{(positive feedback)}$$
$G(s)H(s)$ is the **loop gain** (also called the open-loop transfer function). With $H = 1$ (**unity feedback**): $\dfrac{C}{R} = \dfrac{G}{1 + G}$. Error: $\dfrac{E}{R} = \dfrac{1}{1 + GH}$.
```

**Why is $GH$ called the "open-loop" transfer function?** Cut the loop just before the summing point and send a signal round once: it goes through $G$ and then $H$, and comes back multiplied by $GH$. It is the gain "once round the opened loop". The denominator $1 + GH$ is where all the action of feedback lives.

```example Worked example 2: a loop with numbers
A forward path $G(s) = \dfrac{10}{s + 1}$ has negative feedback $H = 0.5$. Find the closed-loop transfer function and its DC gain.
:::given
$G = \dfrac{10}{s + 1}$, $H = 0.5$.
:::find
$C/R$ and its value at $s = 0$.
:::idea Put in, then clear the small fractions.
:::step Loop gain
$GH = \dfrac{10}{s + 1}\times0.5 = \dfrac{5}{s + 1}$
:::step $1 + GH$ over one denominator
$1 + \dfrac{5}{s + 1} = \dfrac{s + 1 + 5}{s + 1} = \dfrac{s + 6}{s + 1}$
:::step Divide $G$ by it: the $(s + 1)$ cancels
$\dfrac{10}{s + 1}\times\dfrac{s + 1}{s + 6} = \dfrac{10}{s + 6}$
:::step DC gain: $s = 0$
$\dfrac{10}{6} = 1.67$
:::answer
$\ans{\dfrac{C}{R} = \dfrac{10}{s + 6}}$, DC gain $\ans{1.67}$.
Shortcut for the DC gain: $\dfrac{G(0)}{1 + G(0)H} = \dfrac{10}{1 + 5} = 1.67$ ✓. Notice the pole moved from $-1$ to $-6$: the closed loop is 6 times faster (topic 6).
:::more **What has been paid, what has been gained?** Gain: from 10 to 1.67: 6 times less. Speed: from 1 s to 1/6 s: 6 times faster. The same factor $1 + GH = 6$.

**Wrong turns**
- $\dfrac{10}{s + 1 + 0.5}$: the 10 must be multiplied with H: 5.
- $H$ put on top: $\dfrac{5}{s + 6}$.

**Quick rule for first order:** $G = \dfrac{K}{s + a}$: closed: $\dfrac{K}{s + a + KH}$: the loop gain K·H is simply added to a. Learn this: it saves the fractions.

**With H = 1:** pole −11, DC gain 0.91. **With H = 0.1:** pole −2, DC gain 5.

**Sign error test:** if your pole goes to the right with negative feedback here, you have made a slip.
:::remember **DC short cut: G(0)/(1 + G(0)H).**
```

## Moving summing points and take-off points

Sometimes two loops **overlap**: one loop's take-off point sits inside another loop. Then no basic rule applies directly. We first **move** a summing point or a take-off point past a block so that the loops come apart.

There is only **one rule** behind every move, and you can check every case with it:

> **The signals at every output must stay the same.** If moving a point changes some signal, put a block in the side line that changes it back.

Let us do all four moves this way. In each picture, $X$ is the main input, $Z$ the main output, $Y$ a side input and $B$ a side output.

**Move 1: summing point from after $G$ to before $G$.**

![Before: X through G, then Y added, giving Z. After: Y passes through 1/G and is added before G](fig:ct1-move-sum-back)

Before: $Z = GX \pm Y$. If we simply moved the circle in front of $G$, the side input would now also pass through $G$, giving $GX \pm GY$: wrong. So we put $\frac1G$ in the side line: $Z = G\left(X \pm \frac{Y}{G}\right) = GX \pm Y$ ✓.

**Move 2: summing point from before $G$ to after $G$.**

![Before: Y added to X, then both through G. After: X through G and Y through its own copy of G, then added](fig:ct1-move-sum-fwd)

Before: $Z = G(X \pm Y) = GX \pm GY$. After moving, $Y$ no longer passes through $G$, so it must get its own $G$: $Z = GX \pm GY$ ✓.

**Move 3: take-off point from after $G$ to before $G$.**

![Before: the side output B is taken after G, so B = GX. After: B is taken before G and passed through its own G](fig:ct1-move-take-back)

Before: $B = GX$. Taken before $G$, the line would carry only $X$. Put $G$ in it: $B = GX$ ✓.

**Move 4: take-off point from before $G$ to after $G$.**

![Before: B is taken before G, so B = X. After: B is taken after G and passed through 1/G](fig:ct1-move-take-fwd)

Before: $B = X$. Taken after $G$, the line would carry $GX$. Put $\frac1G$ in it: $B = \frac{GX}{G} = X$ ✓.

```remember
| Move | What to add | Check |
|---|---|---|
| Summing point from **after** a block $G$ to **before** it | $\dfrac{1}{G}$ in the side input | $G(X \pm Y/G) = GX \pm Y$ |
| Summing point from **before** $G$ to **after** it | $G$ in the side input | $GX \pm GY = G(X \pm Y)$ |
| Take-off point from **after** $G$ to **before** it | $G$ in the taken-off line | $G\cdot X = GX$ |
| Take-off point from **before** $G$ to **after** it | $\dfrac{1}{G}$ in the taken-off line | $GX\cdot\frac1G = X$ |

Two summing points next to each other can be swapped or merged into one. Do not move a summing point past a take-off point (or the reverse) without care: the signals change.
```

**Two more facts, with reasons.**
- **Two summing points side by side can be swapped or merged.** $(X + Y) - W$ is the same as $(X - W) + Y$: the order of adding does not matter.
- **A summing point and a take-off point cannot simply swap.** If a take-off point sits just **after** a summing point, it copies $X + Y$. Move it to **before** the summing point and it copies only $X$. The signal changed, so the move needs a correction (an extra summing point), and usually it is better to avoid it.

## The usual order of work

```formula
**Block diagram reduction order:**
1. combine blocks in **series**;
2. combine blocks in **parallel**;
3. close the **inner (minor) loops** with $\dfrac{G}{1 \pm GH}$;
4. **move** summing and take-off points to separate overlapping loops;
then repeat until one block is left.
```

Why this order? Steps 1 to 3 never change any signal, so they are always safe and they make the diagram smaller. Step 4 adds blocks like $\frac{1}{G}$, so we leave it until it is needed.

```example Worked example 3: an inner loop inside an outer loop
In the diagram, $R$ goes through a summing point (+), block $G_1$, a second summing point (+), block $G_2$, block $G_3$ to $C$. $C$ is fed back through $H_2$ to the second summing point (−). The signal between $G_2$ and $G_3$ is fed back through $H_1$ to the first summing point (−). Find $C/R$.
:::given
Forward $G_1G_2G_3$; loop through $H_2$: $G_2G_3H_2$; loop through $H_1$: $G_1G_2H_1$.
:::find
$C/R$.
:::idea If two loops overlap, move one take-off point first.
:::step The loops overlap ($G_2$ is in both), so move the $H_1$ take-off point from before $G_3$ to after it (Move 4: add $1/G_3$).
feedback path 1 becomes $\dfrac{H_1}{G_3}$, taken from $C$
:::step Close the inner loop ($G_2G_3$ with $H_2$).
$\dfrac{G_2G_3}{1 + G_2G_3H_2}$
:::step Series with $G_1$.
$\dfrac{G_1G_2G_3}{1 + G_2G_3H_2}$
:::step Loop gain of the outer loop: forward × feedback $H_1/G_3$
$\dfrac{G_1G_2G_3}{1 + G_2G_3H_2}\times\dfrac{H_1}{G_3} = \dfrac{G_1G_2H_1}{1 + G_2G_3H_2}$
:::step Feedback formula: forward over (1 + loop gain)
$\dfrac{C}{R} = \dfrac{G_1G_2G_3/(1 + G_2G_3H_2)}{1 + G_1G_2H_1/(1 + G_2G_3H_2)}$
:::step Multiply top and bottom by $(1 + G_2G_3H_2)$
$\dfrac{C}{R} = \dfrac{G_1G_2G_3}{1 + G_2G_3H_2 + G_1G_2H_1}$
:::answer
$\ans{\dfrac{C}{R} = \dfrac{G_1G_2G_3}{1 + G_1G_2H_1 + G_2G_3H_2}}$
**Pattern to recognise:** forward product over (1 + sum of the loop gains) when every loop touches every other loop and the forward path. Mason's formula (next topic) gives this in one line.
:::more **Two ways, one result:** block by block (above) or Mason at once: one forward path, two loops, both touch each other and the path: $\dfrac{G_1G_2G_3}{1 + G_1G_2H_1 + G_2G_3H_2}$. In an exam take Mason.

**Wrong turns**
- Moving a take-off point **past** $G_3$ without adding $\dfrac{1}{G_3}$.
- Multiplying the two loop gains as well: only for loops that do **not** touch: here both contain $G_2$.

**How do you remember the moves?** After the move the signal at the end of the branch must be the same as before: if it has gone through $G_3$ too much, divide by $G_3$.

**Test with ones:** all blocks 1: $\dfrac{1}{1 + 1 + 1} = \frac13$. Directly from the picture: $E_1 = 1 - m$, $m = E_1 - C$, $C = m$: $2m = 1 - m$: ⅓ ✓. Such a test with ones shows any forgotten loop.
:::remember **Touching loops: 1 + sum of the loop gains.**
```

The diagram, and the same reduction drawn step by step:

![The diagram of Worked example 3: R(s) → summing point → G1 → summing point → G2 → G3 → C(s); H2 from C(s) back to the second summing point; H1 from between G2 and G3 back to the first summing point](fig:ct1-two-loops)

![Reduction in four steps: the H1 take-off point is moved after G3 and becomes H1/G3; the inner loop becomes G2G3/(1 + G2G3H2); the series blocks multiply; the last loop closes to G1G2G3/(1 + G2G3H2 + G1G2H1)](fig:ct1-reduce-steps)

**Check of the answer by a quick limit:** if $H_1 = 0$ (no outer feedback), we should get $G_1$ in series with the inner loop: $\frac{G_1G_2G_3}{1 + G_2G_3H_2}$. Put $H_1 = 0$ in the answer: the same ✓.

## When the diagram is tangled: write one equation per summing point

Moving points is not the only way. You can always name the output of every summing point and write one equation for each. Then solve the little set of equations, as in Worked example 1. This method never fails, and it is fast when there is a **feed-forward** path (a path that skips forward round a block).

![R goes through a summing point (minus C) and 1/s to a second summing point; R also goes through gain 2 straight to the second summing point; the output C is fed back to the first summing point](fig:ct1-feedforward-ex)

```example Worked example 4: a feed-forward path
Find $C/R$ for the diagram above.
:::given
First summing point: $E = R - C$. Second summing point: $C = \dfrac{E}{s} + 2R$.
:::find
$C/R$.
:::idea Write one equation for each summing point; that is always safe.
:::step Put $E$ into the second equation
$C = \dfrac{R - C}{s} + 2R$
:::step Multiply every term by $s$
$sC = R - C + 2sR$
:::step Bring the $C$ terms together
$sC + C = R + 2sR$
$C(s + 1) = R(1 + 2s)$
:::answer
$\ans{\dfrac{C}{R} = \dfrac{2s + 1}{s + 1}}$
Sense checks: DC gain $= \frac11 = 1$ (the integrator inside the loop forces $C = R$ in steady state). At very high frequency $\frac{2s}{s} = 2$: only the feed-forward gain 2 gets through, since $\frac1s$ has died out ✓.
:::more **Superposition view:** the way through the integrator and the direct way are added at the second circle. Closed loop of the first: $\dfrac{1}{s + 1}$; direct way through the loop: $\dfrac{2s}{s + 1}$; sum ✓.

**Wrong turns**
- $2 + \dfrac{1}{s + 1}$: the direct part also runs round the loop: it does not simply come out unchanged.
- Loop gain 1/s and 2 mixed.

**What does the direct path do?** It reacts at once: at the step the output jumps to 2 (too far), then falls to 1. So feed-forward gives speed; the feedback cares for exactness.

**Where used:** power stations: the load change is told to the boiler before the pressure has fallen; in drives: "feed-forward of the load torque".

**The zero** at −½ comes from the direct path: zeros are made by parallel ways, poles by loops.
:::remember **A direct path adds on top.**
```

```example Worked example 5: a loop inside a loop, with numbers
An inner loop has forward $\dfrac1s$ and negative feedback 3. It is in series with a gain of 5, and the whole is closed with unity negative feedback. Find $C/R$.
:::given
Inner: $G = \dfrac1s$, $H = 3$. Series gain 5. Outer $H = 1$.
:::find
$C/R$.
:::idea From the inside to the outside.
:::step Inner loop
$\dfrac{1/s}{1 + 3/s} = \dfrac{1}{s + 3}$
:::step Series with 5
$\dfrac{5}{s + 3}$
:::step Outer unity loop: $\dfrac{G}{1 + G}$
$\dfrac{5/(s + 3)}{1 + 5/(s + 3)}$
:::step Multiply top and bottom by $(s + 3)$
$\dfrac{5}{s + 3 + 5} = \dfrac{5}{s + 8}$
:::answer
$\ans{\dfrac{C}{R} = \dfrac{5}{s + 8}}$. Close inner loops first; each loop just adds its loop gain into the denominator.
:::more **An onion:** peel from the inside: the smallest ring first. Each ring becomes one block, and the next one is simple again.

**Wrong turns**
- Closing the outer loop first.
- $\dfrac{5}{s + 3}\cdot\dfrac{1}{1 + 5}$: using only the number.

**With the quick rule:** $\dfrac1s$ with 3: pole 0 → −3. Times 5, with 1: −3 → −8 ✓.

**Compare without the inner loop:** $\dfrac{5}{s + 5}$: DC gain 1. With it: $\frac58$: a steady error, but faster. The inner loop has taken away the integrator (type 1 → type 0). Such trade-offs decide in practice.

**Where you meet it:** a motor drive: inner loop current, middle loop speed, outer loop position. Each inner one must be clearly faster than the next.
:::remember **Each loop adds its gain to the bottom.**
```

## Several inputs: superposition

A real system has a reference $R$ and also disturbances $D$ (a load torque, a gust of wind, a load current). Because the system is linear, we use **superposition**: find $C$ due to $R$ alone (put $D = 0$), then $C$ due to $D$ alone (put $R = 0$), and add.

![R enters a summing point, then G1; the disturbance D is added after G1; then G2 gives C, which is fed back with unity feedback](fig:ct1-disturbance-bd)

**$C$ due to $R$** ($D = 0$): the forward path is $G_1G_2$, the loop gain is $G_1G_2$: $\dfrac{G_1G_2}{1 + G_1G_2}R$.

**$C$ due to $D$** ($R = 0$): now the "input" is $D$. From $D$ to $C$ the forward path is only $G_2$. The loop is still the same loop (round $G_2$, the feedback, the $-$ sign and $G_1$), so the loop gain is still $G_1G_2$: $\dfrac{G_2}{1 + G_1G_2}D$.

```formula
For a loop with $G_1$ before the point where $D$ enters and $G_2$ after it (unity feedback):
$$C = \frac{G_1G_2}{1 + G_1G_2}R + \frac{G_2}{1 + G_1G_2}D$$
Rule of thumb: each input sees "its own forward path over the same $1 + \text{loop gain}$".
```

```example Worked example 6: how much of a disturbance gets through
$G_1 = 10$ (a controller), $G_2 = \dfrac{1}{s + 1}$ (a plant). A unit step disturbance $D$ enters between them. Find the steady change in $C$ with and without feedback.
:::given
$G_1 = 10$, $G_2 = \dfrac{1}{s + 1}$, $D$ = unit step.
:::find
Steady-state effect of $D$ on $C$.
:::idea Only what lies between disturbance and output stands on top.
:::step Without feedback, $D$ passes through $G_2$ alone; its DC gain:
$G_2(0) = 1$, so $C$ changes by 1
:::step With feedback: DC value of $\dfrac{G_2}{1 + G_1G_2}$
$\dfrac{1}{1 + 10\times1} = \dfrac{1}{11} = 0.091$
:::answer
Without feedback the disturbance moves the output by 1; with feedback only by $\ans{0.091}$.
A larger $G_1$ (the part **before** the disturbance) shrinks it further: this is disturbance rejection (topic 6).
:::more **Same bottom, other top:** all transfer functions of one circuit have the same $1 + G_1G_2$. On top stands only what lies on the direct way of **that** input.

**Wrong turns**
- $\dfrac{G_1G_2}{1 + G_1G_2} = 0.91$: this is the way from R, not from D.
- $\dfrac{1}{1 + G_1}$ always: only since $G_2(0) = 1$ here.

**Where should the gain be?** Put the same factor 10 into $G_2$ instead of $G_1$: $\dfrac{10}{11} = 0.91$: the disturbance passes nearly in full! So gain helps only **before** the place where the disturbance enters. That is a favourite trap.

**With an integrator in $G_1$:** $G_1(0) = \infty$: the effect goes to zero: that is why nearly every controller has an I-part.
:::remember **C/D = G₂/(1 + G₁G₂).** A strong controller presses it down.
```

## How the exam asks it

```remember
- Series: multiply. Parallel: add. Loop: $\dfrac{G}{1 \pm GH}$ (+ in the denominator for negative feedback). Error: $\dfrac{E}{R} = \dfrac{1}{1 + GH}$.
- Moving a summing point back past $G$ adds $\frac1G$; forward adds $G$. Moving a take-off point back past $G$ adds $G$; forward adds $\frac1G$. Reason for all four: every output signal must stay the same.
- Order of reduction: series, parallel, inner loops, then move points.
- Tangled diagram: one equation per summing point.
- Several inputs: superposition; each input sees its own forward path over the same $1 + \text{loop gain}$.
```

```watchout
- Positive feedback gives $1 - GH$, not $1 + GH$.
- Read the sign at the summing point; a "−" on the feedback input is what makes it negative feedback.
- A take-off point copies the full signal; it does not split it in two.
- Do not swap a summing point and a take-off point that are next to each other: the signals change.
```

**Typical GATE-style question:** With $G = \frac{10}{s+1}$ in the forward path and $H = 0.5$ in negative feedback, the closed-loop DC gain is (A) 10 (B) 1.67 (C) 2 (D) 0.5. Answer: (B), $\frac{10}{1+5}$ (Worked example 2).
