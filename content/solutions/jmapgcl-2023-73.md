**Answer: (A) TRIAC.**

### The idea
An **SCR** (thyristor) is a one-way switch. It conducts from anode to cathode, never backwards. For DC that is fine. But a fan or a lamp runs on **AC**, and AC changes its direction 100 times a second. One SCR gives only half of each cycle.

**First solution:** take **two SCRs**, one for each direction, side by side but head to tail. This is called **anti-parallel**. It works, but it needs two devices and two gate circuits.

**Better idea (1960s):** build both SCRs into **one** crystal with **one** gate. This is the **TRIAC**, a **tri**ode for **AC**.

![Two SCRs head to tail become one device](fig:sol-jmapgcl-2023-76)

```formula
TRIAC = two SCRs in **anti-parallel** + one common gate
```

Because it conducts both ways, its two main ends are not called anode and cathode, but simply **MT1** and **MT2**. Option **(A)**.

It sits in the fan regulator of your room.

### Its limits
- Only for small and medium power (some tens of amperes).
- It has little time to recover when the AC current crosses zero, so it is used at 50 Hz only and prefers loads without much inductance. For large powers one still takes two separate SCRs.

### Why not the others
- **(D) UJT:** has only one junction. It makes the small pulses that **fire** an SCR. It is in the same chapter, so it is the trap.
- **(B) MOSFET** and **(C) JFET** are transistors. They do not latch. They stay on only as long as the gate voltage is there.

```remember
SCR: one way. **TRIAC: both ways, one gate.** DIAC: both ways, no gate, used to fire the TRIAC.
```
