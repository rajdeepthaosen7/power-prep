## Force on a moving charge

A magnetic field pushes on a charge **only when the charge moves**. The force is

```formula
$$\mathbf F_m = q\,\mathbf v\times\mathbf B$$
- size: $qvB\sin\theta$ ($\theta$ = angle between $\mathbf v$ and $\mathbf B$);
- direction: perpendicular to **both** $\mathbf v$ and $\mathbf B$ (right-hand rule for the cross product; reverse it for a negative charge).
```

```remember
- A charge at rest, or moving **along** $\mathbf B$, feels **no** magnetic force.
- The force is always **perpendicular to the velocity**, so it changes the **direction** of motion but not the speed: the magnetic force does **no work**. A charge moving across a uniform $\mathbf B$ goes round in a circle.
```

## The Lorentz force

With both an electric and a magnetic field present, the total force is the **Lorentz force**:

```formula
$$\mathbf F = q\left(\mathbf E + \mathbf v\times\mathbf B\right)$$
For an **electron**, $q = -e$: $\mathbf F = -e\left(\mathbf E + \mathbf u\times\mathbf B\right)$.
```

### Cross products of unit vectors

```remember
Cyclic order $x \to y \to z \to x$:
$\hat x\times\hat y = \hat z$, $\hat y\times\hat z = \hat x$, $\hat z\times\hat x = \hat y$.
Against the order the sign flips: $\hat y\times\hat x = -\hat z$, $\hat x\times\hat z = -\hat y$, $\hat z\times\hat y = -\hat x$.
Any vector crossed with itself is 0.
```

```example Total force on a moving charge
:::given
Positive charge $q$; $\mathbf v = 5\hat x$; $\mathbf E = 4\hat y$; $\mathbf B = -6\hat z$.
:::find
Direction of the force.
:::idea The electric field pushes along itself, the magnetic one sideways to motion and field. Find each, then add.
:::step $\mathbf v\times\mathbf B = 5\hat x\times(-6\hat z)$
$-30(\hat x\times\hat z)$
:::step $\hat x\times\hat z = -\hat y$
$-30(-\hat y) = +30\hat y$
:::step Add $\mathbf E$
$4\hat y + 30\hat y = 34\hat y$
:::answer
$\mathbf F = 34q\,\hat y$: along $+y$, the same direction as the electric field (both parts push the same way).
:::remember **F = q(E + v × B). x × z = −y.**
```

## Force on a current-carrying wire

A current is many moving charges, so a wire in a magnetic field feels a force:

```formula
$$\mathbf F = I\,\mathbf l\times\mathbf B \qquad |F| = BIl\sin\theta$$
```

This is the force that turns every electric motor (Fleming's left-hand rule in Machines).

```example Force on a wire
:::given
A 0.5 m wire carries 4 A at right angles to a 0.2 T field.
:::find
Force.
:::idea A current in a field is pushed sideways.
:::step $BIl$
$0.2\times4\times0.5$
:::answer
0.4 N.
:::remember **F = BIl at 90°.**
```

## How the exam asks it

```remember
- $\mathbf F = q(\mathbf E + \mathbf v\times\mathbf B)$; electron: $-e(\mathbf E + \mathbf u\times\mathbf B)$.
- Magnetic force ⟂ velocity → no work, only turning.
- Wire: $\mathbf F = I\mathbf l\times\mathbf B$.
```

```watchout
- Keep the order $\mathbf v\times\mathbf B$ (not $\mathbf B\times\mathbf v$).
- Don't drop the minus sign for an electron.
```

**Typical GATE-style question:** Two long parallel wires carry currents in the same direction. They (A) repel (B) attract (C) feel no force (D) twist. Answer: (B)
