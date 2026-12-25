**Answer: (B) delta-star.**

### The idea
A differential relay compares the current going into a transformer with the current coming out. In a healthy transformer the difference in the relay must be **zero**. For a star-delta transformer there are two problems:

1. The two currents have different **sizes**. This is easy: choose CTs with different ratios.
2. The two currents have different **phase**. A star-delta transformer turns the line currents by **30°**. Two equal currents with 30° between them still have a difference of about 52%. The relay would trip on normal load.

![30 degrees of shift leave a difference, so the CTs must take it away](fig:sol-jmapgcl-2023-52)

**The trick:** let the CTs make the same 30° shift, but on the **other** side. A group of three CTs can also be joined in star or in delta. So:

```formula
Transformer winding in **star** → its CTs in **delta**

Transformer winding in **delta** → its CTs in **star**
```

Then both sides have been turned once by 30°, and the currents in the relay are in phase again.

### This question
Power transformer: star-delta. Take the opposite for the CTs: **delta-star**. Option **(B)**.

### A second gain
Suppose an earth fault happens **outside**, on the star side. Zero-sequence current flows in the star winding's lines, but on the delta side it cannot appear in the lines. The relay would see a false difference. CTs in **delta** on the star side let the zero-sequence current circulate among themselves, so it never reaches the relay ✓

### Why not the others
- **(D) star-delta** copies the transformer's own connection. This is the trap. With CTs in star on the star side, the zero-sequence current of an outside earth fault reaches the relay, and it trips wrongly.
- **(A) star-star** and **(C) delta-delta** make the same shift on both sides, so the 30° stays.

```remember
CTs are connected **opposite** to the transformer: Y-Δ needs Δ-Y.
```
