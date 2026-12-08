from r4_lib import Q
EC = ("electrical-machines", "05-energy-conversion-windings")
SG = ("electrical-machines", "08-synchronous-generator")
SM = ("electrical-machines", "09-synchronous-machines-grid")

# ---------------- energy conversion and windings ----------------
Q(EC, "apgcl-2023-33", "em5-windings", [("APGCL-2023", 33, 1.5)],
  "It is desirable to eliminate 5th harmonic voltage from the phase voltage of an alternator. The coils should be short-pitched by an electrical angle of",
  ["30°", "36°", "72°", "18°"], "B",
  """**Idea:** Pitch factor for harmonic $n$: $k_{pn} = \\cos\\dfrac{n\\alpha}{2}$, $\\alpha$ = short-pitch angle.

**Steps:** Make $\\cos\\dfrac{5\\alpha}{2} = 0$ → $\\dfrac{5\\alpha}{2} = 90^\\circ$ → **$\\alpha = 36^\\circ$** (coil span 144°).

**Trap:** 72° is $2\\times36$ (that would kill the 5th too but cut the fundamental a lot more).

**Also remember:** to kill the $n$-th harmonic: short-pitch by $180^\\circ/n$.""", nature="NUMERICAL")

Q(EC, "gate-2021-8", "em5-windings", [("GATE-2021", 8, 1)],
  "Match each constructional feature with its machine type and the problem it reduces. Features: (P) damper bars, (Q) skewed rotor slots, (R) compensating winding. Machines: (S) induction motor, (U) synchronous machine, (V) DC machine. Problems: (X) hunting, (Y) magnetic locking, (Z) armature reaction.",
  ["P-U-X, Q-S-Y, R-V-Z", "P-S-Y, Q-U-X, R-V-Z", "P-U-Z, Q-S-Y, R-V-X", "P-V-X, Q-S-Z, R-U-Y"], "A",
  """**Idea:** Recall where each feature is used.

**Steps:** Damper bars → synchronous machine → **hunting**. Skewed slots → induction motor → **magnetic locking (cogging)**. Compensating winding → DC machine → **armature reaction** (under the pole faces). **P-U-X, Q-S-Y, R-V-Z.**

**Trap:** Interpoles also help commutation in DC machines, but the compensating winding is the one in the pole faces.

**Also remember:** damper bars also help a synchronous motor **start**.""", status="UNVERIFIED")

Q(EC, "gate-2026-20", "em5-energy", [("GATE-2026", 20, 1)],
  "A certain application requires power at a frequency of 16.67 Hz, while the available grid frequency is 50 Hz. A 3-phase synchronous motor connected to the 50 Hz grid, driving a synchronous generator, is used for this application. Which one of the following combinations is a suitable choice for the number of poles in the motor and generator, respectively?",
  ["2, 6", "6, 2", "4, 4", "2, 4"], "B",
  """**Idea:** Both machines share one shaft speed: $\\dfrac{120f_m}{P_m} = \\dfrac{120f_g}{P_g}$.

**Steps:** $\\dfrac{P_g}{P_m} = \\dfrac{16.67}{50} = \\dfrac13$ → motor **6** poles (1000 rpm), generator **2** poles (1000 rpm → 16.67 Hz).

**Trap:** (A) gives 50 × 3 = 150 Hz.

**Also remember:** $f = \\dfrac{PN}{120}$ for any synchronous machine.""", nature="NUMERICAL", status="UNVERIFIED",
  asked=["JM AEGCL 2023 Q56 (6-pole alternator for 50 Hz runs at 1000 rpm)"])

# ---------------- synchronous generator ----------------
Q(SG, "apgcl-2023-35", "em8-armature-reaction", [("APGCL-2023", 35, 1.5)],
  "A synchronous generator is feeding a zero power factor (lagging) load at rated current. The armature reaction is",
  ["magnetizing", "demagnetizing", "cross-magnetizing", "ineffective"], "B",
  """**Idea:** The armature mmf's position depends on the current's phase relative to the emf.

**Steps:** ZPF **lagging** current puts the armature mmf directly **against** the field → **demagnetizing**.

**Trap:** Leading ZPF → magnetizing; unity pf → cross-magnetizing.

**Also remember:** that is why lagging loads need more field current to hold voltage.""")

Q(SG, "apgcl-2023-30", "em8-armature-reaction", [("APGCL-2023", 30, 1.5)],
  "The resultant flux density in the air gap of a synchronous generator is the lowest during",
  ["open circuit", "solid short circuit", "full load", "half load"], "B",
  """**Idea:** Short-circuit current is almost purely inductive (lagging 90°).

**Steps:** Strong **demagnetizing** armature reaction cancels most of the field flux → air-gap flux is **lowest on short circuit** (the core is unsaturated).

**Trap:** Open circuit has the full field flux.

**Also remember:** that is why the SC characteristic is a straight line.""")

Q(SG, "gate-2009-6", "em8-regulation", [("GATE-2009", 6, 1)],
  "A field excitation of 20 A in a certain alternator results in an armature current of 400 A in short circuit and a terminal voltage of 2000 V on open circuit. The magnitude of the internal voltage drop within the machine at a load current of 200 A is",
  ["1 V", "10 V", "100 V", "1000 V"], "D",
  """**Idea:** $Z_s = \\dfrac{E_{oc}}{I_{sc}}$ at the same field current.

**Steps:** $Z_s = 2000/400 = 5$ Ω. Drop $= 200\\times5 = $ **1000 V**.

**Trap:** Using the field current anywhere.

**Also remember:** this is the EMF (synchronous impedance) method — it overestimates regulation.""", nature="NUMERICAL")

Q(SG, "gate-2014-s1-13", "em8-regulation", [("GATE-2014", "S1-Q13", 1)],
  "A star connected 400 V, 50 Hz, 4 pole synchronous machine gave: open circuit test $V_{oc} = 400$ V (rms, line-to-line) at field current 2.3 A; short circuit test $I_{sc} = 10$ A (rms, phase) at field current 1.5 A. The value of per phase synchronous impedance in Ω at rated voltage is",
  ["9.8", "15.06", "23.1", "26.1"], "B",
  """**Idea:** Use the same field current for both: scale the (linear) SC current.

**Steps:** At 2.3 A, $I_{sc} = 10\\times\\dfrac{2.3}{1.5} = 15.33$ A. $Z_s = \\dfrac{400/\\sqrt3}{15.33} = \\dfrac{230.9}{15.33} = $ **15.06 Ω**.

**Trap:** Using line voltage (26.1 Ω) or not scaling $I_{sc}$ (23.1 Ω).

**Also remember:** the SC characteristic is linear, the OC one saturates.""", nature="NUMERICAL", typ="NAT", nat=(14.9, 15.2))

Q(SG, "gate-2020-7", "em8-regulation", [("GATE-2020", 7, 1)],
  "A three-phase cylindrical rotor synchronous generator has synchronous reactance $X_s$ and negligible armature resistance. Terminal voltage per phase is $V_t$ and induced emf per phase is $E_f$. P: For any three-phase balanced leading load, $V_t$ is always more than $E_f$. Q: For any three-phase balanced lagging load, $E_f$ is always more than $V_t$. Which is correct?",
  ["P is true, Q is false", "P is false, Q is true", "Both are true", "Both are false"], "B",
  """**Idea:** $E_f = V_t + jX_sI$.

**Steps:** Lagging current: $jX_sI$ adds to $V_t$ in phase-ish → $E_f > V_t$ **always** (Q true). Leading: if the lead is small (near upf), $E_f$ is still larger than $V_t$ → P is **not always** true.

**Trap:** Thinking every leading load gives negative regulation.

**Also remember:** regulation is negative only for sufficiently leading pf.""", status="UNVERIFIED")

# ---------------- synchronous machines on the grid ----------------
Q(SM, "aegcl-2023-22", "em9-v-curves", [("AEGCL-2023", 22, 1.5)],
  "What are the conditions to be satisfied for an alternator to be synchronized with an incoming supply? 1. Equal voltage 2. Equal frequency 3. Same power rating 4. Same phase sequence",
  ["1, 2 and 3", "1, 2 and 4", "2, 3 and 4", "1, 3 and 4"], "B",
  """**Idea:** At the instant of closing, the two voltages must match exactly.

**Steps:** Equal **voltage**, equal **frequency**, same **phase sequence** (and in phase at the moment). Power rating does not matter. **1, 2, 4**.

**Trap:** Machines of any size can run in parallel.

**Also remember:** checked with voltmeters, frequency meter, **synchroscope** or lamps (dark-lamp method).""", status="UNVERIFIED")

Q(SM, "aegcl-2023-23", "em9-v-curves", [("AEGCL-2023", 23, 1.5)],
  "If the excitation of a 3-phase alternator operating on infinite bus-bars is changed, then which one of the following shall alter?",
  ["Active power of the machine", "Reactive power of the machine", "Terminal voltage of the machine", "Frequency of the machine"], "B",
  """**Idea:** On an infinite bus, V and f are fixed; real power is set by the prime mover.

**Steps:** Changing the field changes only the **reactive power** (and the power factor, current, load angle).

**Trap:** Active power changes only by changing the turbine input.

**Also remember:** over-excited generator supplies VARs (lagging pf); under-excited absorbs them.""",
  asked=["GATE 2026 Q22 (raising excitation at upf: current rises, pf becomes lagging, load angle falls)"])

Q(SM, "gate-2017-2-5", "em9-v-curves", [("GATE-2017_2", 5, 1)],
  "If a synchronous motor is running at a leading power factor, its excitation induced voltage $E_f$ is",
  ["equal to terminal voltage $V_t$", "higher than the terminal voltage $V_t$", "less than terminal voltage $V_t$", "dependent upon supply voltage $V_t$"], "B",
  """**Idea:** For a motor, $E_f = V_t - jX_sI$.

**Steps:** Leading current → the $-jX_sI$ term adds → $E_f > V_t$: the motor is **over-excited**.

**Trap:** For a **generator**, leading pf goes with under-excitation.

**Also remember:** an over-excited synchronous motor on no load = synchronous condenser.""")

Q(SM, "gate-2019-11", "em9-v-curves", [("GATE-2019", 11, 1)],
  "A three-phase synchronous motor draws 200 A from the line at unity power factor at rated load. Considering the same line voltage and load, the line current at a power factor of 0.5 leading is",
  ["100 A", "200 A", "300 A", "400 A"], "D",
  """**Idea:** Same load and voltage → same real power → $I\\cos\\phi$ constant.

**Steps:** $200\\times1 = I\\times0.5$ → **I = 400 A**.

**Trap:** Unity pf gives the **minimum** current (bottom of the V-curve).

**Also remember:** V-curve: current against field current at constant load.""", nature="NUMERICAL")

Q(SM, "gate-2017-1-20", "em9-power-angle", [("GATE-2017_1", 20, 1)],
  "A three-phase, 50 Hz, star-connected cylindrical-rotor synchronous machine is running as a motor. The machine is operated from a 6.6 kV grid and draws current at unity power factor (UPF). The synchronous reactance of the motor is 30 Ω per phase. The load angle is 30°. The power delivered to the motor in kW is",
  ["419.2", "726.0", "838.3", "1452"], "C",
  """**Idea:** At upf, $V$, $IX$ and $E$ form a right triangle with $\\delta$ opposite $IX$.

**Steps:** $V_{ph} = 3810.5$ V. $IX = V\\tan30^\\circ = 2200$ V → $I = 73.33$ A. $P = 3VI = 3\\times3810.5\\times73.33 = $ **838.3 kW**.

**Trap:** Using line voltage with $3VI$.

**Also remember:** check with $P = \\dfrac{3EV}{X}\\sin\\delta$, $E = V/\\cos30^\\circ$.""", nature="NUMERICAL", typ="NAT", nat=(837, 839.5))

Q(SM, "gate-2025-35", "em9-power-angle", [("GATE-2025", 35, 1)],
  "The induced emf in a 3.3 kV, 4 pole, 3-phase star connected synchronous motor is equal and in phase with the terminal voltage at no load. On application of a mechanical load, the induced emf phasor is deflected by an angle of 2° mechanical with respect to the terminal voltage phasor. If the synchronous reactance is 2 Ω and stator resistance is negligible, then the motor armature current magnitude, in ampere, during loaded condition is closest to",
  ["33.24", "66.48", "95.25", "132.9"], "B",
  """**Idea:** Electrical angle = (P/2) × mechanical angle; current $= |V - E|/X_s$.

**Steps:** $\\delta = 2\\times2^\\circ = 4^\\circ$. $V = E = 1905.3$ V. $|V - E| = 2V\\sin(\\delta/2) = 2\\times1905.3\\times\\sin2^\\circ = 132.98$ V. $I = 132.98/2 = $ **66.48 A**.

**Trap:** Using 2° electrical gives 33.24 A.

**Also remember:** electrical degrees = (poles/2) × mechanical degrees.""", nature="NUMERICAL", typ="NAT", nat=(66.3, 66.7))

Q(SM, "aegcl-2023-24", "em9-power-angle", [("AEGCL-2023", 24, 1.5)],
  "A 3-phase, 11 kV, 5 MVA alternator has a synchronous reactance of 10 Ω per phase. Its excitation is such that the generated e.m.f. is 14 kV (line). If the alternator is connected to an infinite busbar, the maximum output at the given excitation is",
  ["5.0 MW", "8.9 MW", "15.4 MW", "46.2 MW"], "C",
  """**Idea:** $P_{max} = \\dfrac{3E_{ph}V_{ph}}{X} = \\dfrac{E_LV_L}{X}$.

**Steps:** $\\dfrac{14\\times11}{10} = $ **15.4 MW** (at $\\delta = 90^\\circ$).

**Trap:** Multiplying line values by 3 (46.2 MW).

**Also remember:** this is far above the 5 MVA rating — the limit here is only the stability limit.""", nature="NUMERICAL", status="UNVERIFIED")

Q(SM, "gate-2018-2", "em9-power-angle", [("GATE-2018", 2, 1)],
  "In a salient pole synchronous motor, the developed reluctance torque attains the maximum value when the load angle in electrical degrees is",
  ["0", "45", "60", "90"], "B",
  """**Idea:** Reluctance power $\\propto \\sin2\\delta$.

**Steps:** $\\sin2\\delta$ is maximum at $2\\delta = 90^\\circ$ → **$\\delta = 45^\\circ$**.

**Trap:** 90° is the maximum of the excitation (cylindrical) term.

**Also remember:** reluctance term $= \\dfrac{V^2}{2}\\left(\\dfrac1{X_q} - \\dfrac1{X_d}\\right)\\sin2\\delta$.""")

Q(SM, "apdcl-2023-68", "em9-power-angle", [("APDCL-2023", 68, 1.5)],
  "The angle between the rotor poles and stator poles in a synchronous motor is known as",
  ["power factor angle", "torque angle", "synchronizing angle", "angle of retardation"], "B",
  """**Idea:** Under load the rotor falls back a little behind the rotating stator field.

**Steps:** That angle is the **torque (load) angle** $\\delta$; torque $\\propto\\sin\\delta$.

**Trap:** Power factor angle is between voltage and current.

**Also remember:** if $\\delta$ exceeds 90° (cylindrical rotor), the motor pulls out of step.""")

Q(SM, "gate-2014-s3-11", "em9-v-curves", [("GATE-2014", "S3-Q11", 1)],
  "In a synchronous machine, hunting is predominantly damped by",
  ["mechanical losses in the rotor", "iron losses in the rotor", "copper losses in the stator", "copper losses in the rotor"], "D",
  """**Idea:** During hunting the rotor speed swings around synchronous speed, so the damper bars see slip.

**Steps:** Induced currents in the **damper (rotor) bars** dissipate energy → **copper losses in the rotor** damp the oscillations.

**Trap:** Stator losses hardly depend on rotor swings.

**Also remember:** hunting = rotor oscillation about the new load angle after a sudden load change.""")
