**Answer: (A) 45.**

### The idea
The monkey climbs 1 m, then slips half a metre, again and again. In every 2 minutes it gains only half a metre. But there is a catch at the end: when it reaches the **top**, it holds on. It does not slip any more. So the **last climb** must be counted separately.

```formula
Keep the last climb aside. Count the slow cycles only up to that point.
```

### This question, step by step
1. The last climb is 1 m. So look at the point $12 - 1 = 11$ m.
2. How long to reach 11 m **after a slip**? Each cycle: 2 minutes, gain $\frac12$ m.
3. Cycles needed: $11 \div \frac12 = 22$ cycles.
4. Time: $22 \times 2 = 44$ minutes.
5. In the next minute it climbs the last 1 m and is at the top: $44 + 1 = 45$ minutes. Option **(A)**.

### Why not the others
- **(B) 48** is the trap. $12 \div \frac12 = 24$ cycles = 48 minutes. It lets the monkey slip even after reaching the top.
- **(C) 44** is the time to reach 11 m. The last climb was forgotten.
- **(D) 38** fits nothing.

```remember
Snail in a well, monkey on a pole, frog on a wall: distance minus one full climb → cycles → plus the last climb.
```

**Asked before (APSC):** AEGCL Paper II 2023 Q1.
