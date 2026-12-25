**Answer: (C) 1000 ohm.**

### The idea
A line and the earth below it form a long **capacitor**: two conductors with air between them. Even when no load is connected, some current flows through this capacitor. It is the **charging current**. The reactance that limits it is the **charging reactance** $X_c = \dfrac{1}{\omega C}$.

Now make the line twice as long. What happens?

Think of water pipes with small leaks. A longer pipe has **more leaks**. More leaks mean that water gets out **more easily**.

![Two pieces side by side: two roads to earth](fig:sol-jmapgcl-2023-70)

The second 100 km is another capacitor between the same line and the same earth. So the two are in **parallel**.

```formula
$C$ goes **up** with the length

$X_c = \dfrac{1}{\omega C}$ goes **down** with the length

$X_L = \omega L$ goes up with the length (in series)
```

### This question, step by step
1. 100 km: 2000 Ω.
2. 200 km: twice the capacitance.
3. $X_c = \dfrac{2000}{2} = 1000$ Ω. Option **(C)**.

So (charging reactance) × (length) stays constant: $2000 \times 100 = 1000 \times 200$ ✓

### Why not the others
- 4000 Ω would be right for the **series** reactance, which adds up along the line. It is not an option here, but it is the usual wrong thought.
- **(B) 3000** and **(D) 1500** are half-way guesses.
- **(A) 2000** says that the length does not matter.

**Why it matters:** a long line draws a large charging current. With light load this current raises the voltage at the far end. This is the **Ferranti effect**.

```remember
Series things **add** with length (R, $X_L$). Shunt reactance is **divided** by the length ($X_c$).
```
