## Why a real transformer is not ideal

The ideal transformer of topic 1 had no losses and no voltage drops. A real one differs in four ways. Each one becomes a simple circuit element, and together they make the **equivalent circuit**, a diagram that behaves exactly like the real transformer. Once you have it, regulation and efficiency become simple circuit problems.

```formula
| Imperfection | What it does | Shown as |
|---|---|---|
| Winding **resistance** | $I^2R$ copper loss; a voltage drop | $R_1$, $R_2$ in **series** |
| **Leakage flux** (a little flux links only its own winding) | a reactive voltage drop | leakage reactances $X_1$, $X_2$ in **series** |
| **Core loss** | power lost even on no load | $R_0$ in **shunt** |
| Finite permeability | needs a magnetising current | $X_0$ in **shunt** |
```

### What is leakage flux?

Most of the flux made by the windings stays in the iron and links **both** windings. This is the **mutual flux**, and it transfers the power. But a small part of each winding's flux escapes through the air near the winding and links **only that winding**. This is the **leakage flux**.

Leakage flux induces a voltage only in its own winding, exactly like a small inductor in series with the winding. So we show it as a series **leakage reactance**: $X_1$ for the primary, $X_2$ for the secondary. Leakage is reduced by putting the LV and HV windings close together (one over the other, concentric) or by interleaving them (sandwich windings).

## The exact equivalent circuit

![Exact equivalent circuit referred to the primary](fig:em3-exact-circuit)

Read the figure from left to right:

1. The supply $V_1$ first meets the primary's own resistance $R_1$ and leakage reactance $X_1$.
2. Then comes the **shunt branch**, $R_0$ parallel to $X_0$. It draws the no-load current $I_0$ (topic 2).
3. Then the secondary's $R_2'$ and $X_2'$, and finally the load.

The dashes (′) mean "**referred to the primary side**". That needs explaining.

## Referring quantities to one side

The primary and secondary are at different voltages. To draw them as **one** circuit, we move all the secondary quantities over to the primary side, as if the transformer had a 1:1 ratio. This is called **referring**.

The rule: whatever we do must not change the **power** or the **voltage drop as a fraction**. Since current changes by $N_2/N_1$ when moved across, and power $I^2R$ must stay the same, a resistance must change by $(N_1/N_2)^2$.

```formula
**Secondary referred to primary:**
$$R_2' = R_2\left(\frac{N_1}{N_2}\right)^2\qquad X_2' = X_2\left(\frac{N_1}{N_2}\right)^2\qquad Z_L' = Z_L\left(\frac{N_1}{N_2}\right)^2$$
$$V_2' = V_2\,\frac{N_1}{N_2}\qquad I_2' = I_2\,\frac{N_2}{N_1}$$
```

```remember
- **Impedances** go by the **square** of the turns ratio.
- **Voltages** go by the ratio. **Currents** go by the inverse ratio.
- Referring to the **HV** side makes impedances **bigger**; to the LV side, smaller.
- A quick check: the per-unit value of an impedance is the **same** whichever side it is referred to.
```

```example Worked example 1: referring the secondary resistance
A $\given{2000/200\ \text{V}}$ transformer has a secondary resistance $R_2 = \given{0.02\ \Omega}$. Find $R_2$ referred to the HV side.
:::given $N_1/N_2 = 2000/200$, $R_2 = 0.02\ \Omega$
:::find $R_2'$
:::step Turns ratio.
$2000 \div 200 = 10$
:::step Square it.
$10^2 = 100$
:::step Multiply. $\fx{R_2' = R_2(N_1/N_2)^2}$
$0.02 \times 100 = 2\ \Omega$
:::answer $\ans{R_2' = 2\ \Omega}$
```

## The approximate equivalent circuit

The no-load current is only a few percent of the load current. So the drop it causes in $R_1$ and $X_1$ is tiny. We lose very little accuracy if we move the shunt branch to the **supply terminals**. Then the series elements are all in one line, and they simply add:

![Approximate equivalent circuit](fig:em3-approx-circuit)

```formula
$$R_{01} = R_1 + R_2'\qquad X_{01} = X_1 + X_2'\qquad Z_{01} = \sqrt{R_{01}^2 + X_{01}^2}$$
(subscript 01 = "equivalent, referred to the primary". Referred to the secondary: $R_{02} = R_2 + R_1(N_2/N_1)^2$, etc.)
```

This approximate circuit is the one used for **regulation** and **efficiency**, and its values come straight out of the OC and SC tests (topic 4).

```example Worked example 2: equivalent resistance and reactance
A $\given{2000/200\ \text{V}}$ transformer has $R_1 = \given{2\ \Omega}$, $X_1 = \given{4\ \Omega}$, $R_2 = \given{0.02\ \Omega}$, $X_2 = \given{0.04\ \Omega}$. Find the equivalent resistance and reactance referred to the HV side.
:::given $(N_1/N_2)^2 = 100$
:::find $R_{01}$, $X_{01}$
:::step Refer $R_2$.
$0.02 \times 100 = 2\ \Omega$
:::step Refer $X_2$.
$0.04 \times 100 = 4\ \Omega$
:::step Add. $\fx{R_{01} = R_1 + R_2'}$
$2 + 2 = 4\ \Omega$
:::step Add. $\fx{X_{01} = X_1 + X_2'}$
$4 + 4 = 8\ \Omega$
:::answer $\ans{R_{01} = 4\ \Omega,\ X_{01} = 8\ \Omega}$
```

## Per-unit (percentage) drops

Nameplates and exam questions often give the impedance as a **percentage** rather than in ohms. It is the voltage drop at full-load current, as a fraction of rated voltage.

```definition
- $\varepsilon_r = \dfrac{I_{FL}R_{01}}{V_1}$: per-unit **resistance** drop. It also equals full-load copper loss ÷ kVA rating.
- $\varepsilon_x = \dfrac{I_{FL}X_{01}}{V_1}$: per-unit **reactance** drop.
- $\varepsilon_z = \sqrt{\varepsilon_r^2 + \varepsilon_x^2}$: per-unit **impedance** drop (the "% impedance" on the nameplate).
```

```remember
The **% impedance** is also the voltage that, applied to one winding with the other shorted, drives **full-load current** (the SC test voltage, topic 4). A 5 % impedance transformer on a dead short at rated voltage would carry $1/0.05 = 20$ times full-load current.
```

## The transformer as coupled coils

Leakage can also be described by self and mutual inductances. Let $L_1$, $L_2$ be the self-inductances and $M$ the mutual inductance. Short the secondary ($V_2 = 0$):

1. Secondary: $0 = j\omega L_2I_2 + j\omega MI_1$, so $I_2 = -\dfrac{M}{L_2}I_1$.
2. Primary: $V_1 = j\omega L_1I_1 + j\omega MI_2$.
3. Substitute $I_2$: $V_1 = j\omega\left(L_1 - \dfrac{M^2}{L_2}\right)I_1$.

```formula
$$L_{eff} = L_1 - \frac{M^2}{L_2} = L_1(1 - k^2),\qquad k = \frac{M}{\sqrt{L_1L_2}}$$
This is the leakage inductance seen from the primary with the secondary shorted, i.e. during an SC test.
```

```example Worked example 3: effective inductance with the secondary shorted (APSC-type)
A transformer has $L_1 = \given{800\ \text{mH}}$, $L_2 = \given{600\ \text{mH}}$ and $M = \given{480\ \text{mH}}$. Find the inductance seen by the source when the secondary is shorted.
:::given $L_1 = 800$ mH, $L_2 = 600$ mH, $M = 480$ mH
:::find $L_{eff}$
:::step Square $M$.
$480^2 = 230{,}400$
:::step Divide by $L_2$. $\fx{M^2/L_2}$
$230{,}400 \div 600 = 384$ mH
:::step Subtract from $L_1$. $\fx{L_{eff} = L_1 - M^2/L_2}$
$800 - 384 = 416$ mH
:::answer $\ans{L_{eff} = 416\ \text{mH}}$. Check: $k = 480/\sqrt{800 \times 600} = 0.693$, $k^2 = 0.48$, $800 \times 0.52 = 416$ ✓
```

## Why the flux falls slightly with load

In the exact circuit, $E_1 = V_1 - I_1(R_1 + jX_1)$. As load rises, $I_1$ rises, the drop grows, and $E_1$ falls a little. Since $\phi_m \propto E_1$, the **core flux decreases slightly as load increases**. (In an ideal transformer it would stay exactly constant.)

## How the exam asks it

```remember
**One-liners that keep coming:**
- Series elements: $R_1, X_1, R_2, X_2$ (copper loss, leakage). Shunt: $R_0, X_0$ (core loss, magnetising).
- Leakage flux links only its own winding → **leakage reactance**.
- Refer impedances by the **square** of the turns ratio.
- Approximate circuit: shunt branch moved to the supply; $R_{01} = R_1 + R_2'$, $X_{01} = X_1 + X_2'$.
- Secondary shorted: $L_{eff} = L_1 - M^2/L_2 = L_1(1 - k^2)$.
- Flux of a practical transformer **decreases slightly** with load.
```

```watchout
- Impedances use the **square** of the turns ratio; voltages and currents do not.
- Referring to the HV side makes impedances **bigger**.
```
