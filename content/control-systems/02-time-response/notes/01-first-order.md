## Order and type

```definition
For $G(s) = \dfrac{K(s+z_1)\cdots}{s^N(s+p_1)\cdots}$:
- **Order** = highest power of $s$ in the denominator (number of poles).
- **Type** = $N$, the number of poles **at the origin** (integrators) in the **open-loop** transfer function.
```

## First-order system

```formula
$$\frac{C(s)}{R(s)} = \frac{K}{\tau s + 1} \qquad\Rightarrow\qquad c(t) = K\left(1 - e^{-t/\tau}\right)\ \text{for a unit step}$$
$\tau$ = **time constant** = 1 / (pole magnitude). For $\dfrac{a}{s+a}$, $\tau = 1/a$.
```

```formula
| Time | Fraction of final value |
|---|---|
| $\tau$ | 63.2 % |
| $2\tau$ | 86.5 % |
| $3\tau$ | 95 % (5 % settling time) |
| $4\tau$ | 98 % (2 % settling time) |
| Rise time 10 % → 90 % | $2.2\tau$ |
```

```remember
- The gain $K$ changes **how high** the output goes, not **how fast**. $\dfrac{2}{s+1}$ still has $\tau = 1$ s, 98 % at 4 s.
- $Y(s) = \dfrac{100}{s(s+100)}$ → $\tau = 0.01$ s, $T_r = 0.022$ s, $T_s = 0.04$ s.
```

```example Time constant from data
:::given
Step response: final value 3; at 1.6 s the output is 1.65.
:::find
$\tau$ (try 2 s).
:::step Fraction reached at 1.6 s
$1.65/3 = 0.55$
:::step With $\tau = 2$: $e^{-1.6/2}$
$e^{-0.8} = 0.449$
:::step Fraction predicted
$1 - 0.449 = 0.551$ ✓
:::answer
$\tau = 2$ s. (Rule of thumb: find where the output is $0.632\times3 = 1.9$.)
```

## Dominant poles

```remember
- A pole far to the left (fast) dies out quickly. If the other poles are about 5× or more farther from the $j\omega$ axis, the slowest pole (**dominant pole**) decides the response.
- When you drop the fast part, **keep the DC gain** the same. $\dfrac{1}{s+1}\cdot\dfrac{s+40}{s+20}$ has DC gain $40/20 = 2$ → approximation $\dfrac{2}{s+1}$.
```

## Non-minimum phase and quick checks

```remember
- A zero in the **right half plane** (e.g. $s - 1$) makes the step response start in the **wrong direction**. Such systems are non-minimum phase.
- Steady state of a differential equation: put all derivatives = 0. $\ddot x + 6\dot x + 5x = 12(1 - e^{-2t})$ → $5x = 12$ → $x = 2.4$.
- Final value of a step response = $T(0)$; check it against the options first.
```

```watchout
- 98 % needs $4\tau$, not $2\tau$.
- Rise time is $2.2\tau$, not $\tau$.
```
