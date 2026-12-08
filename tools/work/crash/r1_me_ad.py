from r1_lib import Q
M = ("measurements", "03-power-energy")
TW, WC, PH, EM = ("power-measurement-blondel-two-wattmeter-120", "wattmeter-connections-errors-86",
                  "wattmeter-calibration-phantom-loading-2", "energy-meter-constant-rev-kwh-3")

Q(M, "gate-2009-1", WC, [("GATE-2009", 1, 1), ("APGCL-2023", 71, 1.5)],
  "The pressure coil of a dynamometer type wattmeter is",
  ["highly inductive", "highly resistive", "purely resistive", "purely inductive"], "B",
  """**Idea:** The pressure-coil current must be in phase with the voltage.

**Steps:** A large series resistance makes the coil **highly resistive** (its small inductance remains, so not purely resistive).

**Trap:** "Purely resistive" is the ideal, not the real coil.

**Also remember:** the leftover inductance causes error at low power factor.""")

Q(M, "gate-2010-8", WC, [("GATE-2010", 8, 1)],
  "A wattmeter is connected as shown in the figure. The wattmeter reads\n\n![Wattmeter with loads Z1 and Z2](fig:q-gate2010-08)",
  ["zero always", "total power consumed by $Z_1$ and $Z_2$", "power consumed by $Z_1$", "power consumed by $Z_2$"], "D",
  """**Idea:** A wattmeter reads (pressure-coil voltage) × (current-coil current) × cos(angle between them).

**Steps:** The current coil carries the series current of $Z_1$ and $Z_2$; the pressure coil is across $Z_2$ only. So it reads the **power in $Z_2$**.

**Trap:** The current coil sees both loads, but the voltage is only that of $Z_2$.

**Also remember:** always find which voltage the pressure coil sees.""")

Q(M, "gate-2011-10", WC, [("GATE-2011", 10, 1)],
  "Consider the following statements:\n\n(i) The compensating coil of a low power factor wattmeter compensates the effect of the impedance of the current coil.\n\n(ii) The compensating coil of a low power factor wattmeter compensates the effect of the impedance of the voltage coil circuit.",
  ["(i) is true but (ii) is false", "(i) is false but (ii) is true", "both (i) and (ii) are true", "both (i) and (ii) are false"], "B",
  """**Idea:** When the pressure coil is connected on the load side, the current coil also carries the pressure-coil current, so the meter reads extra power.

**Steps:** The compensating coil carries that same pressure-coil current in the opposite sense and cancels it. It corrects the **voltage-coil circuit** effect: (ii) true, (i) false.

**Trap:** The current-coil loss is not compensated this way.

**Also remember:** LPF wattmeters also have a low-resistance pressure circuit and a capacitor to cancel coil inductance.""")

Q(M, "gate-2012-25", WC, [("GATE-2012", 25, 1)],
  "For a load, the voltage and current are $v(t) = E_1\\sin(\\omega t) + E_3\\sin(3\\omega t)$ and $i(t) = I_1\\sin(\\omega t - \\phi_1) + I_3\\sin(3\\omega t - \\phi_3) + I_5\\sin(5\\omega t)$. The average power measured by the wattmeter is",
  ["$\\frac12 E_1I_1\\cos\\phi_1$", "$\\frac12[E_1I_1\\cos\\phi_1 + E_1I_3\\cos\\phi_3 + E_1I_5]$",
   "$\\frac12[E_1I_1\\cos\\phi_1 + E_3I_3\\cos\\phi_3]$", "$\\frac12[E_1I_1\\cos\\phi_1 + E_3I_1\\cos\\phi_1]$"], "C",
  """**Idea:** Only voltage and current of the **same frequency** give average power.

**Steps:** 1st: $\\frac12E_1I_1\\cos\\phi_1$; 3rd: $\\frac12E_3I_3\\cos\\phi_3$; 5th: no voltage, so no power. Sum: **option C**.

**Trap:** Cross terms (like $E_1I_3$) average to zero.

**Also remember:** harmonic current alone (no harmonic voltage) adds to rms current but not to power: low power factor.""",
  nature="NUMERICAL")

Q(M, "gate-2014-s1-19", TW, [("GATE-2014", "S1-Q19", 1), ("APGCL-2023", 69, 1.5)],
  "Power consumed by a balanced 3-phase, 3-wire load is measured by the two wattmeter method. The first wattmeter reads twice that of the second. Then the load impedance angle in radians is",
  ["$\\pi/12$", "$\\pi/8$", "$\\pi/6$", "$\\pi/3$"], "C",
  """**Idea:** $\\tan\\phi = \\sqrt3\\,\\dfrac{W_1 - W_2}{W_1 + W_2}$.

**Steps:** $W_1 = 2W_2$: $\\tan\\phi = \\sqrt3\\cdot\\dfrac13 = \\dfrac{1}{\\sqrt3}$, $\\phi = 30^\\circ = $ **$\\pi/6$**.

**Trap:** Forgetting the $\\sqrt3$ gives $\\tan\\phi = 1/3$.

**Also remember:** equal readings: pf 1; one reads zero: pf 0.5; one negative: pf below 0.5.""",
  nature="NUMERICAL")

Q(M, "gate-2014-s2-20", TW, [("GATE-2014", "S2-Q20", 1)],
  "While measuring power of a three-phase balanced load by the two-wattmeter method, the readings are 100 W and 250 W. The power factor of the load is",
  ["0.60", "0.707", "0.803", "0.866"], "C",
  """**Idea:** $\\tan\\phi = \\sqrt3\\,\\dfrac{W_1-W_2}{W_1+W_2}$.

**Steps:** $\\tan\\phi = 1.732\\times150/350 = 0.742$, $\\phi = 36.6^\\circ$, pf $= $ **0.803**.

**Trap:** Using $W_2/W_1$ directly.

**Also remember:** total power $= W_1 + W_2 = 350$ W.""",
  nature="NUMERICAL", nat=(0.79, 0.81), typ="NAT")

Q(M, "gate-2014-s3-19", WC, [("GATE-2014", "S3-Q19", 1)],
  "An LPF wattmeter of power factor 0.2 has three voltage settings 300 V, 150 V and 75 V, and two current settings 5 A and 10 A. The full scale reading is 150. If the wattmeter is used with 150 V voltage setting and 10 A current setting, the multiplying factor of the wattmeter is",
  ["1", "2", "4", "5"], "B",
  """**Idea:** Full-scale power of an LPF meter $= V\\cdot I\\cdot \\text{pf}$.

**Steps:** $150\\times10\\times0.2 = 300$ W on a 150-division scale: factor **2**.

**Trap:** Forgetting the rated pf (0.2) gives 10.

**Also remember:** LPF meters are used for no-load (OC) tests of transformers.""",
  nature="NUMERICAL", nat=(2, 2), typ="NAT")

Q(M, "gate-2015-s2-16", TW, [("GATE-2015", "S2-Q16", 1)],
  "A 3-phase balanced load which has a power factor of 0.707 is connected to a balanced supply. The power consumed by the load is 5 kW. The power is measured by the two-wattmeter method. The readings of the two wattmeters are",
  ["3.94 kW and 1.06 kW", "2.50 kW and 2.50 kW", "5.00 kW and 0.00 kW", "2.96 kW and 2.04 kW"], "A",
  """**Idea:** $W_1 + W_2 = P$ and $W_1 - W_2 = \\dfrac{P\\tan\\phi}{\\sqrt3}$.

**Steps:** $\\phi = 45^\\circ$: $W_1 - W_2 = 5/1.732 = 2.887$. So $W_1 = 3.94$, $W_2 = 1.06$ kW: **option A**.

**Trap:** Option C is pf 0.5.

**Also remember:** $W_1 = VI\\cos(30^\\circ - \\phi)$, $W_2 = VI\\cos(30^\\circ + \\phi)$.""",
  nature="NUMERICAL", status="OFFICIAL_KEY")

Q(M, "gate-2018-5", TW, [("GATE-2018", 5, 1), ("AEGCL-2023", 58, 1.5), ("FOREST-2025", 18, 1)],
  "Two wattmeter method is used for measurement of power in a balanced three-phase load supplied from a balanced three-phase system. If one of the wattmeters reads half of the other (both positive), then the power factor of the load is",
  ["0.532", "0.632", "0.707", "0.866"], "D",
  """**Idea:** Same as "one reads twice the other".

**Steps:** $\\tan\\phi = \\sqrt3\\cdot\\frac13$, $\\phi = 30^\\circ$, pf $= $ **0.866**.

**Trap:** None; learn this pair by heart: ratio 2:1 means pf 0.866.

**Also remember:** ratio 1:0 (one zero) means pf 0.5.""",
  nature="NUMERICAL", asked=["APSC Forest Ranger (Electrical) 2025 Q18, word for word."])

Q(M, "gate-1997-1-5", WC, [("GATE-1997", "1.5", 1), ("AEPHE-2024", 20, 1)],
  "A dynamometer type wattmeter responds to the",
  ["average value of active power", "average value of reactive power", "peak value of active power", "peak value of reactive power"], "A",
  """**Idea:** The moving system cannot follow the double-frequency torque, so it settles at the average.

**Steps:** Average of $vi$ = **average active power**.

**Trap:** Reactive power averages to zero in $vi$.

**Also remember:** it reads correctly on both AC and DC.""",
  asked=["APSC Assistant Engineer (PHE) 2024 Q20, word for word."])

Q(M, "gate-1999-1-11", WC, [("GATE-1999", "1.11", 1)],
  "Electrodynamic type wattmeters have large errors while measuring power in ac circuits at low power factor conditions, since the voltage across and the current through the",
  ["current coil are not in phase", "current coil are not in quadrature", "pressure coil are not in phase", "pressure coil are not in quadrature"], "C",
  """**Idea:** Pressure-coil inductance makes its current lag the voltage by a small angle $\\beta$.

**Steps:** Reading $\\propto \\cos(\\phi - \\beta)$ instead of $\\cos\\phi$; at low pf ($\\phi$ near 90°) this error is large. Cause: **pressure coil V and I not in phase**.

**Trap:** The current coil does not set the phase error.

**Also remember:** error $\\approx \\tan\\phi\\tan\\beta$, which grows fast as pf falls.""",
  asked=["APSC AEGCL 2023 Q60: the inductance of the pressure coil gives an error that is higher at lower power factor."])

Q(M, "gate-2001-1-16", EM, [("GATE-2001", "1.16", 1)],
  "If an energy meter disc makes 10 revolutions in 100 seconds when a load of 450 W is connected to it, the meter constant (in rev/kWh) is",
  ["1000", "500", "1600", "800"], "D",
  """**Idea:** Meter constant = revolutions per kWh.

**Steps:** Energy $= 0.45\\times100/3600 = 0.0125$ kWh. $10/0.0125 = $ **800 rev/kWh**.

**Trap:** Forgetting to change seconds to hours.

**Also remember:** revs $= K\\times P(\\text{kW})\\times t(\\text{h})$.""",
  nature="NUMERICAL")

Q(M, "gate-2001-1-17", TW, [("GATE-2001", "1.17", 1), ("APGCL-2023", 55, 1.5)],
  "The minimum number of wattmeter(s) required to measure 3-phase, 3-wire balanced or unbalanced power is",
  ["1", "2", "3", "4"], "B",
  """**Idea:** Blondel's theorem: $n$ wires need $n - 1$ wattmeters.

**Steps:** 3 wires: **2**.

**Trap:** One wattmeter works only for a balanced load.

**Also remember:** 3-phase 4-wire needs 3.""")

Q(M, "gate-2004-25", WC, [("GATE-2004", 25, 1)],
  "A wattmeter measures the power taken by a 200 V, 20 A, unity power factor load. Its current coil (0.02 Ω) carries the load current, and its voltage coil (1000 Ω) is connected across the supply, i.e. on the supply side of the current coil. The measured power compared to the load power will be",
  ["0.4 % less", "0.2 % less", "0.2 % more", "0.4 % more"], "C",
  """**Idea:** With the voltage coil on the supply side, the meter also reads the loss in its own current coil.

**Steps:** Extra $= I^2R_c = 20^2\\times0.02 = 8$ W. Load $= 4000$ W. Error $= 8/4000 = $ **0.2 % more**.

**Trap:** Counting the voltage-coil loss (40 W, 1 %) applies to the other connection.

**Also remember:** voltage coil on supply side suits high-impedance (low current) loads.""",
  nature="NUMERICAL", diff=2)

Q(M, "apdcl-2023-98", WC, [("APDCL-2023", 98, 1.5)],
  "The pressure coil of a wattmeter should be connected on the supply side of the current coil when",
  ["load impedance is high", "load impedance is low", "supply voltage is low", "none of the above"], "A",
  """**Idea:** On the supply side, the meter adds the current-coil loss $I^2R_c$.

**Steps:** This loss is small when the load current is small, i.e. **load impedance high**.

**Trap:** For a low-impedance (high-current) load, put the pressure coil on the load side.

**Also remember:** a compensated wattmeter removes the pressure-coil error.""")

Q(M, "apdcl-2023-2", PH, [("APDCL-2023", 2, 1.5)],
  "In calibration of a dynamometer type wattmeter by potentiometer, phantom loading is used because",
  ["the arrangement gives accurate results", "the power consumed during calibration is minimum",
   "the method gives quick results", "on-site calibration is possible"], "B",
  """**Idea:** Phantom (fictitious) loading feeds the current coil from a low-voltage, high-current source and the pressure coil from a separate normal-voltage, low-current source.

**Steps:** No real load takes full power, so the **power consumed is very small**.

**Trap:** Accuracy comes from the potentiometer, not from phantom loading.

**Also remember:** also used for testing energy meters.""")

Q(M, "jephe-2025-30", EM, [("JEPHE-2025", 30, 1)],
  "Creeping is the phenomenon that occurs in",
  ["ammeter", "voltmeter", "energy meter", "wattmeter"], "C",
  """**Idea:** Creeping is slow continuous rotation of the disc with no load current.

**Steps:** Happens in the induction **energy meter** (over-compensation for friction or overvoltage).

**Trap:** Indicating instruments have springs and cannot creep.

**Also remember:** cure: two holes drilled on opposite sides of the disc.""")

Q(M, "jephe-2025-35", TW, [("JEPHE-2025", 35, 1)],
  "In a three-phase balanced power measurement using the two-wattmeter method, one wattmeter reads 500 W and the other reads −500 W. The power factor of the three-phase load is",
  ["zero", "0.9 lagging", "0.5 lagging", "unity"], "A",
  """**Idea:** Total power $= W_1 + W_2$.

**Steps:** $500 - 500 = 0$, so the load takes no real power: pf **zero**.

**Trap:** A negative reading is real; do not drop the sign.

**Also remember:** pf 0 means $\\phi = 90^\\circ$, purely reactive load.""",
  nature="NUMERICAL")

Q(M, "eiped-2024-39", TW, [("EIPED-2024", 39, 1)],
  "If the readings of two wattmeters are equal and positive in the two-wattmeter method, the load power factor in a balanced 3-phase, 3-wire circuit will be",
  ["zero", "0.5", "0.866", "unity"], "D",
  """**Idea:** $\\tan\\phi = \\sqrt3(W_1 - W_2)/(W_1+W_2)$.

**Steps:** Equal readings: $\\tan\\phi = 0$, pf **unity**.

**Trap:** None.

**Also remember:** the four cases: equal → 1; 2:1 → 0.866; one zero → 0.5; equal and opposite → 0.""")

Q(M, "forest-2025-23", EM, [("FOREST-2025", 23, 1)],
  "An energy meter having a meter constant of 1200 rev per kWh is found to make 5 revolutions in 75 s. The load power is",
  ["1000 W", "500 W", "200 W", "100 W"], "C",
  """**Idea:** $P = \\dfrac{\\text{revs}}{K\\cdot t}$.

**Steps:** Energy $= 5/1200$ kWh in $75/3600$ h: $P = \\dfrac{5\\times3600}{1200\\times75} = 0.2$ kW $=$ **200 W**.

**Trap:** Forgetting seconds-to-hours.

**Also remember:** same formula as the meter-constant question, solved the other way.""",
  nature="NUMERICAL")

Q(M, "jephe-2025-28", EM, [("JEPHE-2025", 28, 1)],
  "A 230 V single-phase energy meter has a constant load current of 20 A at unity power factor. If the meter disc makes 2300 revolutions during 2 hours, the meter constant is",
  ["200 rev/kWh", "230 rev/kWh", "250 rev/kWh", "500 rev/kWh"], "C",
  """**Idea:** $K = \\text{revs}/\\text{kWh}$.

**Steps:** Energy $= 230\\times20\\times2 = 9.2$ kWh. $K = 2300/9.2 = $ **250 rev/kWh**.

**Trap:** None; watch kWh.

**Also remember:** the meter constant is printed on the energy meter nameplate.""",
  nature="NUMERICAL")

Q(M, "forest-2025-25", WC, [("FOREST-2025", 25, 1)],
  "A wattmeter has a full-scale range of 250 W. It has an error of ±1 % of true value. What would be the range of the reading if the true power is 1250 W?",
  ["1225.5 W to 1275.5 W", "1237.5 W to 1262.5 W", "1247.5 W to 1252.5 W", "1240 W to 1260 W"], "B",
  """**Idea:** Here the error is a percentage of the **true value**.

**Steps:** 1 % of 1250 $= 12.5$ W: **1237.5 W to 1262.5 W**.

**Trap:** Errors given as "% of full scale" are a fixed amount (here 2.5 W).

**Also remember:** full-scale error grows (as a %) at low readings; use the meter near full scale.""",
  nature="NUMERICAL")

# =========================== Analog: op-amps ===========================
A = ("analog-digital", "07-op-amps")
OB, OC, OF, OFB, OSAT, OW = ("op-amp-basics-ideal-gbw-instrumentation-amp-10", "op-amp-circuits-221", "op-amp-active-filters-9",
                             "op-amp-feedback-topologies-219", "op-amp-circuits-saturation-limiting-335", "oscillators-wien-bridge-250")

Q(A, "gate-2009-12", OFB, [("GATE-2009", 12, 1), ("AEPHE-2024", 48, 1)],
  "The nature of feedback in the op-amp circuit shown is\n\n![Op-amp circuit](fig:q-gate2009-12)",
  ["Current-Current feedback", "Voltage-Voltage feedback", "Current-Voltage feedback", "Voltage-Current feedback"], "B",
  """**Idea:** Name = (what is sampled at the output) – (what is mixed at the input).

**Steps:** The divider (2 kΩ, 1 kΩ) is across the output: it samples **voltage**. The fed-back voltage is in series with $v_{in}$ (input at + terminal): it mixes **voltage**. So **voltage-voltage** (series-shunt) feedback, the non-inverting amplifier.

**Trap:** Thinking of the 1 kΩ to ground as a current path.

**Also remember:** voltage-voltage feedback raises input impedance and lowers output impedance.""",
  asked=["APSC Assistant Engineer (PHE) 2024 Q48, the same circuit."])

Q(A, "gate-2010-21", OC, [("GATE-2010", 21, 1), ("FOREST-2025", 92, 1)],
  "Given that the op-amp is ideal, the output voltage $V_o$ is\n\n![Op-amp circuit](fig:q-gate2010-21)",
  ["4 V", "6 V", "7.5 V", "12.12 V"], "B",
  """**Idea:** Non-inverting amplifier: +2 V at the + input, $R$ to ground and $2R$ feedback.

**Steps:** Gain $= 1 + 2R/R = 3$. $V_o = 3\\times2 = $ **6 V** (inside the ±10 V supply, so no saturation).

**Trap:** Using the inverting gain ($-2$) gives −4 V.

**Also remember:** always check the output against the supply rails.""",
  nature="NUMERICAL", asked=["APSC Forest Ranger (Electrical) 2025 Q92, same circuit and options."])

Q(A, "gate-2011-11", OF, [("GATE-2011", 11, 1), ("APGCL-2023", 74, 1.5)],
  "A low-pass filter with a cut-off frequency of 30 Hz is cascaded with a high-pass filter with a cut-off frequency of 20 Hz. The resultant system of filters will function as",
  ["an all-pass filter", "an all-stop filter", "a band stop (band-reject) filter", "a band-pass filter"], "D",
  """**Idea:** In cascade, a frequency must pass **both** filters.

**Steps:** HPF passes above 20 Hz, LPF passes below 30 Hz: together 20 to 30 Hz, a **band-pass** filter.

**Trap:** If the HPF cut-off were above the LPF cut-off, nothing would pass (all-stop).

**Also remember:** band-stop is made by **adding** (in parallel) an LPF and HPF.""")

Q(A, "gate-2013-1", OC, [("GATE-2013", 1, 1)],
  "In the circuit shown below, what is the output voltage $V_{out}$ in volts if a silicon transistor Q and an ideal op-amp are used?\n\n![Circuit](fig:q-gate2013-01)",
  ["−15", "−0.7", "+0.7", "+15"], "B",
  """**Idea:** The transistor is in the feedback path; the − input stays at virtual ground (0 V).

**Steps:** Collector and base are both at 0 V. The 5 mA from the source flows into the collector and out of the emitter, so the base-emitter junction is forward biased: emitter $= 0 - 0.7$. $V_{out} = $ **−0.7 V**.

**Trap:** Thinking the op-amp saturates.

**Also remember:** this is the basic log amplifier: $V_{out}$ changes with $\\ln(I)$.""",
  nature="NUMERICAL", diff=2)

Q(A, "gate-2014-s1-22", OW, [("GATE-2014", "S1-Q22", 1)],
  "In the Wien bridge oscillator circuit shown in the figure, the bridge is balanced when\n\n![Wien bridge oscillator](fig:q-gate2014s1-22)",
  ["$\\dfrac{R_3}{R_4} = \\dfrac{R_1}{R_2}$, $\\omega = \\dfrac{1}{\\sqrt{R_1C_1R_2C_2}}$", "$\\dfrac{R_2}{R_1} = \\dfrac{C_2}{C_1}$, $\\omega = \\dfrac{1}{R_1C_1R_2C_2}$",
   "$\\dfrac{R_3}{R_4} = \\dfrac{R_1}{R_2} + \\dfrac{C_2}{C_1}$, $\\omega = \\dfrac{1}{\\sqrt{R_1C_1R_2C_2}}$", "$\\dfrac{R_3}{R_4} + \\dfrac{R_1}{R_2} = \\dfrac{C_2}{C_1}$, $\\omega = \\dfrac{1}{R_1C_1R_2C_2}$"], "C",
  """**Idea:** Wien network: series $R_1C_1$ and parallel $R_2C_2$.

**Steps:** At $\\omega = 1/\\sqrt{R_1C_1R_2C_2}$ the network has zero phase and gain $\\dfrac{1}{1 + R_1/R_2 + C_2/C_1}$. Balance needs amplifier gain $1 + R_3/R_4$ equal to its inverse: $R_3/R_4 = R_1/R_2 + C_2/C_1$: **option C**.

**Trap:** The frequency has a square root.

**Also remember:** for equal $R$ and $C$: $\\omega = 1/RC$ and gain needed $= 3$.""",
  diff=2)

Q(A, "gate-2014-s3-22", OC, [("GATE-2014", "S3-Q22", 1)],
  "An operational-amplifier circuit is shown in the figure. The output of the circuit for a given input $v_i$ is\n\n![Two op-amp circuit](fig:q-gate2014s3-22)",
  ["$-\\left(\\dfrac{R_2}{R_1}\\right)v_i$", "$-\\left(1+\\dfrac{R_2}{R_1}\\right)v_i$", "$\\left(1+\\dfrac{R_2}{R_1}\\right)v_i$", "$+V_{sat}$ or $-V_{sat}$"], "C",
  """**Idea:** The second op-amp is an inverter (gain −1). Its output is fed back to the **+** input of the first, so overall the loop is **negative** feedback.

**Steps:** First stage: $v_1 = A(v_+ - v_i)$, with $v_+ = \\frac{R_1}{R_1+R_2}v_o$ and $v_o = -v_1$. With $A\\to\\infty$: $v_+ = v_i$, so $v_o = $ **$(1 + R_2/R_1)v_i$**.

**Trap:** Seeing feedback to the + input and answering "saturation"; the inverter flips it to negative feedback.

**Also remember:** count sign inversions around the loop to tell positive from negative feedback.""",
  diff=2)

Q(A, "gate-2015-s1-17", OB, [("GATE-2015", "S1-Q17", 1), ("APDCL-2023", 10, 1.5)],
  "Of the four characteristics given below, which are the major requirements for an instrumentation amplifier?\n\nP. High common mode rejection ratio\n\nQ. High input impedance\n\nR. High linearity\n\nS. High output impedance",
  ["P, Q and R only", "P and R only", "P, Q and S only", "Q, R and S only"], "A",
  """**Idea:** An instrumentation amplifier amplifies a tiny differential signal from a sensor.

**Steps:** Needs high CMRR (reject noise), high input impedance (no loading of the sensor), high linearity. Output impedance should be **low**. So **P, Q and R**.

**Trap:** S is the opposite of what is wanted.

**Also remember:** made with three op-amps; gain set by one resistor.""",
  status="OFFICIAL_KEY")

Q(A, "gate-2015-s2-21", OF, [("GATE-2015", "S2-Q21", 1)],
  "The operational amplifier shown in the figure is ideal. The input voltage (in volt) is $V_i = 2\\sin(2\\pi\\times2000t)$. The amplitude of the output voltage $V_o$ (in volt) is\n\n![Circuit](fig:q-gate2015s2-21)",
  ["0.62", "1.25", "1.59", "2.00"], "B",
  """**Idea:** Inverting amplifier with $Z_f = 1\\,\\text{k}\\Omega \\parallel 0.1\\,\\mu\\text{F}$ (first-order low-pass).

**Steps:** $X_C = \\dfrac{1}{2\\pi\\cdot2000\\cdot10^{-7}} = 796\\ \\Omega$. $|Z_f| = \\dfrac{1000\\times796}{\\sqrt{1000^2+796^2}} = 623\\ \\Omega$. Gain $= 0.623$, amplitude $= 2\\times0.623 \\approx$ **1.25 V**.

**Trap:** Adding $R$ and $X_C$ directly instead of as a parallel combination.

**Also remember:** cut-off $f_c = 1/(2\\pi RC) = 1.59$ kHz; 2 kHz is just above it, so the gain (0.62) is a little below 0.707.""",
  nature="NUMERICAL", diff=2, status="OFFICIAL_KEY", nat=(1.1, 1.4), typ="NAT")

Q(A, "gate-2016-s2-2", OF, [("GATE-2016", "S2-Q2", 1), ("APDCL-2023", 9, 1.5)],
  "The circuit shown below is an example of a\n\n![Circuit](fig:q-gate2016s2-02)",
  ["low pass filter", "band pass filter", "high pass filter", "notch filter"], "A",
  """**Idea:** Inverting amplifier with $R_2 \\parallel C$ in feedback.

**Steps:** At low frequency $C$ is open: gain $-R_2/R_1$. At high frequency $C$ shorts the feedback: gain $\\to 0$. **Low pass**.

**Trap:** A capacitor in series with $R_1$ (input) would make it high pass.

**Also remember:** cut-off $= 1/(2\\pi R_2C)$.""")

Q(A, "gate-2018-15", OB, [("GATE-2018", 15, 1)],
  "The op-amp shown in the figure is ideal. The input impedance $v_{in}/i_{in}$ is given by\n\n![Circuit](fig:q-gate2018-15)",
  ["$Z\\dfrac{R_1}{R_2}$", "$-Z\\dfrac{R_2}{R_1}$", "$Z$", "$-Z\\dfrac{R_1}{R_1+R_2}$"], "B",
  """**Idea:** Virtual short: $v_- = v_+ = v_{in}$; the op-amp sets $v_o = v_{in}(1 + R_1/R_2)$.

**Steps:** $i_{in} = \\dfrac{v_{in} - v_o}{Z} = -\\dfrac{R_1}{R_2}\\dfrac{v_{in}}{Z}$, so $Z_{in} = $ **$-Z\\dfrac{R_2}{R_1}$** (a negative impedance converter).

**Trap:** No current enters the + terminal, so all of $i_{in}$ goes through $Z$.

**Also remember:** with $Z$ a capacitor this circuit makes a negative capacitance.""",
  nature="NUMERICAL", diff=2)

Q(A, "gate-2022-16", OSAT, [("GATE-2022", 16, 1)],
  "The steady state output $V_{out}$ of the circuit shown below will\n\n![Circuit](fig:q-gate2022-16)",
  ["saturate to $+V_{DD}$", "saturate to $-V_{EE}$", "become equal to 0.1 V", "become equal to −0.1 V"], "B",
  """**Idea:** The circuit is an integrator (only $C_1$ in feedback) with a +0.1 V DC input.

**Steps:** A constant input into an inverting integrator gives a ramp going **negative** without limit, so it saturates at **$-V_{EE}$**.

**Trap:** There is no resistor across $C_1$, so there is no finite DC gain.

**Also remember:** practical integrators put a large resistor across $C$ to limit DC gain.""")

Q(A, "gate-2025-17", OB, [("GATE-2025", 17, 1)],
  "Assuming ideal op-amps, the circuit represents a\n\n![Circuit](fig:q-gate2025-17)",
  ["summing amplifier", "difference amplifier", "logarithmic amplifier", "buffer"], "D",
  """**Idea:** The second op-amp is a voltage follower of $V_{out}$, and its output goes to the − input of the first op-amp.

**Steps:** First op-amp: $v_+ = V_{in}$ and $v_- = V_{out}$ (through the follower). Virtual short: $V_{out} = V_{in}$: a **buffer**.

**Trap:** Two op-amps do not make it a difference amplifier.

**Also remember:** a buffer has gain 1, very high input and very low output impedance.""")

Q(A, "gate-1997-1-9", OF, [("GATE-1997", "1.9", 1)],
  "A major advantage of active filters is that they can be realized without using",
  ["op-amps", "inductors", "resistors", "capacitors"], "B",
  """**Idea:** Op-amp + RC can give any filter response that an RLC network gives.

**Steps:** So bulky, costly **inductors** are avoided.

**Trap:** Active filters always use op-amps.

**Also remember:** active filters can also give gain and buffering.""")

Q(A, "gate-1997-1-14", OC, [("GATE-1997", "1.14", 1)],
  "A differentiator has a transfer function whose",
  ["phase increases linearly with frequency", "amplitude remains constant", "amplitude increases linearly with frequency", "amplitude decreases linearly with frequency"], "C",
  """**Idea:** $H(s) = -sRC$, so $|H(j\\omega)| = \\omega RC$.

**Steps:** **Amplitude rises linearly with frequency** (+20 dB/decade).

**Trap:** The phase is constant (90°), not linear.

**Also remember:** that is why differentiators amplify noise; an integrator does the opposite.""")

Q(A, "gate-2003-18", OC, [("GATE-2003", 18, 1)],
  "An ideal op-amp has $V_{in}$ applied to its − input through $R_1$ with $R_1$ as feedback, and $V_{in}$ also applied to its + input through $R$ with $C$ from the + input to ground. The maximum phase shift of the output $V_{out}$ with reference to the input $V_{in}$ is",
  ["0°", "−90°", "+90°", "±180°"], "D",
  """**Idea:** This is a first-order all-pass (phase shifter): $H = \\dfrac{1 - sRC}{1 + sRC}$, magnitude 1 at all frequencies.

**Steps:** Phase $= -2\\tan^{-1}(\\omega RC)$: 0° at low frequency, going to **180°** at high frequency.

**Trap:** The magnitude never changes, so it is not a filter in the usual sense.

**Also remember:** swapping $R$ and $C$ gives a phase-lead version (0 to +180°).""",
  diff=2)

Q(A, "aegcl-2023-62", OB, [("AEGCL-2023", 62, 1.5), ("JMAEGCL-2023", 88, 1)],
  "An operational amplifier possesses",
  ["very large input and output resistance", "very large input resistance and very small output resistance",
   "very small input and output resistance", "very small input resistance and very large output resistance"], "B",
  """**Idea:** An op-amp should draw no input current and drive any load.

**Steps:** **Very large input resistance, very small output resistance**.

**Trap:** None.

**Also remember:** ideal op-amp: infinite gain, infinite bandwidth, infinite CMRR, zero offset.""",
  asked=["APSC JM (AEGCL) 2023 Q88: an op-amp has very high gain, high input and low output impedance (all of the above)."])
