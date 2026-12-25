**Answer: (A) open circuit breaker → open isolator → close earthing switch.**

### The idea
A line has to be repaired. Before a worker may touch it, three things must be done. Each device can do only one of them, so the order comes by itself. Do not learn it. Think it.

1. **Stop the current.** Only the **circuit breaker** can do this, because it has a chamber that kills the arc. So it is first.
2. **Make a gap that can be seen.** The breaker's contacts are hidden, and it might be closed again by mistake. The **isolator** makes an open gap in the air. It has no arc chamber, so it may open only when no current flows, after step 1.
3. **Make the line dead for sure.** Even a line that is cut off may hold charge, like a capacitor, and a parallel live line can induce a voltage in it. The **earthing switch** joins it to the ground, and any charge drains away. This may be done only when the line is cut off, after step 2.

![The three steps in a line bay](fig:sol-jmapgcl-2023-32)

```formula
Taking out: **breaker → isolator → earth**

Putting back: earth off → isolator → breaker (exactly the reverse)
```

### Why not the others
Imagine what happens:
- **(B) isolator first:** the isolator opens the full load current. A big arc stands in the open air. This is the most dangerous mistake in a substation.
- **(D) earth before the isolator:** the line is earthed while it is separated from the live bus only by the breaker. If the breaker is closed by mistake, the bus is shorted to earth. This is the trap, because the breaker comes first and looks right.
- **(C)** says "open the earthing switch". It is already open in normal work, and it ends with the breaker last.

In real substations an **interlock** makes the wrong order impossible.

```remember
Stop it, cut it, earth it: **CB, I, E**. The breaker always handles the current.
```
