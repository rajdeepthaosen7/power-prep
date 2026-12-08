from r1_lib import Q
W = ("power-systems", "06-line-performance")
T = {"reg": "transmission-line-voltage-regulation-149", "loss": "transmission-line-losses-efficiency-154",
     "fer": "transmission-line-ferranti-effect-150", "sil": "transmission-line-sil-surge-impedance-148",
     "wave": "transmission-line-propagation-wavelength-108", "dist": "transmission-line-distortionless-line-260",
     "trav": "travelling-waves-cable-parameters-112", "conf": "transmission-line-transmission-configuration-228"}

Q(W, "gate-2008-15", T["wave"], [("GATE-2008", 15, 1), ("APGCL-2023", 37, 1.5)],
  "An extra high voltage transmission line of length 300 km can be approximated by a lossless line having propagation constant $\\beta = 0.00127$ radians per km. Then the percentage ratio of line length to wavelength will be given by",
  ["24.24 %", "12.12 %", "19.05 %", "6.06 %"], "D",
  """**Idea:** Wavelength $\\lambda = 2\\pi/\\beta$.

**Steps:** $\\lambda = 2\\pi / 0.00127 \\approx 4947$ km. Ratio $= 300/4947 = 0.0606$, i.e. **6.06 %**. (Shortcut: $\\beta l/2\\pi = 0.381/6.283$.)

**Trap:** 12.12 % comes from using $\\pi$ instead of $2\\pi$.

**Also remember:** at 50 Hz, $\\lambda \\approx 6000$ km for an overhead line (speed of light / 50); a line is "long" above about 250 km.""",
  nature="NUMERICAL", diff=2)

Q(W, "gate-2009-9", T["loss"], [("GATE-2009", 9, 1)],
  "For a fixed value of complex power flow in a transmission line having a sending end voltage $V$, the real power loss will be proportional to",
  ["$V$", "$V^2$", "$1/V^2$", "$1/V$"], "C",
  """**Idea:** For fixed $S$, current $I = S/V$; loss $= I^2R$.

**Steps:** $P_{loss} = (S/V)^2 R \\propto 1/V^2$.

**Trap:** $1/V$ is the current, not the loss.

**Also remember:** doubling transmission voltage cuts the loss to one quarter; this is why power is sent at high voltage.""",
  nature="THEORY")

Q(W, "gate-2010-16", T["trav"], [("GATE-2010", 16, 1), ("APGCL-2023", 96, 1.5)],
  "Consider a step voltage wave of magnitude 1 pu travelling along a lossless transmission line that terminates in a reactor. The voltage magnitude across the reactor at the instant the travelling wave reaches the reactor is",
  ["−1 pu", "1 pu", "2 pu", "3 pu"], "C",
  """**Idea:** At the first instant an inductor does not let current change, so it acts as an **open circuit**.

**Steps:** Open end: reflection coefficient $\\Gamma = +1$, so voltage $= V + \\Gamma V = 2V = $ **2 pu**.

**Trap:** A capacitor at the end acts as a short at the first instant (voltage 0).

**Also remember:** open end doubles voltage, short end makes it zero; matched load ($Z_L = Z_c$) gives no reflection.""",
  nature="THEORY")

Q(W, "gate-2011-7", T["conf"], [("GATE-2011", 7, 1)],
  "A nuclear power station of 500 MW capacity is located 300 km away from a load center. Select the most suitable power evacuation transmission configuration among the following options.",
  ["132 kV, 300 km double circuit", "132 kV, 300 km single circuit with 40 % series capacitor compensation",
   "400 kV, 300 km single circuit", "400 kV, 300 km double circuit"], "D",
  """**Idea:** Check the surge impedance loading (SIL) and reliability.

**Steps:** SIL of a 132 kV line is only about 50 MW, far below 500 MW. A 400 kV line has SIL about 500 MW, so one circuit would run at its limit with no spare. A nuclear station must never lose its evacuation path, so **400 kV double circuit**.

**Trap:** Series compensation of a 132 kV line cannot lift it tenfold.

**Also remember:** SIL $= V_L^2/Z_c$ with $Z_c \\approx 400\\ \\Omega$ for overhead lines.""",
  nature="THEORY", diff=2)

Q(W, "gate-2014-s3-14", T["dist"], [("GATE-2014", "S3-Q14", 1)],
  "In a long transmission line, $r$, $l$, $g$ and $c$ are the resistance, inductance, shunt conductance and capacitance per unit length, respectively. The condition for distortionless transmission is",
  ["$rl = gc$", "$r = \\sqrt{l/c}$", "$rc = lg$", "$g = \\sqrt{c/l}$"], "C",
  """**Idea:** A line is distortionless (Heaviside condition) when $r/l = g/c$.

**Steps:** $r/l = g/c \\Rightarrow rc = lg$.

**Trap:** $\\sqrt{l/c}$ is the surge impedance, not the condition.

**Also remember:** then attenuation $\\alpha = \\sqrt{rg}$ and speed are the same for all frequencies, so the wave shape is kept.""")

Q(W, "gate-2016-s2-15", T["sil"], [("GATE-2016", "S2-Q15", 1)],
  "The inductance and capacitance of a 400 kV, three-phase, 50 Hz lossless transmission line are 1.6 mH/km/phase and 10 nF/km/phase respectively. The sending end voltage is maintained at 400 kV. To maintain a voltage of 400 kV at the receiving end, when the line is delivering 300 MW load, the shunt compensation required is",
  ["capacitive", "inductive", "resistive", "zero"], "B",
  """**Idea:** Compare the load with the surge impedance loading (SIL).

**Steps:** $Z_c = \\sqrt{L/C} = \\sqrt{1.6\\times10^{-3}/10\\times10^{-9}} = 400\\ \\Omega$. SIL $= 400^2/400 = 400$ MW. The load (300 MW) is below SIL, so the line makes more VARs than it uses and the receiving voltage rises. To hold it at 400 kV, absorb VARs: **inductive** (shunt reactor).

**Trap:** Above SIL you would need capacitive compensation.

**Also remember:** at exactly SIL the voltage is flat along the line and no compensation is needed.""",
  nature="NUMERICAL", diff=2)

Q(W, "gate-2017-s2-24", T["sil"], [("GATE-2017_2", 24, 1)],
  "The nominal-$\\pi$ circuit of a transmission line has series impedance $Z = 100\\angle 80^\\circ\\ \\Omega$, and each of its two shunt branches has reactance $X = 3300\\ \\Omega$. The magnitude of the characteristic impedance of the transmission line, in $\\Omega$, is",
  ["287.2", "406.2", "574.5", "812.4"], "B",
  """**Idea:** $Z_c = \\sqrt{Z/Y}$, where $Y$ is the **total** shunt admittance. In nominal-$\\pi$ each branch is $Y/2$.

**Steps:** Each branch: $Y/2 = 1/3300$ S, so $Y = 2/3300$ S. $|Z_c| = \\sqrt{100 \\times 3300/2} = \\sqrt{165000} = $ **406.2 Ω**.

**Trap:** Taking $Y = 1/3300$ gives 574.5 Ω.

**Also remember:** typical overhead lines: $Z_c \\approx 400\\ \\Omega$; cables: 40 to 60 Ω.""",
  nature="NUMERICAL", diff=2, nat=(400, 412), typ="NAT")

Q(W, "gate-2025-32", T["reg"], [("GATE-2025", 32, 1)],
  "Consider a distribution feeder with $R/X$ ratio of 5. At the receiving end, a 350 kVA load is connected. The maximum voltage drop will occur from the sending end to the receiving end when the power factor of the load is (rounded off to three decimal places)",
  ["0.196", "0.707", "0.894", "0.981"], "D",
  """**Idea:** Drop $\\approx I(R\\cos\\phi + X\\sin\\phi)$ is largest when $\\tan\\phi = X/R$.

**Steps:** $\\tan\\phi = 1/5 = 0.2 \\Rightarrow \\cos\\phi = 5/\\sqrt{26} = $ **0.981** (lagging).

**Trap:** 0.196 is $\\cos\\phi$ for $\\tan\\phi = R/X$.

**Also remember:** zero voltage regulation happens at a **leading** angle with $\\tan\\phi = R/X$.""",
  nature="NUMERICAL", diff=2, nat=(0.980, 0.982), typ="NAT")

Q(W, "gate-1995-1-12", T["sil"], [("GATE-1995", "1.12", 1)],
  "The surge impedance of a 400 km long overhead transmission line is 400 ohms. For a 200 km length of the same line, the surge impedance will be",
  ["200 Ω", "800 Ω", "400 Ω", "100 Ω"], "C",
  """**Idea:** $Z_c = \\sqrt{L/C}$ uses values **per unit length**, so length cancels.

**Steps:** Same line, same $L$ and $C$ per km: **400 Ω**.

**Trap:** Surge impedance is not like a resistance that scales with length.

**Also remember:** SIL also does not depend on length.""")

Q(W, "gate-1999-1-14", T["trav"], [("GATE-1999", "1.14", 1)],
  "An overhead line having a surge impedance of 400 Ω is connected in series with an underground cable having a surge impedance of 100 Ω. If a surge of 50 kV travels from the line end towards the line-cable junction, the value of the transmitted voltage wave at the junction is",
  ["30 kV", "20 kV", "80 kV", "−30 kV"], "B",
  """**Idea:** Transmitted wave $= \\dfrac{2Z_2}{Z_1 + Z_2}V$.

**Steps:** $\\dfrac{2\\times100}{400+100}\\times 50 = 0.4 \\times 50 = $ **20 kV**.

**Trap:** −30 kV is the **reflected** wave: $\\frac{Z_2 - Z_1}{Z_2 + Z_1}V = -0.6\\times50$.

**Also remember:** a cable (low $Z$) lowers the surge voltage; this is why short cable sections protect substations.""",
  nature="NUMERICAL", diff=2)

Q(W, "gate-1999-1-15", T["conf"], [("GATE-1999", "1.15", 1)],
  "The load carrying capability of a long AC transmission line is",
  ["always limited by the conductor size", "limited by stability considerations",
   "reduced at low ambient temperatures", "decreased by the use of bundled conductors"], "B",
  """**Idea:** Long line: $P_{max} = V_sV_r/X$ and $X$ grows with length.

**Steps:** A long line hits the stability (angle) limit well before the thermal limit. Answer: **stability**.

**Trap:** Conductor size (thermal limit) rules **short** lines.

**Also remember:** bundled conductors **increase** capability (lower $X$); series capacitors do the same.""")

Q(W, "gate-2001-1-13", T["sil"], [("GATE-2001", "1.13", 1)],
  "A lossless radial transmission line with surge impedance loading",
  ["takes negative VAR at sending end and zero VAR at receiving end",
   "takes positive VAR at sending end and zero VAR at receiving end",
   "has flat voltage profile and unity power factor at all points along it",
   "has sending end voltage higher than receiving end voltage and unity power factor at sending end"], "C",
  """**Idea:** At SIL, VARs made by line capacitance equal VARs used by line inductance.

**Steps:** No net VAR flows anywhere, so voltage magnitude is the same everywhere and pf is unity at every point: **flat profile**.

**Trap:** Options A and B describe light or heavy load.

**Also remember:** SIL $= V^2/Z_c$; below SIL voltage rises at the receiving end (Ferranti).""")

Q(W, "gate-1998-1-4", T["trav"], [("GATE-1998", "1.4", 1)],
  "A transmission line of surge impedance $Z_0 = 300\\ \\Omega$ is terminated at point P by a load of 300 Ω. The reflection coefficient at P is",
  ["+1", "−1", "0", "0.5"], "C",
  """**Idea:** $\\Gamma = \\dfrac{Z_L - Z_0}{Z_L + Z_0}$.

**Steps:** $(300-300)/(600) = $ **0**. A matched line has no reflection.

**Trap:** +1 is an open end, −1 a short.

**Also remember:** transmitted coefficient $= 1 + \\Gamma$.""")

Q(W, "gate-2005-18", T["conf"], [("GATE-2005", 18, 1), ("UTO-2025", 34, 1)],
  "An 800 kV transmission line has a maximum power transfer capacity of $P$. If it is operated at 400 kV with the series reactance unchanged, the new maximum power transfer capacity is approximately",
  ["$P$", "$2P$", "$P/2$", "$P/4$"], "D",
  """**Idea:** $P_{max} = V_sV_r/X \\propto V^2$.

**Steps:** Half the voltage: $(1/2)^2 = 1/4$, so **$P/4$**.

**Trap:** $P/2$ assumes power proportional to $V$.

**Also remember:** the same $V^2$ rule gives SIL $= V^2/Z_c$.""",
  nature="NUMERICAL", asked=["APSC UTO (Electrical) 2025 Q34, word for word."])

# ---- APSC one-liners ----
Q(W, "aegcl-2023-28", T["sil"], [("AEGCL-2023", 28, 1.5), ("FOREST-2025", 46, 1)],
  "The surge impedance of a 3-phase, 400 kV transmission line is 400 Ω. The surge impedance loading (SIL) is",
  ["400 MW", "100 MW", "1600 MW", "200 MW"], "A",
  """**Idea:** SIL $= V_L^2 / Z_c$ (line voltage).

**Steps:** $(400\\ \\text{kV})^2/400 = 160000/400 = $ **400 MW**.

**Trap:** Using phase voltage gives one third.

**Also remember:** $Z_c \\approx 400\\ \\Omega$, so SIL in MW $\\approx V_{kV}^2/400$.""",
  nature="NUMERICAL", asked=["APSC Forest Ranger (Electrical) 2025 Q46, word for word."])

Q(W, "aegcl-2023-30", T["reg"], [("AEGCL-2023", 30, 1.5)],
  "In a short transmission line, voltage regulation is zero when the power factor angle of the load at the receiving end is equal to",
  ["$\\tan^{-1}(X/R)$ lagging", "$\\tan^{-1}(R/X)$ lagging", "$\\tan^{-1}(X/R)$ leading", "$\\tan^{-1}(R/X)$ leading"], "D",
  """**Idea:** Regulation $\\approx \\dfrac{I(R\\cos\\phi \\pm X\\sin\\phi)}{V_r}$; with a leading load the $X$ term subtracts.

**Steps:** $R\\cos\\phi - X\\sin\\phi = 0 \\Rightarrow \\tan\\phi = R/X$, **leading**.

**Trap:** $\\tan^{-1}(X/R)$ lagging is where the drop is **maximum**.

**Also remember:** regulation becomes negative at a more leading pf.""")

Q(W, "aegcl-2023-31", T["fer"], [("AEGCL-2023", 31, 1.5)],
  "The Ferranti effect on a long overhead line is experienced when",
  ["the line is lightly loaded", "the line is heavily loaded", "the line is on full load", "power factor is unity"], "A",
  """**Idea:** Line capacitance charging current flows through line inductance and raises the receiving-end voltage.

**Steps:** This shows when load current is small: **light load or no load**.

**Trap:** At heavy load, the inductive drop wins and voltage falls.

**Also remember:** cure: shunt reactors at the receiving end.""")

Q(W, "aegcl-2023-44", T["loss"], [("AEGCL-2023", 44, 1.5)],
  "A 100 km long transmission line is loaded at 110 kV. If the loss of the line is 15 MW and the load is 150 MVA, the resistance of the line is",
  ["8.06 Ω/phase", "0.806 Ω/phase", "0.0806 Ω/phase", "80.6 Ω/phase"], "A",
  """**Idea:** 3-phase loss $= 3I^2R$, $I = S/(\\sqrt3 V_L)$.

**Steps:** $I = 150\\times10^6/(\\sqrt3\\times110\\times10^3) = 787.3$ A. $R = 15\\times10^6/(3\\times787.3^2) = $ **8.06 Ω/phase**.

**Trap:** Forgetting the 3 gives 24.2 Ω.

**Also remember:** shortcut: $R = P_{loss}V_L^2/S^2 = 15\\times110^2/150^2 = 8.07$ Ω.""",
  nature="NUMERICAL", diff=2)

Q(W, "aephe-2024-83", T["trav"], [("AEPHE-2024", 83, 1)],
  "A lightning stroke discharges an impulse current of 10 kA (peak) on a 400 kV transmission line having surge impedance of 250 Ω. The magnitude of the transient over-voltage travelling waves in either direction is",
  ["2500 kV", "1250 kV", "625 kV", "400 kV"], "B",
  """**Idea:** The stroke current splits into two equal halves, one travelling each way.

**Steps:** $V = (I/2) Z_c = 5\\ \\text{kA} \\times 250 = $ **1250 kV**.

**Trap:** $I Z_c = 2500$ kV forgets the split.

**Also remember:** surge arresters clip such waves near equipment.""",
  nature="NUMERICAL", diff=2)

Q(W, "forest-2025-45", T["sil"], [("FOREST-2025", 45, 1)],
  "For a loss-free transmission line with inductance $L$ and capacitance $C$ per unit length, the surge impedance is",
  ["$\\sqrt{L/C}$", "$\\sqrt{C/L}$", "$\\sqrt{LC}$", "$1/\\sqrt{LC}$"], "A",
  """**Idea:** $Z_c = \\sqrt{z/y}$; lossless: $\\sqrt{j\\omega L / j\\omega C} = \\sqrt{L/C}$.

**Steps:** Answer **$\\sqrt{L/C}$**, a pure resistance.

**Trap:** $1/\\sqrt{LC}$ is the wave velocity.

**Also remember:** velocity on overhead lines is close to $3\\times10^8$ m/s.""")
