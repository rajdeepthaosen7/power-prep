## Why we have to iterate

In a plain circuit, if you know the currents injected at every node, $\mathbf V = \mathbf Y^{-1}\mathbf I$ gives all the voltages in one step. Load flow cannot do that, because at a load bus we do **not** know the current. We know the **power**, and current = power ÷ voltage, where the voltage is the very thing we are looking for.

Write the power at bus $i$ from $S_i = V_iI_i^*$, taking the conjugate and putting in $I_i = \sum_k Y_{ik}V_k$ from the previous note:

```formula
$$P_i - jQ_i = V_i^*\sum_kY_{ik}V_k$$
In polar form, with $Y_{ik} = |Y_{ik}|\angle\theta_{ik}$:
$$P_i = \sum_k |V_i||V_k||Y_{ik}|\cos(\theta_{ik} - \delta_i + \delta_k)$$
$$Q_i = -\sum_k |V_i||V_k||Y_{ik}|\sin(\theta_{ik} - \delta_i + \delta_k)$$
```

Look at what is unknown: the voltage sizes appear **multiplied together**, and the angles appear **inside sines and cosines**. These are **non-linear** equations, and there is no formula that solves them in one step. So we do what you do when you look for a word in a dictionary: open it somewhere sensible, see how far off you are, move, and repeat until you land on the page.

The sensible first guess is the **flat start**: every voltage 1 pu at angle 0 (every PV bus at its set voltage). Then we correct the guess again and again until the corrections are tiny. There are two classic ways to make the correction: **Gauss–Seidel** (simple steps, many of them) and **Newton–Raphson** (harder steps, very few of them).

We will use one small system for both, so you can compare them directly.

```definition
**Our test system:** bus 1 is the slack, held at $1\angle0^\circ$ pu. It feeds bus 2 through a line of reactance $X = 0.25$ pu. Bus 2 has a load of $0.5 + j0.2$ pu, so the power **injected** at bus 2 is $P_2 = -0.5$, $Q_2 = -0.2$.
$$Y_{bus} = \begin{bmatrix}-j4 & j4\\ j4 & -j4\end{bmatrix}$$
The exact answer, which both methods should reach, is $V_2 = 0.9378\angle{-7.66^\circ}$ pu.
```

## Gauss–Seidel: solve each bus for its own voltage

Take row $i$ of $\mathbf I = \mathbf Y_{bus}\mathbf V$ and pull out the term with $V_i$:
$$I_i = Y_{ii}V_i + \sum_{k\neq i}Y_{ik}V_k \quad\Rightarrow\quad V_i = \frac{1}{Y_{ii}}\left[I_i - \sum_{k\neq i}Y_{ik}V_k\right]$$
We do not know $I_i$, but we know the power: from $S_i^* = V_i^*I_i$, $I_i = (P_i - jQ_i)/V_i^*$. Use the present guess of $V_i$ on the right side:

```formula
$$V_i^{new} = \frac{1}{Y_{ii}}\left[\frac{P_i - jQ_i}{(V_i^{old})^*} - \sum_{k\neq i}Y_{ik}V_k\right]$$
Go bus by bus, and always use the **latest** values of the other voltages ("Seidel"). Repeat until the change is tiny.
```

```example Worked example 1: two Gauss–Seidel steps
Use the test system: $\given{V_1 = 1\angle0^\circ}$, $\given{Y_{22} = -j4,\ Y_{21} = j4}$, $\given{P_2 - jQ_2 = -0.5 + j0.2}$. Start from $V_2 = 1$.
:::given flat start $V_2^{(0)} = 1$; $1/Y_{22} = j0.25$
:::find $V_2$ after one and two steps
:::idea Guess the voltage, find the current it would need, correct the voltage, and again.
:::step Step 1: power term with $(V_2^{(0)})^* = 1$
$(-0.5 + j0.2) \div 1 = -0.5 + j0.2$
:::step Subtract $Y_{21}V_1 = j4$
$-0.5 + j0.2 - j4 = -0.5 - j3.8$
:::step Multiply by $1/Y_{22} = j0.25$
$V_2^{(1)} = 0.95 - j0.125 = 0.958\angle{-7.50^\circ}$
:::step Step 2: power term with $(V_2^{(1)})^* = 0.95 + j0.125$
$(-0.5 + j0.2) \div (0.95 + j0.125) = -0.490 + j0.275$
:::step Subtract $j4$, multiply by $j0.25$
$V_2^{(2)} = 0.931 - j0.123 = 0.939\angle{-7.50^\circ}$
:::answer $\ans{0.958 \to 0.939\ \text{pu, heading for the exact}\ 0.938\angle{-7.66^\circ}}$
:::more **Groping for the light switch in the dark:** each touch a bit nearer.

**Wrong turns**
- P + jQ instead of P − jQ: conjugate.
- Load with plus sign.
- V* forgotten in the second step.
- V₁ taken as unknown.

**Formula in words:** (current from power) − (currents from neighbours), all ÷ own admittance.

**How many steps?** Here error 0.020, 0.0015: factor about 13 per step; large systems: hundreds of steps; grows with the size.

**Acceleration factor** 1.6: takes the correction larger: half the steps.

**For a PV bus:** first calculate Q from the present voltages, check the limits, then V, then correct the size back to the given: two extra steps.

**Exam asks** just the first step: V₂⁽¹⁾: then V* = 1: easy arithmetic: 1/Y₂₂ · (P − jQ − Y₂₁V₁).

**Check:** drop ≈ XQ = 0.05 and angle XP = 0.125 rad ✓.
:::remember **Gauss–Seidel: simple, but many small steps.**
```

Each step is cheap: a few multiplications per bus. But each step only gets about one more digit right (see the figure below), and on a big grid with long chains of buses it can take hundreds of steps, because a change at one end reaches the other end only one bus per sweep.

**Acceleration factor.** Gauss–Seidel tends to creep toward the answer from the same side, step after step. So we step a bit further than it suggests: $V^{acc} = V^{old} + \alpha(V^{new} - V^{old})$ with $\alpha$ about 1.6. Like a hiker who sees the path keeps going downhill and takes longer strides.

## Newton–Raphson: follow the slope

**The idea with one variable.** To solve $f(x) = 0$, stand at your guess $x_0$. Draw the tangent there. The tangent is a straight line, so we can see exactly where it crosses zero. Jump there and repeat.

![Newton–Raphson follows the tangent to find the root](fig:c-ps9-nr)

The tangent has slope $f'(x_0)$ and drops by $f(x_0)$ to reach zero, so it reaches zero after a run of $f(x_0)/f'(x_0)$:
$$x_1 = x_0 - \frac{f(x_0)}{f'(x_0)}$$

```example Worked example 2: Newton–Raphson finds √2
Solve $\given{f(x) = x^2 - 2 = 0}$ starting from $\given{x_0 = 1}$. The true answer is 1.4142136.
:::given $f'(x) = 2x$, $x_0 = 1$
:::find $x_1$, $x_2$, $x_3$
:::idea Follow the tangent down to the axis and start again there.
:::step $\fx{x_1 = x_0 - f(x_0)/f'(x_0)}$
$1 - (-1) \div 2 = 1.5$
:::step $x_2 = 1.5 - (0.25 \div 3)$
$1.41667$
:::step $x_3 = 1.41667 - (0.006944 \div 2.83333)$
$1.414216$
:::answer $\ans{\text{errors } 0.086,\ 0.0025,\ 0.000002: \text{ each one is roughly the square of the last}}$
:::more **Sliding down the tangent:** where it meets the ground, start again.

**Wrong turns**
- Sign: f(1) = −1: minus times minus: x goes up by 0.5.
- f/f′ upside down.
- f′ not renewed (that would be the "chord" method: slower).

**Shortcut for roots:** x_new = ½(x + 2/x): mean of x and 2/x: Babylonian: 1.5, 1.41667, 1.414216 ✓.

**When does it fail?** Start at 0 (flat tangent), bad start: runs to the other root −√2 or away.

**Doubling digits:** 1, 3, 6, 12.

**In load flow:** the same with a vector: slope = Jacobian: 3 to 5 steps, no matter how large the system: the reason why it won.

**Price:** in each step a large set of equations.

**With 1/x-type** f(x) = 1/x − a: division without dividing: processors do this.
:::remember **Newton: the number of right digits doubles each time.**
```

Why does the error get **squared**? Near the answer a smooth curve is almost a straight line, and the tangent is the best straight line. The only error left is the small bend of the curve, which is proportional to (distance from the answer)². So an error of 0.01 becomes about 0.0001, then 0.00000001. The number of correct digits **doubles** each step. This is called **quadratic convergence**.

**Many variables: the Jacobian.** In load flow the unknowns are the angles and voltage sizes, and the "$f(x) = 0$" equations are the **mismatches**: given power minus the power calculated from the present guess, $\Delta P = P_{given} - P_{calc}$ and $\Delta Q = Q_{given} - Q_{calc}$. The slope $f'$ becomes a matrix of slopes, the **Jacobian**: how much each mismatch changes when each unknown is nudged.

```formula
$$\begin{bmatrix}\Delta P\\ \Delta Q\end{bmatrix} = \begin{bmatrix}J_1 & J_2\\ J_3 & J_4\end{bmatrix}\begin{bmatrix}\Delta\delta\\ \Delta\lvert V\rvert\end{bmatrix}$$
$J_1 = \partial P/\partial\delta$, $J_2 = \partial P/\partial|V|$, $J_3 = \partial Q/\partial\delta$, $J_4 = \partial Q/\partial|V|$. Solve for the corrections, add them, rebuild $J$, repeat.
```

For our test system the equations at bus 2 are $P_2 = \dfrac{|V_2|}{X}\sin\delta_2$ and $Q_2 = \dfrac{|V_2|^2 - |V_2|\cos\delta_2}{X}$ (the same two-bus formulas as chapter 7). Differentiating:
$$J = \frac{1}{X}\begin{bmatrix}|V_2|\cos\delta_2 & \sin\delta_2\\ |V_2|\sin\delta_2 & 2|V_2| - \cos\delta_2\end{bmatrix}$$

```example Worked example 3: one Newton–Raphson step on the test system
Same system: $\given{X = 0.25}$, $\given{P_2 = -0.5,\ Q_2 = -0.2}$. Start from the flat start $\delta_2 = 0$, $|V_2| = 1$.
:::given flat start; $1/X = 4$
:::find the corrected $V_2$ after one step
:::idea How much power is still missing? Divide by the slope, and correct angle and voltage in one go.
:::step Calculated power at flat start
$P_{calc} = 4 \times 1 \times \sin0 = 0;\ Q_{calc} = 4(1 - 1) = 0$
:::step Mismatches $\Delta P = P_{given} - P_{calc}$
$\Delta P = -0.5,\ \Delta Q = -0.2$
:::step Jacobian at $\delta = 0$, $|V| = 1$
$J = 4\begin{bmatrix}1 & 0\\ 0 & 2 - 1\end{bmatrix} = \begin{bmatrix}4 & 0\\ 0 & 4\end{bmatrix}$
:::step Solve: $\Delta\delta = -0.5 \div 4$
$-0.125$ rad $= -7.16^\circ$
:::step $\Delta|V| = -0.2 \div 4$
$-0.05$, so $|V_2| = 0.95$
:::answer $\ans{V_2 = 0.95\angle{-7.16^\circ}\ \text{after one step}}$
:::more **A cook who tastes once:** too little salt, too little sour: corrects both.

**Wrong turns**
- Mismatch = calculated − given: wrong direction.
- δ in degrees = 0.125.
- P₂ positive: a load is negative injection.

**Quality of this one step:** exact 0.938∠−7.66°: angle 0.5° off, size 0.012: Gauss needed two to get there.

**Why is the Jacobian diagonal here?** At flat start with R = 0: P does not depend on V, Q not on δ: this is the "decoupling": Fast Decoupled Load Flow keeps this matrix for all steps ✓.

**Next step:** P_calc = 4 · 0.95 · sin(−7.16°) = −0.474: mismatch −0.026; and so on.

**2 − 1 = 1** entry: ∂Q/∂V = (2V − cos δ)/X ✓.

**Convergence test:** largest mismatch < 0.001.
:::remember **Mismatch = given − calculated. P moves δ, Q moves |V|.**
```

The next two steps give $0.9380\angle{-7.65^\circ}$ and then $0.93776\angle{-7.660^\circ}$, already correct to 7 digits. After the fourth step the error is $10^{-14}$. Compare the two methods side by side on the same problem:

![Correct digits after each step: Gauss–Seidel adds about one, Newton–Raphson doubles them](fig:c-ps9-converge)

**What the slack bus supplies.** With $V_2$ known, the slack's output follows. The line is lossless, so $P_1 = 0.5$ pu. The current is $|S_2|/|V_2| = 0.539 \div 0.938 = 0.574$ pu, so the line absorbs $I^2X = 0.082$ pu of reactive power, and the slack sends $Q_1 = 0.2 + 0.082 = 0.282$ pu. This is why the slack bus is left free: we could not have known 0.282 before solving.

## How big is the Jacobian?

Count the unknowns, because there is one equation for each:
- **Angles:** unknown at every bus except the slack: $N - 1$. Each needs a $\Delta P$ equation.
- **Voltage sizes:** unknown only at **PQ** buses (PV and slack voltages are given): $N_{PQ}$. Each needs a $\Delta Q$ equation. A PV bus has **no** $\Delta Q$ equation, because its $Q$ is not given; it is whatever comes out.

Since $N - 1 = N_{PQ} + N_{PV}$:

```formula
$$\text{Jacobian size} = (N - 1) + N_{PQ} = 2N_{PQ} + N_{PV}$$
```

```example Worked example 4: size of the Jacobian
A system has $\given{100\ \text{buses}}$, including $\given{10\ \text{generator buses}}$, one of which is the slack. Find the size of the NR Jacobian.
:::given $N = 100$; 10 generators, one is slack
:::find Jacobian size
:::idea Each bus gives as many equations as it has unknowns: a PQ bus two (δ, V), a PV bus one (δ).
:::step Bus counts
slack 1, PV 9, PQ 90
:::step $\fx{2N_{PQ} + N_{PV}}$
$2 \times 90 + 9 = 189$
:::answer $\ans{189 \times 189}$
:::more **Count the questions still open.**

**Wrong turns**
- 200; 198; 190: slack or PV counted wrongly.
- PV = 10.
- 99 + 90 = 189 ✓ second way: angles everywhere but slack, sizes only at PQ.

**Blocks:** H 99 × 99, N 99 × 90, M 90 × 99, L 90 × 90 ✓.

**In rectangular form** (e, f): 2(N − 1) = 198.

**For FDLF:** B′ 99, B″ 90: two smaller ones.

**For dc load flow:** 99.

**GATE variants:** with "20 of the load buses have voltage support": they become PV: 189 − 20 = 169.

**Generator bus without the slack mentioned:** "10 generators **and** a slack bus": then PV = 10: 2 · 89 + 10 = 188: read the sentence twice.

**Sparsity** also in J.
:::remember **2·N_PQ + N_PV. The slack none.**
```

```example Worked example 5: a generator at its Q limit
A 10-bus system: G1 is the slack; G2 has hit its Q limit; G3 and G4 are generators; L3 and L4 are voltage-controlled loads; L1, L2, L5 and L6 are plain loads. Find the number of NR equations.
:::given G2 at Q limit, so it is PQ
:::find number of equations
:::idea A generator that has no more Q to give cannot hold its voltage: it turns into a PQ bus.
:::step PV buses
G3, G4, L3, L4: 4
:::step PQ buses (G2 now PQ)
G2, L1, L2, L5, L6: 5
:::step $2N_{PQ} + N_{PV} = 2\times5 + 4$
$14$
:::answer $\ans{14\ \text{equations}}$
:::more **A waiter who has nothing left to serve becomes a guest.**

**Wrong turns**
- G2 as PV: 13.
- L3, L4 as PQ: 16.
- Slack counted.

**Second way:** angles 9 + sizes at PQ 5 = 14 ✓.

**What does the program do?** After each step: calculates Q of the PV buses; beyond the limit: fix Q, free V; if later V rises above its set value: back to PV.

**Voltage-controlled load bus:** SVC, STATCOM, synchronous condenser, tap changer.

**Physical story:** excitation at its maximum: the voltage falls: next generator is overloaded with Q: chain: voltage collapse: blackout history (2003, 2012 partly).

**Lower limit** (under-excited at night) works likewise.

**Table to know:** slack: V, δ given; PV: P, V; PQ: P, Q.
:::remember **PV at its Q limit → PQ: one equation more.**
```

```remember
- NR converges **quadratically**: 3 to 5 iterations, almost whatever the size of the system.
- Each NR iteration costs more than a GS one (build and solve the Jacobian), but far fewer are needed, so NR is the standard for large systems.
- GS: simple, little memory, but slow, and the number of iterations grows with the size of the system.
```

## Fast decoupled load flow: throwing away the weak links

Look again at the Jacobian of our test system at flat start: $J_2$ and $J_3$ were **exactly zero**. That is not luck. On real lines $X$ is much bigger than $R$ and the angles are small. Then (chapter 7):
- real power is pushed by **angle**: $P$ hardly changes when $|V|$ changes, so $J_2 = \partial P/\partial|V| \approx 0$;
- reactive power is pushed by **voltage size**: $Q$ hardly changes when the angle changes, so $J_3 = \partial Q/\partial\delta \approx 0$.

![Dropping the weak cross-links splits the Jacobian into two independent halves](fig:c-ps9-jacobian)

So the big problem splits into two half-size problems: $\Delta P = J_1\Delta\delta$ and $\Delta Q = J_4\Delta|V|$. Better still, with all voltages near 1 pu and $\cos\delta \approx 1$, $J_1$ and $J_4$ hardly change from one iteration to the next. They are replaced by **constant** matrices $B'$ and $B''$, built once from the line reactances and reused every iteration. Each iteration is then very cheap. The convergence is no longer quadratic, so it takes a few more iterations, but the total time is much less. That is why fast decoupled load flow is used where the same network is solved again and again (contingency studies).

## DC load flow: the quickest estimate

Go one step further and assume: every $|V| = 1$, $R = 0$, angles small so $\sin\delta \approx \delta$, and ignore $Q$ altogether. The flow in a line then becomes
$$P_{ik} = \frac{|V_i||V_k|}{X_{ik}}\sin(\delta_i - \delta_k) \approx \frac{\delta_i - \delta_k}{X_{ik}}$$
That is exactly Ohm's law, with angle playing the part of voltage and $P$ the part of current. The whole network becomes a **linear** DC circuit, $\mathbf P = \mathbf B\,\boldsymbol\delta$, solved in one step with no iteration. It is lossless and ignores voltage, but it gives line flows within a few percent, which is enough for planning and markets.

```example Worked example 6: DC load flow on the 3-bus network
Use the 3-bus network of the previous note: $\given{X_{12} = 0.1,\ X_{13} = 0.2,\ X_{23} = 0.25}$ pu. Bus 1 is the slack ($\delta_1 = 0$). Bus 2 has a load of $\given{1.0\ \text{pu}}$ and bus 3 a load of $\given{0.8\ \text{pu}}$. Find the angles and the line flows.
:::given $1/X$: 10, 5, 4; $P_2 = -1.0$, $P_3 = -0.8$
:::find $\delta_2$, $\delta_3$ and the three flows
:::idea Forget losses and voltages, keep only the angles. Then it is a plain set of equations.
:::step $B$ for buses 2 and 3 (same rule as $Y_{bus}$)
$B_{22} = 10 + 4 = 14,\ B_{33} = 5 + 4 = 9,\ B_{23} = -4$
:::step Equations $\fx{\mathbf P = \mathbf B\boldsymbol\delta}$
$14\delta_2 - 4\delta_3 = -1.0;\ -4\delta_2 + 9\delta_3 = -0.8$
:::step Determinant
$14 \times 9 - 16 = 110$
:::step $\delta_2 = (-1.0 \times 9 - 4 \times 0.8) \div 110$
$-0.1109$ rad $= -6.35^\circ$
:::step $\delta_3 = (14 \times (-0.8) - 4 \times 1.0) \div 110$
$-0.1382$ rad $= -7.92^\circ$
:::step Flows $\fx{P_{ik} = (\delta_i - \delta_k)/X_{ik}}$
$P_{12} = 0.1109 \div 0.1 = 1.109;\ P_{13} = 0.1382 \div 0.2 = 0.691;\ P_{23} = 0.0273 \div 0.25 = 0.109$
:::step Check bus 3: power in
$0.691 + 0.109 = 0.800$ ✓
:::answer $\ans{P_{12} = 1.109,\ P_{13} = 0.691,\ P_{23} = 0.109\ \text{pu; slack supplies 1.8 pu}}$
:::more **A map with straight roads only:** wrong in details, right in the large.

**Wrong turns**
- Loads positive: angles positive.
- Slack row included: singular matrix.
- Angle in degrees in the flows.

**Checks:** slack gives 1.109 + 0.691 = 1.8 ✓; bus 2: 1.109 − 0.109 = 1.0 ✓; bus 3: 0.691 + 0.109 = 0.8 ✓.

**What is thrown away?** R = 0 (no losses), |V| = 1, sin δ = δ: error a few per cent in P; nothing about Q and V.

**What is it good for?** Contingency lists: 1000 outages in seconds; electricity markets (prices at nodes): India's exchange uses such a model for transfer limits.

**If line 1-2 trips:** all 1.8 by 1-3, 1.0 on to bus 2: superposition does not hold for changed networks, but with fixed network the flows are linear in the loads ✓: doubling the loads doubles all.

**Limit 1.0 on line 1-2?** exceeded: re-dispatch: next chapter.
:::remember **P = Bδ, flow = (δ_i − δ_k)/X.** Angles in radians.
```

![DC load flow: power runs downhill in angle, like current downhill in voltage](fig:c-ps9-dcflow)

Notice the extra 0.109 pu that goes 1 → 2 → 3 instead of straight 1 → 3. Power does not follow the route you would like; it splits by the reactances, like current splitting between parallel paths.

```watchout
- In the Jacobian count, the **slack** bus has no equations at all, and a **PV** bus has only a $\Delta P$ equation. Do not count $2N$.
- A PV bus at its Q limit counts as **PQ**.
- Mismatch is **given minus calculated**. A load is a **negative** injection: a 0.5 pu load means $P_i = -0.5$.
```

## The reason behind each result

- Iteration is needed: power, not current, is given, and the equations hold products of voltages and sines of angles.
- GS formula: one row of $\mathbf I = \mathbf Y\mathbf V$ solved for $V_i$, with $I_i = (P_i - jQ_i)/V_i^*$.
- GS is slow: each sweep passes a change only one bus along, so it gains about one digit per step.
- NR is quadratic: the tangent removes all but the curve's bend, which is proportional to the error squared.
- Jacobian size $2N_{PQ} + N_{PV}$: one $\Delta P$ per non-slack bus, one $\Delta Q$ per PQ bus.
- Fast decoupled: with $X$ much bigger than $R$ and small angles, $P$ depends on angle and $Q$ on voltage, so $J_2$ and $J_3$ are near zero and the rest is nearly constant.
- DC load flow: with $|V| = 1$, $R = 0$ and small angles, the line flow is $(\delta_i - \delta_k)/X$, which is linear.

## How the exam asks it

```remember
- GS: simple, little memory, slow, iterations grow with system size; acceleration factor about 1.6.
- NR: **quadratic** convergence, 3 to 5 iterations whatever the size; Jacobian size $2N_{PQ} + N_{PV}$.
- Fast decoupled: drops the P–V and Q–δ coupling; constant matrices; very fast.
- DC load flow: linear, lossless, flat voltages, $P_{ik} = (\delta_i - \delta_k)/X_{ik}$.
```

**Typical GATE-style question:** *"A 50-bus system has 1 slack, 9 PV and 40 PQ buses. The size of the NR Jacobian is…"* $2 \times 40 + 9 =$ **89 × 89**.
