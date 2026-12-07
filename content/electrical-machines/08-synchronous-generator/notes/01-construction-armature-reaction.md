## Construction

```definition
**Synchronous generator (alternator):** the field winding (DC) is on the **rotor**; the 3-phase armature is on the **stator**. It runs at exactly synchronous speed $N_s = \dfrac{120f}{P}$.
```

Why a rotating field? The armature carries large currents at high voltage — easier to insulate and connect on the stationary part; only small DC field power goes through two slip rings.

| Rotor type | Speed | Poles | Prime mover | Shape |
|---|---|---|---|---|
| **Salient pole** | low (100–1000 rpm) | many | hydro turbines, diesel | large diameter, short length, projecting poles |
| **Cylindrical (non-salient)** | high (1500/3000 rpm) | 2 or 4 | steam/gas turbines (turbo-alternators) | small diameter, long rotor, uniform air gap |

## EMF equation

```formula
$$E_{ph} = 4.44\,f\,\phi\,T_{ph}\,k_w$$
The emf is controlled by the **field current** (through $\phi$); frequency by the **speed**.
```

## Armature reaction

When the alternator supplies current, the armature makes its own mmf. Its effect on the main field depends on the **power factor of the load**:

```remember
| Load pf | Armature reaction | Effect on terminal voltage |
|---|---|---|
| Unity | **cross-magnetizing** (distorts the field) | small drop |
| Zero pf **lagging** | **demagnetizing** (opposes the field) | large drop |
| Zero pf **leading** | **magnetizing** (aids the field) | voltage rises |
- On a **short circuit** the current is nearly pure lagging (limited by reactance), so armature reaction is strongly demagnetizing and the **air-gap flux is the lowest**.
```

## Synchronous reactance

Armature reaction behaves like a voltage drop across a reactance $X_a$. Adding the leakage reactance $X_l$:

```formula
$$X_s = X_a + X_l, \qquad Z_s = R_a + jX_s$$
Per-phase equation (generator): $$\mathbf E = \mathbf V + \mathbf I(R_a + jX_s)$$
```

```example Phasor sum for a lagging load
:::given
$V = 1.0$ pu, $I = 1.0$ pu at 0.8 lagging, $X_s = 1.0$ pu, $R_a = 0$.
:::find
$E$.
:::step $\mathbf I = 0.8 - j0.6$
$jX_s\mathbf I = j0.8 + 0.6$
:::step $\mathbf E = 1.0 + 0.6 + j0.8$
$1.6 + j0.8$
:::step $|E| = \sqrt{2.56 + 0.64}$
$1.79$ pu
:::answer
**$E = 1.79$ pu** — much higher than V, because a lagging load demagnetizes.
```
