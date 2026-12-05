## Blondel's theorem

```definition
In an $n$-wire system, total power can be measured with **$n - 1$ wattmeters**, each current coil in one line and each pressure coil between that line and the common (last) line.
```

So a 3-phase **3-wire** system (balanced or unbalanced) needs **2** wattmeters; a 3-phase **4-wire** system needs **3**. One wattmeter is enough only for a balanced load.

## Two-wattmeter method (balanced load)

With line voltage $V_L$, line current $I_L$ and load angle $\phi$:

```formula
$$W_1 = V_LI_L\cos(30^\circ - \phi), \qquad W_2 = V_LI_L\cos(30^\circ + \phi)$$

$$P = W_1 + W_2, \qquad \tan\phi = \sqrt3\,\frac{W_1 - W_2}{W_1 + W_2}$$
```

```formula
| Power factor | Readings |
|---|---|
| 1 ($\phi = 0$) | $W_1 = W_2$ |
| 0.866 ($\phi = 30^\circ$) | one reads **twice** the other |
| 0.5 ($\phi = 60^\circ$) | one reads **zero** |
| below 0.5 | one reads **negative** (reverse its CC and subtract) |
| 0 ($\phi = 90^\circ$) | equal and opposite; total 0 |
```

```example Readings 100 W and 250 W
:::given
$W_1 = 250$ W, $W_2 = 100$ W.
:::find
Power factor.
:::step Difference over sum
$\dfrac{250-100}{250+100} = \dfrac{150}{350} = 0.4286$
:::step Times $\sqrt3$
$1.732\times0.4286 = 0.742 = \tan\phi$
:::step Angle
$\phi = 36.6^\circ$
:::answer
pf $= \cos36.6^\circ = 0.803$. Total power $= 350$ W.
```

```example Readings from power and pf
:::given
5 kW balanced load, pf 0.707 ($\phi = 45^\circ$).
:::find
Each reading.
:::step Sum
$W_1 + W_2 = 5$ kW
:::step Difference ($\tan45^\circ = 1$)
$W_1 - W_2 = 5\times1/\sqrt3 = 2.887$ kW
:::step Add the two lines and halve
$W_1 = (5 + 2.887)/2 = 3.94$ kW
:::step Subtract
$W_2 = 5 - 3.94 = 1.06$ kW
:::answer
3.94 kW and 1.06 kW.
```

```example Readings from $V$, $I$ and $\phi$
:::given
415 V, 20 A, $\phi = 30^\circ$ lagging.
:::find
$W_1$, $W_2$.
:::step $V_LI_L$
$415\times20 = 8300$
:::step $W_1 = 8300\cos0^\circ$
$8300$ W
:::step $W_2 = 8300\cos60^\circ$
$4150$ W
:::answer
8.3 kW and 4.15 kW (ratio 2:1 ✓ for pf 0.866).
```

```watchout
- Forgetting $\sqrt3$ in $\tan\phi$ is the most common slip.
- A negative reading is real power flowing "backwards" in that meter; keep its sign when you add.
```
