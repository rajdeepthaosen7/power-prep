## Why run transformers in parallel?

- Load has grown beyond one unit's rating.
- Better **reliability**: if one fails, the other carries part of the load.
- One unit can be switched off at light load to save core loss.
- Spares are smaller and cheaper.

## Conditions for parallel operation

```remember
**Must be satisfied (essential):**
1. **Same polarity** (single-phase) — otherwise a dead short circuit.
2. **Same voltage ratio** — otherwise a circulating current flows even at no load.
3. For three-phase: **same phase sequence** and **same phase shift (vector group)**.

**Desirable (for good load sharing):**
4. **Equal per-unit impedances** — so each shares load in proportion to its kVA rating.
5. **Same X/R ratio** — so the currents are in phase and the total loss is least.
```

## Load sharing

Two transformers in parallel act like two impedances in parallel feeding the same load. The current divides **inversely** as the impedances:

```formula
With impedances $Z_1$ and $Z_2$ (in ohms, referred to the same side) and total load $S$:
$$S_1 = S\frac{Z_2}{Z_1 + Z_2}, \qquad S_2 = S\frac{Z_1}{Z_1 + Z_2}$$
If **pu impedances** are used, each must be on its own rating; then load shares as $\dfrac{S_{rated}}{Z_{pu}}$.
```

```example Load shared by two transformers
:::given
Two 10 kV / 440 V transformers, 600 kVA and 350 kVA, in parallel; load 800 kVA. Reactances referred to the secondary: 0.0198 Ω and 0.0304 Ω (resistance negligible).
:::find
Load on each.
:::step Sum of reactances
$0.0198 + 0.0304 = 0.0502$ Ω
:::step $S_1 = 800\times0.0304/0.0502$
$484.5$ kVA
:::step $S_2 = 800\times0.0198/0.0502$
$315.5$ kVA
:::answer
**484.5 kVA and 315.5 kVA.** Neither is overloaded (600 and 350 kVA ratings).
```

```example Equal pu impedance
:::given
A 500 kVA and a 250 kVA transformer, both with 5 % impedance (same X/R), share a 600 kVA load.
:::find
Load on each.
:::step Equal pu impedance: load shares in ratio of ratings $500:250$
$2:1$
:::step $S_1 = 600\times\dfrac23$
$400$ kVA
:::step $S_2 = 600\times\dfrac13$
$200$ kVA
:::answer
**400 kVA and 200 kVA:** both at 80 % of rating — ideal sharing.
```

## Unequal voltage ratios

If the open-circuit secondary voltages differ by $\Delta E$, a **circulating current** flows round the loop formed by the two secondaries, even with no load:

```formula
$$I_c = \frac{E_1 - E_2}{Z_1 + Z_2}$$
```

```watchout
Because transformer impedances are small (a few %), even a 1 % difference in voltage ratio causes a large circulating current, which heats both units and reduces usable capacity.
```
