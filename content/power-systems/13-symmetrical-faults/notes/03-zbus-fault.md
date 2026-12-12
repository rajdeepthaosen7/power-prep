## Why use the bus impedance matrix

In a large network, reducing the circuit to a Thevenin reactance for every possible fault bus is slow. The **bus impedance matrix** $Z_{bus}$ (the inverse of $Y_{bus}$, see Load flow) already contains the answer for every bus:

```definition
- The **diagonal** element $Z_{kk}$ is the **Thevenin impedance** seen from bus $k$ (all sources shorted).
- The **off-diagonal** element $Z_{ik}$ is the **transfer impedance**: the voltage at bus $i$ per unit current injected at bus $k$.
- $Z_{bus}$ is **symmetric** ($Z_{ik} = Z_{ki}$) for a normal network.
```

## The formulas

Assume all prefault voltages are 1 pu (no load). A fault at bus $k$ through impedance $Z_f$:

```formula
$$I_f = \frac{1}{Z_{kk} + Z_f}$$
$$V_i = 1 - Z_{ik}I_f = 1 - \frac{Z_{ik}}{Z_{kk} + Z_f} \qquad\text{(voltage at any bus } i\text{ during the fault)}$$
$$V_k = \frac{Z_f}{Z_{kk} + Z_f} \qquad\text{(at the faulted bus itself)}$$
```

Why: the fault draws a current $I_f$ out of bus $k$. By superposition, the change in voltage at bus $i$ is $-Z_{ik}I_f$, added to the prefault 1 pu.

```example Fault through an impedance
:::given
$Z_{bus}$ (pu, all $j$): row 1: 0.059, 0.061, 0.038; row 2: 0.061, 0.093, 0.066; row 3: 0.038, 0.066, 0.110. Fault at bus 2 through $j0.007$ pu.
:::find
Fault current and voltage at bus 1.
:::step $Z_{22} + Z_f = j0.093 + j0.007$
$j0.100$
:::step $I_f = 1/j0.1$
$-j10$ pu (10 pu)
:::step Drop at bus 1: $Z_{12}I_f = j0.061\times(-j10)$
$0.61$
:::step $V_1 = 1 - 0.61$
$0.39$ pu
:::answer
$I_f = 10$ pu, $V_1 = 0.39$ pu. (Bus 2 itself: $0.007/0.1 = 0.07$ pu.)
```

```example Which bus is the strongest?
:::given
The same $Z_{bus}$.
:::find
Which bus has the highest fault level?
:::step Fault MVA $\propto 1/Z_{kk}$; diagonals
0.059, 0.093, 0.110
:::answer
Bus 1 (smallest $Z_{kk}$), fault current $1/0.059 \approx 17$ pu.
```

## How the exam asks it

```remember
- $Z_{kk}$ = Thevenin impedance of bus $k$; $Z_{ik}$ = transfer impedance.
- $I_f = 1/(Z_{kk} + Z_f)$; $V_i = 1 - Z_{ik}I_f$.
- Smallest $Z_{kk}$ = highest fault level.
```

```watchout
- Use the **column of the faulted bus** ($Z_{ik}$ with $k$ = faulted bus).
- With $j$'s: $j\times(-j) = +1$.
```

**Typical GATE-style question:** *"For a 3-phase solid fault at bus k, the fault current in pu is…"* $1/Z_{kk}$ (prefault voltage 1 pu).
