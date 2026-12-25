**Answer: (C) lead the current to the moving coil as well as provide the controlling torque.**

### The idea
Build a moving coil meter in your mind. A light coil sits between the poles of a magnet. Send a current through it and it turns.

**First problem.** With nothing to hold it back, even a tiny current would turn the coil right to the end of the scale. The meter could say "there is a current", but not **how much**.

So fix a spiral spring to the spindle. The more the coil turns, the harder the spring pushes back. The pointer stops where the two pushes are equal. A bigger current needs a bigger push-back, so it stops further along. This push-back is the **controlling torque**:

```formula
$$T_c = k\,\theta$$
$k$ is the stiffness of the spring, $\theta$ the angle turned.
```

**Second problem.** The coil turns, so how do we bring current to it? Fixed copper wires would twist and disturb it. But the springs are already joined to the coil, and they are metal. So let the current **come in through one spring and go out through the other**.

![How a PMMC meter is built](fig:sol-jmapgcl-2023-14)

One part, two jobs. That is option **(C)**.

### Why two springs, and why phosphor bronze
- The two springs are wound in **opposite** directions. When the room gets warm, both grow a little, and their effects cancel. The zero mark does not shift.
- **Phosphor bronze** is not magnetic, has a low resistance and does not get tired easily.

### Why not the others
- **(A) provide controlling torque** is true, but it is only half of the story. When one option is true and another is more complete, choose the complete one. This is the trap.
- **(B) provide damping torque:** damping stops the pointer from swinging to and fro. It comes from eddy currents in the aluminium frame of the coil (or from air vanes in other meters), not from springs.
- **(D) provide linear deflection:** a uniform scale comes from the **radial field** of the magnet together with $T_c \propto \theta$. The spring alone does not make it.

```remember
Spiral springs in a moving coil meter: **hold back** and **carry current**. That is why a snapped spring gives a reading of zero.
```
