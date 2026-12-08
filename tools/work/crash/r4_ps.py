from r4_lib import Q
LP = ("power-systems", "05-line-parameters")
PF = ("power-systems", "07-power-flow-compensation")
PU = ("power-systems", "08-per-unit")
ST = ("power-systems", "12-stability")

# ---------------- line parameters ----------------
Q(LP, "apgcl-2023-98", "ps5-inductance", [("APGCL-2023", 98, 1.5)],
  "The conductors of a 10 km long, single-phase, two-wire line are separated by a distance of 1.5 m. The diameter of each conductor is 1 cm. If the conductors are of copper, the inductance of the circuit is",
  ["50.0 mH", "45.3 mH", "23.8 mH", "12.4 mH"], "C",
  """**Idea:** Loop inductance of a two-wire line: $L = 4\\times10^{-7}\\ln\\dfrac{D}{r'}$ H/m, with $r' = 0.7788r$.

**Steps:** $r = 0.5$ cm → $r' = 0.389$ cm. $\\ln(150/0.389) = \\ln385.6 = 5.955$. $L = 4\\times10^{-7}\\times5.955\\times10^4 = $ **23.8 mH**.

**Trap:** Using the plain radius $r$ instead of $r'$; one conductor alone gives only half (11.9 mH).

**Also remember:** per conductor $L = 2\\times10^{-7}\\ln(D/r')$ H/m.""", nature="NUMERICAL")

Q(LP, "gate-2022-14", "ps5-gmd", [("GATE-2022", 14, 1)],
  "The geometric mean radius of a conductor, having four equal strands with each strand of radius $r$ (strands touching, centres on the corners of a square), is",
  ["$4r$", "$1.414r$", "$2r$", "$1.723r$"], "D",
  """**Idea:** GMR $= \\sqrt[16]{\\prod D_{ij}}$ over all 16 pairs (including each strand with itself, $r' = 0.7788r$).

**Steps:** For each strand: $r'$, two neighbours at $2r$, one diagonal at $2\\sqrt2r$. GMR $= (0.7788r\\times2r\\times2r\\times2\\sqrt2r)^{1/4} = (8.81r^4)^{1/4} = $ **1.723r**.

**Trap:** Using $r$ instead of $0.7788r$ for the self term.

**Also remember:** seven-strand conductor: GMR $= 2.177r$.""", nature="NUMERICAL",
  asked=["Forest Ranger 2025 Q52 (seven identical strands: self-GMD 2.177r)"])

Q(LP, "aephe-2024-97", "ps5-gmd", [("AEPHE-2024", 97, 1)],
  "The term 'self-GMD' is used to calculate",
  ["capacitance", "inductance", "both capacitance and inductance", "resistance"], "B",
  """**Idea:** Self-GMD (GMR) includes the **internal flux** linkage of the conductor ($r' = 0.7788r$).

**Steps:** Internal flux matters only for **inductance**. For capacitance the electric field is outside the conductor, so the actual radius $r$ is used.

**Trap:** Mutual GMD is used for both.

**Also remember:** bundled conductors reduce inductance and raise capacitance.""")

Q(LP, "uto-2025-30", "ps5-inductance", [("UTO-2025", 30, 1)],
  "The inductance of a power transmission line increases with",
  ["decrease in line length", "increase in diameter of the conductor", "increase in spacing between the conductors", "increase in load current"], "C",
  """**Idea:** $L \\propto \\ln\\dfrac{D}{r'}$ (per unit length) × length.

**Steps:** Larger spacing $D$ → larger $L$ **(C)**. Larger diameter → smaller $L$; shorter line → smaller $L$; current does not change $L$.

**Trap:** Capacitance behaves the opposite way: it falls with spacing.

**Also remember:** $L\\times C = \\mu\\varepsilon = 1/v^2$ for a lossless line.""", status="UNVERIFIED")

# ---------------- per-unit ----------------
Q(PU, "gate-2014-s2-15", "ps8-per-unit", [("GATE-2014", "S2-Q15", 1)],
  "A three phase star-connected load is drawing power at a voltage of 0.9 pu and 0.8 power factor lagging. The three phase base power and base current are 100 MVA and 437.38 A respectively. The line-to-line load voltage in kV is",
  ["106.9", "118.8", "132.0", "146.7"], "B",
  """**Idea:** $V_{base,LL} = \\dfrac{S_{base}}{\\sqrt3I_{base}}$.

**Steps:** $\\dfrac{100\\times10^6}{\\sqrt3\\times437.38} = 132$ kV. Load: $0.9\\times132 = $ **118.8 kV**.

**Trap:** The power factor is not needed.

**Also remember:** pu voltage is the same for line and phase values.""", nature="NUMERICAL", typ="NAT", nat=(118, 119.5))

Q(PU, "aegcl-2023-43", "ps8-per-unit", [("AEGCL-2023", 43, 1.5)],
  "$Z_{pu,old}$ is the per unit impedance on the power base $S_{old}$ and voltage base $V_{old}$. What would be the per unit impedance on the new power base $S_{new}$ and voltage base $V_{new}$?",
  ["$Z_{pu,old}\\left(\\dfrac{S_{old}}{S_{new}}\\right)\\left(\\dfrac{V_{new}}{V_{old}}\\right)^2$", "$Z_{pu,old}\\left(\\dfrac{S_{new}}{S_{old}}\\right)\\left(\\dfrac{V_{old}}{V_{new}}\\right)^2$",
   "$Z_{pu,old}\\left(\\dfrac{S_{new}}{S_{old}}\\right)^2\\left(\\dfrac{V_{old}}{V_{new}}\\right)$", "$Z_{pu,old}\\left(\\dfrac{S_{new}}{S_{old}}\\right)\\left(\\dfrac{V_{new}}{V_{old}}\\right)^2$"], "B",
  """**Idea:** $Z_{pu} = \\dfrac{Z_\\Omega}{Z_{base}} = Z_\\Omega\\dfrac{S_{base}}{V_{base}^2}$: proportional to $S$, inversely to $V^2$.

**Steps:** $Z_{new} = Z_{old}\\dfrac{S_{new}}{S_{old}}\\left(\\dfrac{V_{old}}{V_{new}}\\right)^2$ **(B)**.

**Trap:** Flipping either ratio.

**Also remember:** check: doubling the MVA base doubles the pu impedance.""", status="UNVERIFIED")

Q(PU, "aephe-2024-81", "ps8-per-unit", [("AEPHE-2024", 81, 1)],
  "The per unit impedance of a circuit element is 0.30. If the base kV and the base MVA are halved, then the new value of the per unit impedance will be",
  ["0.075", "0.15", "0.30", "0.60"], "D",
  """**Idea:** $Z_{pu} \\propto \\dfrac{S_{base}}{V_{base}^2}$.

**Steps:** $\\dfrac{1/2}{(1/2)^2} = 2$ → $0.30\\times2 = $ **0.60**.

**Trap:** Halving both and thinking they cancel.

**Also remember:** pu impedance of a transformer is the same on both sides.""", nature="NUMERICAL", status="UNVERIFIED")

# ---------------- power flow and compensation ----------------
Q(PF, "gate-2010-17", "ps7-power-flow", [("GATE-2010", 17, 1), ("APGCL-2023", 48, 1.5)],
  "Consider two buses connected by an impedance of $(0 + j5)$ Ω. The bus 1 voltage is $100\\angle30^\\circ$ V, and bus 2 voltage is $100\\angle0^\\circ$ V. The real and reactive power supplied by bus 1, respectively, are",
  ["1000 W, 268 VAr", "−1000 W, −134 VAr", "276.9 W, −56.7 VAr", "−276.9 W, 56.7 VAr"], "A",
  """**Idea:** For a pure reactance: $P = \\dfrac{V_1V_2}{X}\\sin\\delta$, $Q_1 = \\dfrac{V_1^2 - V_1V_2\\cos\\delta}{X}$.

**Steps:** $P = \\dfrac{10^4\\times0.5}{5} = 1000$ W. $Q_1 = \\dfrac{10^4 - 10^4\\times0.866}{5} = 268$ VAr. **(A)**.

**Trap:** Signs: bus 1 leads, so it **sends** real power.

**Also remember:** real power flows from leading to lagging angle; reactive power from higher to lower voltage.""", nature="NUMERICAL")

Q(PF, "apgcl-2023-42", "ps7-power-flow", [("APGCL-2023", 42, 1.5), ("UTO-2025", 34, 1)],
  "An 800 kV transmission line has a maximum power transfer capacity of P. If it is operated at 400 kV with the series reactance unchanged, then the new maximum power transfer capacity is approximately",
  ["P", "2P", "0.5P", "0.25P"], "D",
  """**Idea:** $P_{max} = \\dfrac{V_SV_R}{X} \\propto V^2$.

**Steps:** Half the voltage → $(1/2)^2 = $ **0.25P**.

**Trap:** Taking $P \\propto V$ (0.5P).

**Also remember:** that is why bulk power goes at EHV/UHV.""", nature="NUMERICAL", status="UNVERIFIED")

Q(PF, "gate-2011-20", "ps7-compensation", [("GATE-2011", 20, 1)],
  "For enhancing the power transmission in a long EHV transmission line, the most preferred method is to connect a",
  ["series inductive compensator in the line", "shunt inductive compensator at the receiving end", "series capacitive compensator in the line", "shunt capacitive compensator at the sending end"], "C",
  """**Idea:** $P_{max} = V_SV_R/X$: reduce $X$.

**Steps:** A **series capacitor** cancels part of the line reactance → more power transfer and better stability.

**Trap:** Shunt reactors control voltage at light load; they do not raise $P_{max}$.

**Also remember:** series compensation can cause sub-synchronous resonance with turbine shafts.""",
  asked=["EI/PED 2024 Q95 (series capacitive compensation improves stability)"])

Q(PF, "gate-2014-s2-16", "ps7-compensation", [("GATE-2014", "S2-Q16", 1)],
  "Shunt reactors are sometimes used in high voltage transmission systems to",
  ["limit the short circuit current through the line", "compensate for the series reactance of the line under heavily loaded condition", "limit over-voltages at the load side under lightly loaded condition", "compensate for the voltage drop in the line under heavily loaded condition"], "C",
  """**Idea:** At light load the line's charging (capacitive) current raises the receiving-end voltage (Ferranti effect).

**Steps:** A shunt reactor absorbs this reactive power → **limits over-voltage at light load**.

**Trap:** Series reactors limit short-circuit current.

**Also remember:** reactors are switched out at heavy load.""")

Q(PF, "aegcl-2023-32", "ps7-compensation", [("AEGCL-2023", 32, 1.5)],
  "Series capacitor can be used in distribution lines",
  ["to provide reactive power compensation", "to reduce the receiving-end voltage under light load conditions", "to reduce the voltage drops", "to reduce the line losses"], "C",
  """**Idea:** Line drop $\\approx I(R\\cos\\phi + X\\sin\\phi)$; a series capacitor cancels part of $X$.

**Steps:** So it **reduces the voltage drop** (and flicker from fluctuating loads) — an automatic, load-dependent booster.

**Trap:** Shunt capacitors are the usual way to supply reactive power and cut losses.

**Also remember:** series capacitors act instantly, in proportion to current.""", status="UNVERIFIED")

Q(PF, "gate-2014-s2-14", "ps7-compensation", [("GATE-2014", "S2-Q14", 1)],
  "A single phase induction motor draws 12 MW power at 0.6 lagging power factor. A capacitor is connected in parallel to the motor to improve the power factor of the combination of motor and capacitor to 0.8 lagging. Assuming that the real and reactive power drawn by the motor remains same as before, the reactive power delivered by the capacitor in MVAR is",
  ["4", "7", "9", "16"], "B",
  """**Idea:** $Q_C = P(\\tan\\phi_1 - \\tan\\phi_2)$.

**Steps:** $\\tan\\phi_1 = 0.8/0.6 = 1.333$ → $Q_1 = 16$ MVAR. $\\tan\\phi_2 = 0.75$ → $Q_2 = 9$. $Q_C = $ **7 MVAR**.

**Trap:** 9 is what remains, not what the capacitor gives.

**Also remember:** going to unity pf would need the full 16 MVAR.""", nature="NUMERICAL", typ="NAT", nat=(7, 7))

Q(PF, "apgcl-2023-38", "ps7-compensation", [("APGCL-2023", 38, 1.5)],
  "At an industrial sub-station with a 4 MW load, a capacitor of 2 MVAR is installed to maintain the load power factor at 0.97 lagging. If the capacitor goes out of service, the load power factor becomes",
  ["0.85 lagging", "1.00", "0.90 lagging", "0.80 lagging"], "D",
  """**Idea:** Without the capacitor the load's own reactive power reappears.

**Steps:** At 0.97: $Q = 4\\tan(14.07^\\circ) = 1.0$ MVAR. Without capacitor: $Q = 3$ MVAR. pf $= \\dfrac{4}{\\sqrt{16 + 9}} = $ **0.80 lagging**.

**Trap:** Subtracting 2 MVAR instead of adding.

**Also remember:** $\\cos\\phi = P/\\sqrt{P^2 + Q^2}$.""", nature="NUMERICAL", status="UNVERIFIED")

Q(PF, "apgcl-2023-39", "ps7-compensation", [("APGCL-2023", 39, 1.5)],
  "In a 400 kV network, 360 kV is recorded at a 400 kV bus. The reactive power absorbed by a shunt reactor rated for 50 MVAR, 400 kV connected at the bus is",
  ["61.73 MVAR", "55.56 MVAR", "45.0 MVAR", "40.5 MVAR"], "D",
  """**Idea:** A reactor absorbs $Q = V^2/X$: proportional to $V^2$.

**Steps:** $50\\times(360/400)^2 = 50\\times0.81 = $ **40.5 MVAR**.

**Trap:** Proportional to $V$ gives 45; inverse gives 61.7.

**Also remember:** a shunt capacitor's output also falls as $V^2$ — just when it is needed most.""", nature="NUMERICAL", status="UNVERIFIED")

Q(PF, "uto-2025-32", "ps7-compensation", [("UTO-2025", 32, 1)],
  "A shunt reactor of 100 MVAR is operated at 98 % of its rated voltage and 96 % of its rated frequency. The reactive power absorbed by the reactor is",
  ["98.00 MVAR", "100.04 MVAR", "104.02 MVAR", "96.04 MVAR"], "B",
  """**Idea:** $Q = \\dfrac{V^2}{\\omega L} \\propto \\dfrac{V^2}{f}$.

**Steps:** $100\\times\\dfrac{0.98^2}{0.96} = 100\\times\\dfrac{0.9604}{0.96} = $ **100.04 MVAR**.

**Trap:** Forgetting that lower frequency lowers $X_L$ (raising Q).

**Also remember:** for a capacitor, $Q \\propto V^2f$.""", nature="NUMERICAL", status="UNVERIFIED")

Q(PF, "gate-2018-6", "ps7-power-flow", [("GATE-2018", 6, 1)],
  "Consider a lossy transmission line with $V_1$ and $V_2$ as the sending and receiving end voltages, respectively. Z and X are the series impedance and reactance of the line, respectively. The steady-state stability limit for the transmission line will be",
  ["greater than $\\dfrac{V_1V_2}{X}$", "less than $\\dfrac{V_1V_2}{X}$", "equal to $\\dfrac{V_1V_2}{X}$", "equal to $\\dfrac{V_1V_2}{Z}$"], "B",
  """**Idea:** With resistance, $P_{R,max} = \\dfrac{V_1V_2}{|Z|} - \\dfrac{V_2^2R}{|Z|^2}$.

**Steps:** $|Z| > X$ makes the first term smaller, and the loss term reduces it further → **less than $V_1V_2/X$**.

**Trap:** (D) ignores the loss term.

**Also remember:** for a lossless line the limit is exactly $V_1V_2/X$ at $\\delta = 90^\\circ$.""", status="UNVERIFIED")

# ---------------- stability ----------------
Q(ST, "apdcl-2023-85", "ps12-swing", [("APDCL-2023", 85, 1.5)],
  "A 50 Hz, four-pole turbogenerator rated 20 MVA, 13.2 kV has an inertia constant H = 9.0 kW-sec/kVA. Kinetic energy stored in the rotor at synchronous speed is",
  ["90 MJ", "18 MJ", "180 MJ", "2.2 MJ"], "C",
  """**Idea:** $H = \\dfrac{\\text{KE at synchronous speed}}{\\text{rating}}$.

**Steps:** KE $= HS = 9\\times20 = $ **180 MJ**.

**Trap:** kW-s/kVA = MJ/MVA: no unit change needed.

**Also remember:** $M = \\dfrac{HS}{180f}$ MJ-s/elec. degree.""", nature="NUMERICAL")

Q(ST, "aegcl-2023-29", "ps12-swing", [("AEGCL-2023", 29, 1.5)],
  "Two 50 Hz generating units operate in parallel within the same power plant: Unit-1: 500 MVA, H = 5 MJ/MVA; Unit-2: 200 MVA, H = 5 MJ/MVA. The equivalent H constant of the two units on a 100 MVA base is",
  ["5 MJ/MVA", "10 MJ/MVA", "25 MJ/MVA", "35 MJ/MVA"], "D",
  """**Idea:** Units swinging together: add stored energies, then divide by the common base.

**Steps:** $H_{eq} = \\dfrac{5\\times500 + 5\\times200}{100} = \\dfrac{3500}{100} = $ **35 MJ/MVA**.

**Trap:** Keeping 5 (that would be on the 700 MVA base).

**Also remember:** $H_{new} = H_{old}\\dfrac{S_{old}}{S_{new}}$.""", nature="NUMERICAL", status="UNVERIFIED")

Q(ST, "gate-2013-20", "ps12-swing", [("GATE-2013", 20, 1)],
  "In the swing equation $M\\dfrac{d^2\\delta}{dt^2} = P_m - P_e$, the angle $\\delta$ is",
  ["the angle between the rotor axis and the stator phase-a axis", "the power factor angle of the machine",
   "the angular displacement of the rotor with respect to a synchronously rotating reference frame", "the torque angle between the voltage and current"], "C",
  """**Idea:** The swing equation tracks how the rotor runs ahead of or behind synchronous speed.

**Steps:** $\\delta$ = rotor angle measured from an axis rotating at **synchronous speed** **(C)** (equal to the load angle between $E$ and the infinite bus in steady state).

**Trap:** (A) keeps increasing with time; it is not $\\delta$.

**Also remember:** $\\dfrac{d\\delta}{dt}$ = speed deviation from synchronous.""", status="UNVERIFIED")

Q(ST, "aegcl-2023-38", "ps12-equal-area", [("AEGCL-2023", 38, 1.5)],
  "For which one of the following types of motors is the equal area criterion for stability applicable?",
  ["Three-phase synchronous motor", "Three-phase induction motor", "DC series motor", "DC compound motor"], "A",
  """**Idea:** Equal area works with the power–angle curve $P = P_{max}\\sin\\delta$ of a **synchronous** machine.

**Steps:** **Three-phase synchronous motor** (or generator) against an infinite bus.

**Trap:** Induction and DC motors have no load angle that can make them lose synchronism.

**Also remember:** it is used for **one machine + infinite bus** (or two machines).""",
  asked=["Forest Ranger 2025 Q53 (equal area applies to one machine and infinite bus)"])

Q(ST, "apgcl-2023-40", "ps12-improvement", [("APGCL-2023", 40, 1.5)],
  "The transient stability of the power system can be effectively improved by",
  ["improving generator excitation", "phase-shifting transformer", "single-pole switching circuit breakers", "increasing the turbine valve opening"], "C",
  """**Idea:** Most faults are single line-to-ground. Opening only the faulted pole keeps the other two phases carrying power.

**Steps:** **Single-pole switching** keeps a large part of the power transfer during the fault → smaller accelerating area → better transient stability.

**Trap:** Opening the turbine valve **adds** accelerating power.

**Also remember:** other methods: faster breakers, high-speed reclosing, series capacitors, braking resistors, fast excitation.""", status="UNVERIFIED")
