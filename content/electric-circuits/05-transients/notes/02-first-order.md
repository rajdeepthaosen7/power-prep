## First-order circuits

A circuit with **one** energy store (one L or one C, possibly with many resistors and DC sources) is described by a first-order differential equation. Every current and voltage in it follows the same simple shape.

## Charging a capacitor

A DC source $V$ is switched onto series $R$–$C$ (capacitor initially uncharged). KVL: $V = Ri + v_C$ with $i = C\,dv_C/dt$:

$$RC\frac{dv_C}{dt} + v_C = V$$

```formula
$$v_C(t) = V\left(1 - e^{-t/RC}\right), \qquad i(t) = \frac VR e^{-t/RC}, \qquad \tau = RC$$
```

At $t = \tau$ the capacitor is at 63.2 % of $V$; after $5\tau$ it is practically full (99.3 %).

![Charging a capacitor: voltage rises and current falls with the same time constant](fig:ec5-rc)

## Current in an RL circuit

$V$ switched onto series $R$–$L$:

```formula
$$i(t) = \frac VR\left(1 - e^{-t/\tau}\right), \qquad v_L(t) = Ve^{-t/\tau}, \qquad \tau = \frac LR$$
```

## The universal formula

Every first-order quantity $x(t)$ (any current or voltage) moves exponentially from its value just after switching to its final value:

```formula
$$x(t) = x(\infty) + \left[x(0^+) - x(\infty)\right]e^{-t/\tau}$$
$\tau = R_{th}C$ or $L/R_{th}$, where $R_{th}$ is the resistance seen by the C or L with all independent sources switched off.
```

So every first-order problem reduces to finding **three numbers**: $x(0^+)$, $x(\infty)$ and $\tau$.

```example Switch moves between two sources
:::given
A capacitor C is connected through R to a source $V_1$ for a long time. At $t = 0$ the switch moves it (through the same R) to a source $V_2$.
:::find
$v_C(t)$.
:::step Before: steady state, C charged to
$v_C(0^-) = V_1$
:::step Continuity
$v_C(0^+) = V_1$
:::step Final: charged to the new source
$v_C(\infty) = V_2$
:::step Time constant
$\tau = RC$
:::step Universal formula
$v_C = V_2 + (V_1 - V_2)e^{-t/RC}$
:::answer
$v_C(t) = (V_2 - V_1)\left(1 - e^{-t/RC}\right) + V_1$. (If the charging path contains two resistors $R$ in series, $\tau = 2RC$.)
```

## Finding the time constant of a bigger circuit

```example Thevenin resistance seen by L
:::given
1 H inductor; looking from its terminals (sources off), a 1 Ω resistor in series with (1 Ω ∥ 1 Ω).
:::find
$\tau$.
:::step $1 \parallel 1$
$0.5\ \Omega$
:::step Plus the series 1 Ω
$R_{th} = 1.5\ \Omega$
:::step $\tau = L/R_{th}$
$1/1.5 = 0.67$ s
:::answer
$\tau = 2/3$ s.
```

```remember
- Only resistors "seen" by the L or C (sources switched off) enter $\tau$.
- Two inductors in series add; two capacitors in parallel add (before finding $\tau$).
```

## Energy

```remember
When a capacitor is charged from a DC source through any resistance, the energy lost in the resistance equals the energy finally stored in the capacitor, $\tfrac12CV^2$: the charging efficiency is always **50 %**.
```

## How the exam asks it

```remember
- $x(t) = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$.
- $\tau = R_{th}C$ or $L/R_{th}$.
- 63.2 % at $\tau$; practically done at $5\tau$.
- RC charging from DC: 50 % efficiency.
```

```watchout
- $\tau$ uses the Thevenin resistance **seen by the element**, not the source's series resistance alone.
- $L/R$, not $R/L$.
```

**Typical GATE-style question:** For R = 2 kΩ and C = 5 µF, the time constant is (A) 10 ms (B) 2.5 ms (C) 0.4 ms (D) 10 s. Answer: (A).
