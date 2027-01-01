## Chapter 1 at a glance

Use this page for quick revision. Every line was explained and derived in the sections before; if a line does not make sense, go back to its lesson rather than learning it by heart.

![How the chapter fits together: charge, current and voltage lead to power and energy, then to the kinds of elements; the element rules, the source rules and Kirchhoff's two laws together give enough equations to solve any circuit.](fig:c1-chapter-map)

### The basic quantities

- $i = dq/dt$, $q = \int i\,dt$ (area under the current graph).
- Voltage is **across**, current is **through**. $v_{ab} = v_a - v_b$.
- $p = vi$. Current enters + ⇒ $vi$ is **absorbed**. Sum of absorbed powers in a complete circuit $= 0$.
- $w = \int p\,dt$ (area under the power graph); $1$ kWh $= 3.6$ MJ.
- Lumped model: valid when the circuit is much smaller than a wavelength ($\lambda = c/f$, 6000 km at 50 Hz).

### Elements

![Resistor, capacitor and inductor on one page: their rules, energy, behaviour in DC steady state, and what cannot jump.](fig:c1-summary-elements)

| | Resistor | Capacitor | Inductor |
|---|---|---|---|
| Rule | $v = Ri$ | $i = C\,dv/dt$ | $v = L\,di/dt$ |
| Integral form | – | $v = v(0) + \frac1C\int i\,dt$ | $i = i(0) + \frac1L\int v\,dt$ |
| Energy | dissipates $i^2R$ | stores $\tfrac12Cv^2$ | stores $\tfrac12Li^2 = \lambda^2/2L$ |
| DC steady state | $R$ | open | short |
| Cannot jump | – | voltage | current |
| Series | add | like R in parallel | add (no coupling) |
| Parallel | reciprocal | add | reciprocal |

- Linear ⇔ superposition (additivity + homogeneity) ⇔ straight line **through the origin**. $v = ai + b$ with $b \ne 0$ is **not** linear.
- Non-linear can still be bilateral. R, L, C: linear, bilateral, passive, lumped. Diode: non-linear, unilateral.
- Pure L and C never dissipate; net energy over one AC cycle is zero.
- $R = \rho l/A$. $R_T = R_0[1 + \alpha_0(T - T_0)]$; $\alpha$ depends on the reference temperature. Rated device: $R = V^2/P$. Series lamps: the lower-watt lamp is brighter.
- Cable: conductor resistances add in series; insulation resistances combine in parallel.
- Charging C from DC: the source gives $CV^2$, C stores $\tfrac12CV^2$, half is lost. Charge sharing: $V = \dfrac{C_1V_1 + C_2V_2}{C_1 + C_2}$, and energy is always lost.
- Series capacitors: same charge; safe voltage is set by the smallest $Q_{max} = CV_{rated}$.
- Mutual: $M = k\sqrt{L_1L_2}$ with $k \le 1$; series $L_1 + L_2 \pm 2M$; $M = (L_{aid} - L_{opp})/4$.

### Sources

![The v–i graphs of the sources: a horizontal line for an ideal voltage source, a vertical line for an ideal current source, and a falling line V = E − Ir for a practical source.](fig:c1-summary-sources)

| | Ideal voltage source | Ideal current source |
|---|---|---|
| Fixes | voltage | current |
| Set by the circuit | its current | its voltage |
| Internal r | 0 | ∞ |
| Value zero | short | open |
| Forbidden | unequal ones in parallel | unequal ones in series |

- Practical: $V = E - Ir$; $E = I_s r$; equivalent ⇔ same $V_{oc}$ and $I_{sc}$. Ideal sources cannot be converted.
- $r \ll R_L$ ⇒ constant voltage; $r \gg R_L$ ⇒ constant current.
- Maximum power from $E$ and $r$: $R_L = r$, $P_{max} = E^2/4r$. For other supplies, find the largest $V\times I$ on the real graph.
- Dependent sources: VCVS ($\mu$), CCVS ($r$, Ω), VCCS ($g$, S), CCCS ($\beta$); active; same connection rules as ideal sources; never switched off.

### Kirchhoff

- KCL: $\sum i = 0$ at a node or a closed surface (conservation of charge). KVL: $\sum v = 0$ round a loop (conservation of energy).
- Series ⇒ same current. Parallel ⇒ same voltage.
- Voltage across a current source ⇒ KVL. Current through a voltage source ⇒ KCL.

```remember
The four ideas that most questions in this chapter test:
1. **Sign:** current into + means absorbed power $vi$.
2. **Memory:** $v_C$ and $i_L$ cannot jump; the integral forms need $v(0)$ and $i(0)$.
3. **Energy:** stored $\tfrac12Cv^2$ and $\tfrac12Li^2$; supplied while charging $CV^2$.
4. **Sources:** each ideal source fixes one quantity; the circuit (KCL/KVL) fixes the other.
```

### Common traps

1. Mixing up "supplied" and "absorbed" power. Work out both sets (they differ only in sign) and match the options and the exact wording.
2. Calling $v = 5i + 2$ linear.
3. Thinking a lossless inductor's current falls back to zero after a voltage pulse. It stays.
4. Using $\tfrac12CV^2$ for the energy **given by the source** while charging. It is $CV^2$.
5. Adding voltage ratings of series capacitors. Use the common charge.
6. In a two-element loop, two arrows that both point "up" are **opposite** currents around the loop.
7. Forgetting the starting value $v(0)$ or $i(0)$ in the integral forms.
8. Using $M$ instead of $2M$ for coupled coils in series, or the sum $L_1 + L_2$ instead of $\sqrt{L_1L_2}$ for the largest $M$.
9. Using a dependent source's **control** quantity instead of its own voltage and current when finding its power.

### Three quick mixed checks

```example Energy and power together
:::given
A $\given{4\ \text{H}}$ inductor's current rises steadily from 0 to $\given{3\ \text{A}}$ in $\given{2\ \text{s}}$.
:::find
The voltage, the power at the end, and the energy stored.
:::idea The current climbs evenly, so the voltage is steady; the power grows with the current. The stored energy depends only on the last current.
:::step $v = L\,di/dt$
$v = 4\times\dfrac{3}{2} = 6$ V
:::step Power at the end, $p = vi$
$p = 6\times3 = 18$ W
:::step Energy, $\tfrac12Li^2$
$w = \tfrac12\times4\times9 = 18$ J
:::answer
$\ans{6\ \text{V},\ 18\ \text{W},\ 18\ \text{J}}$. Check by area: power rises in a straight line from 0 to 18 W over 2 s, so the area is $\tfrac12\times2\times18 = 18$ J ✓.
:::more **Everything from one line:** slope $\frac32 = 1.5$ A/s.

**Wrong turns**
- $18\times2 = 36$ J: power taken as constant.
- Power at the end with the average current.

**See the pattern:** energy = ½ × final power × time, for every straight rise from zero.

**Change one thing:** the same 3 A reached in 1 s: 12 V, 36 W at the end, but still **18 J**. The stored energy does not remember how fast it was filled: it depends only on L and i. The voltage and the power do.

**And if it were a capacitor?** Say 4 F, voltage from 0 to 3 V in 2 s: current 6 A, power 18 W, energy 18 J: the same numbers with v and i exchanged. Learn one of the two and you have both.
:::remember **v = L · slope, w = ½Li².**
```

```example Source with a load line
:::given
A source has $\given{V_{oc} = 24\ \text{V}}$ and $\given{I_{sc} = 8\ \text{A}}$. It feeds $\given{R_L = 3\ \Omega}$.
:::find
The load current and the load power.
:::idea Open voltage and short current give the inner resistance. Then it is one simple loop.
:::step Internal resistance
$r = 24/8 = 3$ Ω
:::step Operating point
$I = 24/(3 + 3) = 4$ A
:::step Load power
$P = 4^2\times3 = 48$ W
:::answer
$\ans{4\ \text{A},\ 48\ \text{W}}$. Here $R_L = r$, so this is the maximum: $E^2/4r = 576/12 = 48$ W ✓.
:::more **The middle of the line:** at $R_L = r$ the current is half of the short current (4 of 8) and the voltage half of the open one (12 of 24): $12\times4 = 48$ ✓: no formula needed.

**Wrong turns**
- $24\times8 = 192$ W: open voltage and short current never appear together. The true maximum is a **quarter** of it: 48.
- $I = 24/3 = 8$: inner resistance forgotten.

**Efficiency:** 50%: half of the energy stays inside. In communication one accepts this to get the most signal; in power supply never: there $R_L \gg r$.

**Change one thing:** $R_L = 9\ \Omega$: 2 A, 36 W, efficiency 75%. Less power, but better used.
:::remember **r = V_oc/I_sc. Load equal to r: most power.**
```

```example A capacitor at DC
:::given
A $\given{10\ \mu\text{F}}$ capacitor in parallel with $\given{2\ \text{k}\Omega}$ is fed by a $\given{5\ \text{mA}}$ current source, long after switch-on.
:::find
The capacitor voltage and its stored energy.
:::idea After a long time at DC the capacitor is full and takes nothing. All current goes through the resistor.
:::step DC steady state: the capacitor is open, all current goes through R
$v = 5\ \text{mA}\times2\ \text{k}\Omega = 10$ V
:::step Energy
$w = \tfrac12\times10\times10^{-6}\times100$
:::answer
$\ans{10\ \text{V},\ 0.5\ \text{mJ}}$. Units trick: mA × kΩ = V.
:::more **Why does the capacitor take nothing?** Its voltage no longer changes. A flat voltage means no current: $i = C\,dv/dt = 0$.

**Wrong turns**
- Dividing the 5 mA between both.
- Energy: $\frac12\times10\times10 = 50$: square forgotten; or µ forgotten: 500 J.

**Unit trick:** µF × V² = µJ: $\frac12\times10\times100 = 500\ \mu$J = 0.5 mJ ✓.

**How long is "long"?** $\tau = RC = 2000\times10^{-5} = 20$ ms: after five of them (0.1 s) it is over.

**At the very first moment** it is the other way round: the empty capacitor takes all 5 mA, the resistor none. In between the current moves over from one to the other.
:::remember **mA · kΩ = V.**
```

## Working without a calculator
<!-- gate: skip -->

APSC does not allow a calculator, and it asks only MCQs. These habits save time in every chapter.

### 1. Read the options before you calculate

Often one rough estimate is enough. If the options are 4.05, 6.02, 7.67 and 8.35, and your first step gives "about 4", stop: the answer is the first one. Options also tell you the form of the answer (a number, a $\sin$ or $\cos$, a ratio), so you know which steps you can skip.

### 2. Test the options instead of solving

For a quadratic or a non-linear element, put each option back into the equation. One option usually fits in a few seconds.

```example Testing options on a non-linear element
:::given
A source $\given{V = 3 - 2I}$ feeds an element with $\given{V = I^2}$. Options for $I$: 0.5 A, 1 A, 1.5 A, 3 A.
:::find
The current.
:::idea Both rules must give the same V. With options given, trying them is faster than solving.
:::step Try $I = 1$ in the source
$V = 3 - 2 = 1$
:::step Same $I$ in the element
$V = 1^2 = 1$ ✓
:::answer
$\ans{I = 1\ \text{A}}$, found without solving the quadratic.
:::more **When may one test options?** Always when the options are numbers and the test is short. Start with the easy ones (1, then 2).

**What do the others give?** 0.5: source 2, element 0.25 ✗. 1.5: source 0, element 2.25 ✗. 3: source −3 ✗.

**The full way:** $I^2 + 2I - 3 = 0$: $(I + 3)(I - 1) = 0$: 1 or −3. The −3 A solves the equation too: $V = 9$ both times! But the element with $V = I^2$ would then have V plus and I minus: it would give power. So a passive one: only 1 A.

**Good to know:** the option 3 A is there for those who lose the sign. Options are often made from typical slips: knowing them helps you to find your own.
:::remember **Two curves, one common point: test the options.**
```

### 3. Use ratios, not full values

- Same voltage (parallel, or same rated voltage): $P \propto \dfrac1R$, so a 200 W lamp has half the resistance of a 100 W lamp.
- Same current (series): $P \propto R$, so powers split in the same ratio as resistances.
- Series capacitors: voltage $\propto \dfrac1C$.

### 4. Pick units that cancel

| Multiply / divide | Gives |
|---|---|
| mA × kΩ | V |
| mA × ms | µC |
| µC ÷ µF | V |
| µC ÷ mF | mV |
| mH × (A/ms) | V |
| µF × (V/ms) | mA |

Write the numbers in these units and the powers of ten disappear.

### 5. Parallel resistors (and series capacitors) quickly

- $n$ equal ones: $R/n$.
- $R$ and $2R$: $\tfrac23R$. $R$ and $3R$: $\tfrac34R$. $R$ and $R$: $\tfrac12R$.
- Take out a common factor: $600 \parallel 900 = 300\times(2\parallel3) = 300\times\tfrac65 = 360$.

### 6. Numbers worth remembering

- Squares: $11^2 = 121$ … $25^2 = 625$; $110^2 = 12100$, $220^2 = 48400$, $230^2 = 52900$, $240^2 = 57600$.
- $\sqrt2 \approx 1.414$, $\sqrt3 \approx 1.732$, $\tfrac1{\sqrt2} \approx 0.707$, $\pi \approx 3.14$, $\tfrac1\pi \approx 0.318$.
- $\tfrac13 \approx 0.333$, $\tfrac16 \approx 0.167$, $\tfrac17 \approx 0.143$, $\tfrac19 \approx 0.111$, $\tfrac1{4.5} \approx 0.222$.

### 7. Areas instead of integrals

- Charge, flux change, current change: areas of rectangles, triangles and trapeziums.
- Heat in $R$ from a linear ramp of current $0 \to I$ in time $T$: $\dfrac{I^2RT}{3}$.

### 8. Check before you mark

- **Units:** energy must come out in joules, power in watts. An option with the wrong units is wrong.
- **Limits:** if $R \to 0$ or $R \to \infty$, does your answer behave sensibly?
- **Sign:** decide the sign from the physics (absorbing or delivering, rising or falling) before doing any arithmetic.

## How the exam asks it

Questions from this chapter are short and usually test one idea each: a sign, a definition, a stored or lost energy, a connection rule, or one KCL/KVL equation. Read every option before you calculate.

**Typical GATE-style question:** A 2 µF capacitor is charged to 100 V. The energy stored is (A) 0.01 J (B) 0.02 J (C) 0.1 J (D) 0.2 J. Answer: (A), $\tfrac12\times2\times10^{-6}\times100^2 = 0.01$ J.
