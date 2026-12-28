## Why use the bus impedance matrix

In a large network, reducing the circuit to a Thevenin reactance for every possible fault bus is slow: 500 buses would mean 500 separate reductions. The **bus impedance matrix** $Z_{bus}$ (the inverse of $Y_{bus}$, see Load flow) already holds the answer for every bus at once. Build it once, and every fault study becomes one division.

## What the entries mean

$Z_{bus}$ links the currents injected into the buses to the bus voltages: $V = Z_{bus}I$, with all generator sources shorted. Read one column at a time.

- Inject **1 pu of current into bus $k$** and nothing anywhere else. Then the voltage at bus $k$ is $Z_{kk}\times1$. A voltage produced at a point by 1 A pushed into that same point is exactly the impedance seen looking in from there, which is the **Thevenin impedance** of bus $k$.
- With the same injection at $k$, the voltage at another bus $i$ is $Z_{ik}\times1$. So $Z_{ik}$ says how strongly a current at bus $k$ is felt at bus $i$: the **transfer impedance**.

```definition
- The **diagonal** element $Z_{kk}$ is the **Thevenin impedance** seen from bus $k$ (all sources shorted).
- The **off-diagonal** element $Z_{ik}$ is the **transfer impedance**: the voltage at bus $i$ per unit current injected at bus $k$.
- $Z_{bus}$ is **symmetric** ($Z_{ik} = Z_{ki}$) for a normal network (reciprocity).
```

Unlike $Y_{bus}$, which is mostly zeros, $Z_{bus}$ is **full**: a current injected anywhere changes the voltage everywhere, a little.

## The formulas, from superposition

Assume all prefault voltages are 1 pu (no load). A fault at bus $k$ draws a current $I_f$ **out** of bus $k$. Superposition splits the faulted network into two simpler pictures:

1. the network before the fault: every bus at 1 pu;
2. the network with all sources shorted and only $I_f$ drawn out of bus $k$. Drawing a current out is injecting $-I_f$, so the voltage changes by $\Delta V_i = -Z_{ik}I_f$.

![A fault equals the prefault state plus a current drawn out of the faulted bus](fig:c-ps13-superpose)

Add the two: $V_i = 1 - Z_{ik}I_f$. At the faulted bus itself $V_k = 1 - Z_{kk}I_f$. But the fault impedance also says $V_k = Z_fI_f$. Set the two equal and solve for $I_f$.

```formula
$$I_f = \frac{1}{Z_{kk} + Z_f}$$
$$V_i = 1 - Z_{ik}I_f = 1 - \frac{Z_{ik}}{Z_{kk} + Z_f} \qquad\text{(voltage at any bus } i\text{ during the fault)}$$
$$V_k = \frac{Z_f}{Z_{kk} + Z_f} \qquad\text{(at the faulted bus itself)}$$
```

So a fault at bus $k$ needs only **column $k$** of $Z_{bus}$: the diagonal gives the current, and the rest of the column gives every other bus voltage.

```example Fault through an impedance
A 3-bus network has $Z_{bus}$ (pu, all $j$) with rows $\given{(0.059,\ 0.061,\ 0.038)}$, $\given{(0.061,\ 0.093,\ 0.066)}$ and $\given{(0.038,\ 0.066,\ 0.110)}$. A fault occurs at bus 2 through $\given{j0.007\ \text{pu}}$. Find the fault current and the voltages at buses 1, 2 and 3.
:::given column 2 of $Z_{bus}$: $j0.061$, $j0.093$, $j0.066$; $Z_f = j0.007$
:::find $I_f$, $V_1$, $V_2$, $V_3$
:::idea The column of the faulted bus tells how much each other bus sinks.
:::step $Z_{22} + Z_f = j0.093 + j0.007$
$j0.100$
:::step $I_f = 1/j0.1$
$-j10$ pu (10 pu)
:::step Drop at bus 1: $Z_{12}I_f = j0.061\times(-j10)$
$0.61$, so $V_1 = 1 - 0.61 = 0.39$ pu
:::step Drop at bus 3: $Z_{32}I_f = j0.066\times(-j10)$
$0.66$, so $V_3 = 0.34$ pu
:::step Bus 2: $V_2 = Z_f/(Z_{22} + Z_f) = 0.007/0.1$
$0.07$ pu
:::answer $\ans{I_f = 10\ \text{pu};\ V_1 = 0.39,\ V_2 = 0.07,\ V_3 = 0.34\ \text{pu}}$
:::remember **V_i = 1 − Z_ik·I_f, I_f = 1/(Z_kk + Z_f).**
```

The bus nearest the fault in the electrical sense (largest transfer impedance to bus 2) drops the most. Here that is bus 3, with $Z_{32} = 0.066$.

```example Which bus is the strongest?
Using the same $Z_{bus}$, find which bus has the highest fault level and its bolted fault current.
:::given diagonals $Z_{11} = 0.059$, $Z_{22} = 0.093$, $Z_{33} = 0.110$ pu
:::find the strongest bus
:::idea The diagonal is the Thevenin impedance of the bus.
:::step Fault current $= 1/Z_{kk}$, so the smallest diagonal wins
$Z_{11} = 0.059$
:::step $I_f = 1/0.059$
$\approx 17$ pu
:::answer $\ans{\text{bus 1, about 17 pu}}$
:::remember **Smallest Z_kk = strongest bus.**
```

## How the exam asks it

```remember
- $Z_{kk}$ = Thevenin impedance of bus $k$; $Z_{ik}$ = transfer impedance.
- $I_f = 1/(Z_{kk} + Z_f)$; $V_i = 1 - Z_{ik}I_f$; both come from superposition.
- Smallest $Z_{kk}$ = highest fault level.
- Only column $k$ of $Z_{bus}$ is needed for a fault at bus $k$.
```

```watchout
- Use the **column of the faulted bus** ($Z_{ik}$ with $k$ = faulted bus).
- With $j$'s: $j\times(-j) = +1$.
```

**Typical GATE-style question:** *"For a 3-phase solid fault at bus k, the fault current in pu is…"* $1/Z_{kk}$ (prefault voltage 1 pu).
