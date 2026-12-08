from r4_lib import Q
AC = ("power-electronics", "06-ac-controllers-svc")
DR = ("power-electronics", "07-drives")
AP = ("electric-circuits", "08-ac-power")
TP = ("electric-circuits", "11-three-phase")

# ---------------- AC voltage controllers ----------------
Q(AC, "gate-2008-17", "pe6-ac-controllers", [("GATE-2008", 17, 1)],
  "In a single phase AC voltage controller (two antiparallel thyristors) feeding a load of $(50 + j50)$ Ω, for what range of triggering angle α is the output voltage not controllable?",
  ["0° < α < 45°", "45° < α < 135°", "90° < α < 180°", "135° < α < 180°"], "A",
  """**Idea:** With an R–L load, current lags by $\\phi$; firing before $\\phi$ just gives full sine-wave conduction.

**Steps:** $\\phi = \\tan^{-1}(50/50) = 45^\\circ$. For **α < 45°** the output stays the full sine: no control.

**Trap:** Thinking control starts at α = 0 as with a resistive load.

**Also remember:** control range for R–L load: $\\phi \\le \\alpha \\le 180^\\circ$.""", nature="NUMERICAL")

Q(AC, "gate-2024-28", "pe6-ac-controllers", [("GATE-2024", 28, 1)],
  "A single-phase triac based AC voltage controller feeds a series RL load. The input AC supply is 230 V, 50 Hz. The values of R and L are 10 Ω and 18.37 mH, respectively. The minimum triggering angle of the triac to obtain controllable output voltage is",
  ["15°", "30°", "45°", "60°"], "B",
  """**Idea:** Minimum controllable α = load angle $\\phi$.

**Steps:** $X_L = 314.16\\times0.01837 = 5.77$ Ω. $\\phi = \\tan^{-1}(5.77/10) = $ **30°**.

**Trap:** Using $\\cos^{-1}$ of something.

**Also remember:** $\\tan30^\\circ = 0.577$.""", nature="NUMERICAL")

# ---------------- drives ----------------
Q(DR, "apgcl-2023-94", "pe7-dynamics", [("APGCL-2023", 94, 1.5)],
  "An electric motor, developing a starting torque of 15 N-m, starts with a load torque of 7 N-m on its shaft. If the acceleration at start is 2 rad/s², the moment of inertia of the system must be (neglecting friction)",
  ["2 kg-m²", "3.5 kg-m²", "4 kg-m²", "7.5 kg-m²"], "C",
  """**Idea:** $T_m - T_L = J\\dfrac{d\\omega}{dt}$.

**Steps:** $J = \\dfrac{15 - 7}{2} = $ **4 kg-m²**.

**Trap:** Using motor torque alone (7.5).

**Also remember:** $T_m > T_L$ → accelerates; $T_m < T_L$ → decelerates.""", nature="NUMERICAL", status="UNVERIFIED")

# ---------------- AC power ----------------
Q(AP, "gate-2012-16", "ec8-power", [("GATE-2012", 16, 1), ("APGCL-2023", 7, 1.5)],
  "The average power delivered to an impedance $(4 - j3)$ Ω by a current $5\\cos(100\\pi t + 100)$ A is",
  ["44.2 W", "50 W", "62.5 W", "125 W"], "B",
  """**Idea:** Only the resistance absorbs average power: $P = I_{rms}^2R$.

**Steps:** $I_{rms} = 5/\\sqrt2$ → $P = \\dfrac{25}{2}\\times4 = $ **50 W**.

**Trap:** Using $|Z| = 5$ Ω (62.5 W) or the peak current (100 W).

**Also remember:** the phase 100 of the current does not matter.""", nature="NUMERICAL")

Q(AP, "aegcl-2023-86", "ec8-power", [("AEGCL-2023", 86, 1.5)],
  "In a single-phase circuit, $v(t) = 120\\sin(314t + 45^\\circ)$ V and $i(t) = 10\\sin(314t - 10^\\circ)$ A. The average power absorbed by the circuit is",
  ["1200 W", "983 W", "688 W", "344 W"], "D",
  """**Idea:** $P = \\dfrac{V_mI_m}{2}\\cos\\phi$.

**Steps:** $\\phi = 45 - (-10) = 55^\\circ$. $P = 600\\times\\cos55^\\circ = 600\\times0.574 = $ **344 W**.

**Trap:** Forgetting the ½ (688 W).

**Also remember:** reactive power $= 600\\sin55^\\circ = 491$ VAR (lagging).""", nature="NUMERICAL")

Q(AP, "apdcl-2023-38", "ec8-power", [("APDCL-2023", 38, 1.5)],
  "A circuit delivers energy at the rate of 30 W and 30 VAR (lag) at 230 V, 50 Hz. The power factor of the circuit is",
  ["unity", "zero", "0.707 (leading)", "0.707 (lagging)"], "D",
  """**Idea:** $\\cos\\phi = \\dfrac{P}{\\sqrt{P^2 + Q^2}}$.

**Steps:** $\\dfrac{30}{\\sqrt{1800}} = 0.707$, and VAR lag → **0.707 lagging**.

**Trap:** The 230 V is not needed.

**Also remember:** P = Q ↔ 45°.""", nature="NUMERICAL")

Q(AP, "gate-2013-8", "ec8-power", [("GATE-2013", 8, 1)],
  "A single-phase load is supplied by a single-phase voltage source. If the current flowing from the load to the source is $10\\angle-150^\\circ$ A and if the voltage at the load terminals is $100\\angle60^\\circ$ V, then the",
  ["load absorbs real power and delivers reactive power", "load absorbs real power and absorbs reactive power", "load delivers real power and delivers reactive power", "load delivers real power and absorbs reactive power"], "B",
  """**Idea:** Use the current **into** the load: $S = VI^*$.

**Steps:** Into the load: $10\\angle(-150 + 180) = 10\\angle30^\\circ$. $S = 100\\angle60\\times10\\angle-30 = 1000\\angle30^\\circ$ → $P > 0$, $Q > 0$: **absorbs both**.

**Trap:** Using the given current direction without reversing it.

**Also remember:** absorbed $Q > 0$ means an inductive load.""")

Q(AP, "aegcl-2023-85", "ec8-power", [("AEGCL-2023", 85, 1.5)],
  "A 230 V source supplies power to two loads connected in parallel. The first load draws 10 kW at 0.8 leading power factor and the second load draws 10 kVA at 0.8 lagging power factor. The complex power delivered by the source is",
  ["18 − j1.5 kVA", "18 + j1.5 kVA", "20 + j0 kVA", "18 − j13.5 kVA"], "A",
  """**Idea:** Add P's and Q's separately (leading Q negative).

**Steps:** Load 1: 10 kW, $Q = -10\\tan36.87^\\circ = -7.5$ kVAR. Load 2: $8 + j6$. Total **18 − j1.5 kVA** (net leading).

**Trap:** Treating 10 kW and 10 kVA alike.

**Also remember:** apparent powers do not add arithmetically.""", nature="NUMERICAL", status="UNVERIFIED")

# ---------------- three-phase ----------------
Q(TP, "gate-2014-s3-6", "ec11-balanced", [("GATE-2014", "S3-Q6", 1)],
  "The line A to neutral voltage is $10\\angle15^\\circ$ V for a balanced three phase star-connected load with phase sequence ABC. The voltage of line B with respect to line C is given by",
  ["$10\\sqrt3\\angle105^\\circ$ V", "$10\\angle105^\\circ$ V", "$10\\sqrt3\\angle-75^\\circ$ V", "$-10\\sqrt3\\angle90^\\circ$ V"], "C",
  """**Idea:** $V_{AB} = \\sqrt3V_{AN}\\angle+30^\\circ$; $V_{BC}$ lags $V_{AB}$ by 120°.

**Steps:** $V_{AB} = 10\\sqrt3\\angle45^\\circ$. $V_{BC} = 10\\sqrt3\\angle(45 - 120) = $ **$10\\sqrt3\\angle-75^\\circ$**.

**Trap:** Forgetting $\\sqrt3$ or the 30° shift.

**Also remember:** for ACB sequence, line voltages lag phase voltages by 30°.""", nature="NUMERICAL")

Q(TP, "apdcl-2023-45", "ec11-balanced", [("APDCL-2023", 45, 1.5)],
  "A balanced star-connected load of $10\\angle36.87^\\circ$ Ω per phase is connected to a balanced 3-phase, 400 V supply. The line current of the load is",
  ["20 A", "23.1 A", "40 A", "69.3 A"], "B",
  """**Idea:** Star: phase voltage $= V_L/\\sqrt3$, line current = phase current.

**Steps:** $V_{ph} = 230.9$ V. $I = 230.9/10 = $ **23.1 A**.

**Trap:** Using 400 V across each phase (40 A, the delta case).

**Also remember:** in delta, $I_L = \\sqrt3I_{ph}$.""", nature="NUMERICAL", status="UNVERIFIED")

Q(TP, "gate-2017-1-9", "ec11-unbalanced", [("GATE-2017_1", 9, 1)],
  "A source is supplying a load through a 2-phase, 3-wire transmission system. Phase a: $v_a = 220\\sin(100\\pi t)$ V, $i_a = 10\\sin(100\\pi t)$ A. Phase b: $v_b = 220\\cos(100\\pi t)$ V, $i_b = 10\\cos(100\\pi t)$ A. The total instantaneous power flowing from the source to the load is",
  ["2200 W", "$2200\\sin^2(100\\pi t)$ W", "4400 W", "$2200\\sin(100\\pi t)\\cos(100\\pi t)$ W"], "A",
  """**Idea:** $p = v_ai_a + v_bi_b$.

**Steps:** $2200\\sin^2 + 2200\\cos^2 = $ **2200 W** (constant).

**Trap:** Looking at one phase only — it pulsates.

**Also remember:** balanced polyphase systems deliver **constant** instantaneous power (smooth torque for motors).""", status="UNVERIFIED")

Q(AC, "apdcl-2023-26", "pe6-svc", [("APDCL-2023", 26, 1.5)],
  "The most accurate and versatile method of achieving power factor improvement by reactive power compensation is by using, in parallel,",
  ["thyristor-controlled reactor (TCR) and a fixed capacitor", "TCR and a capacitor bank", "TCR bank and a thyristor-switched capacitor (TSC) bank", "fixed reactor and fixed capacitor"], "C",
  """**Idea:** A TCR gives smooth control of **absorbed** VARs; a TSC adds capacitive VARs in steps, quickly and without transients.

**Steps:** **TCR + TSC** covers the whole range, smoothly, with low losses at light compensation → most versatile.

**Trap:** FC–TCR works but the fixed capacitor wastes reactor current (losses) at low output.

**Also remember:** STATCOM (VSC based) is the modern alternative.""", status="UNVERIFIED")

Q(AC, "jmapgcl-2023-76", "pe6-ac-controllers", [("JMAPGCL-2023", 76, 1)],
  "Which semiconductor device behaves like two SCRs?",
  ["TRIAC", "MOSFET", "JFET", "UJT"], "A",
  """**Idea:** A TRIAC conducts in **both** directions and can be triggered in either half-cycle.

**Steps:** Equivalent to **two SCRs in anti-parallel** with one gate: **TRIAC**.

**Trap:** UJT is a trigger device, not a power switch.

**Also remember:** TRIACs are used in fan regulators and light dimmers (AC voltage controllers).""")

Q(DR, "apdcl-2023-21", "pe7-dc-drives", [("APDCL-2023", 21, 1.5)],
  "A four-quadrant operation (of a DC drive fed from AC) requires",
  ["two fully controlled converters in series", "two fully controlled converters connected back-to-back", "two fully controlled converters connected in parallel", "two half-controlled converters connected back-to-back"], "B",
  """**Idea:** One full converter gives both voltage polarities but only one current direction (quadrants I and IV).

**Steps:** Two full converters **back-to-back** (a **dual converter**) give both current directions too → all four quadrants.

**Trap:** Half-controlled (semi) converters cannot invert at all.

**Also remember:** quadrants: I forward motoring, II forward braking (regenerative), III reverse motoring, IV reverse braking.""")

Q(DR, "apdcl-2023-75", "pe7-dc-drives", [("APDCL-2023", 75, 1.5)],
  "The reversal of supply to a running motor (so that it tries to run in the reverse direction) used as a method of electric braking is called",
  ["regenerative braking", "dynamic or rheostatic braking", "plugging or counter-current braking", "inductive braking"], "C",
  """**Idea:** Reverse the supply connections while the motor is running.

**Steps:** The motor now produces torque against its rotation → **plugging (counter-current braking)**. Must cut supply at zero speed.

**Trap:** Dynamic braking disconnects the supply and dissipates energy in a resistor.

**Also remember:** regenerative braking returns energy to the supply (needs back emf > supply voltage).""")

Q(TP, "aegcl-2023-58", "ec11-balanced", [("AEGCL-2023", 58, 1.5)],
  "In a balanced 3-phase system, power is measured by the two-wattmeter method. The ratio of wattmeter readings is 2 : 1. The power factor of the system is",
  ["unity", "0.866 lagging", "0.707 lagging", "0.5 lagging"], "B",
  """**Idea:** $\\tan\\phi = \\sqrt3\\dfrac{W_1 - W_2}{W_1 + W_2}$.

**Steps:** $\\sqrt3\\times\\dfrac{1}{3} = 0.577$ → $\\phi = 30^\\circ$ → pf **0.866**.

**Trap:** Ratio 2:1 is not 0.5 pf (that is when one reads zero).

**Also remember:** equal readings → upf; one zero → 0.5 pf; one negative → pf < 0.5.""", nature="NUMERICAL",
  asked=["Forest Ranger 2025 Q18 (one wattmeter reads half the other)"])

Q(TP, "eiped-2024-38", "ec11-balanced", [("EIPED-2024", 38, 1)],
  "An alternator is delivering power to a balanced star-connected load at unity power factor. The phase angle between the line voltage and the line current is",
  ["90°", "60°", "0°", "30°"], "D",
  """**Idea:** At upf the line (= phase) current is in phase with the **phase** voltage.

**Steps:** Line voltage is 30° away from phase voltage → **30°** from the line current.

**Trap:** Thinking upf makes every voltage in phase with the current.

**Also remember:** that is why each wattmeter in the two-wattmeter method sees $\\cos(30^\\circ \\pm \\phi)$.""", status="UNVERIFIED")
