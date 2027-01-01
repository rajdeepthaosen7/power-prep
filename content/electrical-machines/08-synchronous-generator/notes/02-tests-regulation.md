## Voltage regulation: how much the voltage sags under load

Think of a water tank feeding a town through a pipe. At night, with every tap shut, the pressure at the taps is full. In the morning everyone opens their taps, and the pressure falls. An alternator behaves the same way. On no load its terminal voltage is the full emf $E$. As load current flows, part of the emf is used up inside the machine (the drop across $X_s$, which, as we saw, is mostly armature reaction), and the terminal voltage changes.

To measure this fairly, we must keep the "tank" the same: hold the **speed** (so $f$ stays fixed) and the **field current** (so $E$ stays fixed), and only change the load.

![Terminal voltage against load current with field current and speed held fixed. All three curves start at E at no load. At lagging pf the voltage falls a lot, at unity pf it falls less, at leading pf it rises.](fig:em8-load-char)

```definition
$$\fx{\text{Regulation} = \frac{E - V}{V}\times100\ \%}$$
$E$ = no-load voltage (same field current and speed), $V$ = rated full-load terminal voltage. Both per phase.
A **small** regulation is good: the voltage hardly moves as the load changes.
```

In words: switch off the full load, keep everything else the same, and see how much the voltage **rises**, as a fraction of the full-load voltage. Since $E$ is exactly the emf from the phasor diagram of the last topic, **finding the regulation means finding $E$**. Look back at the three phasor diagrams: the same machine at the same current gives very different regulation depending on the power factor.

```example Worked example 1: regulation at three power factors
A generator has $\given{X_s = 1.0\ \text{pu}}$, $R_a = 0$. It delivers $\given{1.0\ \text{pu}}$ current at $\given{1.0\ \text{pu}}$ voltage. Find the regulation at 0.8 lagging, unity and 0.8 leading.
:::given $V = 1$, $I = 1$, $X_s = 1$
:::find regulation at three pfs
:::idea Take the load away and the voltage jumps from V to E. How far, depends mostly on the power factor.
:::step 0.8 lagging: from the last topic, $E = |1.6 + j0.8|$
$1.79$ pu
:::step Regulation $= (1.79 - 1)/1$
$+79\ \%$
:::step Unity: $\mathbf E = 1 + j1.0 \times 1.0$
$|E| = \sqrt{1 + 1} = 1.414$ pu → $+41.4\ \%$
:::step 0.8 leading: $\mathbf E = 0.4 + j0.8$
$|E| = 0.89$ pu → $(0.89 - 1)/1 = -11\ \%$
:::answer $\ans{+79\ \%,\ +41\ \%,\ -11\ \%}$. Lagging loads are the worst; a strongly leading load gives **negative** regulation.
:::more **Take the rucksack off, and see how high the hiker jumps.**

**Wrong turns**
- Divided by E: 44%.
- Unity pf thought to be 0%.
- −11% given as 11%.

**Why is unity not zero?** The drop IX stands at right angles, but it still lengthens the hypotenuse ✓.

**Zero at which pf?** sin θ = IX/2V = 0.5: 30° leading: 0.866 ✓ (example 3's formula).

**Compare a transformer:** X about 0.05 to 0.1 pu: regulation 3 to 6%. A generator has ten times more X: so it cannot live without a voltage regulator ✓.

**Why build with so large X?** Small X means a large air gap, more field copper, more cost; and larger short-circuit currents.

**Terminal voltage when the field is held fixed** at the no-load value: it falls strongly with lagging load: external characteristic: three curves ✓ picture question.

**Speed regulation** is another word: watch the wording.
:::remember **Lag: much +. Unity: +. Lead: small or −.**
```

```example Worked example 2: regulation of a real machine
The 11 kV machine of the last topic ($R_a = 0.4\ \Omega$, $X_s = 6\ \Omega$, $I = 300$ A) had $\given{E = 7650\ \text{V}}$ per phase at 0.8 lagging, with $\given{V = 6351\ \text{V}}$. Find the regulation at 0.8 lagging and at $\given{0.8\ \text{leading}}$.
:::given $V = 6351$ V; along $I$: $V\cos\phi + IR_a = 5201$ V; $V\sin\phi = 3811$ V; $IX_s = 1800$ V
:::find regulation at both pfs
:::idea The same current, once dragging, once helping. Only the sign of IX changes.
:::step Lagging: $E - V = 7650 - 6351$
$1299$ V
:::step Divide by $V$
$1299 \div 6351 = 0.2045$ → $+20.5\ \%$
:::step Leading: across $I$ $= V\sin\phi - IX_s = 3811 - 1800$
$2011$ V
:::step $E = \sqrt{5201^2 + 2011^2} = \sqrt{27.05 \times 10^6 + 4.04 \times 10^6}$
$\sqrt{31.09 \times 10^6} = 5576$ V
:::step $E - V = 5576 - 6351$
$-775$ V
:::step Divide by $V$
$-775 \div 6351 = -0.122$ → $-12.2\ \%$
:::answer $\ans{+20.5\ \%\ \text{(lagging)},\ -12.2\ \%\ \text{(leading)}}$. Same current, same machine; only the power factor changed.
:::more **Two walks with the same steps, one uphill, one downhill.**

**Wrong turns**
- Line and phase mixed: (7650 − 11000).
- Leading: 3811 + 1800.
- IR also with minus: R always loads, whatever the pf.

**Unity:** √(6471² + 1800²) = 6717: +5.8% ✓ between the two.

**Zero regulation:** near sin θ = (1800/2)/6351 = 0.142, slightly more because of R: about 0.98 leading.

**X_s in pu:** base Z = 6351/300 = 21.2: 0.28 pu: small machine with a stiff voltage: therefore only 20%, not 79% ✓ compare example 1.

**Per unit way:** 0.8 + 0.019; 0.6 ± 0.283: E = 1.2045 and 0.878 ✓: shorter numbers, fewer slips.

**Meaning for the operator:** after a trip at 0.8 lagging 11 kV becomes 13.25 kV at the same field: overvoltage relay and quick field reduction.
:::remember **Reg = (E − V)/V.**
```

### Why regulation can be negative

Regulation is negative when $E < V$: the terminal voltage at full load is **higher** than at no load. Throw off the load and the voltage **falls**. This happens only with a **leading** load, for two ways of seeing the same thing:
- **Phasors:** with a leading current, $jIX_s$ leans backwards and shortens $E$ (the across part is $V\sin\phi - IX_s$).
- **Armature reaction:** a leading current **magnetises**. The load itself helps the field, so the terminal voltage climbs above what the field alone makes.

But a leading load does **not always** give negative regulation. Near unity pf, $jIX_s$ still points mostly sideways and lengthens $E$. There is a particular leading pf at which $E = V$ exactly: **zero regulation**. Let us find it (with $R_a = 0$).

1. Let the current lead $V$ by angle $\theta$: $\mathbf I = I(\cos\theta + j\sin\theta)$.
2. $jX_s\mathbf I = -IX_s\sin\theta + jIX_s\cos\theta$ (since $j \times j = -1$).
3. $\mathbf E = \mathbf V + jX_s\mathbf I = (V - IX_s\sin\theta) + jIX_s\cos\theta$.
4. $|E|^2 = V^2 - 2V\,IX_s\sin\theta + (IX_s)^2(\sin^2\theta + \cos^2\theta) = V^2 - 2V\,IX_s\sin\theta + (IX_s)^2$.
5. Zero regulation means $|E|^2 = V^2$. The $V^2$ cancels: $2V\,IX_s\sin\theta = (IX_s)^2$.

```formula
$$\text{Zero regulation } (R_a = 0):\quad \fx{\sin\theta = \frac{IX_s}{2V}}\quad(\text{leading})$$
Leading pf **beyond** this angle → negative regulation. Less leading than this → still positive.
```

```example Worked example 3: power factor for zero regulation
A $\given{3.3\ \text{kV}}$, star-connected alternator has $\given{X_s = 5\ \Omega}$ per phase, $R_a$ negligible. It supplies $\given{100\ \text{A}}$ to a leading load. At what power factor is the regulation zero?
:::given $V_L = 3.3$ kV, $X_s = 5\ \Omega$, $I = 100$ A
:::find $\cos\theta$ for $E = V$
:::idea E and V are equally long, so the drop IX is the short side of an isosceles triangle. Half of it gives the angle.
:::step Phase voltage: $3300 \div 1.732$
$1905$ V
:::step $IX_s = 100 \times 5$
$500$ V
:::step $\fx{\sin\theta = IX_s/(2V)}$: $2V = 2 \times 1905$
$3810$
:::step $500 \div 3810$
$\sin\theta = 0.1312$
:::step $\cos\theta = \sqrt{1 - 0.1312^2} = \sqrt{1 - 0.0172}$
$\sqrt{0.9828} = 0.991$
:::answer $\ans{\text{pf} \approx 0.991\ \text{leading}}$. Only a slight lead is needed, because $IX_s$ (500 V) is small next to $V$ (1905 V). Any load leading more than this gives negative regulation.
:::more **An isosceles triangle:** two long legs, one short base.

**Wrong turns**
- sin θ = IX/V = 0.262: pf 0.965: the factor 2 forgotten.
- Lagging: never possible.
- Line voltage 3300 with 2: 0.0758.

**Second way, by squares:** E² = V² + I²X² − 2V·IX sin θ = V²: IX = 2V sin θ ✓.

**Load angle:** the full angle at the top: 2 · 7.54° = 15.1° ✓.

**Check of power:** V²sin δ/X = 1905² · 0.260/5 = 189 kW per phase; VI cos θ = 1905 · 100 · 0.991 = 188.8 ✓.

**With X_s = 1 pu, rated current:** 0.866; with 0.5 pu: 0.968.

**With R_a:** tan θ = R/X shifts a bit: not needed for GATE: R is given as negligible.

**Same formula for transformers:** zero regulation at tan φ = R/X (leading), the approximate one.
:::remember **sin θ = IX/2V, leading.**
```

```remember
- Lagging pf: $E > V$ always → **positive** regulation, and large.
- Unity pf: small positive.
- Leading pf: **negative** regulation ($V > E$) once the current leads enough ($\sin\theta > IX_s/2V$). For a slightly leading load, $E$ can still be above $V$.
```

This is why an alternator needs an **automatic voltage regulator (AVR)**: as the load and its power factor change, the AVR adjusts the field current to hold the terminal voltage steady.

## Finding $X_s$: the open-circuit and short-circuit tests

To find regulation we need $X_s$. But you cannot load a 200 MW machine in a test bay. So, like the transformer, we find its constants from two easy tests at **rated speed**, where the machine supplies almost no power.

### The open-circuit (OC) test

Run the machine at rated speed with the terminals **open**. Raise the field current $I_f$ step by step and read the terminal voltage. With no current, there is no drop and no armature reaction, so the voltmeter reads the emf $E$ directly.

The curve of $E$ against $I_f$ is the **open-circuit characteristic (OCC)**. It is just the **magnetisation curve** of the machine, because $E \propto \phi$. At first it is straight: the iron needs almost no mmf, and the air gap takes it all. Then it **bends**, as the iron **saturates** and each extra ampere of field gives less extra flux. The straight line that continues the first part is the **air-gap line**: what the OCC would be if the iron never saturated.

### The short-circuit (SC) test

Now short the three terminals through ammeters, run at rated speed, and raise $I_f$ from zero until about rated current flows. The curve of $I_{sc}$ against $I_f$ is the **short-circuit characteristic (SCC)**. It is a **straight line**. Here is why, step by step.

![On short circuit: (a) V = 0, so the whole field emf Ef = Isc·Xs is used inside the machine; the air-gap emf Er = Isc·Xl is small. (b) The armature mmf is almost equal and opposite to the field mmf, so the resultant mmf, and the air-gap flux, is small.](fig:em8-sc-phasor)

1. The terminals are shorted, so $V = 0$. The whole emf drives current through $Z_s$: $\mathbf E_f = \mathbf I_{sc}(R_a + jX_s)$.
2. $X_s$ is far bigger than $R_a$, so the current **lags $E_f$ by almost 90°**: a zero-pf lagging current.
3. Zero-pf lagging means strongly **demagnetising** armature reaction. The armature mmf almost cancels the field mmf.
4. What is left to make air-gap flux is tiny: the air-gap emf only has to cover the leakage drop, $E_r = I_{sc}X_l \approx 0.1$ to $0.2$ pu at rated current.
5. With so little flux, the iron is **far from saturation**. The machine behaves as a linear circuit, so the current grows in proportion to the field current.

```definition
- **Open-circuit (OC) test:** rated speed, terminals open. Record the emf $E$ against field current $I_f$. The curve (the **OCC**) is straight at first, then **bends** as the iron **saturates**. It is the magnetisation curve of the machine.
- **Short-circuit (SC) test:** rated speed, terminals shorted through ammeters. Record $I_{sc}$ against $I_f$. The curve (the **SCC**) is a **straight line**, because on short circuit the armature reaction is strongly demagnetising and the iron is far from saturation.
```

**Does the speed matter in the SC test?** Hardly. $I_{sc} = E/X_s$. At half speed and the same field current, $E$ halves (it goes with $N$) and $X_s$ halves too (it goes with $f$). The ratio stays the same, as long as $R_a$ is small. So the SCC is almost independent of speed.

![The OCC rises and bends over because of saturation, with the straight air-gap line drawn dashed. The SCC is a straight line. At one field current If, the OCC gives E and the SCC gives Isc; Zs = E (open circuit, per phase) / Isc.](fig:em8-occ-scc)

### Reading $Z_s$ from the two curves

Pick one field current. On open circuit it makes emf $E$ (OCC). On short circuit **the same field current makes the same emf** inside the machine, and all of it pushes current through $Z_s$. So $Z_s$ is simply that emf divided by that current, both read at the **same field current**:

```formula
Synchronous impedance per phase, read at the **same field current**:
$$\fx{Z_s = \frac{E_{oc,\ \text{per phase}}}{I_{sc}}}, \qquad X_s = \sqrt{Z_s^2 - R_a^2}$$
($R_a$ is measured separately with DC, often raised a little for AC effects.)
```

Because the OCC bends and the SCC does not, this $Z_s$ is **not one fixed number**. At low field currents (straight part of the OCC) we get the **unsaturated** $Z_s$, the largest value. Near rated voltage the OCC has flattened, $E$ is smaller than the air-gap line would give, and $Z_s$ comes out smaller: the **saturated** value. Exam problems usually take $E$ at rated voltage, or simply use the given readings at one field current.

```example Worked example 4: internal drop
A field current of $\given{12\ \text{A}}$ gives $\given{300\ \text{A}}$ on short circuit and $\given{1800\ \text{V}}$ per phase on open circuit. Neglect $R_a$. Find the internal voltage drop at a load current of $\given{150\ \text{A}}$.
:::given at $I_f = 12$ A: $E = 1800$ V, $I_{sc} = 300$ A
:::find drop at 150 A
:::idea Same field current: open it gives the emf, shorted the current. Their ratio is the inner impedance.
:::step $\fx{Z_s = E/I_{sc}}$ (same field current)
$1800 \div 300 = 6\ \Omega$
:::step Drop $\fx{= IZ_s}$
$150 \times 6 = 900$ V
:::answer $\ans{900\ \text{V}}$. The field current itself does not enter the answer; it only tells us which two readings belong together.
:::more **One tap setting, two readings:** pressure with the tap shut, flow with it open: their ratio is the pipe's resistance.

**Wrong turns**
- 1800/12 = 150: volt per field ampere.
- 1800 · 150/12.
- 1800 taken as line voltage: ÷ √3.

**Proportion in one line:** 1800 · 150/300 = 900 ✓.

**What is this drop made of?** Mostly not a real drop but armature reaction: the armature field eats main flux, and we call the missing voltage "IX": real leakage is only 10 to 20% of it ✓ important idea.

**On short circuit** the current lags 90°, fully demagnetising: the iron is nearly empty: therefore the short-circuit line is straight ✓ (next example).

**Terminal voltage at 150 A,** zero lagging pf: 1800 − 900 = 900; at unity: √(1800² − 900²) = 1559 V ✓ follow-up.

**R_a** measured with dc, times 1.2 to 1.5 for skin effect.
:::remember **Z_s = E_oc/I_sc at the same I_f.**
```

```example Worked example 5: scaling the SC current
A star-connected, $\given{415\ \text{V}}$ machine gives $\given{415\ \text{V}}$ (line) on open circuit at $I_f = \given{3.0\ \text{A}}$. On short circuit it gives $\given{12\ \text{A}}$ at $I_f = \given{2.0\ \text{A}}$. $R_a = \given{1.0\ \Omega}$. Find $Z_s$ and $X_s$ per phase at rated voltage.
:::given OC: 415 V line at 3.0 A. SC: 12 A at 2.0 A. $R_a = 1.0\ \Omega$.
:::find $Z_s$, $X_s$ per phase
:::idea Two readings at different field currents. The short-circuit line is straight, so scale it first.
:::step The two readings are at different field currents. The SCC is straight, so scale it to 3.0 A: $12 \times 3.0$
$36$
:::step Divide by 2.0
$I_{sc} = 36 \div 2.0 = 18$ A
:::step Phase voltage (star): $415 \div 1.732$
$239.6$ V
:::step $\fx{Z_s = E_{ph}/I_{sc}}$
$239.6 \div 18 = 13.31\ \Omega$
:::step $\fx{X_s = \sqrt{Z_s^2 - R_a^2}}$: $13.31^2 = 177.2$
$\sqrt{177.2 - 1.0} = \sqrt{176.2} = 13.27\ \Omega$
:::answer $\ans{Z_s = 13.31\ \Omega,\ X_s = 13.27\ \Omega\ \text{per phase}}$. The two traps: use the **same field current**, and use the **phase** voltage. $R_a$ barely changes the answer.
:::more **Compare only photos taken at the same hour.**

**Wrong turns**
- 239.6/12 = 20 Ω: different field currents: the most common trap.
- 415/18 = 23: line voltage.
- 13.31 − 1 = 12.31.

**Second way:** bring the open-circuit down to 2 A? Not allowed: this curve bends (saturation) ✓; the short-circuit line may be scaled. That is why one always goes to the field current of rated voltage: "saturated X_s".

**Unsaturated value:** from the air-gap line: if at 2 A it gave 190 V per phase: 190/12 = 15.8 Ω: larger ✓: X_s unsaturated > saturated.

**Regulation at 12 A, 0.8 lagging:** along: 191.7 + 12 = 203.7; across: 143.8 + 159.2 = 303: E = 365: 52% ✓.

**R share:** 1 of 13.3 changes X only by 0.3%: skip it unless asked.

**Practical:** the short-circuit test may be done at slightly wrong speed: E and X change together: I_sc is independent of the speed ✓ MCQ.
:::remember **Same I_f, then phase value, then ÷.**
```

## Short-circuit ratio
<!-- gate: skip -->

Machine designers describe the size of $X_s$ with one handy number read straight off the two test curves.

```definition
**Short-circuit ratio (SCR):**
$$SCR = \frac{I_{f1}}{I_{f2}} = \frac{\text{field current for rated voltage on open circuit}}{\text{field current for rated current on short circuit}}$$
```

**Why is it about $1/X_s$?** Follow the steps.
1. At $I_{f1}$, the OCC gives rated voltage $V_r$ (per phase).
2. At $I_{f2}$, the SCC gives rated current $I_r$. The SCC is straight, so at $I_{f1}$ it would give $I_{sc} = I_r \times \dfrac{I_{f1}}{I_{f2}}$.
3. At the same field current $I_{f1}$: $Z_s = \dfrac{V_r}{I_{sc}} = \dfrac{V_r}{I_r}\times\dfrac{I_{f2}}{I_{f1}}$.
4. The base impedance is $Z_{base} = V_r/I_r$. Divide: $Z_{s,pu} = \dfrac{I_{f2}}{I_{f1}} = \dfrac{1}{SCR}$.

```formula
$$\fx{SCR = \frac{I_f\ \text{for rated voltage on open circuit}}{I_f\ \text{for rated current on short circuit}} \approx \frac{1}{X_{s,\text{pu}}}}$$
(The $X_s$ here is the saturated value at rated voltage; "≈" because $R_a$ is ignored.)
```

```example Worked example 6: short-circuit ratio
For the 415 V machine above, rated current is $\given{12\ \text{A}}$. Find the SCR and the per-unit synchronous impedance, and check it in ohms.
:::given $I_{f1}$ (rated V on OC) $= 3.0$ A; $I_{f2}$ (rated I on SC) $= 2.0$ A
:::find SCR, $Z_{s,pu}$
:::idea How much field for full voltage, compared with field for full short-circuit current?
:::step $\fx{SCR = I_{f1}/I_{f2}}$
$3.0 \div 2.0 = 1.5$
:::step $\fx{Z_{s,pu} \approx 1/SCR}$
$1 \div 1.5 = 0.667$ pu
:::step Check: base impedance $= V_{ph}/I_r = 239.6 \div 12$
$19.97\ \Omega$
:::step $Z_s$ in pu $= 13.31 \div 19.97$
$0.667$ pu ✓
:::answer $\ans{SCR = 1.5;\ Z_s \approx 0.667\ \text{pu}}$. Both routes agree, which is exactly what the derivation promised.
:::more **How stubborn is the machine?** A big SCR needs much field and does not care about the load.

**Wrong turns**
- 2/3 = 0.667 given as the SCR.
- 12/18.
- 1.5 as Z.

**From currents:** SCR = short-circuit current at the field of rated voltage/rated current = 18/12 = 1.5 ✓ another definition, the same number.

**Typical values:** turbo 0.5 to 0.6; hydro 1.0 to 1.5 ✓.

**What follows from a large SCR?**

| | large SCR | small SCR |
|---|---|---|
| X_s | small | large |
| regulation | good | bad |
| stability | high | low |
| short-circuit current | high | low |
| air gap, field copper, price | large | small |

✓ this table answers most one-mark questions.

**Saturation:** exact: SCR = 1/X_s(saturated).

**P_max** = EV/X: with E = V = 1: 1.5 pu ✓.

**Trend:** quick voltage regulators allow SCR 0.4: cheaper machines.
:::remember **SCR = 1/X_s(pu).** Large SCR: stiff, but costly machine.
```

```remember
**High SCR** → small $X_s$ → **better regulation**, **higher stability limit** (larger $P_{max}$), larger short-circuit current, but a **bigger, heavier, costlier** machine (more iron, larger air gap).
Typical SCR: turbo-alternators 0.5 to 0.7; hydro generators 1.0 to 1.5.
```

Why does a big air gap raise the SCR? A longer gap needs more field mmf for rated voltage ($I_{f1}$ rises), but the armature mmf also makes less flux across it, so $X_a$ falls. A small $X_s$ means a "stiff" machine whose voltage holds up under load.

## Methods of finding regulation

The OC and SC tests can be combined in different ways to predict $E$, and so the regulation. They differ in how honestly they treat **saturation** and how they treat **armature reaction** (an mmf) versus **leakage** (a true voltage drop). To compare them fairly, we will use **one machine** for all three.

**The test machine.** Its OCC (voltage in pu, field current in amperes) is:

| $I_f$ (A) | 0 | 20 | 40 | 60 | 70 | 80 | 90 | 100 |
|---|---|---|---|---|---|---|---|---|
| $E$ (pu) | 0 | 0.40 | 0.75 | 1.00 | 1.10 | 1.18 | 1.24 | 1.29 |

Its SCC gives rated current (1.0 pu) at $I_f = 40$ A. Its Potier (leakage) reactance is $X_l = 0.15$ pu, and $R_a = 0$. The load is $V = 1.0$ pu, $I = 1.0$ pu at 0.8 pf lagging.

Notice two things in the table. The first part is straight: 0.40 pu per 20 A, or **0.02 pu per ampere** (the air-gap line). And the iron saturates hard: at 100 A the air-gap line would give $100 \times 0.02 = 2.0$ pu, but the OCC gives only 1.29 pu. Keep this machine in mind for the next three examples.

### The EMF (synchronous impedance) method

Find $Z_s$ from the tests, then put it in $\mathbf E = \mathbf V + \mathbf IZ_s$ exactly as in the last topic.

```example Worked example 7: EMF method
Use the test machine above.
:::given at $I_f = 40$ A: OCC gives $0.75$ pu, SCC gives $1.0$ pu
:::find regulation by the EMF method
:::idea The EMF method turns everything into reactance, as if the iron never filled up.
:::step $\fx{Z_s = E_{oc}/I_{sc}}$ at 40 A
$0.75 \div 1.0 = 0.75$ pu
:::step $jX_s\mathbf I = j0.75(0.8 - j0.6)$
$0.45 + j0.60$
:::step $\mathbf E = 1 + 0.45 + j0.60$
$1.45 + j0.60$
:::step $|E| = \sqrt{2.1025 + 0.36}$
$\sqrt{2.4625} = 1.569$ pu
:::answer Regulation $= \ans{57\ \%}$. Hold on to this number.
:::more **A pessimist's forecast:** everything is counted as bad as on the empty road.

**Wrong turns**
- Size 0.75 added directly.
- 1.569 as 156.9%.
- Z_s from the OCC at rated voltage (60 A): 1.0/1.5 = 0.667: another variant: regulation 51% ✓: books differ: go by the given field current.

**Why too high?** At 40 A the iron is not full; there each ampere of armature reaction costs more voltage. In real loading the iron is full and the same ampere-turns cost less ✓.

**Would the machine really give 1.569?** No: the curve bends: 1.24 to 1.3 at the most.

**Where is it still useful?** As a safe upper estimate and for GATE sums with given X_s: all our per-unit work is EMF method.

**Needed tests:** OCC, SCC, R_a: three small ones, no loading.

**Order to learn:** EMF > ZPF > ASA > MMF ✓: true value near ZPF.
:::remember **EMF method: too high, pessimistic.**
```

**Why the EMF method is pessimistic (gives too high a regulation).** Its $Z_s$ was measured on short circuit, where the flux is tiny and the iron is **unsaturated**. There, every ampere of armature mmf costs a lot of emf. On real load near rated voltage, the iron is **saturated**: the same armature mmf costs much less emf (the OCC is flat there). The method uses the big, unsaturated reactance at a saturated working point, so it **overestimates** the drop and the field needed.

### The MMF (ampere-turn) method
<!-- gate: skip -->

This method works with **field currents** instead of voltages, and reads the final answer off the OCC, so saturation enters at the end.

1. $F_o$ = field current that gives $V$ on open circuit (from the **OCC**). This is the field needed if there were no armature reaction.
2. $F_{ar}$ = field current that gives rated current on short circuit (from the **SCC**). On short circuit the air-gap flux is almost nil, so the method treats **all** of this field current as the amount needed to cancel the armature reaction.
3. Add the two **as phasors**, because they point in different directions:
   - A field mmf always sits **90° ahead** of the emf it makes (the emf lags its flux by 90°). So $F_o$ is 90° ahead of $V$.
   - The armature mmf is in step with $I$. To cancel it, the field must supply an mmf **opposite to $I$**. So $F_{ar}$ points opposite to $I$.
4. Read the emf for the total $F_r$ off the **OCC**.

![MMF method phasors for 0.8 pf lagging: V along the reference, I lagging by phi. Fo = 60 A points straight up, 90 degrees ahead of V. Far = 40 A is added at its tip, pointing opposite to I, up and to the left. The resultant Fr = 89.9 A closes the triangle.](fig:em8-mmf-method)

With $I$ lagging $V$ by $\phi$, "opposite to $I$" is at angle $180° - \phi$, while $F_o$ is at $90°$. The angle between them is $90° - \phi$, and the cosine rule gives (since $\cos(90° - \phi) = \sin\phi$):

```formula
$$\fx{F_r = \sqrt{F_o^2 + F_{ar}^2 + 2F_oF_{ar}\sin\phi}}\qquad(\text{lagging};\ \text{use } -\sin\phi \text{ for leading})$$
Unity pf: $F_r = \sqrt{F_o^2 + F_{ar}^2}$ (cross). Zero pf lagging: $F_r = F_o + F_{ar}$ (demagnetising, straight add).
```

```example Worked example 8: MMF method
Use the test machine above.
:::given $F_o$ = field for 1.0 pu on OCC $= 60$ A; $F_{ar}$ = field for rated I on SCC $= 40$ A; $\sin\phi = 0.6$
:::find regulation by the MMF method
:::idea The MMF method turns everything into ampere-turns and then reads the curve.
:::step $F_o^2 + F_{ar}^2 = 3600 + 1600$
$5200$
:::step $2F_oF_{ar}\sin\phi = 2 \times 60 \times 40 \times 0.6$
$2880$
:::step $F_r = \sqrt{5200 + 2880} = \sqrt{8080}$
$89.9$ A
:::step Read the OCC at 89.9 A (just under the 90 A point)
$E \approx 1.24$ pu
:::answer Regulation $\approx \ans{24\ \%}$, far below the EMF method's 57 %.
:::more **An optimist's forecast:** everything is a push of ampere-turns, and at the full iron pushes count little.

**Wrong turns**
- 60 + 40 = 100.
- cos φ in place of sin φ: 3600 + 1600 + 3840.
- 89.9/60 = 1.5 → 50%: the curve must be read.

**Sign:** lagging +, leading −: leading: √(5200 − 2880) = 48.2 A: E ≈ 0.86: −14% ✓.

**Unity:** √5200 = 72 A: about 1.12.

**Exact angle form:** F_o along the voltage, F_ar at (90° + φ): cos rule ✓ the same as above.

**Why too low?** Also the leakage drop is turned into ampere-turns: in the full region of the curve these give little voltage: underestimated.

**Name twins:** "ampere-turn method", "Rothert's method" ✓; EMF method = "synchronous impedance method".

**Between 24 and 57** lies the truth: next example: about 36 to 40%.
:::remember **MMF method: too low, optimistic.**
```

**Why the MMF method is optimistic (gives too low a regulation).** Two reasons. First, it treats the **whole** short-circuit field current as armature reaction, though part of it really drives the **leakage reactance drop**, which is a voltage, not an mmf; it is then added at the wrong angle. Second, it adds field currents as if the iron were linear, then reads the total off the flat, saturated top of the OCC, which squashes the answer. Both make $E$ come out **too low**.

### The ZPF (Potier triangle) method

The honest way is to treat each effect as what it really is: **leakage as a voltage drop**, **armature reaction as an mmf**, and saturation through the OCC. For that we need $X_l$ and the armature-reaction field current $F_a$ separately, and a third test gives them.

**The zero power factor (ZPF) test.** Load the machine with pure reactors, or with an under-excited synchronous motor running light (which draws a lagging current), so that it carries **rated current at zero pf lagging**. Record terminal voltage against field current. This is the **ZPF curve**.

Why is the ZPF curve so useful? At zero pf lagging every drop lines up with the voltage, so the phasor sums become plain additions:
- **Voltage:** $E_r = V + IX_l$ (the leakage drop adds straight on).
- **Field:** field needed $=$ (field to make $E_r$, from the OCC) $+ F_a$ (armature reaction is purely demagnetising, so it adds straight on).

So every point of the ZPF curve is a point of the OCC moved **down by $IX_l$** and **right by $F_a$**. The same small triangle, with height $IX_l$ and base $F_a$, slides along the OCC, and its corner traces the ZPF curve. That triangle is the **Potier triangle**.

![OCC, dashed air-gap line and the ZPF curve below it. Point A on the axis is the field for rated current on short circuit; P is rated voltage on the ZPF curve. Go left from P by OA to Q, draw QR parallel to the air-gap line up to the OCC, and drop RS onto QP. RS is the leakage drop I·Xl and SP is the armature-reaction field Fa.](fig:em8-potier)

How to draw it, and why it works:
1. **A** on the axis: the field current for rated current on short circuit (from the SCC). It is the ZPF curve's point at $V = 0$.
2. Look at the triangle with corners O, A and the OCC point just above the leakage drop. Its base is OA. Its left side runs from O up the **straight** start of the OCC, so it lies along the **air-gap line**. This is the Potier triangle at $V = 0$.
3. **P**: the point on the ZPF curve at rated voltage. Slide the same triangle up so that its right corner sits on P: go left from P by **QP = OA**.
4. From Q draw **QR parallel to the air-gap line** until it meets the OCC at R. R is the triangle's top corner.
5. Drop **RS** straight down onto QP. Then **RS = $IX_l$** (the leakage drop) and **SP = $F_a$** (the armature-reaction field current).

$X_l$ found this way is called the **Potier reactance**. It is a little more than the true leakage reactance, because at high field current the field's own leakage flux adds to it.

Now the regulation, step by step:
1. $\mathbf E_r = \mathbf V + \mathbf I(R_a + jX_l)$ (phasor sum).
2. Read the field for $E_r$ off the **OCC**: call it $F_r$. It sits 90° ahead of $E_r$.
3. Add $F_a$, pointing **opposite to $I$**, as a phasor. If $I$ lags $E_r$ by angle $\psi$, the same cosine-rule step as the MMF method gives $F_f = \sqrt{F_r^2 + F_a^2 + 2F_rF_a\sin\psi}$.
4. Read $E$ for $F_f$ off the **OCC**.

```example Worked example 9: ZPF (Potier) method
Use the test machine above. The Potier triangle gave $\given{IX_l = 0.15\ \text{pu}}$ and $\given{F_a = 32.5\ \text{A}}$.
:::given $V = 1.0$, $\mathbf I = 0.8 - j0.6$, $X_l = 0.15$, $F_a = 32.5$ A
:::find regulation by the ZPF method
:::idea The best of both: leakage as a voltage, armature reaction as ampere-turns.
:::step $jX_l\mathbf I = j0.15(0.8 - j0.6)$
$0.09 + j0.12$
:::step $\mathbf E_r = 1 + 0.09 + j0.12$
$1.09 + j0.12$
:::step $|E_r| = \sqrt{1.1881 + 0.0144} = \sqrt{1.2025}$
$1.097 \approx 1.10$ pu
:::step Field for $E_r$ from the OCC (1.10 pu)
$F_r = 70$ A
:::step $E_r$ is ahead of $V$ by $\tan^{-1}(0.12/1.09)$
$6.3°$
:::step So $I$ lags $E_r$ by $\psi = 36.9° + 6.3°$
$43.2°$, $\sin\psi = 0.684$
:::step $F_r^2 + F_a^2 = 4900 + 1056$
$5956$
:::step $2F_rF_a\sin\psi = 2 \times 70 \times 32.5 \times 0.684$
$4550 \times 0.684 = 3112$
:::step $F_f = \sqrt{5956 + 3112} = \sqrt{9068}$
$95.2$ A
:::step Read the OCC at 95.2 A: between 1.24 (90 A) and 1.29 (100 A); $0.52$ of the way
$1.24 + 0.52 \times 0.05 = 1.266$ pu
:::answer Regulation $\approx \ans{27\ \%}$. It sits between the MMF answer (24 %) and the EMF answer (57 %), as theory says. Sense check of the triangle: on short circuit $E_r = 0.15$ pu needs $0.15 \div 0.02 = 7.5$ A, and $7.5 + 32.5 = 40$ A, exactly the SCC field ✓.
:::more **The careful accountant:** each cost in its own currency.

**Wrong turns**
- 36.9° instead of 43.2°: the angle must be measured from E_r.
- F_a added directly.
- Leakage counted twice.

**Finish:** √9068 = 95.2 A: read the curve there: E ≈ 1.27: regulation about 27%, between 24 and 57 ✓. 95 A lies about half-way between 90 A (1.24) and 100 A (1.29).

**What is measured?** A second curve with full current at zero pf lagging (loaded with an under-excited synchronous motor or chokes). It is the OCC, moved down by IX_l and right by F_a: the **Potier triangle** ✓.

**Reactance found so:** a little larger than the true leakage: "Potier reactance"; for smooth rotors nearly equal.

**Why zero pf?** Then all drops lie in one line: only arithmetic ✓ and little real power is needed: a 200 MW machine can be tested in the works.

**ASA method:** adds a correction for saturation; used also for salient machines.
:::remember **Potier: in between, nearest the truth.**
```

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

In a salient-pole machine the air gap is short under the poles and long between them. Flux finds it easy to go along the pole axis and hard to go across, like water that flows easily down a wide pipe but only trickles through a narrow one. So the same armature mmf makes **more** flux when it points along the poles than when it points between them. One $X_s$ cannot describe both, so the armature current is split into two parts with two reactances:

```definition
- **d-axis (direct axis):** along the pole centre, short air gap → **large** reactance $X_d$.
- **q-axis (quadrature axis):** between the poles, long air gap → **small** reactance $X_q$.
Always $X_d > X_q$ in a salient-pole machine (typically $X_q \approx 0.6$ to $0.7\,X_d$). In a cylindrical rotor, $X_d = X_q = X_s$.
```

The field emf $E$ lies along the **q-axis** (it is 90° from the field flux, which is on the d-axis). So split the current:
- $I_q$ = the part of $I$ **along** $E$ (its mmf acts between the poles, cross-magnetising), meeting $X_q$;
- $I_d$ = the part of $I$ **at right angles** to $E$ (its mmf acts on the pole axis, de- or magnetising), meeting $X_d$.

$$\mathbf E = \mathbf V + \mathbf IR_a + jX_d\mathbf I_d + jX_q\mathbf I_q$$

The catch: to split $I$ we must know where $E$ points, and that is what we are trying to find. The trick is to add and subtract $jX_q\mathbf I_d$ (with $R_a = 0$):

$$\mathbf E = \underbrace{\mathbf V + jX_q\mathbf I}_{\mathbf E'} + j(X_d - X_q)\mathbf I_d$$

$\mathbf I_d$ is at right angles to $\mathbf E$, so $j\mathbf I_d$ (turned 90° more) points **along** $\mathbf E$. So the last term lies along $\mathbf E$, and therefore $\mathbf E'$ also lies along $\mathbf E$. That gives us the direction first, and then the size.

![Two-reaction phasor diagram for a lagging load: V along the reference, I lagging. V + jXq·I gives E' (red dotted), which lies on the q-axis. I splits into Iq along E and Id across E. Then V + jXq·Iq + jXd·Id reaches E, the last step jXd·Id lying along E.](fig:em8-two-reaction)

```formula
**Two-reaction method (generator, $R_a = 0$):**
1. $\mathbf E' = \mathbf V + jX_q\mathbf I$ → its angle is the load angle $\delta$.
2. $\psi$ = angle by which $I$ lags $E$: $\psi = \phi + \delta$ for a lagging load (for a leading load $\psi = \delta - \theta$, negative if $I$ ends up ahead of $E$); $I_d = I\sin\psi$, $I_q = I\cos\psi$.
3. $\fx{E = |E'| + (X_d - X_q)I_d}$
```

```example Worked example 10: emf of a salient-pole generator
A salient-pole generator has $\given{X_d = 1.1\ \text{pu}}$, $\given{X_q = 0.7\ \text{pu}}$, $R_a = 0$. It delivers $\given{1.0\ \text{pu}}$ current at $\given{0.8\ \text{pf lagging}}$ at $\given{1.0\ \text{pu}}$ voltage. Find $E$.
:::given $V = 1$, $\mathbf I = 0.8 - j0.6$, $X_d = 1.1$, $X_q = 0.7$
:::find $E$
:::idea First find the direction of E with X_q. Then along this direction add what the d axis has more.
:::step $jX_q\mathbf I = j0.7(0.8 - j0.6)$
$0.42 + j0.56$
:::step $\mathbf E' = 1 + 0.42 + j0.56$
$1.42 + j0.56$
:::step $|E'| = \sqrt{2.0164 + 0.3136} = \sqrt{2.33}$
$1.526$
:::step $\delta = \tan^{-1}(0.56 \div 1.42) = \tan^{-1}(0.394)$
$21.5°$
:::step $\psi = \phi + \delta = 36.9° + 21.5°$
$58.4°$
:::step $I_d = 1.0 \times \sin 58.4°$
$0.852$ pu
:::step $(X_d - X_q)I_d = 0.4 \times 0.852$
$0.341$
:::step $E = 1.526 + 0.341$
$1.867$ pu
:::answer $\ans{E \approx 1.87\ \text{pu},\ \delta \approx 21.5°}$. Treating it as a round rotor with $X_s = X_d = 1.1$ would give $|1 + j1.1(0.8 - j0.6)| = |1.66 + j0.88| = 1.88$ pu, close in size but with the wrong load angle.
:::more **Two roads of different width:** along the pole flux passes easily, between the poles hard.

**Wrong turns**
- X_d used for the direction: δ = 27.9°.
- I_d = I cos ψ.
- E = 1.526.

**Direct formula:** E = V cos δ + I_d X_d = 0.930 + 0.852 · 1.1 = 1.867 ✓: a quick check.

**Smooth machine with 1.1:** |1 + 0.66 + j0.88| = 1.879 ✓ nearly the same E, but δ 27.9° instead of 21.5°.

**δ in one formula:** tan δ = IX_q cos φ/(V + IX_q sin φ) = 0.56/1.42 ✓ worth learning.

**Power:** EV sin δ/X_d + V²/2(1/X_q − 1/X_d) sin 2δ = 0.622 + 0.260 · 0.682 = 0.799 ✓.

**I_q = I cos ψ** = 0.524; V sin δ = I_q X_q = 0.367 ✓ both agree.

**Leading pf:** ψ = δ − φ: sign care.

**Reluctance part:** 22% of the power without any field.
:::remember **E = |V + jX_qI| + I_d(X_d − X_q).**
```

```watchout
For a **motor** (next chapter) the drops change sign: $\mathbf E' = \mathbf V - jX_q\mathbf I$, which again gives the direction of $E$. Then $I_d$ either adds $(X_d - X_q)I_d$ to $|E'|$ or takes it away, depending on whether its mmf weakens or helps the field. For an **over-excited motor** (leading pf) the d-axis current demagnetises, so the field must make more: the term **adds**. When unsure, add the phasors $jX_q\mathbf I_q$ and $jX_d\mathbf I_d$ directly.
```

### The slip test: measuring $X_d$ and $X_q$
<!-- gate: skip -->

![Slip-test oscillograms: the terminal voltage swings a little and the armature current swings a lot, slowly, as the poles slide past the stator field. When the d-axis lines up, V is maximum and I is minimum; when the q-axis lines up, V is minimum and I is maximum.](fig:em8-slip-test)

Drive the rotor at a speed **slightly different** from synchronous speed with the field winding **open**, and apply a reduced 3-phase voltage to the stator. The stator field then turns slowly relative to the poles, like one runner gaining very slowly on another.
- When the stator field lines up with the **pole axis (d-axis)**, the easy flux path gives the **largest** reactance: the current is at its **minimum**. With less current, less voltage is lost in the supply, so the terminal voltage is at its **maximum**.
- When it lines up **between the poles (q-axis)**, the reactance is **smallest**: current **maximum**, terminal voltage **minimum**.

The field is left open so that it carries no current of its own, and the slip is kept small so that the swings are slow enough to read (and the rotor is not pulled into step).

```formula
**Slip test:** drive the rotor slightly away from synchronous speed with the field **open**, and apply reduced 3-phase voltage to the stator. The armature current and voltage swing slowly up and down as the poles slide past the stator field.
$$X_d = \frac{V_{max}}{I_{min}}, \qquad X_q = \frac{V_{min}}{I_{max}}$$
```

```example Worked example 11: slip test
In a slip test, per phase: $\given{V_{max} = 110\ \text{V}}$, $\given{V_{min} = 105\ \text{V}}$, $\given{I_{max} = 12\ \text{A}}$, $\given{I_{min} = 8\ \text{A}}$. Find $X_d$ and $X_q$.
:::given $V_{max} = 110$, $V_{min} = 105$, $I_{max} = 12$, $I_{min} = 8$
:::find $X_d$, $X_q$
:::idea The rotor slips slowly past the field. When the pole is under it, flux is easy: large X, small current.
:::step $\fx{X_d = V_{max}/I_{min}}$ (pole aligned: high reactance, least current)
$110 \div 8 = 13.75\ \Omega$
:::step $\fx{X_q = V_{min}/I_{max}}$
$105 \div 12 = 8.75\ \Omega$
:::answer $\ans{X_d = 13.75\ \Omega,\ X_q = 8.75\ \Omega}$. Sense check: $X_q/X_d = 0.64$, in the usual 0.6 to 0.7 range ✓.
:::more **A slow parade past two windows:** sometimes the pole stands before the coil, sometimes the gap.

**Wrong turns**
- 110/12 and 105/8: pairs mixed: 9.17 and 13.1.
- Average.
- X_q larger.

**Logic instead of memory:** pole in line → good iron path → large X → small current, and the small current makes little drop in the supply → voltage highest ✓: so V_max goes with I_min.

**How is it done?** Field **open**, rotor driven a little beside synchronous speed (slip below 1%), about 25% voltage at the stator ✓.

**Danger:** field winding must not be shorted, and with a high slip a high voltage arises there; also the rotor may pull into step by reluctance torque.

**Voltage in the field at the X_d moment:** zero (flux at its maximum) ✓ clever MCQ.

**Pu check:** X_q/X_d for turbo: about 0.95.

**What are they for?** δ, reluctance power, stability: example 10.
:::remember **X_d = V_max/I_min, X_q = V_min/I_max.**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Regulation $= (E - V)/V$ at the same field current and speed. Lagging: large positive. Leading: can be **negative**.
- Zero regulation ($R_a = 0$): leading, $\sin\theta = IX_s/2V$.
- OCC bends (saturation); SCC is **straight** (no saturation on short circuit). The SCC hardly depends on speed.
- $Z_s = E_{oc,ph}/I_{sc}$ at the **same field current**; use **phase** values.
- $SCR \approx 1/X_{s,pu}$; high SCR → better regulation and stability, costlier machine.
- EMF method: pessimistic. MMF method: optimistic. ZPF (Potier): most accurate.
- MMF method: $F_r = \sqrt{F_o^2 + F_{ar}^2 + 2F_oF_{ar}\sin\phi}$ (lagging).
- Salient pole: $X_d > X_q$; $E = |V + jX_qI| + (X_d - X_q)I_d$. Slip test: $X_d = V_{max}/I_{min}$, $X_q = V_{min}/I_{max}$.
```

**Typical GATE-style question:** *"Regulation calculated by the synchronous impedance method is generally…"* The answer is **higher than the actual value** (pessimistic).
