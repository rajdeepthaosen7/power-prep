**Answer: (C) 205 V.**

### The idea
A **bridge rectifier** has four diodes. In the positive half cycle two of them carry the current, in the negative half cycle the other two. The load sees the current always in the **same direction**. So the negative humps are turned over.

The output is not flat like a battery. It goes up and down 100 times a second. The **DC value** is its **average height**.

![Every hump is turned up. The dashed line is the average](fig:sol-jmaegcl-2023-93)

### Where the formula comes from
Average height = area of one hump ÷ its width.

1. One hump of $V_m\sin\theta$ runs from $\theta = 0$ to $\pi$.
2. Area: $\displaystyle\int_0^\pi V_m\sin\theta\,d\theta = V_m\left[-\cos\theta\right]_0^\pi = V_m(1 + 1) = 2V_m$.
3. Width: $\pi$.

```formula
$$V_{dc} = \frac{2V_m}{\pi} = 0.637\,V_m$$
$V_m$ is the **peak** of the AC wave.
```

### This question, step by step
1. $V = 322\sin314t$. The number in front of the sine is the peak: $V_m = 322$ V.
2. $V_{dc} = \dfrac{2 \times 322}{3.14} = \dfrac{644}{3.14} = 205$ V. Option **(C)**.

314 rad/s only tells the frequency: $\dfrac{314}{2\pi} = 50$ Hz. The average does not depend on it.

### Why not the others
- **(A) 230** is near the r.m.s. value: $\dfrac{322}{\sqrt2} = 228$ V. It tells about heat, not about the average. The trap.
- **(D) 102** is $\dfrac{V_m}{\pi}$, the **half-wave** rectifier, where every second hump is missing.
- **(B) 335** is more than the peak. An average can never be higher than the peak.

```remember
From the **peak**: full wave $0.637V_m$, half wave $0.318V_m$. From the **r.m.s.**: full wave $0.9V$, half wave $0.45V$.
```
