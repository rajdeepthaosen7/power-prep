from r5_lib import Q
NM = ("electric-circuits", "03-node-mesh")
CC = ("electric-circuits", "09-coupled-circuits")
TP = ("electric-circuits", "10-two-port")
LF = ("analog-digital", "04-logic-families-converters")

# ---------------- node and mesh, graph theory ----------------
Q(NM, "apgcl-2023-9", "ec3-graph", [("APGCL-2023", 9, 1.5), ("GATE-2002", "1.3", 1)],
  "The graph of an electric network has N nodes and B branches. The number of links L, with respect to the choice of a tree, is given by",
  ["N − 2B − 1", "N − B + 1", "B + N", "B − N + 1"], "D",
  """**Idea:** A tree touches all N nodes with N − 1 branches (twigs); the rest are links.

**Steps:** $L = B - (N - 1) = $ **B − N + 1**. Each link closes one independent loop (mesh equation).

**Trap:** N − 1 is the number of twigs (and of independent node equations).

**Also remember:** mesh equations = L; node equations = N − 1.""")

Q(NM, "gate-2018-7", "ec3-graph", [("GATE-2018", 7, 1)],
  "The graph of a network has 8 nodes and 5 independent loops. The number of branches of the graph is",
  ["11", "12", "13", "14"], "B",
  """**Idea:** Independent loops $L = B - N + 1$.

**Steps:** $5 = B - 8 + 1$ → **B = 12**.

**Trap:** $B = L + N = 13$ forgets the "−1".

**Also remember:** twigs $= N - 1 = 7$; links $= 5$; total 12 ✓.""", nature="NUMERICAL")

# ---------------- coupled circuits ----------------
Q(CC, "gate-2014-s2-6", "ec9-mutual", [("GATE-2014", "S2-Q6", 1)],
  "Two identical coupled inductors are connected in series. The measured inductances for the two possible series connections are 380 µH and 240 µH. Their mutual inductance in µH is",
  ["35", "70", "140", "310"], "A",
  """**Idea:** Series aiding $L_1 + L_2 + 2M$; opposing $L_1 + L_2 - 2M$.

**Steps:** Difference $= 4M = 380 - 240 = 140$ → **M = 35 µH**.

**Trap:** Dividing by 2 (70).

**Also remember:** this is the standard way to measure M.""", nature="NUMERICAL", typ="NAT", nat=(35, 35))

Q(CC, "gate-2001-1-4", "ec9-mutual", [("GATE-2001", "1.4", 1)],
  "Given two coupled inductors $L_1$ and $L_2$, their mutual inductance M satisfies",
  ["$M = \\sqrt{L_1^2 + L_2^2}$", "$M > \\dfrac{L_1 + L_2}{2}$", "$M > \\sqrt{L_1L_2}$", "$M \\le \\sqrt{L_1L_2}$"], "D",
  """**Idea:** $M = k\\sqrt{L_1L_2}$ with coupling coefficient $0 \\le k \\le 1$.

**Steps:** So **$M \\le \\sqrt{L_1L_2}$** (equal only for perfect coupling).

**Trap:** M can never exceed the geometric mean (energy would go negative).

**Also remember:** iron-core transformers: k ≈ 1; air-cored coils: k ≪ 1.""")

# ---------------- two-port ----------------
Q(TP, "apdcl-2023-41", "ec10-parameters", [("APDCL-2023", 41, 1.5)],
  "A T-network has a 10 Ω resistor in the input series arm, a 50 Ω resistor in the shunt arm and a 5 Ω resistor in the output series arm. The driving point impedance $Z_{11}$ (looking from the input) and the transfer impedance $Z_{12}$ are",
  ["10 Ω, 5 Ω", "60 Ω, 15 Ω", "60 Ω, 50 Ω", "60 Ω, 55 Ω"], "C",
  """**Idea:** Z-parameters are open-circuit parameters.

**Steps:** Output open: input sees $10 + 50 = 60$ Ω = $Z_{11}$. Voltage across the output (open) = drop on the shunt 50 Ω → $Z_{21} = Z_{12} = $ **50 Ω**.

**Trap:** Adding the output arm (55 Ω) — no current flows in it when the output is open.

**Also remember:** for a T: $Z_{11} = Z_a + Z_c$, $Z_{22} = Z_b + Z_c$, $Z_{12} = Z_c$.""", nature="NUMERICAL", status="UNVERIFIED")

# ---------------- logic families and converters ----------------
Q(LF, "apgcl-2023-16", "ad4-logic-families", [("APGCL-2023", 16, 1.5)],
  "In standard TTL gates, the totem pole output stage is primarily used to",
  ["decrease the output switching delay", "increase the noise margin", "facilitate a wired-OR logic connection", "increase the output impedance"], "A",
  """**Idea:** A totem pole has an active pull-up and an active pull-down transistor.

**Steps:** Low output impedance in **both** states → load capacitance charges and discharges fast → **less switching delay** (and lower power than a resistor pull-up).

**Trap:** Totem-pole outputs must **not** be wired together; open-collector outputs are used for wired logic.

**Also remember:** wired open-collector outputs give wired-**AND**.""")

Q(LF, "apgcl-2023-82", "ad4-logic-families", [("APGCL-2023", 82, 1.5)],
  "The open collector outputs of two 2-input NAND gates are connected to a common pull-up resistor. If the inputs to the gates are P, Q and R, S respectively, the output is equal to",
  ["$\\overline{PQ}\\cdot RS$", "$PQ + RS$", "$\\overline{PQ + RS}$", "$\\overline{PQ}\\cdot\\overline{RS}\\cdot PQ$"], "C",
  """**Idea:** Open-collector outputs tied together give **wired-AND**: the line is high only if every output is high.

**Steps:** $Y = \\overline{PQ}\\cdot\\overline{RS} = $ **$\\overline{PQ + RS}$** (De Morgan): an AND-OR-INVERT.

**Trap:** Thinking wired outputs give OR.

**Also remember:** the pull-up resistor is essential for open-collector outputs.""", status="UNVERIFIED")

Q(LF, "apgcl-2023-81", "ad4-converters", [("APGCL-2023", 81, 1.5)],
  "An 8-bit unipolar successive approximation register type ADC is used to convert 3.5 V to digital equivalent output. The reference voltage is +5 V. The output of the ADC at the end of the 3rd clock pulse after the start of conversion is",
  ["1010 0000", "1100 0000", "1011 0000", "0110 0000"], "A",
  """**Idea:** SAR tries one bit per clock from the MSB (binary search).

**Steps:** Clock 1: try 2.5 V ≤ 3.5 → keep 1. Clock 2: try 2.5 + 1.25 = 3.75 > 3.5 → 0. Clock 3: try 2.5 + 0.625 = 3.125 ≤ 3.5 → 1. → **1010 0000**.

**Trap:** Keeping the 2nd bit (3.75 V is too high).

**Also remember:** an n-bit SAR always takes n clocks, whatever the input.""", nature="NUMERICAL", status="UNVERIFIED")

Q(LF, "gate-2008-9", "ad4-converters", [("GATE-2008", 9, 1)],
  "Two 8-bit ADCs, one of single slope integrating type and the other of successive approximation type, take $T_A$ and $T_B$ times to convert a 5 V analog input signal to equivalent digital output. If the input analog signal is reduced to 2.5 V, the approximate time taken by the two ADCs will respectively be",
  ["$T_A$, $T_B$", "$T_A/2$, $T_B$", "$T_A$, $T_B/2$", "$T_A/2$, $T_B/2$"], "B",
  """**Idea:** A single-slope ADC counts until the ramp reaches the input → time ∝ input. SAR always takes n clocks.

**Steps:** Half the input → **$T_A/2$**; SAR → **$T_B$**.

**Trap:** Assuming every ADC's time depends on the input.

**Also remember:** dual-slope: fixed integrate time + de-integrate time ∝ input.""")

Q(LF, "forest-2025-73", "ad4-converters", [("FOREST-2025", 73, 1)],
  "The number of comparators in a 4-bit flash-type A/D converter is",
  ["4", "8", "15", "16"], "C",
  """**Idea:** A flash ADC compares the input with every quantisation level at once.

**Steps:** $2^n - 1 = 2^4 - 1 = $ **15** comparators.

**Trap:** $2^n = 16$.

**Also remember:** fastest ADC, but comparators double with every extra bit.""", nature="NUMERICAL", status="UNVERIFIED")
