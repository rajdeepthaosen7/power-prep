from r4_lib import Q
DI = ("analog-digital", "05-diodes")
TR = ("analog-digital", "06-transistors-amplifiers")
TD = ("measurements", "06-transducers")

# ---------------- diodes ----------------
Q(DI, "gate-2012-18", "ad5-diode-circuits", [("GATE-2012", 18, 1), ("AEGCL-2023", 75, 1.5)],
  "The i-v characteristics of the diode in a circuit are $i = \\dfrac{v - 0.7}{500}$ A for $v \\ge 0.7$ V and $i = 0$ for $v < 0.7$ V. The diode is in series with a 1 kΩ resistor across a 10 V source (forward biased). The current in the circuit is",
  ["10 mA", "9.3 mA", "6.67 mA", "6.2 mA"], "D",
  """**Idea:** The diode = 0.7 V drop + 500 Ω resistance (piecewise-linear model).

**Steps:** $10 = 0.7 + i(1000 + 500)$ → $i = 9.3/1500 = $ **6.2 mA**.

**Trap:** Ignoring the 500 Ω (9.3 mA) or the 0.7 V (6.67 mA).

**Also remember:** ideal model → 0 V drop; constant-drop model → 0.7 V; piecewise-linear → 0.7 V + $r_d$.""", nature="NUMERICAL")

Q(DI, "aegcl-2023-68", "ad5-diode-circuits", [("AEGCL-2023", 68, 1.5)],
  "If the a.c. voltage input is 10 V r.m.s., the maximum reverse voltage that will appear across the diode of a half-wave rectifier with a capacitor input filter will be",
  ["10 V", "14.1 V", "20 V", "28.3 V"], "D",
  """**Idea:** The capacitor holds $+V_m$; in the negative half the input goes to $-V_m$.

**Steps:** PIV $= V_m + V_m = 2\\times10\\sqrt2 = $ **28.3 V**.

**Trap:** Without the capacitor, a half-wave diode's PIV is only $V_m$ (14.1 V).

**Also remember:** bridge rectifier diode PIV $= V_m$ even with a capacitor.""", nature="NUMERICAL", status="UNVERIFIED")

Q(DI, "aegcl-2023-70", "ad5-zener", [("AEGCL-2023", 70, 1.5)],
  "The input voltage of a Zener regulator varies from 20 V to 30 V. The load current varies from 10 mA to 15 mA. If the Zener voltage is 5 V, the value of the series resistor will be (assume the minimum Zener current is zero)",
  ["1 kΩ", "1.5 kΩ", "2 kΩ", "500 Ω"], "A",
  """**Idea:** The worst case is **minimum input** with **maximum load**: the resistor must still pass the whole load current.

**Steps:** $R = \\dfrac{20 - 5}{15\\text{ mA}} = $ **1 kΩ**.

**Trap:** Using the maximum input (2 kΩ) would starve the load at low input.

**Also remember:** check Zener power at **maximum input, minimum load**.""", nature="NUMERICAL", status="UNVERIFIED")

Q(DI, "gate-2021-25", "ad5-zener", [("GATE-2021", 25, 1)],
  "A 5 V Zener diode is used to regulate the voltage across load $R_L$. The input is an unregulated DC voltage with a minimum value of 6 V and a maximum value of 8 V. The series resistance $R_s$ is 6 Ω. The Zener diode has a maximum rated power dissipation of 2.5 W. Assuming the Zener diode to be ideal, the minimum value of $R_L$ is",
  ["10 Ω", "20 Ω", "30 Ω", "60 Ω"], "C",
  """**Idea:** At minimum input, the series current must cover the load current.

**Steps:** At 6 V: $I_s = (6 - 5)/6 = 0.167$ A. Load may take all of it: $R_L \\ge 5/0.167 = $ **30 Ω**. (At 8 V, $I_s = 0.5$ A = Zener limit 2.5/5, so no load is fine.)

**Trap:** Using the maximum input current.

**Also remember:** smaller $R_L$ (more load) → Zener drops out of regulation.""", nature="NUMERICAL", typ="NAT", nat=(30, 30))

# ---------------- transistors and amplifiers ----------------
Q(TR, "gate-2015-s2-25", "ad6-bjt", [("GATE-2015", "S2-Q25", 1)],
  "When a bipolar junction transistor is operating in the saturation mode, which one of the following statements is TRUE about the state of its collector-base (CB) and the base-emitter (BE) junctions?",
  ["The CB junction is forward biased and the BE junction is reverse biased.", "The CB junction is reverse biased and the BE junction is forward biased.", "Both the CB and BE junctions are forward biased.", "Both the CB and BE junctions are reverse biased."], "C",
  """**Idea:** Four modes from the two junction biases.

**Steps:** Saturation: **both forward biased** ($V_{CE} \\approx 0.2$ V).

**Trap:** (B) is the active (amplifier) region.

**Also remember:** cut-off: both reverse; reverse-active: CB forward, BE reverse.""")

Q(TR, "aegcl-2023-63", "ad6-bjt", [("AEGCL-2023", 63, 1.5)],
  "An amplifier has a voltage gain of 15 dB. If the input signal voltage is 0.8 V, the output voltage is",
  ["4.5 V", "4.0 V", "8.0 V", "12.0 V"], "A",
  """**Idea:** Voltage gain in dB $= 20\\log_{10}(V_o/V_i)$.

**Steps:** $V_o/V_i = 10^{15/20} = 5.62$ → $V_o = 0.8\\times5.62 = $ **4.5 V**.

**Trap:** Using $10\\log$ (power) gives 25.3.

**Also remember:** 6 dB ≈ ×2 voltage; 20 dB = ×10.""", nature="NUMERICAL")

Q(TR, "gate-2022-30", "ad6-bjt", [("GATE-2022", 30, 1)],
  "If only 5 % of the supplied power to a cable reaches the output terminal, the power loss in the cable, in decibels, is (round off to nearest integer)",
  ["5", "10", "13", "26"], "C",
  """**Idea:** Power ratio in dB $= 10\\log_{10}(P_1/P_2)$.

**Steps:** $10\\log(1/0.05) = 10\\log20 = $ **13 dB**.

**Trap:** Using $20\\log$ (26 dB) for a power ratio.

**Also remember:** 3 dB = half power.""", nature="NUMERICAL", typ="NAT", nat=(13, 13))

Q(TR, "gate-2019-16", "ad6-mosfet-feedback", [("GATE-2019", 16, 1)],
  "Given $V_{GS}$ is the gate-source voltage, $V_{DS}$ is the drain-source voltage, and $V_{TH}$ is the threshold voltage of an enhancement type NMOS transistor, the conditions for the transistor to be biased in saturation are",
  ["$V_{GS} < V_{TH}$; $V_{DS} \\ge V_{GS} - V_{TH}$", "$V_{GS} > V_{TH}$; $V_{DS} \\ge V_{GS} - V_{TH}$", "$V_{GS} > V_{TH}$; $V_{DS} \\le V_{GS} - V_{TH}$", "$V_{GS} < V_{TH}$; $V_{DS} \\le V_{GS} - V_{TH}$"], "B",
  """**Idea:** The channel must exist, and be pinched off at the drain.

**Steps:** **$V_{GS} > V_{TH}$** and **$V_{DS} \\ge V_{GS} - V_{TH}$**.

**Trap:** (C) is the triode (linear) region.

**Also remember:** in saturation $I_D = \\frac12k(V_{GS} - V_{TH})^2$, independent of $V_{DS}$ (ideally).""", status="UNVERIFIED")

Q(TR, "gate-2020-14", "ad6-mosfet-feedback", [("GATE-2020", 14, 1)],
  "A common-source amplifier with a drain resistance $R_D = 4.7$ kΩ is powered using a 10 V power supply. Assuming that the transconductance $g_m$ is 520 µA/V, the voltage gain of the amplifier is closest to",
  ["−2.44", "−1.22", "1.22", "2.44"], "A",
  """**Idea:** CS gain $= -g_mR_D$ (ignoring $r_o$).

**Steps:** $-520\\times10^{-6}\\times4700 = $ **−2.44**.

**Trap:** The supply voltage is not needed; CS is inverting.

**Also remember:** CE BJT: $A_v = -g_mR_C$, $g_m = I_C/V_T$.""", nature="NUMERICAL")

Q(TR, "gate-2025-16", "ad6-mosfet-feedback", [("GATE-2025", 16, 1)],
  "Which one of the following statements is true about the small signal voltage gain of a MOSFET based single stage amplifier?",
  ["Common source and common gate amplifiers are both inverting amplifiers", "Common source and common gate amplifiers are both non-inverting amplifiers", "Common source amplifier is inverting and common gate amplifier is non-inverting amplifier", "Common source amplifier is non-inverting and common gate amplifier is inverting amplifier"], "C",
  """**Idea:** Where the input goes decides the sign.

**Steps:** CS: input at gate, output at drain → $-g_mR_D$ (**inverting**). CG: input at source → $+g_mR_D$ (**non-inverting**).

**Trap:** Common drain (follower) is non-inverting with gain ≈ 1.

**Also remember:** BJT: CE inverting, CB and CC non-inverting.""")

Q(TR, "gate-2022-12", "ad6-mosfet-feedback", [("GATE-2022", 12, 1)],
  "For an ideal MOSFET biased in saturation, the magnitude of the small signal current gain for a common drain amplifier is",
  ["0", "1", "100", "infinite"], "D",
  """**Idea:** An ideal MOSFET gate draws **no current**.

**Steps:** Current gain $= i_{out}/i_{in}$ with $i_{in} = 0$ → **infinite**.

**Trap:** Voltage gain of a common drain is ≈ 1; current gain is not.

**Also remember:** common drain = source follower: high input, low output impedance (buffer).""")

Q(TR, "gate-2019-17", "ad6-mosfet-feedback", [("GATE-2019", 17, 1)],
  "A current controlled current source (CCCS) has an input impedance of 10 Ω and output impedance of 100 kΩ. When this CCCS is used in a negative feedback closed loop with a loop gain of 9, the closed loop output impedance is",
  ["10 Ω", "100 Ω", "100 kΩ", "1000 kΩ"], "D",
  """**Idea:** A current amplifier samples output **current** (series at output) → feedback **raises** output impedance by $(1 + T)$.

**Steps:** $100\\text{ k}\\times(1 + 9) = $ **1000 kΩ**. (Input impedance falls to 1 Ω: shunt mixing.)

**Trap:** Dividing instead of multiplying.

**Also remember:** voltage sampling (shunt) lowers output impedance; series mixing raises input impedance.""", nature="NUMERICAL")

Q(TR, "gate-2013-13", "ad6-mosfet-feedback", [("GATE-2013", 13, 1)],
  "In a feedback network, an amplifier of gain $A_0$ has its output voltage $v_{out}$ sampled, and a fraction $v_f = kv_{out}$ is subtracted in series from the input voltage. If the feedback factor k is increased, then the",
  ["input impedance increases and output impedance decreases", "input impedance increases and output impedance also increases", "input impedance decreases and output impedance also decreases", "input impedance decreases and output impedance increases"], "A",
  """**Idea:** This is series–shunt (voltage) feedback: series at input, shunt (voltage sampling) at output.

**Steps:** $Z_{in}\\times(1 + kA_0)$ ↑, $Z_{out}\\div(1 + kA_0)$ ↓. More $k$ → **input up, output down**.

**Trap:** Mixing up the type of feedback.

**Also remember:** this is the ideal voltage amplifier (op-amp non-inverting stage).""", status="UNVERIFIED")

# ---------------- transducers ----------------
Q(TD, "apgcl-2023-66", "me6-transducers", [("APGCL-2023", 66, 1.5)],
  "A metal strain gauge has a gauge factor of two and its normal resistance is 120 Ω. It undergoes a strain of $10^{-6}$. The value of change of resistance in response to the strain is",
  ["240 Ω", "$2\\times10^{-6}$ Ω", "$24\\times10^{-5}$ Ω", "$1.2\\times10^{-4}$ Ω"], "C",
  """**Idea:** Gauge factor $G = \\dfrac{\\Delta R/R}{\\varepsilon}$.

**Steps:** $\\Delta R = GR\\varepsilon = 2\\times120\\times10^{-6} = 2.4\\times10^{-4} = $ **$24\\times10^{-5}$ Ω**.

**Trap:** Forgetting $\\varepsilon$ (240 Ω).

**Also remember:** metal gauges $G \\approx 2$; semiconductor gauges up to ~150 (but temperature-sensitive).""", nature="NUMERICAL", status="UNVERIFIED")

Q(TD, "gate-1997-1-7", "me6-transducers", [("GATE-1997", "1.7", 1)],
  "In an LVDT, the two secondary voltages",
  ["are independent of the core position", "vary unequally depending on the core position", "vary equally depending on the core position", "are always in phase quadrature"], "B",
  """**Idea:** The secondaries are connected in series opposition; the core position decides how much flux links each.

**Steps:** Moving the core raises one secondary voltage and lowers the other → they **vary unequally**; the difference is the output.

**Trap:** At the null (centre) they are equal, but not in general.

**Also remember:** the output phase flips by 180° as the core crosses the null → direction is known.""")

Q(TD, "apdcl-2023-99-thermocouple", "me6-transducers", [("APDCL-2023", 99, 1.5)],
  "Which of the following types of instrument is used to measure very small currents of high frequency?",
  ["Induction type instrument", "Dynamometer type instrument", "Permanent magnet moving-coil type instrument", "Thermocouple type instrument"], "D",
  """**Idea:** Heating ($I^2R$) depends on rms value at **any** frequency.

**Steps:** A **thermocouple instrument** (heater + thermocouple + PMMC meter) reads true rms up to RF.

**Trap:** PMMC alone reads only DC (average).

**Also remember:** thermocouple = two different metals; emf ∝ temperature difference (Seebeck effect).""")
