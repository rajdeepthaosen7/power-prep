**Answer: (B) 1, 6, 12.**

### The idea
A thick solid wire is stiff and breaks when it is bent again and again. A bundle of thin wires bends easily. So big conductors are **stranded**: many round wires twisted around each other.

Try it with coins of the same size. Put one on the table. How many can you place around it so that all touch? Exactly **six**. Try the next ring: **twelve**. Then **eighteen**.

![One, then six, then twelve](fig:sol-jmapgcl-2023-51)

### Why six more each time?
Round things of equal size pack as a **hexagon**, like a honeycomb. A hexagon has 6 sides. Each new layer makes every side longer by one strand. 6 sides, so 6 more strands.

```formula
Layers: $\quad 1,\ 6,\ 12,\ 18,\ 24 \dots$

All strands with $n$ layers (centre counted as 1): $\quad N = 3n^2 - 3n + 1$

Outer diameter: $\quad D = (2n - 1)\,d$
```

### This question
Three layers: 1, 6, 12. Option **(B)**.

Check with the formula: $n = 3$: $3 \times 9 - 9 + 1 = 19 = 1 + 6 + 12$ ✓. The whole conductor is $5d$ thick, where $d$ is the thickness of one strand.

### Why not the others
All of them start with 1 and then double, so they look alike:
- **(A) 4, 8:** four coins around one leave gaps.
- **(C) 5, 10:** still a gap.
- **(D) 7, 14:** the seventh finds no place.

```remember
Honeycomb: **+6** each layer. Totals: 7, **19**, 37, 61.
```
