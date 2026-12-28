**Answer: (A) voltage-controlled device.**

### The idea
The gate of a MOSFET lies on a thin sheet of glass (silicon oxide). Nothing can flow through glass. So the gate takes **no current** in steady state. What does the work is the **voltage** on it: its field pulls carriers together under the glass and makes a channel. More voltage, wider channel.

A BJT is different. It needs a steady **base current**, about $\frac{I_C}{\beta}$.

### This question
Option **(A)**.

### Why not the others
- **(B) current-controlled** is the BJT (and the SCR's gate).
- **(C) passive** are R, L and C. A MOSFET can amplify, so it is active.
- **(D) bipolar** uses both holes and electrons: BJT, IGBT. A MOSFET uses one kind: **unipolar**.

```remember
**Voltage: MOSFET, IGBT, JFET. Current: BJT, SCR, GTO.** IGBT is the mixture: voltage-controlled *and* bipolar. A small gate current flows only while the gate capacitance is charged.
```

**Asked before (APSC):** JM AEGCL 2023 Q85.
