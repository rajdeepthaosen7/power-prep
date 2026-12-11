## How many wattmeters?

A three-phase load could be measured with three wattmeters, one per phase. But fewer will do.

```definition
**Blondel's theorem:** In an $n$-wire system, the total power can be measured with **$n - 1$ wattmeters**. Each current coil is in one line; each pressure coil is connected from that line to a **common** line (the line that has no current coil).
```

```formula
| System | Wattmeters needed (balanced or unbalanced) |
|---|---|
| 1-phase, 2-wire | 1 |
| 3-phase, **3-wire** | **2** |
| 3-phase, 4-wire | 3 |
```

Only for a **balanced** load can a single wattmeter give the total (reading × 3, with an artificial star point).

Why $n - 1$ works: we can take any point as the common reference for the pressure coils. If we choose one of the lines, the wattmeter on that line would have zero voltage on its PC and read zero, so it can be removed.

## Two-wattmeter method: why the sum is the total power

Let the lines be R, Y, B. $W_1$ has its CC in line R and its PC between R and B; $W_2$ has its CC in Y and its PC between Y and B (B is the common line).

In terms of instantaneous values:
$$W_1 + W_2 = i_R(v_R - v_B) + i_Y(v_Y - v_B) = i_Rv_R + i_Yv_Y - v_B(i_R + i_Y)$$
In a 3-wire system $i_R + i_Y + i_B = 0$, so $-(i_R + i_Y) = i_B$:
$$W_1 + W_2 = v_Ri_R + v_Yi_Y + v_Bi_B = \text{total power}$$

This works for **any** load, balanced or not, star or delta.

## Readings for a balanced load

For a balanced load with line voltage $V_L$, line current $I_L$ and load angle $\phi$ (lagging), work out the angle between each PC voltage and CC current. It comes out as $30^\circ - \phi$ for one meter and $30^\circ + \phi$ for the other:

```formula
$$W_1 = V_LI_L\cos(30^\circ - \phi), \qquad W_2 = V_LI_L\cos(30^\circ + \phi)$$
$$W_1 + W_2 = \sqrt3V_LI_L\cos\phi = P \qquad W_1 - W_2 = V_LI_L\sin\phi$$
$$\tan\phi = \sqrt3\,\frac{W_1 - W_2}{W_1 + W_2}$$
```

(The sum uses $\cos(A - B) + \cos(A + B) = 2\cos A\cos B$ with $A = 30^\circ$: $2\cos30^\circ = \sqrt3$. The difference uses $2\sin A\sin B$ with $2\sin30^\circ = 1$.)

Also, $\sqrt3(W_1 - W_2) = \sqrt3V_LI_L\sin\phi$ = total **reactive** power $Q$.

## How the readings change with power factor

Put values of $\phi$ into the two formulas:

```formula
| pf | $\phi$ | $W_1$ ∝ cos(30° − φ) | $W_2$ ∝ cos(30° + φ) | So |
|---|---|---|---|---|
| 1 | 0° | cos 30° | cos 30° | $W_1 = W_2$ |
| 0.866 | 30° | cos 0° = 1 | cos 60° = 0.5 | $W_1 = 2W_2$ |
| 0.5 | 60° | cos(−30°) | cos 90° = 0 | $W_2 = 0$ |
| below 0.5 | > 60° | positive | **negative** | one reads backwards |
| 0 | 90° | cos(−60°) = 0.5 | cos 120° = −0.5 | equal and opposite, total 0 |
```

```remember
- Equal readings → pf 1. One twice the other → pf 0.866 ($\phi = 30^\circ = \pi/6$). One zero → pf 0.5. Equal and opposite → pf 0.
- A wattmeter that tries to read **backwards** (down-scale): reverse its **current-coil** connections, read it, and take that reading as **negative** when adding.
```

```example Readings 100 W and 250 W
:::given
$W_1 = 250$ W, $W_2 = 100$ W (balanced load).
:::find
Power factor.
:::step Difference and sum
$\dfrac{250 - 100}{250 + 100} = \dfrac{150}{350} = 0.4286$
:::step Multiply by $\sqrt3$
$1.732\times0.4286 = 0.742$
:::step $\phi = \tan^{-1}0.742$
$36.6^\circ$
:::step $\cos36.6^\circ$
$0.803$
:::answer
pf = 0.803. (Total power 350 W.)
```

```example Readings from power and pf
:::given
Balanced load: 5 kW at pf 0.707 ($\phi = 45^\circ$, $\tan\phi = 1$).
:::find
Each reading.
:::step Sum
$W_1 + W_2 = 5$ kW
:::step From $\tan\phi$: $W_1 - W_2 = (W_1 + W_2)\tan\phi/\sqrt3$
$5\times1/1.732 = 2.887$ kW
:::step Add the two equations and halve
$W_1 = (5 + 2.887)/2 = 3.94$ kW
:::step Subtract
$W_2 = 5 - 3.94 = 1.06$ kW
:::answer
3.94 kW and 1.06 kW.
```

```example One reads half the other
:::given
Both positive; one is half the other.
:::find
pf.
:::step Let $W_2 = 1$, $W_1 = 2$: ratio of difference to sum
$\dfrac{2-1}{2+1} = \dfrac13$
:::step Times $\sqrt3$
$\tan\phi = \dfrac{\sqrt3}{3} = \dfrac{1}{\sqrt3}$
:::answer
$\phi = 30^\circ$, pf = 0.866.
```

![Two-wattmeter readings as the power factor angle changes](fig:me3-twowatt)

## How the exam asks it

```remember
- Blondel: $n - 1$ wattmeters; 3-phase 3-wire → 2 (balanced or unbalanced).
- $P = W_1 + W_2$; $\tan\phi = \sqrt3(W_1 - W_2)/(W_1 + W_2)$; $Q = \sqrt3(W_1 - W_2)$.
- pf 1: equal; 0.866: 2:1; 0.5: one zero; below 0.5: one negative; 0: equal and opposite.
```

```watchout
- Don't forget $\sqrt3$ in $\tan\phi$.
- Keep the minus sign of a reversed reading when adding.
```

**Typical GATE-style question:** In the two-wattmeter method on a balanced load, one wattmeter reads zero. The power factor is (A) 1 (B) 0.866 (C) 0.5 (D) 0. Answer: (C)
