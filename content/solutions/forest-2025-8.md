**Answer: (D) 270 W.**

### The idea
A current that changes with time gives changing heat. The average heat per second in a resistor is

```formula
$$P = I_{rms}^2\,R$$

$I_{rms}^2$ is the average of $i^2$ over one period.
```

So the only job is to find the average of $i^2$ for this sawtooth.

### Where the $\sqrt3$ comes from
In each period the current rises in a straight line from 0 to the peak $I_m$, in time $T$. So $i = I_m\dfrac tT$.

1. Square it: $i^2 = I_m^2\dfrac{t^2}{T^2}$.
2. Average it over the period: $\dfrac1T\displaystyle\int_0^T I_m^2\frac{t^2}{T^2}\,dt = \dfrac{I_m^2}{T^3} \times \dfrac{T^3}{3}$.
3. So the average of $i^2$ is $\dfrac{I_m^2}{3}$, and $I_{rms} = \dfrac{I_m}{\sqrt3}$.

The 3 comes from $\int t^2dt = t^3/3$. It does not depend on how long $T$ is.

![Any straight ramp has r.m.s. value equal to peak divided by root 3](fig:sol-forest-2025-8)

### This question, step by step
1. Peak current $I_m = 9$ A.
2. $I_{rms}^2 = \dfrac{9^2}{3} = \dfrac{81}{3} = 27$ A².
3. $P = 27 \times 10 = 270$ W. Option **(D)**.

You never need $I_{rms} = 5.196$ A itself, because the formula wants its square.

### Why not the others
- **Using the average current:** $I_{avg} = 9/2 = 4.5$ A gives $4.5^2 \times 10 = 202.5$ W. Wrong, because heat depends on $i^2$, and it is not even an option.
- **(C) 135 W** is exactly half of the right answer. It comes from putting an extra factor of 2, as in a sine wave.
- **(A) and (B)** come from other wrong mixtures of 9, 3 and 10.

```remember
R.m.s. values: square wave = peak, sine = peak$/\sqrt2$, triangle or sawtooth = peak$/\sqrt3$. The 3 s period was not needed.
```
