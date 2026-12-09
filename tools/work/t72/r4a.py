import sys; sys.path.insert(0, "/home/claude/work/t72")
from lib import Q, write

# ---------------- Drives ----------------
STAB = r"""**Idea:** An operating point (where motor torque $T_M$ = load torque $T_L$) is stable if, when the speed rises a little, the load torque becomes larger than the motor torque (the drive slows back), and when the speed falls a little, the motor torque becomes larger (it speeds back up). In symbols: $\dfrac{dT_L}{d\omega} > \dfrac{dT_M}{d\omega}$ at the point."""

Q("power-electronics/07-drives", 4, "gate-2007-19", "pe7-dynamics", [("GATE-2007", 19, 1)],
r"""
The electromagnetic torque $T_e$ of a drive, and its connected load torque $T_L$ are as shown below. Out of the operating
points A, B, C and D, the stable ones are

![Four torque-speed sketches](fig:q-gate2007-19)

(In words, torque on the vertical axis and speed on the horizontal axis:
A: $T_e$ falls with speed, $T_L$ rises with speed.
B: both rise; at B the $T_e$ curve is steeper than the $T_L$ curve.
C: both rise; at C the $T_L$ line is steeper than the $T_e$ curve, which is bending over.
D: both fall; at D the $T_e$ curve falls more steeply than the $T_L$ line.)
""",
["A, C, D", "B, C", "A, D", "B, C, D"], "A", STAB + r"""

**Steps:**
1. A: $T_L$ rises, $T_e$ falls → $dT_L/d\omega > dT_e/d\omega$ → **stable**.
2. B: $T_e$ rises faster than $T_L$ → a small speed rise gives extra accelerating torque → unstable.
3. C: $T_L$ rises faster than $T_e$ → **stable**.
4. D: $T_e$ falls faster than $T_L$ → $dT_L/d\omega > dT_e/d\omega$ (a less negative number is larger) → **stable**.
5. Stable: A, C, D → option **A**.

**Trap:** Thinking "both curves rising" or "both falling" is always unstable: only the **difference of slopes** at the crossing matters.

**Also remember:** an induction motor runs stably only on the part of its curve between maximum torque and synchronous speed, where its torque falls as speed rises.
""", diff=2)

Q("power-electronics/07-drives", 4, "gate-2009-15", "pe7-dynamics", [("GATE-2009", 15, 1)],
r"""
A 3-phase squirrel cage induction motor supplied from a balanced 3-phase source drives a mechanical load. The torque-speed
characteristics of the motor (solid curve) and of the load (dotted curve) are shown. Of the two equilibrium points A and
B, which of the following options correctly describes the stability of A and B?

![Motor (solid) and load (dotted) curves](fig:q-gate2009-15)

(In words: the solid motor curve rises from standstill to its peak and falls to zero at $N/N_{sync} = 1$. The dotted load
curve crosses it at A, on the rising part of the motor curve, going upwards more steeply; it peaks above the motor curve
and comes down steeply to cross the motor curve again at B, on the falling part, reaching zero before synchronous speed.)
""",
["A is stable, B is unstable", "A is unstable, B is stable", "Both are stable", "Both are unstable"], "A", STAB + r"""

**Steps:**
1. Point A: just below A the dotted load curve is under the motor curve (motor wins → speeds up to A); just above A the load is above the motor (slows back to A). **Stable.**
2. Point B: just below B the load is above the motor (the drive slows down, away from B); just above B the load drops below the motor (it speeds up, away from B). **Unstable.**
3. Option **A**.

**Trap:** Using the usual rule "the rising part of an induction motor curve is unstable". That rule assumes a load that does not change much with speed; here the load torque rises even faster than the motor torque at A.

**Also remember:** always compare slopes of **both** curves at the crossing.
""", diff=2)

Q("power-electronics/07-drives", 4, "gate-2014-s3-25", "pe7-dynamics", [("GATE-2014", "S3-Q25", 1)],
r"""
The torque-speed characteristics of motor ($T_M$) and load ($T_L$) for two cases are shown in the figures (a) and (b).
The load torque is equal to motor torque at points P, Q, R and S.

![Cases (a) and (b)](fig:q-gate2014-s3-25)

(In words, speed on the vertical axis and torque on the horizontal axis.
(a) $T_L$ is constant (a vertical line). $T_M$ is an induction-motor curve: zero torque at the top (synchronous speed),
torque rising as speed falls to a maximum, then falling. P is the crossing on the upper part (near synchronous speed), Q the
crossing on the lower part.
(b) $T_M$ is a straight line through the origin. $T_L$ is a curve that crosses it at R (lower speed) and S (higher speed);
between R and S the $T_L$ curve lies at smaller torque than the $T_M$ line, and outside R and S it lies at larger torque.)

The stable operating points are
""",
["P and R", "P and S", "Q and R", "Q and S"], "B", STAB + r"""

**Steps:**
1. P: a speed rise moves towards synchronous speed, where $T_M$ falls below the constant $T_L$ → it slows back. **Stable.**
2. Q: a speed rise moves towards the peak, where $T_M$ grows above $T_L$ → it speeds up further. Unstable.
3. R: just below R, $T_L > T_M$ → slows further; just above R, $T_M > T_L$ → speeds away. Unstable.
4. S: just below S, $T_M > T_L$ → speeds up to S; just above S, $T_L > T_M$ → slows back to S. **Stable.**
5. Option **B**: P and S.

**Trap:** Here the axes are swapped (speed vertical). Read "a little faster" as "a little higher on the graph" and compare torques horizontally.

**Also remember:** P is on the normal running part of the induction motor curve (low slip); Q is on the starting part.
""", diff=2, status="UNVERIFIED")

Q("power-electronics/07-drives", 4, "gate-2025-26", "pe7-dynamics", [("GATE-2025", 26, 1)],
r"""
The operating region of the developed torque ($T_{em}$) and speed ($\omega$) of an induction motor drive is given by the
shaded region OQRE in the figure. The load torque ($T_L$) characteristic is also shown. The motor drive moves from the
initial operating point O to the final operating point S. Which one of the following trajectories will take the shortest
time?

![Operating region OQRE and load curve](fig:q-gate2025-26)

(In words: torque up, speed right. The allowed region is the rectangle O (origin), Q (maximum torque at zero speed),
R (maximum torque at the final speed), E (zero torque at the final speed). P is a lower torque level on the torque axis.
The load curve starts at F (a small torque at zero speed) and rises to S, which is at the final speed, just below R.)
""",
["O – Q – R – S", "O – P – S", "O – E – S", "O – F – S"], "A", r"""
**Idea:** Acceleration $= \dfrac{T_{em} - T_L}{J}$. To reach the final speed fastest, keep the motor torque as high as the drive allows all the way.

**Steps:**
1. O – Q: raise the torque at once to the maximum $Q$ (allowed at zero speed).
2. Q – R: accelerate at maximum torque until the final speed; this gives the largest $T_{em} - T_L$ at every speed.
3. R – S: at the final speed, drop the torque to the load value S.
4. Any other path (P, or along the load curve F – S) uses less torque somewhere → less acceleration → more time. Option **A**.

**Trap:** O – F – S follows the load curve: $T_{em} = T_L$ means **zero** acceleration, so the drive would never get there.

**Also remember:** the area between the motor and load curves is the "accelerating torque"; time $t = J\int \dfrac{d\omega}{T_{em} - T_L}$.
""", diff=2)

# ---------------- Machines ----------------
Q("electrical-machines/05-energy-conversion-windings", 4, "gate-2008-11", "em5-windings", [("GATE-2008", 11, 1)],
r"""
Distributed winding and short chording employed in AC machines will result in
""",
["increase in emf and reduction in harmonics", "reduction in emf and increase in harmonics",
 "increase in both emf and harmonics", "reduction in both emf and harmonics"], "D", r"""
**Idea:** Distribution factor $k_d$ and pitch factor $k_p$ are both **less than 1** for the fundamental, and **much smaller** for the harmonics.

**Steps:**
1. Emf $E = 4.44 f \phi N k_d k_p$: with $k_d, k_p < 1$ the emf falls a little.
2. For the $n$-th harmonic, $k_{pn} = \cos(n\alpha/2)$ and $k_{dn}$ are much smaller, so the harmonics fall a lot.
3. Both reduce: option **D**.

**Trap:** Thinking a "better" winding gives more emf. It gives a better **waveform**, at the cost of a slightly lower emf.

**Also remember:** a coil short-pitched by $1/5$ of a pole pitch ($\alpha = 36°$) removes the 5th harmonic; $k_p = \cos(\alpha/2)$.
""", diff=1)

Q("electrical-machines/05-energy-conversion-windings", 4, "gate-2023-22", "em5-windings", [("GATE-2023", 22, 1)],
r"""
The four stator conductors (A, A′, B and B′) of a rotating machine are carrying DC currents of the same value, the
directions of which are shown in the figure (i). The rotor coils a-a′ and b-b′ are formed by connecting the back ends of
conductors ‘a’ and ‘a′’ and ‘b’ and ‘b′’, respectively, as shown in figure (ii). The e.m.f. induced in coil a-a′ and coil
b-b′ are denoted by $E_{a\text{-}a'}$ and $E_{b\text{-}b'}$, respectively. If the rotor is rotated at uniform angular speed
$\omega$ rad/s in the clockwise direction then which of the following correctly describes the $E_{a\text{-}a'}$ and
$E_{b\text{-}b'}$?

![Stator conductors and rotor coils](fig:q-gate2023-22)

(In words: stator conductor A at the top and B at the bottom both carry current **into** the page; A′ on the right and B′
on the left both carry current **out of** the page. Rotor coil a-a′ has its sides at the top and bottom (180° apart);
coil b-b′ has its sides at the right and left.)
""",
[r"$E_{a\text{-}a'}$ and $E_{b\text{-}b'}$ have finite magnitudes and are in the same phase",
 r"$E_{a\text{-}a'}$ and $E_{b\text{-}b'}$ have finite magnitudes with $E_{b\text{-}b'}$ leading $E_{a\text{-}a'}$",
 r"$E_{a\text{-}a'}$ and $E_{b\text{-}b'}$ have finite magnitudes with $E_{a\text{-}a'}$ leading $E_{b\text{-}b'}$",
 r"$E_{a\text{-}a'} = E_{b\text{-}b'} = 0$"], "D", r"""
**Idea:** Count the poles of the stator field. Currents go in-out-in-out around the circle (top in, right out, bottom in, left out): that is **four** current zones, so a **4-pole** field. One pole pitch is 90°.

**Steps:**
1. Rotor coil a-a′ spans 180° = **two** pole pitches.
2. Its two sides always sit under poles of the **same** polarity (for example both under N), so their emfs are equal and in the same direction along the conductors.
3. Joined at the back ends as a coil, the two emfs oppose round the loop and cancel: $E_{a\text{-}a'} = 0$.
4. The same holds for b-b′. Option **D**.

**Trap:** Seeing two "coils" of the stator (A-A′, B-B′) and assuming a 2-pole field; the current pattern decides the poles.

**Also remember:** a full-pitch coil spans one pole pitch ($180°$ electrical); a coil spanning $360°$ electrical links no net flux change and gets zero emf.
""", diff=3)

Q("electrical-machines/09-synchronous-machines-grid", 4, "gate-2011-6", "em9-v-curves", [("GATE-2011", 6, 1)],
r"""
A three-phase, salient pole synchronous motor is connected to an infinite bus. It is operated at no load at normal
excitation. The field excitation of the motor is first reduced to zero and then increased in the reverse direction
gradually. Then the armature current
""",
["increases continuously", "first increases and then decreases steeply", "first decreases and then increases steeply", "remains constant"],
"B", r"""
**Idea:** At normal excitation ($E \approx V$) and no load, the armature current is almost zero. A **salient-pole** motor keeps running even at zero field because of its reluctance torque, but with a strong reversed field it slips one pole.

**Steps:**
1. Field reduced: $E$ falls below $V$ → lagging (magnetising) current $\approx \dfrac{V - E}{X_d}$ → **increases**.
2. Field zero: $I \approx V/X_d$; the rotor stays locked by reluctance torque.
3. Field reversed and growing: $E$ now adds to $V$ → current keeps rising, until the reversed field is too strong for the reluctance torque to hold the rotor.
4. The rotor then **slips by one pole** (180° electrical). Now the reversed field current makes an emf in phase with $V$ again, so the current **falls steeply**.
5. Option **B**. (Our key; it is not official.)

**Trap:** A, "increases continuously", ignores the pole slip.

**Also remember:** a salient-pole motor at no load runs as a reluctance motor with zero field; a cylindrical-rotor motor cannot.
""", diff=3)

Q("electrical-machines/09-synchronous-machines-grid", 4, "gate-2026-22", "em9-v-curves", [("GATE-2026", 22, 1)],
r"""
A synchronous generator delivers $P = 50$ MW of power at unity power factor to an infinite bus (single-line diagram: the
generator feeds the infinite bus; $\bar{I}_s$ is the stator current phasor). If the field excitation is increased, which
one of the following options correctly describes its effect on the stator current, power factor, and load angle of the
machine?
""",
["Stator current increases, power factor becomes lagging, load angle remains the same",
 "Stator current decreases, power factor becomes leading, load angle remains the same",
 "Stator current increases, power factor becomes lagging, load angle decreases",
 "Stator current increases, power factor becomes leading, load angle increases"], "C", r"""
**Idea:** The turbine power is unchanged, so $P = \dfrac{EV}{X_s}\sin\delta$ stays 50 MW. Raising the field only adds reactive power.

**Steps:**
1. More field → larger $E$ → over-excited generator → it **supplies** reactive power → **lagging** power factor (generator convention).
2. Active current is the same, reactive current is added → stator current **increases** (it was at its minimum at upf).
3. $E\sin\delta$ = constant and $E$ rises → $\sin\delta$ falls → load angle **decreases**.
4. Option **C**.

**Trap:** Mixing up motor and generator: an over-excited **motor** draws leading current; an over-excited **generator** delivers lagging current.

**Also remember:** the V-curve: armature current is least at unity power factor; the V gets higher for higher load.
""", diff=2)

Q("electrical-machines/09-synchronous-machines-grid", 4, "gate-2025-28", "em9-power-angle", [("GATE-2025", 28, 1)],
r"""
Instrument(s) required to synchronize an alternator to the grid is/are (GATE asked this as multiple-select; here it is one
answer.)
""",
["Voltmeter and synchroscope", "Synchroscope only", "Wattmeter and synchroscope", "Synchroscope and stroboscope"], "A", r"""
**Idea:** Before closing the breaker, the alternator and the grid must match in voltage, frequency, phase sequence and phase angle.

**Steps:**
1. Equal voltage → read both with a **voltmeter**.
2. Equal frequency and zero phase difference → **synchroscope** (its pointer rotates slowly at slight frequency difference and is at "12 o'clock" when in phase). Dark/bright lamps can do the same job.
3. A wattmeter reads power after connection; a stroboscope measures speed. Neither is needed.
4. Option **A**.

**Trap:** Choosing "synchroscope only": it does not show whether the voltages are equal.

**Also remember:** close the breaker with the machine running slightly fast (pointer moving slowly in the "fast" direction), so it picks up a little load.
""", diff=1)

# ---------------- Power systems ----------------
Q("power-systems/12-stability", 4, "gate-2015-s2-26", "ps12-swing", [("GATE-2015", "S2-Q26", 1)],
r"""
The synchronous generator shown in the figure is supplying active power to an infinite bus via two short, lossless
transmission lines, and is initially in steady state. The mechanical power input to the generator and the voltage
magnitude E are constant. If one line is tripped at time $t_1$ by opening the circuit breakers at the two ends (although
there is no fault), then it is seen that the generator undergoes a stable transient. Which one of the following waveforms
of the rotor angle $\delta$ shows the transient correctly?

![The system and four rotor-angle waveforms](fig:q-gate2015-s2-26)
""",
[r"$\delta$ starts at a positive value, rises at $t_1$ and oscillates about a **higher** positive value",
 r"$\delta$ starts at a positive value, falls at $t_1$ and oscillates about a **lower** value near zero",
 r"$\delta$ starts at a negative value, falls at $t_1$ and oscillates about a more negative value",
 r"$\delta$ starts at a negative value, rises at $t_1$ and oscillates about a value near zero"], "A", r"""
**Idea:** $P = \dfrac{EV}{X}\sin\delta$. Tripping one of two parallel lines **raises** $X$, so the same power needs a **larger** $\delta$.

**Steps:**
1. The generator supplies power → $\delta > 0$ before $t_1$ (rules out C and D).
2. After the trip, $P_{max} = EV/X$ falls; the input power is the same → new steady angle is larger.
3. The rotor accelerates, overshoots and swings about the new, **higher** angle, the swings dying out (stable).
4. Option **A**.

**Trap:** B shows the angle falling: that would happen if a line were **added** (lower $X$).

**Also remember:** equal-area criterion: the rotor overshoots the new angle until the decelerating area equals the accelerating area.
""", diff=2, status="OFFICIAL_KEY")

Q("power-systems/07-power-flow-compensation", 4, "gate-2018-8", "ps7-power-flow", [("GATE-2018", 8, 1)],
r"""
In the figure, the voltages are $v_1(t) = 100\cos(\omega t)$, $v_2(t) = 100\cos(\omega t + \pi/18)$ and
$v_3(t) = 100\cos(\omega t + \pi/36)$. The circuit is in sinusoidal steady state, and $R \ll \omega L$. $P_1$, $P_2$ and
$P_3$ are the average power outputs. Which one of the following statements is true?

![Three sources joined by R-L links](fig:q-gate2018-08)

(In words: source $v_1$ is joined to source $v_2$ through a series $R$ and $L$, and $v_2$ is joined to $v_3$ through a
series $L$ and $R$; all three share the bottom wire. $P_1$, $P_2$, $P_3$ are the powers each source sends out.)
""",
[r"$P_1 = P_2 = P_3 = 0$", r"$P_1 < 0,\ P_2 > 0,\ P_3 > 0$", r"$P_1 < 0,\ P_2 > 0,\ P_3 < 0$", r"$P_1 > 0,\ P_2 < 0,\ P_3 > 0$"],
"C", r"""
**Idea:** Over a mainly inductive link, real power flows from the **leading** voltage to the **lagging** voltage: $P \approx \dfrac{V_aV_b}{X}\sin(\delta_a - \delta_b)$.

**Steps:**
1. Angles: $v_1$: $0°$; $v_2$: $\pi/18 = 10°$; $v_3$: $\pi/36 = 5°$. $v_2$ leads both others.
2. Link 1-2: power flows from 2 to 1 → $P_1 < 0$.
3. Link 2-3: power flows from 2 to 3 → $P_3 < 0$.
4. Source 2 sends power both ways (plus the small $I^2R$ loss) → $P_2 > 0$. Option **C**.

**Trap:** Thinking power flows from the larger voltage: all three magnitudes are equal (100 V); only the angles differ.

**Also remember:** real power follows the angle; reactive power follows the voltage magnitude (from higher $|V|$ to lower).
""", diff=2)

# ---------------- Circuits ----------------
Q("electric-circuits/11-three-phase", 4, "gate-2022-21", "ec11-unbalanced", [("GATE-2022", 21, 1)],
r"""
In the circuit shown below, a three-phase star-connected unbalanced load is connected to a balanced three-phase supply of
$100\sqrt3$ V with phase sequence ABC. The star connected load has $Z_A = 10\ \Omega$ and $Z_B = 20\angle 60°\ \Omega$. The
value of $Z_C$ in Ω, for which the voltage difference across the nodes $n$ and $n'$ is zero, is

![Star source and star load, no neutral wire](fig:q-gate2022-21)

(In words: a star-connected source with neutral $n$ feeds a star-connected load with neutral $n'$; the two neutrals are not
joined.)
""",
[r"$20\angle{-30°}$", r"$20\angle 30°$", r"$20\angle{-60°}$", r"$20\angle 60°$"], "C", r"""
**Idea:** With no neutral wire, $V_{n'n} = \dfrac{E_AY_A + E_BY_B + E_CY_C}{Y_A + Y_B + Y_C}$. It is zero when the top is zero.

**Steps:**
1. Take $E_A = E\angle 0°$, $E_B = E\angle{-120°}$, $E_C = E\angle 120°$.
2. $Y_A = 0.1\angle 0°$; $Y_B = 0.05\angle{-60°}$.
3. $E_BY_B$: angle $-120° - 60° = -180°$ → $0.05E\angle 180° = -0.05E$.
4. $E_AY_A + E_BY_B = 0.1E - 0.05E = 0.05E$.
5. Need $E_CY_C = -0.05E = 0.05E\angle 180°$ → $Y_C\angle 120° = 0.05\angle 180°$ → $Y_C = 0.05\angle 60°$.
6. $Z_C = \dfrac{1}{0.05\angle 60°} = 20\angle{-60°}$ Ω: option **C**.

**Trap:** Guessing $Z_C = Z_B$ (option D): equal $Z_B$, $Z_C$ with a different $Z_A$ always shifts the neutral.

**Also remember:** the neutral shift is zero for a balanced load, or for special unbalanced loads like this one where the three phasor currents still add to zero.
""", nature="NUMERICAL", diff=3)

Q("electric-circuits/11-three-phase", 4, "gate-2022-34", "ec11-balanced", [("GATE-2022", 34, 1)],
r"""
Two balanced three-phase loads, as shown in the figure, are connected to a $100\sqrt3$ V, three-phase, 50 Hz main supply.
Given $Z_1 = (18 + j24)\ \Omega$ and $Z_2 = (6 + j8)\ \Omega$. The ammeter reading, in amperes, is _______ (round off to
nearest integer)

![Delta load Z1 and star load Z2 on lines R, Y, B](fig:q-gate2022-34)

(In words: three $Z_1$ are connected in delta across the lines R, Y, B; three $Z_2$ are connected in star to the same
lines. The ammeter is in line R.)
""",
["10", "20", "30", "40"], "B", r"""
**Idea:** Turn the delta into an equivalent star ($Z_Y = Z_\Delta/3$), put the two stars in parallel per phase, and use the phase voltage.

**Steps:**
1. Delta to star: $\dfrac{18 + j24}{3} = 6 + j8$ Ω.
2. Two equal stars in parallel: $\dfrac{6 + j8}{2} = 3 + j4$ Ω, magnitude $\sqrt{9 + 16} = 5$ Ω.
3. Phase voltage: $\dfrac{100\sqrt3}{\sqrt3} = 100$ V.
4. Line current $= \dfrac{100}{5} = $ **20 A**.

**Trap:** Using the line voltage $100\sqrt3$ V with a star impedance (gives 34.6 A).

**Also remember:** $Z_Y = Z_\Delta / 3$ for a balanced load; all loads here have the same angle ($53.13°$, the 3-4-5 triangle), so magnitudes simply combine.
""", nature="NUMERICAL", diff=2, nat=(20, 20))

Q("electric-circuits/11-three-phase", 4, "gate-2012-11", "ec11-balanced", [("GATE-2012", 11, 1)],
r"""
A two-phase load draws the following phase currents: $i_1(t) = I_m\sin(\omega t - \phi_1)$,
$i_2(t) = I_m\cos(\omega t - \phi_2)$. These currents are balanced if $\phi_1$ is equal to
""",
[r"$-\phi_2$", r"$\phi_2$", r"$(\pi/2 - \phi_2)$", r"$(\pi/2 + \phi_2)$"], "B", r"""
**Idea:** A balanced **two-phase** system has two equal currents **90° apart**.

**Steps:**
1. Write both as sines: $i_2 = I_m\cos(\omega t - \phi_2) = I_m\sin(\omega t - \phi_2 + 90°)$.
2. Phase difference $i_2 - i_1$: $(-\phi_2 + 90°) - (-\phi_1) = 90° + \phi_1 - \phi_2$.
3. For exactly $90°$: $\phi_1 = \phi_2$. Option **B**.

**Trap:** Thinking "balanced" means 120° apart; that is for three-phase.

**Also remember:** $\cos\theta = \sin(\theta + 90°)$: a cosine leads the sine of the same angle by $90°$.
""", nature="NUMERICAL", diff=1)

# ---------------- Signals ----------------
Q("signals-systems/06-sampling-dtft", 4, "gate-2007-10", "sg6-sampling", [("GATE-2007", 10, 1)],
r"""
The frequency spectrum of a signal is shown in the figure. If this signal is ideally sampled at intervals of 1 ms, then
the frequency spectrum of the sampled signal will be

![Original spectrum and four options](fig:q-gate2007-10)

(In words: the original spectrum $|U(j\omega)|$ is a triangle centred at zero that reaches zero at 1 kHz.)
""",
["Separate triangles, repeated, touching each other at their base corners",
 "A flat (constant) line at all frequencies",
 "The same single triangle only",
 "Small triangles overlapping into a zigzag with a dip between every two peaks"], "B", r"""
**Idea:** Ideal sampling repeats the spectrum every $f_s = 1/T_s$. Here $f_s = 1/1\text{ ms} = 1$ kHz, but the triangle is 2 kHz wide (from −1 to +1 kHz). So the copies **overlap** (aliasing).

**Steps:**
1. Copies are centred at 0, ±1 kHz, ±2 kHz, ...; each spreads ±1 kHz.
2. At any frequency exactly two copies overlap: one on its falling side, the next on its rising side.
3. A falling straight edge plus a rising straight edge of the same slope add up to a **constant**.
4. The sum is flat at every frequency: option **B**.

**Trap:** A assumes no aliasing; that needs $f_s \ge 2 f_m = 2$ kHz.

**Also remember:** Nyquist rate $= 2f_{max}$; sampling slower causes aliasing, and the overlapped parts cannot be separated by any filter.
""", diff=2)

Q("signals-systems/07-z-transform", 4, "gate-2012-8", "sg7-roc", [("GATE-2012", 8, 1)],
r"""
If $x[n] = (1/3)^{|n|} - (1/2)^n u[n]$, then the region of convergence (ROC) of its Z-transform in the Z-plane will be
""",
[r"$\dfrac13 < |z| < 3$", r"$\dfrac13 < |z| < \dfrac12$", r"$\dfrac12 < |z| < 3$", r"$\dfrac13 < |z|$"], "C", r"""
**Idea:** The ROC of a sum is the **overlap** of the separate ROCs.

**Steps:**
1. $(1/3)^{|n|}$ = right-sided part $(1/3)^n u[n]$ (ROC $|z| > 1/3$) + left-sided part $3^{n}u[-n-1]$ (ROC $|z| < 3$) → $\dfrac13 < |z| < 3$.
2. $(1/2)^n u[n]$ → $|z| > \dfrac12$.
3. Overlap: $\dfrac12 < |z| < 3$: option **C**.

**Trap:** Option A forgets the second term; the larger right-sided pole (1/2) sets the inner edge.

**Also remember:** right-sided → outside the outermost pole; left-sided → inside the innermost pole; two-sided → a ring.
""", nature="NUMERICAL", diff=2)

Q("signals-systems/07-z-transform", 4, "gate-2020-4", "sg7-roc", [("GATE-2020", 4, 1)],
r"""
Consider a signal $x[n] = \left(\dfrac12\right)^n 1[n]$, where $1[n] = 0$ if $n < 0$, and $1[n] = 1$ if $n \ge 0$. The
z-transform of $x[n - k]$, $k > 0$ is $\dfrac{z^{-k}}{1 - \frac12 z^{-1}}$ with region of convergence being
""",
[r"$|z| < 2$", r"$|z| > 2$", r"$|z| < 1/2$", r"$|z| > 1/2$"], "D", r"""
**Idea:** A delay multiplies by $z^{-k}$. For $k > 0$ this adds a pole only at $z = 0$, which does not change an ROC of the form $|z| > a$.

**Steps:**
1. $x[n] = (1/2)^n u[n]$ → right-sided, pole at $z = 1/2$ → ROC $|z| > 1/2$.
2. $x[n-k]$ is still right-sided (it starts at $n = k > 0$), so the ROC stays $|z| > 1/2$: option **D**.

**Trap:** Option B uses $2 = 1/(1/2)$; the pole is at $z = 1/2$, not 2.

**Also remember:** a **left** shift ($k < 0$) can remove $z = \infty$ from the ROC, because $z^{|k|}$ blows up there.
""", diff=1)

Q("signals-systems/07-z-transform", 4, "gate-2017-2-4", "sg7-transform", [("GATE-2017_2", 4, 1)],
r"""
The pole-zero plots of three discrete-time systems P, Q and R on the z-plane are shown below.

![Pole-zero plots of P, Q, R](fig:q-gate2017-2-04)

(In words: P has two poles at $z = 0$ and a zero at $z = -1$. Q has poles at $z = \pm j0.5$ and zeros at $z = +1$ and
$z = -1$. R has poles at $z = \pm j$ on the unit circle and a zero at $z = +1$.)

Which one of the following is TRUE about the frequency selectivity of these systems?
""",
["All three are high-pass filters.", "All three are band-pass filters.", "All three are low-pass filters.",
 "P is a low-pass filter, Q is a band-pass filter and R is a high-pass filter."], "D", r"""
**Idea:** On the unit circle, $z = 1$ is $\omega = 0$ (DC), $z = -1$ is $\omega = \pi$ (highest frequency), $z = \pm j$ is $\omega = \pi/2$. A zero there kills that frequency; a pole near there boosts it.

**Steps:**
1. P: zero at $z = -1$ kills the highest frequency; poles at the centre do not favour any frequency → **low-pass**.
2. Q: zeros at $z = \pm1$ kill both DC and the highest frequency; poles near $\pm j$ boost the middle → **band-pass**.
3. R: zero at $z = 1$ kills DC → passes high frequencies → **high-pass** (as the answer choices intend).
4. Option **D**.

**Trap:** Reading a zero at $z = -1$ as "kills DC"; $z = -1$ is $\omega = \pi$.

**Also remember:** in the s-plane the frequency axis is the $j\omega$ axis; in the z-plane it is the unit circle.
""", diff=2)

# ---------------- Control ----------------
Q("control-systems/06-compensators-controllers", 4, "gate-2017-2-7", "ct6-lead-lag", [("GATE-2017_2", 7, 1)],
r"""
The transfer function $C(s)$ of a compensator is given below.

$$C(s) = \frac{\left(1 + \dfrac{s}{0.1}\right)\left(1 + \dfrac{s}{100}\right)}{(1 + s)\left(1 + \dfrac{s}{10}\right)}$$

The frequency range in which the phase (lead) introduced by the compensator reaches the maximum is
""",
[r"$0.1 < \omega < 1$", r"$1 < \omega < 10$", r"$10 < \omega < 100$", r"$\omega > 100$"], "A", r"""
**Idea:** Corner frequencies in order: zero 0.1, pole 1, pole 10, zero 100. A zero **before** a pole gives lead; a pole before a zero gives lag.

**Steps:**
1. 0.1 (zero) then 1 (pole): a **lead** section, maximum lead at $\sqrt{0.1 \times 1} \approx 0.32$ rad/s.
2. 10 (pole) then 100 (zero): a **lag** section, maximum lag near $\sqrt{1000} \approx 32$ rad/s.
3. So the phase lead peaks between 0.1 and 1: option **A**.

**Trap:** Looking only at the overall shape "lag-lead" and picking the high-frequency band.

**Also remember:** maximum phase of a lead network occurs at the geometric mean of its zero and pole: $\omega_m = \sqrt{\omega_z\omega_p}$.
""", nature="NUMERICAL", diff=2)

if __name__ == "__main__":
    print(write(dry="--dry" in sys.argv))
