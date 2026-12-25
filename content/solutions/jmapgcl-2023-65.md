**Answer: (D) ELCB.**

### The idea
Most protective devices ask: "Is the current **too large**?" One of them asks a different question: "Is some current **missing**?"

Why is that needed? Suppose a person touches a live wire. Perhaps 50 mA flows through the body to earth. That can kill. But for a 16 A fuse or MCB it is nothing. They sleep on.

So a device was made that does not look at the size of the current at all. It compares the current that **goes out** in the live wire with the current that **comes back** in the neutral. If they differ, something has leaked to earth, perhaps through a person. This is the **ELCB**, **e**arth **l**eakage **c**ircuit **b**reaker (today mostly the RCCB).

![Out and back pass through one ring](fig:sol-jmapgcl-2023-65)

### How it works
Both wires go through the same iron ring.
- Healthy: 10 A out, 10 A back. Their magnetic effects cancel. No flux, no trip.
- Leak: 10 A out, 9.97 A back. A difference of 30 mA is left. It makes flux, and the switch opens in about 30 ms.

```formula
$$\text{ELCB sees } I_{live} - I_{neutral}$$
```

### This question
Now let a heavy **overcurrent** flow: 100 A out, 100 A back. The difference is still **zero**. The ELCB does **not** operate. Option **(D)**.

### Why not the others
- **(A) fuse:** melts by $I^2R$.
- **(B) MCB:** bimetal for overload, coil for short circuit.
- **(C) MCCB** (moulded case circuit breaker): the bigger brother of the MCB, for hundreds of amperes. The same idea.

All three act on overcurrent.

That is why a good house has **both**: an MCB for the wires, an ELCB for the people. (An RCBO has both in one box.)

```remember
Fuse, MCB, MCCB: protect the **wire** (too much). ELCB, RCCB: protect the **person** (some missing).
```
