**Answer: (D) Differential relay.**

### The idea
A busbar is a crossing where many feeders meet. What goes in must come out: Kirchhoff's current law. If the sum is not zero, current is leaking somewhere **inside** the crossing. That is a fault. A **differential relay** does exactly this sum all the time.

It is like a hall with counters at every door. 100 came in, 100 went out: all well. 100 in and 80 out: something happened inside.

### This question
Feeders and large busbars → **differential**. Option **(D)**.

### Why not the others
- **(C) distance relay** is the trap. It measures $V/I$ along a **line**. A busbar has almost no length, so there is no distance to measure.
- **(B) Buchholz** sits in the oil pipe of a **transformer**.
- **(A) under-frequency** sees that the whole system has too little generation, and throws off load.

### Why it is so good
It acts at once and it is not disturbed by faults **outside** its zone. For then the current goes in and also comes out.

```remember
**In = out? → differential** (bus, generator, transformer, short feeder by pilot wires, called Merz-Price). **How far? → distance** (long lines).
```

**Asked before (APSC):** JM AEGCL 2023 Q70.
