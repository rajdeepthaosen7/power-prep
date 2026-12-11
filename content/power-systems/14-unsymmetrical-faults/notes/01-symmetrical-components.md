## The problem with unbalanced systems

In a balanced system we solve one phase and know the other two (same size, 120° apart). An LG, LL or LLG fault makes the three phases **unbalanced**, so the per-phase trick fails. **Fortescue's theorem (1918)** rescues us.

```definition
**Fortescue's theorem:** any set of three unbalanced phasors can be written as the sum of three **balanced** sets, called **symmetrical components**:
- **Positive sequence** ($_1$): three equal phasors, 120° apart, in the **normal** phase order a-b-c.
- **Negative sequence** ($_2$): three equal phasors, 120° apart, in the **reverse** order a-c-b.
- **Zero sequence** ($_0$): three equal phasors, **all in phase**.
```

Each set is balanced, so each can be solved per phase. Solve the three, then add them back.

![Positive, negative and zero sequence sets](fig:c-ps14-sequences)

## The operator $a$

To rotate a phasor by 120° we use the operator

```formula
$$a = 1\angle120^\circ = -0.5 + j0.866, \qquad a^2 = 1\angle240^\circ = -0.5 - j0.866, \qquad a^3 = 1$$
$$1 + a + a^2 = 0$$
```

The last line is the most useful: three equal phasors 120° apart add to zero.

## The transformation

```formula
Phase from sequence ($V_a$ as reference):
$$V_a = V_0 + V_1 + V_2, \quad V_b = V_0 + a^2V_1 + aV_2, \quad V_c = V_0 + aV_1 + a^2V_2$$
Sequence from phase:
$$V_0 = \tfrac13(V_a + V_b + V_c), \quad V_1 = \tfrac13(V_a + aV_b + a^2V_c), \quad V_2 = \tfrac13(V_a + a^2V_b + aV_c)$$
The same holds for currents.
```

```remember
- The **zero-sequence** component is just the **average** of the three phasors: $V_0 = \frac13(V_a + V_b + V_c)$.
- A **balanced** set has $V_0 = V_2 = 0$; only $V_1$.
- In a **3-wire** system (no neutral, no earth path), $I_a + I_b + I_c = 0$, so $I_0 = 0$. Zero-sequence current needs a **neutral or earth return**; the neutral carries $I_n = 3I_0$.
- Line-to-line voltages never contain a zero-sequence component (they always add to zero).
```

```example Sequence currents of a single-phase load
:::given
$I_a = 30\angle0^\circ$ A, $I_b = 0$, $I_c = 0$ (only phase a loaded, with a neutral).
:::find
$I_0$, $I_1$, $I_2$.
:::step $I_0 = \frac13(30 + 0 + 0)$
$10$ A
:::step $I_1 = \frac13(30 + a\cdot0 + a^2\cdot0)$
$10$ A
:::step $I_2$ the same way
$10$ A
:::answer
$I_0 = I_1 = I_2 = 10\angle0^\circ$ A. Equal sequence currents is the fingerprint of a **single line-to-ground** fault (topic 3). Neutral current $3I_0 = 30$ A ✓.
```

```example Zero sequence of a rotated balanced set
:::given
A balanced set of bus voltages is shifted in phase by a small angle $\Delta\theta$, magnitudes unchanged.
:::find
Zero-sequence component before and after.
:::step Before: balanced → $V_a + V_b + V_c = 0$
$V_0 = 0$
:::step After: still three equal phasors 120° apart (all turned by the same angle)
$V_0 = 0$
:::answer
Zero both times: rotating a balanced set keeps it balanced. Only unequal magnitudes or unequal angle gaps create $V_0$ and $V_2$.
```

## Power in terms of sequence components

```formula
$$S = V_aI_a^* + V_bI_b^* + V_cI_c^* = 3\left(V_0I_0^* + V_1I_1^* + V_2I_2^*\right)$$
```

## How the exam asks it

```remember
- Unbalanced = positive + negative + zero sequence sets.
- $a = 1\angle120^\circ$, $1 + a + a^2 = 0$.
- $V_0 = \frac13(V_a + V_b + V_c)$; balanced set → only positive sequence.
- Zero-sequence current needs a neutral/earth path; $I_n = 3I_0$.
```

```watchout
- In $V_b$ the positive-sequence part is $a^2V_1$ (lags 120°), not $aV_1$.
- Don't forget the $\frac13$.
```

**Typical GATE-style question:** *"In a balanced 3-phase system, the zero and negative sequence components are…"* **Both zero.**
