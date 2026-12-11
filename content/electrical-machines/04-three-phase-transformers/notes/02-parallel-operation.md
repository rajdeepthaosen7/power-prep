## Why run transformers in parallel?

As a town grows, its substation needs more capacity. Instead of throwing away the old transformer and buying one big new one, we add a second transformer **in parallel**: both primaries on the same supply bus, both secondaries on the same load bus. Other reasons:

- **Reliability:** if one fails or is under maintenance, the other keeps part of the supply going.
- **Efficiency at light load:** at night one unit can be switched off, saving its iron loss.
- **Spares:** a spare for a smaller unit is cheaper.
- **Transport:** two medium units are easier to move than one giant one.

## Conditions for parallel operation

Think of two batteries connected face to face. If their voltages differ even slightly, a current flows round the loop between them, even with nothing else connected. Two transformers in parallel are just like that. Their secondaries form a closed loop, and their internal impedances are **very small** (a few percent). So any mismatch drives a large **circulating current**.

```remember
**Essential (must be met):**
1. **Same polarity** (single-phase). Wrong polarity puts the two secondary voltages in series round the loop: a **dead short circuit**.
2. **Same voltage ratio** (same rated primary and secondary voltages). Otherwise a **circulating current** flows even at no load.
3. For three-phase: **same phase sequence** and **same phase shift (vector group)**. A 30° difference between two line voltages drives a huge circulating current.

**Desirable (for good load sharing):**
4. **Equal per-unit (percentage) impedances.** Then each shares the load in proportion to its **kVA rating**, and both reach full load together.
5. **Same X/R ratio.** Then their currents are in phase, they add arithmetically, and the total copper loss is least.
```

```example Worked example 1: circulating current from unequal ratios
Two transformers in parallel have open-circuit secondary voltages of $\given{440\ \text{V}}$ and $\given{430\ \text{V}}$. Their impedances (referred to the secondary) are $\given{0.05\ \Omega}$ and $\given{0.05\ \Omega}$. Find the circulating current at no load.
:::given $E_1 = 440$ V, $E_2 = 430$ V, $Z_1 = Z_2 = 0.05\ \Omega$
:::find $I_c$
:::step Difference of voltages.
$440 - 430 = 10$ V
:::step Total impedance round the loop.
$0.05 + 0.05 = 0.1\ \Omega$
:::step $\fx{I_c = (E_1 - E_2)/(Z_1 + Z_2)}$
$10 \div 0.1 = 100$ A
:::answer $\ans{I_c = 100\ \text{A}}$, flowing with **no load at all**, just from a 2.3 % voltage mismatch.
```

```formula
$$I_c = \frac{E_1 - E_2}{Z_1 + Z_2}$$
```

## How the load is shared

![Two transformers in parallel feeding a load](fig:em4-parallel)

On the equivalent circuit, two transformers in parallel are simply **two impedances in parallel** feeding the load (assuming equal voltage ratios). Like any current divider, the current divides **inversely** as the impedances: the transformer with the **lower** impedance takes **more** load.

```formula
With impedances $Z_1$, $Z_2$ in ohms (referred to the same side) and total load $S$:
$$S_1 = S\,\frac{Z_2}{Z_1 + Z_2}\qquad S_2 = S\,\frac{Z_1}{Z_1 + Z_2}$$
With **per-unit** impedances, each on its **own** rating, the load shares in proportion to $\dfrac{S_{rated}}{Z_{pu}}$.
```

```example Worked example 2: load shared by two transformers (APSC-type)
Two $\given{10\ \text{kV}/440\ \text{V}}$ single-phase transformers of $\given{600\ \text{kVA}}$ and $\given{350\ \text{kVA}}$ are in parallel and share a load of $\given{800\ \text{kVA}}$. Their reactances referred to the secondary are $\given{0.0198\ \Omega}$ and $\given{0.0304\ \Omega}$ (resistances negligible). Find the load on each.
:::given $X_1 = 0.0198\ \Omega$, $X_2 = 0.0304\ \Omega$, $S = 800$ kVA
:::find $S_1$, $S_2$
:::step Sum of reactances.
$0.0198 + 0.0304 = 0.0502\ \Omega$
:::step Share of unit 1. $\fx{S_1 = S \times X_2/(X_1 + X_2)}$
$0.0304 \div 0.0502 = 0.6056$
$800 \times 0.6056 = 484.5$ kVA
:::step Share of unit 2. $\fx{S_2 = S \times X_1/(X_1 + X_2)}$
$0.0198 \div 0.0502 = 0.3944$
$800 \times 0.3944 = 315.5$ kVA
:::answer $\ans{S_1 \approx 484.5\ \text{kVA},\ S_2 \approx 315.5\ \text{kVA}}$. Neither is overloaded (ratings 600 and 350 kVA). Check: $484.5 + 315.5 = 800$ ✓
```

```example Worked example 3: equal per-unit impedances
A $\given{500\ \text{kVA}}$ and a $\given{250\ \text{kVA}}$ transformer, both with $\given{5\ \%}$ impedance and the same X/R ratio, share a $\given{600\ \text{kVA}}$ load. Find the load on each.
:::given $S_{r1} = 500$ kVA, $S_{r2} = 250$ kVA, equal % impedance, $S = 600$ kVA
:::find $S_1$, $S_2$
:::step Equal pu impedance → load shares in the ratio of ratings.
$500 : 250 = 2 : 1$
:::step $S_1$.
$600 \times 2 \div 3 = 400$ kVA
:::step $S_2$.
$600 \times 1 \div 3 = 200$ kVA
:::answer $\ans{400\ \text{kVA and } 200\ \text{kVA}}$: both at 80 % of their rating. This is ideal sharing.
```

```example Worked example 4: unequal per-unit impedances
Two $\given{500\ \text{kVA}}$ transformers have impedances of $\given{4\ \%}$ and $\given{6\ \%}$ (same X/R). They share a $\given{900\ \text{kVA}}$ load. Find the load on each. Is either overloaded?
:::given $S_r = 500$ kVA each, $Z_1 = 4\ \%$, $Z_2 = 6\ \%$, $S = 900$ kVA
:::find $S_1$, $S_2$
:::step Same rating, so shares go inversely as % impedance. Sum.
$4 + 6 = 10$
:::step $S_1$ (lower impedance takes more). $\fx{S_1 = S \times Z_2/(Z_1 + Z_2)}$
$900 \times 6 \div 10 = 540$ kVA
:::step $S_2$.
$900 \times 4 \div 10 = 360$ kVA
:::answer $\ans{S_1 = 540\ \text{kVA (overloaded by 8 \%)},\ S_2 = 360\ \text{kVA}}$. With unequal % impedances, the pair cannot deliver its combined 1000 kVA without overloading one unit.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Essential: **same polarity**, **same voltage ratio**, and for 3-phase **same phase sequence and vector group**.
- Desirable: **equal % impedance** (load shared in ratio of kVA ratings) and **equal X/R**.
- Unequal voltage ratios → **circulating current** even at no load.
- Load divides **inversely** as the impedances: the **lower-impedance** unit takes more load.
- Wrong polarity → dead short.
```

```watchout
- Divide load **inversely** as impedance: $S_1$ gets $Z_2$ in the numerator.
- Per-unit impedances must be on each transformer's **own** rating before using the "ratio of ratings" shortcut.
```
