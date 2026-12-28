**Answer: (D) ELCB.**

### The idea
Two very different things can go wrong in a house.

1. **Overcurrent.** Too many heaters, or a short circuit. The **wires** get hot. The current is too big, but it goes out by the phase wire and comes back by the neutral. Nothing is lost.
2. **Leakage.** The body of the washing machine is live. A small current goes through a **person** to the earth. It may be only 0.05 A, far too small for any fuse to notice, but it can kill.

The **ELCB** (Earth Leakage Circuit Breaker) was made for the second danger only. The modern type puts phase and neutral through one ring and compares them. If what goes out is equal to what comes back, it is quiet.

![In an overload 40 A goes out and 40 A comes back, so the ring feels nothing. With a leak the two are not equal, and it trips](fig:sol-jmapgcl-2023-68)

### This question, step by step
1. Overcurrent: say 40 A in a 16 A circuit. Out 40 A, back 40 A.
2. Difference = 0. The ELCB feels nothing and does **not** operate.
3. Option **(D)**.

### Why not the others
- **(A) Fuse**: the thin wire melts by $I^2Rt$. Overcurrent is its only job.
- **(B) MCB** (miniature): a bimetal strip for overload and a small magnet for short circuit.
- **(C) MCCB** (moulded case): the same work for bigger currents, up to some hundreds of amperes and more.

```remember
Fuse, MCB, MCCB protect the **wire**. ELCB / RCCB protects the **person** (often 30 mA). That is why a house needs **both**: an ELCB alone will let the wires burn.
```

**Asked before (APSC):** JM APGCL 2023 Q68.
