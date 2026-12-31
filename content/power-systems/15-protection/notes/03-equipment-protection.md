## Differential protection: the main idea

A healthy piece of equipment cannot store or lose current: whatever goes in at one end must come out at the other (Kirchhoff's current law). The only way the two can differ is if some current leaves through a path it should not have, which is exactly what a fault is. So compare the two ends.

```definition
**Differential (Merz–Price) protection:** compares the current **entering** a protected unit with the current **leaving** it. In health (or for a fault outside the unit) the two are equal, and the relay operating coil carries zero. For an **internal** fault, the difference flows through the operating coil and the relay trips.
```

CTs of the same ratio are placed at both ends of the unit. Their secondaries are joined so that the healthy currents circulate between the CTs, and only the difference goes through the operating coil. It is like a ticket checker who counts people entering and leaving a hall: as long as the counts match, nobody is lost inside.

```formula
$$I_{\text{operating coil}} = \frac{|I_1 - I_2|}{\text{CT ratio}}$$
```

![Merz–Price differential protection](fig:c-ps15-diff)

This is why differential protection is so selective: a fault outside the unit, however large, flows **through** both CTs and leaves the difference at zero. It needs no time grading and can trip instantly.

```example Current in the operating coil
An alternator winding has an internal high-resistance earth fault. Current at the line end is $\given{250\ \text{A}}$ and at the neutral end $\given{220\ \text{A}}$ (both in phase). CTs of ratio $\given{400/5\ \text{A}}$ are fitted at both ends. Find the operating coil current.
:::given $I_1 = 250$ A, $I_2 = 220$ A, CT 400/5
:::find operating coil current
:::idea What goes in must come out. The missing 30 A went to earth.
:::step Difference of primary currents
$250 - 220 = 30$ A
:::step Refer to the CT secondary
$30\times\dfrac{5}{400} = 0.375$ A
:::answer $\ans{0.375\ \text{A}}$ flows in the operating coil.
:::more **Counting people at the two doors of a hall:** 250 in, 220 out: 30 are missing.

**Wrong turns**
- 470: added: only for currents taken in opposite directions ✓.
- 30 A.
- 2.75 or 3.125: one side alone.

**Sides:** 3.125 and 2.75 A: difference 0.375 ✓.

**Does it trip?** Setting usually 10% of 5 A = 0.5 A: no! ✓ this high-resistance fault stays hidden: 40 A primary would be needed: likely second part.

**A through-fault of 4000 A** outside: equal in and out: zero ✓: though CT errors of 3% would make 120 A: need of bias: next example.

**Where is the relay connected?** At the electrical middle of the pilot wires ✓.

**Speed:** no grading: 20 ms ✓: "unit protection": only its own zone.

**Turn-to-turn faults:** in = out: not seen ✓: split-phase protection.
:::remember **Operating coil = (I₁ − I₂) × CT.**
```

### The percentage (biased) differential relay

Real CTs never match perfectly. During a heavy through-fault, one CT may saturate a little more than the other, and a small error current flows in the operating coil. A plain relay set sensitive enough for internal faults would then trip for an outside fault. The cure is to let the relay judge the difference **in proportion to** the through current: a 1 A error out of 100 A through current is harmless; 1 A out of 2 A is not.

So a **restraining coil** carries the average through current $\frac12(I_1 + I_2)$ and holds the relay back, while the operating coil carries $|I_1 - I_2|$. The relay operates only when the difference exceeds a set **percentage** (the bias, or slope) of the through current.

![Percentage differential characteristic](fig:c-ps15-bias)

```formula
Trip when $\quad |I_1 - I_2| > k\cdot\dfrac{|I_1 + I_2|}{2}$, $\quad k$ = bias (slope).
```

```example Through-fault or internal fault?
A biased differential relay has a slope of $\given{30\ \%}$. On the CT secondary side, case (a) a through-fault gives $\given{I_1 = 10\ \text{A}}$, $\given{I_2 = 9\ \text{A}}$ (CT error); case (b) an internal fault gives $\given{I_1 = 10\ \text{A}}$, $\given{I_2 = 2\ \text{A}}$. Decide in each case.
:::given slope 0.3; (a) 10 A and 9 A; (b) 10 A and 2 A
:::find trip or not
:::idea The larger the current passing through, the more error the CTs make. So the relay demands more difference.
:::step (a) operate $10 - 9$, restraint $(10 + 9)/2$
$1$ A against $0.3\times9.5 = 2.85$ A: no trip
:::step (b) operate $10 - 2$, restraint $(10 + 2)/2$
$8$ A against $0.3\times6 = 1.8$ A: trip
:::answer $\ans{\text{(a) stays stable, (b) trips}}$
:::more **The louder the hall, the more one must shout to be heard.**

**Wrong turns**
- Fixed 1 A setting: (a) would trip: that's why bias exists ✓.
- Restraint = sum without ½: read the definition.
- Slope as degrees: 30% = 0.3.

**(a) as percent:** 1/9.5 = 10.5%; (b) 8/6 = 133% ✓: compare with 30.

**Limit in (a):** second current 7.39 A ✓: (10 − x) = 0.3(10 + x)/2.

**Fed from both sides:** I₂ reversed: 10 + 2 = 12: trips even better ✓.

**For transformers** slope 20 to 40%: tap changer ±10%, CT mismatch ✓; and **second harmonic restraint** against inrush ✓ MCQ: inrush has 15% and more of the 2nd.

**Minimum pick-up** 0.2 A for small currents: characteristic starts flat, then slope.

**Buchholz** sees what this one misses: turn faults, slow gas.
:::remember **Trip if |I₁ − I₂| > k(I₁ + I₂)/2.**
```

```remember
- Differential protection is used for **generators, transformers, large motors and bus bars**.
- In a biased relay, bias $= \dfrac{\text{operating coil current}}{\text{restraining coil current}}$.
```

## Generator (alternator) protection

| Abnormal condition | Protection |
|---|---|
| Stator winding fault (phase or earth) | **Differential** protection |
| Unbalanced loading / unbalanced faults | **Negative sequence relay** |
| Loss of excitation (field failure) | **Offset mho relay** |
| Rotor earth fault | Rotor earth fault relay |
| Motoring (prime mover fails) | Reverse power relay |
| Over-speed, over-voltage, over-heating | dedicated relays |

**Why the negative sequence relay?** Unbalanced stator currents contain a negative-sequence part (chapter 14). Negative-sequence currents make a magnetic field rotating **backwards** at synchronous speed. The rotor turns forwards at $N_s$, so the field slips past the rotor at $N_s + N_s = 2N_s$. A field sweeping past at twice synchronous speed induces **double-frequency (100 Hz) currents** in the rotor surface and wedges. These eddy currents flow in solid steel not built to carry them, causing dangerous heating. The heat grows as $I_2^2t$, so the relay limits $I_2^2t$.

```formula
For a **line-to-line fault**: $I_1 = -I_2 = \dfrac{I_f}{\sqrt3}$, $I_0 = 0$. So $|I_2| = \dfrac{I_f}{\sqrt3}$.
```

This follows from chapter 14: in an LL fault the faulted-phase current is $I_b = (a^2 - a)I_1 = -j\sqrt3I_1$, so $|I_f| = \sqrt3|I_1| = \sqrt3|I_2|$.

```example Negative sequence relay pick-up
A negative sequence relay has a plug setting of $\given{0.2\ \text{A}}$ on a CT of ratio $\given{5:1}$. Find the smallest line-to-line fault current that operates it.
:::given setting 0.2 A, CT 5:1
:::find smallest LL fault current
:::idea First back to the primary, then from I₂ to the fault current.
:::step Primary negative-sequence current needed
$0.2\times5 = 1$ A
:::step For an LL fault $I_f = \sqrt3|I_2|$
$\sqrt3\times1 = 1.732$ A
:::answer $\ans{1.732\ \text{A}}$
:::more **An ear for only one language:** it hears just the negative sequence.

**Wrong turns**
- 1/√3 = 0.577.
- 0.2 · √3.
- 3I₂: that is LG ✓: then 3 A.

**Why √3?** I_b = a²I₁ + aI₂ with I₁ = −I₂: |a² − a| = √3 ✓.

**So this relay is most sensitive to?** For the same fault current: LL: I₂ = 0.577 I_f; LG: 0.333 I_f ✓.

**Balanced overload or three-phase fault:** not seen ✓: needs others beside it.

**Purpose:** saves the generator rotor: heat I₂² t = K (10 to 40 s) ✓: 100 Hz currents in the rotor surface.

**Example:** I₂ = 0.2 pu, K = 8: 200 s.

**Causes:** broken conductor, single-pole breaker failure, railway loads.

**Sensing:** filter of R and L or by software.
:::remember **LL: I_f = √3·I₂.**
```

**How much of the winding does an earth fault relay protect?** The voltage in a star winding grows evenly from the neutral (0) to the terminal ($V_{ph}$). So an earth fault close to the **terminal** has the full phase voltage behind it and drives a large current. A fault close to the **neutral** has only a small part of the voltage behind it. When the neutral is earthed through a resistance $R$, that small voltage drives so little current that the relay does not feel it. A piece of winding next to the neutral stays without protection.

```formula
A fault at a fraction $p$ of the winding, counted from the neutral, drives
$$I_f = \frac{p\,V_{ph}}{R}$$
The relay picks up at $I_{min}$ (primary amperes), so the **unprotected** part is $p = \dfrac{I_{min}R}{V_{ph}}$.
```

```example Unprotected part of an alternator winding
An alternator of $\given{6.6\ \text{kV}}$ has its neutral earthed through $\given{6\ \Omega}$. The earth fault relay is set to $\given{0.5\ \text{A}}$ on CTs of $\given{1000/5}$. What percentage of the winding is protected?
:::given 6.6 kV line voltage, $R = 6\ \Omega$, relay 0.5 A, CT 1000/5
:::find protected percentage
:::idea Near the neutral there is little voltage, so little current. Find the place where the current is just enough.
:::step Pick-up on the primary side
$0.5\times200 = 100$ A
:::step Voltage needed to drive it through 6 Ω
$100\times6 = 600$ V
:::step Phase voltage
$6600/\sqrt3 = 3810$ V
:::step Unprotected part
$600/3810 = 15.7\,\%$
:::answer $\ans{100 - 15.7 = 84.3\,\%\ \text{protected}}$
:::more **The first steps of a staircase are too low to be noticed.**

**Wrong turns**
- 0.5 · 6: CT forgotten: 0.08%.
- 6600 as phase: 9%.
- 15.7% given as protected ✓.

**Check as fault current:** full: 3810/6 = 635 A; pick-up 100: 15.7% ✓: shortest: I_min/I_full.

**For 90% protection:** R = 381/100 = 3.81 Ω ✓ typical backward question; or relay at 0.318 A.

**Why not R = 0?** Fault current burns the iron: core replacement: so large machines use 10 A earthing and other tricks: 100% protection with third harmonic voltage or injected 20 Hz ✓.

**Does it matter that the neutral end is blind?** Low voltage there: faults are rare, but mechanical damage occurs.

**Delta winding:** voltage to earth never below half: 50% of V_ph at the middle ✓: easier.
:::remember **Unprotected = I_min·R ÷ V_ph, counted from the neutral.** A larger R leaves more winding unprotected.
```

Engineers accept this gap because faults near the neutral are rare and weak.

**Loss of excitation:** when the field fails, the internal emf collapses. The machine keeps turning, so it runs as an induction generator and draws large reactive power from the grid instead of supplying it. Drawing reactive power means the current now leads the terminal voltage, so $V/I$ moves into the **negative reactance** region of the R–X plane. An **offset mho relay** (a mho circle shifted down along the −X axis, usually by about $X'_d/2$) waits there. The offset keeps the circle away from the origin, so ordinary faults and swings near the origin do not enter it. This is the most common relay for loss of field.

![Loss of excitation: the seen impedance slides into the offset mho circle](fig:c-ps15-lof)

## Transformer protection

| Fault | Protection |
|---|---|
| Internal winding faults (phase–phase, phase–earth) | **Percentage differential** |
| Incipient faults (slow insulation breakdown, core heating, oil level falling) | **Buchholz relay** |
| Over-current, through faults | over-current, earth fault relays |
| Over-fluxing | V/f relay |

Differential protection on a transformer is harder than on a generator, because the two ends do **not** carry equal currents even in health. Three things must be corrected.

**1. Different currents (turns ratio).** The CT ratios are chosen so that both CT secondaries give the same current at full load.

**2. The 30° phase shift.** A star-delta transformer shifts the line currents by 30°. Even with equal magnitudes, two currents 30° apart would leave a difference. Connecting the CTs on the **star** side in **delta** adds the same 30° shift, so the two secondary currents line up again.

**3. Zero-sequence current.** For an earth fault **outside** the transformer on the star side, zero-sequence current flows in the star winding but is trapped inside the delta (chapter 14), so it never appears in the delta-side lines. The star-side CTs would see it and the delta-side CTs would not: a false difference. A delta of CTs on the star side traps it again, just as the power delta does.

That is why the rule is: **CTs in delta on the star side, and in star on the delta side** (the opposite of the power winding).

```example CT ratio on a star-delta transformer
A $\given{33/11\ \text{kV}}$ delta-star transformer has CTs of ratio $\given{500/5}$ on its 33 kV (delta) side, connected in star. Find the ratio of the CTs on the 11 kV (star) side, which are connected in delta.
:::given 33/11 kV, delta–star; 33 kV CTs 500/5 in star
:::find ratio of 11 kV CTs
:::idea The CTs must undo the transformer's 30°: star side gets delta CTs. These give √3 times as much, so take √3 less.
:::step Line current on 11 kV side when 33 kV side carries 500 A: $500\times33/11$
$1500$ A
:::step Delta-connected CTs: line output $= \sqrt3\times$ CT secondary; it must equal 5 A
CT secondary $= 5/\sqrt3 = 2.887$ A
:::step Ratio
$1500 : 2.887$
:::answer $\ans{1500 : 5/\sqrt3\ \ (\approx 520:1)}$
:::more **Two witnesses who speak in different time zones (30°):** one interpreter sets both clocks right.

**Wrong turns**
- 1500/5.
- Star side in star ✓: then trips for outside earth faults: zero sequence.
- 5√3.

**Rule:** power transformer star → CTs delta; delta → CTs star ✓.

**Two purposes at once:** phase shift and removing I₀ ✓ MCQ.

**Check at half load:** 250 → 2.5 A; 750 → 750 · 2.887/1500 = 1.443 · √3 = 2.5 ✓.

**With 1 A relays:** 1500/0.577.

**Practical:** ratio 500/1 with matching transformer; digital relays: all CTs in star, the program turns the phases ✓.

**Ratio check with turns:** voltage 3 : 1, currents 1 : 3 ✓.

**Star-star:** both CT sets in delta ✓.

**On no-load switching:** only one side has current: inrush: harmonic block.
:::remember **Delta CTs: 5/√3 A.**
```

**4. Magnetising inrush.** When a transformer is switched on, the core flux cannot jump. If the switch closes near a voltage zero, the flux has to swing to about twice its normal peak (plus any flux left over from the last switch-off) to follow the voltage. The core saturates deeply, and the primary draws a huge, peaky current for a few cycles: often many times full-load current. It flows only in the primary, so the differential relay sees it as an internal fault.

![Magnetising inrush current](fig:c-ps15-inrush)

How to tell it apart: inrush peaks are **one-sided** (all on one half of the wave). A wave whose positive and negative halves are mirror images contains only odd harmonics; inrush breaks that symmetry, so it is rich in **even** harmonics, mostly the **second**. A fault current is a near-sinusoid with little second harmonic. So the relay measures the second harmonic and **blocks tripping** when it is a large share of the current (**second-harmonic restraint**).

```definition
**Buchholz relay:** a gas-operated relay fitted in the pipe between the main tank and the **conservator** of an oil-immersed transformer.
- A **slow** internal fault decomposes the oil and makes gas. The gas collects at the top of the relay, the oil level drops, the upper float tilts → **alarm**. This **anticipates** a major fault.
- A **severe** fault makes a surge of oil towards the conservator → the lower float (flap) tilts → **trip**.
```

![Buchholz relay between the tank and the conservator](fig:c-ps15-buchholz)

Why in the pipe? Gas bubbles rise, and the pipe slopes up towards the conservator, so every bubble from the tank passes through the relay on its way. And an oil surge from a big fault rushes along the same pipe.

```watchout
- Buchholz relay can be used **only** on oil-immersed transformers with a conservator (usually above about 500 kVA).
- In transformer differential protection, CTs on the star side are connected in delta and on the delta side in star, to correct the **30° phase shift** and remove zero-sequence current.
- **Magnetising inrush** current at switch-on flows only in the primary and looks like an internal fault. Relays use **second-harmonic restraint** to block tripping.
```

## Bus bar and feeder protection

- **Bus bars:** differential protection (current summation: the currents of all circuits on the bus must add to zero in health) or frame leakage.
- **Feeders and large bus bars:** distance and differential relays; radial feeders use graded overcurrent relays; translay relays are a pilot-wire form for feeders.

## How the exam asks it

```remember
- Differential protection: relay current = $I_1 - I_2$; **percentage (biased)** differential stops false trips from CT mismatch.
- Transformer: magnetising **inrush** is rich in **2nd harmonic**, used to block the trip.
- **Buchholz relay**: gas-operated, for oil-filled transformers (above about 500 kVA), detects incipient faults.
- Star-delta transformer: CTs connected **delta on the star side, star on the delta side**.
- Generator: stator earth fault, loss of excitation, negative sequence (unbalanced load), reverse power.
```

**Typical GATE-style question:** *"Harmonic restraint in transformer differential protection uses the… harmonic."* **Second.**
