## Voltage regulation: how much the voltage sags under load

Hold the speed and the field current steady, and load the alternator. The terminal voltage changes, because of the drop across $X_s$ and the armature reaction. How much it changes is the **regulation**.

```definition
$$\fx{\text{Regulation} = \frac{E - V}{V}\times100\ \%}$$
$E$ = no-load voltage (same field current and speed), $V$ = rated full-load terminal voltage.
```

Look back at the three phasor diagrams of the last topic. The same machine at the same current gives very different regulation depending on the power factor.

```example Worked example 1: regulation at three power factors
A generator has $\given{X_s = 1.0\ \text{pu}}$, $R_a = 0$. It delivers $\given{1.0\ \text{pu}}$ current at $\given{1.0\ \text{pu}}$ voltage. Find the regulation at 0.8 lagging, unity and 0.8 leading.
:::given $V = 1$, $I = 1$, $X_s = 1$
:::find regulation at three pfs
:::step 0.8 lagging: from the last topic, $E = |1.6 + j0.8|$
$1.79$ pu → regulation $+79\ \%$
:::step Unity: $\mathbf E = 1 + j1.0$
$|E| = 1.414$ pu → regulation $+41.4\ \%$
:::step 0.8 leading: $\mathbf E = 0.4 + j0.8$
$|E| = 0.89$ pu → regulation $-11\ \%$
:::answer $\ans{+79\ \%,\ +41\ \%,\ -11\ \%}$. Lagging loads are the worst; a strongly leading load gives **negative** regulation.
```

```remember
- Lagging pf: $E > V$ always → **positive** regulation, and large.
- Unity pf: small positive.
- Leading pf: **negative** regulation ($V > E$) once the current leads enough. For a slightly leading load, $E$ can still be above $V$.
```

This is why an alternator needs an **automatic voltage regulator (AVR)**: as the load and its power factor change, the AVR adjusts the field current to hold the terminal voltage steady.

## Finding $X_s$: the open-circuit and short-circuit tests

You cannot load a 200 MW machine in a test bay. So, like the transformer, we find its constants from two easy tests at rated speed.

![Open-circuit and short-circuit characteristics](fig:em8-occ-scc)

```definition
- **Open-circuit (OC) test:** rated speed, terminals open. Record the emf $E$ against field current $I_f$. The curve (the **OCC**) is straight at first, then **bends** as the iron **saturates**. It is the magnetisation curve of the machine.
- **Short-circuit (SC) test:** rated speed, terminals shorted through ammeters. Record $I_{sc}$ against $I_f$. The curve (the **SCC**) is a **straight line**, because on short circuit the armature reaction is strongly demagnetising and the iron is far from saturation.
```

```formula
Synchronous impedance per phase, read at the **same field current**:
$$\fx{Z_s = \frac{E_{oc,\ \text{per phase}}}{I_{sc}}}, \qquad X_s = \sqrt{Z_s^2 - R_a^2}$$
```

```example Worked example 2: internal drop
A field current of $\given{20\ \text{A}}$ gives $\given{400\ \text{A}}$ on short circuit and $\given{2000\ \text{V}}$ on open circuit. Find the internal voltage drop at a load current of $\given{200\ \text{A}}$.
:::given at $I_f = 20$ A: $E = 2000$ V, $I_{sc} = 400$ A
:::find drop at 200 A
:::step $\fx{Z_s = E/I_{sc}}$
$2000 \div 400 = 5\ \Omega$
:::step Drop $\fx{= IZ_s}$
$200 \times 5 = 1000$ V
:::answer $\ans{1000\ \text{V}}$
```

```example Worked example 3: scaling the SC current (GATE type)
A star-connected, $\given{400\ \text{V}}$ machine gives $\given{400\ \text{V}}$ (line) on open circuit at $I_f = \given{2.3\ \text{A}}$. On short circuit it gives $\given{10\ \text{A}}$ at $I_f = \given{1.5\ \text{A}}$. Find $Z_s$ per phase at rated voltage.
:::given OC: 400 V line at 2.3 A. SC: 10 A at 1.5 A.
:::find $Z_s$ per phase
:::step The two readings are at different field currents. The SCC is straight, so scale it to 2.3 A.
$I_{sc} = 10 \times 2.3 \div 1.5 = 15.33$ A
:::step Phase voltage (star)
$400 \div \sqrt3 = 230.9$ V
:::step $\fx{Z_s = E_{ph}/I_{sc}}$
$230.9 \div 15.33 = 15.06\ \Omega$
:::answer $\ans{Z_s = 15.06\ \Omega\ \text{per phase}}$. The two traps: use the **same field current**, and use the **phase** voltage.
```

## Short-circuit ratio

```formula
$$\fx{SCR = \frac{I_f\ \text{for rated voltage on open circuit}}{I_f\ \text{for rated current on short circuit}} \approx \frac{1}{X_{s,\text{pu}}}}$$
```

```example Worked example 4: short-circuit ratio
For the machine above, rated current is $\given{10\ \text{A}}$. Find the SCR and the approximate per-unit synchronous reactance.
:::given $I_f$ for rated V on OC $= 2.3$ A; $I_f$ for rated I on SC $= 1.5$ A
:::find SCR, $X_{s,pu}$
:::step $\fx{SCR = I_{f,oc}/I_{f,sc}}$
$2.3 \div 1.5 = 1.53$
:::step $\fx{X_{s,pu} \approx 1/SCR}$
$1 \div 1.53 = 0.65$ pu
:::answer $\ans{SCR = 1.53;\ X_s \approx 0.65\ \text{pu}}$
```

```remember
**High SCR** → small $X_s$ → **better regulation**, **higher stability limit** (larger $P_{max}$), larger short-circuit current, but a **bigger, heavier, costlier** machine (more iron, larger air gap).
Typical SCR: turbo-alternators 0.5 to 0.7; hydro generators 1.0 to 1.5.
```

## Methods of finding regulation

The OC and SC tests can be combined in different ways to predict regulation. Each treats saturation and armature reaction a little differently.

```remember
| Method | Assumption | Result |
|---|---|---|
| **EMF (synchronous impedance)** | unsaturated $Z_s$, treats armature reaction as a reactance drop | **pessimistic** (too high) |
| **MMF (ampere-turn)** | treats leakage reactance drop as if it were armature reaction (mmf) | **optimistic** (too low) |
| **ZPF (Potier triangle)** | separates leakage reactance $X_l$ (Potier reactance) from armature reaction | **most accurate** |
| **ASA (modified MMF)** | MMF method with a correction for saturation | accurate |
```

```remember
The **zero power factor (ZPF) test** loads the machine with a pure inductive load at rated current. Together with the OCC, it gives the **Potier triangle**, whose height gives the **leakage reactance** drop and whose base gives the **armature reaction** mmf.
```

## Salient-pole machines: two-reaction theory

In a salient-pole machine the air gap is short under the poles and long between them. Flux finds it easy to go along the pole axis and hard to go across. So the armature mmf is split into two parts with two reactances:

```definition
- **d-axis (direct axis):** along the pole centre, short air gap → **large** reactance $X_d$.
- **q-axis (quadrature axis):** between the poles, long air gap → **small** reactance $X_q$.
Always $X_d > X_q$ in a salient-pole machine. In a cylindrical rotor, $X_d = X_q = X_s$.
```

```formula
**Slip test:** drive the rotor slightly away from synchronous speed with the field **open**, and apply reduced 3-phase voltage to the stator. The armature current and voltage swing slowly up and down as the poles slide past the stator field.
$$X_d = \frac{V_{max}}{I_{min}}, \qquad X_q = \frac{V_{min}}{I_{max}}$$
```

```example Worked example 5: slip test
In a slip test, per phase: $\given{V_{max} = 110\ \text{V}}$, $\given{V_{min} = 105\ \text{V}}$, $\given{I_{max} = 12\ \text{A}}$, $\given{I_{min} = 8\ \text{A}}$. Find $X_d$ and $X_q$.
:::given $V_{max} = 110$, $V_{min} = 105$, $I_{max} = 12$, $I_{min} = 8$
:::find $X_d$, $X_q$
:::step $\fx{X_d = V_{max}/I_{min}}$ (pole aligned: high impedance, least current)
$110 \div 8 = 13.75\ \Omega$
:::step $\fx{X_q = V_{min}/I_{max}}$
$105 \div 12 = 8.75\ \Omega$
:::answer $\ans{X_d = 13.75\ \Omega,\ X_q = 8.75\ \Omega}$
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Regulation $= (E - V)/V$. Lagging: large positive. Leading: can be **negative**.
- OCC bends (saturation); SCC is **straight** (no saturation on short circuit).
- $Z_s = E_{oc,ph}/I_{sc}$ at the **same field current**; use **phase** values.
- $SCR \approx 1/X_{s,pu}$; high SCR → better regulation and stability, costlier machine.
- EMF method: pessimistic. MMF method: optimistic. ZPF (Potier): most accurate.
- Salient pole: $X_d > X_q$. Slip test: $X_d = V_{max}/I_{min}$, $X_q = V_{min}/I_{max}$.
```

**Typical GATE-style question:** *"Regulation calculated by the synchronous impedance method is generally…"* The answer is **higher than the actual value** (pessimistic).
