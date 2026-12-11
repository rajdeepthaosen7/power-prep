## Source inductance: current cannot switch instantly

So far we assumed the supply is ideal. A real supply (transformer, line) has **inductance** $L_s$. When the next thyristor is fired, the current $I_d$ must move from the outgoing thyristor to the incoming one. Through an inductance, current cannot jump, so this takes a short time.

```definition
- **Commutation overlap**: the interval during which **both** the outgoing and the incoming thyristors conduct together.
- **Overlap angle $\mu$**: its length in electrical degrees.
```

### What the output does during overlap

During overlap the two conducting devices connect two supply voltages together through their inductances. The output takes the **average of the two**:

- In a **single-phase bridge**, the two "phases" are $+v_s$ and $-v_s$; their average is **zero**, so the output is **0** during overlap (the bridge shorts the supply for a moment).
- In a **3-phase full converter** (or half-wave), the output during overlap equals the **average of the two phase voltages** that are commutating.

Either way, a piece of output voltage is lost every commutation, so the average DC voltage **falls**:

```formula
$$\text{1-phase full: } V_{dc} = \frac{2V_m}{\pi}\cos\alpha - \frac{2\omega L_s}{\pi}I_d = \frac{V_m}{\pi}[\cos\alpha + \cos(\alpha+\mu)]$$
$$\text{3-phase full: } V_{dc} = \frac{3V_{mL}}{\pi}\cos\alpha - \frac{3\omega L_s}{\pi}I_d$$
```

```remember
- The drop $\dfrac{p\,\omega L_s}{2\pi}I_d$ (with $p$ = pulse number) behaves like a **resistance** in series with the output, but it dissipates **no** power.
- Overlap grows with load current and with $L_s$; it shrinks when $\alpha$ is near 90°.
- The input current now rises and falls with sloping edges; its fundamental lags the voltage by about $\alpha + \mu/2$.
```

```formula
$$\text{Displacement factor (with overlap)} \approx \cos\left(\alpha + \frac{\mu}{2}\right)$$
```

```example Displacement factor with overlap
:::given
Single-phase full bridge; $\alpha = 25^\circ$, $\mu = 10^\circ$.
:::find
Displacement factor.
:::step $\alpha + \mu/2$
$25 + 5 = 30^\circ$
:::step Cosine
$\cos30^\circ = 0.866$
:::answer
0.866. ($\cos25^\circ = 0.906$ would ignore the overlap.)
```

```example Output voltage with overlap
:::given
1-phase full bridge: $V_m = 325$ V, $\alpha = 30^\circ$, $\mu = 30^\circ$.
:::find
$V_{dc}$.
:::step $\cos30^\circ + \cos60^\circ$
$0.866 + 0.5 = 1.366$
:::step $V_m/\pi$
$325/3.1416 = 103.5$ V
:::step Multiply
$103.5\times1.366 = 141.4$ V
:::answer
141 V (without overlap it would be $207\times0.866 = 179$ V).
```

## The dual converter

A single full converter gives two quadrants: voltage either sign, current one direction only. A DC motor that must run and brake in **both directions** needs **four** quadrants.

```definition
A **dual converter** is two full converters connected **back to back** (anti-parallel) across the same DC load. Converter 1 carries positive load current; converter 2 carries negative load current. Together they give **four-quadrant** operation.
```

Their firing angles are kept so that their **average** voltages are equal and opposite (one rectifying, one inverting):

```formula
$$\alpha_1 + \alpha_2 = 180^\circ$$
```

### Circulating current

Even when the average voltages match, the **instantaneous** voltages of the two converters are not equal at every instant. The difference drives a **circulating current** round the loop formed by the two converters (not through the load).

```remember
- In the **circulating-current mode**, both converters are kept on and a **reactor (inductor)** is put between them to limit the circulating current. Advantage: the load current can reverse **smoothly and quickly**, because both converters are always ready. Disadvantage: the reactor is bulky and costly, and the circulating current adds losses.
- In the **circulating-current-free mode**, only one converter is fired at a time. No reactor, but a small **dead time** is needed when changing over.
```

## How the exam asks it

```remember
- Overlap: both thyristors conduct; output = average of the commutating voltages (zero in a 1-ph bridge).
- $V_{dc}$ falls by $\frac{p\omega L_s}{2\pi}I_d$; displacement factor ≈ $\cos(\alpha + \mu/2)$.
- Dual converter: two full converters back to back; four quadrants; $\alpha_1 + \alpha_2 = 180^\circ$.
- Circulating current: limited by a reactor; allows smooth current reversal.
```

```watchout
- During overlap in a 3-phase converter the output is **not** zero; it is the average of the two conducting phases.
- The circulating current flows between the converters, not through the load.
```

**Typical GATE-style question:** Source inductance in a controlled rectifier (A) raises the average output (B) lowers the average output because of overlap (C) has no effect (D) makes α larger than 180°. Answer: (B)
