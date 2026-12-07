## The two kinds of loss

A transformer has no moving parts, so no friction or windage loss. It has only:

```formula
| Loss | Where | Depends on | Found by |
|---|---|---|---|
| **Iron (core) loss** $P_i$ = hysteresis + eddy current | core | voltage and frequency; **constant** with load | OC test |
| **Copper loss** $P_{cu}$ = $I_1^2R_1 + I_2^2R_2$ | windings | **(load current)²** | SC test |
```

```formula
$$\text{Hysteresis loss } P_h = k_hfB_m^{1.6}, \qquad \text{Eddy loss } P_e = k_ef^2B_m^2t^2 \ (t = \text{lamination thickness})$$
At a fraction $x$ of full load: $P_{cu} = x^2P_{cu,FL}$.
```

```example Losses at half load
:::given
Full-load copper loss 1000 W; iron loss 500 W.
:::find
Copper and iron losses at 50 % load.
:::step Copper: $1000\times0.5^2$
$250$ W
:::step Iron: unchanged
$500$ W
:::answer
250 W and 500 W. At no load the total loss is the iron loss alone.
```

## Efficiency

```formula
$$\eta = \frac{\text{output}}{\text{output} + \text{losses}} = \frac{xS\cos\phi}{xS\cos\phi + P_i + x^2P_{cu,FL}}$$
$S$ = rating (VA), $x$ = fraction of full load, $\cos\phi$ = load pf.
```

Transformers are very efficient: 95–99 %.

## Condition for maximum efficiency

Divide top and bottom by $x$: the losses per unit output are $\dfrac{P_i}{x} + xP_{cu,FL}$. This is smallest when the two parts are equal:

```formula
$$\eta_{max}\ \text{when}\ \ x^2P_{cu,FL} = P_i \quad\Longleftrightarrow\quad \textbf{copper loss = iron loss}$$
$$x = \sqrt{\frac{P_i}{P_{cu,FL}}}$$
```

```example Load for maximum efficiency
:::given
500 kVA; iron loss 500 W; full-load copper loss 2000 W.
:::find
Load at maximum efficiency.
:::step $x = \sqrt{500/2000}$
$\sqrt{0.25} = 0.5$
:::step Load
$0.5\times500 = 250$ kVA
:::answer
250 kVA.
```

```example From OC and SC tests
:::given
No-load loss 64 W; SC test at 90 % current gives 81 W.
:::find
Current at maximum efficiency.
:::step Full-load copper loss $81/0.81$
$100$ W
:::step $x = \sqrt{64/100}$
$0.8$
:::answer
80 % of rated current.
```

```remember
- If the efficiency is the **same** at two loads $x_1$ and $x_2$, the maximum is at $x = \sqrt{x_1x_2}$. Same at full and half load → max at 0.707 → $P_i = 0.5P_{cu,FL}$, so at full load copper loss is **more** than iron loss.
- Maximum efficiency does not depend on pf (pf only changes the output); the value of $\eta$ is higher at unity pf.
```

## All-day efficiency

A **distribution transformer** is energised all 24 hours, but fully loaded only for a few. Its iron loss runs all day, while copper loss depends on the load.

```formula
$$\eta_{all\text{-}day} = \frac{\text{energy output in 24 h (kWh)}}{\text{energy output} + \text{energy losses in 24 h}}$$
```

```remember
- Distribution transformers are designed with **low iron loss** (maximum efficiency at a lower load, about 50–70 %).
- Power transformers (always near full load in a station) are designed for maximum efficiency near full load.
```

## Quick revision

```remember
- Iron loss constant; copper loss ∝ load².
- $\eta_{max}$ when copper loss = iron loss; $x = \sqrt{P_i/P_{cu,FL}}$.
- Same η at $x_1$ and $x_2$ → $x_{max} = \sqrt{x_1x_2}$.
- All-day efficiency matters for distribution transformers.
```

```watchout
- Remember the square root in $x$.
- Copper loss at half load is one quarter, not one half.
```
