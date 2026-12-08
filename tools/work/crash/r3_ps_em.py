from r3_lib import Q
PR = ("power-systems", "15-protection")
CB = ("power-systems", "16-circuit-breakers")
T3 = ("electrical-machines", "04-three-phase-transformers")
IM = ("electrical-machines", "06-induction-motor")
IC = ("electrical-machines", "07-induction-motor-control")

# ---------------- protection ----------------
Q(PR, "apgcl-2023-49", "ps15-basics", [("APGCL-2023", 49, 1.5)],
  "Two protective zones in the electrical transmission system are decided by",
  ["location of PT", "location of CT", "relay's size", "relay's sensitivity"], "B",
  """**Idea:** A relay "sees" the current measured by its current transformers; the zone it protects lies between its CTs.

**Steps:** Zone boundaries are set by the **CT locations**. Neighbouring zones are made to **overlap** around circuit breakers so no part is left unprotected.

**Trap:** PTs give voltage only; they do not mark zone boundaries.

**Also remember:** a fault in the overlap trips breakers of both zones.""")

Q(PR, "jmapgcl-2023-63", "ps15-basics", [("JMAPGCL-2023", 64, 1)],
  "The torque produced in a shaded-pole structure induction-type relay is",
  ["proportional to the square of the current", "proportional to the current", "inversely proportional to the current", "inversely proportional to the square of the current"], "A",
  """**Idea:** Both interacting fluxes come from the same coil current.

**Steps:** $T \\propto \\phi_1\\phi_2\\sin\\alpha$, and each $\\phi \\propto I$, so **$T \\propto I^2$**.

**Trap:** In an induction relay with separate voltage and current coils, $T \\propto VI$.

**Also remember:** induction-disc relays are used as IDMT overcurrent relays.""")

Q(PR, "gate-2000-1-14", "ps15-basics", [("GATE-2000", "1.14", 1)],
  "In an inverse definite minimum time (IDMT), electromagnetic type over-current relay the minimum time feature is achieved because of",
  ["saturation of the magnetic circuit", "proper mechanical design", "appropriate time delay element", "electromagnetic damping"], "A",
  """**Idea:** At high currents the relay core **saturates**, so the torque stops rising.

**Steps:** Torque stops rising → speed of the disc stops rising → operating time levels off at a **definite minimum**. **Saturation.**

**Trap:** No separate time-delay element is used.

**Also remember:** IDMT: inverse at low multiples of plug setting, definite at high ones.""")

Q(PR, "gate-2004-15", "ps15-distance", [("GATE-2004", 15, 1)],
  "The transmission line distance protection relay having the property of being inherently directional is",
  ["impedance relay", "MHO relay", "OHM relay", "reactance relay"], "B",
  """**Idea:** Look at the R–X diagram.

**Steps:** The **mho** characteristic is a circle **through the origin**: it covers only the forward direction. A plain impedance relay is a circle centred at the origin (non-directional).

**Trap:** Reactance relays need a directional element added.

**Also remember:** mho → long lines (least affected by power swings); reactance → short lines (unaffected by arc resistance).""",
  asked=["AEGCL 2023 Q37 (main relay for 90 % of line in the forward direction: mho)"])

Q(PR, "gate-1997-1-22", "ps15-distance", [("GATE-1997", "1.22", 1)],
  "Reactance relay is normally preferred for protection against",
  ["earth faults", "phase faults", "open-circuit faults", "none of these"], "A",
  """**Idea:** Earth faults often have a high **arc / tower-footing resistance**.

**Steps:** A reactance relay measures only X, so extra fault resistance does not upset its reach: best for **earth faults** (and short lines).

**Trap:** Mho relays are preferred for phase faults on long lines.

**Also remember:** fault resistance shrinks an impedance relay's apparent reach.""")

Q(PR, "gate-2020-8", "ps15-distance", [("GATE-2020", 8, 1)],
  "A lossless transmission line with 0.2 pu reactance per phase uniformly distributed along the length of the line, connecting a generator bus to a load bus, is protected up to 80 % of its length by a distance relay placed at the generator bus. The generator terminal voltage is 1 pu. There is no generation at the load bus. The threshold pu current for operation of the distance relay for a solid three phase-to-ground fault on the transmission line is closest to:",
  ["1.00", "3.61", "5.00", "6.25"], "D",
  """**Idea:** The relay reaches 80 % of 0.2 pu = 0.16 pu. A fault exactly at the reach gives the threshold.

**Steps:** $I = V/X_{reach} = 1/0.16 = $ **6.25 pu**. Faults closer than that give more current.

**Trap:** 5.00 uses the whole line (0.2 pu).

**Also remember:** a distance relay operates when $V/I < Z_{set}$.""", nature="NUMERICAL")

Q(PR, "gate-2011-19", "ps15-equipment", [("GATE-2011", 19, 1)],
  "A negative sequence relay is commonly used to protect",
  ["an alternator", "a transformer", "a transmission line", "a bus bar"], "A",
  """**Idea:** Negative-sequence currents in the stator make a field rotating **backwards**, inducing double-frequency currents in the rotor.

**Steps:** These heat the rotor surface dangerously: the relay protects **alternators** against unbalanced loading.

**Trap:** Transformers are protected by differential and Buchholz relays.

**Also remember:** permissible $I_2^2t$ is a machine constant.""", asked=["Forest Ranger 2025 Q58 (same question)"])

Q(PR, "apgcl-2023-45", "ps15-equipment", [("APGCL-2023", 45, 1.5)],
  "The plug setting of a negative sequence relay is 0.2 A. The current transformer ratio is 5:1. The minimum value of line-to-line fault current for the operation of the relay is",
  ["1 A", "$\\dfrac{1}{\\sqrt3}$ A", "1.732 A", "0.2 A"], "C",
  """**Idea:** For an LL fault, $|I_2| = \\dfrac{I_f}{\\sqrt3}$.

**Steps:** Primary negative-sequence current to operate: $0.2\\times5 = 1$ A. $I_f = \\sqrt3\\times1 = $ **1.732 A**.

**Trap:** 1 A is only the sequence current.

**Also remember:** LL fault: $I_1 = -I_2 = I_f/\\sqrt3$, $I_0 = 0$.""", nature="NUMERICAL")

Q(PR, "gate-2022-13", "ps15-equipment", [("GATE-2022", 13, 1)],
  "The most commonly used relay, for the protection of an alternator against loss of excitation, is",
  ["offset Mho relay", "over current relay", "differential relay", "Buchholz relay"], "A",
  """**Idea:** On loss of field, the machine draws reactive power and the impedance seen at its terminals moves into the **negative-X** region of the R–X plane.

**Steps:** An **offset mho** relay (circle shifted down the −X axis) detects this.

**Trap:** Differential relays see no internal fault here.

**Also remember:** Buchholz is for oil-immersed transformers only.""", asked=["APDCL 2023 Q78 (loss of excitation of a large unit: offset mho)"])

Q(PR, "gate-2010-19", "ps15-equipment", [("GATE-2010", 19, 1)],
  "The stator winding of an alternator has an internal high-resistance ground fault. The currents at the two ends of the winding are 250 A (line side, entering) and 220 A (neutral side). The winding is protected by a differential scheme with current transformers of ratio 400/5 A at both ends. The current through the operating coil is",
  ["0.1875 A", "0.3 A", "0.375 A", "0.6 A"], "C",
  """**Idea:** The operating coil carries the **difference** of the two CT secondary currents.

**Steps:** Difference $= 250 - 220 = 30$ A primary; secondary $= 30\\times\\dfrac{5}{400} = $ **0.375 A**.

**Trap:** Adding the currents or halving.

**Also remember:** percentage (biased) differential relays add restraint proportional to the through current.""", nature="NUMERICAL")

Q(PR, "aegcl-2023-36", "ps15-equipment", [("AEGCL-2023", 36, 1.5)],
  "Differential relay is used for",
  ["generators", "transformers", "motors", "All of the above"], "D",
  """**Idea:** A differential relay compares currents entering and leaving a protected unit.

**Steps:** Any unit with CTs on both sides can use it: generators, transformers, large motors, bus bars → **all of the above**.

**Trap:** It is not only for transformers.

**Also remember:** for transformers, CTs must correct for ratio and phase shift (Y–Δ).""")

Q(PR, "aephe-2024-77", "ps15-equipment", [("AEPHE-2024", 80, 1)],
  "The relay that has capability of anticipating the possible major fault in a transformer is",
  ["over-current relay", "differential relay", "Buchholz relay", "None of these"], "C",
  """**Idea:** Small internal faults slowly decompose the oil and produce **gas**.

**Steps:** The **Buchholz relay** (in the pipe to the conservator) collects this gas and gives an alarm **before** the fault grows; a big fault surges the oil and trips.

**Trap:** Differential relays act only on an actual fault current.

**Also remember:** used only on oil-immersed transformers with a conservator (above about 500 kVA).""",
  asked=["JE PHE 2025 Q79 (Buchholz protects against winding insulation failure, core heating, fall of oil level: all)"])

# ---------------- circuit breakers ----------------
Q(CB, "gate-2010-18", "ps16-ratings", [("GATE-2010", 18, 1), ("APGCL-2023", 44, 1.5)],
  "A three-phase, 33 kV oil circuit breaker is rated 1200 A, 2000 MVA, 3 s. The symmetrical breaking current is",
  ["1200 A", "3600 A", "35 kA", "104.8 kA"], "C",
  """**Idea:** Breaking capacity (MVA) $= \\sqrt3\\times V\\times I_{break}$.

**Steps:** $I = \\dfrac{2000}{\\sqrt3\\times33} = \\dfrac{2000}{57.16} = $ **35 kA**.

**Trap:** 1200 A is the normal current rating; 104.8 kA comes from wrongly dividing by the phase voltage ($33/\\sqrt3$). The making current would be $2.55\\times35 = 89.3$ kA peak.

**Also remember:** 3 s is the short-time rating (it must carry 35 kA for 3 s).""", nature="NUMERICAL",
  asked=["UTO 2025 Q36 and Forest Ranger 2025 Q62 (same question)"])

Q(CB, "jephe-2025-27", "ps16-ratings", [("JEPHE-2025", 27, 1)],
  "The normal practice to specify making current of a circuit breaker is in terms of",
  ["RMS value", "peak value", "average value", "both RMS and peak values"], "B",
  """**Idea:** A breaker closing onto a fault must withstand the **first, asymmetrical peak**.

**Steps:** Making current is given as a **peak** value: $2.55\\times$ (rms symmetrical breaking current).

**Trap:** Breaking current is given as rms.

**Also remember:** $2.55 = 1.8\\times\\sqrt2$ (doubling effect with some decay).""")

Q(CB, "aegcl-2023-40", "ps16-arc", [("AEGCL-2023", 40, 1.5)],
  "SF$_6$ gas has excellent heat transfer properties because of",
  ["its higher molecular weight", "its low gaseous viscosity", "its higher dielectric strength", "the combination of (A) and (B)"], "D",
  """**Idea:** Heat transfer by convection is good for a heavy gas that flows easily.

**Steps:** High molecular weight (146) + low viscosity → **(A) and (B) together**.

**Trap:** Dielectric strength is about insulation, not heat transfer.

**Also remember:** SF$_6$ is **electronegative**: it captures free electrons, so the arc gap recovers strength fast.""")

Q(CB, "jmapgcl-2023-34", "ps16-types", [("JMAPGCL-2023", 34, 1)],
  "Which of the following sequences is correct for operation of circuit breaker, isolator and earthing switch while opening a circuit?",
  ["Open circuit breaker → Open isolator → Close earthing switch", "Open isolator → Open circuit breaker → Close earthing switch",
   "Open earthing switch → Open isolator → Open circuit breaker", "Open circuit breaker → Close earthing switch → Open isolator"], "A",
  """**Idea:** An isolator must never break current.

**Steps:** First the **breaker** interrupts the current, then the **isolator** opens (now no current), then the **earthing switch** closes to discharge and earth the line. **(A)**.

**Trap:** Opening the isolator first would draw an arc across it.

**Also remember:** closing is the reverse: open earthing switch, close isolator, close breaker.""",
  asked=["JE PHE 2025 Q74 and JM APGCL 2023 Q18 (an isolator opens the circuit under no-load)"])

Q(CB, "gate-2003-15", "ps16-arc", [("GATE-2003", 15, 1)],
  "The interrupting time of a circuit breaker is the period between the instant of",
  ["initiation of short circuit and the arc extinction on an opening operation", "energizing of the trip circuit and the arc extinction on an opening operation",
   "initiation of short circuit and the parting of primary arc contacts", "energizing of the trip circuit and the parting of primary arc contacts"], "B",
  """**Idea:** Interrupting time = opening time + arcing time.

**Steps:** From **trip-coil energized** to **arc extinguished**. **(B)**.

**Trap:** (D) is only the opening time.

**Also remember:** modern EHV breakers interrupt in 2–3 cycles.""")

Q(CB, "gate-2006-14", "ps16-types", [("GATE-2006", 14, 1)],
  "The following circuit breaker is best suited for capacitor bank switching:",
  ["vacuum", "air blast", "SF$_6$", "oil"], "A",
  """**Idea:** Breaking capacitive current risks **restrikes** (high recovery voltage across the contacts).

**Steps:** A **vacuum** breaker recovers dielectric strength extremely fast, so it does not restrike: best for capacitor banks (medium voltage).

**Trap:** Vacuum breakers can cause current chopping with inductive loads, but capacitive switching is their strength.

**Also remember:** air-blast breakers suit EHV and frequent operation.""", status="UNVERIFIED")

Q(CB, "jmaegcl-2023-96", "ps16-types", [("JMAEGCL-2023", 96, 1)],
  "The lightning arrester acts as",
  ["surge absorber", "surge diverter", "surge coil", "none of the above"], "B",
  """**Idea:** An arrester (non-linear resistor) is an open circuit at normal voltage and conducts at high voltage.

**Steps:** It sends the surge to **earth**: a **surge diverter**. It protects the **terminal equipment** against travelling surges.

**Trap:** A surge absorber (e.g. a ferranti surge absorber) dissipates the surge energy rather than diverting it.

**Also remember:** ground (earth) wires protect the line from direct strokes.""",
  asked=["EI/PED 2024 Q85 (arrester protects terminal equipment against travelling surges)"])

Q(CB, "jmapgcl-2023-68", "ps16-types", [("JMAPGCL-2023", 68, 1)],
  "Which protective device will not operate due to overcurrent?",
  ["Fuse", "MCB", "MCCB", "ELCB"], "D",
  """**Idea:** An **earth leakage** circuit breaker senses only current leaking to earth (imbalance between phase and neutral).

**Steps:** Pure overcurrent with no leakage leaves the currents balanced → **ELCB** does not trip.

**Trap:** MCB and MCCB have thermal–magnetic overcurrent trips.

**Also remember:** RCCB = residual current device (30 mA for human protection).""",
  asked=["JM APGCL 2023 Q8 and UTO 2025 Q51 (fuse rating is in amperes)"])

# ---------------- three-phase transformers ----------------
Q(T3, "aegcl-2023-25", "em4-connections", [("AEGCL-2023", 25, 1.5)],
  "Which 3-phase connection can be used in a transformer to introduce a phase difference of 30° between its output and corresponding input line voltages?",
  ["Star-star", "Star-delta", "Delta-delta", "Delta-zigzag"], "B",
  """**Idea:** In Y–Y and Δ–Δ, line voltages on both sides are made of the same kind of quantity, so the shift is 0° (or 180°).

**Steps:** In **star–delta**, a secondary line voltage equals a phase voltage that is in phase with a primary **phase** voltage, which is 30° away from the primary **line** voltage → **30° shift**.

**Trap:** Delta–zigzag gives 0°.

**Also remember:** vector groups: Yd1 (−30°), Yd11 (+30°), Dy11 is the common distribution transformer.""")

Q(T3, "aegcl-2023-17", "em4-parallel", [("AEGCL-2023", 17, 1.5)],
  "Two 10 kV/440 V, 1-phase transformers of ratings 600 kVA and 350 kVA are connected in parallel to share a load of 800 kVA. The reactances of the transformers, referred to secondary side, are 0.0198 Ω and 0.0304 Ω, respectively (resistance negligible). The load shared by the two transformers will be respectively",
  ["484.5 kVA and 315.5 kVA", "315.5 kVA and 484.5 kVA", "533 kVA and 267 kVA", "400 kVA and 400 kVA"], "A",
  """**Idea:** Parallel transformers share load in **inverse** proportion to their impedances.

**Steps:** $S_1 = 800\\times\\dfrac{0.0304}{0.0198 + 0.0304} = 800\\times0.6056 = $ **484.5 kVA**; $S_2 = 800 - 484.5 = 315.5$ kVA.

**Trap:** Sharing in proportion to kVA ratings (B-like errors) applies only when pu impedances are equal.

**Also remember:** same ratio and polarity are a must; equal pu impedance gives load sharing by rating.""", nature="NUMERICAL")

Q(T3, "gate-2026-17", "em4-auto", [("GATE-2026", 17, 1)],
  "A 15 kVA, 1100 V/220 V, single-phase two-winding transformer is configured as a 1.32 kV/1.1 kV autotransformer. What will be the rating of the autotransformer?",
  ["60 kVA", "75 kVA", "90 kVA", "100 kVA"], "C",
  """**Idea:** The 220 V winding goes in series; it can carry its own rated current.

**Steps:** $I_{220} = 15000/220 = 68.18$ A. This is the line current on the 1.32 kV side: $S = 1320\\times68.18 = $ **90 kVA**.

**Trap:** 75 kVA uses 1100 V.

**Also remember:** shortcut: $S_{auto} = S_{2w}\\times\\dfrac{V_{high}}{V_{series}} = 15\\times\\dfrac{1320}{220} = 90$.""", nature="NUMERICAL",
  asked=["JM AEGCL 2023 Q41 (15 kVA 600/120 V → 720 V auto: 90 kVA)"])

Q(T3, "forest-2025-26", "em4-auto", [("FOREST-2025", 26, 1)],
  "A single-phase 22 kVA, 2200/220 V, 50 Hz distribution transformer is to be connected as an auto-transformer to get an output voltage of 2420 V. Its maximum kVA rating as an autotransformer is",
  ["22", "24.2", "242", "2420"], "C",
  """**Idea:** 220 V winding in series with the 2200 V winding.

**Steps:** Series winding current $= 22000/220 = 100$ A. Output $= 2420\\times100 = $ **242 kVA**.

**Trap:** 24.2 uses the 2200 V winding's current (10 A).

**Also remember:** only $22$ kVA is transformed; $220$ kVA is conducted directly.""", nature="NUMERICAL")

# ---------------- induction motor ----------------
Q(IM, "aegcl-2023-19", "em6-slip-power", [("AEGCL-2023", 19, 1.5)],
  "An induction motor having 8 poles runs at 727.5 r.p.m. If the supply frequency is 50 Hz, the e.m.f. in the rotor will have a frequency of",
  ["50 Hz", "75 Hz", "1.5 Hz", "51.5 Hz"], "C",
  """**Idea:** $f_r = sf$.

**Steps:** $N_s = 120\\times50/8 = 750$ rpm. $s = (750 - 727.5)/750 = 0.03$. $f_r = 0.03\\times50 = $ **1.5 Hz**.

**Trap:** 50 Hz is the rotor frequency only at standstill.

**Also remember:** $f_r = \\dfrac{P(N_s - N)}{120}$ directly: $8\\times22.5/120 = 1.5$.""", nature="NUMERICAL",
  asked=["AE PHE 2024 Q64 (4-pole 1440 rpm: 2 Hz)"])

Q(IM, "gate-2014-s1-11", "em6-slip-power", [("GATE-2014", "S1-Q11", 1)],
  "An 8-pole, 3-phase, 50 Hz induction motor is operating at a speed of 700 rpm. The frequency of the rotor current of the motor in Hz is",
  ["1.67", "3.33", "6.67", "50"], "B",
  """**Idea:** $f_r = sf$.

**Steps:** $N_s = 750$; $s = 50/750 = 0.0667$; $f_r = 0.0667\\times50 = $ **3.33 Hz**.

**Trap:** Using 4 poles in the synchronous speed.

**Also remember:** a slip-ring rotor shows this frequency on an ammeter needle swinging.""", nature="NUMERICAL", typ="NAT", nat=(3.3, 3.4))

Q(IM, "gate-2022-35", "em6-slip-power", [("GATE-2022", 35, 1)],
  "The frequencies of the stator and rotor currents flowing in a three-phase 8-pole induction motor are 40 Hz and 1 Hz, respectively. The motor speed, in rpm, is (round off to nearest integer)",
  ["570", "585", "600", "615"], "B",
  """**Idea:** $N_s$ from the **stator** frequency; slip from the ratio.

**Steps:** $N_s = 120\\times40/8 = 600$ rpm. $s = 1/40 = 0.025$. $N = 600\\times0.975 = $ **585 rpm**.

**Trap:** Taking 50 Hz out of habit.

**Also remember:** a VFD changes the stator frequency, so $N_s$ changes too.""", nature="NUMERICAL", typ="NAT", nat=(585, 585))

Q(IM, "gate-2017-1-8", "em6-slip-power", [("GATE-2017_1", 8, 1)],
  "A 4 pole induction machine is working as an induction generator. The generator supply frequency is 60 Hz. The rotor current frequency is 5 Hz. The mechanical speed of the rotor in RPM is",
  ["1350", "1650", "1950", "2250"], "C",
  """**Idea:** As a generator, slip is **negative**: rotor runs faster than $N_s$.

**Steps:** $N_s = 120\\times60/4 = 1800$. $|s| = 5/60$; $N = 1800(1 + 1/12) = $ **1950 rpm**.

**Trap:** 1650 is the motor case.

**Also remember:** slip ranges: motor 0–1, generator < 0, braking (plugging) 1–2.""", nature="NUMERICAL")

Q(IM, "gate-2023-15", "em6-slip-power", [("GATE-2023", 15, 1)],
  "Match the modes of induction machine operation with the ranges of slip. Modes: (a) running in generator mode, (b) running in motor mode, (c) plugging in motor mode. Slip ranges: (p) from 0.0 to 1.0, (q) from 1.0 to 2.0, (r) from −1.0 to 0.0.",
  ["a-r, b-p, c-q", "a-r, b-q, c-p", "a-p, b-r, c-q", "a-q, b-p, c-r"], "A",
  """**Idea:** $s = (N_s - N)/N_s$.

**Steps:** Generator: $N > N_s$ → $s < 0$ (r). Motor: $0 < N < N_s$ → $0 < s < 1$ (p). Plugging: rotor turns against the field, $N < 0$ → $s > 1$ (q). **a-r, b-p, c-q.**

**Trap:** Mixing up generator and plugging.

**Also remember:** plugging is the fastest way to stop the motor, but it heats the rotor heavily.""")

Q(IM, "gate-2017-2-14", "em6-rotating-field", [("GATE-2017_2", 14, 1)],
  "A 3-phase, 4-pole, 400 V, 50 Hz squirrel-cage induction motor is operating at a slip of 0.02. The speed of the rotor flux in mechanical rad/sec, sensed by a stationary observer, is closest to",
  ["1500", "1470", "157", "154"], "C",
  """**Idea:** Rotor flux moves at $sN_s$ relative to the rotor, and the rotor moves at $(1 - s)N_s$: together $N_s$.

**Steps:** $N_s = 1500$ rpm $= 1500\\times2\\pi/60 = $ **157 rad/s**.

**Trap:** 1500 is in rpm, not rad/s; 154 rad/s is the rotor speed.

**Also remember:** stator and rotor fields are always stationary with respect to each other: that is why steady torque exists.""", nature="NUMERICAL")

Q(IM, "apgcl-2023-32", "em6-rotating-field", [("APGCL-2023", 32, 1.5)],
  "The synchronous speed for the seventh space harmonic m.m.f. wave of a 3-phase, 8-pole, 50 Hz induction machine is",
  ["107.14 r.p.m. in forward direction", "107.14 r.p.m. in reverse direction", "5250 r.p.m. in forward direction", "5250 r.p.m. in reverse direction"], "A",
  """**Idea:** The $n$-th space harmonic has $n$ times the poles, so it moves at $N_s/n$. Harmonics $6k + 1$ go forward, $6k - 1$ go backward.

**Steps:** $N_s = 750$; $750/7 = $ **107.14 rpm, forward** (7 = 6 + 1).

**Trap:** The 5th harmonic would run backwards.

**Also remember:** the 7th harmonic causes **crawling** near $N_s/7$.""", nature="NUMERICAL")

Q(IM, "aegcl-2023-20", "em6-rotating-field", [("AEGCL-2023", 20, 1.5)],
  "The crawling in the induction motor is caused by",
  ["improper design of the machine", "low supply voltage", "high load", "harmonics developed in the motor"], "D",
  """**Idea:** Space harmonics (mainly the 7th) make their own small torque–speed curves.

**Steps:** The 7th-harmonic torque has a dip near $N_s/7$; the motor can get stuck running at about 1/7 of speed: **crawling**, caused by **harmonics**.

**Trap:** Cogging (refusing to start) is due to slot locking, not crawling.

**Also remember:** skewing the rotor slots reduces both.""",
  asked=["UTO 2025 Q26 (skewing reduces slot-harmonic torques)"])

Q(IM, "gate-2024-17", "em6-slip-power", [("GATE-2024", 17, 1)],
  "A three phase, 50 Hz, 6 pole induction motor runs at 960 rpm. The stator copper loss, core loss, and the rotational loss of the motor can be neglected. The percentage efficiency of the motor is",
  ["92", "94", "96", "98"], "C",
  """**Idea:** Power split: air gap power $P_g$ → rotor copper loss $sP_g$ + mechanical $(1 - s)P_g$.

**Steps:** $N_s = 1000$; $s = 0.04$. With other losses zero, $\\eta = 1 - s = $ **96 %**.

**Trap:** Using rotor speed / 1500.

**Also remember:** $P_g : P_{cu2} : P_m = 1 : s : (1 - s)$.""", nature="NUMERICAL",
  asked=["GATE 2005 Q16 (gross output / air-gap power = 1 − s)"])

Q(IM, "gate-2021-18", "em6-slip-power", [("GATE-2021", 18, 1)],
  "The power input to a 500 V, 50 Hz, 6-pole, 3-phase induction motor running at 975 RPM is 40 kW. The total stator losses are 1 kW. If the total friction and windage losses are 2.025 kW, then the efficiency is ____ %.",
  ["87.5", "90", "92.5", "95"], "B",
  """**Idea:** Follow the power flow step by step.

**Steps:** $s = 25/1000 = 0.025$. $P_g = 40 - 1 = 39$ kW. $P_m = 0.975\\times39 = 38.025$ kW. Output $= 38.025 - 2.025 = 36$ kW. $\\eta = 36/40 = $ **90 %**.

**Trap:** Forgetting the rotor copper loss ($sP_g = 0.975$ kW).

**Also remember:** friction & windage come out of mechanical power, not air-gap power.""", nature="NUMERICAL", typ="NAT", nat=(90, 90))

Q(IM, "apdcl-2023-76", "em6-slip-power", [("APDCL-2023", 76, 1.5)],
  "A squirrel-cage type, 3-phase, 50 Hz, 4-pole induction motor is running on full-load and develops a torque of 200 N m at the shaft when the rotor e.m.f. makes 150 complete cycles per minute. If the mechanical torque lost in friction and core loss is 10 N m, and the total stator loss is 1000 W, the shaft power output is",
  ["19896.75 W", "29845.13 W", "31415.93 W", "1570.80 W"], "B",
  """**Idea:** Shaft power $=$ shaft torque × speed. Find speed from rotor frequency.

**Steps:** $f_r = 150/60 = 2.5$ Hz → $s = 0.05$. $N = 1500\\times0.95 = 1425$ rpm, $\\omega = 149.2$ rad/s. $P = 200\\times149.2 = $ **29 845 W**.

**Trap:** Using $N_s$ gives 31 416 W.

**Also remember:** the lost torque and stator loss are needed only for efficiency.""", nature="NUMERICAL")

Q(IM, "gate-2020-17", "em6-slip-power", [("GATE-2020", 17, 1)],
  "A three-phase, 50 Hz, 4-pole induction motor runs at no-load with a slip of 1 %. With full load, the slip increases to 5 %. The % speed regulation of the motor (rounded off to 2 decimal places) is",
  ["4.00", "4.21", "4.04", "5.00"], "B",
  """**Idea:** Speed regulation $= \\dfrac{N_{nl} - N_{fl}}{N_{fl}}\\times100$.

**Steps:** $N_{nl} = 1485$, $N_{fl} = 1425$. $\\dfrac{60}{1425}\\times100 = $ **4.21 %**.

**Trap:** Dividing by no-load speed gives 4.04 %.

**Also remember:** regulation is always over the **full-load** value.""", nature="NUMERICAL", typ="NAT", nat=(4.2, 4.22))

Q(IM, "gate-2012-10", "em6-equivalent-torque", [("GATE-2012", 10, 1)],
  "The slip of an induction motor normally does not depend on",
  ["rotor speed", "synchronous speed", "shaft torque", "core-loss component"], "D",
  """**Idea:** $s = (N_s - N)/N_s$, and $N$ depends on the load torque.

**Steps:** Rotor speed, synchronous speed and shaft torque all set the slip. The **core-loss** branch is on the stator side; it does not change it.

**Trap:** Shaft torque does matter: more load → more slip.

**Also remember:** in the normal range, $T \\propto s$.""")

Q(IM, "gate-2013-21", "em6-equivalent-torque", [("GATE-2013", 21, 1)],
  "Leakage flux in an induction motor is",
  ["flux that leaks through the machine", "flux that links both stator and rotor windings", "flux that links none of the windings", "flux that links the stator winding or the rotor winding but not both"], "D",
  """**Idea:** Mutual flux links both windings and transfers power; leakage flux links only one.

**Steps:** **Links the stator or the rotor winding, but not both.** It shows up as $X_1$ and $X_2$ in the equivalent circuit.

**Trap:** (B) is the useful mutual flux.

**Also remember:** because of the air gap, an induction motor has more leakage than a transformer of the same rating.""",
  asked=["JM AEGCL 2023 Q45 (leakage flux more than in a transformer)"])

Q(IM, "aegcl-2023-21", "em6-equivalent-torque", [("AEGCL-2023", 21, 1.5)],
  "If two induction motors A and B are identical except that the air gap of motor A is 50 % greater than that of motor B, then",
  ["the no-load power factor of A will be better than that of B", "the no-load power factor of A will be poorer than that of B", "the core losses of A will be more than that of B", "the operating flux of A will be smaller than that of B"], "B",
  """**Idea:** A bigger air gap means more reluctance, so more magnetising current for the same flux.

**Steps:** Same voltage → same flux. More magnetising (reactive) current → **poorer no-load power factor** for A.

**Trap:** Flux is set by voltage, not by the gap.

**Also remember:** that is why IM air gaps are kept as small as mechanically possible.""")

Q(IM, "gate-2019-10", "em6-equivalent-torque", [("GATE-2019", 10, 1)],
  "The parameter of an equivalent circuit of a three-phase induction motor affected by reducing the rms value of the supply voltage at the rated frequency is",
  ["rotor resistance", "rotor leakage reactance", "magnetizing reactance", "stator resistance"], "C",
  """**Idea:** Lower $V/f$ → lower flux → less saturation of the iron.

**Steps:** Less saturation → permeability changes → **magnetizing reactance** changes. Resistances and leakage (air paths) do not.

**Trap:** Leakage reactance depends on frequency, not voltage.

**Also remember:** $X_m$ is non-linear; the others are almost constant.""")

Q(IM, "gate-2026-21", "em6-equivalent-torque", [("GATE-2026", 21, 1)],
  "Which one of the following options is correct regarding the typical double-squirrel-cage structure used in induction motors?",
  ["At starting, a larger portion of the rotor current flows in the outer cage", "At starting, a larger portion of the rotor current flows in the inner cage",
   "At rated speed, most of the rotor current flows in the outer cage", "The purpose of the double-squirrel-cage structure is to lower the effective rotor resistance at starting"], "A",
  """**Idea:** Outer cage: high R, low X. Inner cage: low R, high X (deep in iron).

**Steps:** At start $f_r = 50$ Hz, the inner cage's reactance is large → current goes to the **outer cage** (high R → high starting torque). At run $f_r$ is small → current moves to the inner, low-R cage.

**Trap:** (D) is backwards: it **raises** starting resistance.

**Also remember:** deep-bar rotors use the same skin effect.""")

Q(IM, "gate-2003-10", "em6-equivalent-torque", [("GATE-2003", 10, 1)],
  "No-load test on a 3-phase induction motor was conducted at different supply voltages and a plot of input power versus voltage was drawn. This curve was extrapolated to intersect the y-axis. This intersection point yields",
  ["Core loss", "Stator copper loss", "Stray load loss", "Friction and windage loss"], "D",
  """**Idea:** At zero voltage, core loss ($\\propto V^2$) and copper loss vanish.

**Steps:** What is left at $V = 0$ is the speed-dependent mechanical loss: **friction and windage**.

**Trap:** Core loss is the part that rises with voltage.

**Also remember:** the blocked-rotor test gives copper loss and the series parameters.""")

Q(IM, "gate-2014-s2-13", "em6-slip-power", [("GATE-2014", "S2-Q13", 1)],
  "A three-phase, 4-pole, self excited induction generator is feeding power to a load at a frequency $f_1$. If the load is partially removed, the frequency becomes $f_2$. If the speed of the generator is maintained at 1500 rpm in both the cases, then",
  ["$f_1, f_2 > 50$ Hz and $f_1 > f_2$", "$f_1 < 50$ Hz and $f_2 > 50$ Hz", "$f_1, f_2 < 50$ Hz and $f_2 > f_1$", "$f_1 > 50$ Hz and $f_2 < 50$ Hz"], "C",
  """**Idea:** A generator runs **above** synchronous speed, so its synchronous speed must be below 1500 rpm.

**Steps:** $N_s < 1500$ → $f < 50$ Hz in both cases. Less load → smaller |slip| → $N_s$ nearer 1500 → $f_2 > f_1$. **(C)**.

**Trap:** Assuming frequency is fixed by the speed alone (true only for synchronous generators).

**Also remember:** self-excitation needs capacitors and residual magnetism.""")

Q(IM, "gate-2023-16", "em6-single-phase", [("GATE-2023", 16, 1)],
  "A 10-pole, 50 Hz, 240 V, single phase induction motor runs at 540 RPM while driving rated load. The frequency of induced rotor currents due to backward field is",
  ["100 Hz", "95 Hz", "10 Hz", "5 Hz"], "B",
  """**Idea:** Slip with respect to the backward field is $2 - s$.

**Steps:** $N_s = 600$; $s = 0.1$. Backward: $(2 - 0.1)\\times50 = $ **95 Hz**.

**Trap:** 5 Hz is the forward-field frequency.

**Also remember:** double revolving field theory: two half-strength fields turning opposite ways.""", nature="NUMERICAL")

Q(IM, "gate-2022-24", "em6-single-phase", [("GATE-2022", 24, 1)],
  "The type of single-phase induction motor, expected to have the maximum power factor during steady state running condition, is",
  ["split phase (resistance start)", "shaded pole", "capacitor start", "capacitor start, capacitor run"], "D",
  """**Idea:** A capacitor kept in circuit while running supplies reactive power.

**Steps:** **Capacitor-start capacitor-run** keeps a run capacitor → best running power factor (and quieter, more efficient).

**Trap:** Capacitor-start drops its capacitor after starting.

**Also remember:** shaded-pole motors are the cheapest and least efficient.""",
  asked=["GATE 2004 Q8 and UTO 2025 Q29 (highest pf at full load: capacitor run)"])

Q(IM, "apgcl-2023-28", "em6-single-phase", [("APGCL-2023", 28, 1.5)],
  "In a single-phase induction motor, the starting torque and the efficiency as compared to a 3-phase induction motor are respectively",
  ["high, high", "low, low", "zero, low", "zero, equal"], "C",
  """**Idea:** A single winding gives a pulsating field: two equal opposite fields at standstill.

**Steps:** Net starting torque **zero** (hence an auxiliary winding). The backward field adds losses → **lower efficiency**.

**Trap:** "Low" starting torque is for the motor with its auxiliary winding.

**Also remember:** once spun either way, it keeps running that way.""")

Q(IM, "forest-2025-30", "em6-single-phase", [("FOREST-2025", 34, 1)],
  "Which of the following motors will give a relatively high starting torque?",
  ["Capacitor-run motor", "Split motor", "Capacitor-start motor", "Split-phase motor"], "C",
  """**Idea:** Starting torque $\\propto I_mI_a\\sin\\alpha$; a capacitor gives nearly 90° between the winding currents.

**Steps:** A large start capacitor → biggest phase split → **capacitor-start** motor has the highest starting torque.

**Trap:** The run capacitor is small (chosen for running), so less starting torque.

**Also remember:** split-phase (resistance start) gives only about 30° split.""")

# ---------------- induction motor control ----------------
Q(IC, "jephe-2025-51", "em7-starting", [("JEPHE-2025", 51, 1)],
  "If an induction motor is started with a DOL starter, the starting torque is 300 N m. If it is started with a star/delta starter, the starting torque is",
  ["300 N m", "600 N m", "900 N m", "100 N m"], "D",
  """**Idea:** In star, each phase gets $1/\\sqrt3$ of the voltage; torque $\\propto V^2$.

**Steps:** $T = 300/3 = $ **100 N m**. Line current also falls to 1/3.

**Trap:** Dividing by $\\sqrt3$ (173 N m).

**Also remember:** an autotransformer starter with tap $x$ gives $x^2$ of DOL torque and line current.""", nature="NUMERICAL")

Q(IC, "gate-1999-1-25", "em7-starting", [("GATE-1999", "1.25", 1)],
  "The following starting method for an induction motor is inferior in view of the poor starting torque per ampere of the line current drawn:",
  ["Direct line starting", "Auto transformer method of starting", "Series inductor method of starting", "Star-Delta method of starting"], "C",
  """**Idea:** Compare how torque and line current fall.

**Steps:** Autotransformer and star–delta: both torque and line current fall by the **same** factor ($x^2$). Series reactor: torque falls as $x^2$ but line current only as $x$ → **worst torque per ampere**.

**Trap:** DOL has the best ratio (just a high current).

**Also remember:** that is why series reactors are rarely used.""")

Q(IC, "gate-2004-9", "em7-starting", [("GATE-2004", 9, 1)],
  "The direction of rotation of a 3-phase induction motor is clockwise when it is supplied with 3-phase sinusoidal voltage having phase sequence A-B-C. For counter clockwise rotation of the motor, the phase sequence of the power supply should be",
  ["B-C-A", "C-A-B", "A-C-B", "B-C-A or C-A-B"], "C",
  """**Idea:** B-C-A and C-A-B are the **same** sequence as A-B-C (just starting elsewhere).

**Steps:** Swapping any two lines gives the reverse sequence **A-C-B** → field reverses → motor reverses.

**Trap:** (D) is still A-B-C.

**Also remember:** this is how plugging is done.""", asked=["UTO 2025 Q27 (same question)"])

Q(IC, "gate-2002-1-6", "em7-speed-control", [("GATE-2002", "1.6", 1), ("APGCL-2023", 34, 1.5)],
  "If a 400 V, 50 Hz, star connected, 3 phase squirrel cage induction motor is operated from a 400 V, 75 Hz supply, the torque that the motor can now provide while drawing rated current from the supply",
  ["reduces", "increases", "remains the same", "increases or reduces depending upon the rotor resistance"], "A",
  """**Idea:** Flux $\\propto V/f$. Torque at a given current $\\propto$ flux × current.

**Steps:** $V/f$ falls to $2/3$ → flux $2/3$ → torque at rated current **reduces** (field-weakening region).

**Trap:** Speed increases, but torque capability falls; power stays about constant.

**Also remember:** above base speed: constant power; below: constant torque (constant $V/f$).""")

Q(IC, "gate-2014-s2-25", "em7-speed-control", [("GATE-2014", "S2-Q25", 1)],
  "In a constant V/f control of induction motor, the ratio V/f is maintained constant from 0 to base frequency, where V is the voltage applied to the motor at fundamental frequency f. Which of the following statements relating to low frequency operation of the motor is TRUE?",
  ["At low frequency, the stator flux increases from its rated value.", "At low frequency, the stator flux decreases from its rated value.", "At low frequency, the motor saturates.", "At low frequency, the stator flux remains unchanged at its rated value."], "B",
  """**Idea:** The stator resistance drop $I_1R_1$ does not fall with frequency.

**Steps:** At low $V$, $I_1R_1$ is a big part of $V$, leaving less for the magnetising branch → **flux decreases**. Drives add **voltage boost** at low speed to fix this.

**Trap:** (D) is true only if $R_1 = 0$.

**Also remember:** this shows up as poor torque at very low speed.""")
