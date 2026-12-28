**Answer: (A) controlled switch.**

### The idea
A switch knows two states: open and closed. An amplifier knows all the states between. A thyristor has **only two**. Either it blocks, or it is fully on with 1 to 2 V across it. It cannot stay half on, for its two inner transistors drive each other to the end. So it is a **switch**. And the gate says when it closes, so it is **controlled**.

### This question
Option **(A)**.

### Why not the others
- **(B) controlled transistor** is the trap. Inside there are indeed two transistors, but together they latch.
- **(C)** and **(D)** call it an amplifier. A small gate current does start a big anode current, but double the gate current and the anode current stays the same. That is no amplifying.

```remember
**SCR = silicon controlled rectifier** = switch + rectifier + gate for *on*. Off only when the current falls below the **holding** current.
```

**Asked before (APSC):** JM APGCL 2023 Q79.
