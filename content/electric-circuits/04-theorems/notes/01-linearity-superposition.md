## Why we need network theorems

With KCL, KVL, nodal and mesh analysis we can solve any circuit. But often we only want **one** current, or we want to know what happens when **one** resistor (the load) is changed again and again. Solving the whole circuit every time is slow. **Network theorems** are short cuts that make such jobs easy. They all rest on one property: **linearity**.

## What a linear circuit is

```definition
An element is **linear** if its voltage–current relation is a straight line through the origin: $v = Ri$, $v = L\,di/dt$, $i = C\,dv/dt$, and dependent sources like $v = k\,i_x$.
A **linear circuit** contains only linear elements and independent sources.
```

A linear circuit obeys two rules:

```definition
1. **Homogeneity (scaling):** multiply every source by $k$ → every voltage and current is multiplied by $k$.
2. **Additivity:** the response to two sources acting together = the sum of the responses to each acting alone.
Together they make the **principle of superposition**.
```

```remember
- A diode, a transistor in saturation, an iron-cored coil that saturates, a lamp whose filament resistance changes with heat: these are **non-linear**, and superposition fails for them.
- In MCQs, "homogeneity and superposition apply to …" expects **linear time-invariant** systems (strictly, linearity alone is enough).
```

```example Homogeneity
:::given
In a resistive circuit, a 10 V source makes 2 A flow in resistor $R$.
:::find
Current in $R$ if the source becomes 25 V.
:::step Scale factor
$25/10 = 2.5$
:::step Current scales too
$2\times2.5 = 5$ A
:::answer
5 A. No need to know any resistor value.
```

## The superposition theorem

```definition
**Superposition theorem:** In a linear circuit with **more than one independent source**, the current (or voltage) in any element equals the **algebraic sum** of the currents (or voltages) produced by each independent source acting **alone**, with all other independent sources switched off.
```

### How to "switch off" a source

An ideal source switched off must give **zero** of what it normally gives:
- a **voltage source** gives 0 V → replace it by a **short circuit** (a wire);
- a **current source** gives 0 A → replace it by an **open circuit** (remove it).

If a practical source has internal resistance, that resistance **stays** in the circuit.

**Dependent sources are never switched off.** Their value depends on some current or voltage in the circuit, so they stay and act in every sub-circuit.

### Step by step

1. Keep one independent source; switch off all others.
2. Find the wanted current or voltage (mark its direction).
3. Repeat for each independent source.
4. **Add** the results, with signs (opposite directions subtract).

```example Two sources, one resistor
:::given
A 12 V source with 4 Ω in series feeds node A; a 3 A current source also feeds node A; a 2 Ω resistor goes from A to ground.
:::find
Current in the 2 Ω resistor.
:::step 12 V alone (current source opened): series loop 4 + 2
$12/6 = 2$ A downward in 2 Ω
:::step 3 A alone (12 V shorted): 3 A splits between 4 Ω and 2 Ω
share of 2 Ω $= 3\times\dfrac{4}{4+2} = 2$ A downward
:::step Same direction → add
$2 + 2 = 4$ A
:::answer
4 A downward. Check with nodal analysis: $\dfrac{V_A - 12}{4} + \dfrac{V_A}{2} = 3$ → $V_A - 12 + 2V_A = 12$ → $V_A = 8$ V → $8/2 = 4$ A ✓.
```

```remember
Superposition is used when a circuit has **several independent sources** (voltage and/or current). With a single source there is nothing to superpose.
```

## Superposition does not work for power

Power in a resistor is $P = I^2R$: it depends on the **square** of current, which is not linear. So we **add currents first, then square**. Adding the powers is wrong.

```example Power from each source alone
:::given
Resistor $R$ takes 2 W with $V$ alone, 8 W with $I$ alone; both currents in the same direction.
:::find
Power with both sources.
:::step Current from $V$ alone: $i_1 = \sqrt{2/R}$
$i_1$
:::step Current from $I$ alone: $i_2 = \sqrt{8/R} = 2\sqrt{2/R}$
$i_2 = 2i_1$
:::step Total current
$i_1 + 2i_1 = 3i_1$
:::step Power ∝ current²
$P = 9\times2 = 18$ W
:::answer
18 W, **not** 2 + 8 = 10 W. If the currents were opposite: $i = i_1$, $P = 2$ W.
```

```formula
$$P_{total} = \left(\sqrt{P_1} \pm \sqrt{P_2}\right)^2$$
(+ when the currents are in the same direction, − when opposite)
```

## How the exam asks it

```remember
- Linear = homogeneity + additivity = superposition.
- Switch off: voltage source → short; current source → open; dependent sources stay.
- Add currents/voltages with signs; never add powers.
- $P = (\sqrt{P_1} \pm \sqrt{P_2})^2$.
```

```watchout
- A current source is switched off by **opening** it, not shorting it.
- Superposition works with AC too, but only for sources of the **same** frequency added as phasors; sources of different frequencies are added in the **time domain**.
```

**Typical GATE-style question:** A circuit has two sources. With only source 1, the current in R is 2 A; with only source 2, it is −3 A. With both, the current is (A) 5 A (B) −1 A (C) 1 A (D) −5 A. Answer: (B).
