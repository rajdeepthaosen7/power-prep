## Each sequence sees its own impedance

```definition
- **Positive-sequence impedance $Z_1$**: the impedance an element shows when only positive-sequence currents flow (this is the normal per-phase impedance).
- **Negative-sequence impedance $Z_2$**: impedance to negative-sequence currents.
- **Zero-sequence impedance $Z_0$**: impedance to zero-sequence currents (all three phases in phase, returning by neutral/earth).
```

For a balanced (symmetrical) element the three sequences do not mix, so we can draw three separate per-phase circuits: the **positive, negative and zero sequence networks**.

## Transmission lines

A transposed line has self-impedance $Z_s$ per phase and mutual impedance $Z_m$ between phases.

- **Positive sequence:** the other two phase currents add up to $-I_a$, so the mutual effect subtracts: $Z_1 = Z_s - Z_m$.
- **Negative sequence:** the same: $Z_2 = Z_s - Z_m$.
- **Zero sequence:** all three currents are equal and in phase, so the mutual effects add: $Z_0 = Z_s + 2Z_m$.

```formula
$$Z_1 = Z_2 = Z_s - Z_m, \qquad Z_0 = Z_s + 2Z_m$$
$$Z_s = \frac{Z_0 + 2Z_1}{3}, \qquad Z_m = \frac{Z_0 - Z_1}{3}$$
```

```remember
- Any **static** symmetrical element (line, cable, transformer): $Z_1 = Z_2$.
- For an overhead line $Z_0 \approx 2$ to 3.5 × $Z_1$ (zero-sequence current returns through earth and ground wires, with large mutual coupling).
```

```example Line from self and mutual reactance
:::given
Transposed line: $X_s = 0.4\ \Omega$/km, $X_m = 0.1\ \Omega$/km.
:::find
$X_1$ and $X_0$.
:::step $X_1 = 0.4 - 0.1$
$0.3\ \Omega$/km
:::step $X_0 = 0.4 + 2\times0.1$
$0.6\ \Omega$/km
:::answer
$X_1 = 0.3$, $X_0 = 0.6\ \Omega$/km.
```

```example Back from sequence to phase values
:::given
$Z_1 = 15\ \Omega$, $Z_0 = 48\ \Omega$.
:::find
$Z_s$ and $Z_m$.
:::step $Z_m = (48 - 15)/3$
$11\ \Omega$
:::step $Z_s = Z_1 + Z_m = 15 + 11$
$26\ \Omega$
:::answer
$Z_s = 26\ \Omega$, $Z_m = 11\ \Omega$.
```

## Synchronous machines

```remember
- $Z_1$ = the usual reactance ($X_d''$, $X_d'$ or $X_d$ depending on time).
- $Z_2$: negative-sequence currents make a field rotating **backwards**, at twice synchronous speed relative to the rotor; the rotor circuits react strongly, so $X_2 \approx X_d''$ (small), and $X_1 \ne X_2$ for a rotating machine.
- $Z_0$: very small (only leakage), because the three zero-sequence mmfs cancel in the air gap.
- Only the **positive-sequence** network contains the generator emf; negative and zero networks have no source.
- If the neutral is grounded through $Z_n$, the zero-sequence network has $3Z_n$ in series (the neutral carries $3I_0$, so the drop per phase is $3I_0Z_n$).
```

## Transformers: zero-sequence connections

For positive and negative sequence a transformer is just its leakage impedance. For **zero sequence**, it depends on the winding connections, because zero-sequence current can flow in a winding only if it has a path back:

```formula
| Connection (side P – side S) | Zero-sequence path |
|---|---|
| Y grounded – Y grounded | passes through: line P – $Z_0$ – line S |
| Y grounded – Δ | P side connects to the reference through $Z_0$ (current circulates inside the Δ); S side is **open** |
| Δ – Δ | open on both sides (current only circulates inside the Δs) |
| Y ungrounded – anything | open on the Y side (no return path) |
| Y grounded through $Z_n$ | adds $3Z_n$ in series on that side |
```

```remember
- A **delta** winding traps zero-sequence current: it circulates inside the delta but cannot pass to the lines.
- An **ungrounded star** blocks zero-sequence current completely.
```

## How the exam asks it

```remember
- Line: $Z_1 = Z_2 = Z_s - Z_m$, $Z_0 = Z_s + 2Z_m$; $Z_0 > Z_1$.
- Machine: $Z_1 \ne Z_2$; $Z_0$ smallest; emf only in positive network; $3Z_n$ in zero network.
- Transformer zero sequence depends on Y-grounded/Y/Δ connection.
```

```watchout
- $Z_0 = Z_s + 2Z_m$ (two mutuals), not $Z_s + Z_m$.
- A valid line set has $Z_1 = Z_2 < Z_0$.
```

**Typical GATE-style question:** *"For a transmission line, the relation between sequence impedances is…"* $Z_1 = Z_2 < Z_0$.
