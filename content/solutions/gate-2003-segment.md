**Answer: (B) $32\sin2t$.**

### The idea
Everything meets at the middle point. What flows in must flow out (KCL). Three branches are known. The fourth is the inductor. When we have its current, its voltage is only one more step.

### This question, step by step
1. Source: 2 A **into** the point.
2. Resistor: $\dfrac{5}{5} = 1$ A **into** the point.
3. Capacitor (1 F): $i_C = \dfrac{d}{dt}(4\sin2t) = 8\cos2t$, **out** of the point.
4. So down through the inductor goes what is left: $i_L = 2+1-8\cos2t = 3-8\cos2t$ A.
5. $v_L = L\dfrac{di_L}{dt} = 2\times16\sin2t = 32\sin2t$ V. Option **(B)**.

### Why not the others
- **(A) $3-8\cos2t$** is the inductor **current**. The trap: one stops a step too early.
- **(C) $16\sin2t$** forgets the 2 H.
- **(D)** has the shape of a current, not of its slope.

```remember
The steady 2 A and 1 A vanish: the slope of a constant is zero. **DC through an inductor gives no voltage.**
```
