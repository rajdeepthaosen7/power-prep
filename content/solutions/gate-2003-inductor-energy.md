**Answer: (C) 132 J.**

### The idea
A real coil is two things in one: a **resistance** (its wire) and an **inductance** (its magnetic field). Energy goes into both, but they treat it differently.

- The resistance turns it into **heat**. It is lost for ever.
- The inductance **stores** it in the magnetic field. It can be given back later.

"Energy absorbed by the coil" means both together.

![The current rises to 6 A in 2 s and stays there](fig:sol-gate-2003-inductor-energy)

```formula
$$W = \underbrace{\int i^2R\,dt}_{\text{heat}} + \underbrace{\frac12LI^2}_{\text{stored}}$$
The stored part depends only on the **final** current.
```

### This question, step by step
The current is $i = 3t$ from 0 to 2 s, and then 6 A up to 4 s.

1. **Stored at 4 s:** $\frac12 \times 2 \times 6^2 = 36$ J.
2. **Heat, 2 s to 4 s:** the current is steady. $6^2 \times 1 \times 2 = 72$ J.
3. **Heat, 0 to 2 s:** the current is a ramp. The mean square of a ramp is one third of the peak square: $\dfrac{36}{3} = 12$. Heat $= 12 \times 1 \times 2 = 24$ J.
4. Total: $36 + 72 + 24 = 132$ J. Option **(C)**.

### Why not the others
- **(D) 168 J** counts the stored 36 J twice ($132 + 36$).
- **(A) 144 J** is $36 \times 1 \times 4$: heat only, as if the current were 6 A all the time.
- **(B) 98 J** is close to the heat alone ($72 + 24 = 96$). The stored energy was forgotten.

**Sense check:** heat alone is 96 J, so the answer must be more than 96.

```remember
Ramp: mean square = peak²/3. Steady: peak². Stored energy: look only at the last value of the current.
```
