**Answer: (A) high gain.**

### The idea
A transistor has three legs, so one of them must be shared by the input and the output. The shared leg gives the circuit its name, and each choice has its own character.

In the **common emitter** circuit the signal goes in at the **base** and comes out at the **collector**.
- **Current:** the base takes only a small current. The collector passes $\beta$ times as much, often 100 times.
- **Voltage:** this large collector current flows through $R_C$ and makes a large voltage there.

So the circuit is strong in current **and** in voltage. The other two are strong in only one of them.

```formula
$$A_i = \beta,\qquad A_v = -\frac{\beta R_C}{r_\pi}$$
$r_\pi$ = input resistance of the base. The minus sign means that the output is upside down (180°).
```

### This question
High gain in current and voltage, so the highest power gain of the three. Option **(A)**.

### Why not the others
- **(B) low gain** is the trap for those who think of the **common base** (current gain just below 1) or the **common collector** (voltage gain just below 1).
- **(C) negligible** and **(D) no gain:** then it would not be used as an amplifier, and this is the most used amplifier circuit of all.

```remember
**CE:** current and voltage gain both high, output turned by 180°. **CB:** no current gain. **CC (emitter follower):** no voltage gain.
```

**Asked before (APSC):** JM APGCL 2023 Q76.
