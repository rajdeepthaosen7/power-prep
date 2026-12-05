## What a travelling wave is

When lightning strikes a line, or a breaker closes, the voltage does not appear everywhere at once. A **surge** (a step or impulse of voltage) runs along the line at nearly the speed of light, with current $i = v/Z_c$ travelling with it. The line behaves like a resistance $Z_c$ to this wave.

```example Lightning stroke on a line
:::given
A stroke injects 10 kA (peak) into a line with $Z_c = 250\ \Omega$.
:::find
Voltage of each travelling wave.
:::step The current splits: half goes each way
$I/2 = 10/2 = 5$ kA
:::step Each wave sees $Z_c$
$V = 5\ \text{kA} \times 250\ \Omega$
:::step Multiply
$V = 1250$ kV
:::answer
1250 kV in each direction. Sense check: the line looks like two $Z_c$ in parallel ($125\ \Omega$), and $10\ \text{kA}\times125 = 1250$ kV.
```

## Reflection and transmission at a junction

When the wave reaches a point where the impedance changes (line end, cable joint, transformer), part of it is **reflected** and part **transmitted**.

```formula
$$\Gamma_v = \frac{Z_2 - Z_1}{Z_2 + Z_1}\ (\text{reflected} = \Gamma_v V), \qquad \tau_v = \frac{2Z_2}{Z_1 + Z_2}\ (\text{transmitted} = \tau_v V)$$

$Z_1$ = the line the wave comes from, $Z_2$ = what it meets. Always $\tau_v = 1 + \Gamma_v$.
```

```formula
| End of line | $Z_2$ | $\Gamma_v$ | Voltage at the end |
|---|---|---|---|
| Open circuit | $\infty$ | $+1$ | **doubles** ($2V$) |
| Short circuit | 0 | $-1$ | zero |
| Matched ($Z_2 = Z_1$) | $Z_c$ | 0 | $V$ (no reflection) |
| Inductor (first instant) | acts open | $+1$ | $2V$ |
| Capacitor (first instant) | acts short | $-1$ | 0 |
```

```example Line meets a cable
:::given
Overhead line $Z_1 = 400\ \Omega$ joined to a cable $Z_2 = 100\ \Omega$; incoming surge 50 kV.
:::find
Transmitted and reflected waves.
:::step Transmission factor
$\tau = 2\times100/(400+100) = 200/500 = 0.4$
:::step Transmitted wave
$0.4\times50 = 20$ kV
:::step Reflection factor
$\Gamma = (100-400)/(100+400) = -300/500 = -0.6$
:::step Reflected wave
$-0.6\times50 = -30$ kV
:::answer
Transmitted 20 kV, reflected −30 kV. Check: $50 + (-30) = 20$ ✓ (voltage is the same on both sides of the junction).
```

```remember
- An inductor (reactor, transformer winding) does not let its current change suddenly, so at the first instant it behaves like an **open circuit**: the voltage there **doubles**. Later it settles towards a short (DC).
- A capacitor at the end behaves like a **short** at the first instant: voltage 0, then it charges up.
- A cable has a low $Z_c$, so a short cable section in front of a substation **reduces** the surge voltage reaching the equipment.
```

```watchout
- The reflected wave of a line → cable junction is **negative**; the transmitted wave is the one asked as "voltage at the junction".
- Use $Z_1$ = side the wave comes **from**.
```
