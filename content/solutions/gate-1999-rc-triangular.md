**Answer: (D) the wave that jumps up, rises along a slope, jumps down and falls along a slope.**

### The idea
In a parallel circuit both parts get the **same voltage**, and the source gives the **sum** of the two currents. So find each current alone, then add the pictures.

- A **resistor** copies the voltage: $i_R = \dfrac{v}{R}$.
- A **capacitor** looks at the **slope** of the voltage: $i_C = C\dfrac{dv}{dt}$. A steady climb gives a constant current.

![A triangle voltage: the resistor current is a triangle, the capacitor current is a square wave, and their sum jumps and slopes](fig:sol-gate-1999-rc-triangular)

```formula
$$i = \frac{v}{R} + C\,\frac{dv}{dt}$$
```

### This question, step by step
1. Frequency 0.5 Hz means one full cycle takes 2 s. The voltage climbs from −1 V to +1 V in 1 s, then falls back in 1 s.
2. **Slope:** 2 V in 1 s, so $+2$ V/s when climbing and $-2$ V/s when falling.
3. **Resistor current:** the same triangle, between −1 A and +1 A.
4. **Capacitor current:** $1 \times (\pm2) = \pm2$ A, a square wave.
5. **Sum while climbing:** $2 + (\text{from } -1 \text{ to } +1)$, so it goes from 1 A to 3 A along a slope.
6. **Sum while falling:** $-2 + (\text{from } +1 \text{ to } -1)$, so it goes from −1 A to −3 A.
7. At each corner of the triangle it jumps by 4 A. This is picture **(D)**.

### Why not the others
Look for two marks: **jumps** (from the capacitor) and **sloping tops that move away from zero** (from the resistor).
- A plain triangle has no jumps. It would be the resistor alone.
- A plain square wave has flat tops. It would be the capacitor alone.
- Tops that slope the other way would mean that the resistor current is subtracted.

```remember
Capacitor: slope of $v$. Inductor: slope of $i$. Triangle in → square out. In parallel add currents, in series add voltages.
```
