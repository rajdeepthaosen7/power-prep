**Answer: (D) 9.1%.**

### The idea
**Voltage regulation** asks: how much does the voltage sink when the machine is loaded? Without load it gives 240 V. With full load a part is lost inside (in the armature resistance and by the weakened field), and 220 V are left.

We compare this loss with the voltage that the customer really gets: the **full-load** voltage.

![From no load to full load the voltage sinks from 240 V to 220 V](fig:sol-jmaegcl-2023-36)

```formula
$$\text{Regulation} = \frac{V_\text{no load} - V_\text{full load}}{V_\text{full load}} \times 100\%$$
```

### This question, step by step
1. Drop: $240 - 220 = 20$ V.
2. $\dfrac{20}{220} = 0.0909 = 9.1\%$. Option **(D)**.

**Quick:** $\dfrac{20}{220} = \dfrac{1}{11}$, and one eleventh is 9.09%.

### Why not the others
- **(A) 4.5%** is half of it: $\dfrac{10}{220}$.
- **(B) 11.3%** and **(C) 2.8%** fit nothing here.

The usual slip is to divide by the no-load voltage: $\dfrac{20}{240} = 8.3\%$. It is not in the list, so if you find 8.3, you know that you divided by the wrong number.

```remember
Small regulation = a steady voltage = good. 0% is ideal. An over-compounded generator even has **negative** regulation: the voltage rises with load.
```

**Asked before (APSC):** JM AEGCL 2023 Q36.
