## Why compensate?

When gain adjustment alone cannot meet both the transient specs (overshoot, speed) and the steady-state spec (error), we add a **compensator** — a small network or controller in the loop that reshapes the frequency response.

## Lead compensator

```formula
$$G_c(s) = \frac{1 + aTs}{1 + Ts},\ a > 1 \quad\text{or}\quad \frac{s + z}{s + p},\ z < p$$
The **zero is nearer the origin** than the pole → positive phase (lead).
Maximum phase lead: $$\sin\phi_m = \frac{a - 1}{a + 1}, \qquad \omega_m = \frac{1}{T\sqrt a} = \sqrt{zp}$$
At $\omega_m$ the gain added is $10\log a$ dB.
```

```remember
Effects of **lead**: increases phase margin and **bandwidth** → **faster response** (smaller rise time) and **less overshoot**; it is a **high-pass** filter, so it passes more noise. Steady-state error is not improved much.
```

```example Maximum lead
:::given
$G_c(s) = \dfrac{1 + 0.4s}{1 + 0.1s}$.
:::find
Maximum phase lead and where it occurs.
:::step $a = 0.4/0.1$, $T = 0.1$
$a = 4$
:::step $\sin\phi_m = (4 - 1)/(4 + 1)$
$0.6$ → $\phi_m = 36.9^\circ$
:::step $\omega_m = 1/(T\sqrt a) = 1/(0.1\times2)$
$5$ rad/s
:::answer
**36.9° at 5 rad/s.**
```

## Lag compensator

```formula
$$G_c(s) = \frac{1 + Ts}{1 + bTs},\ b > 1 \quad\text{or}\quad \frac{s + z}{s + p},\ p < z$$
The **pole is nearer the origin** → phase lag; a **low-pass** filter.
```

```remember
Effects of **lag**: raises low-frequency gain → **smaller steady-state error**; lowers bandwidth → **slower response**; little change in PM if placed well below crossover. Reduces noise.
```

```example Lead or lag?
:::given
$C_1 = \dfrac{10(s + 1)}{s + 10}$, $C_2 = \dfrac{s + 10}{10(s + 1)}$, $C_3 = \dfrac{1 + 0.5s}{1 + s}$.
:::find
Type of each.
:::step $C_1$: zero $-1$, pole $-10$ (zero nearer origin)
lead
:::step $C_2$: zero $-10$, pole $-1$
lag
:::step $C_3$: zero $-2$, pole $-1$ (pole nearer origin)
lag
:::answer
**$C_1$ lead; $C_2$ and $C_3$ lag.**
```

## Lag–lead compensator

Combines both: lag part for steady-state accuracy, lead part for speed and stability margin. Like a **PID** controller.

## Realising compensators

An RC network with $R_1 \parallel C$ in series and $R_2$ to ground gives a lead network:
$$\frac{V_o}{V_i} = \frac{R_2}{R_1 + R_2}\cdot\frac{1 + R_1Cs}{1 + \frac{R_1R_2}{R_1 + R_2}Cs}$$
Swapping the positions gives a lag network. Op-amp circuits are used when gain is also needed.
