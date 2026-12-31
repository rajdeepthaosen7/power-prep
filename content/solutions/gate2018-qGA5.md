**Answer: (A) 2.**

### The idea
Two small machines: F: subtract and square. G: subtract and drop the sign. Work from the **inside** out.

### This question, step by step
1. F(1, 3) = $(-2)^2 = 4$.
2. G(1, 3) = $|-2| = 2$.
3. G(4, 2) = $|4 - 2| = $ **2**, option **(A)**.

### Why not the others
- **(B) 4** is F(1, 3), or F(4, 2): using the wrong machine at the end. This is the main trap: look at the **outermost** letter: G.
- **(D) 36** and **(C) 6**: adding instead of subtracting: $4 + 2 = 6$, $6^2$.

So all options are results of typical slips: do it slowly on paper.

Just as in Java: g(f(1,3), g(1,3)): the arguments are calculated first.

Two facts about these machines:

- F = G²: $(a - b)^2 = |a - b|^2$
- the order of a and b does not matter in both

For F(F(1,3), G(1,3)) one would get 4, for G(F, F) = 0.

If you find it confusing, draw boxes: [1,3] → F → 4; [1,3] → G → 2; [4,2] → G → 2.

One mark for 20 seconds: such questions must not be lost by hurry.

```remember
Inside first; mind the **outer letter**.
```
