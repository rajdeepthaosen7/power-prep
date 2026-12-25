**Answer: (A) inductive and capacitive.**

### The idea
A **low-pass filter** should let slow signals through and stop fast ones. Which parts can feel the difference between slow and fast?

- An **inductor** hates change. $X_L = \omega L$. Slow signal: small resistance. Fast signal: large resistance.
- A **capacitor** is just the opposite. $X_C = \dfrac{1}{\omega C}$. Slow signal: large resistance. Fast signal: small resistance.

Now place them. There are two places:
- **Series**: in the way of the signal. Here we want something that **blocks** the fast signals → the **inductor**.
- **Shunt**: a side road to ground. Here we want something that **leads away** the fast signals → the **capacitor**.

![Series L blocks the fast, shunt C leads it to ground](fig:sol-jmapgcl-2023-86)

So series: inductive, shunt: capacitive. Option **(A)**.

```formula
Low-pass: series **L**, shunt **C**

High-pass: series **C**, shunt **L**

Cut-off of the prototype (constant-k): $\quad f_c = \dfrac{1}{\pi\sqrt{LC}}$
```

**Check the two ends.** At 0 Hz: $L$ is a plain wire, $C$ is an open gap → everything passes ✓. At very high frequency: $L$ is open, $C$ is a short → nothing passes ✓

### Why not the others
- **(B) capacitive and inductive:** exactly the other way → the **high-pass** filter. This is the trap.
- **(C) resistive and capacitive:** an RC circuit is also a low-pass filter! But a "**prototype**" filter in filter theory is made only of $L$ and $C$, so that it wastes no power.
- **(D) resistive and inductive:** at high frequency the shunt coil is open, so the fast signals pass → high-pass.

```remember
**L in the way, C to the ground** = low-pass. Always test at 0 Hz and at very high frequency.
```
