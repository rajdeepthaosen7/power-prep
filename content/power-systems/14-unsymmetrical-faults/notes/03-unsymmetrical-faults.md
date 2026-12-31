## The idea

At the fault point, write the conditions the fault forces on the phase voltages and currents, change them into sequence quantities, and see how the three sequence networks must be **connected** to satisfy them. Then the sequence currents come from one simple circuit.

Notation: $E$ = prefault voltage (1 pu if not given); $Z_1, Z_2, Z_0$ = Thevenin sequence impedances seen from the fault; $Z_f$ = fault impedance.

Seen from the fault, each sequence network is a Thevenin circuit. Only the positive one has a source:
$$V_1 = E - Z_1I_1, \qquad V_2 = -Z_2I_2, \qquad V_0 = -Z_0I_0$$
Every fault below is solved with these three lines plus the fault's own conditions.

## Single line-to-ground (LG) fault on phase a

**Conditions:** $I_b = I_c = 0$ and $V_a = Z_fI_a$.

**Step 1: currents.** Put $I_b = I_c = 0$ into the sequence formulas: $I_0 = \frac13I_a$, $I_1 = \frac13(I_a + 0 + 0) = \frac13I_a$, $I_2 = \frac13I_a$. All three are equal.

**Step 2: voltages.** $V_a = V_0 + V_1 + V_2 = Z_f\cdot3I_1$. Substitute the three Thevenin lines:
$$E - Z_1I_1 - Z_2I_1 - Z_0I_1 = 3Z_fI_1$$

**Step 3: read it as a circuit.** The same current flows through $Z_1$, $Z_2$, $Z_0$ and $3Z_f$ one after another: the three networks are in **series**.

```formula
$$I_1 = I_2 = I_0 = \frac{E}{Z_1 + Z_2 + Z_0 + 3Z_f}, \qquad I_f = I_a = 3I_1 = \frac{3E}{Z_1 + Z_2 + Z_0 + 3Z_f}$$
(A grounding impedance $Z_n$ of a generator neutral adds $3Z_n$ inside $Z_0$.)
```

![LG fault: the three sequence networks in series](fig:c-ps14-lg)

```example LG fault on a generator
A $\given{125\ \text{MVA}}$, $\given{15.5\ \text{kV}}$ generator has $\given{X_1 = 0.1}$, $\given{X_2 = 0.05}$, $\given{X_0 = 0.01}$ pu and its neutral is grounded through $\given{X_n = 0.01\ \text{pu}}$. It is unloaded at rated voltage. Find the LG fault current at its terminals.
:::given $X_1 = 0.1$, $X_2 = 0.05$, $X_0 = 0.01$, $X_n = 0.01$ pu; 125 MVA, 15.5 kV
:::find $I_f$ in kA
:::idea At an earth fault all three networks lie in series. The neutral impedance carries three times I₀.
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
:::answer $\ans{I_f \approx 73.5\ \text{kA}}$
:::more **Three gates one after the other,** and at the last one an entry fee of three times.

**Wrong turns**
- X_n once: 0.17: 82.2 kA.
- 1/0.19: factor 3 forgotten: 24.5 kA.
- √3 forgotten in the base.

**Compare three-phase:** 1/0.1 = 10 pu = 46.6 kA: the earth fault is larger ✓: because X₀ is small: this is why generator neutrals always get an impedance.

**X_n for equality with three-phase:** 0.1 + 0.05 + 0.01 + 3X_n = 0.3: X_n = 0.047 ✓ typical follow-up.

**In practice:** neutral through a transformer with resistor: 10 A only: stator iron survives.

**Why 3?** Through the neutral flow 3I₀; the drop 3I₀X_n is written in a network where only I₀ flows ✓.

**Healthy phases:** voltage may rise with X₀/X₁.

**Fault through Z_f:** also 3Z_f, in all: Z₁ + Z₂ + Z₀ + 3Z_n + 3Z_f.
:::remember **LG: I_f = 3E/(X₁ + X₂ + X₀ + 3X_n).**
```

## Line-to-line (LL) fault between phases b and c

**Conditions:** $I_a = 0$, $I_b = -I_c$, and (bolted) $V_b = V_c$.

**Step 1: currents.** There is no path to earth, so $I_0 = \frac13(0 + I_b - I_b) = 0$. Then $I_1 = \frac13(a - a^2)I_b$ and $I_2 = \frac13(a^2 - a)I_b$, so $I_2 = -I_1$.

**Step 2: voltages.** $V_b = V_c$ means $a^2V_1 + aV_2 = aV_1 + a^2V_2$, which gives $V_1 = V_2$.

**Step 3: read it as a circuit.** Positive and negative networks have the **same voltage** across them and opposite currents: they are in **parallel**, with the current going out of one and into the other. The zero network is not connected. From $E - Z_1I_1 = -Z_2I_2 = Z_2I_1$:

```formula
$$I_1 = -I_2 = \frac{E}{Z_1 + Z_2 + Z_f}, \quad I_0 = 0, \qquad |I_f| = |I_b| = \sqrt3\,|I_1| = \frac{\sqrt3E}{|Z_1 + Z_2 + Z_f|}$$
```

The $\sqrt3$ comes from $I_b = a^2I_1 + aI_2 = (a^2 - a)I_1$, and $a^2 - a = -j\sqrt3$.

## Double line-to-ground (LLG) fault, phases b and c to ground

**Conditions:** $I_a = 0$ and (bolted) $V_b = V_c = 0$.

**Step 1: currents.** $I_a = I_0 + I_1 + I_2 = 0$.

**Step 2: voltages.** With $V_b = V_c = 0$, the sequence formulas give $V_0 = V_1 = V_2 = \frac13V_a$. All three networks have the **same voltage**.

**Step 3: read it as a circuit.** Same voltage and currents adding to zero: all three networks in **parallel**.

```formula
$$I_1 = \frac{E}{Z_1 + \dfrac{Z_2Z_0}{Z_2 + Z_0}}, \quad I_2 = -I_1\frac{Z_0}{Z_2 + Z_0}, \quad I_0 = -I_1\frac{Z_2}{Z_2 + Z_0}$$
$$I_1 + I_2 + I_0 = 0 \quad(\text{since } I_a = 0), \qquad \text{ground current } I_n = 3I_0$$
```

The split of $I_1$ between $I_2$ and $I_0$ is the ordinary current-divider rule: the smaller impedance takes the bigger share.

![How the sequence networks are joined for LL and LLG faults](fig:c-ps14-connect)

```example LLG fault on a generator
A solidly grounded generator has $\given{X_1 = X_2 = 0.2}$ and $\given{X_0 = 0.05}$ pu, with $\given{E = 1}$. Find the sequence currents and the ground current for a bolted LLG fault.
:::given $X_1 = X_2 = 0.2$, $X_0 = 0.05$ pu
:::find $I_1$, $I_2$, $I_0$ and $I_n$
:::idea Here negative and zero network lie side by side behind the positive one.
:::step $X_2 \parallel X_0 = \dfrac{0.2\times0.05}{0.25}$
$0.04$
:::step $I_1 = 1/(0.2 + 0.04)$
$4.17$ pu
:::step $I_2 = -4.17\times\dfrac{0.05}{0.25}$; $I_0 = -4.17\times\dfrac{0.2}{0.25}$
$-0.83$ pu; $-3.33$ pu
:::step Check: $4.17 - 0.83 - 3.33$
$0$ ✓
:::step Ground current $3I_0$
$10$ pu
:::answer $\ans{I_1 = 4.17,\ I_2 = -0.83,\ I_0 = -3.33\ \text{pu};\ I_n = 10\ \text{pu}}$ (each faulted phase carries about 6.6 pu)
:::more **One river, two arms to the sea:** most water takes the wide arm (X₀ small).

**Wrong turns**
- Series: 1/0.45.
- I₀ and I₂ exchanged: current divider: the **other** reactance on top ✓.
- Ground current 3.33.

**Shared voltage:** V₁ = V₂ = V₀ = 0.167 ✓: healthy phase: 0.5 pu.

**Phase b:** I₀ + a²I₁ + aI₂: real part −3.33 − ½(4.17 − 0.83) = −5; imaginary −0.866(4.17 + 0.83) = −4.33: 6.61 ✓.

**Direct formula for the ground current:** 3E X₂/(X₁X₂ + X₁X₀ + X₂X₀) = 0.6/0.06 = 10 ✓ quick.

**If ungrounded:** X₀ = ∞: I₁ = 1/0.4: becomes a pure LL ✓.

**Ground current by fault type here:** LG 6.67, LLG 10: the relay in the neutral sees more.

**Memory picture:** LG series, LL two parallel, LLG three parallel ✓.
:::remember **LLG: I₁ = E/(X₁ + X₂∥X₀), ground 3I₀.**
```

## Recognising the fault from sequence currents

```formula
| Fault | Sequence currents | Networks |
|---|---|---|
| 3-phase (LLL) | only $I_1$; $I_2 = I_0 = 0$ | positive alone |
| LG | $I_1 = I_2 = I_0$ | all three in series |
| LL | $I_1 = -I_2$, $I_0 = 0$ | positive ∥ negative |
| LLG | all three present, $I_1 + I_2 + I_0 = 0$ | all three in parallel |
```

```example Which fault?
A fault gives $\given{I_1 = j1.5}$, $\given{I_2 = -j0.5}$ and $\given{I_0 = -j1}$ pu. Find the type of fault.
:::given $I_1 = j1.5$, $I_2 = -j0.5$, $I_0 = -j1$ pu
:::find the fault type
:::idea Look at I₀ first: none → no earth. Then: all equal, or do they add up to zero?
:::step Sum
$j1.5 - j0.5 - j1 = 0$
:::step All three non-zero
not LG (unequal), not LL ($I_0 \ne 0$)
:::answer $\ans{\text{LLG}}$
:::more **Fingerprints:** each fault leaves its own pattern in three numbers.

**Wrong turns**
- LL because I₂ is negative.
- LG because all are there.
- Signs ignored.

**The complete key**

| pattern | fault |
|---|---|
| only I₁ | three-phase |
| I₁ = I₂ = I₀ | LG |
| I₁ = −I₂, I₀ = 0 | LL |
| I₁ + I₂ + I₀ = 0, all there | LLG |

✓.

**Which phase is healthy?** Sum zero = I_a: phase a.

**X₂ : X₀:** 0.5 X₂ = 1 X₀: X₂ = 2X₀ ✓ hidden information.

**Ground current** 3 pu.

**Open conductor in a:** the same sum zero, but currents small: load size.

**When phase b is the faulted one in LG:** sizes equal, angles by 120° apart: then convert: read the reference.
:::remember **LG: equal. LL: I₁ = −I₂. LLG: sum zero, all there.**
```

## Comparing fault currents at a generator terminal

```example 3-phase vs LG vs LL
A solidly grounded generator has $\given{X_1 = X_2 = 0.2}$ and $\given{X_0 = 0.05}$ pu, with $\given{E = 1}$. Find the 3-phase, LG and LL fault currents at its terminals.
:::given $X_1 = X_2 = 0.2$, $X_0 = 0.05$ pu
:::find the three fault currents
:::idea At the generator itself X₀ is very small, so the earth fault is the worst one.
:::step 3-phase: $1/0.2$
$5$ pu
:::step LG: $3/(0.2 + 0.2 + 0.05)$
$3/0.45 = 6.67$ pu
:::step LL: $\sqrt3/(0.2 + 0.2)$
$1.732/0.4 = 4.33$ pu
:::answer $\ans{\text{LG } 6.67 > \text{3-phase } 5 > \text{LL } 4.33\ \text{pu}}$
:::more **Which storm is worst?** At the generator the one-phase storm, far out on the line the three-phase storm.

**Wrong turns**
- "Three-phase is always the largest": the usual slip ✓.
- LL: 1/0.4 = 2.5: √3 forgotten.

**LG larger if** X₀ < X₁ (with X₂ = X₁) ✓.

**LLG here:** phase 6.61, ground 10.

**Far out:** X₀ = 3X₁: LG = 3/(5X₁) = 0.6 of three-phase ✓.

**So breakers near power stations** are checked with LG as well.

**How often?** LG 70 to 80%, LL 15%, LLG 10%, three-phase 5% ✓: most frequent = LG; most severe for stability = three-phase.

**LL/three-phase = 0.866** independent of X₀ ✓: from this relays on delta sides are set.

**Neutral reactor to make LG = 5:** 3X_n = 0.6 − 0.45 = 0.15: 0.05 pu ✓.
:::remember **LL = 0.866 × 3-phase (X₁ = X₂). LG larger if X₀ < X₁.**
```

**Why the LG fault wins at a generator.** Compare $3/(X_1 + X_2 + X_0)$ with $1/X_1$. With $X_1 = X_2$, the LG fault is bigger whenever $X_0 < X_1$, and a machine's $X_0$ is very small (its zero-sequence fields cancel). That is why generator neutrals are grounded through a reactance or resistance: it adds $3Z_n$ to $X_0$ and brings the LG current down. Out on a line it is the other way round, because a line's $Z_0$ is large.

```remember
LL fault current $= \dfrac{\sqrt3}{2}\times$ 3-phase fault current when $Z_1 = Z_2$ (here $0.866\times5 = 4.33$ ✓), because $\sqrt3/(2Z_1)$ against $1/Z_1$.
```

## How the exam asks it

```remember
- Each network from the fault: $V_1 = E - Z_1I_1$, $V_2 = -Z_2I_2$, $V_0 = -Z_0I_0$.
- LG: networks in series, $I_f = 3E/(Z_1 + Z_2 + Z_0 + 3Z_f)$.
- LL: positive ∥ negative, $I_0 = 0$, $I_f = \sqrt3E/(Z_1 + Z_2)$.
- LLG: all three in parallel, $I_1 + I_2 + I_0 = 0$.
- Generator terminal: LG > 3-phase > LL (solidly grounded), because $X_0$ is small.
```

```watchout
- In the LG formula the factor is 3 in the numerator **and** $3Z_f$ (or $3Z_n$) in the denominator.
- LL fault has no zero sequence.
```

**Typical GATE-style question:** *"For an LG fault at a generator with $Z_1 = Z_2 = Z_0 = j0.1$ pu, solidly grounded, the fault current is…"* $3 \times 1/(j0.3)$, magnitude **10 pu**.
