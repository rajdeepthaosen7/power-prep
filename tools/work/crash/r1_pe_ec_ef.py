from r1_lib import Q
P = ("power-electronics", "03-controlled-rectifiers")
CR, HP, PF, DC = ("controlled-rectifiers-output-v-pf-overlap-18", "harmonics-input-power-factor-234",
                  "input-power-factor-with-harmonics-distortion-factor-339", "dual-converter-four-quadrant-20")

Q(P, "gate-2007-13", CR, [("GATE-2007", 13, 1), ("APGCL-2023", 86, 1.5)],
  "A single-phase fully controlled thyristor bridge ac-dc converter is operating at a firing angle of 25° and an overlap angle of 10° with constant dc output current of 20 A. The fundamental power factor (displacement factor) at input ac mains is",
  ["0.78", "0.827", "0.866", "0.9"], "C",
  """**Idea:** With overlap $\\mu$, displacement factor $\\approx \\cos(\\alpha + \\mu/2)$.

**Steps:** $\\cos(25^\\circ + 5^\\circ) = \\cos30^\\circ = $ **0.866**.

**Trap:** $\\cos25^\\circ = 0.906$ ignores overlap.

**Also remember:** overlap lowers the output voltage: $V_{dc} = \\frac{V_m}{\\pi}[\\cos\\alpha + \\cos(\\alpha+\\mu)]$.""",
  nature="NUMERICAL")

Q(P, "gate-2007-14", CR, [("GATE-2007", 14, 1)],
  "A three-phase, fully-controlled thyristor bridge converter is used as a line commutated inverter to feed 50 kW power at 420 V dc to a three-phase, 415 V (line), 50 Hz ac mains. Consider dc link current to be constant. The rms current of the thyristor is",
  ["119.05 A", "79.37 A", "68.73 A", "39.68 A"], "C",
  """**Idea:** Each thyristor conducts $I_d$ for 120° out of 360°.

**Steps:** $I_d = 50000/420 = 119.05$ A. $I_{T,rms} = I_d/\\sqrt3 = $ **68.73 A**.

**Trap:** 39.68 A is the **average** thyristor current ($I_d/3$).

**Also remember:** ac line current rms $= \\sqrt{2/3}\\,I_d$.""",
  nature="NUMERICAL", diff=2)

Q(P, "gate-2007-18", CR, [("GATE-2007", 18, 1)],
  "A single phase full-wave half-controlled bridge converter feeds an inductive load. The two SCRs in the converter are connected to a common DC bus. The converter has to have a freewheeling diode",
  ["because the converter inherently does not provide for free-wheeling",
   "because the converter does not provide for free-wheeling for high values of triggering angles",
   "or else the free-wheeling action of the converter will cause shorting of the AC supply",
   "or else if a gate pulse to one of the SCRs is missed, it will subsequently cause a high load current in the other SCR"], "D",
  """**Idea:** With SCRs on a common bus, freewheeling happens through one SCR and one diode of the same leg.

**Steps:** If a gate pulse is missed, the conducting SCR never turns off: it keeps conducting through every half cycle (the converter runs as an uncontrolled half-wave rectifier) and that SCR carries a large current. The extra diode prevents this: **option D**.

**Trap:** The bridge does freewheel by itself, so A is wrong.

**Also remember:** freewheeling diodes also improve input power factor.""",
  diff=2)

Q(P, "gate-2010-25", CR, [("GATE-2010", 25, 1), ("APGCL-2023", 88, 1.5)],
  "A fully controlled thyristor converter is fed from a single-phase source. When the firing angle is 0°, the dc output voltage of the converter is 300 V. What will be the output voltage for a firing angle of 60°, assuming continuous conduction?",
  ["150 V", "210 V", "300 V", "100π V"], "A",
  """**Idea:** Full converter, continuous current: $V_{dc} = V_{d0}\\cos\\alpha$.

**Steps:** $300\\cos60^\\circ = $ **150 V**.

**Trap:** $(1+\\cos\\alpha)/2$ applies to half-controlled bridges (gives 225 V).

**Also remember:** for $\\alpha > 90^\\circ$ the output goes negative (inverter mode).""",
  nature="NUMERICAL")

Q(P, "gate-2012-23", CR, [("GATE-2012", 23, 1)],
  "A half-controlled single-phase bridge rectifier is supplying an R-L load. It is operated at a firing angle $\\alpha$ and the load current is continuous. The fraction of cycle that the freewheeling diode conducts is",
  ["1/2", "$(1 - \\alpha/\\pi)$", "$\\alpha/2\\pi$", "$\\alpha/\\pi$"], "D",
  """**Idea:** The load current freewheels from $0$ to $\\alpha$ in every half cycle (output would go negative otherwise).

**Steps:** Two intervals of $\\alpha$ per $2\\pi$: fraction $= 2\\alpha/2\\pi = $ **$\\alpha/\\pi$**.

**Trap:** $\\alpha/2\\pi$ counts only one half cycle.

**Also remember:** each SCR conducts $(\\pi - \\alpha)$ per cycle.""",
  nature="NUMERICAL")

Q(P, "gate-2017-s2-11", CR, [("GATE-2017_2", 11, 1)],
  "A phase-controlled, single-phase, full-bridge converter is supplying a highly inductive DC load. The converter is fed from a 230 V, 50 Hz AC source. The fundamental frequency in Hz of the voltage ripple on the DC side is",
  ["25", "50", "100", "300"], "C",
  """**Idea:** Ripple frequency $= p\\times f$ for a $p$-pulse converter.

**Steps:** Single-phase full bridge is 2-pulse: $2\\times50 = $ **100 Hz**.

**Trap:** 300 Hz is a 3-phase bridge.

**Also remember:** 3-phase half-wave: 150 Hz; 3-phase bridge: 300 Hz.""",
  asked=["APSC JM (APGCL) 2023 Q85 and Assistant Engineer (PHE) 2024 Q33 ask the 3-phase full converter: 300 Hz."])

Q(P, "gate-2017-s2-16", CR, [("GATE-2017_2", 16, 1)],
  "The figure shows a controlled rectifier supplied from a 230 V, 50 Hz, 1-phase voltage source and a 10:1 ideal transformer, feeding a resistive load R. Assume that all devices are ideal. The firing angles of the thyristors T1 and T2 are 90° and 270° respectively. The RMS value of the current through diode D3 in amperes is\n\n![Circuit](fig:q-gate2017s2-16)",
  ["0", "1.15", "2.30", "3.25"], "A",
  """**Idea:** D3 is a freewheeling diode across a **purely resistive** load.

**Steps:** With no inductance the load current falls to zero with the voltage; nothing pushes current through D3. Its current is **0**.

**Trap:** Calculating a freewheeling current as if the load were inductive.

**Also remember:** freewheeling diodes matter only for inductive loads.""",
  status="UNVERIFIED", nat=(0, 0), typ="NAT")

Q(P, "gate-2018-23", HP, [("GATE-2018", 23, 1)],
  "The waveform of the current drawn by a semi-converter from a sinusoidal AC voltage source is a quasi-square wave of height $I_0$ conducting from 30° to 180° (and −$I_0$ from 210° to 360°). If $I_0 = 20$ A, the rms value of the fundamental component of the current is (A)\n\n![Waveform](fig:q-gate2018-23)",
  ["15.59", "17.39", "18.01", "19.32"], "B",
  """**Idea:** Quasi-square wave of pulse width $\\pi - \\alpha$: $I_{1,rms} = \\dfrac{2\\sqrt2}{\\pi}I_0\\cos(\\alpha/2)$.

**Steps:** $0.9003\\times20\\times\\cos15^\\circ = 0.9003\\times20\\times0.9659 = $ **17.39 A**.

**Trap:** Using $\\cos\\alpha$ instead of $\\cos(\\alpha/2)$.

**Also remember:** a semi-converter's displacement factor is $\\cos(\\alpha/2)$, better than a full converter's $\\cos\\alpha$.""",
  nature="NUMERICAL", diff=2, nat=(17.2, 17.6), typ="NAT")

Q(P, "gate-2018-3", CR, [("GATE-2018", 3, 1)],
  "A single phase fully controlled rectifier is supplying a load with an anti-parallel diode as shown in the figure. All switches and diodes are ideal. Which one of the following is true for instantaneous load voltage and current?\n\n![Circuit](fig:q-gate2018-03)",
  ["$v_o \\ge 0$ & $i_o < 0$", "$v_o < 0$ & $i_o < 0$", "$v_o \\ge 0$ & $i_o \\ge 0$", "$v_o < 0$ & $i_o \\ge 0$"], "C",
  """**Idea:** The diode across the load turns on the moment $v_o$ tries to go negative (it clamps $v_o$ at 0).

**Steps:** So $v_o \\ge 0$; thyristors pass current only one way, so $i_o \\ge 0$: **option C**.

**Trap:** Without the diode, a full converter can give $v_o < 0$ with $i_o > 0$.

**Also remember:** the diode makes the full converter behave like a semi-converter (first quadrant only).""")

Q(P, "gate-2019-9", HP, [("GATE-2019", 9, 1)],
  "A six-pulse thyristor bridge rectifier is connected to a balanced three-phase, 50 Hz AC source. Assuming that the DC output current of the rectifier is constant, the lowest harmonic component in the AC input current is",
  ["100 Hz", "150 Hz", "250 Hz", "300 Hz"], "C",
  """**Idea:** A $p$-pulse converter has input current harmonics of order $kp \\pm 1$.

**Steps:** $p = 6$: 5th, 7th, 11th... Lowest $= 5\\times50 = $ **250 Hz**.

**Trap:** 300 Hz is the lowest **output voltage** ripple, not the input current harmonic.

**Also remember:** 12-pulse converters push the lowest to the 11th.""")

Q(P, "gate-2022-33", PF, [("GATE-2022", 33, 1)],
  "The voltage at the input of an AC-DC rectifier is $v(t) = 230\\sqrt2\\sin\\omega t$, where $\\omega = 2\\pi\\times50$ rad/s. The input current is $i(t) = 10\\sin(\\omega t - \\pi/3) + 4\\sin(3\\omega t - \\pi/6) + 3\\sin(5\\omega t - \\pi/3)$. The input power factor (rounded off to two decimal places) is",
  ["0.45 lag", "0.50 lag", "0.89 lag", "0.97 lag"], "A",
  """**Idea:** pf = distortion factor × displacement factor $= \\dfrac{I_1}{I}\\cos\\phi_1$.

**Steps:** $I_1/I = 10/\\sqrt{100+16+9} = 10/11.18 = 0.894$; $\\cos60^\\circ = 0.5$. pf $= $ **0.45 lag**.

**Trap:** 0.5 is only the displacement factor.

**Also remember:** harmonic currents carry no power when the voltage is a pure sine.""",
  nature="NUMERICAL", diff=2, nat=(0.44, 0.46), typ="NAT")

Q(P, "gate-2025-27", PF, [("GATE-2025", 27, 1)],
  "The input voltage and current of a converter are $v(t) = 300\\sin(\\omega t)$ V and $i(t) = 10\\sin(\\omega t - \\pi/6) + 2\\sin(3\\omega t + \\pi/6) + \\sin(5\\omega t + \\pi/2)$ A, where $\\omega = 2\\pi\\times50$ rad/s. The input power factor of the converter is closest to",
  ["0.845", "0.867", "0.887", "1.0"], "A",
  """**Idea:** pf $= \\dfrac{I_1}{I}\\cos\\phi_1$.

**Steps:** $I_1/I = 10/\\sqrt{100+4+1} = 0.976$; $\\cos30^\\circ = 0.866$. pf $= 0.976\\times0.866 = $ **0.845**.

**Trap:** 0.866 ignores the harmonics.

**Also remember:** peak or rms values both work for the ratio, as long as you use the same for all.""",
  nature="NUMERICAL")

Q(P, "gate-2026-26", PF, [("GATE-2026", 26, 1)],
  "A single-phase voltage source $v_s = 325\\sin(2\\pi50t)$ V delivers a current $i = 12\\sin(2\\pi50t) + 9\\sin(2\\pi150t)$ A to a load. The load power factor, correct up to two decimal places, is",
  ["1.00", "0.80", "0.65", "0.57"], "B",
  """**Idea:** The fundamental is in phase (displacement factor 1); only distortion lowers pf.

**Steps:** pf $= 12/\\sqrt{12^2+9^2} = 12/15 = $ **0.80**.

**Trap:** "In phase" does not mean unity pf when harmonics flow.

**Also remember:** THD here $= 9/12 = 75\\%$.""",
  nature="NUMERICAL")

Q(P, "gate-1997-1-11", DC, [("GATE-1997", "1.11", 1)],
  "In a dual converter, the circulating current",
  ["allows smooth reversal of load current, but increases the response time",
   "does not allow smooth reversal of load current, but reduces the response time",
   "allows smooth reversal of load current with improved speed of response",
   "flows only if there is no interconnecting inductor"], "C",
  """**Idea:** In circulating-current mode both converters are always on (one rectifying, one inverting), linked by a reactor.

**Steps:** Load current can reverse at once, smoothly: **smooth reversal with fast response**.

**Trap:** The reactor limits the circulating current; it does not stop it.

**Also remember:** non-circulating mode needs a dead time, so it is slower.""")

Q(P, "gate-2000-1-17", CR, [("GATE-2000", "1.17", 1)],
  "A three phase semi-converter feeds the armature of a separately excited dc motor, supplying a non-zero torque. For steady state operation, the motor armature current is found to drop to zero at certain instances of time. At such instances, the voltage across the motor armature assumes a value that is",
  ["equal to the instantaneous value of the ac phase voltage", "equal to the instantaneous value of the motor back emf", "arbitrary", "zero"], "B",
  """**Idea:** With zero current there is no $IR$ or $L\\,di/dt$ drop.

**Steps:** The armature terminals show only the induced voltage: **back emf**.

**Trap:** "Zero" would be the freewheeling period, when current flows through the diode.

**Also remember:** this is discontinuous conduction; it raises the average output voltage.""")

Q(P, "gate-2000-1-18", HP, [("GATE-2000", "1.18", 1)],
  "A thyristorised, three phase, fully controlled converter feeds a dc load that draws a constant current. Then the input ac line current to the converter has",
  ["an rms value equal to the dc load current", "an average value equal to the dc load current",
   "a peak value equal to the dc load current", "a fundamental frequency component whose rms value is equal to the dc load current"], "C",
  """**Idea:** Each line carries $+I_d$ for 120°, zero for 60°, $-I_d$ for 120°, zero for 60°.

**Steps:** So its **peak equals $I_d$**. The rms is $\\sqrt{2/3}I_d$ and the average is 0.

**Trap:** The fundamental rms is $0.78I_d$, not $I_d$.

**Also remember:** $I_{1,rms} = \\frac{\\sqrt6}{\\pi}I_d$.""")

Q(P, "gate-2003-30", CR, [("GATE-2003", 30, 1)],
  "A fully controlled natural commutated 3-phase bridge rectifier is operating with a firing angle $\\alpha = 30^\\circ$. The peak to peak voltage ripple expressed as a ratio of the peak output dc voltage at the output of the converter bridge is",
  ["0.5", "$\\dfrac{\\sqrt3}{2}$", "$1 - \\dfrac{\\sqrt3}{2}$", "$\\sqrt3 - 1$"], "A",
  """**Idea:** The output follows line voltage $V_{mL}\\sin\\theta$ from $\\theta = 60^\\circ + \\alpha$ to $120^\\circ + \\alpha$.

**Steps:** $\\alpha = 30^\\circ$: 90° to 150°. Max $= V_{mL}$ (at 90°), min $= V_{mL}\\sin150^\\circ = 0.5V_{mL}$. Ripple/peak $= $ **0.5**.

**Trap:** At $\\alpha = 0$ the ratio is $1 - \\sqrt3/2$ (option C).

**Also remember:** ripple grows with $\\alpha$.""",
  nature="NUMERICAL", diff=2)

Q(P, "gate-2004-30", CR, [("GATE-2004", 30, 1)],
  "A 3-phase half-wave rectifier is fed from a symmetrical 3-phase four-wire system with line-to-line voltage 100 V and supply frequency 400 Hz. The ripple frequency at the output is",
  ["400 Hz", "800 Hz", "1200 Hz", "2400 Hz"], "C",
  """**Idea:** 3-phase half-wave is a 3-pulse converter.

**Steps:** $3\\times400 = $ **1200 Hz**.

**Trap:** The 100 V is extra data.

**Also remember:** 400 Hz supplies are used in aircraft.""")

Q(P, "aegcl-2023-73", CR, [("AEGCL-2023", 73, 1.5)],
  "An SCR is used for converting a.c. to d.c. (single-phase half-wave). The anode supply is 230 V, 50 Hz and the firing angle is adjusted to 60°. The d.c. output voltage is",
  ["230 V", "162.6 V", "78 V", "115 V"], "C",
  """**Idea:** Half-wave controlled, resistive load: $V_{dc} = \\dfrac{V_m}{2\\pi}(1 + \\cos\\alpha)$.

**Steps:** $V_m = 325.3$ V: $\\dfrac{325.3}{6.283}\\times1.5 = $ **77.6 ≈ 78 V**.

**Trap:** The full-wave formula doubles it (155 V).

**Also remember:** at $\\alpha = 0$: $V_m/\\pi = 0.45V_{rms}$.""",
  nature="NUMERICAL")

Q(P, "aegcl-2023-76", CR, [("AEGCL-2023", 76, 1.5)],
  "The maximum d.c. voltage available from a single-phase fully controlled bridge converter supplying a motor and operating from a low-impedance 230 V main is",
  ["207 V", "230 V", "115 V", "146 V"], "A",
  """**Idea:** Maximum at $\\alpha = 0$: $V_{dc} = 2V_m/\\pi = 0.9V_{rms}$.

**Steps:** $0.9\\times230 = $ **207 V**.

**Trap:** 230 V is the rms ac, not the dc output.

**Also remember:** 3-phase bridge: $1.35V_L$.""",
  nature="NUMERICAL")

Q(P, "apdcl-2023-19", CR, [("APDCL-2023", 19, 1.5)],
  "In a 3-phase full converter, the output voltage during overlap is equal to",
  ["zero", "source voltage", "source voltage minus the inductance drop", "average value of the conducting-phase voltages"], "D",
  """**Idea:** During overlap two phases are shorted through the source inductances.

**Steps:** The common point sits at the **average of the two conducting phase voltages**.

**Trap:** It is not zero (that is single-phase overlap).

**Also remember:** in a single-phase bridge the output is zero during overlap.""")

Q(P, "aephe-2024-50", CR, [("AEPHE-2024", 50, 1)],
  "In a thyristor converter, a free-wheeling diode is used to",
  ["add to the conduction current of the thyristor", "oppose the thyristor conduction",
   "conduct the load current during the OFF period of the thyristors", "turn on the thyristors"], "C",
  """**Idea:** Inductive load current cannot stop suddenly.

**Steps:** When the thyristors are off (or the output would go negative), the diode carries the **load current during the OFF period**.

**Trap:** It does not help turn-on.

**Also remember:** it also lets the thyristors turn off and improves input pf.""")

Q(P, "eiped-2024-70", CR, [("EIPED-2024", 70, 1)],
  "A converter which can operate both in 3-pulse and 6-pulse mode is a",
  ["1-phase full-converter", "3-phase half-wave converter", "3-phase semi-converter", "3-phase full-converter"], "C",
  """**Idea:** A 3-phase semi-converter has 3 thyristors and 3 diodes.

**Steps:** For $\\alpha < 60^\\circ$ it works as 6-pulse; for $\\alpha > 60^\\circ$ freewheeling appears and it works as 3-pulse. Answer: **3-phase semi-converter**.

**Trap:** A full converter is always 6-pulse.

**Also remember:** ripple frequency changes from 300 Hz to 150 Hz.""")

# =========================== Circuits: theorems ===========================
E = ("electric-circuits", "04-theorems")
SP, TH, MP, DS = "superposition-164", "thevenin-norton-36", "maximum-power-transfer-40", "dependent-sources-impedance-237"

Q(E, "gate-2007-7", TH, [("GATE-2007", 7, 1)],
  "The circuit shown in the figure is\n\n![Circuit](fig:q-gate2007-07)",
  ["a voltage source with voltage $\\dfrac{rV}{R_1\\parallel R_2}$", "a voltage source with voltage $\\dfrac{r\\parallel R_2}{R_1}V$",
   "a current source with current $\\dfrac{r\\parallel R_2}{R_1+R_2}\\cdot\\dfrac{V}{r}$", "a current source with current $\\dfrac{R_2}{R_1+R_2}\\cdot\\dfrac{V}{r}$"], "D",
  """**Idea:** The op-amp forces the voltage across $r$ to equal its + input voltage, whatever the load.

**Steps:** + input $= \\dfrac{R_2}{R_1+R_2}V$. Load current $= $ that / $r$, independent of the load: a **current source** of $\\dfrac{R_2}{R_1+R_2}\\cdot\\dfrac{V}{r}$.

**Trap:** The load is inside the feedback loop, so its value does not matter.

**Also remember:** this is a voltage-to-current converter (transconductance amplifier).""",
  diff=2)

Q(E, "gate-2008-2", TH, [("GATE-2008", 2, 1), ("AEPHE-2024", 4, 1)],
  "The Thevenin's equivalent of a circuit operating at $\\omega = 5$ rad/s has $V_{oc} = 3.71\\angle-15.9^\\circ$ V and $Z_0 = 2.38 - j0.667\\ \\Omega$. At this frequency, the minimal realization of the Thevenin's impedance will have a",
  ["resistor, a capacitor and an inductor", "resistor and a capacitor", "resistor and an inductor", "capacitor and an inductor"], "B",
  """**Idea:** At one frequency, $R - jX$ needs just a resistor and a capacitor in series.

**Steps:** $2.38\\ \\Omega$ + capacitor with $1/(5C) = 0.667$: **R and C**.

**Trap:** "Minimal" rules out extra elements.

**Also remember:** a positive imaginary part would need an inductor.""",
  asked=["APSC Assistant Engineer (PHE) 2024 Q4, the same question."])

Q(E, "gate-2011-16", MP, [("GATE-2011", 16, 1)],
  "A 10 V source feeds a 3 Ω load through a 6 Ω resistor, and a variable resistor R is connected in parallel with the 6 Ω resistor. The value of R required for the transfer of maximum power to the load is",
  ["zero", "3 Ω", "6 Ω", "infinity"], "A",
  """**Idea:** Here the **load is fixed** and the source side is varied, so the matching rule does not apply.

**Steps:** Load power $= I^2\\times3$ is largest when the series resistance is smallest: $R = $ **0** (shorts the 6 Ω), giving $10^2/3 = 33.3$ W.

**Trap:** Choosing $R$ so that the source resistance equals 3 Ω.

**Also remember:** $R_L = R_{Th}$ is for choosing the **load**.""",
  diff=2)

Q(E, "gate-2013-7", MP, [("GATE-2013", 7, 1)],
  "A source $v_s(t) = V\\cos100\\pi t$ has an internal impedance of $(4 + j3)\\ \\Omega$. If a purely resistive load connected to this source has to extract the maximum power out of the source, its value in Ω should be",
  ["3", "4", "5", "7"], "C",
  """**Idea:** For a purely resistive load, $R_L = |Z_s|$.

**Steps:** $|4 + j3| = $ **5 Ω**.

**Trap:** 4 Ω takes only the real part.

**Also remember:** if the load can be complex, use the conjugate $4 - j3$.""",
  nature="NUMERICAL")

Q(E, "gate-2014-s3-24", MP, [("GATE-2014", "S3-Q24", 1), ("AEGCL-2023", 87, 1.5)],
  "A non-ideal voltage source $V_s$ has an internal impedance of $Z_s$. If a purely resistive load is to be chosen that maximizes the power transferred to the load, its value must be",
  ["0", "real part of $Z_s$", "magnitude of $Z_s$", "complex conjugate of $Z_s$"], "C",
  """**Idea:** With only $R_L$ free, set $dP/dR_L = 0$.

**Steps:** Result: $R_L = |Z_s|$: **magnitude of $Z_s$**.

**Trap:** The conjugate needs a reactive load, which is not allowed here.

**Also remember:** efficiency at maximum power (DC) is 50 %.""")

Q(E, "gate-2014-s2-11", TH, [("GATE-2014", "S2-Q11", 1)],
  "Assuming an ideal transformer, the Thevenin's equivalent voltage and impedance as seen from the terminals x and y for the circuit in figure are\n\n![Circuit](fig:q-gate2014s2-11)",
  ["$2\\sin(\\omega t)$, 4 Ω", "$1\\sin(\\omega t)$, 1 Ω", "$1\\sin(\\omega t)$, 2 Ω", "$2\\sin(\\omega t)$, 0.5 Ω"], "A",
  """**Idea:** A 1:2 transformer doubles voltage and multiplies impedance by $2^2 = 4$.

**Steps:** $V_{Th} = 2\\sin\\omega t$, $Z_{Th} = 1\\times4 = $ **4 Ω**.

**Trap:** Multiplying impedance by 2 instead of 4.

**Also remember:** impedance moves across a transformer as the turns ratio squared.""",
  nature="NUMERICAL")

Q(E, "gate-2020-19", TH, [("GATE-2020", 19, 1)],
  "The Thevenin equivalent voltage $V_{TH}$, in V (rounded off to 2 decimal places), of the network shown below is\n\n![Circuit](fig:q-gate2020-19)",
  ["4.00", "9.00", "14.00", "19.00"], "C",
  """**Idea:** With the output open, no current flows in the 3 Ω series resistor, so $V_{TH}$ = voltage of the middle node.

**Steps:** All 5 A of the current source must return through the 2 Ω resistor to the 4 V source: $V_N = 4 + 5\\times2 = $ **14 V**. The 3 Ω across the 4 V source does not matter.

**Trap:** Including the 3 Ω across the ideal source.

**Also remember:** an element in parallel with an ideal voltage source is redundant.""",
  nature="NUMERICAL", nat=(14, 14), typ="NAT")

Q(E, "gate-2021-4", DS, [("GATE-2021", 4, 1)],
  "For the network shown, the equivalent Thevenin voltage and Thevenin impedance as seen across terminals 'ab' is\n\n![Circuit](fig:q-gate2021-04)",
  ["10 V in series with 12 Ω", "65 V in series with 15 Ω", "50 V in series with 2 Ω", "35 V in series with 2 Ω"], "B",
  """**Idea:** With a dependent source, find $V_{oc}$, then use a test source for $R_{Th}$.

**Steps:** Open circuit: $i_1 = 5$ A, so $V_{10\\Omega} = 50$ V and the source adds $3i_1 = 15$ V: $V_{Th} = 65$ V. Test: kill 5 A, push $I$ in at a: $i_1 = I$, $V = 2I + 3I + 10I = 15I$: $R_{Th} = 15\\ \\Omega$. **65 V with 15 Ω**.

**Trap:** Killing the dependent source gives 12 Ω.

**Also remember:** never switch off a dependent source.""",
  nature="NUMERICAL", diff=2)

Q(E, "gate-2026-24", TH, [("GATE-2026", 24, 1)],
  "For the circuit shown, which one of the following options correctly identifies the Thevenin's equivalent parameters between nodes Y and Z?\n\n![Circuit](fig:q-gate2026-24)",
  ["$V_{TH} = 100$ V, $R_{TH} = 10$ kΩ", "$V_{TH} = 140$ V, $R_{TH} = 0$ Ω", "$V_{TH} = 100$ V, $R_{TH} = 0$ Ω", "$V_{TH} = 140$ V, $R_{TH} = 10$ kΩ"], "C",
  """**Idea:** Ideal voltage sources fix node voltages directly.

**Steps:** Taking W as reference: X = 100 V, Y = X + 20 = 120 V, Z = 20 V. So $V_{YZ} = 100$ V. Killing the sources shorts Y to X to W and Z to W, so $R_{TH} = 0$. **100 V, 0 Ω**.

**Trap:** The resistors are all in parallel with ideal sources, so they do not appear in $R_{TH}$.

**Also remember:** an ideal voltage source has zero internal resistance.""",
  nature="NUMERICAL", diff=2)

Q(E, "gate-1998-1-1", MP, [("GATE-1998", "1.1", 1)],
  "A sinusoidal source of voltage $V$ and frequency $f$ is connected to a series circuit of variable resistance $R$ and a fixed reactance $X$. The locus of the tip of the current phasor $I$, as $R$ is varied from 0 to ∞, is",
  ["a semicircle with a diameter of $V/X$", "a straight line with a slope of $R/X$", "an ellipse with $V/R$ as major axis", "a circle of radius $R/X$ and origin at $(0, V/2)$"], "A",
  """**Idea:** $I = V/(R + jX)$; as $R$ varies, the tip of $I$ moves on a circle through the origin.

**Steps:** At $R = 0$: $|I| = V/X$ (90° lag); at $R = \\infty$: $I = 0$. Only $R \\ge 0$ is used, so a **semicircle of diameter $V/X$**.

**Trap:** Thinking the locus is a straight line.

**Also remember:** this circle diagram is the basis of induction-motor circle diagrams.""",
  diff=2)

Q(E, "gate-2003-3", TH, [("GATE-2003", 3, 1)],
  "A source $100\\angle0^\\circ$ V is in series with $Z_1 = 10\\angle-60^\\circ\\ \\Omega$. $Z_2 = 10\\angle60^\\circ\\ \\Omega$ is connected from the far end of $Z_1$ to the return line, and $Z_3 = 50\\angle53.13^\\circ\\ \\Omega$ runs from that same node to terminal X (terminal Y is the return line). The Thevenin impedance seen from X-Y is",
  ["56.6∠45°", "60∠30°", "70∠30°", "34.4∠65°"], "A",
  """**Idea:** $Z_{Th} = Z_3 + (Z_1\\parallel Z_2)$ with the source shorted.

**Steps:** $Z_1 + Z_2 = 10\\angle-60^\\circ + 10\\angle60^\\circ = 10$. $Z_1\\parallel Z_2 = 100/10 = 10\\ \\Omega$. $Z_3 = 30 + j40$. Total $= 40 + j40 = $ **56.6∠45°**.

**Trap:** Adding magnitudes (10 + 50) instead of phasors.

**Also remember:** $Z_1, Z_2$ are a conjugate pair: their parallel combination is purely resistive.""",
  nature="NUMERICAL", diff=2)

Q(E, "aegcl-2023-79", SP, [("AEGCL-2023", 79, 1.5)],
  "A d.c. circuit has a voltage source V, a current source I and several resistors. A particular resistor R dissipates a power of 2 W when V alone is active. The same resistor dissipates a power of 8 W when I alone is active. Both sources drive current through R in the same direction. The power dissipated by R when both the sources are active will be",
  ["10 W", "18 W", "6 W", "zero"], "B",
  """**Idea:** Superposition applies to **currents**, not powers.

**Steps:** $I_1 = \\sqrt{2/R}$, $I_2 = \\sqrt{8/R} = 2I_1$. Total $= 3I_1$, power $= 9\\times2 = $ **18 W**.

**Trap:** 2 + 8 = 10 W adds powers.

**Also remember:** if the currents opposed, the power would be $(2-1)^2\\times2 = 2$ W.

*Note:* in the paper a figure fixes the directions; the expected answer (18 W) is for currents in the same direction, as stated here.""",
  nature="NUMERICAL", diff=2)

Q(E, "apdcl-2023-44", MP, [("APDCL-2023", 44, 1.5)],
  "Under the condition of maximum power transfer, a voltage source is delivering a power of 30 W to the load. The power generated by the source is",
  ["30 W", "45 W", "60 W", "90 W"], "C",
  """**Idea:** At maximum power transfer $R_L = R_{Th}$, so the same power is lost inside.

**Steps:** Generated $= 30 + 30 = $ **60 W** (efficiency 50 %).

**Trap:** The source also feeds its own internal resistance.

**Also remember:** that is why power systems never run at maximum power transfer.""",
  nature="NUMERICAL")

Q(E, "jmaegcl-2023-3", TH, [("JMAEGCL-2023", 3, 1), ("JMAPGCL-2023", 66, 1)],
  "Norton's equivalent circuit consists of a",
  ["voltage source in parallel with impedance", "voltage source in series with impedance", "current source in series with impedance", "current source in parallel with impedance"], "D",
  """**Idea:** Norton = current source $I_N$ (short-circuit current) with $Z_N = Z_{Th}$ in parallel.

**Steps:** Answer: **current source in parallel with impedance**.

**Trap:** Thevenin is a voltage source in series.

**Also remember:** $V_{Th} = I_N Z_{Th}$.""",
  asked=["APSC JM (APGCL) 2023 Q66, the same question."])

Q(E, "aephe-2024-37", SP, [("AEPHE-2024", 37, 1)],
  "The principles of homogeneity and superposition are applied to",
  ["linear time-invariant systems", "non-linear time-invariant systems", "linear time-variant systems", "non-linear time-variant systems"], "A",
  """**Idea:** Homogeneity + additivity together define **linearity**.

**Steps:** Among the options the intended answer is **linear time-invariant** systems.

**Trap:** Strictly, superposition holds for linear time-variant systems too; but non-linear systems never obey it.

**Also remember:** a diode circuit is non-linear: superposition fails.""")

Q(E, "jephe-2025-17", SP, [("JEPHE-2025", 17, 1)],
  "The superposition theorem is used when the circuit contains",
  ["a single voltage source", "multiple voltage and current sources", "only passive elements", "none of the above"], "B",
  """**Idea:** Superposition takes one source at a time.

**Steps:** It is useful when there are **multiple sources**.

**Trap:** With one source there is nothing to superpose.

**Also remember:** turn off voltage sources by shorting, current sources by opening; keep dependent sources.""")

# =========================== EMF: magnetostatics ===========================
F = ("electromagnetic-fields", "03-magnetostatics")
BS, DB, BC, LF = "biot-savart-ampere-s-law-49", "divergence-of-b-solenoidal-field-133", "magnetic-boundary-conditions-288", "lorentz-force-charge-in-e-and-b-fields-351"
CA = "curl-ampere-s-law-current-density-170"

Q(F, "gate-2013-10", DB, [("GATE-2013", 10, 1)],
  "The flux density at a point in space is given by $\\mathbf{B} = 4x\\,\\mathbf{a}_x + 2ky\\,\\mathbf{a}_y + 8\\,\\mathbf{a}_z$ Wb/m². The value of constant $k$ must be equal to",
  ["−2", "−0.5", "+0.5", "+2"], "A",
  """**Idea:** Every magnetic field has $\\nabla\\cdot\\mathbf{B} = 0$.

**Steps:** $4 + 2k + 0 = 0 \\Rightarrow k = $ **−2**.

**Trap:** None.

**Also remember:** $\\nabla\\cdot\\mathbf{B} = 0$ means no magnetic monopoles.""",
  nature="NUMERICAL")

Q(F, "gate-2016-s1-14", BC, [("GATE-2016", "S1-Q14", 1)],
  "A soft-iron toroid is concentric with a long straight conductor carrying a direct current I. If the relative permeability $\\mu_r$ of soft-iron is 100, the ratio of the magnetic flux densities at two adjacent points located just inside and just outside the toroid is",
  ["0.01", "1", "10", "100"], "D",
  """**Idea:** The field of a straight wire is circular, i.e. tangential to the toroid surface, so $H$ is continuous.

**Steps:** $H$ same on both sides; $B = \\mu H$, so $B_{in}/B_{out} = \\mu_r = $ **100**.

**Trap:** Normal $B$ is continuous only when the field crosses the surface.

**Also remember:** tangential $H$ and normal $B$ are continuous at a boundary (no surface current).""",
  nat=(100, 100), typ="NAT")

Q(F, "gate-2017-s1-4", BC, [("GATE-2017_1", 4, 1)],
  "A solid iron cylinder is placed in a region containing a uniform magnetic field such that the cylinder axis is parallel to the magnetic field direction. The magnetic field lines inside the cylinder will",
  ["bend closer to the cylinder axis", "bend farther away from the axis", "remain uniform as before", "cease to exist inside the cylinder"], "C",
  """**Idea:** The field runs along the surface (tangential), so $H$ is the same inside and outside.

**Steps:** The lines stay straight and parallel: **uniform as before** (only $B$ is $\\mu_r$ times larger inside).

**Trap:** Bending happens only where lines cross the surface at an angle.

**Also remember:** a long iron rod along a field is how a compass needle concentrates flux.""")

Q(F, "gate-2021-5", DB, [("GATE-2021", 5, 1)],
  "Which one of the following vector functions represents a magnetic field $\\mathbf{B}$? ($\\hat x$, $\\hat y$, $\\hat z$ are unit vectors along the x, y and z axes.)",
  ["$10x\\hat x + 20y\\hat y - 30z\\hat z$", "$10y\\hat x + 20x\\hat y - 10z\\hat z$", "$10z\\hat x + 20y\\hat y - 30x\\hat z$", "$10x\\hat x - 30z\\hat y + 20y\\hat z$"], "A",
  """**Idea:** A valid $\\mathbf{B}$ must have zero divergence.

**Steps:** A: $10 + 20 - 30 = 0$ ✓. B: $0 + 0 - 10$. C: $0 + 20 + 0$. D: $10 + 0 + 0$. Only **A**.

**Trap:** Checking the curl instead.

**Also remember:** a valid static $\\mathbf{E}$ must have zero curl.""",
  nature="NUMERICAL")

Q(F, "gate-2022-23", CA, [("GATE-2022", 23, 1)],
  "A long conducting cylinder having a radius $b$ is placed along the z axis. The current density is $\\mathbf{J} = J_a r^3\\hat z$ for the region $r < b$, where $r$ is the distance in the radial direction. The magnetic field intensity $\\mathbf{H}$ for the region inside the conductor (i.e. for $r < b$) is",
  ["$\\dfrac{J_a}{4}r^4$", "$\\dfrac{J_a}{3}r^3$", "$\\dfrac{J_a}{5}r^4$", "$J_a r^3$"], "C",
  """**Idea:** Ampere's law: $H\\cdot2\\pi r = I_{enc}$.

**Steps:** $I_{enc} = \\int_0^r J_a r'^3\\cdot2\\pi r'\\,dr' = \\dfrac{2\\pi J_a r^5}{5}$. $H = \\dfrac{I_{enc}}{2\\pi r} = $ **$\\dfrac{J_a}{5}r^4$** (along $\\hat\\phi$).

**Trap:** Forgetting the $r'$ from the area element ($2\\pi r'dr'$) gives $J_ar^4/4$.

**Also remember:** uniform $J$ gives $H = Jr/2$ inside.""",
  nature="NUMERICAL", diff=2)

Q(F, "gate-2026-16", LF, [("GATE-2026", 16, 1)],
  "A positive point charge with velocity $\\vec v = 5\\hat x$ enters a region having electric field $\\vec E = 4\\hat y$ and magnetic field $\\vec B = -6\\hat z$. Which one of the following statements is correct for the force on the charge as it enters the region?",
  ["The force will be along the magnetic field but perpendicular to the electric field", "The force will be along the electric field but perpendicular to the magnetic field",
   "The force will be perpendicular to both electric and magnetic field", "The magnetic field does not exert any force on the charge"], "B",
  """**Idea:** $\\vec F = q(\\vec E + \\vec v\\times\\vec B)$.

**Steps:** $\\vec v\\times\\vec B = 5\\hat x\\times(-6\\hat z) = -30(\\hat x\\times\\hat z) = +30\\hat y$. Total $\\propto (4 + 30)\\hat y$: **along E, perpendicular to B**.

**Trap:** $\\hat x\\times\\hat z = -\\hat y$, not $+\\hat y$.

**Also remember:** the magnetic force never does work (it is perpendicular to $\\vec v$).""",
  nature="NUMERICAL")

Q(F, "gate-1999-1-2", BS, [("GATE-1999", "1.2", 1)],
  "Two parallel wires separated by a distance d are carrying a current I in the same direction. The magnetic field along a line running parallel to these wires and midway between them",
  ["depends upon I", "is zero", "depends upon d", "depends upon the permeability of the medium between the wires"], "B",
  """**Idea:** Each wire gives $\\mu I/(2\\pi\\cdot d/2)$ at the midpoint, circling its own wire.

**Steps:** Same current direction: at the midpoint the two fields point in **opposite** directions and cancel: **zero**.

**Trap:** For opposite currents they add.

**Also remember:** wires with currents in the same direction attract.""")

Q(F, "gate-2003-5", BS, [("GATE-2003", 5, 1)],
  "Two infinite strips of width $w$ m in the x direction are carrying forward and return currents of +I and −I in the z direction. The strips are separated by a distance of $x$ m. The inductance per unit length of the configuration is measured to be $L$ H/m. If the distance of separation between the strips is now reduced to $x/2$ m, the inductance per unit length of the configuration is",
  ["2L H/m", "L/4 H/m", "L/2 H/m", "4L H/m"], "C",
  """**Idea:** Parallel-strip (plate) line: $L = \\mu\\,\\dfrac{\\text{separation}}{\\text{width}}$ per metre.

**Steps:** Halving the separation halves the flux area: **$L/2$**.

**Trap:** Capacitance goes the other way ($C \\propto w/x$ doubles).

**Also remember:** $L\\cdot C = \\mu\\varepsilon$ for any lossless line.""")

Q(F, "gate-2004-3", BS, [("GATE-2004", 3, 1)],
  "The inductance of a long solenoid of length 1000 mm wound uniformly with 3000 turns on a cylindrical paper tube of 60 mm diameter is",
  ["3.2 µH", "3.2 mH", "32.0 mH", "3.2 H"], "C",
  """**Idea:** $L = \\dfrac{\\mu_0N^2A}{l}$.

**Steps:** $A = \\pi(0.03)^2 = 2.83\\times10^{-3}$ m². $L = \\dfrac{4\\pi\\times10^{-7}\\times9\\times10^6\\times2.83\\times10^{-3}}{1} = 0.032$ H $=$ **32 mH**.

**Trap:** Using the diameter instead of the radius in the area.

**Also remember:** paper tube: $\\mu_r = 1$.""",
  nature="NUMERICAL", diff=2)

Q(F, "gate-2000-1-1", LF, [("GATE-2000", "1.1", 1)],
  "An electron with velocity $\\vec u$ is placed in an electric field $\\vec E$ and magnetic field $\\vec B$. The force experienced by the electron is given by",
  ["$-e\\vec E$", "$-e\\,\\vec u\\times\\vec B$", "$-e(\\vec u\\times\\vec E + \\vec B)$", "$-e(\\vec E + \\vec u\\times\\vec B)$"], "D",
  """**Idea:** Lorentz force $\\vec F = q(\\vec E + \\vec u\\times\\vec B)$ with $q = -e$.

**Steps:** **$-e(\\vec E + \\vec u\\times\\vec B)$**.

**Trap:** Options A and B are only the electric or only the magnetic part.

**Also remember:** a charge at rest feels no magnetic force.""")
