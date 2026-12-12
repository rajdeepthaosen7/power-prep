Nodal analysis asks: what is the voltage at each junction? Write KCL at every node except the reference one. Mesh analysis asks: what current goes round each window of the circuit? Write KVL round each mesh.

Both give the same answers. Pick the one that needs fewer equations, and look first for sources that hand you an unknown for free.

## Nodal analysis

```definition
**Nodal analysis:** choose a reference (ground) node; the unknowns are the other node voltages. Write **KCL** at each non-reference node (sum of currents leaving = 0), with branch currents written as voltage differences over resistances.
```

Steps:
1. Mark the reference node and name the others $V_1, V_2, \ldots$
2. At each node: $\sum\dfrac{V_n - V_k}{R} + (\text{source currents leaving}) = 0$.
3. Solve the equations.

```example Two-node circuit
:::given
10 V source in series with 2 Ω feeding node 1; 4 Ω from node 1 to ground; 4 Ω from node 1 to node 2; 2 A source into node 2; 4 Ω from node 2 to ground.
:::find
$V_1$ and $V_2$.
:::step KCL at node 1
$\dfrac{V_1 - 10}{2} + \dfrac{V_1}{4} + \dfrac{V_1 - V_2}{4} = 0$
:::step Multiply by 4
$2V_1 - 20 + V_1 + V_1 - V_2 = 0$ → $4V_1 - V_2 = 20$
:::step KCL at node 2
$\dfrac{V_2 - V_1}{4} + \dfrac{V_2}{4} = 2$ → $-V_1 + 2V_2 = 8$
:::step From the second: $V_1 = 2V_2 - 8$; substitute
$4(2V_2 - 8) - V_2 = 20$ → $7V_2 = 52$
:::step Solve
$V_2 = 7.43$ V, $V_1 = 6.86$ V
:::answer
**$V_1 = 6.86$ V, $V_2 = 7.43$ V.** Check node 2: current in = 2 A; out $= (7.43 - 6.86)/4 + 7.43/4 = 0.14 + 1.86 = 2$ ✓.
```

**Supernode:** a voltage source between two non-reference nodes — enclose both nodes, write one KCL for the pair, plus the source equation $V_a - V_b = V_s$.

## Mesh analysis

```definition
**Mesh analysis** (planar circuits): assign a clockwise current to each window (mesh); write **KVL** around each mesh. Shared elements carry the difference of the two mesh currents.
```

```example Two meshes
:::given
Mesh 1: 10 V source, 2 Ω, shared 3 Ω. Mesh 2: shared 3 Ω, 6 Ω.
:::find
Mesh currents.
:::step KVL mesh 1
$10 = 2I_1 + 3(I_1 - I_2)$ → $5I_1 - 3I_2 = 10$
:::step KVL mesh 2
$0 = 3(I_2 - I_1) + 6I_2$ → $-3I_1 + 9I_2 = 0$ → $I_1 = 3I_2$
:::step Substitute
$15I_2 - 3I_2 = 10$ → $I_2 = 0.833$ A
:::step $I_1 = 3I_2$
$2.5$ A
:::answer
**$I_1 = 2.5$ A, $I_2 = 0.833$ A.** Check: source sees $2 + 3\parallel6 = 4$ Ω → $10/4 = 2.5$ A ✓.
```

**Supermesh:** a current source shared by two meshes — write KVL around the outer loop of both meshes, plus $I_a - I_b = I_s$.

```remember
- Dependent sources: write the source in terms of the unknowns, then proceed normally (one extra relation).
- Nodal suits circuits with many parallel branches and current sources; mesh suits series loops with voltage sources.
- Calculator-free tip: multiply each equation by the LCM of the resistances first.
```

## How the exam asks it

```remember
- Nodal: $N - 1$ equations; a voltage source to reference fixes a node voltage.
- Mesh: $B - N + 1$ equations (planar only); a current source on the outer edge fixes a mesh current.
- A source between two non-reference nodes: use a supernode (KCL round both).
```

**Typical GATE-style question:** A planar circuit has 5 nodes and 8 branches. Mesh analysis needs (A) 3 equations (B) 4 equations (C) 5 equations (D) 8 equations. Answer: (B), $8 - 5 + 1$.
