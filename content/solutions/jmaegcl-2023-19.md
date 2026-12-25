**Answer: (A) $\dfrac12 I^2\dfrac{dL}{d\theta}$.**

### The idea
In a **moving-iron** meter the coil is fixed. The current in it makes a magnetic field, and the field moves a small piece of soft iron. The pointer is joined to the iron.

![The two kinds of moving-iron meter](fig:sol-jmaegcl-2023-19)

How strong is the turning force? Forces between iron pieces are hard to calculate directly. **Energy** gives an easier way.

### Where the formula comes from
A coil with inductance $L$ (henry) and current $I$ (ampere) stores energy in its field:

$$W = \frac12LI^2$$

When the iron moves further into the coil, the field can pass more easily. So $L$ becomes **larger**. The iron always moves in the direction that makes $L$ larger.

Let the iron turn by a small angle $d\theta$, and let $L$ grow by $dL$, while the current stays at $I$.

1. The flux linkage $LI$ grows, so a voltage appears in the coil. The supply has to push the current against it. The extra energy from the supply is $I \times d(LI) = I^2\,dL$.
2. The energy stored in the field grows by $\dfrac12I^2\,dL$. That is **half** of what came in.
3. The other half has nowhere to go but into **moving the iron**: work $= \dfrac12I^2\,dL$.
4. Work is torque × angle: $T_d\,d\theta = \dfrac12I^2\,dL$.

```formula
$$T_d = \frac12\,I^2\,\frac{dL}{d\theta}$$
$T_d$ is in newton metre when $\dfrac{dL}{d\theta}$ is in henry per radian.
```

This is option **(A)**. So the $\dfrac12$ is not decoration: half of the supply's extra energy stays in the field, half does the work.

### What the formula tells us
- $I$ is **squared**. Reverse the current and the torque keeps its direction. So the meter works on **both AC and DC**.
- Double the current and the torque becomes **four** times.
- The scale is **not uniform**. It is crowded at the low end.

### Why not the others
- **(C) $I^2\dfrac{dL}{d\theta}$** forgets that half the energy stays in the field. This is the trap.
- **(B) $I\dfrac{dL}{d\theta}$** and **(D) $\dfrac12I\dfrac{dL}{d\theta}$** have $I$ to the first power. Then the torque would reverse with the current, and the meter could not work on AC. Also, their unit is not that of a torque.

```remember
Energy $\dfrac12LI^2$ → torque $\dfrac12I^2\dfrac{dL}{d\theta}$. Just put $\dfrac{dL}{d\theta}$ in place of $L$.
```
