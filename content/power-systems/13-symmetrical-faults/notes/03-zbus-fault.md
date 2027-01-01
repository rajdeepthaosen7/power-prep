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

<!-- paper: 2025 -->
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
:::more **A stone thrown into a pond:** column 2 tells how deep each place sinks.

**Wrong turns**
- 1/0.093: Z_f forgotten: 10.75.
- Row 1 used.
- V₂ = 0: only for a bolted fault ✓.
- Voltage rises added.

**V₂ another way:** 1 − 0.93 = 0.07 ✓.

**Line currents:** (V₁ − V₂)/z₁₂: with z₁₂ from the network data: ✓ next question: not from Z-bus elements! z of the line is not Z₁₂.

**Bolted:** 10.75 pu; V₁ = 0.344; V₃ = 0.29.

**Why is Z-bus so loved?** One inversion, and each fault at each bus is one division ✓; Y-bus would have to be solved each time.

**Checks for a Z-bus:** symmetrical; diagonal largest in its row: 0.059 < 0.061 here! Row 1: allowed? Z₁₁ ≥ Z₁₂ must hold for passive reactances: so these printed numbers are a made-up exercise; the method is right all the same ✓.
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
:::more **Who has the shortest way to the power station?**

**Wrong turns**
- Bus 3: largest number.
- Sum of the row.
- 1/0.061.

**All three:** 16.9, 10.75, 9.09 pu ✓; on 100 MVA: 1695, 1075, 909 MVA.

**Breaker choice:** bus 1 needs the strongest.

**Load placing:** a big motor or arc furnace belongs to bus 1: least flicker ✓.

**When a line is opened** all diagonals grow; when a generator is added they shrink: example 3.

**From Y-bus:** not 1/Y₁₁! The diagonal of the inverse ✓ favourite trap: "Y₁₁ = −j17: Z₁₁ = ?" cannot be said without the rest.

**Weakest bus** is also the candidate for voltage collapse: place for a capacitor or SVC.

**Quick meaning:** diagonal = driving point, off-diagonal = transfer.
:::remember **Smallest Z_kk = strongest bus.**
```

## When a branch is added from a bus to the reference

Now suppose a new reactor, a generator or a load is joined from bus $k$ to the reference (the earth). Do we have to build the whole matrix again? No. The same superposition gives the new entries in one step.

1. Inject 1 pu into bus $j$. **Without** the new branch, bus $i$ stands at $Z_{ij}$ and bus $k$ at $Z_{kj}$.
2. The new branch $z_b$ now hangs on bus $k$. It sees a source of $Z_{kj}$ behind the Thevenin impedance $Z_{kk}$, so it draws $I = \dfrac{Z_{kj}}{Z_{kk} + z_b}$ out of bus $k$.
3. That current pulls bus $i$ down by $Z_{ik}I$. What is left is the new entry.

```formula
$$\fx{Z_{ij,new} = Z_{ij} - \frac{Z_{ik}Z_{kj}}{Z_{kk} + z_b}}$$
For the bus itself this is simply $Z_{kk}$ in parallel with $z_b$: $\quad Z_{kk,new} = \dfrac{Z_{kk}\,z_b}{Z_{kk} + z_b}$
```

A fault through $Z_f$ is the same thing: a branch $Z_f$ joined from bus $k$ to the reference.

```example A reactor is joined to bus 2
A network has $\given{Z_{22} = j0.30}$ and $\given{Z_{23} = j0.12}$ pu. A reactor of $\given{j0.10\ \text{pu}}$ is joined from bus 2 to the reference. Find the new $Z_{22}$ and $Z_{23}$.
:::given $Z_{22} = j0.30$, $Z_{23} = j0.12$, $z_b = j0.10$, joined at bus $k = 2$
:::find $Z_{22,new}$, $Z_{23,new}$
:::idea A new path to earth makes every bus stronger, so the entries become smaller.
:::step $Z_{22} + z_b = j0.30 + j0.10$
$j0.40$
:::step $Z_{22,new} = j0.30 - \dfrac{(j0.30)^2}{j0.40}$
$j0.30 - j0.225 = j0.075$
:::step $Z_{23,new} = j0.12 - \dfrac{j0.30\times j0.12}{j0.40}$
$j0.12 - j0.09 = j0.03$
:::answer $\ans{Z_{22,new} = j0.075,\ Z_{23,new} = j0.03\ \text{pu}}$
:::more **A new drain in the floor:** water stands lower everywhere, most where the drain is.

**Wrong turns**
- 0.40.
- Z₂₃ unchanged.
- Minus and plus with j: (j)² = −1 above, j below: gives +j to subtract ✓.

**General:** Z_new = Z − (column k)(row k)/(Z_kk + z_b) ✓.

**Bus 3 itself:** Z₃₃ − 0.12²/0.4 = Z₃₃ − 0.036: a bit stronger.

**If z_b → 0** (bolted to reference): Z₂₂ = 0 ✓.

**If a generator with 0.1 pu is joined:** the same calculation: a source is a short for the impedance ✓: so fault level at bus 2 rises from 3.3 to 13.3 pu.

**Four building steps:** new bus to reference; new bus to old bus; old bus to reference (here); between two old buses ✓: the last two need reduction.

**A capacitor:** z_b = −j2: 0.3 + 0.053: impedance rises: resonance possible.
:::remember **Check: j0.30 in parallel with j0.10 is j0.075.**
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
