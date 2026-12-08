from r5_lib import Q
DS = ("power-systems", "04-distribution")
LF = ("power-systems", "09-load-flow")
ED = ("power-systems", "10-economic-dispatch")
LC = ("power-systems", "11-load-frequency-control")
HV = ("power-systems", "17-hvdc-facts")

# ---------------- distribution ----------------
Q(DS, "jmaegcl-2023-65", "ps4-systems", [("JMAEGCL-2023", 65, 1)],
  "Which of the following distribution systems is more reliable?",
  ["Radial system", "Tree system", "Ring main system", "All are equally reliable"], "C",
  """**Idea:** In a ring main, every load point is fed from **two** directions.

**Steps:** A fault on one section is isolated and supply continues from the other side → **ring main** is most reliable.

**Trap:** Radial (tree) systems are cheapest but a fault cuts off everything beyond it.

**Also remember:** interconnected (mesh) systems are even more reliable but costlier.""")

Q(DS, "jmapgcl-2023-7", "ps4-systems", [("JMAPGCL-2023", 7, 1)],
  "A 3-phase, 4-wire system is commonly used for",
  ["primary distribution", "secondary distribution", "primary transmission", "secondary transmission"], "B",
  """**Idea:** Consumers need both 3-phase (motors) and single-phase (lights, fans) supply.

**Steps:** The 4th wire (neutral) gives 230 V single-phase along with 400 V three-phase → **secondary (LV) distribution**.

**Trap:** Primary distribution (11 kV) is 3-phase, 3-wire.

**Also remember:** 400 V line = $\\sqrt3\\times230$ V phase.""")

Q(DS, "gate-1995-1-15", "ps4-design", [("GATE-1995", "1.15", 1)],
  "The main criterion for selection of the size of a distributor for a radial distribution system is",
  ["voltage drop", "corona loss", "temperature rise", "capital cost"], "A",
  """**Idea:** A distributor feeds consumers along its length; they must all get voltage within ±6 %.

**Steps:** So a distributor is sized by **voltage drop**. A **feeder** (no tapping) is sized by **current-carrying capacity**.

**Trap:** Corona matters only at high voltage.

**Also remember:** feeder → current; distributor → voltage drop.""",
  asked=["JM APGCL 2023 Q19 (feeder is designed mainly from current-carrying capacity)"])

Q(DS, "jmapgcl-2023-48", "ps4-design", [("JMAPGCL-2023", 48, 1)],
  "Distribution transformers have core losses",
  ["more than copper losses", "less than copper losses", "equal to copper losses", "equal to 5 times copper losses"], "B",
  """**Idea:** A distribution transformer stays energised 24 h but is fully loaded only for a few hours.

**Steps:** To keep **all-day efficiency** high, it is designed with small core (iron) loss → core loss **less than** full-load copper loss (maximum efficiency at about half load).

**Trap:** Power transformers (always heavily loaded) are designed for max efficiency near full load.

**Also remember:** max efficiency when copper loss = core loss.""", status="UNVERIFIED")

# ---------------- load flow ----------------
Q(LF, "apgcl-2023-46", "ps9-nr", [("APGCL-2023", 46, 1.5), ("AEGCL-2023", 35, 1.5)],
  "A power system has 100 buses including 10 generator buses. For the load flow analysis using Newton-Raphson method in polar coordinates, the size of the Jacobian is",
  ["189 × 189", "100 × 100", "90 × 90", "180 × 180"], "A",
  """**Idea:** Unknowns: δ at every bus except the slack; |V| at every PQ bus.

**Steps:** 1 slack, 9 PV, 90 PQ. Size $= 99 + 90 = $ **189 × 189**.

**Trap:** Forgetting that the slack is one of the 10 generator buses.

**Also remember:** size $= 2N - 2 - N_{PV}$.""", nature="NUMERICAL")

Q(LF, "apdcl-2023-83", "ps9-nr", [("APDCL-2023", 83, 1.5)],
  "A 200 bus power system has 160 PQ buses. For achieving a load flow solution by Newton-Raphson polar coordinates, the minimum number of simultaneous equations to be solved is",
  ["334", "357", "359", "398"], "C",
  """**Idea:** One P equation per non-slack bus; one Q equation per PQ bus.

**Steps:** PV buses $= 200 - 160 - 1 = 39$. Equations $= 2\\times160 + 39 = $ **359**.

**Trap:** Counting the slack (398 = 2 × 199).

**Also remember:** PV bus: P equation only (|V| is known).""", nature="NUMERICAL")

Q(LF, "gate-2014-s3-16", "ps9-nr", [("GATE-2014", "S3-Q16", 1)],
  "A 183-bus power system has 150 PQ buses and 32 PV buses. In the general case, to obtain the load flow solution using Newton-Raphson method in polar coordinates, the minimum number of simultaneous equations to be solved is",
  ["332", "333", "364", "365"], "A",
  """**Idea:** $2N_{PQ} + N_{PV}$.

**Steps:** $2\\times150 + 32 = $ **332**.

**Trap:** 364 counts two equations per PV bus.

**Also remember:** slack bus: no equation.""", nature="NUMERICAL", typ="NAT", nat=(332, 332))

Q(LF, "gate-2017-2-25", "ps9-nr", [("GATE-2017_2", 25, 1)],
  "In a load flow problem solved by Newton-Raphson method with polar coordinates, the size of the Jacobian is 100 × 100. If there are 20 PV buses in addition to PQ buses and a slack bus, the total number of buses in the system is",
  ["41", "61", "81", "101"], "B",
  """**Idea:** Jacobian size $= 2N_{PQ} + N_{PV}$.

**Steps:** $2N_{PQ} + 20 = 100$ → $N_{PQ} = 40$. Total $= 40 + 20 + 1 = $ **61**.

**Trap:** Forgetting the slack (60).

**Also remember:** work back from the formula, then add the slack.""", nature="NUMERICAL", status="UNVERIFIED")

Q(LF, "gate-2017-1-21", "ps9-nr", [("GATE-2017_1", 21, 1)],
  "A 10-bus power system consists of four generator buses G1–G4 and six load buses L1–L6. G1 is the slack bus, and load buses L3 and L4 are voltage controlled buses. The generator at bus G2 cannot supply the required reactive power demand, and hence it is operating at its maximum reactive power limit. The number of non-linear equations required for solving the load flow problem using Newton-Raphson method in polar form is",
  ["14", "15", "16", "18"], "A",
  """**Idea:** A generator at its Q limit becomes a **PQ** bus (Q fixed, |V| free).

**Steps:** PV: G3, G4, L3, L4 = 4. PQ: G2, L1, L2, L5, L6 = 5. Equations $= 2\\times5 + 4 = $ **14**.

**Trap:** Keeping G2 as PV (13) or treating L3, L4 as PQ.

**Also remember:** PV ↔ PQ switching happens whenever Q limits are hit.""", nature="NUMERICAL", status="UNVERIFIED")

Q(LF, "apdcl-2023-86", "ps9-ybus", [("APDCL-2023", 86, 1.5)],
  "In power flow analysis for a voltage controlled bus, which one of the following is unknown?",
  ["Real power", "Reactive power", "Absolute value of voltage", "None of the above"], "B",
  """**Idea:** PV bus: P and |V| are specified.

**Steps:** Unknowns: **Q** and δ.

**Trap:** |V| is exactly what a voltage-controlled bus fixes.

**Also remember:** PQ (load) bus: P, Q known; slack: |V|, δ known.""")

Q(LF, "gate-2020-9", "ps9-ybus", [("GATE-2020", 9, 1)],
  "Out of the following options, the most relevant information needed to specify the real power (P) at the PV buses in a load flow analysis is",
  ["solution of economic load dispatch", "rated power output of the generator", "rated voltage of the generator", "base power of the generator"], "A",
  """**Idea:** How much each generator should produce is decided by economic scheduling.

**Steps:** P at PV buses comes from the **economic load dispatch** solution.

**Trap:** Rated output is only the upper limit.

**Also remember:** the slack bus picks up the losses, which are known only after the load flow.""")

Q(LF, "gate-2025-24", "ps9-ybus", [("GATE-2025", 24, 1)],
  "During a power failure, a domestic household uninterruptible power supply (UPS) supplies AC power to a limited number of lights and fans in various rooms. As per a Newton-Raphson load-flow formulation, the UPS would be represented as a",
  ["Slack bus", "PV bus", "PQ bus", "Load bus"], "A",
  """**Idea:** The UPS is the **only** source: it fixes voltage magnitude and angle, and supplies whatever the load needs.

**Steps:** That is exactly the **slack (reference) bus**.

**Trap:** A PV bus has a fixed P; the UPS's P follows the load.

**Also remember:** every load flow needs one slack bus.""")

Q(LF, "gate-2018-22", "ps9-ybus", [("GATE-2018", 22, 1)],
  "A 1000 × 1000 bus admittance matrix for an electric power system has 8000 non-zero elements. The minimum number of branches (transmission lines and transformers) in this system are",
  ["3500", "4000", "7000", "8000"], "A",
  """**Idea:** Non-zeros = diagonal (one per bus) + 2 per branch (symmetric off-diagonals).

**Steps:** $8000 = 1000 + 2b$ → **b = 3500** (minimum, since parallel branches share entries).

**Trap:** Forgetting the diagonal (4000).

**Also remember:** Y-bus is **sparse** and symmetric (without phase shifters).""", nature="NUMERICAL", typ="NAT", nat=(3500, 3500))

Q(LF, "gate-2019-21", "ps9-ybus", [("GATE-2019", 21, 1)],
  "The Y-bus matrix of a two-bus power system having two identical parallel lines connected between them in pu is given as $Y_{bus} = \\begin{bmatrix}-j8 & j20\\\\ j20 & -j8\\end{bmatrix}$. The magnitude of the series reactance of each line in pu (round off up to one decimal place) is",
  ["0.05", "0.1", "0.2", "0.4"], "B",
  """**Idea:** $Y_{12} = -(\\text{total series admittance})$.

**Steps:** Two lines, each $y = \\dfrac{1}{jX} = -\\dfrac jX$. $Y_{12} = -2y = \\dfrac{j2}{X} = j20$ → **X = 0.1 pu**.

**Trap:** Using one line only (0.05).

**Also remember:** $Y_{11} - (-Y_{12}) = j12$ is the total shunt (line charging).""", nature="NUMERICAL", typ="NAT", nat=(0.1, 0.1))

Q(LF, "gate-2026-18", "ps9-nr", [("GATE-2026", 18, 1)],
  "Consider a power system with N buses, of which P are generator buses (one of them the slack) and the remaining Q are load buses (where there is no generation). Assume that there are no reactive power-limit violations at the generator buses. What is the size of the Jacobian matrix in the Newton-Raphson load flow method (polar)?",
  ["$2N\\times2N$", "$(2N - P - 1)\\times(2N - P - 1)$", "$(N - 1)\\times(N - 1)$", "$2Q\\times2Q$"], "B",
  """**Idea:** Size $= (N - 1) + N_{PQ}$.

**Steps:** $N - 1 + Q = N - 1 + (N - P) = $ **$2N - P - 1$**.

**Trap:** $2N\\times2N$ counts the slack and both equations at PV buses.

**Also remember:** PV buses = P − 1.""", status="UNVERIFIED")

# ---------------- economic dispatch ----------------
Q(ED, "aegcl-2023-41", "ps10-eld", [("AEGCL-2023", 41, 1.5)],
  "The incremental cost characteristics of two generators delivering a total load of 200 MW are $\\dfrac{dC_1}{dP_1} = 2.0 + 0.01P_1$ and $\\dfrac{dC_2}{dP_2} = 1.6 + 0.02P_2$. What should be the values of $P_1$ and $P_2$ for economic operation?",
  ["$P_1 = P_2 = 100$ MW", "$P_1 = 80$ MW, $P_2 = 120$ MW", "$P_1 = 120$ MW, $P_2 = 80$ MW", "$P_1 = 200$ MW, $P_2 = 0$"], "C",
  """**Idea:** Equal incremental cost: $\\lambda_1 = \\lambda_2$, with $P_1 + P_2 = 200$.

**Steps:** $2 + 0.01P_1 = 1.6 + 0.02(200 - P_1) = 5.6 - 0.02P_1$ → $0.03P_1 = 3.6$ → $P_1 = 120$, $P_2 = 80$ MW. ($\\lambda = 3.2$)

**Trap:** Sharing equally.

**Also remember:** check λ: $2 + 1.2 = 3.2$ and $1.6 + 1.6 = 3.2$ ✓.""", nature="NUMERICAL", status="UNVERIFIED")

Q(ED, "gate-2021-10", "ps10-eld", [("GATE-2021", 10, 1)],
  "Two generators have incremental-cost characteristics $\\dfrac{dF_1}{dP_1} = 40 + 0.2P_1$ and $\\dfrac{dF_2}{dP_2} = 32 + 0.4P_2$ (P in MW). The total load is 260 MW. Neglecting losses, the optimal generation of each generator is",
  ["$P_1 = 160$ MW, $P_2 = 100$ MW", "$P_1 = 100$ MW, $P_2 = 160$ MW", "$P_1 = 130$ MW, $P_2 = 130$ MW", "$P_1 = 180$ MW, $P_2 = 80$ MW"], "A",
  """**Idea:** Equal λ and the power balance.

**Steps:** $40 + 0.2P_1 = 32 + 0.4(260 - P_1) = 136 - 0.4P_1$ → $0.6P_1 = 96$ → **$P_1 = 160$, $P_2 = 100$ MW** (λ = 72).

**Trap:** Swapping the answers.

**Also remember:** the unit with the flatter incremental-cost curve takes more load.""", nature="NUMERICAL", status="UNVERIFIED")

# ---------------- load frequency control ----------------
Q(LC, "apdcl-2023-79", "ps11-lfc", [("APDCL-2023", 79, 1.5)],
  "Load frequency control is achieved by properly matching the individual machine's",
  ["reactive powers", "generated voltages", "turbine inputs", "turbine and generator ratings"], "C",
  """**Idea:** Frequency falls when load (electrical output) exceeds mechanical input.

**Steps:** The governor adjusts **turbine input** (steam/water) to match load → frequency held.

**Trap:** Reactive power and voltage are the AVR's job.

**Also remember:** P–f loop (governor) and Q–V loop (AVR) are almost independent.""")

Q(LC, "gate-2020-23", "ps11-lfc", [("GATE-2020", 23, 1)],
  "A single 50 Hz synchronous generator on droop control was delivering 100 MW power to a system. Due to increase in load, generator power had to be increased by 10 MW, as a result of which, system frequency dropped to 49.75 Hz. Further increase in load in the system resulted in a frequency of 49.25 Hz. At this condition, the power in MW supplied by the generator is",
  ["120.00", "125.00", "130.00", "150.00"], "C",
  """**Idea:** Droop is linear: ΔP ∝ Δf.

**Steps:** 10 MW per 0.25 Hz = 40 MW/Hz. From 50 to 49.25: 0.75 Hz → 30 MW. Power $= 100 + 30 = $ **130 MW**.

**Trap:** Counting from 49.75 only (120 MW).

**Also remember:** droop $R = \\Delta f/\\Delta P$.""", nature="NUMERICAL", typ="NAT", nat=(130, 130))

Q(LC, "apdcl-2023-84", "ps11-lfc", [("APDCL-2023", 84, 1.5)],
  "A single area consists of two generation units with speed regulation (R) values 0.1 pu and 0.08 pu. The per unit load change is 0.09 pu. All per unit values are on a common base. If there is no frequency-dependent load, the steady-state change in frequency is",
  ["−0.004 pu", "−0.009 pu", "−0.0072 pu", "−0.04 pu"], "A",
  """**Idea:** Units in parallel: their $1/R$ add.

**Steps:** $\\dfrac1{0.1} + \\dfrac1{0.08} = 10 + 12.5 = 22.5$. $\\Delta f = -\\dfrac{0.09}{22.5} = $ **−0.004 pu** (0.2 Hz on 50 Hz).

**Trap:** Adding R values.

**Also remember:** unit 1 takes $0.004\\times10 = 0.04$ pu; unit 2 takes 0.05 pu.""", nature="NUMERICAL", status="UNVERIFIED")

# ---------------- HVDC ----------------
Q(HV, "aegcl-2023-45", "ps17-hvdc", [("AEGCL-2023", 45, 1.5)],
  "In HVDC transmission, there are predominant",
  ["voltage harmonics on d.c. side and current harmonics on a.c. side of converters", "current harmonics on d.c. side and voltage harmonics on a.c. side of converters", "voltage harmonics on both sides of converters", "current harmonics on both sides of converters"], "A",
  """**Idea:** A line-commutated converter with a big DC smoothing reactor is a **current-source** converter.

**Steps:** DC current is smooth, so DC **voltage** carries the ripple (6n harmonics); AC side gets quasi-square **currents** ($6n \\pm 1$). **(A)**.

**Trap:** The voltage-source converter (VSC-HVDC) is the reverse.

**Also remember:** AC filters (also supplying VARs) and DC filters are installed.""")

Q(HV, "gate-1998-1-11", "ps17-hvdc", [("GATE-1998", "1.11", 1)],
  "Bulk power transmission over long HVDC lines is preferred on account of",
  ["low cost of HVDC terminals", "no harmonic problems", "minimum line power losses", "simple protection"], "C",
  """**Idea:** DC lines have no reactive current, no skin effect, two (or one) conductors.

**Steps:** → **lower line losses** (and cheaper line) over long distances.

**Trap:** HVDC terminals are **expensive** and make harmonics; DC breaking is hard.

**Also remember:** break-even distance ≈ 500–800 km overhead, 30–50 km cable.""",
  asked=["UTO 2025 Q34 (HVDC is mainly used for bulk power over long distances)"])

Q(HV, "jmapgcl-2023-44", "ps17-hvdc", [("JMAPGCL-2023", 44, 1)],
  "In an HVDC system",
  ["both generation and distribution are DC", "generation is AC and distribution is DC", "generation is DC and distribution is AC", "both generation and distribution are AC"], "D",
  """**Idea:** Only the **transmission** link is DC.

**Steps:** AC generation → rectifier → DC line → inverter → AC distribution: **both AC**.

**Trap:** Thinking HVDC means a DC system end to end.

**Also remember:** HVDC also connects two AC grids of different frequency (back-to-back link).""")
