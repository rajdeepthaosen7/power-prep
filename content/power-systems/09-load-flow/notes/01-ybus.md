## Why a bus admittance matrix?

Load flow solves the network's node equations $\mathbf I = \mathbf Y_{bus}\mathbf V$ at every bus. $\mathbf Y_{bus}$ is built directly from the line and transformer data.

## Building Y-bus by inspection

```formula
For each line between buses i and k with series admittance $y_{ik} = 1/z_{ik}$ and total shunt (charging) admittance $y_{sh}$ (half at each end in the π model):
- **Diagonal:** $Y_{ii} = \sum_k y_{ik} + \sum(\text{half-shunts at bus } i)$ (sum of everything connected to bus i)
- **Off-diagonal:** $Y_{ik} = -y_{ik}$
Shunt elements at a bus (capacitors, reactors) are added to $Y_{ii}$ only.
```

```example Two parallel lines
:::given
$Y_{bus} = \begin{bmatrix}-j8 & j20\\ j20 & -j8\end{bmatrix}$ for two identical parallel lines.
:::find
Series reactance of each line.
:::step $Y_{12} = -(y + y) = -2y$; each $y = 1/(jX) = -j/X$
$-2(-j/X) = j2/X$
:::step Set $j2/X = j20$
$X = 0.1$ pu
:::step Shunt check: $Y_{11} + Y_{12}$
$-j8 + j20 = j12$ (total line charging at bus 1)
:::answer
**X = 0.1 pu per line.**
```

```remember
- $Y_{bus}$ is **symmetric** (unless there are phase-shifting transformers) and **sparse** (most buses connect to few others).
- Number of non-zero entries $= N + 2b$ ($N$ buses, $b$ branches between different bus pairs).
- Shunt compensation of lines changes only the **diagonal** entries.
- $Z_{bus} = Y_{bus}^{-1}$ is full (not sparse); used in fault studies.
```

```example Sparsity
:::given
$1000\times1000$ Y-bus with 8000 non-zero elements.
:::find
Minimum number of branches.
:::step $8000 = 1000 + 2b$
$2b = 7000$
:::answer
**b = 3500.**
```

## Bus types

| Bus | Specified | Unknown |
|---|---|---|
| **Slack (swing, reference)** | $\lvert V\rvert$, δ (= 0) | P, Q |
| **PV (generator, voltage-controlled)** | P, $\lvert V\rvert$ | Q, δ |
| **PQ (load)** | P, Q | $\lvert V\rvert$, δ |

```remember
- Every load flow needs **one slack bus**: it supplies the losses, which are not known in advance. A standalone source (e.g. a UPS feeding a house) is a slack bus.
- P at PV buses comes from **economic load dispatch**.
- If a PV generator hits its **Q limit**, Q is fixed at that limit and the bus is treated as **PQ**.
```
