**Answer: (C) an ideal impulse.**

### The idea
An inductor is like a heavy cart. To keep it rolling evenly on a smooth road you need **no** push. But to get it from rest to full speed **in no time**, you need one hammer blow: an impulse.

Here the current must be constant from the first moment. So it jumps from 0 to $I$. And then it stays, with no voltage.

```formula
$$v = L\frac{di}{dt}:\quad i = I\,u(t)\Rightarrow v = LI\,\delta(t)$$
```

### This question
One blow at $t = 0$, then zero. Option **(C)**.

### Why not the others
- **(A) constant voltage** is the trap: *constant voltage, constant current* holds for a **resistor**. On an ideal inductor a constant voltage makes the current grow evenly, $i = \frac{V}{L}t$, without end.
- **(B)** gives a current that grows as $t^2$. **(D)** a current that grows as $e^t$.

```remember
Inductor: impulse in $v$ → step in $i$. Step in $v$ → ramp in $i$. The area of the impulse is $LI$, in volt-second.
```
