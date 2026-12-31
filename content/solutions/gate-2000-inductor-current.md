**Answer: (D) $4t^3$.**

### The idea
For an inductor, the voltage tells how **fast** the current changes. If we know how fast at every moment and want the current itself, we must add up all the small changes: **integrate**.

```formula
$$v = L\frac{di}{dt}\ \Rightarrow\ i = \frac1L\int_0^tv\,dt$$
```

### This question, step by step
$i = \dfrac11\displaystyle\int_0^t12t^2\,dt = \frac{12t^3}{3} = 4t^3$ A. Option **(D)**.

**Quick check:** the slope of $4t^3$ is $12t^2$ ✓ It is easier to test the options in this way than to integrate.

### Why not the others
- **(B) $24t$** is the derivative of the voltage. That is the rule of a **capacitor** current. The great trap.
- **(C) $12t^3$** integrates but forgets to divide by 3.
- **(A) $12t$** simply lowers the power.

```remember
Inductor: $i$ = **integral** of $v$. Capacitor: $i$ = **derivative** of $v$ (times C). With each integration the power of $t$ goes up by one.
```

**Asked before (APSC):** UTO 2025 Q21, the same question. The paper printed option (D) as $4t^2$, a misprint for $4t^3$; the official key is (D).
