## What a transient is

When a switch opens or closes, a circuit moves from one steady state to another. In a purely resistive circuit this happens instantly. But inductors and capacitors **store energy**, and stored energy cannot change in zero time. So for a short while the currents and voltages follow a changing path: the **transient**. After it dies out, the circuit is in its new **steady state**.

```definition
- $t = 0^-$: the instant just **before** switching (old steady state).
- $t = 0^+$: the instant just **after** switching.
- $t = \infty$: the new steady state.
```

## The two continuity rules

```formula
| Element | Stored energy | Cannot jump | Can jump |
|---|---|---|---|
| Inductor | $\tfrac12Li^2$ | **current** $i_L$ | voltage $v_L$ |
| Capacitor | $\tfrac12Cv^2$ | **voltage** $v_C$ | current $i_C$ |
$$i_L(0^+) = i_L(0^-), \qquad v_C(0^+) = v_C(0^-)$$
```

Why: $v_L = L\,di/dt$. A sudden jump in current would need infinite voltage. Likewise $i_C = C\,dv/dt$: a jump in capacitor voltage would need infinite current.

## How L and C behave at the special instants

```formula
| Element | At $t = 0^+$ (if it held no energy before) | At $t = 0^+$ (if it held energy) | In DC steady state |
|---|---|---|---|
| Inductor | **open circuit** ($i = 0$) | current source of $i_L(0^-)$ | **short circuit** |
| Capacitor | **short circuit** ($v = 0$) | voltage source of $v_C(0^-)$ | **open circuit** |
```

```remember
"An uncharged capacitor starts as a short and ends as an open; an un-energised inductor starts as an open and ends as a short."
```

```example Step into a series RL circuit
:::given
A unit step voltage is applied at $t = 0$ to series R–L with zero initial current.
:::find
Voltage across R at $0^+$, and the steady state.
:::step $i(0^+) = i(0^-)$
$0$
:::step $v_R(0^+) = R\times0$
$0$ — all the step appears across L
:::step Steady state: L is a short
$i(\infty) = 1/R$, $v_R = 1$, $v_L = 0$
:::answer
$v_R(0^+) = 0$. The current never oscillates (only one energy store) and it does not fall back to zero; the inductor ends up storing $\tfrac12L(1/R)^2$.
```

```example Final capacitor voltage
:::given
20 V source, switch, 10 Ω series, then 10 Ω in parallel with 20 µF; capacitor initially uncharged.
:::find
$v_C(\infty)$ and the time constant.
:::step Steady state: capacitor open → divider
$20\times\dfrac{10}{10 + 10} = 10$ V
:::step Resistance seen by C (source shorted): 10 ∥ 10
$5\ \Omega$
:::step $\tau = RC = 5\times20\times10^{-6}$
$100\ \mu$s
:::answer
$v_C(\infty) = 10$ V, $\tau = 100\ \mu$s.
```

![How L and C look just after switching and long after](fig:ec5-lc)

## Integral and derivative relations

```formula
$$v_L = L\frac{di}{dt}\ \Leftrightarrow\ i_L(t) = \frac1L\int_0^tv_L\,dt + i_L(0)$$
$$i_C = C\frac{dv}{dt}\ \Leftrightarrow\ v_C(t) = \frac1C\int_0^ti_C\,dt + v_C(0)$$
```

```example Inductor current from a given voltage
:::given
$v(t) = 12t^2$ V across a 1 H inductor, $i(0) = 0$.
:::find
$i(t)$.
:::step $\int_0^t12t^2\,dt$
$4t^3$
:::step Divide by $L = 1$
$4t^3$
:::answer
$i(t) = 4t^3$ A.
```

## Initial derivatives

To find $di/dt$ at $0^+$, find $v_L(0^+)$ from KVL, then divide by L: $\dfrac{di_L}{dt}(0^+) = \dfrac{v_L(0^+)}{L}$. Similarly $\dfrac{dv_C}{dt}(0^+) = \dfrac{i_C(0^+)}{C}$.

```example di/dt at switching
:::given
$V = 10$ V switched onto series $R = 2\ \Omega$, $L = 0.5$ H; $i(0^-) = 0$.
:::find
$di/dt$ at $0^+$.
:::step $i(0^+) = 0$ → no drop on R
$v_L(0^+) = 10$ V
:::step $di/dt = v_L/L = 10/0.5$
$20$ A/s
:::answer
20 A/s (= $V/L$).
```

## How the exam asks it

```remember
- $i_L$ and $v_C$ are continuous at switching.
- Uncharged C: short at $0^+$, open at ∞. Un-energised L: open at $0^+$, short at ∞.
- $di_L/dt(0^+) = v_L(0^+)/L$; $dv_C/dt(0^+) = i_C(0^+)/C$.
```

```watchout
- Capacitor **current** and inductor **voltage** can jump.
- In DC steady state, replace C by an open and L by a short before solving.
```

**Typical GATE-style question:** An uncharged capacitor in series with 10 Ω is switched onto 20 V at $t = 0$. The current at $t = 0^+$ is (A) 0 (B) 2 A (C) 20 A (D) infinite. Answer: (B), the capacitor acts as a short.
