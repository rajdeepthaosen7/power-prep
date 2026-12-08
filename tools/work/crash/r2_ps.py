from r2_lib import Q
S = ("power-systems", "13-symmetrical-faults")
U = ("power-systems", "14-unsymmetrical-faults")

Q(S, "gate-2019-22", "ps13-fault-mva", [("GATE-2019", 22, 1)],
  "Five alternators each rated 5 MVA, 13.2 kV with 25 % of reactance on its own base are connected in parallel to a busbar. The short-circuit level in MVA at the busbar is",
  ["20", "25", "100", "125"], "C",
  """**Idea:** Short-circuit MVA of one machine $= \\dfrac{\\text{MVA}}{X_{pu}}$; machines in parallel add their fault MVA.

**Steps:** One alternator: $5/0.25 = 20$ MVA. Five in parallel: $5\\times20 = $ **100 MVA**.

**Trap:** 25 MVA is just the total rating; 20 MVA is only one machine.

**Also remember:** fault MVA $= \\dfrac{\\text{base MVA}}{X_{pu,total}}$ (prefault voltage 1 pu).""",
  nature="NUMERICAL", typ="NAT", nat=(100, 100))

Q(S, "gate-2025-33", "ps13-zbus", [("GATE-2025", 33, 1)],
  """The bus impedance matrix of a 3-bus system (in pu) is
$$Z_{bus} = \\begin{bmatrix} j0.059 & j0.061 & j0.038 \\\\ j0.061 & j0.093 & j0.066 \\\\ j0.038 & j0.066 & j0.110 \\end{bmatrix}$$
A symmetrical fault (through a fault impedance of $j0.007$ pu) occurs at bus 2. Neglecting pre-fault loading conditions, the voltage at bus 1 during the fault is (in pu)""",
  ["0.000", "0.390", "0.610", "0.993"], "B",
  """**Idea:** With 1 pu prefault voltage, fault current $I_f = \\dfrac{1}{Z_{22} + Z_f}$ and $V_1 = 1 - Z_{12}I_f$.

**Steps:** $Z_{22} + Z_f = j0.093 + j0.007 = j0.1$, so $I_f = 1/j0.1 = -j10$ pu. $V_1 = 1 - (j0.061)(-j10) = 1 - 0.61 = $ **0.390 pu**.

**Trap:** 0.61 is the drop, not the voltage.

**Also remember:** $V_i = 1 - \\dfrac{Z_{ik}}{Z_{kk} + Z_f}$ for a fault at bus $k$.""",
  nature="NUMERICAL", typ="NAT", nat=(0.38, 0.40), diff=2)

Q(U, "apgcl-2023-36", "ps14-sequence-impedances", [("APGCL-2023", 36, 1.5)],
  "The parameters of a transposed overhead transmission line are given as: self-reactance $X_s = 0.4\\ \\Omega$/km and mutual reactance $X_m = 0.1\\ \\Omega$/km. The positive sequence reactance $X_1$ and zero sequence reactance $X_0$ respectively, in Ω/km, are",
  ["0.3, 0.2", "0.5, 0.2", "0.5, 0.6", "0.3, 0.6"], "D",
  """**Idea:** For a transposed line $X_1 = X_2 = X_s - X_m$ and $X_0 = X_s + 2X_m$.

**Steps:** $X_1 = 0.4 - 0.1 = 0.3$; $X_0 = 0.4 + 0.2 = 0.6$. **(0.3, 0.6)**.

**Trap:** Adding $X_m$ once for $X_0$ gives 0.5.

**Also remember:** $X_0$ is about 2–3.5 times $X_1$ for an overhead line, because zero-sequence currents return through earth and ground wires.""",
  nature="NUMERICAL")

Q(U, "gate-2008-16", "ps14-sequence-impedances", [("GATE-2008", 16, 1)],
  """A transposed 3-phase transmission line has the voltage-drop equation
$$\\begin{bmatrix}\\Delta V_a\\\\ \\Delta V_b\\\\ \\Delta V_c\\end{bmatrix} = \\begin{bmatrix}Z_s & Z_m & Z_m\\\\ Z_m & Z_s & Z_m\\\\ Z_m & Z_m & Z_s\\end{bmatrix}\\begin{bmatrix}I_a\\\\ I_b\\\\ I_c\\end{bmatrix}$$
Shunt capacitance is neglected. If the line has positive sequence impedance 15 Ω and zero sequence impedance 48 Ω, then $Z_s$ and $Z_m$ are""",
  ["$Z_s = 31.5\\ \\Omega$, $Z_m = 16.5\\ \\Omega$", "$Z_s = 26\\ \\Omega$, $Z_m = 11\\ \\Omega$",
   "$Z_s = 16.5\\ \\Omega$, $Z_m = 31.5\\ \\Omega$", "$Z_s = 11\\ \\Omega$, $Z_m = 26\\ \\Omega$"], "B",
  """**Idea:** $Z_1 = Z_s - Z_m$, $Z_0 = Z_s + 2Z_m$.

**Steps:** Subtract: $Z_0 - Z_1 = 3Z_m = 33$, so $Z_m = 11$. Then $Z_s = 15 + 11 = 26$. **26 Ω and 11 Ω**.

**Trap:** Swapping $Z_s$ and $Z_m$ (option D).

**Also remember:** $Z_s = \\dfrac{Z_0 + 2Z_1}{3}$, $Z_m = \\dfrac{Z_0 - Z_1}{3}$.""",
  nature="NUMERICAL")

Q(U, "gate-2018-20", "ps14-sequence-impedances", [("GATE-2018", 20, 1)],
  "The series impedance matrix of a short three-phase transmission line in phase coordinates is $\\begin{bmatrix}Z_s & Z_m & Z_m\\\\ Z_m & Z_s & Z_m\\\\ Z_m & Z_m & Z_s\\end{bmatrix}$. If the positive sequence impedance is $(1 + j10)\\ \\Omega$ and the zero sequence impedance is $(4 + j31)\\ \\Omega$, then the imaginary part of $Z_m$ (in Ω) is",
  ["3.00", "7.00", "10.33", "21.00"], "B",
  """**Idea:** $Z_m = \\dfrac{Z_0 - Z_1}{3}$.

**Steps:** $Z_0 - Z_1 = 3 + j21$; divide by 3: $Z_m = 1 + j7$. Imaginary part **7.00 Ω**.

**Trap:** 21 forgets to divide by 3.

**Also remember:** $Z_s = \\dfrac{Z_0 + 2Z_1}{3} = 2 + j17$ here.""",
  nature="NUMERICAL", typ="NAT", nat=(7, 7))

Q(U, "gate-2014-s3-15", "ps14-sequence-impedances", [("GATE-2014", "S3-Q15", 1)],
  "For a fully transposed transmission line",
  ["positive, negative and zero sequence impedances are equal", "positive and negative sequence impedances are equal",
   "zero and positive sequence impedances are equal", "negative and zero sequence impedances are equal"], "B",
  """**Idea:** A static, symmetrical (transposed) element looks the same to phase order abc and acb.

**Steps:** So $Z_1 = Z_2 = Z_s - Z_m$, while $Z_0 = Z_s + 2Z_m$ is larger. **Positive and negative are equal.**

**Trap:** Thinking all three are equal; zero sequence sees the earth return.

**Also remember:** for a rotating machine $Z_1 \\ne Z_2$ (negative sequence field rotates against the rotor).""",
  nature="THEORY")

Q(U, "gate-2022-15", "ps14-sequence-impedances", [("GATE-2022", 15, 1)],
  "The valid positive, negative and zero sequence impedances (in pu), respectively, for a 220 kV, fully transposed three-phase transmission line, from the given choices are",
  ["1.1, 0.15 and 0.08", "0.15, 0.15 and 0.35", "0.2, 0.2 and 0.2", "0.1, 0.3 and 0.1"], "B",
  """**Idea:** Transposed line: $Z_1 = Z_2$, and $Z_0 > Z_1$ (about 2–3.5 times).

**Steps:** Only **0.15, 0.15, 0.35** has $Z_1 = Z_2$ with a larger $Z_0$.

**Trap:** (C) has $Z_0 = Z_1$, which would need zero mutual coupling.

**Also remember:** $Z_0 = Z_1 + 3Z_m$.""",
  nature="THEORY")

Q(U, "gate-2012-22", "ps14-faults", [("GATE-2012", 22, 1)],
  "The sequence components of the fault current are as follows: $I_{positive} = j1.5$ pu, $I_{negative} = -j0.5$ pu, $I_{zero} = -j1$ pu. The type of fault in the system is",
  ["LG", "LL", "LLG", "LLLG"], "C",
  """**Idea:** Look at how the sequence currents are related.

**Steps:** $I_1 + I_2 + I_0 = j1.5 - j0.5 - j1 = 0$: the three sequence currents add to zero and all three exist. That is the signature of a **double line-to-ground (LLG)** fault (the three networks are in parallel).

**Trap:** LG needs $I_1 = I_2 = I_0$; LL needs $I_2 = -I_1$ and $I_0 = 0$.

**Also remember:** 3-phase fault: only $I_1$ exists.""",
  nature="THEORY", asked=["Forest Ranger 2025 Q59 (same numbers)"])

Q(U, "gate-2018-21", "ps14-faults", [("GATE-2018", 21, 1)],
  "The positive, negative and zero sequence impedances of a 125 MVA, three-phase, 15.5 kV, star-grounded, 50 Hz generator are $j0.1$ pu, $j0.05$ pu and $j0.01$ pu respectively on the machine rating base. The machine is unloaded and working at the rated terminal voltage. If the grounding impedance of the generator is $j0.01$ pu, then the magnitude of fault current for a b-phase to ground fault (in kA) is",
  ["24.5", "52.1", "73.5", "93.4"], "C",
  """**Idea:** SLG fault: $I_f = \\dfrac{3E}{Z_1 + Z_2 + Z_0 + 3Z_n}$.

**Steps:** Denominator $= 0.1 + 0.05 + 0.01 + 0.03 = 0.19$; $I_f = 3/0.19 = 15.79$ pu. Base current $= \\dfrac{125\\times10^6}{\\sqrt3\\times15.5\\times10^3} = 4656$ A. $I_f = 15.79\\times4.656 \\approx $ **73.5 kA**.

**Trap:** Leaving out $3Z_n$ gives about 82 kA; leaving out the 3 in the numerator gives 24.5 kA.

**Also remember:** the phase that faults (a or b) does not change the magnitude.""",
  nature="NUMERICAL", typ="NAT", nat=(73.0, 74.0), diff=2)

Q(U, "gate-1997-1-21", "ps14-faults", [("GATE-1997", "1.21", 1)],
  "For a fault at the terminals of a synchronous generator, the fault current is maximum for a",
  ["3-phase fault", "3-phase to ground fault", "line-to-ground fault", "line-to-line fault"], "C",
  """**Idea:** Compare $I_{3\\phi} = \\dfrac{E}{X_1}$ with $I_{LG} = \\dfrac{3E}{X_1 + X_2 + X_0}$.

**Steps:** For a solidly grounded generator $X_2 \\approx X_1$ and $X_0$ is much smaller, so $X_1 + X_2 + X_0 < 3X_1$ and $I_{LG} > I_{3\\phi}$. **Line-to-ground fault.**

**Trap:** For a fault far out on a line (large $X_0$ of the line), the 3-phase fault is usually the largest.

**Also remember:** this is why generator neutrals are grounded through a reactance or resistance.""",
  nature="THEORY", status="UNVERIFIED")

Q(U, "apdcl-2023-82", "ps14-grounding", [("APDCL-2023", 82, 1.5)],
  "Resistance grounding is used for voltage between",
  ["33 kV to 66 kV", "11 kV to 33 kV", "3.3 kV to 11 kV", "None of the above"], "C",
  """**Idea:** Each grounding method suits a voltage range.

**Steps:** Solid grounding: below 660 V and above 33 kV. Resistance grounding: medium voltages, about **3.3 kV to 11 kV** (some books 3.3–22 kV). Resonant (Peterson coil) grounding: about 33 kV overhead lines.

**Trap:** 11–33 kV overlaps where reactance and resonant grounding are used.

**Also remember:** resistance grounding limits earth-fault current and arcing grounds.""",
  nature="THEORY")
