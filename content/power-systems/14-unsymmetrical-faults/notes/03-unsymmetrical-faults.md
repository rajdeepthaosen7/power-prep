## The idea

At the fault point, write the conditions the fault forces on the phase voltages and currents, change them into sequence quantities, and see how the three sequence networks must be **connected** to satisfy them. Then the sequence currents come from one simple circuit.

Notation: $E$ = prefault voltage (1 pu if not given); $Z_1, Z_2, Z_0$ = Thevenin sequence impedances seen from the fault; $Z_f$ = fault impedance.

## Single line-to-ground (LG) fault on phase a

Conditions: $V_a = Z_fI_a$; $I_b = I_c = 0$.

From $I_b = I_c = 0$: $I_0 = I_1 = I_2 = I_a/3$. The three networks are in **series**:

```formula
$$I_1 = I_2 = I_0 = \frac{E}{Z_1 + Z_2 + Z_0 + 3Z_f}, \qquad I_f = I_a = 3I_1 = \frac{3E}{Z_1 + Z_2 + Z_0 + 3Z_f}$$
(A grounding impedance $Z_n$ of a generator neutral adds $3Z_n$ inside $Z_0$.)
```

```example LG fault on a generator
:::given
Generator 125 MVA, 15.5 kV; $X_1 = 0.1$, $X_2 = 0.05$, $X_0 = 0.01$ pu; neutral grounded through $X_n = 0.01$ pu; unloaded at rated voltage.
:::find
LG fault current.
:::step Zero-sequence path includes $3X_n$: $0.01 + 0.03$
$0.04$
:::step Total: $0.1 + 0.05 + 0.04$
$0.19$
:::step $I_f = 3/0.19$
$15.79$ pu
:::step $I_{base} = 125/(\sqrt3\times15.5)$
$4.656$ kA
:::step Multiply
$15.79\times4.656 = 73.5$ kA
:::answer
About 73.5 kA.
```

![LG fault: the three sequence networks in series](fig:c-ps14-lg)

## Line-to-line (LL) fault between phases b and c

Conditions: $I_a = 0$, $I_b = -I_c$, $V_b - V_c = Z_fI_b$. No path to ground → $I_0 = 0$. Positive and negative networks in **parallel opposition**:

```formula
$$I_1 = -I_2 = \frac{E}{Z_1 + Z_2 + Z_f}, \quad I_0 = 0, \qquad |I_f| = |I_b| = \sqrt3\,|I_1| = \frac{\sqrt3E}{|Z_1 + Z_2 + Z_f|}$$
```

## Double line-to-ground (LLG) fault, phases b and c to ground

Conditions: $I_a = 0$, $V_b = V_c = 0$ (bolted). All three networks in **parallel**:

```formula
$$I_1 = \frac{E}{Z_1 + \dfrac{Z_2Z_0}{Z_2 + Z_0}}, \quad I_2 = -I_1\frac{Z_0}{Z_2 + Z_0}, \quad I_0 = -I_1\frac{Z_2}{Z_2 + Z_0}$$
$$I_1 + I_2 + I_0 = 0 \quad(\text{since } I_a = 0), \qquad \text{ground current } I_n = 3I_0$$
```

## Recognising the fault from sequence currents

```formula
| Fault | Sequence currents |
|---|---|
| 3-phase (LLL) | only $I_1$; $I_2 = I_0 = 0$ |
| LG | $I_1 = I_2 = I_0$ |
| LL | $I_1 = -I_2$, $I_0 = 0$ |
| LLG | all three present, $I_1 + I_2 + I_0 = 0$ |
```

```example Which fault?
:::given
$I_1 = j1.5$, $I_2 = -j0.5$, $I_0 = -j1$ pu.
:::find
Type of fault.
:::step Sum
$j1.5 - j0.5 - j1 = 0$
:::step All three non-zero
not LG (unequal), not LL ($I_0 \ne 0$)
:::answer
LLG.
```

## Comparing fault currents at a generator terminal

```example 3-phase vs LG vs LL
:::given
Solidly grounded generator: $X_1 = X_2 = 0.2$, $X_0 = 0.05$ pu; $E = 1$.
:::find
The three fault currents.
:::step 3-phase: $1/0.2$
$5$ pu
:::step LG: $3/(0.2 + 0.2 + 0.05)$
$3/0.45 = 6.67$ pu
:::step LL: $\sqrt3/(0.2 + 0.2)$
$1.732/0.4 = 4.33$ pu
:::answer
LG (6.67) > 3-phase (5) > LL (4.33). At generator terminals, the **LG fault** gives the largest current because $X_0$ is small; that is why neutrals are grounded through a reactance or resistance.
```

```remember
LL fault current $= \dfrac{\sqrt3}{2}\times$ 3-phase fault current when $Z_1 = Z_2$ (here $0.866\times5 = 4.33$ ✓).
```

## How the exam asks it

```remember
- LG: networks in series, $I_f = 3E/(Z_1 + Z_2 + Z_0 + 3Z_f)$.
- LL: positive ∥ negative, $I_0 = 0$, $I_f = \sqrt3E/(Z_1 + Z_2)$.
- LLG: all three in parallel, $I_1 + I_2 + I_0 = 0$.
- Generator terminal: LG > 3-phase > LL (solidly grounded).
```

```watchout
- In the LG formula the factor is 3 in the numerator **and** $3Z_f$ (or $3Z_n$) in the denominator.
- LL fault has no zero sequence.
```

**Typical GATE-style question:** *"For an LG fault at a generator with $Z_1 = Z_2 = Z_0 = j0.1$ pu, solidly grounded, the fault current is…"* $3 \times 1/(j0.3)$, magnitude **10 pu**.
