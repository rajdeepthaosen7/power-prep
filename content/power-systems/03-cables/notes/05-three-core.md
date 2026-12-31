## Capacitances in a three-core cable

In a three-core cable there are two kinds of capacitance:
- $C_s$: between **each core and the earthed sheath** (three of them);
- $C_c$: between **each pair of cores** (three of them, in delta).

![Three-core cable: core-to-core capacitance Cc between each pair of cores and core-to-sheath capacitance Cs from each core to the sheath](fig:c-ps3-three-core)

The charging current of a phase is what we need, and it flows into both kinds of capacitance. The trick is to turn everything into "capacitance from one core to neutral", the way a per-phase calculation wants it.

![The delta of Cc between the cores behaves like a star of 3Cc to a neutral point; that star sits in parallel with Cs to the sheath](fig:c-ps3-delta-star)

**Why the delta of $C_c$ acts like $3C_c$ to neutral.** Follow the current out of core R into its two $C_c$'s. Each one has the **line** voltage, $\sqrt3\,V_\text{ph}$, across it, so each carries $\omega C_c\sqrt3\,V_\text{ph}$. The two line voltages R–Y and R–B are 60° apart, and two equal phasors 60° apart add to $\sqrt3$ times one of them:

$$I = \sqrt3 \times \omega C_c\sqrt3\,V_\text{ph} = \omega(3C_c)V_\text{ph}$$

So, as far as core R's current goes, the two $C_c$'s look like one capacitor of $3C_c$ connected to neutral. (The general rule is the same: for capacitors, star value = 3 × delta value, because capacitive impedance is $1/\omega C$ and the star impedance is one third of the delta impedance.)

**Why it adds to $C_s$.** In a balanced system the star point of this equivalent sits at neutral potential, and the sheath is earthed, which is also at neutral potential. So $3C_c$ and $C_s$ both connect core R to the same potential: they are in parallel and simply add.

```formula
- The delta of $C_c$ changes to an equivalent star of $3C_c$ (for capacitors, star value = 3 × delta value).
- So each core sees, to the neutral: $C_N = C_s + 3C_c$
- Charging current per phase: $I_c = \omega C_N V_{\text{ph}}$, with $V_{\text{ph}} = V_L/\sqrt3$.
```

```example Worked example 1: charging current of a three-core cable
An 11 kV, 50 Hz three-core cable has $C_c = 0.25\ \mu$F between cores and $C_s = 0.5\ \mu$F from each core to the sheath. Find the charging current per phase.
:::given $\given{V_L = 11\ \text{kV}},\ \given{C_c = 0.25\ \mu\text{F}},\ \given{C_s = 0.5\ \mu\text{F}}$
:::find $I_c$
:::idea The capacitors between the cores form a delta. Turned into a star each counts three times.
:::step Capacitance to neutral.
$C_N = 0.5 + 3 \times 0.25 = 1.25\ \mu\text{F}$
:::step Phase voltage.
$V_{\text{ph}} = 11\,000/\sqrt3 = 6351\ \text{V}$
:::step $I_c = \omega C_N V_{\text{ph}}$.
$314.16 \times 1.25 \times 10^{-6} \times 6351 = 2.49\ \text{A}$
:::answer $\ans{I_c \approx 2.5\ \text{A per phase}}$
:::more **A star and a triangle of springs:** change the triangle into a star and simply add.

**Wrong turns**
- $C_s + C_c = 0.75$ or $C_s + C_c/3$: for **capacitors** delta to star is × 3 (their impedance ÷ 3).
- 11 kV instead of 6.35: 4.3 A.
- Total of the three phases: "per phase" is asked.

**MVAr:** $3\times6.351\times2.49 = 47.5$ kVAr = $\omega C_NV_L^2$ ✓ (314 × 1.25 µ × 121 × 10⁶).

**Where does the 3 come from?** The current of core 1 through $C_c$ to core 2 and core 3: $\omega C_c(V_{12} + V_{13}) = 3\omega C_cV_1$, since $V_2 + V_3 = -V_1$: $2V_1 - (V_2 + V_3) = 3V_1$ ✓.

**With three separate screened cores (H-type, SL-type)** $C_c = 0$: each core has its own earth: the field is purely radial: better for high voltages: above 33 kV always.

**In a ring main** the no-load cable current is a common reason for a leading power factor at night.
:::remember **C_N = C_s + 3C_c. Phase voltage.**
```

## Measuring Cc and Cs

$C_c$ and $C_s$ cannot be measured one at a time, because every core is linked to every other and to the sheath. So we make two connections that short some capacitors out and leave a simple combination.

![Test 1: all three cores joined and measured against the sheath. Test 2: cores 2 and 3 joined to the sheath, core 1 measured against the sheath](fig:c-ps3-tests)

- **Test 1:** join all three cores. Now there is no voltage between any two cores, so the $C_c$'s carry nothing and drop out. What is left is the three $C_s$'s in parallel: $C_1 = 3C_s$.
- **Test 2:** join cores 2 and 3 to the sheath. Core 1 now sees the sheath through its own $C_s$, and also through its two $C_c$'s (because cores 2 and 3 are now tied to the sheath). The other $C_s$'s are shorted. So $C_2 = C_s + 2C_c$.

```formula
Two tests with a capacitance bridge:
1. All three cores bunched together, measured against the sheath: the $C_c$ are shorted out, so $C_1 = 3C_s$.
2. Two cores joined to the sheath, measured between the third core and the sheath: $C_2 = C_s + 2C_c$.

From these: $C_s = \dfrac{C_1}{3}$, $C_c = \dfrac{C_2 - C_s}{2}$, and $C_N = C_s + 3C_c = \dfrac{3}{2}C_2 - \dfrac{C_1}{6}$.
```

```example Worked example 2: from test readings to C_N
Test 1 (three cores bunched to sheath) gives 1.8 μF; test 2 (two cores joined to the sheath, third core to sheath) gives 1.0 μF. Find $C_s$, $C_c$ and $C_N$.
:::given $\given{C_1 = 1.8\ \mu\text{F}},\ \given{C_2 = 1.0\ \mu\text{F}}$
:::find $C_s$, $C_c$, $C_N$
:::idea Bunch the cores and only the three sheath capacitors are left. The second test brings in two core capacitors.
:::step First test.
$C_s = 1.8/3 = 0.6\ \mu\text{F}$
:::step Second test: $C_2 = C_s + 2C_c$.
$C_c = (1.0 - 0.6)/2 = 0.2\ \mu\text{F}$
:::step Capacitance to neutral.
$C_N = 0.6 + 3 \times 0.2 = 1.2\ \mu\text{F}$ (check: $1.5 \times 1.0 - 1.8/6 = 1.2$ ✓)
:::answer $\ans{C_s = 0.6,\ C_c = 0.2,\ C_N = 1.2\ \mu\text{F}}$
:::more **Two weighings to find two unknown weights.**

**Wrong turns**
- $C_s = 1.8$: three in parallel.
- Second test: $C_s + C_c$: the core sees **both** neighbours: 2.
- $C_N = C_s + C_c$.

**Draw it:** test 2: core 3 against (1, 2, sheath) joined: from 3 go $C_s$, $C_c$, $C_c$: all to the same point ✓. Between 1, 2 and the sheath nothing has voltage.

**The third possible test:** between two cores, third left free: $C_{12} = \dfrac{C_s + 3C_c}{2} = \dfrac{C_N}{2}$: 0.6 µF: so $C_N$ = twice this reading: only **one** measurement needed: the favourite of GATE: "capacitance between any two cores is 0.6: find the capacitance to neutral": 1.2.

**The formula of the check:** $C_N = \frac32C_2 - \frac16C_1$ ✓: no need to learn it if you can draw.

**Another case** (say the third core joined to the sheath): do not search for a formula: draw the six capacitors and see which ones share both ends.
:::remember **C₁ = 3C_s, C₂ = C_s + 2C_c.**
```

```watchout
- Use $C_s + 3C_c$, not $C_s + C_c$ or $C_s + 2C_c$, for the capacitance to neutral.
- Use the **phase** voltage for the per-phase charging current.
```

## Summary of this topic

- Each $C_c$ has the line voltage on it; two such currents 60° apart give $\omega(3C_c)V_\text{ph}$.
- $C_N = C_s + 3C_c$; $I_c = \omega C_N V_L/\sqrt3$.
- Tests: bunched cores give $3C_s$; two cores to sheath give $C_s + 2C_c$.

## How the exam asks it

```remember
- Per-phase capacitance to neutral $C_N = C_s + 3C_c$.
- Charging current $I_c = V_{ph}\,\omega C_N$.
- Two tests (all cores bunched; two cores bunched with the sheath) give $C_s$ and $C_c$.
```

**Typical GATE-style question:** *"In a 3-core cable, the effective capacitance per phase is…"* $C_s + 3C_c$.
