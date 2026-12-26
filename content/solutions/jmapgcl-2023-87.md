**Answer: (D) 300 Hz.**

### The idea
A rectifier makes dc out of ac, but the dc is not smooth. It has small humps. Count the humps in one cycle of the mains: this is the **pulse number**.

A 3-phase supply has three line voltages: RY, YB, BR. A **full** converter (6 thyristors) uses each of them twice, once as it is and once turned round. So there are 6 humps in each cycle.

![A full converter gives 6 humps in one cycle of 20 ms](fig:sol-jmapgcl-2023-87)

```formula
$$f_\text{ripple} = p \times f \qquad p = \text{pulse number}$$
```

### This question, step by step
1. 3-phase full converter: $p = 6$.
2. $6 \times 50 = 300$ Hz. Option **(D)**.

### Why not the others

| Converter | $p$ | Ripple at 50 Hz |
|---|---|---|
| single-phase half-wave | 1 | 50 Hz (A) |
| single-phase full | 2 | 100 Hz (B) |
| 3-phase half-wave | 3 | 150 Hz (C) |
| **3-phase full** | **6** | **300 Hz (D)** |

**(C)** is the main trap: "3-phase, so 3 × 50." That is true only for the half-wave circuit with 3 thyristors.

**Why it is good:** many small, quick humps are easier to smooth than few big ones. In HVDC, 12 pulses are used: 600 Hz.

```remember
Number of thyristors that take turns = pulse number (for the usual circuits: 1, 3, 6). Single-phase bridge: 4 devices, but 2 work together: $p = 2$.
```

**Asked before (APSC):** AE PHE 2024 Q33 and JM APGCL 2023.
