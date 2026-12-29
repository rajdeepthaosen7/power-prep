**Answer: (B) 150 ohm.**

### The idea
A Wheatstone bridge is two voltage dividers side by side, fed from the same battery. The galvanometer joins their middle points. When both middle points stand at the same voltage, no current flows in it: **null balance**. That happens when both dividers split the voltage in the same ratio. Written as a product, it reads:

```formula
At balance, **opposite** arms multiply to the same number:
$$R_1\times R_3 = R_2\times R_4$$
($R_1, R_2, R_3, R_4$ counted round the bridge, clockwise.)
```

### This question, step by step
1. Go round clockwise: $R_1 = 150$, $R_2 = 200$, $R_3 = 200$, $R_4 = ?$
2. $R_1$ faces $R_3$: $150\times200 = 30000$.
3. $R_2$ faces $R_4$: $200\times R_4 = 30000$.
4. $R_4 = \dfrac{30000}{200} = 150$ Ω. Option **(B)**.

**Without any sum:** the two 200s stand next to each other. So the other two arms must be equal as well: 150 Ω.

### Why not the others
- **(A) 200** is the main trap: "three nearly the same, so the fourth is 200". Check: $150\times200\neq200\times200$.
- **(C) 400** and **(D) 700** add resistances. A bridge compares **ratios**, it does not add.

```remember
**Opposite arms multiply.** The words "in clockwise direction" tell you which arm faces which.
```

**Asked before (APSC):** JM APGCL 2023 Q34.
