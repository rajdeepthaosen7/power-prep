Before writing equations for a circuit, count how many you need. Too few and you can't solve it; too many and you waste time in an exam with no calculator.

The trick is to forget what each element is and keep only the shape: dots for nodes, lines for branches. That shape (the graph) tells you exactly how many KCL and KVL equations are independent.

## Network graph

To write the right number of equations for any circuit, we look only at its shape: replace every element by a line (**branch**) and every junction by a dot (**node**). This is the **graph** of the network.

```definition
- **Node:** a point where two or more elements meet. A **junction (essential node)** is where three or more meet.
- **Branch:** one element (or a series string) between two nodes.
- **Tree:** a connected sub-graph that touches **all** nodes but forms **no closed loop**. Its branches are **twigs**.
- **Link (chord):** a branch not in the tree. Adding a link to the tree closes exactly one loop.
```

```formula
For a connected graph with N nodes and B branches:
$$\text{Twigs} = N - 1, \qquad \text{Links} = L = B - N + 1$$
- Independent **node** (KCL) equations $= N - 1$.
- Independent **loop/mesh** (KVL) equations $= B - N + 1$.
```

```example Branches from nodes and loops
:::given
A graph has 8 nodes and 5 independent loops.
:::find
Number of branches.
:::step $L = B - N + 1$ → $5 = B - 8 + 1$
$B = 12$
:::step Check: twigs $N - 1$
$7$ twigs + 5 links = 12 ✓
:::answer
**12 branches.**
```

```remember
- **Planar** graph (can be drawn without crossing): meshes = windows = $B - N + 1$.
- Choose the method with **fewer** equations: nodal if $N - 1 < B - N + 1$, mesh otherwise.
- A current source in a branch removes one mesh unknown; a voltage source between a node and reference removes one node unknown.
```

![A graph, one of its trees, and the links that close the loops](fig:ec3-graph)

## Matrices of a graph (brief)

- **Incidence matrix A** (reduced, $(N-1)\times B$): KCL is $A\mathbf I_b = 0$.
- **Tie-set matrix B** (links × branches): KVL around each fundamental loop.
- **Cut-set matrix Q** (twigs × branches): KCL across each fundamental cut-set.

## How the exam asks it

```remember
- Twigs $= N - 1$; links $= B - N + 1$ = independent loop equations.
- Independent node equations $= N - 1$.
- Number of possible trees of a complete graph with $n$ nodes $= n^{n-2}$.
```

**Typical GATE-style question:** A connected graph has 6 nodes and 10 branches. The number of links is (A) 4 (B) 5 (C) 6 (D) 16. Answer: (B), $10 - 6 + 1$.
