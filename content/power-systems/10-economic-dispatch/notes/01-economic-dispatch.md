## The shopkeeper's question

Suppose two plants together must supply 200 MW. One burns cheap coal but gets expensive quickly as it is pushed harder; the other starts dearer but rises slowly. How should the 200 MW be split so that the total fuel bill is as small as possible? The answer is a beautifully simple rule: keep pushing load to whichever unit can make the **next** megawatt more cheaply, until both make it at the same price.

## The problem

Several generators supply a total load $P_D$. Each has a fuel cost curve $C_i(P_i)$ (Rs/h), usually quadratic: $C_i = a_iP_i^2 + b_iP_i + c_i$. **Economic load dispatch (ELD)** finds the outputs that meet the load at **minimum total cost**.

```definition
**Incremental cost (IC):** the extra cost per hour of producing one more MW: $\lambda_i = \dfrac{dC_i}{dP_i}$ (Rs/MWh). For a quadratic cost: $\lambda_i = 2a_iP_i + b_i$.
```

![Equal incremental cost: one λ line sets both outputs](fig:c-ps10-ic)

## Equal incremental cost rule (losses neglected)

```formula
At minimum total cost, all units run at the **same incremental cost**:
$$\frac{dC_1}{dP_1} = \frac{dC_2}{dP_2} = \cdots = \lambda, \qquad \sum P_i = P_D$$
(within each unit's limits $P_{i,min} \le P_i \le P_{i,max}$; a unit at a limit is fixed there and the rest share the remainder).
```

Why? If one unit had a lower IC, shifting 1 MW to it from a higher-IC unit would cut the total cost; this can go on until the ICs are equal.

```example Two units, 200 MW
:::given
$\lambda_1 = 2.0 + 0.01P_1$, $\lambda_2 = 1.6 + 0.02P_2$; $P_1 + P_2 = 200$ MW.
:::find
$P_1$, $P_2$, λ.
:::step Put $P_2 = 200 - P_1$ into equal IC
$2.0 + 0.01P_1 = 1.6 + 0.02(200 - P_1)$
:::step Right side
$1.6 + 4 - 0.02P_1 = 5.6 - 0.02P_1$
:::step Collect
$0.03P_1 = 3.6$
:::step Solve
$P_1 = 120$ MW, $P_2 = 80$ MW
:::step λ
$2.0 + 1.2 = 3.2$ (check: $1.6 + 1.6 = 3.2$ ✓)
:::answer
**$P_1 = 120$ MW, $P_2 = 80$ MW, λ = 3.2 per MWh.**
```

```example Calculator-free shortcut
:::given
$\lambda_1 = 40 + 0.2P_1$, $\lambda_2 = 32 + 0.4P_2$, load 260 MW.
:::find
$P_1$, $P_2$.
:::step Equal λ with $P_2 = 260 - P_1$
$40 + 0.2P_1 = 32 + 104 - 0.4P_1$
:::step Collect
$0.6P_1 = 96$
:::step Solve
$P_1 = 160$, $P_2 = 100$ MW
:::answer
**160 MW and 100 MW** (λ = 72). Check by option elimination: only one option makes both ICs equal.
```

```remember
- The unit with the **flatter** IC curve (smaller slope) picks up more of any load change.
- Changing a constant term $c_i$ (no-load cost) does not change the dispatch; changing $a_i$ or $b_i$ does.
```

## Including transmission losses

```formula
Losses $P_L = \sum\sum P_iB_{ij}P_j$ (B-coefficients). Then
$$\frac{dC_i}{dP_i}\cdot L_i = \lambda, \qquad L_i = \frac{1}{1 - \partial P_L/\partial P_i}$$
$L_i$ = **penalty factor**: a unit whose output causes more loss is "penalised" and runs less.
```

## Unit commitment (brief)

Deciding **which** units to switch on for each hour (start-up costs, minimum up/down times, spinning reserve) comes before ELD, which shares the load among the committed units.

## How the exam asks it

```remember
- Optimum (no losses): all units at **equal incremental cost** λ, within their limits.
- IC $= dC/dP = 2aP + b$ for $C = aP^2 + bP + c$; the constant $c$ does not affect dispatch.
- With losses: $\lambda = IC_i \times L_i$, penalty factor $L_i = 1/(1 - \partial P_L/\partial P_i)$.
- Unit commitment decides **which** units run; ELD shares the load among them.
```

**Typical GATE-style question:** *"For economic dispatch neglecting losses, the generators must operate at…"* **Equal incremental fuel costs.**
