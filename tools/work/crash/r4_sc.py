from r4_lib import Q
SA = ("signals-systems", "06-sampling-dtft")
ZT = ("signals-systems", "07-z-transform")
CC = ("control-systems", "06-compensators-controllers")
SS = ("control-systems", "07-state-space")

# ---------------- sampling and DTFT ----------------
Q(SA, "gate-2013-18", "sg6-sampling", [("GATE-2013", 18, 1)],
  "A band-limited signal with a maximum frequency of 5 kHz is to be sampled. According to the sampling theorem, the sampling frequency in kHz which is not valid is",
  ["5", "12", "15", "20"], "A",
  """**Idea:** Sampling theorem: $f_s \\ge 2f_{max}$.

**Steps:** $2\\times5 = 10$ kHz minimum. **5 kHz** is too low (aliasing).

**Trap:** Thinking $f_s = f_{max}$ is enough.

**Also remember:** in practice sample a bit above Nyquist (guard band) because real filters are not ideal.""")

Q(SA, "gate-2014-s3-10", "sg6-sampling", [("GATE-2014", "S3-Q10", 1)],
  "For the signal $f(t) = 3\\sin8\\pi t + 6\\sin12\\pi t + \\sin14\\pi t$, the minimum sampling frequency (in Hz) satisfying the Nyquist criterion is",
  ["7", "12", "14", "28"], "C",
  """**Idea:** Highest frequency decides the Nyquist rate.

**Steps:** $14\\pi t$ → $f = 7$ Hz. $f_s = 2\\times7 = $ **14 Hz**.

**Trap:** Using $\\omega = 14$ directly (28).

**Also remember:** $\\omega = 2\\pi f$.""", nature="NUMERICAL", typ="NAT", nat=(14, 14))

Q(SA, "apdcl-2023-64", "sg6-sampling", [("APDCL-2023", 64, 1.5)],
  "Consider the analog signal $x(t) = 3\\cos(50\\pi t) + 10\\sin(300\\pi t) - \\cos(100\\pi t)$. The Nyquist rate for the signal is",
  ["50 Hz", "100 Hz", "150 Hz", "300 Hz"], "D",
  """**Idea:** Nyquist rate $= 2f_{max}$.

**Steps:** Frequencies 25, 150, 50 Hz. $f_{max} = 150$ → **300 Hz**.

**Trap:** 150 Hz is $f_{max}$ itself.

**Also remember:** Nyquist **rate** = $2f_{max}$; Nyquist **interval** = $1/(2f_{max})$.""", nature="NUMERICAL")

Q(SA, "aegcl-2023-6", "sg6-sampling", [("AEGCL-2023", 6, 1.5)],
  "The Nyquist sampling rate for the signal $s(t) = \\sin(500\\pi t)\\sin(700\\pi t)$ is given by",
  ["400 Hz", "600 Hz", "1200 Hz", "1400 Hz"], "C",
  """**Idea:** A product of sines makes sum and difference frequencies.

**Steps:** 250 Hz × 350 Hz → components at 100 Hz and **600 Hz**. Nyquist rate $= 2\\times600 = $ **1200 Hz**.

**Trap:** Taking the larger input frequency (700 Hz).

**Also remember:** $\\sin A\\sin B = \\frac12[\\cos(A - B) - \\cos(A + B)]$.""", nature="NUMERICAL", status="UNVERIFIED")

Q(SA, "aegcl-2023-2", "sg6-dtft", [("AEGCL-2023", 2, 1.5)],
  "The discrete-time Fourier transform is periodic with period",
  ["2", "$2\\pi$", "$\\pi/2$", "$\\pi$"], "B",
  """**Idea:** $e^{-j\\omega n}$ is the same for $\\omega$ and $\\omega + 2\\pi$ (n integer).

**Steps:** So $X(e^{j\\omega})$ repeats every **$2\\pi$**.

**Trap:** The continuous-time Fourier transform is not periodic.

**Also remember:** all distinct frequencies of a discrete signal lie in $-\\pi < \\omega \\le \\pi$.""")

Q(SA, "apgcl-2023-13", "sg6-dtft", [("APGCL-2023", 13, 1.5)],
  "If $h[n] = \\{1, 1\\}$ (at $n = 0, 1$) is the impulse response of an LTI system, then the system's magnitude response varies with $\\omega$ as",
  ["cosine", "sine", "exponential", "ramp"], "A",
  """**Idea:** $H(e^{j\\omega}) = 1 + e^{-j\\omega}$.

**Steps:** $= e^{-j\\omega/2}\\cdot2\\cos(\\omega/2)$ → $|H| = 2|\\cos(\\omega/2)|$: a **cosine** shape (low-pass).

**Trap:** The phase is linear; the magnitude is the cosine.

**Also remember:** $\\{1, -1\\}$ gives $2|\\sin(\\omega/2)|$ (high-pass).""")

# ---------------- z-transform ----------------
Q(ZT, "aegcl-2023-5", "sg7-roc", [("AEGCL-2023", 5, 1.5)],
  "The region of convergence of the z-transform of the discrete-time signal $x[n] = 2^nu[n]$ will be",
  ["$|z| > 2$", "$|z| < 2$", "$|z| > 1/2$", "$|z| < 1/2$"], "A",
  """**Idea:** $a^nu[n] \\leftrightarrow \\dfrac{z}{z - a}$, ROC $|z| > |a|$ (right-sided).

**Steps:** $a = 2$ → **$|z| > 2$**. (Unit circle excluded → this signal has no DTFT; it grows.)

**Trap:** $|z| < 2$ is for the left-sided $-2^nu[-n-1]$.

**Also remember:** ROC never contains a pole.""")

Q(ZT, "apdcl-2023-62", "sg7-transform", [("APDCL-2023", 62, 1.5)],
  "The z-transform of the unit-step sequence $u[n]$ is",
  ["$\\dfrac{z}{z - 1}$", "$\\dfrac{z - 1}{z}$", "$\\dfrac{z}{z + 1}$", "$\\dfrac{1}{z}$"], "A",
  """**Idea:** $\\sum_{n=0}^{\\infty}z^{-n}$ is a geometric series.

**Steps:** $= \\dfrac{1}{1 - z^{-1}} = $ **$\\dfrac{z}{z - 1}$**, ROC $|z| > 1$.

**Trap:** $\\dfrac{z}{z + 1}$ is $(-1)^nu[n]$.

**Also remember:** $Z\\{\\delta[n]\\} = 1$.""", status="UNVERIFIED")

Q(ZT, "apgcl-2023-17", "sg7-transform", [("APGCL-2023", 17, 1.5)],
  "A signal $x[n]$ with z-transform $X(z) = 1 + 2z^{-1} + z^{-2}$ is passed through a system of impulse response $h[n] = \\delta[n - 4]$. Then $y[n]$ at $n = 3$ is",
  ["2", "0", "1", "−1"], "B",
  """**Idea:** $\\delta[n - 4]$ simply delays the signal by 4.

**Steps:** $x = \\{1, 2, 1\\}$ at $n = 0, 1, 2$ → $y = \\{1, 2, 1\\}$ at $n = 4, 5, 6$. At $n = 3$: **0**.

**Trap:** Delaying by 3 instead of 4.

**Also remember:** $z^{-k}$ ↔ delay by $k$ samples.""", nature="NUMERICAL")

Q(ZT, "apgcl-2023-18", "sg7-roc", [("APGCL-2023", 18, 1.5)],
  "Let $Z\\{x[n]\\} = X(z)$. Which of the following is a possible ROC of $X(z)$ if the system is anti-causal and stable?",
  ["$2 < |z| < 3$", "$|z| < 3$", "$|z| > 1$", "$|z| < 0.5$"], "B",
  """**Idea:** Anti-causal → ROC is the **inside** of a circle; stable → ROC contains the **unit circle**.

**Steps:** Only **$|z| < 3$** is an inside region that includes $|z| = 1$.

**Trap:** $|z| < 0.5$ is anti-causal but misses the unit circle (unstable).

**Also remember:** causal + stable → all poles inside the unit circle.""")

Q(ZT, "gate-2026-11", "sg7-roc", [("GATE-2026", 11, 1)],
  "Consider the infinite-length, discrete-time sequence $x[n] = 0.9^{|n|}$, where $n$ is an integer. The region of convergence of its Z-transform $X(z)$ is given by",
  ["$|z| > 0.9$", "$|z| < 0.9$", "$0.9 < |z| < 1/0.9$", "$|z| < 1/0.9$"], "C",
  """**Idea:** Two-sided signal = right-sided part + left-sided part; ROC is the overlap.

**Steps:** $0.9^nu[n]$ → $|z| > 0.9$. $0.9^{-n}$ for $n < 0$ → $|z| < 1/0.9$. Overlap: **$0.9 < |z| < 1.11$**.

**Trap:** Taking only one side.

**Also remember:** a two-sided ROC is a ring (annulus).""")

Q(ZT, "gate-2023-19", "sg7-roc", [("GATE-2023", 19, 1)],
  "The Z-transform of a discrete signal $x[n]$ is $X(z) = \\dfrac{4z}{(z - \\frac15)(z - \\frac23)(z - 3)}$ with ROC = R. Which one of the following statements is true?",
  ["The DTFT of $x[n]$ converges if R is $|z| > 3$", "The DTFT of $x[n]$ converges if R is $\\frac23 < |z| < 3$", "The DTFT of $x[n]$ converges if R is $\\frac15 < |z| < \\frac23$", "The DTFT of $x[n]$ does not converge for any ROC"], "B",
  """**Idea:** DTFT exists iff the ROC contains the **unit circle**.

**Steps:** Only the ring **$\\frac23 < |z| < 3$** contains $|z| = 1$.

**Trap:** $|z| > 3$ (causal) is outside the unit circle.

**Also remember:** possible ROCs are the regions between consecutive pole radii.""", status="UNVERIFIED")

Q(ZT, "gate-2024-16", "sg7-roc", [("GATE-2024", 16, 1)],
  "If $u(t)$ is the unit step function, then the region of convergence (ROC) of the Laplace transform of the signal $x(t) = e^{t^2}[u(t - 1) - u(t - 10)]$ is",
  ["$-\\infty < \\text{Re}(s) < \\infty$", "$\\text{Re}(s) > 10$", "$\\text{Re}(s) < 1$", "$1 < \\text{Re}(s) < 10$"], "A",
  """**Idea:** A **finite-duration**, bounded signal has a transform that converges everywhere.

**Steps:** $x(t)$ is non-zero only for $1 < t < 10$ (bounded there) → ROC = **entire s-plane**.

**Trap:** $e^{t^2}$ grows fast, but only over a finite window.

**Also remember:** same for finite-length sequences in $z$ (except possibly $z = 0$ or $\\infty$).""", status="UNVERIFIED")

# ---------------- compensators and controllers ----------------
Q(CC, "aegcl-2023-53", "ct6-lead-lag", [("AEGCL-2023", 53, 1.5)],
  "The transfer function $\\dfrac{1 + 0.5s}{1 + s}$ represents a",
  ["lag network", "lead network", "proportional controller", "lead-lag controller"], "A",
  """**Idea:** Compare zero and pole: the one nearer the origin dominates at low frequency.

**Steps:** Zero at $-2$, pole at $-1$ → **pole nearer the origin** → phase lag → **lag network**.

**Trap:** Reading only the numerator.

**Also remember:** lead: $\\dfrac{1 + aTs}{1 + Ts}$ with $a > 1$ (zero nearer origin).""")

Q(CC, "apgcl-2023-61", "ct6-lead-lag", [("APGCL-2023", 61, 1.5), ("APDCL-2023", 93, 1.5)],
  "The transfer functions of two compensators are $C_1 = \\dfrac{10(s + 1)}{s + 10}$ and $C_2 = \\dfrac{s + 10}{10(s + 1)}$. Which one of the following statements is correct?",
  ["$C_1$ is a lead compensator and $C_2$ is a lag compensator", "$C_1$ is a lag compensator and $C_2$ is a lead compensator", "Both $C_1$ and $C_2$ are lead compensators", "Both $C_1$ and $C_2$ are lag compensators"], "A",
  """**Idea:** Lead: zero closer to origin than the pole.

**Steps:** $C_1$: zero $-1$, pole $-10$ → **lead**. $C_2$: pole $-1$, zero $-10$ → **lag**.

**Trap:** Ignoring that the gain factor (10) does not decide lead/lag.

**Also remember:** a lead network is a high-pass; a lag network is a low-pass.""")

Q(CC, "gate-2003-22", "ct6-lead-lag", [("GATE-2003", 22, 1)],
  "A lead compensator used for a closed loop controller has the transfer function $K\\dfrac{1 + s/a}{1 + s/b}$. For such a lead compensator",
  ["$a < b$", "$b < a$", "$a > Kb$", "$a < Kb$"], "A",
  """**Idea:** Zero at $-a$, pole at $-b$; lead needs the zero nearer the origin.

**Steps:** **$a < b$**.

**Trap:** The gain K does not enter the lead/lag test.

**Also remember:** maximum lead $\\phi_m = \\sin^{-1}\\dfrac{b - a}{b + a}$ at $\\omega_m = \\sqrt{ab}$.""")

Q(CC, "gate-1998-1-14", "ct6-lead-lag", [("GATE-1998", "1.14", 1)],
  "The phase lead compensation is used to",
  ["increase rise time and decrease overshoot", "decrease both rise time and overshoot", "increase both rise time and overshoot", "decrease rise time and increase overshoot"], "B",
  """**Idea:** Lead adds phase near crossover (more PM) and raises bandwidth.

**Steps:** More bandwidth → **faster** (smaller rise time); more phase margin → **less overshoot**. **(B)**.

**Trap:** Lag compensation is the one that slows the response.

**Also remember:** lead improves transient response; lag improves steady-state error.""")

Q(CC, "apdcl-2023-94", "ct6-pid", [("APDCL-2023", 94, 1.5)],
  "A derivative controller in the system",
  ["decreases the damping as well as the settling time", "decreases the damping but increases the settling time", "increases the damping but decreases the settling time", "increases the damping as well as the settling time"], "C",
  """**Idea:** D-action adds a zero; it reacts to the rate of change of error (anticipates).

**Steps:** **More damping** (less overshoot) and **shorter settling time**.

**Trap:** Derivative action does not change steady-state error (type unchanged).

**Also remember:** D amplifies high-frequency noise.""")

Q(CC, "gate-2023-14", "ct6-pid", [("GATE-2023", 14, 1)],
  "Consider a unity-gain negative feedback system consisting of the plant $G(s) = \\dfrac{1}{s - 1}$ and a proportional-integral controller. Let the proportional gain and integral gain be 3 and 1, respectively. For a unit step reference input, the final values of the controller output and the plant output, respectively, are",
  ["1, 1", "−1, 1", "1, 0", "0, 1"], "B",
  """**Idea:** Closed loop: $s^2 + 2s + 1 = 0$ → stable; the integrator forces zero error.

**Steps:** Plant output → **1** (zero steady-state error). Plant at DC: $y = u/(0 - 1) = -u$ → $u = $ **−1**.

**Trap:** Assuming the controller output equals the reference.

**Also remember:** an integral term removes step error for any stable loop.""", status="UNVERIFIED")

# ---------------- state space ----------------
Q(SS, "gate-2014-s2-18", "ct7-solution", [("GATE-2014", "S2-Q18", 1)],
  "The state transition matrix for the system $\\dot x = \\begin{bmatrix}1 & 0\\\\ 1 & 1\\end{bmatrix}x + \\begin{bmatrix}1\\\\1\\end{bmatrix}u$ is",
  ["$\\begin{bmatrix}e^t & 0\\\\ e^t & e^t\\end{bmatrix}$", "$\\begin{bmatrix}e^t & 0\\\\ t^2e^t & e^t\\end{bmatrix}$", "$\\begin{bmatrix}e^t & 0\\\\ te^t & e^t\\end{bmatrix}$", "$\\begin{bmatrix}e^t & te^t\\\\ 0 & e^t\\end{bmatrix}$"], "C",
  """**Idea:** $\\Phi(t) = \\mathcal L^{-1}[(sI - A)^{-1}]$.

**Steps:** $(sI - A)^{-1} = \\begin{bmatrix}\\frac1{s-1} & 0\\\\ \\frac1{(s-1)^2} & \\frac1{s-1}\\end{bmatrix}$ → **$\\begin{bmatrix}e^t & 0\\\\ te^t & e^t\\end{bmatrix}$**.

**Trap:** (D) is the transpose (for $A^T$).

**Also remember:** check $\\Phi(0) = I$.""", status="UNVERIFIED")

Q(SS, "gate-2001-1-15", "ct7-solution", [("GATE-2001", "1.15", 1)],
  "Given the homogeneous state-space equation $\\dot x = \\begin{bmatrix}-3 & 1\\\\ 0 & -2\\end{bmatrix}x$, the steady state value $x_{ss} = \\lim_{t\\to\\infty}x(t)$, given the initial state $x(0) = [10\\ \\ -10]^T$, is",
  ["$\\begin{bmatrix}0\\\\0\\end{bmatrix}$", "$\\begin{bmatrix}-3\\\\-2\\end{bmatrix}$", "$\\begin{bmatrix}-10\\\\10\\end{bmatrix}$", "$\\begin{bmatrix}\\infty\\\\\\infty\\end{bmatrix}$"], "A",
  """**Idea:** Eigenvalues of a triangular A are its diagonal entries.

**Steps:** $-3$ and $-2$: both negative → every mode decays → **$x \\to 0$**.

**Trap:** The initial value does not matter for a stable free system.

**Also remember:** eigenvalues of A = poles of the system.""", status="UNVERIFIED")
