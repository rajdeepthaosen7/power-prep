**Answer: (D) $h_{12} + h_{21} = 1$.**

### The idea
**Reciprocal** means: it works the same in both directions. Put a source at the left end and an ammeter at the right end, and note the current. Now exchange the two. If the ammeter shows the same, the network is reciprocal.

Every network made only of $R$, $L$, $C$ and transformers is reciprocal. A network with a transistor or a controlled source normally is not: an amplifier works only one way.

![Source and meter change places, the reading stays](fig:sol-jmapgcl-2023-q11)

### The condition in each set of parameters
A two-port can be described by several sets of four numbers. Reciprocity looks different in each:

```formula
$Z_{12} = Z_{21}$ and $Y_{12} = Y_{21}$ (equal)

$h_{12} = -h_{21}$ and $g_{12} = -g_{21}$ (**opposite**)

$AD - BC = 1$
```

**Why the minus in $h$ and $g$?** These sets mix a voltage and a current. $h_{12}$ is a voltage ratio, $h_{21}$ a current ratio. The current $I_2$ is counted **into** the port, but in the test it flows out. That brings the minus sign.

### This question: test each option
We look for the one that is **not** reciprocal.
- **(A)** $BC - AD = -1$. Multiply by $-1$: $AD - BC = 1$ → reciprocal.
- **(B)** $g_{12} + g_{21} = 0$ → $g_{12} = -g_{21}$ → reciprocal.
- **(C)** $Z_{12} = Z_{21}$ → reciprocal.
- **(D)** $h_{12} + h_{21} = 1$. For reciprocity the sum must be **0**, not 1 → **not** reciprocal ✓

### Why not the others
**(A)** is the trap: the signs look strange, but it is only the usual rule turned round. And read the word "**not**" in the question.

```remember
$Z$, $Y$: equal. $h$, $g$: sum is **0**. $ABCD$: determinant is **1**.
```
