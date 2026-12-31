## Each sequence sees its own impedance

Splitting currents into sequences is only useful if each sequence can be solved on its own. It can, because each piece of equipment answers each sequence in its own way. A line, for example, opposes zero-sequence current far more than positive-sequence current. So each element gets three impedances.

```definition
- **Positive-sequence impedance $Z_1$**: the impedance an element shows when only positive-sequence currents flow (this is the normal per-phase impedance).
- **Negative-sequence impedance $Z_2$**: impedance to negative-sequence currents.
- **Zero-sequence impedance $Z_0$**: impedance to zero-sequence currents (all three phases in phase, returning by neutral/earth).
```

For a balanced (symmetrical) element the three sequences do not mix: positive-sequence current produces only positive-sequence voltage drop, and so on. So we can draw three separate per-phase circuits: the **positive, negative and zero sequence networks**.

## Transmission lines

A transposed line has self-impedance $Z_s$ per phase and mutual impedance $Z_m$ between each pair of phases. The voltage drop in phase a is its own current through $Z_s$, plus the push from the other two phases' currents through $Z_m$:
$$\Delta V_a = Z_sI_a + Z_m(I_b + I_c)$$

- **Positive (or negative) sequence:** the three currents add to zero, so $I_b + I_c = -I_a$. The neighbours' field works **against** phase a's own: $\Delta V_a = (Z_s - Z_m)I_a$.
- **Zero sequence:** all three currents are equal and in phase, so $I_b + I_c = 2I_a$. The neighbours' field **helps** phase a's own: $\Delta V_a = (Z_s + 2Z_m)I_a$.

![Why a line offers more impedance to zero-sequence current](fig:c-ps14-mutual)

There is a second reason $Z_0$ is large: zero-sequence current has to come back through the earth or ground wires, a long, poor return path far from the conductors.

```formula
$$Z_1 = Z_2 = Z_s - Z_m, \qquad Z_0 = Z_s + 2Z_m$$
$$Z_s = \frac{Z_0 + 2Z_1}{3}, \qquad Z_m = \frac{Z_0 - Z_1}{3}$$
```

```remember
- Any **static** symmetrical element (line, cable, transformer): $Z_1 = Z_2$, because the element cannot tell a-b-c order from a-c-b order.
- For an overhead line $Z_0 \approx 2$ to 3.5 × $Z_1$ (zero-sequence current returns through earth and ground wires, with large mutual coupling).
```

```example Line from self and mutual reactance
A transposed line has $\given{X_s = 0.4\ \Omega/\text{km}}$ and $\given{X_m = 0.1\ \Omega/\text{km}}$. Find $X_1$ and $X_0$.
:::given $X_s = 0.4$, $X_m = 0.1\ \Omega$/km
:::find $X_1$ and $X_0$
:::idea In balance the neighbours' currents add up to minus one's own, so they help. In step, they all hinder.
:::step $X_1 = 0.4 - 0.1$
$0.3\ \Omega$/km
:::step $X_0 = 0.4 + 2\times0.1$
$0.6\ \Omega$/km
:::answer $\ans{X_1 = 0.3,\ X_0 = 0.6\ \Omega/\text{km}}$
:::more **Neighbours who pull in different directions help each other; if all pull the same way they all get stuck.**

**Wrong turns**
- X₁ = X_s + X_m.
- X₀ = X_s − 2X_m.
- X₂ different: for lines X₂ = X₁ ✓: nothing turns.

**Where from?** V_a = X_s I_a + X_m(I_b + I_c); balanced: I_b + I_c = −I_a: minus; in step: +2I_a ✓ two lines, never to be forgotten.

**Typical:** X₀/X₁ = 2 to 3.5 with earth return.

**100 km:** 30 and 60 Ω; LG at the end from a stiff 132 kV source: 3 · 76.2/(30 + 30 + 60) = 1.9 kA; three-phase 2.54 kA ✓.

**For machines** X₂ ≠ X₁: about X_d″; X₀ very small.

**Capacitances the other way:** C₁ > C₀.

**Earth wire** lowers X₀ ✓.

**Telephone lines** beside: only zero sequence disturbs them: balanced currents cancel far away.
:::remember **X₁ = X_s − X_m, X₀ = X_s + 2X_m.**
```

```example Back from sequence to phase values
A line has $\given{Z_1 = 15\ \Omega}$ and $\given{Z_0 = 48\ \Omega}$. Find $Z_s$ and $Z_m$.
:::given $Z_1 = 15$, $Z_0 = 48\ \Omega$
:::find $Z_s$ and $Z_m$
:::idea The same two lines, turned round.
:::step $Z_0 - Z_1 = 3Z_m$, so $Z_m = (48 - 15)/3$
$11\ \Omega$
:::step $Z_s = Z_1 + Z_m = 15 + 11$
$26\ \Omega$
:::answer $\ans{Z_s = 26\ \Omega,\ Z_m = 11\ \Omega}$
:::more **Two equations, two unknowns,** solved with one subtraction.

**Wrong turns**
- Z_m = 33.
- Z_s = 15 − 11.
- (48 + 15)/3 = 21.

**Direct:** Z_s = (Z₀ + 2Z₁)/3 = 78/3 = 26 ✓.

**Check:** 26 − 11 = 15; 26 + 22 = 48 ✓.

**What are they good for?** Loop impedance of one phase with earth return: Z_s = 26: the current for a phase-to-earth fault at the end: V/26 ✓ = 3V/(15 + 15 + 48): the same: a lovely proof that symmetrical components bring nothing new: only order.

**Distance relay:** measures 15 Ω only if it is told k = (Z₀ − Z₁)/3Z₁ = 0.73: "residual compensation" ✓: I_a + 0.73 · 3I₀.

**Complex values:** same formulas with R and X separately.

**Matrix view:** eigenvalues of a circulant matrix: Z_s − Z_m twice, Z_s + 2Z_m once ✓ maths link.
:::remember **Z_m = (Z₀ − Z₁)/3.**
```

## Synchronous machines

A rotating machine is **not** a static element: it can tell the two phase orders apart, so $Z_1 \neq Z_2$.

- **$Z_1$** is the usual reactance ($X_d''$, $X_d'$ or $X_d$, depending on time; previous chapter).
- **$Z_2$: a field running backwards.** Negative-sequence currents in the stator make a field that turns **opposite** to the rotor. Relative to the rotor it sweeps past at twice synchronous speed. The rotor's damper and field circuits see a fast-changing flux all the time, so they always oppose it, just as in the first cycles of a short circuit. So the machine always shows a small, subtransient-like reactance: $X_2 \approx X_d''$.
- **$Z_0$: the fields cancel.** Zero-sequence currents are equal and in phase in three windings placed 120° apart in space. Their three magnetic fields in the air gap add to zero, just as $1 + a + a^2 = 0$. With no air-gap field, only the small leakage flux round the slots and end turns is left. So $X_0$ is the **smallest** of the three.

```remember
- $Z_1$ = the usual reactance ($X_d''$, $X_d'$ or $X_d$ depending on time).
- $Z_2 \approx X_d''$ (small), and $X_1 \ne X_2$ for a rotating machine.
- $Z_0$: very small (only leakage), because the three zero-sequence fields cancel in the air gap.
- Only the **positive-sequence** network contains the generator emf; negative and zero networks have no source (a generator is built to make a balanced a-b-c set and nothing else).
- If the neutral is grounded through $Z_n$, the zero-sequence network has $3Z_n$ in series.
```

**Why $3Z_n$?** The neutral carries the whole of $I_a + I_b + I_c = 3I_0$, so the drop across $Z_n$ is $3I_0Z_n$. That drop appears in series with every phase. The zero-sequence network is drawn for one phase carrying $I_0$, so to give the same drop it must contain $3Z_n$. Positive and negative currents add to zero in the neutral, so $Z_n$ does not appear in those networks at all.

## Transformers: zero-sequence connections

For positive and negative sequence a transformer is just its leakage impedance. For **zero sequence**, it depends on the winding connections. The rule comes from balancing ampere-turns: current can flow in one winding **only if a matching current can flow in the other winding** on the same core.

- A **grounded star** gives zero-sequence current a path (out on the lines, back by the neutral).
- An **ungrounded star** gives none: $I_a + I_b + I_c$ must be zero with no neutral.
- A **delta** lets zero-sequence current **circulate round the delta** (it is three equal currents chasing each other round a loop), but none of it can leave into the lines, because each line current is the difference of two equal winding currents.

![A grounded-star / delta transformer: zero-sequence current circulates inside the delta and none reaches the delta-side lines](fig:c-ps14-delta)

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
- This is why an earth fault on the delta side of a Yg–Δ transformer draws no zero-sequence current from the star side.
```

## How the exam asks it

```remember
- Line: $Z_1 = Z_2 = Z_s - Z_m$, $Z_0 = Z_s + 2Z_m$; $Z_0 > Z_1$.
- Machine: $Z_1 \ne Z_2$; $Z_2 \approx X_d''$; $Z_0$ smallest; emf only in positive network; $3Z_n$ in zero network.
- Transformer zero sequence depends on Y-grounded/Y/Δ connection.
```

```watchout
- $Z_0 = Z_s + 2Z_m$ (two mutuals), not $Z_s + Z_m$.
- A valid line set has $Z_1 = Z_2 < Z_0$.
```

**Typical GATE-style question:** *"For a transmission line, the relation between sequence impedances is…"* $Z_1 = Z_2 < Z_0$.
