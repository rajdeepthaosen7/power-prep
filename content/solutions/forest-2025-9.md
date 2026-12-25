**Answer: (C) 1.**

### The idea
How does the inductance of a coil depend on its number of turns? Double the turns. Then two things happen:

1. The same current makes **twice** the flux (twice the ampere-turns).
2. This flux passes through **twice** as many turns.

$2 \times 2 = 4$. So the inductance goes with the **square** of the turns:

```formula
$$L = \frac{\mu N^2A}{l} \quad\Rightarrow\quad \frac{L_1}{L_2} = \left(\frac{N_1}{N_2}\right)^2$$

$$\frac{N_1}{N_2} = \sqrt{\frac{L_1}{L_2}}$$
(both coils on the same kind of core)
```

![Equal inductances on one core mean equal turns](fig:sol-forest-2025-9)

### This question, step by step
1. $L_1 = L_2 = 0.6$ H.
2. $\dfrac{N_1}{N_2} = \sqrt{\dfrac{0.6}{0.6}} = \sqrt1 = 1$. Option **(C)**.

### And the 0.8?
The coupling coefficient $K = 0.8$ is there to confuse you. It tells how much flux the coils **share**. It is needed only for the mutual inductance: $M = 0.8 \times \sqrt{0.6 \times 0.6} = 0.48$ H. It says nothing about the turns.

In an exam not every given number must be used. Ask first which formula belongs to the question, then take only what it needs.

### Why not the others
- **(A) 4, (B) 2, (D) 0.5** would need different inductances. For example a turn ratio of 2 needs $L_1 = 4L_2$.

```remember
$L \propto N^2$. Same core, same $L$ → same turns. $K$ is only for $M$.
```
