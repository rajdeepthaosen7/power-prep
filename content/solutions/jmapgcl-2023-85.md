**Answer: (D) 300 Hz.**

### The idea
A converter changes AC into DC. The output is not perfectly flat: it is made of pieces of the AC wave, one after another. Each piece makes one small hump. The humps are the **ripple**. So

```formula
$$f_{ripple} = p \times f_{supply}$$
$p$ is the **pulse number**: how many humps the output has in one cycle of the supply.
```

So we only have to find $p$ for a three-phase full converter.

### Why there are six humps
A 3-phase full converter has six thyristors in a bridge. At any moment one upper thyristor and one lower thyristor conduct. So the load is connected between **two of the three lines** and sees a line voltage.

There are three line voltages: $ab$, $bc$, $ca$. Each can be used in both directions: $ab$ and $ba$, $bc$ and $cb$, $ca$ and $ac$. That makes **six** waves in one cycle, each 60° after the one before. The bridge always takes the next one in turn. So the output has six humps in 360°.

![The output is made of six slices in each cycle, each 60 degrees wide](fig:sol-jmapgcl-2023-85)

### This question, step by step
1. $p = 6$.
2. $f_{ripple} = 6 \times 50 = 300$ Hz. Option **(D)**.

The firing angle does not matter. It changes the shape of each slice, but there are still six of them.

### All the common ones

| Converter | Pulses $p$ | Ripple at 50 Hz |
|---|---|---|
| 1-phase half wave | 1 | 50 Hz |
| 1-phase full wave (bridge) | 2 | 100 Hz |
| 3-phase half wave | 3 | 150 Hz |
| **3-phase full converter** | **6** | **300 Hz** |

### Why not the others
**(A), (B) and (C)** are exactly the other three rows of this table. **(C) 150 Hz** is the usual mistake: "three phases, so three times". That is the *half-wave* circuit.

```remember
"Full converter" with three phases = six-pulse. More pulses: smaller ripple, higher ripple frequency, so a smaller filter is enough.
```
