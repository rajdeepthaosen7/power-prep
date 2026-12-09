import sys; sys.path.insert(0, "/home/claude/work/t72")
from lib import Q, write

# ---------------- Machines ----------------
Q("electrical-machines/06-induction-motor", 3, "gate-2010-15", "em6-equivalent-torque", [("GATE-2010", 15, 1)],
r"""
A balanced three-phase voltage is applied to a star-connected induction motor, the phase to neutral voltage being $V$.
The stator resistance, rotor resistance referred to the stator, stator leakage reactance, rotor leakage reactance referred
to the stator, and the magnetizing reactance are denoted by $r_s$, $r_r'$, $x_s$, $x_r'$ and $X_m$, respectively. The
magnitude of the starting current of the motor is given by
""",
[r"$\dfrac{V}{\sqrt{(r_s + r_r')^2 + (x_s + x_r')^2}}$", r"$\dfrac{V}{\sqrt{r_s^2 + (x_s + X_m)^2}}$",
 r"$\dfrac{V}{\sqrt{(r_s + r_r')^2 + (X_m + x_r')^2}}$", r"$\dfrac{V}{\sqrt{r_s^2 + (X_m + x_r')^2}}$"],
"A", r"""
**Idea:** At start the rotor is still, so slip $s = 1$ and the rotor branch is just $r_r' + jx_r'$ (the load resistance $r_r'(1-s)/s$ is zero). This small rotor branch is in parallel with the large $X_m$, so $X_m$ carries very little current and can be left out.

**Steps:**
1. $s = 1$ → rotor branch $= r_r'/1 + jx_r' = r_r' + jx_r'$.
2. Neglect $X_m$ (it is much larger than the rotor branch).
3. Series path: $(r_s + r_r') + j(x_s + x_r')$.
4. $I_{st} = \dfrac{V}{\sqrt{(r_s + r_r')^2 + (x_s + x_r')^2}}$: option **A**.

**Trap:** Options B and D are the no-load current (rotor branch open, current through $X_m$); C mixes $X_m$ into the series path.

**Also remember:** starting current is 5 to 7 times full-load current, which is why star-delta (1/3) or auto-transformer starters are used.
""", nature="THEORY", diff=1)

Q("electrical-machines/06-induction-motor", 3, "gate-2014-s3-12", "em6-single-phase", [("GATE-2014", "S3-Q12", 1)],
r"""
A single phase induction motor is provided with capacitor and centrifugal switch in series with auxiliary winding. The
switch is expected to operate at a speed of $0.7N_s$, but due to malfunctioning the switch fails to operate. The
torque-speed characteristic of the motor is represented by

![Four torque-speed curves](fig:q-gate2014-s3-12)
""",
[r"Torque rises from a good starting value, drops suddenly at $0.7N_s$ to a lower curve, then rises to a peak and falls to zero near $N_s$",
 r"Torque starts from zero, rises, jumps up suddenly at $0.7N_s$ to a higher curve, then falls to zero near $N_s$",
 r"One smooth curve: good starting torque that rises steadily to a peak near $N_s$ and then falls; no jump at $0.7N_s$",
 r"One smooth curve starting from zero torque at standstill, rising to a peak and falling near $N_s$"],
"C", r"""
**Idea:** If the centrifugal switch never opens, the capacitor and auxiliary winding stay in circuit at all speeds. The motor simply works as a capacitor (two-winding) motor on **one** smooth characteristic.

**Steps:**
1. Standstill: both windings carry currents displaced in time → a rotating field → **non-zero starting torque** (rules out D).
2. At $0.7N_s$ nothing is switched → **no jump** in the curve (rules out A and B).
3. The torque keeps the single smooth shape up to near $N_s$: option **C**.

**Trap:** Option A is the **healthy** motor (the switch opens at $0.7N_s$ and the torque drops to the main-winding-only curve). D is a motor with only the main winding: zero starting torque.

**Also remember:** a single-phase motor with only one winding has zero starting torque (two equal and opposite rotating fields, double-revolving field theory).
""", diff=2)

Q("electrical-machines/04-three-phase-transformers", 3, "gate-2007-3", "em4-connections", [("GATE-2007", 3, 1)],
r"""
Consider the transformer connections in a part of a power system shown in the figure. The nature of transformer
connections and phase shifts are indicated for all but one transformer.

![Transformers in a loop](fig:q-gate2007-03)

(In words: a 15 kV generator bus is tied to the 400 kV bus by a delta-star transformer marked $+30°$. The 15 kV bus also
feeds bus A through a star-delta transformer marked $-30°$. Bus A goes to bus B (on the 220 kV side) through the unknown
transformer with phase shift $\theta$. The 400 kV bus is tied to the 220 kV bus through an autotransformer, $0°$. So the
four transformers form one closed loop.)

Which of the following connections, and the corresponding phase shift $\theta$, should be used for the transformer
between A and B?
""",
[r"Star - Star ($\theta = 0°$)", r"Star - Delta ($\theta = -30°$)", r"Delta - Star ($\theta = 30°$)", r"Star - Zigzag ($\theta = 30°$)"],
"A", r"""
**Idea:** Around a closed loop of transformers the phase shifts must add up to zero; otherwise a large circulating current flows.

**Steps:**
1. Path one way from 400 kV to 220 kV: through the autotransformer, $0°$.
2. Path the other way: 400 kV → 15 kV ($30°$) → bus A ($-30°$) → bus B ($\theta$).
3. Both paths must give the same shift: $30° - 30° + \theta = 0°$.
4. $\theta = 0°$ → a **star-star** transformer: option **A**.

**Trap:** Choosing a $\pm30°$ transformer because the other two transformers have $30°$; their shifts already cancel each other.

**Also remember:** an autotransformer (star-star) gives no phase shift; star-delta and delta-star give $\pm 30°$. Transformers in parallel must have the same phase shift.
""", nature="NUMERICAL", diff=2)

Q("electrical-machines/04-three-phase-transformers", 3, "gate-2008-12", "em4-connections", [("GATE-2008", 12, 1)],
r"""
Three single-phase transformers are connected to form a 3-phase transformer bank. The transformers are connected in the
following manner:

![Primary and secondary connections](fig:q-gate2008-12)

(In words: primary windings $A_1A_2$, $B_1B_2$, $C_1C_2$ with $A_1$, $B_1$, $C_1$ joined together (star); line terminals
$A_2$, $B_2$, $C_2$. Secondary windings $a_2a_1$, $b_2b_1$, $c_2c_1$ joined in delta: $a_1$ to $b_2$, $b_1$ to $c_2$, and
$c_1$ to $a_2$; line terminals $a_2$, $b_2$, $c_2$. Ends with the same number have the same polarity.)

The transformer connection will be represented by
""",
["Yd0", "Yd1", "Yd6", "Yd11"], "B", r"""
**Idea:** Write each secondary line voltage as one winding voltage, then compare it with the primary **line** voltage. The clock number = lag of the LV line voltage behind the HV line voltage, in steps of $30°$.

**Steps:**
1. Winding $a$ carries $V_{a_2a_1} = kV_A$ (in phase with the primary phase voltage $V_A$), and so on for $b$ and $c$.
2. Secondary line voltage $V_{ab} = V_{a_2} - V_{b_2}$. Since $b_2$ is joined to $a_1$: $V_{ab} = V_{a_2} - V_{a_1} = kV_A$.
3. Primary line voltage $V_{AB} = V_A - V_B = \sqrt3\,V_A\angle{+30°}$ (it leads $V_A$ by $30°$).
4. So $V_{ab}$ (in phase with $V_A$) **lags** $V_{AB}$ by $30°$ → clock position 1: **Yd1**.

**Trap:** Answering Yd11 (secondary leading by $30°$). That needs the other delta order ($a_1$ to $c_2$).

**Also remember:** Yd1 = $-30°$ (LV lags), Yd11 = $+30°$ (LV leads), Yd0/Yy0 = $0°$, Yy6 = $180°$. Transformers with different clock groups (1 and 11) cannot run in parallel.
""", nature="THEORY", diff=3)

# ---------------- Signals ----------------
Q("signals-systems/02-lti-convolution", 3, "gate-2013-3", "sg2-impulse-step", [("GATE-2013", 3, 1)],
r"""
Assuming zero initial condition, the response $y(t)$ of the system given below to a unit step input $u(t)$ is

$$U(s) \;\longrightarrow\; \boxed{\dfrac{1}{s}} \;\longrightarrow\; Y(s)$$
""",
[r"$u(t)$", r"$t\,u(t)$", r"$\dfrac{t^2}{2}u(t)$", r"$e^{-t}u(t)$"], "B", r"""
**Idea:** $\dfrac1s$ is an integrator. Integrating a unit step gives a ramp.

**Steps:**
1. $U(s) = \dfrac1s$ (unit step).
2. $Y(s) = \dfrac1s \times \dfrac1s = \dfrac{1}{s^2}$.
3. $\mathcal{L}^{-1}\{1/s^2\} = t\,u(t)$: option **B**.

**Trap:** Option C is the answer if the input were a ramp (one more integration).

**Also remember:** $\dfrac{1}{s^n} \leftrightarrow \dfrac{t^{n-1}}{(n-1)!}u(t)$.
""", nature="NUMERICAL", diff=1)

Q("signals-systems/02-lti-convolution", 3, "gate-2014-s1-9", "sg2-convolution", [("GATE-2014", "S1-Q9", 1)],
r"""
$x(t)$ is nonzero only for $T_x < t < T_x'$, and similarly, $y(t)$ is nonzero only for $T_y < t < T_y'$. Let $z(t)$ be
convolution of $x(t)$ and $y(t)$. Which one of the following statements is TRUE?
""",
[r"$z(t)$ can be nonzero over an unbounded interval.", r"$z(t)$ is nonzero for $t < T_x + T_y$.",
 r"$z(t)$ is zero outside of $T_x + T_y < t < T_x' + T_y'$.", r"$z(t)$ is nonzero for $t > T_x' + T_y'$."],
"C", r"""
**Idea:** Convolution of two finite pulses: the start times add and the end times add.

**Steps:**
1. $z(t) = \int x(\tau)\,y(t-\tau)\,d\tau$ needs both $x(\tau) \ne 0$ ($T_x < \tau < T_x'$) and $y(t-\tau) \ne 0$ ($T_y < t - \tau < T_y'$).
2. Adding the two ranges: $T_x + T_y < t < T_x' + T_y'$.
3. Outside this range no $\tau$ satisfies both, so $z(t) = 0$: option **C**.

**Trap:** Option A: two finite-length signals can never give an unbounded result.

**Also remember:** width of $z$ = width of $x$ + width of $y$. Two equal rectangles give a triangle of double width.
""", diff=1)

Q("signals-systems/02-lti-convolution", 3, "gate-2023-31", "sg2-convolution", [("GATE-2023", 31, 1)],
r"""
For the signals $x(t)$ and $y(t)$ shown in the figure, $z(t) = x(t) * y(t)$ is maximum at $t = T_1$. Then $T_1$ in
seconds is ______ (Round off to the nearest integer).

![x(t) and y(t)](fig:q-gate2023-31)

(In words: $x(t) = 1$ for $-1 < t < 1$ and 0 elsewhere. $y(t)$ is 0 except for $1 < t < 5$, where it is a straight line
from $-2$ at $t = 1$ up to $+2$ at $t = 5$, that is $y(t) = t - 3$.)
""",
["3", "4", "5", "6"], "B", r"""
**Idea:** Convolving with a unit pulse of width 2 centred at 0 is a **moving area**: $z(t) = \int_{t-1}^{t+1} y(\tau)\,d\tau$, the area of $y$ inside a window of width 2 centred at $t$.

**Steps:**
1. $y$ is negative for $1 < \tau < 3$, positive for $3 < \tau < 5$, zero after 5.
2. Best window = the one that holds only positive area and the largest values: $[3, 5]$, centre $t = 4$.
3. $z(4) = \int_3^5 (\tau - 3)\,d\tau = \dfrac{2^2}{2} = 2$.
4. Check a neighbour: $z(4.2) = \int_{3.2}^{5}(\tau-3)d\tau = \dfrac{4 - 0.04}{2} = 1.98 < 2$; $z(3.8) = \int_{2.8}^{4.8} = \dfrac{1.8^2 - 0.2^2}{2} = 1.6 < 2$.
5. $T_1 = $ **4**.

**Trap:** Picking $t = 5$ (where $y$ is largest): the window $[4, 6]$ then holds the empty part after 5.

**Also remember:** $x(t) * \text{rect}$ = running integral (moving average × width); the maximum sits where the window grabs the most area.
""", nature="NUMERICAL", diff=2, nat=(4, 4))

Q("signals-systems/02-lti-convolution", 3, "gate-2023-27", "sg2-causality-stability", [("GATE-2023", 27, 1)],
r"""
Which of the following statements is/are true? (GATE asked this as multiple-select; here it is one answer.)

P. If an LTI system is causal, it is stable.
Q. A discrete time LTI system is causal if and only if its response to a step input $u[n]$ is 0 for $n < 0$.
R. If a discrete time LTI system has an impulse response $h[n]$ of finite duration the system is stable.
S. If the impulse response $0 < |h[n]| < 1$ for all $n$, then the LTI system is stable.
""",
["Q and R only", "P and Q only", "R and S only", "Q only"], "A", r"""
**Idea:** Causal ⇔ $h[n] = 0$ for $n < 0$. Stable (BIBO) ⇔ $\sum |h[n]| < \infty$.

**Steps:**
1. P false: $h[n] = u[n]$ is causal but $\sum |h| = \infty$ (unstable).
2. Q true: step response $s[n] = \sum_{k \le n} h[k]$ and $h[n] = s[n] - s[n-1]$. So $h = 0$ for $n<0$ exactly when $s = 0$ for $n<0$.
3. R true: finitely many finite terms always have a finite sum.
4. S false: $h[n] = 0.5$ for all $n$ lies between 0 and 1, yet $\sum |h| = \infty$.
5. True: **Q and R** → option **A**.

**Trap:** S: "each sample is small" is not enough; the **sum** must be finite.

**Also remember:** an FIR filter is always stable; an IIR filter is stable only if its poles are inside the unit circle.
""", diff=2)

Q("signals-systems/02-lti-convolution", 3, "gate-2007-9", "sg2-impulse-step", [("GATE-2007", 9, 1)],
r"""
Let a signal $a_1\sin(\omega_1 t + \phi_1)$ be applied to a stable linear time-invariant system. Let the corresponding
steady state output be represented as $a_2 F(\omega_2 t + \phi_2)$. Then which of the following statements is true?
""",
[r"$F$ is not necessarily a “sine” or “cosine” function but must be periodic with $\omega_1 = \omega_2$.",
 r"$F$ must be a “sine” or “cosine” function with $a_1 = a_2$.",
 r"$F$ must be a “sine” function with $\omega_1 = \omega_2$ and $\phi_1 = \phi_2$.",
 r"$F$ must be a “sine” or “cosine” function with $\omega_1 = \omega_2$."],
"D", r"""
**Idea:** Sinusoids are eigen-signals of LTI systems: a sinusoid goes in, the **same-frequency** sinusoid comes out, scaled by $|H(j\omega)|$ and shifted by $\angle H(j\omega)$.

**Steps:**
1. Output $= a_1|H(j\omega_1)|\sin(\omega_1 t + \phi_1 + \angle H)$.
2. Frequency is unchanged: $\omega_2 = \omega_1$.
3. Amplitude and phase usually change ($a_2 \ne a_1$, $\phi_2 \ne \phi_1$), and a shifted sine can also be written as a cosine.
4. So $F$ is a sine or cosine with $\omega_1 = \omega_2$: option **D**.

**Trap:** B and C demand equal amplitude or phase; that is true only for special systems (all-pass, or zero phase).

**Also remember:** a **non-linear** system can create new frequencies (harmonics); an LTI system never can.
""", diff=1)

# ---------------- Control ----------------
Q("control-systems/05-frequency-response", 3, "gate-2014-s2-9", "ct5-basics", [("GATE-2014", "S2-Q9", 1)],
r"""
Consider an LTI system with transfer function $H(s) = \dfrac{1}{s(s+4)}$. If the input to the system is $\cos(3t)$ and
the steady state output is $A\sin(3t + \alpha)$, then the value of $A$ is
""",
[r"$\dfrac{1}{30}$", r"$\dfrac{1}{15}$", r"$\dfrac34$", r"$\dfrac43$"], "B", r"""
**Idea:** Steady-state amplitude = input amplitude × $|H(j\omega)|$.

**Steps:**
1. $\omega = 3$: $|j3| = 3$, $|j3 + 4| = \sqrt{9 + 16} = 5$ (the 3-4-5 triangle).
2. $|H(j3)| = \dfrac{1}{3 \times 5} = \dfrac{1}{15}$.
3. $A = 1 \times \dfrac1{15} = $ **1/15**.

**Trap:** The "sin" in the output is only a phase change ($\cos$ becomes $\sin$ with a shift); it does not change $A$.

**Also remember:** GATE likes 3-4-5 and 5-12-13 numbers so $|a + jb|$ comes out whole; spot them for no-calculator work.
""", nature="NUMERICAL", diff=1)

Q("control-systems/05-frequency-response", 3, "gate-2015-s1-34", "ct5-bode", [("GATE-2015", "S1-Q34", 1)],
r"""
A Bode magnitude plot for the transfer function $G(s)$ of a plant is shown in the figure. Which one of the following
transfer functions best describes the plant?

![Bode magnitude plot](fig:q-gate2015-s1-34)

(In words: $20\log|G(j2\pi f)|$ is flat at +20 dB at low frequency, falls between about 1 Hz and 1 kHz, and is flat at
−20 dB at high frequency.)
""",
[r"$\dfrac{1000(s+10)}{s+1000}$", r"$\dfrac{10(s+10)}{s(s+1000)}$", r"$\dfrac{s+1000}{10s(s+10)}$", r"$\dfrac{s+1000}{10(s+10)}$"],
"D", r"""
**Idea:** Flat at both ends → no pole or zero at the origin. Falling in the middle → the **pole comes first** (lower frequency), then the zero.

**Steps:**
1. B and C have $s$ in the denominator: the plot would keep falling at low frequency. Rule them out.
2. A: pole at 1000, zero at 10 → the zero acts first → the plot would **rise**. Rule it out.
3. D at low frequency ($s \to 0$): $\dfrac{1000}{10 \times 10} = 10$ → **+20 dB** ✓.
4. D at high frequency ($s \to \infty$): $\dfrac{s}{10s} = 0.1$ → **−20 dB** ✓. Option **D**.

**Trap:** The axis is in Hz while the corners in $G(s)$ are in rad/s (10 rad/s ≈ 1.6 Hz); check the gains at the two ends instead of reading the corners.

**Also remember:** a pole before a zero = lag network (magnitude steps down); a zero before a pole = lead network (steps up).
""", nature="NUMERICAL", diff=2, status="OFFICIAL_KEY")

Q("control-systems/05-frequency-response", 3, "gate-2015-s2-35", "ct5-nyquist", [("GATE-2015", "S2-Q35", 1)],
r"""
Nyquist plots of two functions $G_1(s)$ and $G_2(s)$ are shown in figure.

![Nyquist plots of G1, G2 and the four options](fig:q-gate2015-s2-35)

(In words: the plot of $G_1$ lies on the negative imaginary axis, from $-j\infty$ at $\omega = 0$ to the origin at
$\omega = \infty$. The plot of $G_2$ lies on the positive imaginary axis, from the origin at $\omega = 0$ to $+j\infty$ at
$\omega = \infty$.)

Nyquist plot of the product of $G_1(s)$ and $G_2(s)$ is
""",
["The negative real axis, from the origin ($\\omega = 0$) to $-\\infty$", "A single point at $+1$ on the real axis",
 "A single point at the origin", "The whole imaginary axis, from $-j\\infty$ to $+j\\infty$"],
"B", r"""
**Idea:** Read each plot as a standard function. On the negative imaginary axis with magnitude falling as $\omega$ rises: $G_1 = \dfrac{1}{s}$ (phase $-90°$). On the positive imaginary axis with magnitude rising: $G_2 = s$ (phase $+90°$).

**Steps:**
1. $G_1 G_2 = \dfrac1s \times s = 1$.
2. Magnitude: $\dfrac1\omega \times \omega = 1$ at every $\omega$; phase: $-90° + 90° = 0°$.
3. The whole plot collapses to the single point $+1$: option **B**.

**Trap:** Option C (origin) would need the product to be zero; the magnitudes cancel to 1, not 0.

**Also remember:** for a product, magnitudes multiply and phases add; on a Bode plot both simply add.
""", nature="THEORY", diff=2, status="OFFICIAL_KEY")

Q("control-systems/05-frequency-response", 3, "gate-2026-29", "ct5-bode", [("GATE-2026", 29, 1)],
r"""
The asymptotic Bode magnitude plot of a system is shown. In words: the magnitude falls at −20 dB/decade at low frequency,
reaches 0 dB at $\omega_0$, and stays flat at 0 dB for all $\omega > \omega_0$.

Which one of the following options best represents the transfer function of the system?
""",
[r"$G(s) = \dfrac{1 + \dfrac{s}{\omega_0}}{\dfrac{s}{\omega_0}}$", r"$G(s) = \dfrac{\dfrac{s}{\omega_0}}{1 + \dfrac{s}{\omega_0}}$",
 r"$G(s) = \dfrac{1 + \dfrac{s}{\omega_0}}{1 - \dfrac{s}{\omega_0}}$", r"$G(s) = \dfrac{1 - \dfrac{s}{\omega_0}}{1 + \dfrac{s}{\omega_0}}$"],
"A", r"""
**Idea:** −20 dB/decade from the start → a pole at the origin. The slope becomes 0 at $\omega_0$ → a zero at $\omega_0$ cancels it.

**Steps:**
1. Low $\omega$ for A: $G \approx \dfrac{1}{s/\omega_0}$ → −20 dB/dec, crossing 0 dB at $\omega = \omega_0$ ✓.
2. High $\omega$ for A: $G \approx \dfrac{s/\omega_0}{s/\omega_0} = 1$ → 0 dB flat ✓. Option **A**.
3. B rises at +20 dB/dec first; C and D have magnitude 1 at **every** frequency (flat 0 dB, all-pass type).

**Trap:** C and D look like they have a corner, but $|1 + j x| = |1 - jx|$, so their magnitude never changes.

**Also remember:** this is a PI controller, $K_p + \dfrac{K_i}{s}$ with $K_p = 1$, $K_i = \omega_0$.
""", nature="THEORY", diff=1)

Q("control-systems/05-frequency-response", 3, "gate-2009-19", "ct5-bode", [("GATE-2009", 19, 1)],
r"""
The asymptotic approximation of the log-magnitude vs frequency plot of a system containing only real poles and zeros is
shown. Its transfer function is

![Asymptotic Bode plot](fig:q-gate2009-19)

(In words: at $\omega = 0.1$ rad/s the magnitude is 80 dB and the slope is −40 dB/dec. Corner frequencies are at 2, 5 and
25 rad/s: the slope becomes −60 dB/dec after 2, goes back to −40 dB/dec after 5, and becomes −60 dB/dec after 25.)
""",
[r"$\dfrac{10(s+5)}{s(s+2)(s+25)}$", r"$\dfrac{1000(s+5)}{s^2(s+2)(s+25)}$", r"$\dfrac{100(s+5)}{s(s+2)(s+25)}$", r"$\dfrac{80(s+5)}{s^2(s+2)(s+25)}$"],
"B", r"""
**Idea:** Starting slope tells the poles at the origin; each corner where the slope gets steeper is a pole, gentler is a zero; the low-frequency level fixes the gain.

**Steps:**
1. −40 dB/dec at the start → $s^2$ in the denominator (rules out A and C).
2. Corners: 2 (steeper → pole), 5 (gentler → zero), 25 (steeper → pole): $\dfrac{K(s+5)}{s^2(s+2)(s+25)}$.
3. At low $\omega$: $G \approx \dfrac{K \times 5}{s^2 \times 2 \times 25} = \dfrac{K}{10\,s^2}$.
4. At $\omega = 0.1$: $|G| = \dfrac{K}{10 \times 0.01} = 10K$. 80 dB means $10^4$, so $10K = 10^4$, $K = 1000$: option **B**.

**Trap:** Option D puts 80 straight into $K$; the dB value has to be turned into a ratio ($80 \text{ dB} = 10^4$) and read at $\omega = 0.1$, not at $\omega = 1$.

**Also remember:** $20\log_{10} x$: ×10 = 20 dB, ×100 = 40 dB, ×$10^4$ = 80 dB.
""", nature="NUMERICAL", diff=2)

# ---------------- Circuits ----------------
Q("electric-circuits/07-resonance", 3, "gate-2015-s1-30", "ec7-parallel-q", [("GATE-2015", "S1-Q30", 1)],
r"""
An inductor is connected in parallel with a capacitor as shown in the figure.

![Parallel LC and four impedance curves](fig:q-gate2015-s1-30)

As the frequency of current $i$ is increased, the impedance ($Z$) of the network varies as
""",
[r"Capacitive (negative, falling to $-\infty$) below resonance, then inductive (positive, falling from $+\infty$) above it",
 r"Inductive (positive, rising to $+\infty$) below resonance, then capacitive (negative, rising from $-\infty$ towards 0) above it",
 r"A finite peak: inductive rising, then capacitive falling",
 r"One smooth curve going from inductive (positive) to capacitive (negative) through zero"],
"B", r"""
**Idea:** For ideal parallel L and C: $Z = \dfrac{j\omega L}{1 - \omega^2 LC}$. At resonance the denominator is zero → $Z \to \infty$.

**Steps:**
1. Low frequency: the inductor is nearly a short, $Z \approx j\omega L$ → small, **inductive**, rising.
2. Just below resonance: $Z \to +j\infty$.
3. Just above resonance: denominator negative → $Z \to -j\infty$ (**capacitive**).
4. High frequency: the capacitor shorts it, $Z \approx \dfrac{-j}{\omega C} \to 0$ from below. That is option **B**.

**Trap:** Mixing it up with **series** LC, which is capacitive below resonance and inductive above (shape A, with $Z = 0$ at resonance).

**Also remember:** parallel LC (tank) at resonance: infinite impedance, zero line current; series LC: zero impedance.
""", diff=2, status="OFFICIAL_KEY")

# ---------------- Measurements ----------------
Q("measurements/05-cro-digital", 3, "gate-2011-23", "me5-cro", [("GATE-2011", 23, 1)],
r"""
A dual trace oscilloscope is set to operate in the ALTernate mode. The control input of the multiplexer used in the
y-circuit is fed with a signal having a frequency equal to
""",
["the highest frequency that the multiplexer can operate properly", "twice the frequency of the time base (sweep) oscillator",
 "the frequency of the time base (sweep) oscillator", "half the frequency of the time base (sweep) oscillator"],
"C", r"""
**Idea:** In ALTernate mode the electronic switch changes channel **at the end of every sweep**: one full sweep shows channel A, the next full sweep shows channel B. So the switch is driven by the time-base (sweep) signal itself.

**Steps:**
1. One switching command per sweep → control signal at the **sweep frequency**.
2. (A) describes CHOPped mode, where the switch runs at a high fixed rate (about 100-500 kHz) during each sweep.
3. Answer: option **C**.

**Trap:** Option D: each channel is **drawn** at half the sweep rate (every other sweep), but the control input receives one pulse per sweep. Our key (not official; some books phrase this differently).

**Also remember:** ALT mode suits high-frequency signals (fast sweeps); CHOP mode suits low-frequency signals, where ALT would flicker.
""", diff=2)

Q("measurements/05-cro-digital", 3, "gate-2014-s3-20", "me5-cro", [("GATE-2014", "S3-Q20", 1)],
r"""
The two signals S1 and S2, shown in figure, are applied to Y and X deflection plates of an oscilloscope.

![S1, S2 and the four displays](fig:q-gate2014-s3-20)

(In words: S1 is a triangle wave of peak 1 and period $T$, starting at 0, rising to +1 at $T/4$, back to 0 at $T/2$, down
to −1 at $3T/4$. S2 is a square wave of the same period: +1 for $0 < t < T/2$ and −1 for $T/2 < t < T$.)

The waveform displayed on the screen is
""",
[r"A vertical line at $X = +1$ from $Y = 0$ to $+1$, a vertical line at $X = -1$ from $Y = 0$ to $-1$, joined along the X axis",
 r"A square with corners at $(\pm1, \pm1)$",
 r"A diamond with corners at $(\pm1, 0)$ and $(0, \pm1)$",
 r"A vertical line at $X = -1$ from $Y = 0$ to $+1$, a vertical line at $X = +1$ from $Y = 0$ to $-1$, joined along the X axis"],
"A", r"""
**Idea:** Take the two signals point by point over one period: $(X, Y) = (S2, S1)$.

**Steps:**
1. $0 < t < T/2$: $X = +1$ while $Y$ goes $0 \to 1 \to 0$ → a vertical line at $X = +1$ from 0 up to +1.
2. $T/2 < t < T$: $X = -1$ while $Y$ goes $0 \to -1 \to 0$ → a vertical line at $X = -1$ from 0 down to −1.
3. The jumps of $X$ happen when $Y = 0$ → a horizontal trace along the X axis.
4. Right side up, left side down: option **A**.

**Trap:** Option D swaps the sides; check the sign of $X$ while $Y$ is positive.

**Also remember:** Y plates = vertical (signal), X plates = horizontal (normally the sweep). Two sines on X and Y give Lissajous figures: $f_y/f_x$ = horizontal tangencies / vertical tangencies.
""", nature="THEORY", diff=2)

Q("measurements/05-cro-digital", 3, "gate-2007-17", "me5-cro", [("GATE-2007", 17, 1)],
r"""
The probes of a non-isolated, two-channel oscilloscope are clipped to points A, B and C in the circuit of the adjacent
figure. $V_{in}$ is a square wave of a suitable low frequency. The display on Ch$_1$ and Ch$_2$ are as shown on the right.
Then the "Signal" and "Ground" probes S$_1$, G$_1$ and S$_2$, G$_2$ of Ch$_1$ and Ch$_2$ respectively are connected to points:

![RL circuit and the two traces](fig:q-gate2007-17)

(In words: $V_{in}$ drives a series circuit A → R → B → L → C, back to the source. On the screen, both traces share one
ground line GND$_{12}$. Ch$_1$ starts at GND and rises exponentially to a positive level. Ch$_2$ starts well below GND and
rises exponentially up to GND.)
""",
["A, B, C, A", "A, B, C, B", "C, B, A, B", "B, A, B, C"], "B", r"""
**Idea:** In a non-isolated scope both ground clips are joined to earth inside the scope, so G$_1$ and G$_2$ **must be the same point** (else part of the circuit is shorted through earth). This leaves B and C. Then match the shapes.

**Steps:**
1. After the step, the current rises: $i = I(1 - e^{-t/\tau})$.
2. Resistor voltage $V_{AB} = iR$: from 0 **rising** to a positive level. This is Ch$_1$ → S$_1$ = A, G$_1$ = B.
3. Inductor voltage $V_{BC} = V e^{-t/\tau}$, so $V_{CB} = -Ve^{-t/\tau}$: from $-V$ **rising** to 0. This is Ch$_2$ → S$_2$ = C, G$_2$ = B.
4. Order S$_1$, G$_1$, S$_2$, G$_2$ = A, B, C, B: option **B**.

**Trap:** Option C swaps the channels: Ch$_1$ would then show the inductor voltage.

**Also remember:** to see a current on a scope, look at the voltage across a resistor; ground both probes at the common point.
""", diff=3)

# ---------------- Analog & Digital ----------------
Q("analog-digital/03-sequential-circuits", 3, "gate-2012-20", "ad3-flip-flops", [("GATE-2012", 20, 1)],
r"""
Consider the given circuit.

![Gated NAND latch](fig:q-gate2012-20)

(In words: two NAND gates take (A, CLK) and (B, CLK); their outputs drive a latch made of two cross-coupled NAND gates.
Nothing is fed back from the latch outputs to the first two gates.)

In this circuit, the race around
""",
["does not occur", "occurs when CLK = 0", "occurs when CLK = 1 and A = B = 1", "occurs when CLK = 1 and A = B = 0"],
"A", r"""
**Idea:** Race around happens in a **JK** flip-flop with J = K = 1 and a long clock pulse, because the outputs are fed **back** to the input gates and the output toggles again and again.

**Steps:**
1. Here the input gates see only A, B and CLK; the outputs are **not** fed back to them.
2. So this is a clocked (gated) **SR latch**. With CLK = 1 and A = B = 1 it reaches the forbidden state (both outputs 1), but it does not toggle repeatedly.
3. Race around does not occur: option **A**.

**Trap:** Option C confuses the forbidden state of SR (S = R = 1) with race around of JK (J = K = 1).

**Also remember:** cures for race around: edge triggering, master-slave JK, or a clock pulse shorter than the propagation delay.
""", diff=2)

# ---------------- Power electronics ----------------
Q("power-electronics/02-diode-rectifiers", 3, "gate-2017-2-12", "pe2-single-phase", [("GATE-2017_2", 12, 1)],
r"""
In the circuit shown, the diodes are ideal, the inductance is small, and $I_0 \ne 0$. Which one of the following
statements is true?

![Half-wave rectifier with source inductance and freewheeling diode](fig:q-gate2017-2-12)

(In words: an AC source in series with a small inductance feeds diode D$_1$; a freewheeling diode D$_2$ is across the load,
and the load is a constant current $I_0$.)
""",
[r"D$_1$ conducts for greater than 180° and D$_2$ conducts for greater than 180°.",
 r"D$_2$ conducts for more than 180° and D$_1$ conducts for 180°.",
 r"D$_1$ conducts for 180° and D$_2$ conducts for 180°.",
 r"D$_1$ conducts for more than 180° and D$_2$ conducts for 180°."],
"A", r"""
**Idea:** The source inductance does not let the current in D$_1$ change suddenly, so every hand-over between D$_1$ and D$_2$ takes a short **overlap** time during which **both** conduct.

**Steps:**
1. Positive half cycle: D$_1$ carries $I_0$.
2. At $\omega t = 180°$ the source turns negative: D$_2$ starts, but the current in D$_1$ falls to zero only gradually → D$_1$ conducts a little **beyond** 180°.
3. At $360°$ the source turns positive: D$_1$ starts, but its current rises gradually, so D$_2$ keeps conducting a little beyond its 180°.
4. Each diode conducts for $180° + \mu$ (overlap angle): option **A**.

**Trap:** C is right only with zero source inductance (instant hand-over).

**Also remember:** source inductance → overlap angle $\mu$ → the average output voltage drops a little (the load voltage is zero during each overlap).
""", diff=2)

Q("power-electronics/02-diode-rectifiers", 3, "gate-2026-34", "pe2-single-phase", [("GATE-2026", 34, 1)],
r"""
Consider the circuit shown. Assume that the diode D is ideal. The supply voltage $v_s = 325\sin(2\pi 50 t)$ V,
$L = 500\ \mu$H, and $R = 10\ \Omega$. The peak diode current (in amperes) is ______ (Round off to one decimal place)

![Half-wave rectifier with RL load](fig:q-gate2026-34)

(In words: a half-wave rectifier: $v_s$ → diode D → $L$ → $R$, all in series.)
""",
["16.3", "23.0", "32.5", "65.0"], "C", r"""
**Idea:** Check how big $L$ is: $X_L = \omega L$ is tiny compared with $R$, so the circuit is almost purely resistive and the peak current is almost $V_m/R$.

**Steps:**
1. $\omega L = 314 \times 0.0005 = 0.157\ \Omega$ (about 1.6 % of $R$).
2. $|Z| = \sqrt{10^2 + 0.157^2} \approx 10.001\ \Omega$; the phase lag is only about $0.9°$, and the time constant $L/R = 50\ \mu$s dies out almost at once.
3. Peak current $\approx \dfrac{325}{10.001} = $ **32.5 A**.

**Trap:** Halving for "half-wave" (16.3) or doubling: the peak current is set by the peak voltage, not by the average.

**Also remember:** with a large $L$, the diode would conduct beyond 180° (extinction angle $\beta > \pi$) and the peak would fall; here $L$ is too small for that.
""", nature="NUMERICAL", diff=2, nat=(32.3, 32.6))

# ---------------- Power systems ----------------
Q("power-systems/15-protection", 3, "gate-2023-20", "ps15-basics", [("GATE-2023", 20, 1)],
r"""
For the three-bus power system shown in the figure, the trip signals to the circuit breakers B$_1$ to B$_9$ are provided by
overcurrent relays R$_1$ to R$_9$, respectively, some of which have directional properties also. The necessary condition
for the system to be protected for short circuit fault at any part of the system between bus 1 and the R-L loads with
isolation of minimum portion of the network using minimum number of directional relays is

![Three-bus system](fig:q-gate2023-20)

(In words: the only source is at bus 1 (breaker B$_9$). Two parallel lines, Line 1 (B$_1$ at bus 1, B$_3$ at bus 2) and
Line 2 (B$_2$ at bus 1, B$_4$ at bus 2), join bus 1 to bus 2. Bus 2 has an R-L load (B$_6$) and feeds Line 3 (B$_5$ at
bus 2, B$_7$ at bus 3) to bus 3, which has an R-L load (B$_8$).)
""",
["R$_3$ and R$_4$ are directional overcurrent relays blocking faults towards bus 2",
 "R$_3$ and R$_4$ are directional overcurrent relays blocking faults towards bus 2 and R$_7$ is directional overcurrent relay blocking faults towards bus 3",
 "R$_3$ and R$_4$ are directional overcurrent relays blocking faults towards Line 1 and Line 2, respectively, R$_7$ is directional overcurrent relay blocking faults towards Line 3 and R$_5$ is directional overcurrent relay blocking faults towards bus 2",
 "R$_3$ and R$_4$ are directional overcurrent relays blocking faults towards Line 1 and Line 2, respectively."],
"A", r"""
**Idea:** A relay needs to be directional only where fault current can reach it from **both** sides. R-L loads feed no fault current, so current always comes from the source at bus 1.

**Steps:**
1. Fault on Line 1: current reaches it from bus 1 (through B$_1$) **and** from bus 2 (through Line 2 and back through B$_3$). B$_1$ and B$_3$ must trip, B$_4$ must not.
2. Fault on Line 2: B$_4$ must trip; B$_3$ sees current flowing from Line 1 into bus 2 and must **not** trip.
3. So R$_3$ and R$_4$ must trip only for current flowing from bus 2 into their own line, and block for faults towards bus 2.
4. Line 3 is radial (fed only from bus 2), so R$_5$ and R$_7$ can be plain overcurrent relays. Minimum: option **A**.

**Trap:** D gives R$_3$ and R$_4$ the wrong direction (they would trip for faults behind them, on the healthy line).

**Also remember:** parallel feeders and ring mains need directional relays at the receiving ends; radial feeders need only time-graded overcurrent relays.
""", diff=3)

# ---------------- EMF ----------------
Q("electromagnetic-fields/02-conductors-dielectrics-capacitance", 3, "gate-2014-s1-7", "ef2-capacitance", [("GATE-2014", "S1-Q7", 1)],
r"""
$C_0$ is the capacitance of a parallel plate capacitor with air as dielectric (as in figure (a)). If, half of the entire
gap as shown in figure (b) is filled with a dielectric of permittivity $\epsilon_r$, the expression for the modified
capacitance is

![Capacitor (a) empty, (b) half filled side by side](fig:q-gate2014-s1-7)

(In words: in (b) the dielectric slab fills the full gap between the plates, but over only half of the plate area; the
other half stays air.)
""",
[r"$\dfrac{C_0}{2}(1 + \epsilon_r)$", r"$(C_0 + \epsilon_r)$", r"$\dfrac{C_0}{2}\epsilon_r$", r"$C_0(1 + \epsilon_r)$"],
"A", r"""
**Idea:** Slab side by side (each part touching both plates) → two capacitors in **parallel**, each with half the area.

**Steps:**
1. Air half: area $A/2$ → $C_1 = \dfrac{C_0}{2}$.
2. Dielectric half: area $A/2$, permittivity $\epsilon_r\epsilon_0$ → $C_2 = \dfrac{\epsilon_r C_0}{2}$.
3. Parallel: $C = C_1 + C_2 = \dfrac{C_0}{2}(1 + \epsilon_r)$: option **A**.

**Trap:** Option B adds a pure number to a capacitance (units do not match), so it can never be right.

**Also remember:** layers stacked one above the other (each layer covering the full area) are in **series**: half the gap filled that way gives $C = \dfrac{2\epsilon_r C_0}{1 + \epsilon_r}$.
""", nature="NUMERICAL", diff=1)

Q("electromagnetic-fields/02-conductors-dielectrics-capacitance", 3, "apgcl-2023-95", "ef2-capacitance",
[("APGCL-2023", 95, 1), ("GATE-2011", 40, 2)],
r"""
A capacitor is made with a polymeric dielectric having an $\epsilon_r$ of 2.26 and a dielectric breakdown strength of
50 kV/cm. The permittivity of free space is 8.85 pF/m. If the rectangular plates of the capacitor have a width of 20 cm
and a length of 40 cm, then the maximum electric charge in the capacitor is
""",
[r"2 μC", r"4 μC", r"8 μC", r"10 μC"], "C", r"""
**Idea:** The charge is largest when the field just reaches the breakdown strength. On a plate, surface charge density $\rho_s = D = \epsilon E$, so $Q = \epsilon E A$. The plate gap is not needed.

**Steps:**
1. $E_{max} = 50$ kV/cm $= 50\,000 \times 100 = 5 \times 10^6$ V/m.
2. $\epsilon = 2.26 \times 8.85 \times 10^{-12} \approx 20 \times 10^{-12}$ F/m (since $2.26 \times 8.85 \approx 20.0$).
3. $D = \epsilon E = 20 \times 10^{-12} \times 5 \times 10^6 = 100 \times 10^{-6} = 10^{-4}$ C/m².
4. $A = 0.2 \times 0.4 = 0.08$ m².
5. $Q = D A = 10^{-4} \times 0.08 = 8 \times 10^{-6}$ C $=$ **8 μC**.

**Trap:** Forgetting the cm → m change of the field strength (×100), or looking for the plate gap: it cancels out.

**Also remember:** $Q = CV = \dfrac{\epsilon A}{d} \times (E d) = \epsilon E A$. The number $2.26 \times 8.85 \approx 20$ is chosen for hand work.
""", nature="NUMERICAL", diff=2, status="OFFICIAL_KEY")

if __name__ == "__main__":
    print(write(dry="--dry" in sys.argv))
