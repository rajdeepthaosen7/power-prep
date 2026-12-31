## One winding instead of two

In an ordinary (two-winding) transformer, all the power passes from primary to secondary **through the core**, by induction. Now suppose you only want to change 230 V to 200 V, a small change. Is it really necessary to build two full windings?

No. Take **one** winding and put a **tap** on it. Feed the whole winding from the supply, and take the output from the tap. Part of the winding is now shared by both input and output. This is an **autotransformer**.

![The autotransformer: one tapped winding (a), and how its output power splits into a conducted part and a transformed part (b)](fig:em4-auto)

```definition
**Autotransformer:** a transformer with **one** winding, part of which is **common** to both primary and secondary. Primary and secondary are connected **electrically** as well as magnetically.
- **Series part:** the part of the winding between input and output terminals.
- **Common part:** the part shared by input and output.
- **Ratio** $k = \dfrac{V_{low}}{V_{high}}$ (no unit, always less than 1). For example, 200 V from 250 V gives $k = 0.8$.
```

A bicycle gear is a good picture. A big gear change needs a big chain wheel; a small change needs only a small step. An autotransformer is built for the **step**, not for the whole voltage.

## How the currents flow in the winding

Take a step-down autotransformer (panel a). The whole winding has $N_1$ turns and the supply $V_1$ is across all of it. The tap is $N_2$ turns from the bottom, and the output $V_2$ is taken across those $N_2$ turns.

**Voltages.** Every turn of the winding carries the same flux, so every turn has the same voltage (the same "volts per turn"). The output is across $N_2$ of the $N_1$ turns, so
$$\frac{V_2}{V_1} = \frac{N_2}{N_1} = k$$
exactly as in a two-winding transformer.

**Currents.** The input current $I_1$ flows down through the series part. At the tap, the load takes its current $I_2$. Kirchhoff's current law at the tap: what comes in ($I_1$ from above, plus whatever comes up through the common part) must equal what goes out ($I_2$ to the load). So the common part carries
$$I_{common} = I_2 - I_1\quad\text{(flowing up, towards the tap)}$$

**Ampere-turn balance.** As in any good transformer, the core needs almost no magnetising current, so the ampere-turns of the two parts must cancel. The series part has $(N_1 - N_2)$ turns carrying $I_1$; the common part has $N_2$ turns carrying $(I_2 - I_1)$ the other way:
$$(N_1 - N_2)\,I_1 = N_2\,(I_2 - I_1)$$
Multiply out: $N_1I_1 - N_2I_1 = N_2I_2 - N_2I_1$. The $N_2I_1$ terms cancel, leaving
$$N_1I_1 = N_2I_2\qquad\Rightarrow\qquad \frac{I_1}{I_2} = \frac{N_2}{N_1} = k$$

So the currents also behave exactly as in a two-winding transformer. The only new thing is the common part, which carries the **difference** of the two currents. When $k$ is close to 1, $I_1$ and $I_2$ are close, and that difference is **small**.

```formula
$$\frac{V_2}{V_1} = \frac{I_1}{I_2} = \frac{N_2}{N_1} = k$$
Series part carries $I_1$; common part carries $I_2 - I_1 = I_2(1 - k)$.
```

```example Worked example 1: the currents in each part
An autotransformer gives $\given{200\ \text{V}}$ from a $\given{250\ \text{V}}$ supply and feeds a $\given{2.5\ \text{kVA}}$ load. Find the current in the series part and in the common part.
:::given $V_1 = 250$ V, $V_2 = 200$ V, $S = 2.5$ kVA (ideal)
:::find $I_1$, $I_{common}$
:::idea One winding serves both sides. The common part only carries what the load needs beyond the input.
:::step Output current. $\fx{I_2 = S/V_2}$
$2500 \div 200 = 12.5$ A
:::step Input current. $\fx{I_1 = S/V_1}$
$2500 \div 250 = 10$ A
:::step Series part carries $I_1$.
$10$ A
:::step Common part carries the difference.
$12.5 - 10 = 2.5$ A
:::answer Series part $\ans{10\ \text{A}}$; common part only $\ans{2.5\ \text{A}}$. A two-winding transformer would need a full 12.5 A secondary.
:::more **A staircase used by both floors:** only the difference of the crowds walks in the lower part.

**Wrong turns**
- 22.5: added.
- Common 12.5.
- S/50 = 50 A.

**Direction:** the common part's current flows **against** the input: it helps to feed the load ✓.

**Ampere-turns:** series 50 V-part × 10 A = 500; common 200 × 2.5 = 500 ✓ balance.

**So the transformed part** is 500 VA = 20% ✓ (1 − k).

**Compare a potential divider** (resistors): it would waste 500 W.

**Danger:** if the common part breaks, the load gets the full 250 V; and no isolation: at 11 kV/230 V an autotransformer would be deadly: only for near voltages.

**Step-up 200 → 250:** the same currents, reversed.

**Variac:** sliding contact: k from 0 to 1.17.
:::remember **Common = I₂ − I₁.**
```

## Where does the saving come from?

The amount of copper in a winding is its **length** times its **cross-section**. The length goes with the number of **turns**. The cross-section is chosen for the **current** it must carry (a fixed current density). So

$$\text{copper in a winding} \;\text{grows as}\; (\text{turns}) \times (\text{current})$$

![Copper of a two-winding transformer and of an autotransformer doing the same job, drawn as bars (length = turns, thickness = current)](fig:em4-auto-copper)

**Two-winding transformer:** copper grows as $N_1I_1 + N_2I_2$. Since $N_2I_2 = N_1I_1$, this is $2N_1I_1$.

**Autotransformer:** copper grows as
$$(N_1 - N_2)I_1 + N_2(I_2 - I_1)$$
Open the brackets: $N_1I_1 - N_2I_1 + N_2I_2 - N_2I_1 = N_1I_1 + N_2I_2 - 2N_2I_1$.
Use $N_2I_2 = N_1I_1$ again: $= 2N_1I_1 - 2N_2I_1 = 2N_1I_1\left(1 - \dfrac{N_2}{N_1}\right) = 2N_1I_1(1 - k)$.

Divide one by the other:
$$\frac{\text{copper in auto}}{\text{copper in two-winding}} = \frac{2N_1I_1(1 - k)}{2N_1I_1} = 1 - k$$

The figure shows it for 250 V to 200 V ($k = 0.8$): 2000 "turn-amperes" of copper become 400, which is $1 - 0.8 = 0.2$ of the original.

```formula
$$k = \frac{V_{low}}{V_{high}}\quad(k < 1)$$
$$\text{Power transformed (inductively)} = (1 - k)\,S\qquad\text{Power conducted} = k\,S$$
$$\frac{\text{Copper in autotransformer}}{\text{Copper in two-winding transformer}} = 1 - k\qquad\text{Saving} = k \times (\text{copper of two-winding})$$
```

(The power split in the middle line is derived in the next section.)

```example Worked example 2: copper saving
An autotransformer steps $\given{230\ \text{V}}$ down to $\given{200\ \text{V}}$. What fraction of copper does it save compared with a two-winding transformer?
:::given $V_{high} = 230$ V, $V_{low} = 200$ V
:::find copper saving
:::idea The nearer the two voltages, the less has to be transformed and the less copper is needed.
:::step $\fx{k = V_{low}/V_{high}}$
$200 \div 230 = 0.87$
:::step Saving equals $k$.
$0.87 = 87\ \%$
:::answer $\ans{87\ \%\ \text{saving}}$. Only 13 % of the copper is needed, because the two voltages are close.
:::more **If the step is low, a small stone is enough.**

**Wrong turns**
- 13%.
- 30/200.
- 200/230 for step-up turned: always low/high ✓.

**Why the fraction k?** Copper ∝ turns × current: series (230 − 200)·I₁, common 200·(I₂ − I₁): each (1 − k) of the two-winding's: ✓.

**Table**

| ratio | saving |
|---|---|
| 1.1 : 1 | 91% |
| 2 : 1 | 50% |
| 10 : 1 | 10% |

So beyond 2 or 3 : 1 it is hardly worth it: isolation counts more.

**Also smaller:** iron, losses, leakage reactance (× (1 − k)): so better regulation, but larger short-circuit currents: a disadvantage asked in theory.

**Where?** 400/220 kV grid transformers (k = 0.55), starters, 110/230 V travel adapters, voltage stabilisers at home.
:::remember **Saving = V_low/V_high.**
```

```remember
The saving is **large when the ratio is close to 1** and small when the ratio is large. A 2:1 autotransformer saves 50 %; a 10:1 saves only 10 %. So autotransformers are used where the two voltages are **close**.
```

### Power conducted and power transformed

Where does the output power $S = V_2I_2$ come from? Look at it in two ways.

**What the iron must handle.** Only the voltage across a part, times the current in that part, is real transformer work. The series part has $(V_1 - V_2)$ across it and carries $I_1$:
$$S_{transformed} = (V_1 - V_2)\,I_1 = V_1I_1\left(1 - \frac{V_2}{V_1}\right) = S(1 - k)$$
Check with the common part: it has $V_2$ across it and carries $(I_2 - I_1)$:
$$V_2(I_2 - I_1) = V_2I_2\left(1 - \frac{I_1}{I_2}\right) = S(1 - k)$$
Both parts give the same answer, as they must: one part hands this power to the other through the core.

**What goes straight through.** The rest, $S - S(1 - k) = kS$, is never transformed at all. It is the input current $I_1$ walking straight through the copper into the load at the output voltage: $V_2I_1 = V_2 \times kI_2 = kS$. It is **conducted**, like water flowing straight through a pipe, not pumped.

So the core and windings need only be built for $(1 - k)S$. When $k$ is close to 1, that is a small fraction of the output.

```example Worked example 3: conducted and transformed power
A $\given{500\ \text{V}}$ to $\given{400\ \text{V}}$ autotransformer supplies $\given{40\ \text{kVA}}$. How much power is transformed and how much is conducted?
:::given $V_1 = 500$ V, $V_2 = 400$ V, $S = 40$ kVA
:::find $S_{transformed}$, $S_{conducted}$
:::idea Most of the power walks straight through by wire; only the rest goes over the iron.
:::step $\fx{k = V_{low}/V_{high}}$
$400 \div 500 = 0.8$
:::step Transformed. $\fx{(1 - k)S}$
$0.2 \times 40 = 8$ kVA
:::step Conducted. $\fx{kS}$
$0.8 \times 40 = 32$ kVA
:::step Check from the series part: $I_1 = 40000/500$, then $(V_1 - V_2)I_1$.
$40000 \div 500 = 80$ A
$100 \times 80 = 8000$ VA ✓
:::answer $\ans{8\ \text{kVA transformed},\ 32\ \text{kVA conducted}}$. A two-winding transformer of only 8 kVA has enough iron and copper for this job.
:::more **Of 40 travellers 32 walk through the open door, only 8 need the ferry.**

**Wrong turns**
- 32 transformed.
- 40 × 400/500 as "output".
- 20% of 500.

**Nameplate thinking:** windings 100 V/80 A and 400 V/20 A: 8 kVA two-winding ✓.

**Conducted** = V₂ × I₁ = 400 × 80 = 32 ✓; transformed = V₂ × (I₂ − I₁) = 400 × 20 = 8 ✓: two formulas that say what they mean.

**If one wants galvanic isolation:** full 40 kVA iron.

**For step-up** the same with low = input.

**Growth:** at 500 to 490 V: only 0.8 kVA for 40 kVA load: a voltage stabiliser for ±10% needs just a tenth of the load's size: economical!

**Loss:** 8 kVA unit with 97%: 240 W: on 40 kVA: 99.4% ✓ example 7.
:::remember **Transformed (1 − k), conducted k.**
```

## A two-winding transformer reconnected as an autotransformer

This is the most asked numerical. Take a two-winding transformer and join its two windings **in series** (additive polarity). Each winding must still carry no more than its **own rated current** and see no more than its **own rated voltage**.

![A 20 kVA, 1000/250 V two-winding transformer reconnected as a 1250/1000 V autotransformer](fig:em4-auto-reconnect)

Why does the rating jump? The power **transformed** is the power of each winding at its rated voltage and current, which is exactly the old two-winding rating $S_{2w}$. From the last section, transformed power $= (1 - k) \times$ output. So
$$S_{auto} = \frac{S_{2w}}{1 - k}$$
For a ratio close to 1, $(1 - k)$ is small and the rating becomes many times larger. The extra power is the **conducted** part, which costs nothing extra in the windings.

**The method:**

1. Find each winding's rated current: $I = S/V$ for that winding.
2. Decide which winding is **common** (across the input or output with the lower voltage) and which is in **series**.
3. The **series** winding carries the **line current** of the high-voltage side.
4. Auto rating = (high-side voltage) × (series winding current).

```example Worked example 4: 20 kVA, 1000/250 V as a 1250/1000 V autotransformer
A $\given{20\ \text{kVA}}$, $\given{1000/250\ \text{V}}$ two-winding transformer is reconnected as a $\given{1250\ \text{V}/1000\ \text{V}}$ autotransformer. Find its kVA rating.
:::given $S = 20$ kVA, windings 1000 V and 250 V
:::find auto rating
:::idea The same two windings, put on top of each other. The 250 V winding carries 80 A, now at 1250 V.
:::step The 1000 V winding is across the 1000 V side (common). The 250 V winding is added in series.
$1000 + 250 = 1250$ V ✓
:::step Rated current of the 250 V winding. $\fx{I = S/V}$
$20{,}000 \div 250 = 80$ A
:::step The series winding carries the 1250 V side line current. $\fx{S_{auto} = V_{high} \times I_{series}}$
$1250 \times 80 = 100{,}000$ VA
:::step Check the common winding: the 1000 V side line current, minus 80 A, must not exceed its own rating.
$100000 \div 1000 = 100$ A; $\ 100 - 80 = 20$ A
$20000 \div 1000 = 20$ A rated ✓
:::answer $\ans{100\ \text{kVA}}$: **five times** the two-winding rating. Only 20 kVA is transformed; 80 kVA is conducted. Check with $S_{2w}/(1 - k)$: $k = 1000/1250 = 0.8$, so $20/0.2 = 100$ ✓.
:::more **The same two bricks, stacked instead of side by side:** a taller wall.

**Wrong turns**
- 25 kVA: 1250 × 20 A: current of the wrong winding.
- 20 × 1250/1000.
- Order of windings: with the 1000 V in series: 1250/250 V: 1250 × 20 = 25 kVA: another possible connection ✓: read the wanted voltages.

**Other connections** of this transformer: 1250/1000: 100 kVA; 1250/250: 25; subtractive 1000/750: 750 V × 80 A = 60 kVA, output 60 A at 1000 V, the 1000 V winding carries 20 A.

**Insulation:** the 250 V winding now stands at 1000 to 1250 V above earth: an ordinary transformer may not bear it: practical limit.

**Formula:** S_auto = S·(high)/(high − low) = 20 × 5 ✓.

**Short-circuit %Z:** 5% becomes 1% on the new rating.
:::remember **S_auto = V_high × I of the series winding.**
```

```example Worked example 5: 2400 V up to 2640 V
A $\given{12\ \text{kVA}}$, $\given{2400/240\ \text{V}}$ transformer is connected as an autotransformer to give $\given{2640\ \text{V}}$ from a 2400 V supply. Find its maximum kVA.
:::given $S = 12$ kVA, windings 2400 V and 240 V, output 2640 V
:::find auto rating
:::idea The small winding stands in the output line. Its rated current now flows at the full output voltage.
:::step Series winding = 240 V winding. Its rated current.
$12{,}000 \div 240 = 50$ A
:::step Output (2640 V) line current = series winding current.
$50$ A
:::step $\fx{S_{auto} = V_{out} \times I_{series}}$
$2640 \times 50 = 132{,}000$ VA
:::answer $\ans{132\ \text{kVA}}$ (eleven times the two-winding rating, since $1 - k = 240/2640 = 1/11$)
:::more **A booster:** ten per cent more voltage from a small helper.

**Wrong turns**
- 2400 × 50 = 120: input voltage with series current: input current is 55 A: 2400 × 55 = 132 ✓.
- 13.2.
- 5 A used.

**Currents:** output 50, input 55, common 5 A ✓ = 12,000/2400.

**Conducted** 120, transformed 12 ✓.

**Bucking instead** (2160 V output): series winding reversed: 2160 × 50 = 108 kVA, input 2400 × 45 = 108 ✓: factor 9.

**Practice:** long rural lines with sagging voltage: +5 or +10% boosters: standard use.

**Losses** stay those of 12 kVA: efficiency at 132 kVA: 99.8%.

**General for boost:** S/(1 − k) = S(1 + a) with a = 2400/240 = 10: 11 ✓; for buck: S(a − 1) = 9 S ✓: two quick formulas: a + 1 and a − 1.
:::remember **S_auto = S/(1 − k).**
```

```formula
**Shortcut:** when the LV winding is the series winding,
$$S_{auto} = S_{2w} \times \frac{V_{high}}{V_{series\ winding}}$$
e.g. $20 \times 1250/250 = 100$ kVA; $12 \times 2640/240 = 132$ kVA.
```

```watchout
If the **HV** winding is used as the series winding instead (e.g. 2400 V + 240 V with the 240 V winding common), the gain is small: $S = 12 \times 2640/2400 = 13.2$ kVA. Always check which winding carries the output line current. For the **largest** rating, put the **low-voltage** winding in series.
```

### Additive or subtractive: read the dots

The two windings can be joined so that their voltages **add** or so that they **oppose**. The polarity dots decide which.

![Additive connection (dots at the same end, voltages add) and subtractive connection (dots meeting at the joint, voltages subtract)](fig:em4-auto-four-ways)

- **(a) Additive:** going along the winding from the outer terminal, you pass the series winding from its dotted end to its plain end and then the common winding the same way: both voltages point the same way, so the outer terminals see $V_{series} + V_{common}$.
- **(b) Subtractive:** the two dots meet at the joint, so one winding is passed "backwards". The outer terminals see $V_{common} - V_{series}$.

The rating rule stays the same in spirit: **the series winding carries the line current of the side whose line passes through it**, and that current is limited to the winding's rating. In the subtractive case that line is the **outer** (lower-voltage) side.

```example Worked example 6: a subtractive connection
A $\given{5\ \text{kVA}}$, $\given{500/100\ \text{V}}$ transformer has its windings in series with the dots meeting at the joint. The input is across both windings and draws the rated current of the 100 V winding; the output is taken across the 500 V winding. Find the input voltage, the output current and the kVA.
:::given windings 500 V and 100 V, subtractive; series winding = 100 V winding
:::find $V_1$, $I_2$, kVA
:::idea Dots together: the windings work against each other, and the voltages subtract.
:::step Rated current of the 100 V winding (it carries the input line current).
$5000 \div 100 = 50$ A
:::step Subtractive: the outer terminals see the difference.
$V_1 = 500 - 100 = 400$ V
:::step Ideal: power in = power out. $\fx{I_2 = V_1I_1/V_2}$
$400 \times 50 = 20{,}000$ VA
$20000 \div 500 = 40$ A
:::step Common (500 V) winding carries the difference.
$50 - 40 = 10$ A
$5000 \div 500 = 10$ A rated ✓
:::answer $\ans{V_1 = 400\ \text{V},\ I_2 = 40\ \text{A},\ 20\ \text{kVA}}$. Had the dots been at the same end (additive), $V_1$ would be 600 V and the input $600 \times 50 = 30$ kVA.
:::more **Two people pull a rope in opposite directions:** only the difference moves.

**Wrong turns**
- 600 V.
- 25 kVA: 5 × 5.
- I₂ = 60: the sum.

**Dots:** joined at the same marks: voltages oppose ✓; joined dot to no-dot: they add.

**It steps up:** 400 → 500 V: output 40 A.

**Common winding:** 10 A: direction: from the joint through 500 V back ✓ ampere-turns: 100 × 50 = 500 × 10 ✓.

**S_auto:** 20 = 5(a − 1) with a = 5 ✓.

**Additive:** 600/500: 30 kVA = 5(a + 1) ✓.

**A dangerous mistake in the laboratory:** wrong polarity: one expects 600 V rating and connects 600 V: windings made for a sum of 400 get 1.5 times the flux: saturation, fuse.

**Test of polarity first:** join one end of each, apply low voltage, measure across the others: sum or difference.
:::remember **Subtractive: V_low = 500 − 100.** Check the common winding too.
```

## Higher efficiency, lower impedance

**Efficiency.** When the reconnected autotransformer runs at its full auto rating, each winding carries its own rated current, so the **copper loss** is the same as the two-winding transformer's full-load copper loss. The volts per turn are unchanged, so the flux and the **core loss** are the same too. Same losses, but several times the output: the efficiency must rise.

```example Worked example 7: efficiency as an autotransformer
The $\given{20\ \text{kVA}}$, $\given{1000/250\ \text{V}}$ transformer of example 4 has a full-load efficiency of $\given{97\ \%}$ at unity pf as a two-winding transformer. Find its efficiency at full load, unity pf, as the 100 kVA autotransformer.
:::given two-winding: 20 kW out at $\eta = 0.97$; auto: 100 kW out, same losses
:::find $\eta_{auto}$
:::idea The windings and iron work as before, so the losses are the same, but the output is five times as large.
:::step Input as a two-winding transformer.
$20 \div 0.97 = 20.619$ kW
:::step Total losses.
$20.619 - 20 = 0.619$ kW
:::step Auto input (same losses).
$100 + 0.619 = 100.619$ kW
:::step $\fx{\eta = \text{output}/\text{input}}$
$100 \div 100.619 = 0.9938$
:::answer $\ans{\eta \approx 99.4\ \%}$. The losses are now spread over five times the output.
:::more **The same toll for a bus as for a car:** per passenger it hardly counts.

**Wrong turns**
- 97 × 5.
- Losses × 5.
- 99.4 also at other pf: at 0.8: 80/80.62 = 99.2%.

**Per-unit loss:** 3.09% × (1 − k) = 0.62% ✓: general: loss pu, R pu and X pu all × (1 − k): one rule for efficiency, regulation and short-circuit current.

**Loss split:** if iron = copper = 0.31 kW each: maximum efficiency at the same winding currents.

**What does one pay for it?** Short-circuit current 5 times higher in pu; no isolation; the LV side sees HV surges.

**Grid example:** 315 MVA, 400/220 kV: transformed only 142 MVA: saves some hundred tonnes: this is why all 400/220 kV units in India are autotransformers.

**Check:** 100/(100 + 0.619) ✓.
:::remember **Same losses, more output: better η.**
```

**Impedance.** In the short-circuit test of the two-winding transformer, a voltage of (say) 5 % of 250 V = 12.5 V on the 250 V side drives rated currents through both windings. As an autotransformer the **same** windings carry the **same** rated currents through the **same** leakage, so they need the same 12.5 V to do it, but now that is measured against the auto's 1250 V: only 1 %. In general

```formula
$$Z_{pu,\,auto} = (1 - k)\,Z_{pu,\,2w}$$
The per-unit impedance falls by the same factor $(1 - k)$ as the transformed power.
```

Low impedance is good for **regulation** (small voltage drops), but bad for **faults**: a 1 % impedance lets the short-circuit current rise to $1/0.01 = 100$ times full-load current.

## Disadvantages

```remember
- **No electrical isolation.** If the common part breaks open, the **full primary voltage** appears across the secondary. Dangerous when the ratio is large, so autotransformers are not used where a big step-down is needed (e.g. 11 kV to 230 V).
- **Lower impedance** (less leakage) → **larger short-circuit currents**.
- A fault or surge on the HV side passes straight to the LV side.
```

Why the first point is so serious is clear from a picture.

![A 2400 V to 240 V autotransformer, healthy (a) and with its common part broken (b): the output terminal rises to nearly the full input voltage](fig:em4-auto-danger)

In the healthy autotransformer, the tap sits at 240 V above the bottom line. If the common part breaks, no current flows in the series part, so there is no voltage drop across it: the tap is joined straight through the winding to the top input terminal, and the "240 V" output now sits at **almost 2400 V**. A two-winding transformer cannot do this, because its secondary is not connected to the primary by any wire. Even when healthy, the LV terminals of an autotransformer are wired to the HV side, so any LV terminal can be at a high voltage to earth.

## Advantages and uses

```remember
- Less copper, smaller core, **lower losses**, **higher efficiency**, **better regulation** (smaller drops), lower cost, for ratios near 1.
- **Uses:**
  - interconnecting grids of close voltages, e.g. **220 kV / 400 kV** (interconnecting transformers, usually star-connected three-phase autotransformers with a delta tertiary);
  - **autotransformer starters** for induction and synchronous motors;
  - **variac** (continuously variable AC supply) in laboratories;
  - boosting the voltage at the end of a long feeder.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Autotransformer: **one winding**, primary and secondary connected **electrically** and magnetically.
- $V_2/V_1 = I_1/I_2 = k$; common part carries $I_2 - I_1$.
- Power conducted $= kS$; transformed $= (1 - k)S$; copper saving $= k$.
- Saving is greatest when the ratio is **close to 1**.
- Two-winding reconnected as auto: rating $= S_{2w}/(1 - k) = V_{high} \times$ (series winding rated current).
- Additive vs subtractive is decided by the dots.
- Same losses, more output → higher efficiency; $Z_{pu}$ falls by $(1 - k)$ → higher fault current.
- Main drawback: **no isolation**.
- Uses: grid interconnection (220/400 kV), motor starting, variac.
```

```watchout
- $k$ is always the **smaller** voltage over the **larger**.
- The series winding's current, not the common winding's, sets the auto rating.
- For the largest rating, the **low-voltage** winding goes in series.
```

**Typical GATE-style question:** *"A 5 kVA, 200/50 V two-winding transformer is reconnected as an autotransformer for the largest possible rating. The new rating is…"* Put the 50 V winding in series: it carries $5000/50 = 100$ A on the 250 V side, so the rating is $250 \times 100 = $ **25 kVA** (check: $k = 200/250 = 0.8$, and $5/0.2 = 25$).
