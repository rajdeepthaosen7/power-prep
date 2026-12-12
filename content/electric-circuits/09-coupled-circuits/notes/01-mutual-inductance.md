Put two coils close together and they start talking. A changing current in one makes a changing flux, and part of that flux passes through the other coil and induces a voltage there. How strongly they are linked is the mutual inductance M. The dots on a diagram tell you whether the two fluxes help each other or fight.

## Mutual inductance

When the changing current of coil 1 makes flux that links coil 2, a voltage is induced in coil 2:

```formula
$$v_2 = M\frac{di_1}{dt}, \qquad M = k\sqrt{L_1L_2}, \quad 0 \le k \le 1$$
$k$ = **coefficient of coupling** (fraction of flux linking both coils). So $M \le \sqrt{L_1L_2}$.
```

## Dot convention

```remember
- Current **entering** the dotted terminal of one coil induces a voltage that is **positive at the dotted terminal** of the other.
- Both currents enter (or both leave) dots → mutual term **adds** (+M); one enters, one leaves → **subtracts** (−M).
```

![Dots tell whether two coupled coils in series add or subtract 2M](fig:ec9-dots)

## Coils in series

```formula
Series **aiding** (currents enter both dots): $L = L_1 + L_2 + 2M$
Series **opposing**: $L = L_1 + L_2 - 2M$
So $M = \dfrac{L_{aid} - L_{opp}}{4}$.
```

```example Measuring M
:::given
Two coils in series measure 380 µH one way and 240 µH the other way.
:::find
M.
:::step Difference $= 4M$
$380 - 240 = 140$ µH
:::step $M = 140/4$
$35$ µH
:::answer
**M = 35 µH.** (Each coil, if identical: $L_1 + L_2 = 310$ → 155 µH; $k = 35/155 = 0.23$.)
```

## Coils in parallel

```formula
Parallel aiding: $L = \dfrac{L_1L_2 - M^2}{L_1 + L_2 - 2M}$; opposing: $L = \dfrac{L_1L_2 - M^2}{L_1 + L_2 + 2M}$.
```

## Energy stored

```formula
$$W = \frac12L_1i_1^2 + \frac12L_2i_2^2 \pm Mi_1i_2$$
Since W can never be negative, $M \le \sqrt{L_1L_2}$.
```

## Equivalent T circuit

Two coils with a common terminal (dots at the same end) = T network: series arms $L_1 - M$ and $L_2 - M$, shunt arm $M$.

## How the exam asks it

```remember
- $M = k\sqrt{L_1L_2}$; series $L_1 + L_2 \pm 2M$.
- Parallel aiding: $L = \dfrac{L_1L_2 - M^2}{L_1 + L_2 - 2M}$.
- Energy $= \tfrac12L_1i_1^2 + \tfrac12L_2i_2^2 \pm Mi_1i_2$.
```

**Typical GATE-style question:** Two coils of 4 mH and 9 mH have k = 0.5. The mutual inductance is (A) 3 mH (B) 6 mH (C) 1.5 mH (D) 6.5 mH. Answer: (A), $0.5\sqrt{36}$.
