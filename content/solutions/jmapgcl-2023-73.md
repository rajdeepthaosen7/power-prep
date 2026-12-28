**Answer: (A) TRIAC.**

### The idea
An SCR is a door that opens only outward. For AC we want both ways. So put two of them side by side, one looking left and one looking right. Build both in one piece of silicon with **one gate**: that is a **TRIAC**.

### This question
Option **(A)**.

### Why not the others
- **(D) UJT** is a trigger device with one junction. It is used to **fire** an SCR. The trap.
- **(B) MOSFET** and **(C) JFET** are transistors and do not latch.

```remember
**TRIAC = 2 SCRs in anti-parallel, 1 gate.** Fan regulator, lamp dimmer, up to some 40 A. For big power one takes two real SCRs, for the TRIAC is slow to turn off ($\frac{dv}{dt}$ weak). DIAC: the same without gate, it fires the TRIAC.
```

**Asked before (APSC):** JM APGCL 2023 Q73.
