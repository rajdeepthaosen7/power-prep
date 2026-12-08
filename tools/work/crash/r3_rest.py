from r3_lib import Q
DR = ("power-electronics", "02-diode-rectifiers")
SS = ("electric-circuits", "06-sinusoidal-steady-state")
RS = ("electric-circuits", "07-resonance")
CD = ("electromagnetic-fields", "02-conductors-dielectrics-capacitance")

# ---------------- diode rectifiers ----------------
Q(DR, "gate-2022-32", "pe2-single-phase", [("GATE-2022", 32, 1)],
  "A single-phase full-bridge diode rectifier feeds a resistive load of 50 Ω from a 200 V, 50 Hz single phase AC supply. If the diodes are ideal, then the active power, in watts, drawn by the load is ______ (round off to nearest integer).",
  ["400", "648", "720", "800"], "D",
  """**Idea:** Full-wave rectified sine has the **same rms** as the AC input.

**Steps:** $V_{rms} = 200$ V → $P = 200^2/50 = $ **800 W**.

**Trap:** Using the average voltage ($0.9\\times200 = 180$ V) gives 648 W.

**Also remember:** a half-wave rectifier would give $V_m/2$ rms → half the power.""", nature="NUMERICAL", typ="NAT", nat=(800, 800))

Q(DR, "gate-2014-s1-24", "pe2-single-phase", [("GATE-2014", "S1-Q24", 1)],
  "A single-phase diode bridge rectifier is fed from a 230 V (rms), 50 Hz sinusoidal voltage source and supplies a 10 A constant current source load. If we want to replace the current source with a resistor so that the rms value of the current supplied by the voltage source remains unchanged, the value of the resistance (in ohms) is (assume diodes to be ideal)",
  ["11.5", "20.7", "23", "32.5"], "C",
  """**Idea:** With a constant 10 A load, the source current is a ±10 A **square wave**: rms 10 A.

**Steps:** With a resistor, source current is sinusoidal: rms $= 230/R$. Set $230/R = 10$ → **R = 23 Ω**.

**Trap:** Matching **average** current instead of rms.

**Also remember:** the square-wave source current has THD ≈ 48 %.""", nature="NUMERICAL", typ="NAT", nat=(23, 23))

Q(DR, "gate-2020-11", "pe2-single-phase", [("GATE-2020", 11, 1)],
  "A single-phase, full-bridge diode rectifier fed from a 230 V, 50 Hz sinusoidal source supplies a series combination of finite resistance, R, and a very large inductance, L. The two most dominant frequency components in the source current are:",
  ["50 Hz, 0 Hz", "50 Hz, 100 Hz", "50 Hz, 150 Hz", "150 Hz, 250 Hz"], "C",
  """**Idea:** Very large L → constant load current → source current is a **square wave**.

**Steps:** A square wave has only **odd** harmonics: 50 Hz (fundamental) then 150 Hz (3rd, one-third the size). **50 Hz, 150 Hz.**

**Trap:** 100 Hz is the **output** ripple, not in the source current.

**Also remember:** no DC in the AC source current of a bridge.""")

Q(DR, "gate-2004-28", "pe2-single-phase", [("GATE-2004", 28, 1)],
  "A full-wave rectifier uses a centre-tapped transformer 230 V / 50–0–50 V and two diodes D1 and D2, fed from 230 V, 50 Hz. The peak reverse voltage across the diodes D1 and D2 is",
  ["$100\\sqrt2$ V", "100 V", "$50\\sqrt2$ V", "50 V"], "A",
  """**Idea:** In a centre-tapped rectifier, the off diode sees the **whole** secondary voltage.

**Steps:** Each half: $50\\sqrt2$ V peak. PIV $= 2V_m = $ **$100\\sqrt2$ V**.

**Trap:** $50\\sqrt2$ is the PIV of a bridge rectifier diode.

**Also remember:** that is why bridges are preferred at high voltage.""", nature="NUMERICAL")

Q(DR, "jmapgcl-2023-87", "pe2-three-phase", [("JMAPGCL-2023", 88, 1)],
  "In a 3-phase, 50 Hz, full converter, the ripple frequency in output is",
  ["50 Hz", "100 Hz", "150 Hz", "300 Hz"], "D",
  """**Idea:** Ripple frequency $= p\\times f$, $p$ = pulse number.

**Steps:** 3-phase full (bridge) converter is **6-pulse**: $6\\times50 = $ **300 Hz**.

**Trap:** 150 Hz is the 3-pulse (half-wave) converter.

**Also remember:** higher pulse number → smaller, easier-to-filter ripple.""", nature="NUMERICAL")

# ---------------- sinusoidal steady state ----------------
Q(SS, "gate-2011-15", "ec6-phasors", [("GATE-2011", 15, 1)],
  "The voltage applied to a circuit is $100\\sqrt2\\cos(100\\pi t)$ volts and the circuit draws a current of $10\\sqrt2\\sin(100\\pi t + \\pi/4)$ amperes. Taking the voltage as the reference phasor, the phasor representation of the current in amperes is",
  ["$10\\sqrt2\\angle-\\pi/4$", "$10\\angle-\\pi/4$", "$10\\angle+\\pi/4$", "$10\\sqrt2\\angle+\\pi/4$"], "B",
  """**Idea:** Write both as cosines; phasors use **rms** values.

**Steps:** $\\sin(\\theta + \\pi/4) = \\cos(\\theta + \\pi/4 - \\pi/2) = \\cos(\\theta - \\pi/4)$. RMS $= 10$. **$10\\angle-\\pi/4$** A.

**Trap:** Forgetting the −90° between sine and cosine gives $+\\pi/4$.

**Also remember:** current lags voltage by 45° → R–L load.""")

Q(SS, "apdcl-2023-39", "ec6-phasors", [("APDCL-2023", 39, 1.5)],
  "A voltage $(3 + j4)$ V is applied across two impedances connected in parallel. If the currents through the impedances are $(1 + j1)$ A and $(0.2 - j0.6)$ A, then the total impedance of the circuit is",
  ["$3.2 + j4.5$ Ω", "$3.25 + j2.25$ Ω", "$2.25 + j3.5$ Ω", "None of these"], "B",
  """**Idea:** $Z = V/I_{total}$.

**Steps:** $I = 1.2 + j0.4$. $Z = \\dfrac{(3 + j4)(1.2 - j0.4)}{1.2^2 + 0.4^2} = \\dfrac{5.2 + j3.6}{1.6} = $ **$3.25 + j2.25$ Ω**.

**Trap:** Adding impedances instead of currents.

**Also remember:** multiply by the conjugate to divide complex numbers.""", nature="NUMERICAL")

Q(SS, "gate-2021-21", "ec6-phasors", [("GATE-2021", 21, 1)],
  "A signal generator having a source resistance of 50 Ω is set to generate a 1 kHz sinewave. Open circuit terminal voltage is 10 V peak-to-peak. Connecting a capacitor across the terminals reduces the voltage to 8 V peak-to-peak. The value of this capacitor is ______ µF. (Round off to 2 decimal places.)",
  ["1.59", "2.39", "3.18", "4.77"], "B",
  """**Idea:** Voltage divider of 50 Ω and $X_C$, with phasor (not simple) addition.

**Steps:** $\\dfrac{X_C}{\\sqrt{50^2 + X_C^2}} = 0.8$ → $0.36X_C^2 = 0.64\\times2500$ → $X_C = 66.67$ Ω. $C = \\dfrac{1}{2\\pi\\times1000\\times66.67} = $ **2.39 µF**.

**Trap:** Ordinary divider $X_C/(50 + X_C) = 0.8$ gives 200 Ω (wrong: R and C are 90° apart).

**Also remember:** $|R + jX| = \\sqrt{R^2 + X^2}$.""", nature="NUMERICAL", typ="NAT", nat=(2.37, 2.41))

Q(SS, "jmapgcl-2023-98", "ec6-phasors", [("JMAPGCL-2023", 98, 1)],
  "The reactance offered by a capacitor to alternating current of 50 Hz is 5 Ω. If frequency is decreased to 25 Hz, the reactance becomes",
  ["20 Ω", "5 Ω", "10 Ω", "2.5 Ω"], "C",
  """**Idea:** $X_C = \\dfrac{1}{2\\pi fC}$ — inversely proportional to $f$.

**Steps:** Half the frequency → double the reactance: **10 Ω**.

**Trap:** Inductive reactance would halve (2.5 Ω).

**Also remember:** at DC ($f = 0$) a capacitor is an open circuit.""", nature="NUMERICAL")

Q(SS, "jmaegcl-2023-22", "ec6-power", [("JMAEGCL-2023", 22, 1)],
  "The correct expression for electrical power in a balanced 3-phase system is",
  ["$3V_LI_L$", "$\\sqrt3V_LI_L\\cos\\phi$", "$3V_LI_L\\cos\\phi$", "$\\sqrt3V_LI_L$"], "B",
  """**Idea:** $P = 3V_{ph}I_{ph}\\cos\\phi$, and for star or delta this equals $\\sqrt3V_LI_L\\cos\\phi$.

**Steps:** **$\\sqrt3V_LI_L\\cos\\phi$** ($\\phi$ = angle between **phase** voltage and **phase** current).

**Trap:** $\\sqrt3V_LI_L$ is apparent power (VA).

**Also remember:** reactive power $Q = \\sqrt3V_LI_L\\sin\\phi$.""")

Q(SS, "gate-2001-1-2", "ec6-power", [("GATE-2001", "1.2", 1), ("AEPHE-2024", 7, 1)],
  "Two incandescent light bulbs of 40 W and 60 W rating are connected in series across the mains. Then",
  ["the bulbs together consume 100 W", "the bulbs together consume 50 W", "the 60 W bulb glows brighter", "the 40 W bulb glows brighter"], "D",
  """**Idea:** $R = V^2/P$: the 40 W bulb has the **larger** resistance.

**Steps:** In series the same current flows; power $I^2R$ is larger in the larger $R$ → **40 W bulb is brighter**. Total power $= \\dfrac{V^2}{R_1 + R_2} = 24$ W, less than either rating.

**Trap:** In parallel the 60 W bulb would be brighter.

**Also remember:** $R_{40} = 1.5R_{60}$.""")

Q(SS, "jephe-2025-43", "ec6-power", [("JEPHE-2025", 43, 1)],
  "An a.c. source of 200 V r.m.s. supplies active power of 600 W and reactive power of 800 VAR. The r.m.s. current drawn from the source is",
  ["3 A", "4 A", "5 A", "7 A"], "C",
  """**Idea:** $S = \\sqrt{P^2 + Q^2}$ and $S = VI$.

**Steps:** $S = \\sqrt{600^2 + 800^2} = 1000$ VA → $I = 1000/200 = $ **5 A** (pf $= 0.6$).

**Trap:** $(600 + 800)/200 = 7$ A adds P and Q directly.

**Also remember:** power triangle: $P = S\\cos\\phi$, $Q = S\\sin\\phi$.""", nature="NUMERICAL", status="UNVERIFIED")

Q(SS, "jmapgcl-2023-11", "ec6-power", [("JMAPGCL-2023", 12, 1)],
  "For a sinusoidal waveform, the ratio of average (over a half cycle) to r.m.s. value is",
  ["$\\dfrac{2\\sqrt2}{\\pi}$", "$\\dfrac{\\pi}{2\\sqrt2}$", "$\\dfrac{2}{\\pi}$", "$\\dfrac{1}{\\sqrt2}$"], "A",
  """**Idea:** $V_{avg} = \\dfrac{2V_m}{\\pi}$, $V_{rms} = \\dfrac{V_m}{\\sqrt2}$.

**Steps:** $\\dfrac{2V_m/\\pi}{V_m/\\sqrt2} = $ **$\\dfrac{2\\sqrt2}{\\pi} = 0.9$**.

**Trap:** (B) is the form factor (rms/average = 1.11).

**Also remember:** crest (peak) factor $= \\sqrt2 = 1.414$.""", status="UNVERIFIED")

# ---------------- resonance ----------------
Q(RS, "jmaegcl-2023-14", "ec7-series", [("JMAEGCL-2023", 14, 1)],
  "Which of the following statements is correct regarding a resonant R-L-C series circuit?",
  ["Resonant frequency is $\\omega = \\sqrt{LC}$", "Impedance of the circuit is minimum and equal to the resistance R under resonance", "Current is minimum in the circuit under resonance", "Power factor of the circuit is zero under resonance"], "B",
  """**Idea:** At series resonance $X_L = X_C$, so they cancel.

**Steps:** $Z = R$ (**minimum**) → current **maximum**, pf = 1. **(B)**.

**Trap:** $\\omega_0 = 1/\\sqrt{LC}$, not $\\sqrt{LC}$.

**Also remember:** parallel resonance is the opposite: impedance maximum, current minimum.""", status="UNVERIFIED",
  asked=["JE PHE 2025 Q48 (power factor of a series RLC circuit at resonance: unity)"])

Q(RS, "gate-1999-1-9", "ec7-series", [("GATE-1999", "1.9", 1)],
  "A series R-L-C circuit when excited by a 10 V sinusoidal voltage source of variable frequency, exhibits resonance at 100 Hz and has a 3 dB bandwidth of 5 Hz. The voltage across the inductor L at resonance is",
  ["10 V", "$10\\sqrt2$ V", "$10/\\sqrt2$ V", "200 V"], "D",
  """**Idea:** $Q = f_0/BW$, and at resonance $V_L = V_C = QV$.

**Steps:** $Q = 100/5 = 20$ → $V_L = 20\\times10 = $ **200 V**.

**Trap:** Thinking no element can exceed the source voltage.

**Also remember:** this voltage magnification is why series resonance is dangerous in power circuits.""", nature="NUMERICAL")

Q(RS, "gate-2001-1-1", "ec7-series", [("GATE-2001", "1.1", 1)],
  "In a series RLC circuit at resonance, the magnitude of the voltage developed across the capacitor",
  ["is always zero", "can never be greater than the input voltage", "can be greater than the input voltage, however, it is 90° out of phase with the input voltage", "can be greater than the input voltage, and is in phase with the input voltage"], "C",
  """**Idea:** At resonance the current is in phase with the input voltage.

**Steps:** $V_C = I/(j\\omega C)$ lags the current by 90° and has magnitude $QV$ → **can exceed the input, 90° out of phase** **(C)**.

**Trap:** (D): only $V_R$ is in phase with the input.

**Also remember:** $V_L$ and $V_C$ are equal and opposite, so they cancel.""")

Q(RS, "gate-2022-28", "ec7-parallel-q", [("GATE-2022", 28, 1)],
  "A network has a resonant frequency of 150 kHz and a bandwidth of 600 Hz. The Q-factor of the network is ______ (round off to nearest integer).",
  ["25", "150", "250", "600"], "C",
  """**Idea:** $Q = \\dfrac{f_0}{BW}$.

**Steps:** $150000/600 = $ **250**.

**Trap:** Using kHz and Hz mixed up.

**Also remember:** high Q → narrow bandwidth → sharp selectivity.""", nature="NUMERICAL", typ="NAT", nat=(250, 250))

Q(RS, "gate-2022-27", "ec7-parallel-q", [("GATE-2022", 27, 1)],
  "An inductor having a Q-factor of 60 is connected in series with a capacitor having a Q-factor of 240. The overall Q-factor of the circuit is ______ (round off to nearest integer).",
  ["48", "60", "150", "300"], "A",
  """**Idea:** Losses add, so $\\dfrac1Q$ values add (like resistors in parallel).

**Steps:** $\\dfrac1Q = \\dfrac1{60} + \\dfrac1{240} = \\dfrac{5}{240}$ → **Q = 48**.

**Trap:** Adding Q values (300) or averaging (150).

**Also remember:** the overall Q is always below the smaller one.""", nature="NUMERICAL", typ="NAT", nat=(48, 48))

# ---------------- conductors, dielectrics, capacitance ----------------
Q(CD, "gate-2015-s2-19", "ef2-dielectrics", [("GATE-2015", "S2-Q19", 1)],
  "Two semi-infinite dielectric regions are separated by a plane boundary at $y = 0$. The dielectric constants of region 1 ($y < 0$) and region 2 ($y > 0$) are 2 and 5, respectively. Region 1 has uniform electric field $\\vec E = 3\\hat a_x + 4\\hat a_y + 2\\hat a_z$. The electric field in region 2 is",
  ["$3\\hat a_x + 1.6\\hat a_y + 2\\hat a_z$", "$1.2\\hat a_x + 4\\hat a_y + 2\\hat a_z$", "$1.2\\hat a_x + 4\\hat a_y + 0.8\\hat a_z$", "$3\\hat a_x + 10\\hat a_y + 0.8\\hat a_z$"], "A",
  """**Idea:** Tangential $E$ is continuous; normal $D$ is continuous (no surface charge).

**Steps:** Normal is $y$. $E_x = 3$, $E_z = 2$ unchanged. $2\\times4 = 5E_{y2}$ → $E_{y2} = 1.6$. **$3\\hat a_x + 1.6\\hat a_y + 2\\hat a_z$**.

**Trap:** Scaling the tangential parts.

**Also remember:** the field bends **away** from the normal entering the higher-ε region.""", nature="NUMERICAL")

Q(CD, "gate-2014-s1-14", "ef2-dielectrics", [("GATE-2014", "S1-Q14", 1)],
  "The undesirable property of an electrical insulating material is",
  ["high dielectric strength", "high relative permittivity", "high thermal conductivity", "high insulation resistivity"], "B",
  """**Idea:** An insulator should block current, withstand voltage and get rid of heat.

**Steps:** High permittivity raises **capacitance** and charging current, and dielectric loss. → **high relative permittivity** is undesirable (for cable/line insulation).

**Trap:** High thermal conductivity is good: it carries heat away.

**Also remember:** capacitor dielectrics are the exception — there high $\\varepsilon_r$ is wanted.""",
  asked=["JM APGCL 2023 Q91 (moisture in insulation increases dielectric loss)"])

Q(CD, "forest-2025-24", "ef2-dielectrics", [("FOREST-2025", 24, 1)],
  "A practical capacitor is represented by a capacitance C in parallel with a resistance R. The value of the dissipation factor $\\tan\\delta$ is",
  ["$\\omega CR$", "$\\omega^2CR$", "$\\dfrac{1}{\\omega^2CR}$", "$\\dfrac{1}{\\omega CR}$"], "D",
  """**Idea:** $\\tan\\delta = \\dfrac{I_R}{I_C}$ for the parallel model.

**Steps:** $I_R = V/R$, $I_C = V\\omega C$ → **$\\tan\\delta = \\dfrac{1}{\\omega CR}$**.

**Trap:** For the **series** model it is $\\omega CR$.

**Also remember:** Schering bridge measures $\\tan\\delta$ of insulation.""")

Q(CD, "gate-2018-10", "ef2-conductors", [("GATE-2018", 10, 1)],
  "A positive charge of 1 nC is placed at (0, 0, 0.2) where all dimensions are in metres. Consider the x–y plane to be a conducting ground plane. Take $\\varepsilon_0 = 8.85\\times10^{-12}$ F/m. The z component of the E field at (0, 0, 0.1) is closest to",
  ["−899.18 V/m", "899.18 V/m", "−999.09 V/m", "999.09 V/m"], "C",
  """**Idea:** Method of images: replace the plane with −1 nC at (0, 0, −0.2).

**Steps:** $k = 1/4\\pi\\varepsilon_0 = 8.99\\times10^9$. Real charge (0.1 m above the point) pushes down: $-k\\times10^{-9}/0.01 = -899.2$. Image (0.3 m below) pulls down: $-k\\times10^{-9}/0.09 = -99.9$. $E_z = $ **−999.09 V/m**.

**Trap:** Forgetting the image (−899.18).

**Also remember:** the image makes the plane's potential zero.""", nature="NUMERICAL")

Q(CD, "gate-2019-20", "ef2-capacitance", [("GATE-2019", 20, 1)],
  "A co-axial cylindrical capacitor has dielectric with relative permittivity $\\varepsilon_{r1} = 2$. When one-fourth portion of the dielectric (a 90° sector running the full length) is replaced with another dielectric of relative permittivity $\\varepsilon_{r2}$, the capacitance is doubled. The value of $\\varepsilon_{r2}$ is",
  ["4", "6", "8", "10"], "D",
  """**Idea:** Sectors side by side see the same voltage → capacitors in **parallel**.

**Steps:** $C \\propto \\frac34\\varepsilon_{r1} + \\frac14\\varepsilon_{r2}$. Need $= 2\\times\\varepsilon_{r1} = 4$: $1.5 + \\varepsilon_{r2}/4 = 4$ → **$\\varepsilon_{r2} = 10$**.

**Trap:** Treating the sectors as series layers.

**Also remember:** layers (radial or along the field) → series; side-by-side → parallel.""", nature="NUMERICAL", typ="NAT", nat=(10, 10), status="UNVERIFIED")

Q(CD, "gate-2014-s2-8", "ef2-capacitance", [("GATE-2014", "S2-Q8", 1)],
  "A parallel plate capacitor with gap $d$ has a middle dielectric slab ($\\varepsilon_2$) of thickness $d/2$ placed symmetrically, with dielectric $\\varepsilon_1$ filling the two outer layers of $d/4$ each. 10 V is applied across the plates. If the potential difference between one of the plates and the nearest surface of the dielectric interface is 2 V, then the ratio $\\varepsilon_1 : \\varepsilon_2$ is",
  ["1 : 4", "2 : 3", "3 : 2", "4 : 1"], "C",
  """**Idea:** Normal $D$ is the same in every layer: $\\varepsilon_1E_1 = \\varepsilon_2E_2$.

**Steps:** Outer layers 2 V each → middle 6 V. $E_1 = \\dfrac{2}{d/4} = \\dfrac8d$, $E_2 = \\dfrac{6}{d/2} = \\dfrac{12}{d}$. $\\dfrac{\\varepsilon_1}{\\varepsilon_2} = \\dfrac{E_2}{E_1} = $ **3 : 2**.

**Trap:** Inverting the ratio.

**Also remember:** the field is stronger in the lower-ε layer.""", nature="NUMERICAL", status="UNVERIFIED")

Q(CD, "apgcl-2023-93", "ef2-capacitance", [("APGCL-2023", 93, 1.5)],
  "A parallel-plate capacitor has an electrode area of 100 mm², with spacing of 0.1 mm between the electrodes. The dielectric between the plates is air with a permittivity of $8.85\\times10^{-12}$ F/m. The voltage on the capacitor is 100 V. The stored energy in the capacitor is",
  ["8.85 pJ", "44.25 nJ", "88.5 nJ", "4.425 µJ"], "B",
  """**Idea:** $C = \\varepsilon A/d$, $W = \\frac12CV^2$.

**Steps:** $C = 8.85\\times10^{-12}\\times10^{-4}/10^{-4} = 8.85$ pF. $W = \\frac12\\times8.85\\times10^{-12}\\times10^4 = $ **44.25 nJ**.

**Trap:** Unit slips: 100 mm² $= 10^{-4}$ m², 0.1 mm $= 10^{-4}$ m.

**Also remember:** energy density $= \\frac12\\varepsilon E^2$.""", nature="NUMERICAL", status="UNVERIFIED")
