from r2_lib import Q
TR = ("electric-circuits", "05-transients")
FS = ("signals-systems", "03-fourier-series")
LP = ("signals-systems", "05-laplace-transform")
RH = ("control-systems", "03-stability-routh")
RL = ("control-systems", "04-root-locus")
BR = ("measurements", "02-bridges-potentiometers")
CH = ("power-electronics", "04-dc-dc-converters")
IV = ("power-electronics", "05-inverters")
S = ("power-systems", "13-symmetrical-faults")
U = ("power-systems", "14-unsymmetrical-faults")

Q(TR, "gate-2010-5", "ec5-initial-final", [("GATE-2010", 5, 1)],
  "A 5 V source with a 1 Ω series resistor feeds, through a switch, a 1 µF capacitor that is in parallel with a 4 Ω resistor. The switch has been closed for a long time. It is opened at $t = 0$. At $t = 0^+$, the current through the 1 µF capacitor is",
  ["0 A", "1 A", "1.25 A", "5 A"], "B",
  """**Idea:** Before opening, the capacitor is open (DC steady state); its voltage cannot jump.

**Steps:** Before: divider $v_C = 5\\times\\dfrac{4}{1 + 4} = 4$ V. After opening, C discharges through the 4 Ω: $i = 4/4 = $ **1 A** (flowing out of the capacitor).

**Trap:** 0 A is the current **before** opening; 1.25 A ignores the 1 Ω.

**Also remember:** a capacitor's current can jump; its voltage cannot.""", nature="NUMERICAL")

Q(TR, "gate-2014-s2-7", "ec5-first-order", [("GATE-2014", "S2-Q7", 1)],
  "A capacitor C (voltage $v_C$) has a resistor R in series. A switch SW, kept at position '1' for a long time, connects this R–C branch to a source $V_{o1}$; at $t = 0^+$ it moves to position '2', which connects the branch to a source $V_{o2}$ through another resistor R. Assuming $|V_{o2}| > |V_{o1}|$, the voltage $v_C(t)$ across the capacitor is",
  ["$v_C(t) = -V_{o2}(1 - e^{-t/2RC}) - V_{o1}$", "$v_C(t) = V_{o2}(1 - e^{-t/2RC}) + V_{o1}$",
   "$v_C(t) = -(V_{o2} + V_{o1})(1 - e^{-t/2RC}) - V_{o1}$", "$v_C(t) = (V_{o2} - V_{o1})(1 - e^{-t/2RC}) + V_{o1}$"], "D",
  """**Idea:** First-order formula $v = v(\\infty) + [v(0^+) - v(\\infty)]e^{-t/\\tau}$.

**Steps:** $v_C(0^+) = V_{o1}$; $v_C(\\infty) = V_{o2}$; charging path has two R's: $\\tau = 2RC$. So $v_C = V_{o2} + (V_{o1} - V_{o2})e^{-t/2RC} = $ **$(V_{o2} - V_{o1})(1 - e^{-t/2RC}) + V_{o1}$**.

**Trap:** (B) starts at $V_{o1}$ but ends at $V_{o1} + V_{o2}$.

**Also remember:** check both ends: $t = 0$ gives $V_{o1}$, $t = \\infty$ gives $V_{o2}$.""", status="UNVERIFIED")

Q(TR, "gate-2015-s2-28", "ec5-first-order", [("GATE-2015", "S2-Q28", 1)],
  "A series RL circuit is excited at $t = 0$ by closing a switch onto a DC voltage $V$. Assuming zero initial conditions, the value of $\\dfrac{d^2i}{dt^2}$ at $t = 0^+$ is",
  ["$\\dfrac VL$", "$\\dfrac{-V}{R}$", "0", "$\\dfrac{-RV}{L^2}$"], "D",
  """**Idea:** $i = \\dfrac VR(1 - e^{-Rt/L})$; differentiate twice.

**Steps:** $\\dfrac{di}{dt} = \\dfrac VLe^{-Rt/L}$; $\\dfrac{d^2i}{dt^2} = -\\dfrac{RV}{L^2}e^{-Rt/L}$; at $0^+$: **$-RV/L^2$**.

**Trap:** $V/L$ is the **first** derivative.

**Also remember:** without solving: $L\\,di/dt + Ri = V$ → differentiate: $L\\,i'' = -R\\,i'$.""", nature="NUMERICAL")

Q(TR, "gate-2022-31", "ec5-initial-final", [("GATE-2022", 31, 1)],
  "Four branches are connected in parallel between two nodes: (1) a 6 Ω resistor, (2) a 3 Ω resistor, (3) a 1 µF capacitor in series with a 10 Ω resistor, (4) a 10 V source in series with a switch S and a 2 Ω resistor. The switch S is closed at $t = 0$. The magnitude of the steady state voltage, in volts, across the 6 Ω resistor is",
  ["3.33", "5.00", "6.67", "10.00"], "B",
  """**Idea:** DC steady state: capacitor = open circuit.

**Steps:** $6 \\parallel 3 = 2\\ \\Omega$. Source branch: $10$ V through 2 Ω into 2 Ω → $I = 10/4 = 2.5$ A, voltage $= 2.5\\times2 = $ **5.00 V**.

**Trap:** Including the 10 Ω capacitor branch (it carries no DC current).

**Also remember:** in DC steady state, a resistor in series with a capacitor carries no current.""", nature="NUMERICAL", typ="NAT", nat=(5, 5))

Q(TR, "gate-2024-14", "ec5-first-order", [("GATE-2024", 14, 1)],
  "A 1 A current source is connected across a branch of 1 Ω in series with 1 H. Through a switch S (open, circuit in steady state) the same nodes connect to a path made of 1 Ω and 1 H in series, followed by two 1 H inductors in parallel, back to the source. After the switch S is closed, the time constant of the circuit in seconds is",
  ["1.25", "0", "1", "1.5"], "A",
  """**Idea:** Switch off the current source (open) and find $L_{eq}/R_{eq}$ of the single loop.

**Steps:** All elements form one series loop: $R = 1 + 1 = 2\\ \\Omega$; $L = 1 + 1 + (1\\parallel1) = 2.5$ H. $\\tau = 2.5/2 = $ **1.25 s**.

**Trap:** Adding the two parallel inductors as 2 H gives 2 s.

**Also remember:** inductors combine like resistors.""", nature="NUMERICAL", status="UNVERIFIED")

Q(FS, "gate-2010-6", "sg3-symmetry", [("GATE-2010", 6, 1)],
  "A periodic waveform is $+1$ for $0 < t < T/2$ and $-1$ for $T/2 < t < T$ (repeating). The second harmonic component of this waveform has an amplitude of",
  ["0", "1", "$2/\\pi$", "$\\sqrt5$"], "A",
  """**Idea:** The wave has half-wave symmetry: $x(t + T/2) = -x(t)$.

**Steps:** Half-wave symmetry → only odd harmonics → 2nd harmonic **0**.

**Trap:** $2/\\pi$ is not any harmonic of this wave; the fundamental is $4/\\pi$.

**Also remember:** the square wave's harmonics are $4/(n\\pi)$ for odd $n$.""")

Q(FS, "gate-2011-4", "sg3-symmetry", [("GATE-2011", 4, 1)],
  "A periodic pulse train $f(t)$ has height 1 and 50 % duty cycle (pulses of width $T/2$, zero in between), with one pulse centred at $t = 0$. Its Fourier series $f(t) = a_0 + \\sum(a_n\\cos n\\omega t + b_n\\sin n\\omega t)$ will contain the following nonzero terms:",
  ["$a_0$ and $b_n$, $n = 1, 3, 5, \\dots$", "$a_0$ and $a_n$, $n = 1, 2, 3, \\dots$", "$a_0$, $a_n$ and $b_n$, $n = 1, 2, 3, \\dots$", "$a_0$ and $a_n$, $n = 1, 3, 5, \\dots$"], "D",
  """**Idea:** Use symmetry.

**Steps:** Average 0.5 → $a_0 \\ne 0$. Pulse centred at $t = 0$ → **even** → only cosines. Removing the DC leaves a ±0.5 square wave with half-wave symmetry → **odd** $n$ only. **$a_0$ and $a_n$, $n$ odd.**

**Trap:** Forgetting that 50 % duty kills the even harmonics.

**Also remember:** a different duty cycle would bring back even harmonics.""", status="UNVERIFIED")

Q(LP, "gate-2015-s1-20", "sg5-lti-response", [("GATE-2015", "S1-Q20", 1)],
  "The impulse response $g(t)$ of a system G is a rectangular pulse of height 1 from $t = 0$ to $t = 1$. What is the maximum value attained by the impulse response of two cascaded blocks of G?",
  ["$\\dfrac23$", "$\\dfrac34$", "$\\dfrac45$", "1"], "D",
  """**Idea:** Cascade → impulse responses convolve: $h = g * g$.

**Steps:** Two unit rectangles of width 1 convolve to a **triangle** from 0 to 2, peak at $t = 1$ equal to the overlap area $1\\times1 = $ **1**.

**Trap:** Multiplying instead of convolving.

**Also remember:** in $s$: $H = G^2$.""")

Q(RH, "gate-2022-19", "ct3-routh", [("GATE-2022", 19, 1)],
  "The open loop transfer function of a unity gain negative feedback system is given by $G(s) = \\dfrac{k}{s^2 + 4s - 5}$. The range of $k$ for which the system is stable, is",
  ["$k > 3$", "$k < 3$", "$k > 5$", "$k < 5$"], "C",
  """**Idea:** Closed loop: $s^2 + 4s + (k - 5) = 0$; second order is stable if all coefficients are positive.

**Steps:** $k - 5 > 0$ → **$k > 5$**.

**Trap:** The open-loop system is unstable (pole at +1), but feedback can stabilise it.

**Also remember:** at $k = 5$ a closed-loop pole sits at the origin.""", nature="NUMERICAL")

Q(RL, "gate-2014-s1-18", "ct4-concept", [("GATE-2014", "S1-Q18", 1)],
  "The root locus of a unity feedback system lies entirely on the real axis: it starts ($K = 0$) at $s = -1$ and $s = -2$; the branch from $-1$ moves to the right towards $+\\infty$ and the branch from $-2$ moves to the left towards $-\\infty$. The closed loop transfer function of the system is",
  ["$\\dfrac{K}{(s + 1)(s + 2)}$", "$\\dfrac{-K}{(s + 1)(s + 2) + K}$", "$\\dfrac{K}{(s + 1)(s + 2) - K}$", "$\\dfrac{K}{(s + 1)(s + 2) + K}$"], "C",
  """**Idea:** For normal negative feedback the segment **between** −1 and −2 would be on the locus and the branches would break away. Here the segments **outside** them are on the locus: that is the complementary (positive-feedback, $K < 0$) locus.

**Steps:** Characteristic equation $(s + 1)(s + 2) - K = 0$ → $T = $ **$\\dfrac{K}{(s+1)(s+2) - K}$**.

**Trap:** Option D is the ordinary negative-feedback system.

**Also remember:** with positive feedback the angle condition becomes $0^\\circ$ (even multiples of 180°).""", status="UNVERIFIED")

Q(BR, "gate-2011-22", "me2-ac-bridges", [("GATE-2011", 22, 1)],
  "An AC bridge has, in one arm, a variable capacitor $C_1$ in parallel with a resistor $R_1$; the arms next to it are resistors $R_2$ and $R_4$; the unknown $Z_x$ is in the arm opposite $C_1 \\parallel R_1$. The bridge is best suited when $Z_x$ is a",
  ["low resistance", "high resistance", "low Q inductor", "lossy capacitor"], "C",
  """**Idea:** At balance $Z_x = \\dfrac{R_2R_4}{Z_1}$ with $Z_1 = R_1 \\parallel C_1$: $Z_x = R_2R_4\\left(\\dfrac{1}{R_1} + j\\omega C_1\\right)$.

**Steps:** $Z_x$ comes out as a resistance in series with $j\\omega(R_2R_4C_1)$: an **inductor** with resistance. This is Maxwell's inductance–capacitance bridge, best for **low-Q** (1–10) coils.

**Trap:** For high-Q coils Hay's bridge (series RC) is used.

**Also remember:** $L_x = R_2R_4C_1$, $R_x = R_2R_4/R_1$.""", status="UNVERIFIED")

Q(CH, "gate-2015-s1-18", "pe4-commutation", [("GATE-2015", "S1-Q18", 1)],
  "In a step-down chopper fed from 20 V, the duty ratio of switch S is 0.4. The output (after a freewheeling diode, a series inductor L and a capacitor C) charges a 5 V battery through a 3 Ω resistor. If the inductor and capacitor are sufficiently large to ensure continuous inductor current and ripple free capacitor voltage, the charging current (in ampere) of the 5 V battery, under steady state, is",
  ["0.5", "1", "1.67", "2.67"], "B",
  """**Idea:** Buck output $= DV_s$ on average; the inductor has no average voltage.

**Steps:** $V_o = 0.4\\times20 = 8$ V. $I = \\dfrac{8 - 5}{3} = $ **1 A**.

**Trap:** $8/3 = 2.67$ ignores the battery emf.

**Also remember:** battery charging current $= (DV_s - E)/R$.""", nature="NUMERICAL", typ="NAT", nat=(1, 1))

Q(CH, "gate-2025-34", "pe4-commutation", [("GATE-2025", 34, 1)],
  "A DC current source $I$ is connected across a power MOSFET (with its body diode). When the MOSFET is off, the current flows through a diode into a battery of voltage $V$. The MOSFET is operated with a duty cycle of 0.4 with $I = 10$ A and $V = 15$ V. The power delivered by the current source, in W, is",
  ["60", "90", "150", "240"], "B",
  """**Idea:** The source current is constant; the voltage across it is 0 when the MOSFET is on and $V$ when it is off.

**Steps:** Average voltage $= (1 - 0.4)\\times15 = 9$ V. Power $= 9\\times10 = $ **90 W** (all of it goes into the battery).

**Trap:** Using $D$ instead of $1 - D$ gives 60 W.

**Also remember:** this is a boost-type cell: the switch shorts the source during $DT$.""", nature="NUMERICAL", typ="NAT", nat=(90, 90))

Q(IV, "gate-2017-1-24", "pe5-single-phase", [("GATE-2017_1", 24, 1)],
  "In a single-phase full-bridge converter (switches S1–S4) fed from 220 V DC, the switches are controlled such that the load voltage $v_o(t)$ is a 400 Hz square wave. The RMS value of the fundamental component of $v_o(t)$ in volts is",
  ["99", "155.6", "198", "220"], "C",
  """**Idea:** Full-bridge square wave $\\pm V_{dc}$: fundamental rms $= 0.9V_{dc}$.

**Steps:** $0.9\\times220 = $ **198 V**. (Frequency does not matter.)

**Trap:** 220 V is the rms of the whole square wave.

**Also remember:** $0.9 = \\dfrac{2\\sqrt2}{\\pi}$.""", nature="NUMERICAL", typ="NAT", nat=(197, 199))

Q(IV, "gate-2020-22", "pe5-single-phase", [("GATE-2020", 22, 1)],
  "A single-phase inverter is fed from a 100 V dc source and is controlled using a quasi-square wave scheme: the output is zero for an angle σ on each side of every zero crossing, and ±100 V in between. The angle σ is adjusted to entirely eliminate the 3rd harmonic component from the output voltage. Under this condition, the magnitude of the 5th harmonic component as a percentage of the magnitude of the fundamental component is",
  ["0", "11.55", "20.00", "33.33"], "C",
  """**Idea:** For this wave, harmonic $n$ is proportional to $\\dfrac{\\cos n\\sigma}{n}$.

**Steps:** No 3rd: $\\cos3\\sigma = 0$ → $\\sigma = 30^\\circ$. Ratio $= \\dfrac{|\\cos150^\\circ|/5}{\\cos30^\\circ} = \\dfrac{0.866/5}{0.866} = $ **20 %**.

**Trap:** Forgetting the $1/n$.

**Also remember:** same as a pulse of width 120° per half cycle.""", nature="NUMERICAL", typ="NAT", nat=(19.9, 20.1))

Q(U, "gate-2014-s1-15", "ps14-faults", [("GATE-2014", "S1-Q15", 1)],
  "A line joins bus A (fed by source $E_A\\angle\\delta$ on its left) to bus B (fed by source $E_B\\angle0$ on its right). Point F1 is on the source-A side of bus A, and point F2 is on the line between bus A and bus B. The current at bus A is measured flowing from A towards B. A three-phase-to-ground fault at F1 gives voltage $V_{F1}$ and current $I_{F1}$ at bus A; a fault at F2 gives $V_{F2}$ and $I_{F2}$. The correct statement is",
  ["$V_{F1}$ leads $I_{F1}$ and $V_{F2}$ leads $I_{F2}$", "$V_{F1}$ leads $I_{F1}$ and $V_{F2}$ lags $I_{F2}$",
   "$V_{F1}$ lags $I_{F1}$ and $V_{F2}$ leads $I_{F2}$", "$V_{F1}$ lags $I_{F1}$ and $V_{F2}$ lags $I_{F2}$"], "C",
  """**Idea:** Fault current is inductive (lags the voltage) in the direction from the bus **into** the fault.

**Steps:** Fault at F2 (ahead, in the measured direction): current flows A → F2, lagging $V$: **$V_{F2}$ leads $I_{F2}$**. Fault at F1 (behind bus A): fault current at A comes from B, i.e. **opposite** to the measured direction, so the measured current is reversed (180°): **$V_{F1}$ lags $I_{F1}$**. **(C)**.

**Trap:** Forgetting the reference direction of the measured current.

**Also remember:** this is the basis of **directional relays**.""", status="UNVERIFIED", diff=2)

Q(U, "gate-2026-19", "ps14-components", [("GATE-2026", 19, 1)],
  "The initial three-phase voltage phasors $V_A\\angle\\theta_A$, $V_B\\angle\\theta_B$, $V_C\\angle\\theta_C$ at a bus are not necessarily balanced (Case 1). Due to a disturbance, all three phasors change in phase by the same small angle $\\Delta\\theta$, with magnitudes unchanged (Case 2). Which one of the following statements is correct about the zero sequence components?",
  ["The zero sequence components in Case-1 and Case-2 have the same phase angle and magnitude",
   "The magnitude of the zero sequence component in Case-1 is greater than that in Case-2",
   "The magnitude of the zero sequence component in Case-2 is greater than that in Case-1",
   "The zero sequence components in Case-1 and Case-2 have the same magnitude but different phase angles"], "D",
  """**Idea:** $V_0 = \\frac13(V_A + V_B + V_C)$.

**Steps:** Rotating every phasor by $\\Delta\\theta$ rotates their sum by $\\Delta\\theta$: $V_{0,2} = V_{0,1}\\angle\\Delta\\theta$. **Same magnitude, different angle.**

**Trap:** (A) would need no rotation.

**Also remember:** a common rotation changes no sequence magnitude at all.""")
