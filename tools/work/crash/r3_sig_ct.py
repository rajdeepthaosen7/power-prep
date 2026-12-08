from r3_lib import Q
LT = ("signals-systems", "02-lti-convolution")
FR = ("control-systems", "05-frequency-response")

# ---------------- LTI systems and convolution ----------------
Q(LT, "gate-2013-6", "sg2-convolution", [("GATE-2013", 6, 1)],
  "Two systems with impulse responses $h_1(t)$ and $h_2(t)$ are connected in cascade. Then the overall impulse response of the cascaded system is given by",
  ["product of $h_1(t)$ and $h_2(t)$", "sum of $h_1(t)$ and $h_2(t)$", "convolution of $h_1(t)$ and $h_2(t)$", "subtraction of $h_2(t)$ from $h_1(t)$"], "C",
  """**Idea:** The output of the first block is the input of the second.

**Steps:** $y = (x * h_1) * h_2 = x * (h_1 * h_2)$ → overall $h = $ **$h_1 * h_2$** (convolution). In $s$: $H = H_1H_2$ (product of transfer functions).

**Trap:** Product is true for **transfer functions**, not impulse responses.

**Also remember:** parallel blocks → impulse responses **add**.""")

Q(LT, "aegcl-2023-4", "sg2-impulse-step", [("AEGCL-2023", 4, 1.5)],
  "The impulse response of a continuous time system is given by $h(t) = \\delta(t - 1) + \\delta(t - 3)$. The value of the step response at $t = 2$ is",
  ["zero", "1", "2", "3"], "B",
  """**Idea:** Step response $s(t) = \\displaystyle\\int_{-\\infty}^{t}h(\\tau)\\,d\\tau$.

**Steps:** $s(t) = u(t - 1) + u(t - 3)$. At $t = 2$: $1 + 0 = $ **1**.

**Trap:** Counting both impulses (2) — the second one comes only at $t = 3$.

**Also remember:** $h(t) = \\dfrac{d}{dt}s(t)$.""", nature="NUMERICAL")

Q(LT, "gate-2013-4", "sg2-convolution", [("GATE-2013", 4, 1)],
  "The impulse response of a system is $h(t) = t\\,u(t)$. For an input $u(t - 1)$, the output is",
  ["$\\dfrac{t^2}{2}u(t)$", "$\\dfrac{t(t - 1)}{2}u(t - 1)$", "$\\dfrac{(t - 1)^2}{2}u(t - 1)$", "$\\dfrac{t^2 - 1}{2}u(t - 1)$"], "C",
  """**Idea:** Find the step response, then use time invariance (delay by 1).

**Steps:** Step response $= \\int_0^t\\tau\\,d\\tau = \\dfrac{t^2}{2}u(t)$. Delay by 1: **$\\dfrac{(t-1)^2}{2}u(t-1)$**.

**Trap:** (D) delays only the step, not the whole response.

**Also remember:** a delayed input gives an equally delayed output.""", nature="NUMERICAL")

Q(LT, "gate-2011-17", "sg2-convolution", [("GATE-2011", 17, 1)],
  "Given two continuous time signals $x(t) = e^{-t}$ and $y(t) = e^{-2t}$ which exist for $t > 0$, the convolution $z(t) = x(t) * y(t)$ is",
  ["$e^{-t} - e^{-2t}$", "$e^{-3t}$", "$e^{+t}$", "$e^{-t} + e^{-2t}$"], "A",
  """**Idea:** Use Laplace: convolution → product.

**Steps:** $\\dfrac{1}{s+1}\\cdot\\dfrac{1}{s+2} = \\dfrac{1}{s+1} - \\dfrac{1}{s+2}$ → **$e^{-t} - e^{-2t}$** ($t > 0$).

**Trap:** $e^{-3t}$ multiplies the signals instead of convolving.

**Also remember:** check $t = 0$: convolution of two finite signals starts at 0 ✓.""", nature="NUMERICAL")

Q(LT, "gate-2021-7", "sg2-convolution", [("GATE-2021", 7, 1)],
  "Two discrete-time linear time-invariant systems with impulse responses $h_1[n] = \\delta[n - 1] + \\delta[n + 1]$ and $h_2[n] = \\delta[n] + \\delta[n - 1]$ are connected in cascade, where $\\delta[n]$ is the Kronecker delta. The impulse response of the cascaded system is",
  ["$\\delta[n - 2] + \\delta[n + 1]$", "$\\delta[n - 1]\\delta[n] + \\delta[n + 1]\\delta[n - 1]$", "$\\delta[n - 2] + \\delta[n - 1] + \\delta[n] + \\delta[n + 1]$", "$\\delta[n]\\delta[n - 1] + \\delta[n - 2]\\delta[n + 1]$"], "C",
  """**Idea:** $\\delta[n - a] * \\delta[n - b] = \\delta[n - a - b]$ (shifts add).

**Steps:** Multiply out: $(\\delta_{n-1} + \\delta_{n+1}) * (\\delta_n + \\delta_{n-1}) = \\delta[n-1] + \\delta[n-2] + \\delta[n+1] + \\delta[n]$ → **(C)**.

**Trap:** (B), (D) multiply deltas instead of convolving.

**Also remember:** convolving with $\\delta[n - k]$ just shifts by $k$.""")

Q(LT, "gate-2025-20", "sg2-impulse-step", [("GATE-2025", 20, 1)],
  "Consider a discrete-time LTI system $S$ with $S\\{\\delta[n]\\} = 1$ for $n \\in \\{0, 1, 2\\}$ and 0 otherwise. For an input signal $x[n]$, the output $y[n]$ is",
  ["$x[n] + x[n - 1] + x[n - 2]$", "$x[n - 1] + x[n] + x[n + 1]$", "$x[n] + x[n + 1] + x[n + 2]$", "$x[n] + 2x[n - 1] + x[n - 2]$"], "A",
  """**Idea:** $y[n] = \\sum_k h[k]x[n - k]$.

**Steps:** $h[0] = h[1] = h[2] = 1$ → $y[n] = x[n] + x[n-1] + x[n-2]$ **(A)**: a 3-point moving sum.

**Trap:** (C) uses future inputs — it would need $h$ at negative $n$.

**Also remember:** an FIR system like this is always BIBO stable.""")

Q(LT, "gate-2008-7", "sg2-impulse-step", [("GATE-2008", 7, 1)],
  "A function $y(t)$ satisfies the differential equation $\\dfrac{dy(t)}{dt} + y(t) = \\delta(t)$, where $\\delta(t)$ is the delta function. Assuming zero initial condition, and denoting the unit step function by $u(t)$, $y(t)$ can be of the form",
  ["$e^{-t}$", "$e^{t}$", "$e^{t}u(t)$", "$e^{-t}u(t)$"], "D",
  """**Idea:** Take the Laplace transform.

**Steps:** $(s + 1)Y = 1$ → $Y = \\dfrac{1}{s+1}$ → **$e^{-t}u(t)$**.

**Trap:** (A) without $u(t)$ is non-zero for $t < 0$, which a zero-initial-condition response cannot be.

**Also remember:** this $y$ is the impulse response of $H(s) = 1/(s + 1)$.""")

Q(LT, "gate-2008-3", "sg2-impulse-step", [("GATE-2008", 3, 1)],
  "A signal $e^{-\\alpha t}\\sin(\\omega t)$ is the input to a real Linear Time Invariant system. Given $K$ and $\\phi$ are constants, the output of the system will be of the form $Ke^{-\\beta t}\\sin(vt + \\phi)$ where",
  ["$\\beta$ need not be equal to $\\alpha$ but $v$ equal to $\\omega$", "$v$ need not be equal to $\\omega$ but $\\beta$ equal to $\\alpha$", "$\\beta$ equal to $\\alpha$ and $v$ equal to $\\omega$", "$\\beta$ need not be equal to $\\alpha$ and $v$ need not be equal to $\\omega$"], "C",
  """**Idea:** $e^{st}$ with complex $s = -\\alpha \\pm j\\omega$ is an **eigenfunction** of an LTI system.

**Steps:** Output $= H(s)e^{st}$: only magnitude and phase change. So **$\\beta = \\alpha$ and $v = \\omega$**.

**Trap:** An LTI system never creates new frequencies.

**Also remember:** a real system gives $H(s^*) = H(s)^*$, so the sine stays a sine.""")

Q(LT, "gate-2018-16", "sg2-impulse-step", [("GATE-2018", 16, 1)],
  "A continuous-time input signal $x(t)$ is an eigenfunction of an LTI system, if the output is",
  ["$kx(t)$, where $k$ is an eigenvalue", "$ke^{j\\omega t}x(t)$, where $k$ is an eigenvalue and $e^{j\\omega t}$ is a complex exponential signal", "$x(t)e^{j\\omega t}$, where $e^{j\\omega t}$ is a complex exponential signal", "$kH(\\omega)$, where $k$ is an eigenvalue and $H(\\omega)$ is a frequency response of the system"], "A",
  """**Idea:** Definition: the output is the **same signal scaled** by a constant.

**Steps:** Output $= kx(t)$ **(A)**. For LTI systems $e^{st}$ is such a signal with $k = H(s)$.

**Trap:** Multiplying by $e^{j\\omega t}$ changes the signal's shape.

**Also remember:** $\\cos\\omega t$ alone is **not** an eigenfunction unless $H$ is real (it gets a phase shift).""")

Q(LT, "gate-2008-19", "sg2-causality-stability", [("GATE-2008", 19, 1)],
  "The impulse response of a causal linear time-invariant system is given as $h(t)$. Now consider the following two statements: Statement (I): Principle of superposition holds. Statement (II): $h(t) = 0$ for $t < 0$. Which one of the following statements is correct?",
  ["Statement (I) is correct and Statement (II) is wrong", "Statement (II) is correct and Statement (I) is wrong", "Both Statement (I) and Statement (II) are wrong", "Both Statement (I) and Statement (II) are correct"], "D",
  """**Idea:** "Linear" gives superposition; "causal LTI" gives $h(t) = 0$ for $t < 0$.

**Steps:** Both follow from the given words → **both correct**.

**Trap:** None — just read "linear" and "causal".

**Also remember:** causal means the output never depends on future inputs.""")

Q(LT, "aegcl-2023-1", "sg2-causality-stability", [("AEGCL-2023", 1, 1.5)],
  "The impulse response of a discrete-time LTI system is $h[n]$. The condition for BIBO stability is",
  ["$\\sum_{k=-\\infty}^{\\infty}h[k] = 0$", "$\\sum_{k=-\\infty}^{\\infty}|h[k]|^2 < \\infty$", "$\\sum_{k=-\\infty}^{\\infty}|h[k]| < \\infty$", "$\\sum_{k=-\\infty}^{\\infty}h[k] < \\infty$"], "C",
  """**Idea:** Bounded input, bounded output ⇔ impulse response **absolutely summable**.

**Steps:** **$\\sum|h[k]| < \\infty$**.

**Trap:** Finite energy ($\\sum|h|^2$) is not enough.

**Also remember:** continuous time: $\\int|h(t)|\\,dt < \\infty$.""")

Q(LT, "gate-2013-5", "sg2-causality-stability", [("GATE-2013", 5, 1)],
  "Which one of the following statements is NOT TRUE for a continuous time causal and stable LTI system?",
  ["All the poles of the system must lie on the left side of the $j\\omega$ axis.", "Zeros of the system can lie anywhere in the s-plane.", "All the poles must lie within $|s| = 1$.", "All the roots of the characteristic equation must be located on the left side of the $j\\omega$ axis."], "C",
  """**Idea:** For continuous time, the stability boundary is the **$j\\omega$ axis**, not the unit circle.

**Steps:** A pole at $s = -10$ is outside $|s| = 1$ yet stable → (C) is **not true**.

**Trap:** The unit circle rule belongs to **discrete** time ($z$-plane).

**Also remember:** zeros do not affect stability.""")

Q(LT, "gate-2019-7", "sg2-causality-stability", [("GATE-2019", 7, 1)],
  "The symbols $a$ and $T$ represent positive quantities, and $u(t)$ is the unit step function. Which one of the following impulse responses is NOT the output of a causal linear time-invariant system?",
  ["$e^{+at}u(t)$", "$e^{-a(t-T)}u(t)$", "$1 + e^{-at}u(t)$", "$e^{-a(t+T)}u(t)$"], "C",
  """**Idea:** Causal ⇔ $h(t) = 0$ for $t < 0$.

**Steps:** In (C), the "1" has no $u(t)$, so $h(t) = 1$ for $t < 0$ → **not causal**. The others are all multiplied by $u(t)$.

**Trap:** (A) grows (unstable) but is still causal.

**Also remember:** causality and stability are separate properties.""", status="UNVERIFIED")

Q(LT, "gate-2017-1-3", "sg2-convolution", [("GATE-2017_1", 3, 1)],
  "Let $z(t) = x(t) * y(t)$, where $*$ denotes convolution. Let $c$ be a positive real-valued constant. Choose the correct expression for $z(ct)$.",
  ["$c\\cdot x(ct) * y(ct)$", "$x(ct) * y(ct)$", "$c\\cdot x(t) * y(ct)$", "$c\\cdot x(ct) * y(t)$"], "A",
  """**Idea:** Substitute in the convolution integral.

**Steps:** $x(ct) * y(ct) = \\int x(c\\tau)y(ct - c\\tau)d\\tau$; put $\\lambda = c\\tau$: $= \\dfrac1c\\int x(\\lambda)y(ct - \\lambda)d\\lambda = \\dfrac1cz(ct)$. So $z(ct) = $ **$c\\,x(ct) * y(ct)$**.

**Trap:** Forgetting the $1/c$ from $d\\tau$.

**Also remember:** check with widths: compressing both signals compresses $z$ and shrinks its area.""")

Q(LT, "gate-2024-15", "sg2-convolution", [("GATE-2024", 15, 1)],
  "Suppose signal $y(t)$ is obtained by the time-reversal of signal $x(t)$, i.e., $y(t) = x(-t)$. Which one of the following options is always true for the convolution of $x(t)$ and $y(t)$?",
  ["It is an even signal.", "It is an odd signal.", "It is a causal signal.", "It is an anti-causal signal."], "A",
  """**Idea:** $z(t) = \\int x(\\tau)x(\\tau - t)d\\tau$ is the **autocorrelation** of $x$.

**Steps:** Replace $t$ by $-t$ and shift the variable: same integral → $z(-t) = z(t)$ → **even**.

**Trap:** Causality depends on where $x$ lives; evenness is always true.

**Also remember:** autocorrelation peaks at $t = 0$.""")

# ---------------- Frequency response ----------------
Q(FR, "apgcl-2023-59", "ct5-basics", [("APGCL-2023", 59, 1.5)],
  "The closed-loop transfer function of a control system is $\\dfrac{C(s)}{R(s)} = \\dfrac{1}{1 + s}$. For the input $r(t) = \\sin t$, the steady-state value of $c(t)$ is equal to",
  ["$\\dfrac{1}{\\sqrt2}\\sin\\left(t - \\dfrac{\\pi}{4}\\right)$", "$\\sin t$", "$\\dfrac{1}{\\sqrt2}\\sin t$", "$\\dfrac{1}{\\sqrt2}\\sin\\left(t + \\dfrac{\\pi}{4}\\right)$"], "A",
  """**Idea:** Sinusoid in → same sinusoid out, scaled by $|T(j\\omega)|$ and shifted by $\\angle T(j\\omega)$.

**Steps:** $\\omega = 1$: $T(j1) = \\dfrac{1}{1 + j} = \\dfrac{1}{\\sqrt2}\\angle-45^\\circ$ → **$\\dfrac{1}{\\sqrt2}\\sin(t - \\pi/4)$**.

**Trap:** A pole gives phase **lag**, not lead.

**Also remember:** $\\omega = 1/\\tau$ is the corner (−3 dB) frequency.""", nature="NUMERICAL", status="UNVERIFIED")

Q(FR, "gate-2012-6", "ct5-basics", [("GATE-2012", 6, 1)],
  "A system with transfer function $G(s) = \\dfrac{(s^2 + 9)(s + 2)}{(s + 1)(s + 3)(s + 4)}$ is excited by $\\sin(\\omega t)$. The steady-state output of the system is zero at",
  ["$\\omega = 1$ rad/s", "$\\omega = 2$ rad/s", "$\\omega = 3$ rad/s", "$\\omega = 4$ rad/s"], "C",
  """**Idea:** Output amplitude $= |G(j\\omega)|$.

**Steps:** $s^2 + 9 = 9 - \\omega^2$ at $s = j\\omega$ → zero at **$\\omega = 3$ rad/s**. Zeros on the $j\\omega$ axis block that frequency (a notch).

**Trap:** $s = -2$ is a real zero; it never makes $|G(j\\omega)| = 0$.

**Also remember:** poles on the $j\\omega$ axis would make the output unbounded at that frequency.""", nature="NUMERICAL")

Q(FR, "gate-2017-1-6", "ct5-basics", [("GATE-2017_1", 6, 1)],
  "The transfer function of a system is $\\dfrac{V_o(s)}{V_i(s)} = \\dfrac{1 - s}{1 + s}$. Let the output be $v_o(t) = V_m\\sin(\\omega t + \\phi)$ for the input $v_i(t) = V_m\\sin(\\omega t)$. Then the minimum and maximum values of $\\phi$ (in radians) are respectively",
  ["$-\\dfrac{\\pi}{2}$ and $\\dfrac{\\pi}{2}$", "$-\\dfrac{\\pi}{2}$ and 0", "0 and $\\dfrac{\\pi}{2}$", "$-\\pi$ and 0"], "D",
  """**Idea:** All-pass: magnitude 1; phase $= -2\\tan^{-1}\\omega$.

**Steps:** $\\omega = 0$: $\\phi = 0$ (max). $\\omega \\to \\infty$: $\\phi \\to -\\pi$ (min). **$-\\pi$ and 0.**

**Trap:** Counting only the pole's −90°; the RHP zero adds another −90°.

**Also remember:** a RHP zero makes a system **non-minimum phase**.""", nature="NUMERICAL")

Q(FR, "gate-2022-17", "ct5-bode", [("GATE-2022", 17, 1)],
  "The Bode magnitude plot of a first order stable system is constant with frequency. The asymptotic value of the high frequency phase, for the system, is −180°. This system has",
  ["one LHP pole and one RHP zero at the same frequency.", "one LHP pole and one LHP zero at the same frequency.", "two LHP poles and one RHP zero.", "two RHP poles and one LHP zero."], "A",
  """**Idea:** Flat magnitude ⇒ a pole and a zero at the same corner (they cancel in magnitude).

**Steps:** Phase −180° at high frequency: the LHP pole gives −90° and the zero must also give −90° → it is a **RHP** zero: $\\dfrac{1 - s/a}{1 + s/a}$ **(A)**.

**Trap:** (B) gives 0° phase (perfect cancellation).

**Also remember:** first-order means one pole; stable means LHP.""")

Q(FR, "apdcl-2023-96", "ct5-bode", [("APDCL-2023", 96, 1.5)],
  "In a Bode magnitude plot, which one of the following slopes would be exhibited at high frequencies by a 4th-order all-pole system?",
  ["−40 dB/decade", "40 dB/decade", "−80 dB/decade", "80 dB/decade"], "C",
  """**Idea:** Each pole adds −20 dB/decade after its corner.

**Steps:** $4\\times(-20) = $ **−80 dB/decade**.

**Trap:** Positive slopes come from zeros.

**Also remember:** high-frequency phase of the same system $= 4\\times(-90^\\circ) = -360^\\circ$.""", nature="NUMERICAL")

Q(FR, "gate-2013-15", "ct5-bode", [("GATE-2013", 15, 1)],
  "The Bode plot of a transfer function $G(s)$ is a straight line. The gain $20\\log|G(s)|$ is 32 dB and −8 dB at 1 rad/s and 10 rad/s respectively. The phase is negative for all $\\omega$. Then $G(s)$ is",
  ["$\\dfrac{39.8}{s}$", "$\\dfrac{39.8}{s^2}$", "$\\dfrac{32}{s}$", "$\\dfrac{32}{s^2}$"], "B",
  """**Idea:** Slope tells the order; value at $\\omega = 1$ gives $K$.

**Steps:** Slope $= (-8 - 32)/1$ decade $= -40$ dB/dec → $K/s^2$. At $\\omega = 1$: $20\\log K = 32$ → $K = 10^{1.6} = 39.8$. **$39.8/s^2$**.

**Trap:** Using 32 directly as $K$.

**Also remember:** for $K/s^n$ the line crosses 0 dB at $\\omega = K^{1/n}$.""", nature="NUMERICAL")

Q(FR, "gate-2021-20", "ct5-bode", [("GATE-2021", 20, 1)],
  "In a series RLC circuit with $L = 1$ mH and $C = 250$ µF, the output is taken across the capacitor. The Bode magnitude plot of $V_o(s)/V_i(s)$ has a peak of 26 dB at $\\omega = 2000$ rad/s. The value of $R$ in Ω is (round off to 2 decimal places)",
  ["0.05", "0.10", "0.20", "1.00"], "B",
  """**Idea:** At resonance the capacitor voltage is $Q$ times the input.

**Steps:** $\\omega_0 = 1/\\sqrt{LC} = 1/\\sqrt{2.5\\times10^{-7}} = 2000$ rad/s ✓. $26$ dB → $Q = 10^{1.3} \\approx 20$. $Q = \\omega_0L/R = 2/R = 20$ → **$R = 0.10$ Ω**.

**Trap:** Treating 26 as the ratio itself.

**Also remember:** for high $Q$ the peak is (very nearly) at $\\omega_0$.""", nature="NUMERICAL", typ="NAT", nat=(0.09, 0.11))

Q(FR, "gate-2011-8", "ct5-margins", [("GATE-2011", 8, 1)],
  "The frequency response of a linear system $G(j\\omega)$ is given in tabular form: $|G|$ = 1.3, 1.2, 1.0, 0.8, 0.5, 0.3 at phase $\\angle G$ = −130°, −140°, −150°, −160°, −180°, −200° respectively. The gain margin and phase margin of the system are",
  ["6 dB and 30°", "6 dB and −30°", "−6 dB and 30°", "−6 dB and −30°"], "A",
  """**Idea:** GM at the phase crossover (−180°); PM at the gain crossover ($|G| = 1$).

**Steps:** At −180°, $|G| = 0.5$ → GM $= 20\\log(1/0.5) = $ **6 dB**. At $|G| = 1$, phase −150° → PM $= 180 - 150 = $ **30°**.

**Trap:** Sign: GM is positive when $|G| < 1$ at −180°.

**Also remember:** both positive → stable closed loop (minimum-phase system).""", nature="NUMERICAL")

Q(FR, "gate-2017-1-22", "ct5-margins", [("GATE-2017_1", 22, 1)],
  "Consider the unity feedback control system with open-loop transfer function $G(s) = \\dfrac{Ke^{-s}}{s}$. The value of $K$ that results in a phase margin of the system to be 30° is (give the answer up to two decimal places)",
  ["0.52", "0.79", "1.05", "1.57"], "C",
  """**Idea:** Delay $e^{-s}$ adds phase $-\\omega$ rad but no magnitude.

**Steps:** $|G| = K/\\omega = 1$ → $\\omega_{gc} = K$. Phase $= -\\dfrac{\\pi}{2} - \\omega$. PM $= \\pi - \\dfrac{\\pi}{2} - K = \\dfrac{\\pi}{6}$ → $K = \\dfrac{\\pi}{3} = $ **1.05**.

**Trap:** Converting the delay phase in degrees wrongly ($\\omega$ is in **radians**).

**Also remember:** time delay always reduces phase margin.""", nature="NUMERICAL", typ="NAT", nat=(1.04, 1.06))

Q(FR, "gate-2019-14", "ct5-nyquist", [("GATE-2019", 14, 1)],
  "The open loop transfer function of a unity feedback system is given by $G(s) = \\dfrac{\\pi e^{-0.25s}}{s}$. In the $G(s)$ plane, the Nyquist plot of $G(s)$ passes through the negative real axis at the point",
  ["$(-0.5, j0)$", "$(-0.75, j0)$", "$(-1.25, j0)$", "$(-1.5, j0)$"], "A",
  """**Idea:** Negative real axis = phase −180°.

**Steps:** $-\\dfrac{\\pi}{2} - 0.25\\omega = -\\pi$ → $\\omega = 2\\pi$. $|G| = \\pi/2\\pi = 0.5$ → **$(-0.5, j0)$**.

**Trap:** Forgetting the integrator's −90°.

**Also remember:** GM $= 1/0.5 = 2$ (6 dB).""", nature="NUMERICAL")

Q(FR, "gate-2020-24", "ct5-nyquist", [("GATE-2020", 24, 1)],
  "Consider a negative unity feedback system with forward path transfer function $G(s) = \\dfrac{K}{(s + a)(s - b)(s + c)}$, where $K, a, b, c$ are positive real numbers. For a Nyquist path enclosing the entire imaginary axis and right half of the s-plane in the clockwise direction, the Nyquist plot of $(1 + G(s))$ encircles the origin of the $(1 + G(s))$-plane once in the clockwise direction and never passes through this origin for a certain value of $K$. Then, the number of poles of $\\dfrac{G(s)}{1 + G(s)}$ lying in the open right half of the s-plane is",
  ["0", "1", "2", "3"], "C",
  """**Idea:** Nyquist: $Z = N + P$ (clockwise encirclements counted positive).

**Steps:** $P$ = open-loop RHP poles = 1 (at $s = b$). $N = 1$. $Z = 1 + 1 = $ **2**.

**Trap:** Forgetting the open-loop RHP pole.

**Also remember:** for stability with $P$ RHP poles you need $P$ **anticlockwise** encirclements.""", nature="NUMERICAL", typ="NAT", nat=(2, 2))

Q(FR, "gate-2014-s3-18", "ct5-nyquist", [("GATE-2014", "S3-Q18", 1)],
  "A single-input single-output feedback system has forward transfer function $G(s)$ and feedback transfer function $H(s)$. It is given that $|G(s)H(s)| < 1$. Which of the following is true about the stability of the system?",
  ["The system is always stable", "The system is stable if all zeros of $G(s)H(s)$ are in left half of the s-plane", "The system is stable if all poles of $G(s)H(s)$ are in left half of the s-plane", "It is not possible to say whether or not the system is stable from the information given"], "C",
  """**Idea:** With $|GH| < 1$ the Nyquist plot stays inside the unit circle, so it can **never** encircle −1: $N = 0$.

**Steps:** $Z = N + P = P$. Closed loop stable iff $P = 0$, i.e. **all poles of $GH$ in the LHP**.

**Trap:** (A) ignores open-loop unstable poles.

**Also remember:** this is the "small gain" idea.""")

Q(FR, "gate-2023-13", "ct5-nyquist", [("GATE-2023", 13, 1)],
  "In the Nyquist plot of the open-loop transfer function $G(s)H(s) = \\dfrac{3s + 5}{s - 1}$ of a negative feedback loop, the infinite semi-circular arc of the Nyquist contour in the s-plane is mapped into a point at",
  ["$G(s)H(s) = \\infty$", "$G(s)H(s) = 0$", "$G(s)H(s) = 3$", "$G(s)H(s) = -5$"], "C",
  """**Idea:** On the infinite arc, $s \\to \\infty$.

**Steps:** $\\lim_{s\\to\\infty}\\dfrac{3s + 5}{s - 1} = $ **3**.

**Trap:** −5 is the value at $s = 0$.

**Also remember:** strictly proper $GH$ maps the arc to the origin; a proper one (equal degrees) to a constant.""", nature="NUMERICAL")

Q(FR, "gate-2009-17", "ct5-nyquist", [("GATE-2009", 17, 1)],
  "The polar plot of an open loop stable system, drawn for $\\omega$ from 0 to $\\infty$ moving clockwise, crosses the negative real axis at −1.42 (that is, it passes to the left of the point −1). The closed loop system is",
  ["always stable", "marginally stable", "unstable", "unstable with one pole on the RH s-plane"], "C",
  """**Idea:** Open-loop stable: $P = 0$. Crossing to the **left** of −1 means the full Nyquist plot encircles −1.

**Steps:** $N \\ne 0$ → $Z = N + P > 0$ → **unstable**. (Gain margin $= 1/1.42 < 1$, negative in dB.)

**Trap:** (D): the encirclement is double (the mirror half adds another), giving **two** RHP poles.

**Also remember:** marginal stability is when the plot passes exactly through −1.""", status="UNVERIFIED")
