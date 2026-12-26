**Answer: (C) Delta primary, star secondary.**

### The idea
Take three equal single-phase transformers and a given supply. The turns do not change, only the way of joining. Two rules decide:

- **Delta** gives a winding the **full** line voltage. **Star** gives it only $\dfrac{1}{\sqrt3}$.
- On the output side, **star** makes the line voltage $\sqrt3$ times **bigger** than the winding voltage. **Delta** gives it as it is.

To get the most: feed each winding with the most (delta), then stack the outputs (star).

![Star and delta connections](fig:sol-jmaegcl-2023-37)

```formula
Line voltage 100 V, turns ratio 1 : 1
```

### Compare all four

| Connection | Winding gets | Line output |
|---|---|---|
| Delta-delta (A) | 100 | 100 |
| Star-star (B) | 57.7 | $57.7 \times \sqrt3 = 100$ |
| **Delta-star (C)** | **100** | $100 \times \sqrt3 = $ **173** |
| Star-delta (D) | 57.7 | 57.7 |

So **(C)**.

### Why not the others
- **(D) star-delta** is just the opposite: the **lowest**. It is the main trap if you mix up the order "primary-secondary".
- **(A)** and **(B)** give the same: what star-star loses at the input, it wins back at the output.

**Used in practice:** delta-star at the power station steps **up** (11 kV to 220 kV). It is also the usual connection of a distribution transformer (11 kV/415 V), because the star gives a neutral.

```remember
Delta-star: up by √3. Star-delta: down by √3.
```

**Asked before (APSC):** JM AEGCL 2023 Q37.
