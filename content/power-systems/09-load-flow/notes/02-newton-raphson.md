## Why we have to iterate

The load flow equations contain products of voltages and sines and cosines of angles, so they cannot be solved in one step like a set of linear equations. We start from a guess (usually all voltages 1 pu at angle 0, the **flat start**), correct it, and repeat until the corrections are tiny. The two classic ways of correcting are Gauss–Seidel (simple, slow) and Newton–Raphson (more work per step, very few steps).

## Load flow equations

```formula
At bus i: $$P_i - jQ_i = V_i^*\sum_kY_{ik}V_k$$
These are **non-linear** in V, so they are solved by iteration.
```

## Gauss–Seidel method

Update each bus voltage in turn using the latest values. Simple, little memory, but **slow** (many iterations, more with system size); acceleration factor (about 1.6) speeds it up.

![Newton–Raphson follows the tangent to find the root](fig:c-ps9-nr)

## Newton–Raphson (polar form)

Linearise the equations around the present guess and solve for the corrections:

```formula
$$\begin{bmatrix}\Delta P\\ \Delta Q\end{bmatrix} = \begin{bmatrix}J_1 & J_2\\ J_3 & J_4\end{bmatrix}\begin{bmatrix}\Delta\delta\\ \Delta\lvert V\rvert\end{bmatrix}$$
**Unknowns:** δ at every bus except the slack ($N - 1$), and $\lvert V\rvert$ at every PQ bus ($N_{PQ}$).
$$\text{Jacobian size} = (N - 1) + N_{PQ} = 2N_{PQ} + N_{PV}$$
```

```example Size of the Jacobian
:::given
100 buses including 10 generator buses (one is the slack).
:::find
Jacobian size.
:::step Bus counts
slack 1, PV 9, PQ 90
:::step $2N_{PQ} + N_{PV} = 180 + 9$
$189$
:::answer
**189 × 189.**
```

```example With a generator at its Q limit
:::given
10 buses: G1 slack; G2 at its Q limit; G3, G4 generators; L3, L4 voltage-controlled loads; L1, L2, L5, L6 plain loads.
:::find
Number of equations.
:::step PV buses
G3, G4, L3, L4 → 4
:::step PQ buses (G2 now PQ)
G2, L1, L2, L5, L6 → 5
:::step $2\times5 + 4$
$14$
:::answer
**14 equations.**
```

```remember
- NR converges **quadratically**: 3–5 iterations, almost independent of system size. Each iteration costs more (Jacobian), but overall it is the standard method for large systems.
- **Fast decoupled load flow:** uses $P \leftrightarrow \delta$ and $Q \leftrightarrow \lvert V\rvert$ coupling only ($J_2, J_3 \approx 0$) with constant matrices → very fast, good for repeated studies.
- **DC load flow:** lossless, flat voltages, small angles → linear $P = B'\delta$; quick estimates.
```

## How the exam asks it

```remember
- GS: simple, little memory, slow, iterations grow with system size; acceleration factor about 1.6.
- NR: **quadratic** convergence, 3 to 5 iterations whatever the size; Jacobian size $2N_{PQ} + N_{PV}$.
- Fast decoupled: drops the P–V and Q–δ coupling; constant matrices; very fast.
- DC load flow: linear, lossless, flat voltages.
```

**Typical GATE-style question:** *"A 50-bus system has 1 slack, 9 PV and 40 PQ buses. The size of the NR Jacobian is…"* $2 \times 40 + 9 =$ **89 × 89**.
