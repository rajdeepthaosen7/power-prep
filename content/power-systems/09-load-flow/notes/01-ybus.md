## The story of this chapter

A grid operator is asked: "Can we connect a new 200 MW factory at this substation tomorrow?" Before saying yes, they must know what every bus voltage will be, how much power will flow on every line, and whether any line will be overloaded. Nobody can measure tomorrow's grid, so they **calculate** it. That calculation is **load flow** (also called power flow). It is the steady-state "photograph" of the grid for one set of loads and generators, and control centres run it thousands of times a day.

To do it, we need two things:

1. A compact description of the network: the **bus admittance matrix**, $Y_{bus}$. This note builds it from Kirchhoff's current law, so you will see where every entry comes from.
2. A list of what is **known** at each bus and what we must **find**: the **bus types**. We will see why there are exactly three types and why one bus must be special.

The next note solves the equations.

## Building Y-bus from KCL

Take a small 3-bus network. Each line has a series impedance; turn each into an admittance $y = 1/z$. At every bus, some current $I_i$ is **injected** from outside (by a generator, or drawn out by a load as a negative injection).

![Current injected at a bus must leave through the lines connected to it](fig:c-ps9-kcl)

Kirchhoff's current law at bus 1: the current coming in, $I_1$, must leave through everything connected to bus 1. The current in line 1-2 is $y_{12}(V_1 - V_2)$, in line 1-3 it is $y_{13}(V_1 - V_3)$, and through the half line-charging to ground it is $y_{sh}V_1$. So
$$I_1 = y_{12}(V_1 - V_2) + y_{13}(V_1 - V_3) + y_{sh}V_1$$
Now collect the terms by voltage:
$$I_1 = (y_{12} + y_{13} + y_{sh})\,V_1 \;-\; y_{12}\,V_2 \;-\; y_{13}\,V_3$$
That is one row of a matrix equation. Doing the same at every bus gives
$$\mathbf I = \mathbf Y_{bus}\,\mathbf V$$
and the pattern of the entries jumps straight out of the line above:

```formula
For a line between buses $i$ and $k$ with series admittance $y_{ik} = 1/z_{ik}$ and total charging admittance $y_{sh}$ (half at each end in the π model):
- **Diagonal:** $Y_{ii}$ = sum of **all** admittances connected to bus $i$, including half-charging and any shunt capacitor or reactor at the bus.
- **Off-diagonal:** $Y_{ik} = -y_{ik}$ (minus the admittance joining $i$ and $k$; zero if they are not joined).
```

So you never need to "derive" Y-bus in an exam. You build it **by inspection**: add up what is at each bus for the diagonal, and copy each line with a minus sign for the off-diagonals.

```example Worked example 1: building Y-bus for the 3-bus network
Lines: $\given{1\text{-}2:\ j0.1}$, $\given{1\text{-}3:\ j0.2}$, $\given{2\text{-}3:\ j0.25}$ pu. Line 1-2 has total charging admittance $\given{j0.04}$ pu. Build $Y_{bus}$.
:::given three lines; charging only on line 1-2
:::find all entries of $Y_{bus}$
:::idea The diagonal: everything that is tied to the bus. Off the diagonal: what lies between two buses, with minus.
:::step Series admittances $y = 1/(jX)$
$y_{12} = -j10,\ y_{13} = -j5,\ y_{23} = -j4$
:::step Half the charging at each end of line 1-2
$j0.04 \div 2 = j0.02$ at bus 1 and at bus 2
:::step $\fx{Y_{11} = y_{12} + y_{13} + y_{sh}}$
$-j10 - j5 + j0.02 = -j14.98$
:::step $Y_{22} = y_{12} + y_{23} + y_{sh}$
$-j10 - j4 + j0.02 = -j13.98$
:::step $Y_{33} = y_{13} + y_{23}$
$-j5 - j4 = -j9$
:::step $\fx{Y_{ik} = -y_{ik}}$
$Y_{12} = j10,\ Y_{13} = j5,\ Y_{23} = j4$
:::answer $\ans{Y_{bus} = \begin{bmatrix}-j14.98 & j10 & j5\\ j10 & -j13.98 & j4\\ j5 & j4 & -j9\end{bmatrix}}$
:::more **A table of friendships:** on the diagonal how well connected one is, beside it who with whom.

**Wrong turns**
- 1/j0.1 = +j10.
- j0.04 whole at each end.
- Y₃₃ with charging.
- Y₁₂ = −j10.

**Checks:** (1) symmetrical; (2) sum of each row = what goes to earth: row 1: j0.02 ✓; row 3: 0 ✓.

**Changes made easily:** line 2-3 out: Y₂₂ += j4: −j9.98, Y₃₃ = −j5, Y₂₃ = 0. New capacitor of j0.1 at bus 3: −j8.9: only the diagonal.

**Without shunts** the matrix has no inverse (row sums zero): Z_bus needs a way to earth (generators).

**In real systems** R too: complex entries.

**By eye:** diagonal negative imaginary, off-diagonal positive.

**A transformer with tap a:** y/a² on its side, −y/a beside it.
:::remember **Y_ii = Σy, Y_ik = −y_ik.**
```

**What an entry means physically.** Put $V_1 = 1$ and short buses 2 and 3 to ground ($V_2 = V_3 = 0$). Then $\mathbf I = \mathbf Y_{bus}\mathbf V$ gives $I_1 = Y_{11}$ and $I_2 = Y_{21}$. So $Y_{11}$ is the current you must push into bus 1 to raise it by 1 V with every other bus held at zero (the admittance "looking into" bus 1). $Y_{21}$ is the current then injected at bus 2. It is **negative**, because current actually flows out of bus 2 down its short. That is the reason for the minus sign on every off-diagonal entry.

```example Worked example 2: two parallel lines
Two identical lines join buses 1 and 2, and $\given{Y_{bus} = \begin{bmatrix}-j8 & j20\\ j20 & -j8\end{bmatrix}}$. Find the series reactance of each line.
:::given two identical parallel lines; $Y_{12} = j20$, $Y_{11} = -j8$
:::find $X$ of each line
:::idea Side by side the admittances add.
:::step Each line's $y = 1/(jX) = -j/X$; two in parallel
$Y_{12} = -(y + y) = j2/X$
:::step Set $j2/X = j20$
$X = 0.1$ pu
:::step Shunt check: $Y_{11} - (\text{series part})$
$-j8 - (-j20) = j12$ (total line charging at bus 1)
:::answer $\ans{X = 0.1\ \text{pu per line}}$
:::more **Two equal bridges between two banks carry together 20:** each 10.

**Wrong turns**
- 0.05: single line.
- Y₁₁ = −j2/X = −j8: 0.25: the line charging overlooked.
- Sign: Y₁₂ = −y = −(−j20) ✓.

**A strange matrix:** |Y₁₁| < |Y₁₂|: only with much shunt capacitance: j12 per bus: an artificial exam network.

**The usual second part:** shunt per line: total at each bus j12: per line and end j6: B of one line j12.

**When one line trips:** Y₁₂ = j10, Y₁₁ = −j10 + j6 = −j4.

**Lesson:** the series element from the off-diagonal, the shunt from the row sum: always this order.

**Row sum:** −j8 + j20 = j12 ✓ directly.

**Reverse reading** is the favourite form in GATE.
:::remember **Y₁₂ = −(sum of the lines between).**
```

## Why Y-bus is symmetric and sparse

**Symmetric.** A plain line or transformer passes current equally well in both directions, so the admittance between $i$ and $k$ is the same seen from either end: $Y_{ik} = Y_{ki}$. Only a **phase-shifting transformer** breaks this, because it shifts the angle one way going forward and the other way coming back.

**Sparse.** A bus is joined only to its neighbours, typically 2 to 4 of them, not to every other bus in the country. An entry $Y_{ik}$ is non-zero only if a line joins $i$ and $k$. Count them:
- every bus gives one diagonal entry: $N$ entries;
- every branch between two different buses gives **two** off-diagonal entries, $Y_{ik}$ and $Y_{ki}$: $2b$ entries.

![Most of Y-bus is zero: only the diagonal and the joined pairs are filled](fig:c-ps9-sparse)

A 1000-bus grid with about 1500 branches has $1000 + 3000 = 4000$ non-zero entries out of $10^6$, which is 0.4 %. Computers store and solve only the non-zero ones, and that is what makes load flow on huge grids fast.

```formula
$$\text{Non-zero entries of } Y_{bus} = N + 2b$$
$N$ = buses, $b$ = branches joining different pairs of buses.
```

```example Worked example 3: sparsity
A $\given{1000\times1000}$ Y-bus has $\given{8000}$ non-zero elements. Find the number of branches.
:::given $N = 1000$, non-zero = 8000
:::find $b$
:::idea Each line gives two entries, above and below the diagonal; each bus gives one.
:::step $\fx{8000 = N + 2b}$
$2b = 8000 - 1000 = 7000$
:::step Divide by 2
$b = 3500$
:::answer $\ans{3500\ \text{branches}}$
:::more **In a big town each knows only a few neighbours.**

**Wrong turns**
- 4000: diagonal forgotten.
- 7000: not halved.
- Parallel lines count once: "branches" = joined pairs.

**How empty is it?** 8000 of 1,000,000: 0.8% filled: 99.2% zeros: "sparsity".

**Neighbours per bus:** 7 on average: 2b/N; real grids 2 to 4.

**Why does it matter?** Storage and time: with full matrices load flow for 10,000 buses would take hours; with sparse technique a second (Tinney's ordering, 1967).

**Z_bus = inverse:** full: each bus feels each other: therefore for load flow Y, for faults Z.

**Zero elements asked:** 992,000; percentage ✓.

**From percentage back:** "90% sparse, 100 buses: lines?" non-zero 1000 = 100 + 2b: 450.
:::remember **non-zero = N + 2b.**
```

**Why $Z_{bus}$ is full.** $Z_{bus} = Y_{bus}^{-1}$ answers the opposite question: inject 1 A at one bus, how much does the voltage rise **everywhere**? In a connected grid every bus feels it a little, through some chain of lines. So every entry of $Z_{bus}$ is non-zero. $Z_{bus}$ is full; it is used in fault studies, where we need the voltage at all buses for a current at one.

```remember
- $Y_{bus}$ is **symmetric** (except with phase shifters) and **sparse**; non-zero entries $= N + 2b$.
- A shunt capacitor or reactor at a bus, or line charging, changes only the **diagonal** entry of that bus.
- $Z_{bus} = Y_{bus}^{-1}$ is **full**.
```

## Bus types: what is known and what we find

Each bus has **four** quantities: real power $P$, reactive power $Q$, voltage size $|V|$ and voltage angle $\delta$. But each bus gives only **two** equations (the real and imaginary parts of $S = VI^*$). Two equations can find two unknowns, so at every bus **two quantities must be given** and two are found. Which two are given depends on what equipment sits there.

![The three kinds of bus and what is given at each](fig:c-ps9-bus-types)

| Bus | Given | Found | Why |
|---|---|---|---|
| **PQ (load)** | $P$, $Q$ | $\lvert V\rvert$, δ | A load takes what it takes; its voltage is whatever the grid gives it. |
| **PV (generator)** | $P$, $\lvert V\rvert$ | $Q$, δ | The turbine is set to a power, and the exciter holds the voltage by giving out whatever $Q$ is needed. |
| **Slack (swing)** | $\lvert V\rvert$, δ = 0 | $P$, $Q$ | It balances the books (below). |

**Why we need a slack bus.** Total generation must equal total load **plus losses**. The loads are known and the PV generators are scheduled, but the **losses depend on the currents, which depend on the voltages we are still solving for**. So we cannot fix the power of every generator in advance: the books would not balance. One generator is left free to supply whatever is missing once the solution is known. That is the slack bus.

![Losses are known only after solving, so the slack bus covers the gap](fig:c-ps9-slack)

The slack bus also gives the **angle reference**. Only angle **differences** drive power (chapter 7), so one angle must be fixed, and we fix the slack bus at $\delta = 0$.

**When a PV bus becomes a PQ bus.** A generator holds its voltage by giving out reactive power. Every generator has a **Q limit** (its field winding can only take so much current). If holding the set voltage would need more Q than the limit, the generator simply gives its maximum Q and can no longer hold the voltage. Now Q is known (it is the limit) and $|V|$ is unknown, which is exactly a PQ bus.

```remember
- Every load flow needs **one slack bus**: it supplies the losses, which are not known in advance, and it fixes the angle reference.
- $P$ at the PV buses comes from economic load dispatch (chapter 10).
- A PV generator that hits its **Q limit** is held at that Q and treated as a **PQ** bus.
- A standalone source, such as a UPS feeding a house, is a slack bus: it supplies whatever the load and losses need.
```

## The reason behind each result

- $Y_{ii}$ = sum of everything at bus $i$; $Y_{ik} = -y_{ik}$: this is KCL at bus $i$ with terms collected by voltage.
- Off-diagonal entries are negative: with bus $i$ raised and others shorted, current flows **out** of the neighbours.
- Symmetric: a line conducts the same both ways.
- Sparse, $N + 2b$ non-zeros: one diagonal per bus, two entries per branch.
- $Z_{bus}$ full: a current at one bus changes the voltage at every connected bus.
- Two quantities given per bus: four quantities, two equations.
- Slack bus: losses are unknown until the voltages are found, and angles need a reference.

## How the exam asks it

```remember
- $Y_{ii}$ = sum of all admittances at bus $i$ (including half line charging); $Y_{ik} = -y_{ik}$.
- $Y_{bus}$ is **symmetric and sparse**; non-zero entries $= N + 2b$.
- Slack bus: $|V|$, δ given. PV: $P$, $|V|$ given. PQ: $P$, $Q$ given.
- A PV bus that hits its Q limit becomes a **PQ** bus.
```

**Typical GATE-style question:** *"In load flow, the slack bus is needed because…"* **The losses are not known in advance** and someone has to supply them.
