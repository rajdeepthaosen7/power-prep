## The story of this chapter

Two tailors share an order for 200 shirts. One is quick at first but gets tired and slow as the pile grows. The other starts slower but keeps a steady pace. How should the shirts be split so the whole order costs the least? Not "half each", and not "all to the cheaper one". The smart owner keeps handing the **next** shirt to whoever can do **that next shirt** more cheaply, until both would charge the same for one more.

A power system has exactly this problem every few minutes. Several generators must together supply the load, and each burns fuel at a different rate. **Economic load dispatch (ELD)** finds the split that meets the load at the **least total fuel cost**. The answer is one simple rule, **equal incremental cost**, and in this note we will see why it must be true, not just state it.

## The cost curve and its slope

Each unit has a **fuel cost curve**: rupees per hour of fuel burnt against MW produced. It is usually written as a quadratic:
$$C_i = a_iP_i^2 + b_iP_i + c_i$$
- $c_i$ is the **no-load cost**: the fuel burnt just to keep the unit spinning, even at zero output.
- The curve bends **upward**: each extra MW costs a little more than the last, because at high output the boiler, fans and pumps work harder and lose more.

![The slope of the cost curve is the cost of the next MW, and it rises with output](fig:c-ps10-cost)

What matters for sharing load is not the cost itself but its **slope**: how much the bill goes up if the unit makes one more MW.

```definition
**Incremental cost (IC):** the extra cost per hour of producing one more MW,
$$\lambda_i = \frac{dC_i}{dP_i} = 2a_iP_i + b_i \quad(\text{Rs/MWh})$$
It is a straight line rising with $P_i$, with slope $2a_i$.
```

Notice that $c_i$ has disappeared. The no-load cost is paid anyway once the unit is running, so it cannot affect **how** the load is shared.

## Why the incremental costs must be equal

**The shifting argument.** Suppose unit 1 makes its next MW for Rs 3.0 and unit 2 for Rs 3.6. Take 1 MW away from unit 2 (saving about 3.6) and give it to unit 1 (costing about 3.0). The load is still met, and the bill has dropped by about 0.6 per hour. As long as the two ICs differ, such a shift **always** saves money. The shifting can stop only when nothing more can be saved, and that is when the ICs are **equal**.

Let us watch this happen with real numbers. Two units have $\lambda_1 = 2.0 + 0.01P_1$ and $\lambda_2 = 1.6 + 0.02P_2$, and must share 200 MW. Their running costs (leaving out the no-load parts, which do not change) are $2.0P_1 + 0.005P_1^2$ and $1.6P_2 + 0.01P_2^2$.

![Total cost against the split: the lowest point is where the ICs are equal](fig:c-ps10-total)

- Split 100 / 100: costs $250 + 260 = 510$ per hour. ICs are 3.0 and 3.6, unequal.
- Split 120 / 80: costs $312 + 192 = 504$ per hour. ICs are 3.2 and 3.2, equal.
- Split 140 / 60: costs $378 + 132 = 510$ per hour. ICs are 3.4 and 2.8, unequal the other way.

The bottom of the bowl is exactly where the ICs match.

**The same thing with calculus.** We want to minimise $C_T = \sum C_i$ subject to $\sum P_i = P_D$. Write $P_2 = P_D - P_1$ and set the slope of the total to zero:
$$\frac{dC_T}{dP_1} = \frac{dC_1}{dP_1} + \frac{dC_2}{dP_2}\cdot\frac{dP_2}{dP_1} = \frac{dC_1}{dP_1} - \frac{dC_2}{dP_2} = 0$$
So $dC_1/dP_1 = dC_2/dP_2$. With many units the same result comes out of the Lagrange multiplier method, and the common value is called $\lambda$.

```formula
At minimum total cost (losses neglected), every running unit has the **same incremental cost**:
$$\frac{dC_1}{dP_1} = \frac{dC_2}{dP_2} = \cdots = \lambda, \qquad \sum P_i = P_D$$
within each unit's limits $P_{i,min} \le P_i \le P_{i,max}$.
```

![Equal incremental cost: one λ line sets both outputs](fig:c-ps10-ic)

**What λ means.** λ is the cost of the system's **next** MW of load. In the example, λ = 3.2. If the load rises from 200 to 201 MW and the units are re-shared, the total cost rises from 504.00 to 507.20 per hour: an extra 3.2, exactly λ. That is why λ is also called the **system marginal cost**, and it is the basis of electricity prices in power markets.

```example Worked example 1: two units sharing 200 MW
Two units have $\given{\lambda_1 = 2.0 + 0.01P_1}$ and $\given{\lambda_2 = 1.6 + 0.02P_2}$ (Rs/MWh), and $\given{P_1 + P_2 = 200\ \text{MW}}$. Find $P_1$, $P_2$ and λ.
:::given IC lines; total 200 MW
:::find $P_1$, $P_2$, λ
:::idea Give each next MW to the unit that makes it cheapest. This goes on until both cost the same for one more.
:::step Put $P_2 = 200 - P_1$ into $\fx{\lambda_1 = \lambda_2}$
$2.0 + 0.01P_1 = 1.6 + 0.02(200 - P_1)$
:::step Open the bracket on the right
$1.6 + 4 - 0.02P_1 = 5.6 - 0.02P_1$
:::step Collect the $P_1$ terms
$0.03P_1 = 3.6$
:::step Solve
$P_1 = 120$ MW, $P_2 = 80$ MW
:::step λ from either unit
$2.0 + 1.2 = 3.2$ (check: $1.6 + 1.6 = 3.2$ ✓)
:::answer $\ans{P_1 = 120\ \text{MW},\ P_2 = 80\ \text{MW},\ \lambda = 3.2\ \text{Rs/MWh}}$
:::more **Two shops, prices rising with each kilo sold:** you go to and fro until both ask the same.

**Wrong turns**
- 100 : 100.
- All to unit 2, "as 1.6 < 2.0": at 40 MW it already costs 2.4.
- Average cost instead of incremental.

**What would equal sharing cost more?** From 120/80 to 100/100: ½ · (0.01 + 0.02) · 20² = 6 Rs/h: tiny: near the optimum the curve is flat: so ±5% does not matter; far away it does.

**Check of the direction:** at 100/100: λ₁ = 3.0, λ₂ = 3.6: shift from 2 to 1 ✓.

**Cost function:** C₁ = 2P + 0.005P² + a: IC is its slope: ½ enters: trap when C is given: 0.01P², IC = 0.02P.

**λ = 3.2** is the price of the next MWh: market price.

**Proof** with Lagrange: ∂/∂P(C₁ + C₂ − λ(P₁ + P₂ − 200)) = 0 ✓.
:::remember **Equal IC.** Not equal power.
```

**A formula for λ with many units.** From $\lambda = 2a_iP_i + b_i$, each unit's output is $P_i = (\lambda - b_i)/(2a_i)$. Add them all up and set the total to $P_D$:
$$\sum\frac{\lambda - b_i}{2a_i} = P_D \quad\Rightarrow\quad \lambda = \frac{P_D + \sum b_i/(2a_i)}{\sum 1/(2a_i)}$$
Check with the example: IC slopes 0.01 and 0.02, so $\lambda = (200 + 200 + 80)/(100 + 50) = 480/150 = 3.2$ ✓.

```example Worked example 2: the calculator-free shortcut
$\given{\lambda_1 = 40 + 0.2P_1}$, $\given{\lambda_2 = 32 + 0.4P_2}$, load $\given{260\ \text{MW}}$. Find $P_1$ and $P_2$.
:::given IC lines; total 260 MW
:::find $P_1$, $P_2$
:::idea One equation from equal λ, one from the sum.
:::step Equal λ with $P_2 = 260 - P_1$
$40 + 0.2P_1 = 32 + 104 - 0.4P_1$
:::step Collect
$0.6P_1 = 96$
:::step Solve
$P_1 = 160$ MW, $P_2 = 100$ MW
:::answer $\ans{160\ \text{MW and}\ 100\ \text{MW}\ (\lambda = 72)}$
:::more **Two equations, two unknowns, one minute.**

**Wrong turns**
- Slopes exchanged: the flatter unit must get more.
- Δb = 40 − 32 = +8 for unit 1: the dearer start gets **less**: (−8 + 104)/0.6 = 160 ✓.

**λ:** 40 + 32 = 72; 32 + 40 = 72 ✓ always check: finds all slips.

**λ directly:** λ = (P_D + Σb/c)/(Σ1/c) = (260 + 200 + 80)/(5 + 2.5) = 540/7.5 = 72 ✓: for three or more units the best way: then P_i = (λ − b_i)/c_i.

**For small load:** 40 MW: unit 2 alone would cost 48 at the margin; at P₂ = 20 its price is already 40: from there both share: P₁ = 13.3, P₂ = 26.7, λ = 42.7 ✓.

**Start of unit 1:** only when λ > 40.

**Costs:** ∫IC: C₁ = 40 · 160 + 0.1 · 160² = 8960; C₂ = 5200: Rs/h plus fixed.
:::remember **P₁ = (Δb + c₂P_D)/(c₁ + c₂), with the slopes c.** Check λ.
```

In a multiple-choice question you can often skip the algebra: put each option into both IC formulas, and only the right one makes them equal.

## Who takes a change in load?

When the load rises, λ rises a little, and each unit slides up its own IC line to the new λ. A unit with a **flat** IC line (small slope $2a_i$) must move a long way along the P axis to rise by the same amount of λ, so it picks up **more** of the change.

![When λ rises, the unit with the flatter IC line moves further](fig:c-ps10-share)

From $\Delta P_i = \Delta\lambda/(2a_i)$, each unit's share is in proportion to $1/(\text{its IC slope})$.

```example Worked example 3: load rises from 200 to 230 MW
Same two units: IC slopes $\given{0.01}$ and $\given{0.02}$. The load rises by $\given{30\ \text{MW}}$. How is the extra 30 MW shared?
:::given $\Delta P_D = 30$ MW
:::find $\Delta P_1$, $\Delta P_2$
:::idea The flatter unit takes more of the extra, as its price rises slower.
:::step $\fx{\Delta P_i = \Delta\lambda / \text{slope}_i}$, add them up
$\Delta\lambda(100 + 50) = 30$
:::step Solve
$\Delta\lambda = 0.2$, so λ goes 3.2 → 3.4
:::step Shares
$\Delta P_1 = 0.2 \div 0.01 = 20$ MW; $\Delta P_2 = 0.2 \div 0.02 = 10$ MW
:::answer $\ans{\text{unit 1 takes 20 MW, unit 2 takes 10 MW}}$
:::more **The gentle slope takes the extra crowd.**

**Wrong turns**
- 15 each.
- 10 and 20: turned round.
- In the ratio of present loads: 18 : 12.

**Like parallel resistors:** current goes as 1/R; λ as the voltage: P_i = Δλ/c_i ✓ the same picture: Δλ = 30/(100 + 50).

**Participation factors:** ⅔ and ⅓: control rooms use them each few seconds.

**And governors?** Droop shares in the same way: ΔP ∝ 1/R: but there the frequency plays the part of λ.

**Cost of the extra 30 MW:** mean λ 3.3 × 30 = 99 Rs/h.

**If unit 1 has only 10 MW left:** it takes 10, unit 2 the other 20: λ₂ = 3.6: next example.

**Test:** 140/90: λ₁ = 3.4, λ₂ = 3.4 ✓.
:::remember **Shares go as 1/slope.**
```

## When a unit hits its limit

Every unit has a minimum and a maximum output. If equal IC asks a unit for more than its maximum, it simply runs **at** its maximum, and the others share the rest at a common λ among themselves.

```example Worked example 4: a unit at its maximum
Same two units and 200 MW load, but unit 1 can give at most $\given{110\ \text{MW}}$. Find the dispatch.
:::given $P_{1,max} = 110$ MW
:::find $P_1$, $P_2$ and the ICs
:::idea The cheap unit is full. It stays at its limit and the other takes the rest.
:::step Equal IC wants $P_1 = 120$ MW
above the 110 MW limit, so fix $P_1 = 110$ MW
:::step Unit 2 takes the rest
$P_2 = 200 - 110 = 90$ MW
:::step ICs now
$\lambda_1 = 2.0 + 1.1 = 3.1;\ \lambda_2 = 1.6 + 1.8 = 3.4$
:::answer $\ans{P_1 = 110,\ P_2 = 90\ \text{MW; the ICs are no longer equal}}$
:::more **The best player may play only half the match.**

**Wrong turns**
- 120/80 kept.
- Load reduced.
- λ of the system 3.1: it is 3.4: the next MW comes from unit 2 ✓.

**Rule (Kuhn-Tucker):** at upper limit: IC_i ≤ λ ✓ (3.1 < 3.4): would like more; at lower limit: IC_i ≥ λ. If the inequality is the wrong way, the unit must be freed again.

**Extra cost through the limit:** ½ · 0.03 · 10² = 1.5 Rs/h.

**Value of one more MW of capacity:** 0.3 Rs/MWh: "shadow price".

**Several units:** fix the worst offender, solve the others for the rest, check again.

**Lower limits** matter too: a coal unit cannot go below 40 to 55%.

**GATE:** often P_max is slipped into the text and forgotten: after each solution compare with the limits.
:::remember **At a limit: fix it, solve for the others.**
```

The ICs are not equal here, and that is fine: unit 1 would gladly make more for 3.1, but it cannot. The equal-IC rule applies only among units that are **free to move**.

```remember
- The unit with the **flatter** IC line picks up more of any load change.
- Changing the constant $c_i$ (no-load cost) does **not** change the dispatch; changing $a_i$ or $b_i$ does.
- A unit at a limit is fixed there; the others share the remainder at equal IC.
```

## Including transmission losses: the penalty factor

So far a MW made anywhere was a MW delivered. Now suppose plant 2 is far from the load, so part of every extra MW it makes is lost as heat in the long line. What we pay for is a **delivered** MW, not a generated one.

![A distant plant must make more than 1 MW to deliver 1 MW](fig:c-ps10-penalty)

Power delivered = $\sum P_i - P_L$. If plant $i$ makes one more MW, the losses go up by $\partial P_L/\partial P_i$, so the extra power that actually arrives is
$$\frac{d(\text{delivered})}{dP_i} = 1 - \frac{\partial P_L}{\partial P_i}$$
To deliver 1 MW, plant $i$ must make $1/(1 - \partial P_L/\partial P_i)$ MW. That number is the **penalty factor** $L_i$, and the cost of a delivered MW from plant $i$ is $IC_i \times L_i$. The shifting argument now applies to **delivered** cost:

```formula
Losses are written with B-coefficients: $P_L = \sum_i\sum_j P_iB_{ij}P_j$. At minimum cost:
$$IC_i\times L_i = \lambda, \qquad L_i = \frac{1}{1 - \partial P_L/\partial P_i}$$
A unit whose output causes more loss has $L_i > 1$, so it is "penalised" and runs at a **lower** IC than the others.
```

```example Worked example 5: dispatch with losses
Plant 1 is beside the load and causes no loss. Plant 2 is far away, with $\given{P_L = 0.001P_2^2}$ MW. $\given{IC_1 = 0.02P_1 + 16}$, $\given{IC_2 = 0.04P_2 + 20}$ (Rs/MWh). The system λ is $\given{26\ \text{Rs/MWh}}$. Find $P_1$, $P_2$, the losses and the load.
:::given $\partial P_L/\partial P_1 = 0$; $\partial P_L/\partial P_2 = 0.002P_2$
:::find $P_1$, $P_2$, $P_L$, $P_D$
:::idea A far plant loses part on the way, so its MW is really dearer. The penalty factor says how much.
:::step Plant 1: $L_1 = 1$, so $IC_1 = 26$
$0.02P_1 = 10$, so $P_1 = 500$ MW
:::step Plant 2: $\fx{IC_2 \times L_2 = \lambda}$
$(0.04P_2 + 20) = 26(1 - 0.002P_2)$
:::step Collect
$0.04P_2 + 0.052P_2 = 26 - 20$, so $0.092P_2 = 6$
:::step Solve
$P_2 = 65.2$ MW
:::step Losses $0.001P_2^2$
$0.001 \times 65.2^2 = 4.25$ MW
:::step Load = generation − losses
$500 + 65.2 - 4.25 = 561$ MW
:::step Check: $L_2 = 1/(1 - 0.130)$, $IC_2 = 22.6$
$22.6 \times 1.15 = 26.0$ ✓
:::answer $\ans{P_1 = 500,\ P_2 = 65.2,\ P_L = 4.25,\ P_D \approx 561\ \text{MW}}$
:::more **Milk from a far farm:** some is spilled on the way: so each litre that arrives costs more.

**Wrong turns**
- Derivative 0.001P₂: it is 0.002P₂.
- P₂ = 6/0.04 = 150: loss ignored.
- Load = 565.

**How much is the far one punished?** 150 → 65 MW: a big step, though the losses are only 0.75% of the total: since the **incremental** loss is 13%: derivative counts, not average.

**Losses always ½ of incremental × P** for squares ✓ 0.13 · 65.2/2 = 4.25.

**General loss formula:** B-coefficients: P_L = ΣΣP_iB_ijP_j.

**Plant beside the load:** L = 1 ✓; a plant whose generation reduces losses (at the end of a weak line) has L < 1: gets preferred.

**In the market:** λ differs from node to node: "locational price".

**If λ were 25:** P₁ = 450, P₂ = 5/0.09 = 55.6.
:::remember **IC·L = λ, L = 1/(1 − ∂P_L/∂P).**
```

Plant 2 runs at an IC of only 22.6 while plant 1 runs at 26. Without the penalty, plant 2 would look cheaper and be pushed harder, but much of its extra output would be lost on the way.

## Unit commitment: which units to switch on
<!-- gate: skip -->

ELD shares the load among units that are **already running**. A step before it decides **which** units to run in each hour: **unit commitment**. Why not just keep every unit on? Because each running unit burns its no-load cost $c_i$ even at low output. At night, when the load is low, it is cheaper to switch some units off. But a unit cannot be switched on and off freely: starting a cold boiler costs fuel and hours, and units have minimum up and down times.

![On an example day, more units are switched on as the load rises](fig:c-ps10-uc)

The committed capacity must also stay **above** the load by a margin, the **spinning reserve**, so that if one unit trips, the others can pick up its load at once.

```watchout
- Equal IC holds only among units that are **not at a limit**.
- The no-load cost $c_i$ does not change the dispatch, but it **does** matter for unit commitment (whether to run the unit at all).
- With losses, the units do **not** have equal ICs; they have equal $IC \times L$.
- The penalty factor is $1/(1 - \partial P_L/\partial P_i)$, not $1 + \partial P_L/\partial P_i$ (the two are close only when losses are small).
```

## The reason behind each result

- IC = slope of the cost curve: it is the cost of the next MW, which is what matters when deciding where the next MW comes from.
- Equal IC: while ICs differ, moving load from the dearer to the cheaper unit always saves money.
- λ = cost of the next MW of load, because at the optimum every unit makes that MW at λ.
- No-load cost does not affect dispatch: it is paid whatever the split.
- Flatter IC takes more change: it must move further along P to reach the new λ.
- Penalty factor: a far plant must make $1/(1 - \partial P_L/\partial P_i)$ MW to deliver 1 MW.
- Unit commitment first: no-load and start-up costs decide whether a unit should run at all.

## How the exam asks it

```remember
- Optimum (no losses): all units at **equal incremental cost** λ, within their limits.
- IC $= dC/dP = 2aP + b$ for $C = aP^2 + bP + c$; the constant $c$ does not affect dispatch.
- With losses: $\lambda = IC_i \times L_i$, penalty factor $L_i = 1/(1 - \partial P_L/\partial P_i)$.
- Unit commitment decides **which** units run; ELD shares the load among them.
```

**Typical GATE-style question:** *"For economic dispatch neglecting losses, the generators must operate at…"* **Equal incremental fuel costs.**
