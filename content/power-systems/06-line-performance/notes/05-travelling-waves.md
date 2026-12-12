## Why waves travel on a line

So far we looked at a line in **steady state**: 50 Hz voltages that have been on for a long time. Now think of a **sudden** event: lightning strikes the line, or a breaker closes. The voltage at that point jumps suddenly. Does the far end feel it at the same instant? No.

To charge the next small piece of line, current must flow through the inductance of the piece before it, and inductance does not let current change instantly. So the voltage spreads along the line piece by piece, as a **wave**, at a definite speed.

```definition
- A **surge** (travelling wave) is a sudden voltage (and its current) moving along a line.
- **Speed:** $v = \dfrac{1}{\sqrt{lc}}$ ≈ $3\times10^5$ km/s on an overhead line (the speed of light); about half of that in a cable (higher $c$ and permittivity).
- Voltage and current waves travel together with $\dfrac{v}{i} = Z_c$ (the surge impedance, topic 3).
```

So for a wave, the line behaves like a **resistance $Z_c$**. That one fact solves most surge questions.

## Lightning stroke on a line

When lightning injects a current $I$ at some point, the line on **both sides** carries the wave away. Each side looks like $Z_c$, so the stroke "sees" two $Z_c$ in parallel, that is $Z_c/2$.

```formula
$$V = I\times\frac{Z_c}{2}, \qquad \text{each wave: } \frac{I}{2}\ \text{amperes travelling each way}$$
```

```example Lightning on a 400 kV line
:::given
Stroke current 10 kA (peak); $Z_c = 250\ \Omega$.
:::find
Over-voltage of the travelling waves.
:::step The line seen from the stroke point: two $Z_c$ in parallel
$250/2 = 125\ \Omega$
:::step Voltage
$10\ \text{kA}\times125\ \Omega$
:::step Multiply
$1250$ kV
:::answer
1250 kV, travelling both ways, each wave carrying 5 kA ($5\ \text{kA}\times250\ \Omega = 1250$ kV ✓).
```

## What happens at a junction

When a wave reaches a point where the impedance changes (the end of the line, a joint with a cable, a transformer), the wave cannot simply carry on: the ratio $v/i$ must suddenly change. So part of the wave **bounces back** (reflected wave) and part **goes on** (transmitted wave).

Let the wave come along a line of impedance $Z_1$ and meet $Z_2$. Two rules hold at the junction:
1. The voltage on both sides of the junction is the same: $V + V_{ref} = V_{tr}$.
2. The current on both sides is the same: $\dfrac{V}{Z_1} - \dfrac{V_{ref}}{Z_1} = \dfrac{V_{tr}}{Z_2}$ (the reflected current flows back, so it is subtracted).

Solving these two gives:

```formula
$$\Gamma = \frac{V_{ref}}{V} = \frac{Z_2 - Z_1}{Z_2 + Z_1} \qquad (\text{reflection coefficient})$$
$$\tau = \frac{V_{tr}}{V} = \frac{2Z_2}{Z_1 + Z_2} \qquad (\text{transmission coefficient}), \qquad \tau = 1 + \Gamma$$
$Z_1$ = the line the wave **comes from**; $Z_2$ = what it **meets**.
```

## Special ends you must know

```formula
| What the wave meets | $Z_2$ | $\Gamma$ | Voltage at that point |
|---|---|---|---|
| Open end | $\infty$ | $+1$ | **doubles**: $2V$ |
| Short-circuited end | 0 | $-1$ | zero |
| Matched load $Z_2 = Z_1$ | $Z_1$ | 0 | $V$; **no reflection** at all |
| Inductor (reactor, transformer winding): first instant | behaves as open | $+1$ | $2V$, then falls to 0 |
| Capacitor: first instant | behaves as short | $-1$ | 0, then rises to $2V$ |
```

Why the inductor acts as an open circuit at first: its current cannot jump, so at $t = 0^+$ it takes **no** current, just like an open end. Later it behaves like a short (DC), and the voltage across it decays. A capacitor is the opposite: its voltage cannot jump, so at first it is a short.

```example Wave meeting a reactor
:::given
A 1 pu step wave reaches a line terminated in a reactor.
:::find
Voltage across the reactor at the instant the wave arrives.
:::step Reactor at $t = 0^+$ behaves like an open end
$\Gamma = +1$
:::step Voltage = incident + reflected
$1 + 1 = 2$ pu
:::answer
2 pu (then it decays towards zero).
```

```example Matched end
:::given
$Z_0 = 300\ \Omega$ terminated in a 300 Ω resistor.
:::find
Reflection coefficient.
:::step $\Gamma = (300 - 300)/(300 + 300)$
$0$
:::answer
0: the wave is fully absorbed, nothing comes back.
```

```example Overhead line meets a cable
:::given
Line $Z_1 = 400\ \Omega$, cable $Z_2 = 100\ \Omega$, incoming surge 50 kV.
:::find
Transmitted and reflected waves.
:::step $\tau = 2\times100/(400 + 100)$
$200/500 = 0.4$
:::step Transmitted
$0.4\times50 = 20$ kV
:::step $\Gamma = (100 - 400)/(100 + 400)$
$-300/500 = -0.6$
:::step Reflected
$-0.6\times50 = -30$ kV
:::answer
20 kV goes into the cable; −30 kV comes back. Check: $50 + (-30) = 20$ ✓ (same voltage both sides).
```

```remember
- A short **cable section** in front of a substation lowers the surge reaching the equipment, because its low $Z_c$ gives a small $\tau$.
- The open end of a line sees **double** the incoming voltage. This is why line ends and transformers need surge arresters.
```

![A voltage wave meeting an open end and a short-circuited end](fig:c-ps6-waves)

## How the exam asks it

```remember
- For a wave, the line is a resistance $Z_c$; $v = 1/\sqrt{lc}$.
- Lightning: $V = I Z_c/2$.
- $\Gamma = (Z_2 - Z_1)/(Z_2 + Z_1)$, $\tau = 2Z_2/(Z_1 + Z_2) = 1 + \Gamma$.
- Open end: $2V$; short: 0; matched: no reflection.
- Inductor: open at first (2V); capacitor: short at first (0).
```

```watchout
- $Z_1$ is the side the wave comes **from**.
- The reflected wave at a line-to-cable joint is **negative**.
- In the lightning case use $Z_c/2$, not $Z_c$.
```

**Typical GATE-style question:** *"A voltage surge reaches an open-circuited end of a line. The voltage there becomes…"* **Twice the incident voltage.**
