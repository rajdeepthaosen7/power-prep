**Answer: (A) DC only.**

### The idea
The rotor of an alternator is an **electromagnet** that is turned by the turbine. We want a firm north pole and a firm south pole that sweep past the stator. Firm poles need a steady current: **dc**.

The turning makes the alternating voltage, not the current in the field.

![The poles of the rotor must stay N and S, so the winding needs dc](fig:sol-jmaegcl-2023-51)

### What would happen with ac in the field?
The pole would be N, then S, then N, 50 times a second, and besides this it turns. The voltage in the stator would be a mixture of two frequencies: useless for the grid.

### This question
**DC only**. Option **(A)**.

### Why not the others
- **(B) AC only** is the main trap: an *ac* machine, so ac in the field? No. AC **comes out**, dc **goes in**.
- **(C) both**: no.
- **(D) thyristor** is not a kind of current but a part. Modern exciters do use thyristors to make dc out of ac. But the field gets dc all the same.

### Where does the dc come from?
1. older: a small dc generator on the same shaft (exciter)
2. static: from the alternator's own terminals, through a transformer and thyristors, to slip rings
3. **brushless**: a small alternator with diodes that turn with the shaft; no slip rings

At the start the little **residual magnetism** or a battery helps.

```remember
Alternator: field on the **rotor**, dc. Armature on the **stator**, ac. (In the dc machine it is just the reverse.)
```

**Asked before (APSC):** JM AEGCL 2023 Q51.
