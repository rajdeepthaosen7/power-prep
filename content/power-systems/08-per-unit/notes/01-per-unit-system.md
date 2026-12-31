## The story of this chapter

Two students show you their marks. One got 45 out of 60. The other got 70 out of 100. Who did better? You cannot tell from the raw numbers. You turn both into a fraction of the full marks: 0.75 and 0.70. Now the answer is obvious.

Power engineers have the same problem, only worse. One system has a 50 MVA generator at 11 kV, a 132 kV line and a 33 kV feeder. Its impedances in ohms look like random numbers: 0.484 Ω here, 50 Ω there, 1.21 Ω somewhere else. Worse, every time you cross a transformer, an ohm value changes by the turns ratio squared, so you must keep "referring" impedances from one side to the other.

The **per-unit (pu) system** is the "fraction of full marks" idea for circuits. Every quantity is written as a fraction of a chosen **base**. In this chapter we will see three gifts that come out of it, and we will prove each one instead of just listing it:

1. The transformers **disappear** from the circuit.
2. The $\sqrt3$ factors **disappear** from 3-phase power.
3. Machines of every size have impedances in a **narrow, familiar range**, so a wrong number stands out at once.

```definition
$$\text{Quantity in pu} = \frac{\text{actual value}}{\text{base value (same unit)}}$$
A pu value has no unit. "Percent" is just pu × 100: 0.08 pu is 8 %.
```

## Choosing the bases: two you pick, two that follow

Power, voltage, current and impedance are tied together by two laws: $S = \sqrt3VI$ (3-phase power) and $V = IZ$ (Ohm's law). If we picked bases for all four freely, these laws would break in pu. So we pick only **two**, and let the laws give us the other two.

![Choose the MVA base and the kV base; the current and impedance bases follow from them](fig:c-ps8-bases)

- **$S_B$**: the 3-phase MVA base. One value for the **whole** system, often 100 MVA.
- **$V_B$**: the line-to-line kV base, chosen in **one** zone. The other zones get their kV base from the transformer ratios (we will see why below).

**Base current.** The 3-phase power law must hold for the bases themselves: $S_B = \sqrt3V_BI_B$. So
$$I_B = \frac{S_B}{\sqrt3V_B}$$

**Base impedance.** Ohm's law works per phase. The per-phase base voltage is $V_B/\sqrt3$. So
$$Z_B = \frac{V_B/\sqrt3}{I_B} = \frac{V_B}{\sqrt3}\times\frac{\sqrt3V_B}{S_B} = \frac{V_B^2}{S_B}$$
The two $\sqrt3$ factors cancel, which is why $Z_B$ has no $\sqrt3$. With $V_B$ in kV and $S_B$ in MVA, the answer comes out straight in ohms (the $10^6$ on top and bottom cancel).

```formula
$$I_B = \frac{S_B}{\sqrt3V_B}, \qquad Z_B = \frac{V_B^2}{S_B}\ \ (\text{kV}^2/\text{MVA} = \Omega)$$
$$Z_{pu} = \frac{Z_\Omega}{Z_B} = Z_\Omega\frac{S_B}{V_B^2}$$
```

```example Worked example 1: from base current back to base voltage
A system uses a 3-phase base of $\given{100\ \text{MVA}}$ and, in one zone, a base current of $\given{437.38\ \text{A}}$. A star load in that zone is at $\given{0.9\ \text{pu}}$ voltage. Find its line-to-line voltage in kV.
:::given $S_B = 100$ MVA, $I_B = 437.38$ A, $V = 0.9$ pu
:::find line-to-line voltage in kV
:::idea Any two bases give the third. Then pu times base is the real value.
:::step Turn $\fx{I_B = S_B/(\sqrt3V_B)}$ round for $V_B$
$V_B = 100\times10^6 \div (1.732 \times 437.38) = 132$ kV
:::step Actual voltage = pu value × base
$0.9 \times 132 = 118.8$ kV
:::answer $\ans{118.8\ \text{kV}}$
:::more **A map's scale and one distance give all the others.**

**Wrong turns**
- V_B = S/(3I) = 76.2 kV: phase value taken as the line value.
- 0.9 multiplied to the current.
- 132 given as the answer: this is the base.

**Which two bases are chosen?** S_B (one for the whole system) and V_B (one in each zone). Current and impedance then follow: I_B = 437 A, Z_B = 132²/100 = 174 Ω.

**"Star load":** no influence; if it were delta: line voltage is the same.

**The usual continuation:** power of a constant-impedance load at 0.9 pu: 0.81 of nominal.

**A quick look:** 100 MVA at 132 kV: 437 A; at 11 kV: 5249 A; at 33: 1750; at 220: 262; at 400: 144 A: these five are worth knowing: exam numbers come from them.

**So** seeing 437.38 one should think "132 kV" at once.
:::remember **S_B = √3V_BI_B.**
```

## Gift 1: the $\sqrt3$ disappears

In actual units, 3-phase power is $S = \sqrt3V_LI$. Divide both sides by the base power, and write the base power as $\sqrt3V_BI_B$:
$$S_{pu} = \frac{\sqrt3V_LI}{\sqrt3V_BI_B} = \frac{V_L}{V_B}\times\frac{I}{I_B} = V_{pu}\,I_{pu}$$
The $\sqrt3$ on top cancels the $\sqrt3$ in the base. In pu, 3-phase power is simply **voltage × current**, the same as a single-phase circuit.

The same thing happens with line and phase voltages. The phase voltage is $V_L/\sqrt3$ and the phase base is $V_B/\sqrt3$, so
$$V_{ph,pu} = \frac{V_L/\sqrt3}{V_B/\sqrt3} = \frac{V_L}{V_B} = V_{L,pu}$$
A bus at 0.95 pu is at 0.95 pu whether you measure line or phase voltage. You never have to ask "line or phase?" again.

## Gift 2: the transformers disappear

This is the big one. Take a 10 MVA, 11/132 kV transformer whose leakage impedance, seen from the 11 kV side, is 1.21 Ω. The turns ratio is $a = 132/11 = 12$.

**Seen from the LV side.** Base impedance $= 11^2/10 = 12.1$ Ω. So $Z_{pu} = 1.21/12.1 = 0.1$ pu.

**Seen from the HV side.** An impedance moved across a transformer to the side with $a$ times the voltage is multiplied by $a^2$: $1.21 \times 144 = 174.24$ Ω. The HV base is $132^2/10 = 1742.4$ Ω. So $Z_{pu} = 174.24/1742.4 = 0.1$ pu again.

![The same transformer impedance is 0.1 pu from either side](fig:c-ps8-both-sides)

Why the same? Because the HV voltage base is $a$ times the LV base (that is how we chose it, by the turns ratio), so the HV base impedance $V_B^2/S_B$ is $a^2$ times bigger. The ohms grew by $a^2$, the base grew by $a^2$, and their ratio did not move.

The same choice makes the **ideal** part of the transformer vanish too. The real voltage on the HV side is $a$ times the LV voltage, and the HV base is also $a$ times the LV base, so the pu voltage is the **same on both sides**. The current is $a$ times smaller and its base is $a$ times smaller, so the pu current is also the same. An ideal transformer whose input and output are equal is just a wire. So in pu, a transformer is nothing but its small series impedance.

```remember
Choose each zone's kV base by the transformer's turns ratio. Then:
- a transformer's pu impedance is the **same from either side**;
- the ideal transformer becomes a 1:1 link and **drops out** of the diagram;
- one MVA base is used everywhere, so pu power is also the same in every zone.
```

![Each transformer starts a new voltage zone; the MVA base is the same everywhere](fig:c-ps8-zones)

## Gift 3: every machine looks alike

What does "a transformer of 0.1 pu impedance" actually mean? Write the base impedance as base voltage over base current (per phase), and pick the bases equal to the transformer's own rating:
$$Z_{pu} = \frac{Z}{V_{rated}/I_{rated}} = \frac{I_{rated}\times Z}{V_{rated}}$$
The top line is the voltage drop across the impedance at **full-load current**. So 0.1 pu means: **at full load, this impedance eats 10 % of the rated voltage**. It also means that on a dead short at rated voltage, the current is $1/0.1 = 10$ times the rated current.

A designer must keep that full-load drop to a sensible size whatever the machine's size: too big and the voltage sags badly under load, too small and a short circuit lets a huge current through. A big machine has a big rating, so its ohms come out small; a small machine has larger ohms. In pu, all of them land in the same narrow band.

![In ohms the two machines look nothing alike; in pu they are equal](fig:c-ps8-range)

The 50 MVA, 11 kV machine has $Z_B = 121/50 = 2.42$ Ω, so 0.2 pu is 0.484 Ω. The 500 MVA, 21 kV machine has $Z_B = 441/500 = 0.882$ Ω, so 0.2 pu is only 0.176 Ω. In ohms they look unrelated. In pu they are twins. That is why a value like "8 pu" for a transformer jumps out at once as a typing mistake, while "0.08 Ω" tells you nothing until you know the rating.

## Change of base

A nameplate gives the impedance in pu on the **machine's own rating**. In a system study everything must be on **one common base**. How do we convert?

The impedance in ohms is a real, physical thing; it does not care what base we choose. Write it both ways and set them equal:
$$Z_\Omega = Z_{pu,old}\times\frac{V_{B,old}^2}{S_{B,old}} = Z_{pu,new}\times\frac{V_{B,new}^2}{S_{B,new}}$$
Solve for the new value:

```formula
$$Z_{pu,new} = Z_{pu,old}\times\frac{S_{B,new}}{S_{B,old}}\times\left(\frac{V_{B,old}}{V_{B,new}}\right)^2$$
```

Read it in words: a bigger MVA base makes the pu value bigger (the base impedance shrinks), and a bigger kV base makes it smaller (the base impedance grows with the square).

```example Worked example 2: a new MVA base
A generator has $\given{X = 0.25\ \text{pu}}$ on its own rating of $\given{50\ \text{MVA, 11 kV}}$. The system base is $\given{100\ \text{MVA, 11 kV}}$. Find $X$ on the system base.
:::given $X_{old} = 0.25$ pu; 50 → 100 MVA; 11 → 11 kV
:::find $X$ on 100 MVA, 11 kV
:::idea On a double-size ruler for MVA the same reactance looks twice as large.
:::step MVA ratio $S_{new}/S_{old}$
$100 \div 50 = 2$
:::step kV ratio squared $(V_{old}/V_{new})^2$
$(11 \div 11)^2 = 1$
:::step $\fx{X_{new} = X_{old}\times2\times1}$
$0.25 \times 2 = 0.5$ pu
:::answer $\ans{0.5\ \text{pu}}$
:::more **A child is tall beside a dwarf and small beside a giant:** pu is a comparison.

**Wrong turns**
- 0.125.
- Squared: 1.0.
- Ohm value thought to change: it stays 0.605 Ω.

**Check by ohms:** 0.25 × 11²/50 = 0.605 Ω; ÷ (11²/100 = 1.21) = 0.5 ✓: if the formula escapes you, go through ohms.

**What does 0.5 mean?** With 100 MVA flowing the drop would be half the voltage.

**Fault level:** 100/0.5 = 200 MVA = 50/0.25 ✓ it cannot depend on the base.

**Bases for exams:** choose the largest or 100 MVA: round numbers.

**Two such machines in parallel:** 0.25 pu on 100: just like one of 100 MVA with its own 0.25 ✓ sense.

**R and X** and Z transform alike; Y the other way round.
:::remember **X_new = X_old·(S_new/S_old)·(V_old/V_new)².**
```

```example Worked example 3: when the kV does not match (off-nominal)
A generator has $\given{X = 0.2\ \text{pu}}$ on its rating of $\given{50\ \text{MVA, 10.5 kV}}$. It is placed in a zone whose base is $\given{100\ \text{MVA, 11 kV}}$. Find $X$ on the system base.
:::given $X_{old} = 0.2$ pu; 50 → 100 MVA; 10.5 → 11 kV
:::find $X$ on 100 MVA, 11 kV
:::idea The plate says 10.5 kV, the zone 11 kV. The square of this ratio must come in.
:::step MVA ratio
$100 \div 50 = 2$
:::step kV ratio squared
$(10.5 \div 11)^2 = 0.9545^2 = 0.911$
:::step $\fx{X_{new} = 0.2 \times 2 \times 0.911}$
$0.364$ pu
:::answer $\ans{0.364\ \text{pu (not 0.4: the kV factor matters)}}$
:::more **A shoe size in another country's system:** two changes at once.

**Wrong turns**
- 0.4.
- (11/10.5)²: 0.439: turned round: the **old** voltage stands on top.
- 0.9545 without the square.

**By ohms:** 0.2 × 10.5²/50 = 0.441 Ω; ÷ 1.21 = 0.364 ✓.

**Why old on top?** Z in ohms = pu × V_old²/S_old ✓.

**When does it occur?** Generators 10.5, 13.8 kV; transformers 11/138 kV next to a 132 kV line: zone base is set by the transformer's ratio.

**The emf too:** rated 10.5 kV in an 11 kV zone is 0.955 pu, not 1: often forgotten in fault questions: "generator at rated voltage": E = 0.955: current 0.955/0.364.

**Error if ignored:** 10%.

**Rule for the order:** first draw zones, write V_B in each, then only convert.
:::remember **Never forget the kV factor.**
```

```example Worked example 4: both bases halved
An impedance is $\given{0.30\ \text{pu}}$. The base kV and the base MVA are both halved. Find the new pu value.
:::given $Z = 0.30$ pu; $S_B$ and $V_B$ both × 0.5
:::find new pu value
:::idea S halved: factor ½. V halved: factor 4.
:::step $Z_{pu} = Z_\Omega\,S_B/V_B^2$, so the factor is $0.5 \div 0.5^2$
$0.5 \div 0.25 = 2$
:::step New value
$0.30 \times 2 = 0.60$ pu
:::answer $\ans{0.60\ \text{pu}}$
:::more **Half the ruler for length, and half for area:** which grows more?

**Wrong turns**
- 0.30: "both halved, so they cancel".
- 0.15.
- 1.2: only the kV.

**With numbers:** say 100 MVA, 10 kV: Z_B = 1 Ω: 0.3 Ω; new 50 MVA, 5 kV: Z_B = 0.5 Ω: 0.6 ✓: pick simple numbers when formulas swim.

**Other changes:** both doubled: 0.15; S doubled, V halved: 8 times: 2.4; S × 4 with V × 2: unchanged.

**In currents:** I_B = S/V: unchanged here! So same current, half the voltage base: the drop weighs double ✓: the best explanation.

**Physical meaning:** none has changed in the system.

**MCQ options** 0.15, 0.30, 0.60, 1.20: each belongs to one slip.
:::remember **Z_pu ∝ S_B/V_B².**
```

## Putting it together: a whole system in pu

Here is where all three gifts pay off at once. A 50 MVA, 11 kV generator feeds a 132 kV line through a step-up transformer, and a step-down transformer brings it to 33 kV at the load.

![A three-zone system becomes one series chain of pu reactances](fig:c-ps8-system)

```example Worked example 5: a fault at the far end
$\given{G: 50\ \text{MVA, 11 kV}, X = 0.2\ \text{pu}}$. $\given{T_1: 50\ \text{MVA, 11/132 kV}, X = 0.1\ \text{pu}}$. $\given{\text{Line}: X = 50\ \Omega}$. $\given{T_2: 40\ \text{MVA, 132/33 kV}, X = 0.08\ \text{pu}}$. Use a 100 MVA base, 11 kV in the generator zone. With the generator EMF at 1.0 pu, find the current for a 3-phase short circuit at the 33 kV load bus.
:::given $S_B = 100$ MVA; kV bases 11, 132, 33 (by the turns ratios)
:::find fault current in pu and in amperes at 33 kV
:::idea Bring everything to one base, then it is one plain chain of numbers.
:::step Generator: MVA ratio 2, kV same
$0.2 \times 2 = 0.4$ pu
:::step $T_1$: MVA ratio 2
$0.1 \times 2 = 0.2$ pu
:::step Line: $\fx{Z_B = 132^2/100}$
$Z_B = 174.24$ Ω, so $50 \div 174.24 = 0.287$ pu
:::step $T_2$: MVA ratio $100/40$
$0.08 \times 2.5 = 0.2$ pu
:::step Add the series chain
$0.4 + 0.2 + 0.287 + 0.2 = 1.087$ pu
:::step $I = E/X$
$1 \div 1.087 = 0.920$ pu
:::step Base current at 33 kV: $\fx{I_B = S_B/(\sqrt3V_B)}$
$100\times10^6 \div (1.732 \times 33000) = 1749.5$ A
:::step Actual current
$0.920 \times 1749.5 = 1610$ A
:::answer $\ans{0.92\ \text{pu, about 1610 A at 33 kV}}$
:::more **Four hurdles in a row, all measured with the same stick.**

**Wrong turns**
- Plate values added: 0.2 + 0.1 + 0.08.
- Line on 33 kV base: 4.59.
- Base current of the 11 kV side: 5249 A × 0.92 = 4829: that is the current **in the generator**.

**All three currents:** 0.92 pu: generator 4829 A, line 402 A, fault 1610 A ✓ one number for all zones: the beauty of pu.

**Fault MVA:** 100/1.087 = 92.

**Thirds:** generator 37%, line 26%, transformers 37%: who limits.

**Voltage at the 132 kV bus of T₁** during the fault: 0.92 × (0.287 + 0.2) = 0.448 pu = 59 kV.

**With a load current before:** Thevenin: superpose; mostly neglected.

**Asymmetric peak:** × 2.55: 4.1 kA for the breaker.

**Subtransient:** use X″.
:::remember **I_f = 1/ΣX, × base current at the fault's voltage.**
```

Notice what we did **not** do: we never referred an ohm value through a transformer. And the same 0.92 pu current is true in every zone. At 11 kV the base current is 5249 A, so the generator carries $0.92 \times 5249 \approx 4830$ A. On the 132 kV line the base is 437 A, so the line carries about 402 A. Check with the real turns ratio: $4830 \div 12 = 402$ A. The pu system did the transformer arithmetic for us.

```watchout
- Use the **voltage base of the zone** the element sits in. A line in the 132 kV zone uses $Z_B = 132^2/S_B$, not $11^2/S_B$. This is the most common mistake.
- When a machine's rated kV differs from the zone's base kV (off-nominal), do **not** forget the $(V_{old}/V_{new})^2$ factor.
- $S_B$ is the **3-phase** MVA and $V_B$ the **line-to-line** kV. Mixing in a per-phase MVA or a phase kV breaks $Z_B = V_B^2/S_B$.
- A transformer's pu impedance is the same from either side **only** when the kV bases follow its turns ratio.
```

## The reason behind each result

- $I_B = S_B/(\sqrt3V_B)$: the 3-phase power law must hold for the bases too.
- $Z_B = V_B^2/S_B$: Ohm's law per phase; the two $\sqrt3$ factors cancel.
- No $\sqrt3$ in pu power: the $\sqrt3$ in $S = \sqrt3VI$ is already inside $S_B$.
- Line and phase pu are equal: both the value and its base carry the same $1/\sqrt3$.
- Same pu on both sides of a transformer: the ohms and the base both scale by $a^2$.
- Narrow range: pu impedance is the fraction of rated voltage lost at full load, which designers keep in a sensible band for every size.
- Change of base: the ohm value is physical and does not depend on the base, so set the two expressions for it equal.

## How the exam asks it

```remember
- $Z_B = V_B^2/S_B$ (kV²/MVA gives Ω); $I_B = S_B/(\sqrt3 V_B)$.
- Change of base: $Z_{new} = Z_{old}\,(S_{new}/S_{old})\,(V_{old}/V_{new})^2$.
- A transformer's pu impedance is the **same from either side**.
- One MVA base for the whole system; the kV base follows the transformer ratios zone by zone.
- 0.1 pu impedance = 10 % of rated voltage dropped at full load = short-circuit current 10 times rated.
```

**Typical GATE-style question:** *"A generator has $X = 0.2$ pu on its own 50 MVA, 11 kV rating. On a 100 MVA, 11 kV base it is…"* $0.2 \times 100/50 =$ **0.4 pu**.
