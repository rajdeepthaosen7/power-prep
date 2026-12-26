**Answer: (A) pole changing.**

### The idea
A squirrel-cage rotor has only bars, joined by two rings. There are no wires coming out. So nobody can reach the rotor from outside. Every method must work from the **stator** side.

The speed of the rotating field is fixed by the supply frequency and the number of poles:

```formula
$$N_s = \frac{120f}{P}, \qquad N = N_s(1 - s)$$
```

![Reversing half of the coils doubles the number of poles](fig:sol-jmaegcl-2023-44)

### This question, step by step
Check each method: does it need the rotor?
- **Pole changing:** the stator coils are joined in another way. 4 poles: 1500 r.p.m. 8 poles: 750 r.p.m. The cage copies the new poles by itself ✓
- **Rheostatic control:** resistances are put into the **rotor** circuit. This needs slip rings ✗
- **Cascade control:** the rotor of the first motor feeds the second one. This also needs slip rings ✗

So **(A)**.

### Why not the others
- **(B)** and **(C)** are real methods, but only for the **wound rotor** (slip-ring) motor. This is the trap.
- **(D)** would need that no method works.

**Two more methods for the cage motor:** changing the frequency (the modern drive, VFD) and changing the voltage.

```remember
Stator side ($f$, $P$, $V$): any motor. Rotor side (resistance, cascade, slip power): only slip-ring motors. Pole changing works in **steps**, not smoothly.
```

**Asked before (APSC):** JM AEGCL 2023 Q44.
