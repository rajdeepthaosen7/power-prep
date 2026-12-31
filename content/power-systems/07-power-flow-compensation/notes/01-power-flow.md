## The two questions of every line

When two parts of the grid are joined by a line, two things decide how power moves between them: the **angle** between their voltages and the **size** of their voltages. A line's reactance is far larger than its resistance, so we can treat it as a pure reactance $X$. With that one simplification, a single pair of formulas tells us how much real power flows, which way the reactive power goes, and the most the line can ever carry. These formulas come back in load flow, stability and the synchronous machine, so here we build them from a phasor diagram you can draw in the exam hall.

A good picture to hold: two pulleys joined by a springy shaft. The engine end runs slightly **ahead** of the load end, and the shaft is twisted by that angle. The twist is what carries the power across. A stiffer shaft (smaller $X$) carries the same power with less twist; twist it too far and it snaps. The angle $\delta$ between the two bus voltages plays the part of that twist.

## Power flow over a line, from the phasor diagram

Take a short lossless line of reactance $X$ between a sending bus $V_S\angle\delta$ and a receiving bus $V_R\angle0$, carrying a current $I$ that lags $V_R$ by $\phi$. Kirchhoff's voltage law says $V_S = V_R + jXI$. The drop $jXI$ is at **right angles** to $I$ (multiplying by $j$ turns a phasor through 90°).

![Phasor diagram of a lossless line: the height of V_S goes with real power, the step along V_R goes with reactive power](fig:c-ps7-phasor)

Read two lengths off this diagram.

**The height of the $V_S$ tip above the $V_R$ line.** Seen from $V_S$, it is $V_S\sin\delta$. Seen from the $jXI$ side, it is the part of $XI$ that points straight up, which is $XI\cos\phi$ (because $jXI$ is turned 90° from $I$, and $I$ is $\phi$ below $V_R$). So $V_S\sin\delta = XI\cos\phi$. Multiply both sides by $V_R/X$, and note that $V_RI\cos\phi$ is the real power received:

$$P = V_RI\cos\phi = \frac{V_SV_R}{X}\sin\delta$$

**The step along the $V_R$ line.** Seen from $V_S$, it is $V_S\cos\delta - V_R$. From the $jXI$ side, it is $XI\sin\phi$. Multiply by $V_R/X$; $V_RI\sin\phi$ is the reactive power received:

$$Q_R = V_RI\sin\phi = \frac{V_SV_R\cos\delta - V_R^2}{X}$$

```formula
Real power (same at both ends, no loss): $$\fx{P = \frac{V_SV_R}{X}\sin\delta}$$
Reactive power sent from the sending end: $$Q_S = \frac{V_S^2 - V_SV_R\cos\delta}{X}$$
Reactive power received: $$Q_R = \frac{V_SV_R\cos\delta - V_R^2}{X}$$
```

The difference $Q_S - Q_R = (V_S^2 - 2V_SV_R\cos\delta + V_R^2)/X$. The top is the cosine rule for the third side of the triangle, $|V_S - V_R|^2 = (XI)^2$, so $Q_S - Q_R = I^2X$: exactly the reactive power the line's own inductance swallows. The two formulas are consistent with each other.

## Why P follows the angle and Q follows the voltage

In normal running $\delta$ is small (say under 30°) and the two voltages are within a few per cent of each other. Then $\sin\delta \approx \delta$ and $\cos\delta \approx 1$:

$$P \approx \frac{V_SV_R}{X}\,\delta, \qquad Q_R \approx \frac{V_R(V_S - V_R)}{X}$$

So real power depends almost only on the **angle**, and reactive power almost only on the **difference in voltage size**.

```example Worked example 1: what an angle does, and what a voltage gap does
Two buses are joined by $\given{X = 0.5\ \text{pu}}$. Case (a): both voltages are 1.0 pu and $V_S$ leads by $\given{10^\circ}$. Case (b): no angle, but $V_S = \given{1.05\ \text{pu}}$ and $V_R = 1.0$ pu. Find P and $Q_R$ in each case.
:::given $X = 0.5$ pu
:::find $P$ and $Q_R$ for both cases
:::idea Angle moves P, a difference in size moves Q. They are two separate handles.
:::step (a) $\fx{P = V_SV_R\sin\delta / X}$
$1 \times 1 \times \sin10^\circ \div 0.5 = 0.347$ pu
:::step (a) $Q_R = (V_SV_R\cos\delta - V_R^2)/X$
$(0.985 - 1) \div 0.5 = -0.030$ pu
:::step (b) $\sin0^\circ = 0$
$P = 0$
:::step (b) $Q_R = (1.05 - 1) \div 0.5$
$0.10$ pu
:::answer $\ans{(a)\ P = 0.35,\ Q\ \text{only}\ 0.03;\ (b)\ P = 0,\ Q = 0.10\ \text{pu}}$
:::more **Two water towers and a pipe:** here the angle is the slope for P, the size the slope for Q.

**Wrong turns**
- δ in the calculator in radians.
- "Power flows from higher voltage to lower": active power goes from the **leading** angle, even against the voltage height.

**What if both?** 1.05 and 10°: P = 0.365; Q_R = (1.05 × 0.985 − 1)/0.5 = 0.068: about the sum of the two cases ✓: nearly independent: this is why load-flow programs separate both ("fast decoupled").

**When does it fail?** Lines with much R (low voltage): then the roles mix or even exchange.

**In the control room:** P: valve of the turbine (δ); Q: excitation and tap changers (V). "One hand on steam, one on the field."

**Sign of −0.03:** the receiving end must **give** 0.03 pu: the line's coil needs VAr from both sides.
:::remember **P ~ δ, Q ~ ΔV.**
```

![A 10° angle moves a lot of real power and almost no reactive power; a 5 % voltage gap moves reactive power and no real power](fig:c-ps7-decouple)

```remember
- **Real power** flows from the bus with the **leading angle** to the lagging one; it depends mainly on $\delta$.
- **Reactive power** flows from the bus with the **higher voltage** to the lower one; it depends mainly on $|V_S| - |V_R|$.
- So: **P–δ** and **Q–V** are coupled (basis of decoupled load flow and of frequency/voltage control).
```

This is why the grid controls them separately. Governors adjust the turbines' push, which moves the rotor angles and so the real power (and frequency). Exciters, capacitors and reactors adjust voltage sizes, which moves the reactive power.

```example Worked example 2: power between two buses
Two buses $\given{V_1 = 100\angle30^\circ\ \text{V}}$ and $\given{V_2 = 100\angle0^\circ\ \text{V}}$ are joined by $\given{j5\ \Omega}$. Find the real and reactive power supplied by bus 1.
:::given $V_1 = V_2 = 100$ V, $\delta = 30^\circ$, $X = 5$ Ω
:::find $P$ and $Q_1$
:::idea P depends on sin δ, Q on what is left of V² after the cosine part.
:::step $\fx{P = V_1V_2\sin\delta / X}$
$2000 \times 0.5 = 1000$ W
:::step $Q_1 = (V_1^2 - V_1V_2\cos\delta)/X$
$(10000 - 8660) \div 5 = 268$ VAr
:::answer $\ans{1000\ \text{W and}\ 268\ \text{VAr (sent by bus 1)}}$
:::more **The leader pays, the follower receives;** but both pay for the coil in between.

**Wrong turns**
- 2000 as the answer: sin forgotten.
- Q₁ with sin instead of cos.
- Phase or line? single phase here.

**Bus 2:** by symmetry it also gives 268 VAr; coil takes 536: check: I = |V₁ − V₂|/X = 51.76/5 = 10.35 A; I²X = 536 ✓.

**P at both ends the same:** the coil takes no P.

**With R** things change: P₁ − P₂ = I²R.

**With V₁ = 110:** P = 1100; Q₁ = (12100 − 9526)/5 = 515; Q₂ received = (9526 − 10000)/5 = −95: bus 2 still gives a bit.

**At δ = 90°:** P_max = 2000 W; Q₁ = 2000 as well: at the limit of stability the line eats as much Q as it carries P: voltage help needed.

**GATE asks** exactly this example with a pure inductance: two minutes, 2 marks.
:::remember **P = V₁V₂ sin δ/X, Q₁ = (V₁² − V₁V₂ cos δ)/X.**
```

Both voltages are equal, yet bus 1 sends 268 VAr. With equal voltages, bus 2 also sends in 268 VAr from its side; together they feed the line's own $I^2X$.

![Two buses joined by a reactance, and the power-angle curve](fig:c-ps7-two-bus)

## Maximum power transfer (steady-state stability limit)

$\sin\delta$ can never exceed 1, and it reaches 1 at $\delta = 90^\circ$. So:

```formula
$$\fx{P_{max} = \frac{V_SV_R}{X}}\ \text{at}\ \delta = 90^\circ$$
- $P_{max} \propto V^2$: halving the voltage cuts it to one quarter.
- With line resistance, the receiving-end limit is **less** than $V_SV_R/X$: $P_{R,max} = \dfrac{V_SV_R}{|Z|} - \dfrac{V_R^2R}{|Z|^2}$.
```

**Why 90° is a cliff edge.** Below 90°, if the load asks for a little more power, the angle opens a little and the line delivers it (the curve is still rising). Beyond 90°, opening the angle **lowers** the power, so the machines speed apart even more and lose step. That is why lines are run well below 90°, often at 30° or less, keeping a margin for disturbances. (The shaft picture: twist it past the point of strongest grip and it starts to slip.)

**Where the resistance version comes from.** With $Z = R + jX = |Z|\angle\theta$, the received complex power works out to $S_R = \frac{V_SV_R}{|Z|}\angle(\theta - \delta) - \frac{V_R^2}{|Z|}\angle\theta$. Its real part, $\frac{V_SV_R}{|Z|}\cos(\theta - \delta) - \frac{V_R^2}{|Z|}\cos\theta$, is largest when $\delta = \theta$, giving $\frac{V_SV_R}{|Z|} - \frac{V_R^2}{|Z|}\cdot\frac{R}{|Z|}$. The second term is what the resistance burns, so the limit is lower, and it occurs a little before 90°.

**Is less X always better? Only while R is small.** Take a line with a fixed resistance $R$ and equal voltages $V$ at both ends, and imagine that we can choose $X$. A big $X$ holds the power back. But a very small $X$ does not help either: then a large current flows, and $R$ burns most of what it carries. In between there is a best value. With $V_S = V_R = V$ the limit is

$$P_{R,max} = \frac{V^2}{|Z|} - \frac{V^2R}{|Z|^2}$$

Set the slope with $|Z|$ to zero: $-\frac{1}{|Z|^2} + \frac{2R}{|Z|^3} = 0$, so $|Z| = 2R$. The impedance triangle with $|Z| = 2R$ is the 60° one, so $X = \sqrt{(2R)^2 - R^2} = \sqrt3R$.

```formula
With $R$ fixed and equal voltages at both ends, the most power goes over when
$$|Z| = 2R, \quad\text{that is}\quad \fx{X = \sqrt3\,R}$$
```

Try it with $V = 1$, $R = 1$: $X = 1$ gives 0.207, $X = 1.73$ gives **0.25**, $X = 2$ gives 0.247. Real EHV lines have $X$ about ten times $R$, far above this best value, so for them cutting $X$ always helps. APSC has asked this result three times.

```example Worked example 3: effect of voltage
An 800 kV line can transfer at most $\given{P}$. It is run at $\given{400\ \text{kV}}$ with the same reactance. Find the new maximum.
:::given voltage halved, same $X$
:::find new $P_{max}$
:::idea Two voltages, both halved.
:::step $P_{max} \propto V^2$: ratio $(400/800)^2$
$0.25$
:::answer $\ans{0.25P}$
:::more **Two factors, each halved.**

**Wrong turns**
- 0.5.
- 0.0625: fourth power.
- "X changes with voltage": not in ohms.

**In per unit:** on the 800 kV base V = 0.5 at both ends: 0.25 ✓.

**At the same power as before** (say P/8): sin δ was 0.125, is now 0.5: 7.2° → 30°: the reserve to 90° shrinks.

**How to get the lost power back?** Series compensation of 75%: X/4: too much: resonance danger; so only partly.

**The same idea elsewhere:** torque of an induction motor ∝ V²: at 80% voltage 64%; heat of a heater ∝ V²; reactive power of capacitors ∝ V²: "square with voltage" appears in half of electrical engineering: only the current-limited things go straight.

**With both 5% low:** 0.9025: a heavily loaded grid loses 10% of its limit just when it needs it.
:::remember **¼.**
```

## Ways to raise power transfer

Each of these is just a way to make $V_SV_R/X$ bigger.

```example Worked example 4: what series compensation buys
A $\given{400\ \text{kV}}$ line has $\given{X = 100\ \Omega}$ and carries $\given{800\ \text{MW}}$. Find the maximum power and the operating angle, before and after adding series capacitors that cancel $\given{40\ \%}$ of $X$.
:::given $V_S = V_R = 400$ kV, $X = 100$ Ω, $P = 800$ MW
:::find $P_{max}$ and $\delta$ both ways
:::idea The series capacitor takes away part of X. So the ceiling rises and the angle shrinks.
:::step $\fx{P_{max} = V^2/X}$ before
$400^2 \div 100 = 1600$ MW
:::step $\sin\delta = P / P_{max}$
$800 \div 1600 = 0.5$, $\delta = 30^\circ$
:::step After: $X = 100 - 40 = 60$ Ω
$P_{max} = 400^2 \div 60 = 2667$ MW
:::step New angle
$\sin\delta = 800 \div 2667 = 0.3$, $\delta = 17.5^\circ$
:::answer $\ans{P_{max}\ 1600 \to 2667\ \text{MW};\ \delta\ 30^\circ \to 17.5^\circ}$
:::more **Cutting a corner of a long road:** the same car now needs less of a slope.

**Wrong turns**
- 1600 × 1.4 = 2240: divide by 0.6.
- X = 140.
- δ falls in proportion: 18°: nearly, but it is sin.

**Reserve before instability:** (P_max − P)/P_max: 50% → 70%. Or in margin: 800 → 1867 MW.

**Why not 100%?** P_max infinite on paper, but the line would react wildly, resonance with the generator shaft (sub-synchronous resonance broke a shaft at Mohave in 1970), high voltage on the capacitor at faults. Usual 25 to 70%.

**Thyristor-controlled (TCSC):** changes X within milliseconds: damps swings: Raipur-Rourkela, Kanpur-Ballabhgarh in India.

**Or a second line in parallel:** X = 50: 3200 MW: more, but dear.

**Reactive balance:** the capacitor makes Q ∝ I²: helps itself: more load, more help: unlike the shunt capacitor.
:::remember **P_max = V²/(X_L − X_C).**
```

![Series compensation lifts the whole power-angle curve: the same 800 MW needs a much smaller angle](fig:c-ps7-pmax-comp)

The same 800 MW now flows with a much smaller twist, so there is more room before the 90° edge. That margin is what "better stability" means.

```remember
- Raise the **voltage** (most effective, $\propto V^2$).
- Reduce **X**: series capacitors, bundled conductors, parallel lines.
- Hold voltages up with shunt compensation (SVC, STATCOM, synchronous condensers), so that $V_S$ and $V_R$ stay near rated even at high load.
- HVDC for very long distances (no angle limit at all).
```

## The reason behind each result

- **$P = V_SV_R\sin\delta/X$:** the height of the $V_S$ tip, read two ways, is $V_S\sin\delta = XI\cos\phi$.
- **$Q_R = (V_SV_R\cos\delta - V_R^2)/X$:** the step along $V_R$ is $V_S\cos\delta - V_R = XI\sin\phi$.
- **$Q_S - Q_R = I^2X$:** the line's inductance absorbs reactive power.
- **P follows δ, Q follows V:** small-angle forms $P \approx V^2\delta/X$, $Q \approx V\Delta V/X$.
- **Limit at 90°:** $\sin\delta$ peaks there; beyond it more angle gives less power.
- **$P_{max} \propto V^2/X$:** so raise V or cut X.

## How the exam asks it

```remember
- $P = \dfrac{V_SV_R}{X}\sin\delta$; maximum at $\delta = 90°$.
- P follows the **angle**; Q follows the **voltage magnitude** difference.
- $P_{max} \propto V^2$ and $\propto 1/X$.
- Raise the limit: higher voltage, series capacitors, parallel lines, bundling.
```

```watchout
$\sin\delta$ needs the angle **between** the two voltages. If a question gives $V_1\angle40^\circ$ and $V_2\angle15^\circ$, use $\delta = 25^\circ$.
```

**Typical GATE-style question:** *"In a power system, real power flows from…"* **The bus with the leading voltage angle to the bus with the lagging angle**, whatever the voltage magnitudes.
