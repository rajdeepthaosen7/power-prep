**Answer: (A) 4.**

### The idea
The field in the stator can turn only with certain speeds, like the steps of a stair: 3000, 1500, 1000, 750 ... The rotor always runs a **little below** one of these steps. So look for the step that lies **just above** the given speed.

![1440 lies just below the step of 1500](fig:sol-jmapgcl-2023-93)

```formula
$$N_s = \frac{120f}{P} = \frac{6000}{P} \quad\text{(at 50 Hz)}$$
```

### This question, step by step
1. Given: 1440 r.p.m.
2. The step just above: **1500**.
3. $P = \dfrac{6000}{1500} = $ **4**. Option **(A)**.

Slip: $\dfrac{60}{1500} = 4\%$. A normal value ✓

### Why not the others
- **(C) 6 poles**: step 1000. The motor cannot run faster than its field.
- **(D) 8 poles**: step 750. The same.
- **(B) 5**: poles come in pairs, N and S. An odd number does not exist. The main trap is to divide 6000 by 1440 = 4.17 and to be unsure whether to go up or down.

And 2 poles? Step 3000: the slip would be 52%. No motor runs so.

```remember
At 50 Hz: 2 → **3000**, 4 → **1500**, 6 → **1000**, 8 → **750**, 10 → **600**, 12 → **500**. Know this row, and such questions take three seconds.
```

**Asked before (APSC):** JM APGCL 2023 Q93.
