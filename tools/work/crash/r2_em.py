from r2_lib import Q
W = ("electrical-machines", "03-single-phase-transformer")

Q(W, "eiped-2024-44", "em3-principle", [("EIPED-2024", 44, 1)],
  "A 200 V / 100 V, 50 Hz transformer is to be excited at 40 Hz from the 100 V side. For the exciting current to be the same, the applied voltage should be",
  ["150 V", "80 V", "100 V", "125 V"], "B",
  """**Idea:** Same exciting current means the same core flux, and flux $\\propto V/f$.

**Steps:** Keep $V/f$ constant: $V = 100\\times\\dfrac{40}{50} = $ **80 V**.

**Trap:** 125 V scales the wrong way (it would raise the flux and the magnetising current).

**Also remember:** $E = 4.44fN\\phi_m$.""", nature="NUMERICAL")

Q(W, "gate-1997-1-19", "em3-principle", [("GATE-1997", "1.19", 1)],
  "The low voltage winding of a 400/230 V, 1-phase, 50 Hz transformer is to be connected to a 25 Hz supply. In order to keep the magnetization current at the same level as that for normal operation at 50 Hz, the supply voltage should be",
  ["230 V", "460 V", "115 V", "65 V"], "C",
  """**Idea:** Same magnetising current ⇔ same flux ⇔ same $V/f$.

**Steps:** $V = 230\\times\\dfrac{25}{50} = $ **115 V**.

**Trap:** 230 V at 25 Hz would double the flux and saturate the core.

**Also remember:** this is why a 50 Hz transformer must not be used on 25 Hz at full voltage.""", nature="NUMERICAL")

Q(W, "uto-2025-68", "em3-principle", [("UTO-2025", 68, 1)],
  "The e.m.f. induced in the windings of a transformer will",
  ["lag the core flux by 90°", "be in phase with the core flux", "lead the core flux by 90°", "be in anti-phase with the core flux"], "A",
  """**Idea:** $e = -N\\dfrac{d\\phi}{dt}$. With $\\phi = \\phi_m\\sin\\omega t$, $e = -N\\omega\\phi_m\\cos\\omega t = N\\omega\\phi_m\\sin(\\omega t - 90^\\circ)$.

**Steps:** The induced emf **lags the flux by 90°**.

**Trap:** The applied voltage leads the flux by 90° (it is balanced by $-e$).

**Also remember:** the magnetising current is in phase with the flux.""")

Q(W, "apdcl-2023-72", "em3-no-load", [("APDCL-2023", 72, 1.5)],
  "The phasor diagram of a transformer shows all voltage and current phasors relative to",
  ["core magnetic flux phasor", "primary input voltage phasor", "no-load current phasor", "core loss component of the no-load current phasor"], "A",
  """**Idea:** The mutual flux is common to both windings, so it is the natural reference.

**Steps:** The phasor diagram is drawn with the **core flux** as reference; $E_1$, $E_2$ lag it by 90°, $I_m$ is along it.

**Trap:** The primary voltage changes with load; the flux stays almost constant.

**Also remember:** in machines the reference is usually the terminal voltage, in a transformer the flux.""")

Q(W, "apgcl-2023-27", "em3-no-load", [("APGCL-2023", 27, 1.5)],
  "The no-load power factor of a transformer is small because",
  ["iron loss component of $I_0$ is large", "magnetizing component of $I_0$ is large", "magnetizing component of $I_0$ is small", "None of the above"], "B",
  """**Idea:** $I_0$ has a working (core-loss) part $I_w$ in phase with $V$ and a magnetising part $I_m$ lagging by 90°.

**Steps:** $I_m$ is much larger than $I_w$, so $I_0$ lags $V$ by nearly 90°: pf $= I_w/I_0 \\approx 0.1$–0.3. **Magnetizing component is large.**

**Trap:** A large iron-loss component would make the pf higher, not lower.

**Also remember:** $I_0$ is only 2–5 % of rated current.""")

Q(W, "gate-1997-1-20", "em3-no-load", [("GATE-1997", "1.20", 1)],
  "A voltage $v = 400\\sin314.16t$ is applied to a 1-phase transformer on no-load. If the no-load current of the transformer is $2\\sin(314.16t - 85^\\circ)$, then the magnetization branch impedance will be approximately equal to",
  ["$141\\angle90^\\circ$", "$200\\angle-85^\\circ$", "$200\\angle85^\\circ$", "$282\\angle-80^\\circ$"], "C",
  """**Idea:** $Z = V/I$ (peak/peak gives the same ratio as rms/rms).

**Steps:** $|Z| = 400/2 = 200\\ \\Omega$; current lags by 85°, so the impedance angle is $+85^\\circ$: **$200\\angle85^\\circ$ Ω**.

**Trap:** A lagging current means a **positive** (inductive) impedance angle.

**Also remember:** no-load pf $= \\cos85^\\circ \\approx 0.087$.""", nature="NUMERICAL")

Q(W, "gate-1998-1-9", "em3-no-load", [("GATE-1998", "1.9", 1)],
  "The magnetizing current in a transformer is rich in",
  ["3rd harmonic", "5th harmonic", "7th harmonic", "13th harmonic"], "A",
  """**Idea:** The B–H curve saturates, so a sinusoidal flux needs a peaky (non-sinusoidal) current.

**Steps:** A peaky, half-wave-symmetric wave has odd harmonics, mainly the **3rd**.

**Trap:** Even harmonics cannot appear in a half-wave-symmetric wave (except in inrush, which has a DC offset).

**Also remember:** a delta winding gives a path for these 3rd-harmonic currents.""")

Q(W, "gate-2001-1-6", "em3-no-load", [("GATE-2001", "1.6", 1)],
  "A single-phase transformer is to be switched to the supply to have minimum inrush current. The switch should be closed at",
  ["maximum supply voltage", "zero supply voltage", "half of the maximum supply voltage", "$\\dfrac{1}{\\sqrt2}$ of the maximum supply voltage"], "A",
  """**Idea:** In steady state the flux lags the voltage by 90°: flux is zero when the voltage is at its maximum.

**Steps:** Switch on at **maximum voltage** → the flux can start from zero exactly as in steady state → no DC offset in flux → minimum inrush.

**Trap:** Switching at zero voltage is the worst case: flux swings to $2\\phi_m$ (doubling effect), the core saturates, and inrush can be 6–8 times rated current.

**Also remember:** harmonic restraint (2nd harmonic) in differential relays prevents tripping on inrush.""")

Q(W, "gate-2010-13", "em3-no-load", [("GATE-2010", 13, 1)],
  "A single-phase transformer has a turns ratio of 1:2 and is connected to a purely resistive load. The magnetizing current drawn is 1 A, and the secondary current is 1 A. If core losses and leakage reactances are neglected, the primary current is",
  ["1.41 A", "2 A", "2.24 A", "3 A"], "C",
  """**Idea:** Primary current = load component (referred secondary current) + magnetising current, added as phasors.

**Steps:** Load component $= 1\\times\\dfrac{2}{1} = 2$ A, in phase with $V$ (resistive load). Magnetising current 1 A lags by 90°. $I_1 = \\sqrt{2^2 + 1^2} = $ **2.24 A**.

**Trap:** 3 A adds the two arithmetically.

**Also remember:** with turns ratio 1:2 (step-up) the primary current is **twice** the secondary.""", nature="NUMERICAL")

Q(W, "gate-2001-1-9", "em3-equivalent", [("GATE-2001", "1.9", 1)],
  "The core flux of a practical transformer with a resistive load",
  ["is strictly constant with load changes", "increases linearly with load", "increases as the square root of the load", "decreases with increased load"], "D",
  """**Idea:** In a practical transformer the primary has resistance and leakage reactance.

**Steps:** More load → more primary current → more drop in $R_1$ and $X_1$ → $E_1 = V_1 - I_1Z_1$ falls → flux ($\\propto E_1$) **decreases slightly**.

**Trap:** "Strictly constant" is true only for an ideal transformer.

**Also remember:** that is why we say the flux is "practically" constant from no load to full load.""")

Q(W, "gate-2015-s1-32", "em3-equivalent", [("GATE-2015", "S1-Q32", 1)],
  "The self inductance of the primary winding of a single phase, 50 Hz transformer is 800 mH, and that of the secondary winding is 600 mH. The mutual inductance between these two windings is 480 mH. The secondary winding is short circuited and the primary winding is connected to a 50 Hz sinusoidal voltage source. The resistance of both windings can be neglected. The effective inductance (in mH) seen by the source is",
  ["416", "440", "200", "920"], "A",
  """**Idea:** With the secondary shorted, $0 = j\\omega L_2I_2 + j\\omega MI_1$, so $I_2 = -\\dfrac{M}{L_2}I_1$. Then $V_1 = j\\omega\\left(L_1 - \\dfrac{M^2}{L_2}\\right)I_1$.

**Steps:** $\\dfrac{M^2}{L_2} = \\dfrac{480^2}{600} = \\dfrac{230400}{600} = 384$. $L_{eff} = 800 - 384 = $ **416 mH**.

**Trap:** 920 or 200 come from adding or subtracting $M$ directly.

**Also remember:** $L_1 - M^2/L_2 = L_1(1 - k^2)$, the leakage inductance seen from the primary in an SC test.""", nature="NUMERICAL")

Q(W, "aegcl-2023-14", "em3-tests", [("AEGCL-2023", 14, 1.5)],
  "During SC test, the iron loss of a transformer is negligible because",
  ["the entire input power is just sufficient to meet copper losses only", "the flux produced is a small fraction of the normal flux",
   "iron core becomes fully saturated", "supply frequency is held constant"], "B",
  """**Idea:** In the SC test only a small voltage (5–10 % of rated) is applied, just enough to circulate rated current.

**Steps:** Flux $\\propto V$, so it is a **small fraction of normal flux**; iron loss ($\\propto B^{1.6}$ to $B^2$) becomes negligible.

**Trap:** Option A is a result, not the reason.

**Also remember:** OC test → iron loss (rated voltage, tiny current); SC test → copper loss (rated current, tiny voltage).""")

Q(W, "apdcl-2023-73", "em3-tests", [("APDCL-2023", 73, 1.5)],
  "In case of a short-circuit test of a transformer",
  ["high-voltage winding is short-circuited and low-voltage winding is energized", "high-voltage winding is open-circuited and low-voltage winding is short-circuited",
   "high-voltage winding is short-circuited and low-voltage winding is open-circuited", "high-voltage winding is energized and low-voltage winding is short-circuited"], "D",
  """**Idea:** The SC test needs rated current at a small voltage.

**Steps:** The HV side has the smaller rated current, so meters are easy; the needed voltage (5–10 % of HV rating) is convenient. **HV energized, LV shorted.**

**Trap:** Energizing the LV side would need very large currents at a tiny voltage.

**Also remember:** the OC test is done on the **LV side** (rated LV voltage is easy to supply), HV side open.""", asked=["Forest Ranger 2025 Q31 (OC test always on the low-voltage winding)"])

Q(W, "gate-2008-20", "em3-tests", [("GATE-2008", 20, 1)],
  """It is desired to measure parameters of a 230 V / 115 V, 2 kVA, single-phase transformer. The following wattmeters are available:
W1: 250 V, 10 A, low power factor; W2: 250 V, 5 A, low power factor; W3: 150 V, 10 A, high power factor; W4: 150 V, 5 A, high power factor.
The wattmeters used in the open-circuit test and the short-circuit test will respectively be""",
  ["W1 and W2", "W2 and W4", "W1 and W4", "W2 and W3"], "D",
  """**Idea:** OC test: rated voltage, very small current, very low pf. SC test: rated current, small voltage, higher pf.

**Steps:** OC on the 115 V side: needs a voltage range above 115 V (150 or 250 V) and a **low-pf** meter with a small current range → W2 (W1 also fits but 5 A suits the tiny current better). SC on the 230 V side: rated current $2000/230 = 8.7$ A → 10 A range; small voltage; pf not low → **W3**. Answer **W2 and W3**.

**Trap:** Using a 5 A coil for the SC test (8.7 A would overload it).

**Also remember:** LPF wattmeters exist exactly for no-load tests.""", status="UNVERIFIED", diff=2)

Q(W, "gate-2007-15", "em3-regulation", [("GATE-2007", 15, 1)],
  "In a transformer, zero voltage regulation at full load is",
  ["not possible", "possible at unity power factor load", "possible at leading power factor load", "possible at lagging power factor load"], "C",
  """**Idea:** Regulation $\\approx \\varepsilon_r\\cos\\phi \\pm \\varepsilon_x\\sin\\phi$ (+ lagging, − leading).

**Steps:** It can be zero only when the second term is subtracted: **leading pf**, with $\\tan\\phi = \\varepsilon_r/\\varepsilon_x$.

**Trap:** At unity pf the regulation is $\\varepsilon_r$, small but not zero.

**Also remember:** at leading pf the regulation can even be negative.""")

Q(W, "gate-2018-1", "em3-regulation", [("GATE-2018", 1, 1)],
  "A single-phase 100 kVA, 1000 V / 100 V, 50 Hz transformer has a voltage drop of 5 % across its series impedance at full load. Of this, 3 % is due to resistance. The percentage regulation of the transformer at full load with 0.8 lagging power factor is",
  ["4.8", "6.8", "8.8", "10.8"], "A",
  """**Idea:** $\\varepsilon_z = 5\\%$, $\\varepsilon_r = 3\\%$, so $\\varepsilon_x = \\sqrt{25 - 9} = 4\\%$. Regulation $= \\varepsilon_r\\cos\\phi + \\varepsilon_x\\sin\\phi$.

**Steps:** $3\\times0.8 + 4\\times0.6 = 2.4 + 2.4 = $ **4.8 %**.

**Trap:** 6.8 uses 5 % instead of 4 % for the reactance part.

**Also remember:** maximum regulation equals $\\varepsilon_z$ (5 %), at a pf of $\\varepsilon_r/\\varepsilon_z = 0.6$ lagging.""", nature="NUMERICAL")

Q(W, "gate-2019-8", "em3-regulation", [("GATE-2019", 8, 1)],
  "A 5 kVA, 50 V / 100 V, single-phase transformer has a secondary terminal voltage of 95 V when loaded. The regulation of the transformer is",
  ["4.5 %", "9 %", "5 %", "1 %"], "C",
  """**Idea:** Regulation $= \\dfrac{V_{no-load} - V_{full-load}}{V_{rated}}$; the no-load secondary voltage is the rated 100 V.

**Steps:** $\\dfrac{100 - 95}{100} = $ **5 %**.

**Trap:** Dividing by 95 V gives 5.26 % (not offered).

**Also remember:** a good transformer has 2–5 % regulation.""", nature="NUMERICAL")

Q(W, "aegcl-2023-15", "em3-efficiency", [("AEGCL-2023", 15, 1.5)],
  "A 500 kVA transformer has constant losses of 500 W and copper losses at full load of 2000 W. At what load is the efficiency maximum?",
  ["250 kVA", "500 kVA", "1000 kVA", "125 kVA"], "A",
  """**Idea:** Maximum efficiency when copper loss = iron loss: fraction of full load $x = \\sqrt{P_i/P_{cu,FL}}$.

**Steps:** $x = \\sqrt{500/2000} = \\sqrt{0.25} = 0.5$ → $0.5\\times500 = $ **250 kVA**.

**Trap:** 125 kVA uses $x = 0.25$ (forgot the square root).

**Also remember:** distribution transformers are designed for maximum efficiency at about 50–70 % load.""",
  nature="NUMERICAL", asked=["Forest Ranger 2025 Q28 (300 W iron, 600 W copper → 70.7 %)"])

Q(W, "aegcl-2023-16", "em3-efficiency", [("AEGCL-2023", 16, 1.5)],
  "The full-load copper loss and iron loss of a transformer are 1000 W and 500 W, respectively. The copper and iron losses at 50 % loading of the transformer will be respectively",
  ["500 W and 500 W", "250 W and 500 W", "250 W and 250 W", "500 W and 250 W"], "B",
  """**Idea:** Copper loss $\\propto (\\text{load})^2$; iron loss is constant (depends on voltage and frequency, not load).

**Steps:** Copper: $1000\\times0.5^2 = 250$ W. Iron: 500 W. **250 W and 500 W.**

**Trap:** Halving the copper loss (500 W) instead of quartering it.

**Also remember:** at no load the total loss is just the core loss.""", nature="NUMERICAL", asked=["JE PHE 2025 Q48 (total loss at no load = core loss)"])

Q(W, "gate-2013-9", "em3-efficiency", [("GATE-2013", 9, 1)],
  "A single-phase transformer has no-load loss of 64 W, as obtained from an open-circuit test. When a short-circuit test is performed on it with 90 % of the rated currents flowing in its both LV and HV windings, the measured loss is 81 W. The transformer has maximum efficiency when operated at",
  ["50.0 % of the rated current", "64.0 % of the rated current", "80.0 % of the rated current", "88.8 % of the rated current"], "C",
  """**Idea:** First get full-load copper loss, then $x = \\sqrt{P_i/P_{cu,FL}}$.

**Steps:** $P_{cu,FL} = 81/0.9^2 = 81/0.81 = 100$ W. $x = \\sqrt{64/100} = 0.8$: **80 % of rated current**.

**Trap:** Using 81 W directly gives 88.9 %.

**Also remember:** the numbers 64, 81, 100 are chosen as perfect squares; expect such clean numbers.""", nature="NUMERICAL")

Q(W, "gate-1998-1-8", "em3-efficiency", [("GATE-1998", "1.8", 1)],
  "The efficiency of a 100 kVA transformer is 0.98 at full as well as at half load. For this transformer at full load the copper loss",
  ["is less than core loss", "is equal to core loss", "is more than core loss", "None of the above"], "C",
  """**Idea:** Efficiency is the same at two loads, so its maximum lies between them, at $x = \\sqrt{1\\times0.5} = 0.707$.

**Steps:** Maximum efficiency at 70.7 % load means $P_i = 0.5P_{cu,FL}$: at full load copper loss is **more than** core loss (twice).

**Trap:** Equal losses happen at the maximum-efficiency load, not at full load.

**Also remember:** if η is equal at loads $x_1$ and $x_2$, then $x_{max} = \\sqrt{x_1x_2}$.""")
