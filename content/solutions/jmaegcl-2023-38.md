**Answer: (B) 131 A.**

### The idea
The nameplate of a transformer says: 100 kVA, 11 kV/440 V, three-phase. Two rules for reading it:

- the kVA is for **all three** phases together,
- the voltages are **line** voltages.

![The same 100 kVA on both sides: 5.25 A at 11 kV, 131 A at 440 V](fig:sol-jmaegcl-2023-38)

```formula
$$S = \sqrt3\,V_L\,I_L \quad\Rightarrow\quad I_L = \frac{S}{\sqrt3\,V_L}$$
```

**Where does the √3 come from?** Three phases with $V_{ph}I_{ph}$ each: $S = 3V_{ph}I_{ph}$. In star $V_{ph} = \dfrac{V_L}{\sqrt3}$. And $\dfrac{3}{\sqrt3} = \sqrt3$.

### This question, step by step
1. The secondary is the 440 V side.
2. $I_2 = \dfrac{100\,000}{1.732 \times 440} = \dfrac{100\,000}{762} = 131$ A. Option **(B)**.

**Quick estimate:** at about 400 to 440 V three-phase, 1 kVA is about 1.3 to 1.4 A. So 100 kVA is about 131 A ✓

### Why not the others
- **(A) 75.76 A** is $\dfrac{100\,000}{3 \times 440}$: a 3 in place of √3. This is the main trap. (It would be the current **inside** a winding in delta.)
- **(C)** and **(D)** fit no correct formula.

A slip not in the list: $\dfrac{100\,000}{440} = 227$ A, the single-phase formula.

```remember
Three-phase: √3 with **line** values, 3 with **phase** values. Rule of thumb at 11 kV: 1 kVA ≈ 0.05 A; at 415 V: ≈ 1.4 A.
```

**Asked before (APSC):** JM AEGCL 2023 Q38.
