**Answer: (B) Registers, cache, RAM, hard disk.**

### The idea
You study at a desk. In your **hand** is one pen. On the **desk** lie a few books. In the **cupboard** many. In the **library** in town all of them. The nearer, the faster, but the less fits in.

| Place | Computer | Size | Time |
|---|---|---|---|
| hand | register | bytes | under 1 ns |
| desk | cache | MB | some ns |
| cupboard | RAM | GB | about 100 ns |
| library | hard disk | TB | some ms |

### This question, step by step
1. Fastest: **registers** (inside the CPU).
2. Then **cache**, then **RAM**, then **hard disk**.
3. Option **(B)**.

### Why not the others
- **(C) Cache first** is the main trap: everybody has heard "cache is very fast". But the register is in the hand itself.
- **(A)** puts the RAM before the cache: then the cache would have no use.
- **(D)** has everything turned round, only the disk is right.

### Everything runs the other way for size and price
Fast = small = dear per byte. Slow = large = cheap.

### Feel the difference
If a register took **1 second**, the RAM would take a few minutes, and the hard disk **a month or more**. That's why a computer with too little RAM is so slow: it runs to the library again and again (*virtual memory*, swapping).

SSD stands between RAM and hard disk.

```remember
Hand → desk → cupboard → library: **register, cache, RAM, disk**.
```
