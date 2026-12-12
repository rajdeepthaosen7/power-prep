## One winding instead of two

In an ordinary (two-winding) transformer, all the power passes from primary to secondary **through the core**, by induction. Now suppose you only want to change 230 V to 200 V, a small change. Is it really necessary to build two full windings?

No. Take **one** winding and put a **tap** on it. Feed the whole winding from the supply, and take the output from the tap. Part of the winding is now shared by both input and output. This is an **autotransformer**.

![The autotransformer: one tapped winding](fig:em4-auto)

```definition
**Autotransformer:** a transformer with **one** winding, part of which is **common** to both primary and secondary. Primary and secondary are connected **electrically** as well as magnetically.
- **Series part:** the part of the winding between input and output terminals.
- **Common part:** the part shared by input and output.
```

## Where does the saving come from?

Look at panel (a). In a step-down autotransformer the input current $I_1$ flows down the series part. At the tap, the output current $I_2$ leaves. In the common part, the input and output currents flow in **opposite** directions, so only their **difference** $I_2 - I_1$ flows there. For a ratio close to 1, $I_1$ and $I_2$ are close, so the common part carries a **small** current and can use **thin** wire.

There is a neater way to see it (panel b). Of the output power $S$:

- a part $kS$ flows **straight through the copper** from input to output, by **conduction**;
- only the rest, $(1 - k)S$, is **transformed** by induction through the core.

Here $k = V_{low}/V_{high}$. The core and copper only have to handle the transformed part. When $k$ is close to 1, that part is tiny.

```formula
$$k = \frac{V_{low}}{V_{high}}\quad(k < 1)$$
$$\text{Power transformed (inductively)} = (1 - k)\,S\qquad\text{Power conducted} = k\,S$$
$$\frac{\text{Copper in autotransformer}}{\text{Copper in two-winding transformer}} = 1 - k\qquad\text{Saving} = k \times (\text{copper of two-winding})$$
```

```example Worked example 1: copper saving
An autotransformer steps $\given{230\ \text{V}}$ down to $\given{200\ \text{V}}$. What fraction of copper does it save compared with a two-winding transformer?
:::given $V_{high} = 230$ V, $V_{low} = 200$ V
:::find copper saving
:::step $\fx{k = V_{low}/V_{high}}$
$200 \div 230 = 0.87$
:::step Saving equals $k$.
$0.87 = 87\ \%$
:::answer $\ans{87\ \%\ \text{saving}}$. Only 13 % of the copper is needed, because the two voltages are close.
```

```remember
The saving is **large when the ratio is close to 1** and small when the ratio is large. A 2:1 autotransformer saves 50 %; a 10:1 saves only 10 %. So autotransformers are used where the two voltages are **close**.
```

## A two-winding transformer reconnected as an autotransformer

This is the most asked numerical. Take a two-winding transformer and join its two windings **in series** (additive polarity). Each winding must still carry no more than its **own rated current** and see no more than its **own rated voltage**.

![A 15 kVA two-winding transformer reconnected as an autotransformer](fig:em4-auto-reconnect)

**The method:**

1. Find each winding's rated current: $I = S/V$ for that winding.
2. Decide which winding is **common** (across the input or output with the lower voltage) and which is in **series**.
3. The **series** winding carries the **line current** of the high-voltage side.
4. Auto rating = (high-side voltage) × (series winding current).

```example Worked example 2: 15 kVA, 1100/220 V as a 1.32/1.1 kV autotransformer (APSC-type)
A $\given{15\ \text{kVA}}$, $\given{1100/220\ \text{V}}$ two-winding transformer is reconnected as a $\given{1.32\ \text{kV}/1.1\ \text{kV}}$ autotransformer. Find its kVA rating.
:::given $S = 15$ kVA, windings 1100 V and 220 V
:::find auto rating
:::step The 1100 V winding is across the 1.1 kV side (common). The 220 V winding is added in series.
$1100 + 220 = 1320$ V ✓
:::step Rated current of the 220 V winding. $\fx{I = S/V}$
$15{,}000 \div 220 = 68.18$ A
:::step The series winding carries the 1320 V side line current. $\fx{S_{auto} = V_{high} \times I_{series}}$
$1320 \times 68.18 = 90{,}000$ VA
:::answer $\ans{90\ \text{kVA}}$: **six times** the two-winding rating. Only 15 kVA is transformed; 75 kVA is conducted.
```

```example Worked example 3: 2200 V up to 2420 V (APSC-type)
A $\given{22\ \text{kVA}}$, $\given{2200/220\ \text{V}}$ transformer is connected as an autotransformer to give $\given{2420\ \text{V}}$ from a 2200 V supply. Find its maximum kVA.
:::given $S = 22$ kVA, windings 2200 V and 220 V, output 2420 V
:::find auto rating
:::step Series winding = 220 V winding. Its rated current.
$22{,}000 \div 220 = 100$ A
:::step Output (2420 V) line current = series winding current.
$100$ A
:::step $\fx{S_{auto} = V_{out} \times I_{series}}$
$2420 \times 100 = 242{,}000$ VA
:::answer $\ans{242\ \text{kVA}}$ (eleven times the two-winding rating)
```

```formula
**Shortcut:** when the LV winding is the series winding,
$$S_{auto} = S_{2w} \times \frac{V_{high}}{V_{series\ winding}}$$
e.g. $15 \times 1320/220 = 90$ kVA; $22 \times 2420/220 = 242$ kVA.
```

```watchout
If the **HV** winding is used as the series winding instead (e.g. 2200 V + 220 V with the 220 V winding common), the gain is small: $S = 22 \times 2420/2200 = 24.2$ kVA. Always check which winding carries the output line current.
```

## Disadvantages

```remember
- **No electrical isolation.** If the common part breaks open, the **full primary voltage** appears across the secondary. Dangerous when the ratio is large, so autotransformers are not used where a big step-down is needed (e.g. 11 kV to 230 V).
- **Lower impedance** (less leakage) → **larger short-circuit currents**.
- A fault or surge on the HV side passes straight to the LV side.
```

## Advantages and uses

```remember
- Less copper, smaller core, **lower losses**, **higher efficiency**, **better regulation** (smaller drops), lower cost, for ratios near 1.
- **Uses:**
  - interconnecting grids of close voltages, e.g. **220 kV / 400 kV** (interconnecting transformers);
  - **autotransformer starters** for induction and synchronous motors;
  - **variac** (continuously variable AC supply) in laboratories;
  - boosting the voltage at the end of a long feeder.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Autotransformer: **one winding**, primary and secondary connected **electrically** and magnetically.
- Power conducted $= kS$; transformed $= (1 - k)S$; copper saving $= k$.
- Saving is greatest when the ratio is **close to 1**.
- Two-winding reconnected as auto: rating $= V_{high} \times$ (series winding rated current).
- Main drawback: **no isolation**.
- Uses: grid interconnection (220/400 kV), motor starting, variac.
```

```watchout
- $k$ is always the **smaller** voltage over the **larger**.
- The series winding's current, not the common winding's, sets the auto rating.
```
