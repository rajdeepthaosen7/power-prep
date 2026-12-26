**Answer: (C) 1600 W and 5000 W.**

### The idea
A taxi has two costs. The **insurance** is the same, whether it drives or stands. The **petrol** depends on the driving.
- iron loss = insurance: the voltage is always there, so it stays
- copper loss = petrol: it depends on the current, and with its **square**, as heat is $I^2R$

```formula
$$P_{cu} \propto (\text{load})^2 \qquad P_{iron} = \text{constant}$$
```

### This question, step by step
1. Half load: the current is ½.
2. Copper: $\left(\dfrac12\right)^2 \times 6400 = \dfrac{6400}{4} = $ **1600 W**.
3. Iron: stays **5000 W**.

Option **(C)**.

![The copper loss grows as a parabola, the iron loss is a flat line (the best point in this drawing is another transformer's)](fig:sol-jmaegcl-2023-40)

### Why not the others
- **(B) 3200 and 5000** is the main trap: the copper loss halved and not quartered.
- **(A) 3200 and 2500**: both halved.
- **(D) 1600 and 2500**: copper right, but the iron halved, too.

**Fast way:** the iron must be 5000 → (B) or (C). The square → (C).

### Where is this transformer at its best?
$x = \sqrt{\dfrac{5000}{6400}} = \dfrac{70.7}{80} = 0.88$ → at 88% load. So it is made for places where the load is high all day long.

```remember
Half → **÷ 4**, iron stays. The same question came in AEGCL 2023 (1000 W, 500 W) and AE PHE 2024 (one-third).
```

**Asked before (APSC):** JM AEGCL 2023 Q40.
