## The problem with unbalanced systems

In a balanced system we solve one phase and know the other two (same size, 120° apart). An LG, LL or LLG fault makes the three phases **unbalanced**, so the per-phase trick fails. **Fortescue's theorem (1918)** rescues us with an idea you already use in music: a messy sound can be split into a few pure notes. Here a messy (unbalanced) set of three phasors is split into three tidy (balanced) sets.

```definition
**Fortescue's theorem:** any set of three unbalanced phasors can be written as the sum of three **balanced** sets, called **symmetrical components**:
- **Positive sequence** ($_1$): three equal phasors, 120° apart, in the **normal** phase order a-b-c.
- **Negative sequence** ($_2$): three equal phasors, 120° apart, in the **reverse** order a-c-b.
- **Zero sequence** ($_0$): three equal phasors, **all in phase**.
```

Each set is balanced, so each can be solved per phase. Solve the three, then add them back.

![Positive, negative and zero sequence sets](fig:c-ps14-sequences)

**Why exactly three sets?** Three phasors have three sizes and three angles: six numbers. Each sequence set is fixed by one phasor (its phase-a member): a size and an angle, two numbers. Three sets give six numbers. So three sets are always enough, and the split is always unique.

Here is the idea on the simplest unbalanced load there is, 30 A in phase a and nothing in b and c:

![A single-phase load current split into three balanced sets of 10 A each](fig:c-ps14-split)

## The operator $a$

To rotate a phasor by 120° we use the operator

```formula
$$a = 1\angle120^\circ = -0.5 + j0.866, \qquad a^2 = 1\angle240^\circ = -0.5 - j0.866, \qquad a^3 = 1$$
$$1 + a + a^2 = 0$$
```

Multiplying by $a$ turns a phasor 120° anticlockwise without changing its size. $a^3$ is three such turns, a full circle, so $a^3 = 1$.

The last line is the most useful. Place 1, $a$ and $a^2$ head to tail: three equal arrows, each turned 120° from the last, walk round an equilateral triangle and come back to the start. Their sum is zero.

![The operator a, and why 1 + a + a² = 0](fig:c-ps14-aop)

## The transformation

**Building phases from sequences.** Phase a is just the sum of the three phase-a members. Phase b's positive member lags a's by 120°, which is $a^2V_1$ (turning 240° forward is the same as 120° back). Phase b's negative member leads by 120°: $aV_2$. The zero members are all equal: $V_0$.

**Getting sequences back from phases.** Add the three phase voltages. The positive parts give $V_1(1 + a^2 + a) = 0$, the negative parts give $V_2(1 + a + a^2) = 0$, and only $3V_0$ is left. So $V_0$ is the average of the three phasors.

To pick out $V_1$, first turn $V_b$ by $a$ and $V_c$ by $a^2$. This turns the positive members of b and c back into line with a's ($a\cdot a^2 = a^3 = 1$), while the negative and zero members end up 120° apart and cancel. Add, and only $3V_1$ is left. For $V_2$ do the same with $a^2$ and $a$ swapped.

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
- In a **3-wire** system (no neutral, no earth path), $I_a + I_b + I_c = 0$, so $I_0 = 0$. Zero-sequence current needs a **neutral or earth return**; the neutral carries $I_n = I_a + I_b + I_c = 3I_0$.
- Line-to-line voltages never contain a zero-sequence component ($V_{ab} + V_{bc} + V_{ca} = 0$ always).
```

```example Sequence currents of a single-phase load
A 4-wire supply has only phase a loaded: $\given{I_a = 30\angle0^\circ\ \text{A}}$, $\given{I_b = I_c = 0}$. Find the sequence currents and the neutral current.
:::given $I_a = 30\angle0^\circ$ A, $I_b = I_c = 0$
:::find $I_0$, $I_1$, $I_2$ and $I_n$
:::idea A single current is split into three equal parts: forward, backward and all in step.
:::step $I_0 = \frac13(30 + 0 + 0)$
$10$ A
:::step $I_1 = \frac13(30 + a\cdot0 + a^2\cdot0)$
$10$ A
:::step $I_2$ the same way
$10$ A
:::step Neutral $= 3I_0$
$30$ A (all of phase a's current returns by the neutral)
:::answer $\ans{I_0 = I_1 = I_2 = 10\angle0^\circ\ \text{A}}$
:::more **One dancer alone can be imagined as three groups** who cancel on the two empty places.

**Wrong turns**
- 30 for each.
- Neutral 10 A.
- I₂ = 0: "nothing turns backward".

**Check on phase b:** I₀ + a²I₁ + aI₂ = 10(1 + a² + a) = 0 ✓.

**Meaning:** a single lamp loads the generator with a backward field of 10 A: heats the rotor at 100 Hz ✓: limits: I₂ of about 5 to 10% in turbo generators.

**Load on two phases (b, c open) with 30 A in a and −30 in b:** I₀ = 0.

**In a delta winding** I₀ would circulate and not reach the line ✓.

**Earth-fault relay (residual connection):** adds the three CTs: sees 3I₀ = 30 A ✓.

**Same pattern as the LG fault:** a phase to ground is a "load" on one phase: three equal currents → networks in series. This small example is the heart of the whole chapter.
:::remember **One phase only: I₀ = I₁ = I₂ = I/3; neutral 3I₀.**
```

Equal sequence currents is the fingerprint of a **single line-to-ground** fault (topic 3), which is exactly "current in one phase only".

```example One phase lost
A supply loses phase c: $\given{V_a = 1\angle0^\circ}$, $\given{V_b = 1\angle-120^\circ}$, $\given{V_c = 0}$ pu. Find its sequence components.
:::given $V_a = 1$, $V_b = a^2$, $V_c = 0$ pu
:::find $V_0$, $V_1$, $V_2$
:::idea Use 1 + a + a² = 0 and a³ = 1; then the sums fold up.
:::step $V_0 = \frac13(1 + a^2)$; and $1 + a^2 = -a$
$\frac13\angle-60^\circ$ pu
:::step $V_1 = \frac13(1 + a\cdot a^2)$
$\frac13(1 + 1) = 0.667\angle0^\circ$ pu
:::step $V_2 = \frac13(1 + a^2\cdot a^2) = \frac13(1 + a)$; and $1 + a = -a^2$
$\frac13\angle60^\circ$ pu
:::answer $\ans{V_1 = 0.667,\ V_2 = 0.333\angle60^\circ,\ V_0 = 0.333\angle-60^\circ\ \text{pu}}$
:::more **One leg of a stool is missing:** it still stands two thirds, but it wobbles.

**Wrong turns**
- V₁ = 1.
- Angles lost.
- ⅓ each.

**Check a:** 0.667 + 0.333(∠60° + ∠−60°) = 0.667 + 0.333 = 1 ✓.
**Check c:** aV₁ + a²V₂ + V₀ = 0.667∠120° + 0.333∠−60° · 2 = 0 ✓.

**Motor:** backward field ⅓: braking torque and much heat: the slip for it is 2 − s: impedance small: current large ✓: hence single-phasing relays.

**Unbalance factor:** V₂/V₁ = 50%; allowed in a network: 2%.

**Two phases lost:** ⅓ each (like example 1).

**If c is only 10% low:** V₂ = V₀ = 0.033 ✓ proportional: quick estimate: deviation/3.

**Three tools:** a³ = 1; 1 + a + a² = 0; a − a² = j√3 ✓ nothing else is needed.
:::remember **Lost phase: ⅔ forward, ⅓ backward, ⅓ zero.**
```

Check by adding back for phase a: $0.667 + 0.333\angle60^\circ + 0.333\angle-60^\circ = 0.667 + 0.333 = 1$ ✓. A motor fed from such a supply sees a large negative-sequence voltage, which drives a backward-turning field and overheats the rotor. That is why motors have negative-sequence (phase-loss) protection.

<!-- paper: 2026 -->
```example Zero sequence of a rotated balanced set
A balanced set of bus voltages is shifted in phase by a small angle $\Delta\theta$, magnitudes unchanged. Find the zero-sequence component before and after.
:::given a balanced set, all three turned by the same $\Delta\theta$
:::find $V_0$ before and after
:::idea If all three turn alike, the picture stays the same.
:::step Before: balanced, so $V_a + V_b + V_c = 0$
$V_0 = 0$
:::step After: still three equal phasors 120° apart (all turned by the same angle)
$V_0 = 0$
:::answer $\ans{V_0 = 0}$ both times: only unequal sizes or unequal angle gaps create $V_0$ and $V_2$
:::more **Turn the whole picture frame:** the painting stays the same.

**Wrong turns**
- "V₀ = Δθ · V."
- Difference small but not zero.

**Then what changes?** Only V₁ turns by Δθ ✓.

**If only one phase turned by Δθ:** V₀ = V(e^(jΔθ) − 1)/3 ≈ jVΔθ/3 ✓: this is the different question.

**What about third harmonics?** All three in step: pure zero sequence, though each phase alone looks balanced ✓: link to transformers and inverters.

**Quick tests of three phasors:**
- close the triangle? then V₀ = 0
- triangle equilateral? then V₂ = 0 too ✓

**Line voltages** always close: V₀ of line voltages is always zero ✓ one-mark question.

**Statement type:** "zero sequence exists only when there is a path" is for currents: voltages can have it without a path.
:::remember **Balanced → no zero and no negative part.**
```

## Power in terms of sequence components

```formula
$$S = V_aI_a^* + V_bI_b^* + V_cI_c^* = 3\left(V_0I_0^* + V_1I_1^* + V_2I_2^*\right)$$
```

Why the factor 3? Each sequence set is a balanced three-phase set of its own, and the power of a balanced set is 3 times one phase's power. The cross terms (positive voltage with negative current, and so on) cancel because they involve $1 + a + a^2 = 0$.

## How the exam asks it

```remember
- Unbalanced = positive + negative + zero sequence sets; six numbers in, six numbers out, so the split is unique.
- $a = 1\angle120^\circ$, $1 + a + a^2 = 0$.
- $V_0 = \frac13(V_a + V_b + V_c)$; balanced set → only positive sequence.
- Zero-sequence current needs a neutral/earth path; $I_n = 3I_0$.
- $S = 3(V_0I_0^* + V_1I_1^* + V_2I_2^*)$.
```

```watchout
- In $V_b$ the positive-sequence part is $a^2V_1$ (lags 120°), not $aV_1$.
- Don't forget the $\frac13$.
```

**Typical GATE-style question:** *"In a balanced 3-phase system, the zero and negative sequence components are…"* **Both zero.**
