from r2_lib import Q
TR = ("electric-circuits", "05-transients")
FS = ("signals-systems", "03-fourier-series")
FT = ("signals-systems", "04-fourier-transform")
RH = ("control-systems", "03-stability-routh")
RL = ("control-systems", "04-root-locus")
BR = ("measurements", "02-bridges-potentiometers")
CB = ("analog-digital", "02-combinational-circuits")
CH = ("power-electronics", "04-dc-dc-converters")
IV = ("power-electronics", "05-inverters")
TV = ("electromagnetic-fields", "04-time-varying-fields")

# ---------------- transients ----------------
Q(TR, "gate-2000-1-2", "ec5-initial-final", [("GATE-2000", "1.2", 1)],
  "A voltage waveform $v(t) = 12t^2$ is applied across a 1 H inductor for $t \\ge 0$, with initial current through it being zero. The current through the inductor for $t \\ge 0$ is given by",
  ["$12t$", "$24t$", "$12t^3$", "$4t^3$"], "D",
  """**Idea:** For an inductor $i = \\dfrac1L\\int_0^t v\\,dt + i(0)$.

**Steps:** $i = \\int_0^t 12t^2\\,dt = 4t^3$ A. **$4t^3$**.

**Trap:** $24t$ is the derivative, which is the capacitor relation.

**Also remember:** $v = L\\,di/dt$ ⇔ $i = \\frac1L\\int v\\,dt$.""", nature="NUMERICAL", asked=["UTO 2025 Q21 (same question)"])

Q(TR, "gate-2001-1-3", "ec5-initial-final", [("GATE-2001", "1.3", 1)],
  "A unit step voltage is applied at $t = 0$ to a series RL circuit with zero initial conditions.",
  ["It is possible for the current to be oscillatory.", "The voltage across the resistor at $t = 0^+$ is zero.",
   "The energy stored in the inductor in the steady state is zero.", "The resistor current eventually falls to zero."], "B",
  """**Idea:** An inductor's current cannot jump; at $t = 0^+$ it is an **open circuit**.

**Steps:** $i(0^+) = i(0^-) = 0$, so $v_R(0^+) = 0$ (all the step appears across $L$). **(B)**.

**Trap:** (A) needs both L and C; (C) and (D) are false: in steady state $i = 1/R$ and the inductor stores $\\frac12Li^2 > 0$.

**Also remember:** $i(t) = \\frac1R(1 - e^{-Rt/L})$.""")

Q(TR, "gate-2005-4", "ec5-initial-final", [("GATE-2005", 4, 1)],
  "A 20 V source is connected through a switch and a 10 Ω series resistor to a parallel combination of a 10 Ω resistor and a 20 µF capacitor. The initial capacitor voltage is zero. The switch is closed at $t = 0$. The final steady-state voltage across the capacitor is",
  ["20 V", "10 V", "5 V", "0 V"], "B",
  """**Idea:** In DC steady state a capacitor is an **open circuit**.

**Steps:** With C open, the two 10 Ω resistors form a divider: $v_C = 20\\times\\dfrac{10}{10 + 10} = $ **10 V**.

**Trap:** 20 V forgets the parallel 10 Ω; 0 V is the value at $t = 0^+$.

**Also remember:** time constant $= C\\times(10 \\parallel 10) = 20\\ \\mu\\text{F}\\times5\\ \\Omega = 100\\ \\mu$s.""", status="UNVERIFIED")

Q(TR, "gate-2019-12", "ec5-sinusoidal", [("GATE-2019", 12, 1)],
  "A series circuit with $R = 3.77\\ \\Omega$ and $L = 10$ mH is switched at $t = 0$ onto $v(t) = 150\\sin(377t + \\theta)$. The value of $\\theta$ in degrees which will give the maximum value of DC offset of the current at the time of switching is",
  ["60", "−45", "90", "−30"], "B",
  """**Idea:** DC offset $\\propto \\sin(\\theta - \\phi)$ where $\\phi = \\tan^{-1}(\\omega L/R)$. Maximum when $\\theta - \\phi = \\pm90^\\circ$.

**Steps:** $\\omega L = 377\\times0.01 = 3.77 = R$, so $\\phi = 45^\\circ$. $\\theta = 45 - 90 = $ **−45°** (or 135°).

**Trap:** $\\theta = 45^\\circ$ gives **zero** offset.

**Also remember:** the maximum first peak is nearly twice the AC peak (doubling effect).""", nature="NUMERICAL")

# ---------------- Fourier series ----------------
Q(FS, "aegcl-2023-3", "sg3-symmetry", [("AEGCL-2023", 3, 1.5)],
  "The Fourier series of a real periodic function has only P: cosine terms if it is even; Q: sine terms if it is even; R: cosine terms if it is odd; S: sine terms if it is odd. Which of the above are correct?",
  ["P and S", "P and R", "Q and S", "Q and R"], "A",
  """**Idea:** cos is even, sin is odd; an even function is built only from even pieces.

**Steps:** Even → $a_0$ and cosines (P). Odd → sines only (S). **P and S.**

**Trap:** Mixing up which basic function is even.

**Also remember:** half-wave symmetry → only odd harmonics.""")

Q(FS, "apdcl-2023-63", "sg3-symmetry", [("APDCL-2023", 63, 1.5)],
  "The trigonometric Fourier series of an even function of time does not have",
  ["d.c. term", "cosine term", "sine term", "odd harmonic term"], "C",
  """**Idea:** $b_n = \\frac2T\\int x(t)\\sin n\\omega_0t\\,dt$; the integrand is even × odd = odd, so it integrates to zero.

**Steps:** All $b_n = 0$: no **sine terms**.

**Trap:** An even function can have a DC term and odd harmonics.

**Also remember:** odd function → $a_0 = a_n = 0$.""", asked=["GATE 2016 S2 Q10 (odd function: sine terms only)"])

Q(FS, "gate-2010-3", "sg3-periodicity", [("GATE-2010", 3, 1)],
  "The period of the signal $x(t) = 8\\sin\\left(0.8\\pi t + \\dfrac\\pi4\\right)$ is",
  ["$0.4\\pi$ s", "$0.8\\pi$ s", "1.25 s", "2.5 s"], "D",
  """**Idea:** $T = 2\\pi/\\omega$.

**Steps:** $\\omega = 0.8\\pi$; $T = 2\\pi/(0.8\\pi) = $ **2.5 s**.

**Trap:** 1.25 s uses $\\pi/\\omega$.

**Also remember:** a phase shift does not change the period.""", nature="NUMERICAL", status="UNVERIFIED")

Q(FS, "gate-2013-17", "sg3-periodicity", [("GATE-2013", 17, 1)],
  "For a periodic signal $v(t) = 30\\sin100t + 10\\cos300t + 6\\sin(500t + \\pi/4)$, the fundamental frequency in rad/s is",
  ["100", "300", "500", "1500"], "A",
  """**Idea:** The fundamental is the HCF (GCD) of the component frequencies.

**Steps:** GCD(100, 300, 500) = **100 rad/s**; the others are its 3rd and 5th harmonics.

**Trap:** 1500 is the LCM.

**Also remember:** fundamental period $= 2\\pi/100$ s.""", nature="NUMERICAL")

Q(FS, "gate-2014-s1-10", "sg3-series", [("GATE-2014", "S1-Q10", 1)],
  "For a periodic square wave, which one of the following statements is TRUE?",
  ["The Fourier series coefficients do not exist.", "The Fourier series coefficients exist but the reconstruction converges at no point.",
   "The Fourier series coefficients exist and the reconstruction converges at most points.", "The Fourier series coefficients exist and the reconstruction converges at every point."], "C",
  """**Idea:** Dirichlet conditions: a square wave is absolutely integrable with finite discontinuities, so its coefficients exist.

**Steps:** The series converges to $x(t)$ wherever $x$ is continuous, and to the **average of the left and right values** at the jumps. So it converges at **most points**, not at the jumps.

**Trap:** "Every point" ignores the jumps (and the Gibbs overshoot near them).

**Also remember:** the Gibbs overshoot is about 9 % of the jump and does not shrink with more terms.""")

# ---------------- Fourier transform ----------------
Q(FT, "gate-2014-s3-5", "sg4-properties", [("GATE-2014", "S3-Q5", 1)],
  "A function $f(t)$ is $+\\tfrac12$ for $0 < t < T/2$ and $-\\tfrac12$ for $-T/2 < t < 0$ (zero elsewhere). The Fourier transform $F(\\omega)$ of $f(t)$ is",
  ["real and even function of ω", "real and odd function of ω", "imaginary and odd function of ω", "imaginary and even function of ω"], "C",
  """**Idea:** Symmetry carries over: real + even ↔ real + even; real + odd ↔ **imaginary + odd**.

**Steps:** $f(-t) = -f(t)$ and $f$ is real → $F(\\omega)$ is **imaginary and odd**.

**Trap:** Thinking odd in time gives "real and odd".

**Also remember:** $F(\\omega) = -2j\\int_0^\\infty f(t)\\sin\\omega t\\,dt$ for an odd real $f$.""")

Q(FT, "gate-2014-s3-9", "sg4-properties", [("GATE-2014", "S3-Q9", 1)],
  "A signal is $x(t) = 1$ for $|t| < 1$ and $0$ for $|t| > 1$. The Fourier transform of the convolved signal $y(t) = x(2t) * x(t/2)$ is",
  ["$\\dfrac{4}{\\omega^2}\\sin\\left(\\dfrac\\omega2\\right)\\sin(2\\omega)$", "$\\dfrac{4}{\\omega^2}\\sin\\left(\\dfrac\\omega2\\right)$",
   "$\\dfrac{4}{\\omega^2}\\sin(2\\omega)$", "$\\dfrac{4}{\\omega^2}\\sin^2\\omega$"], "A",
  """**Idea:** $X(\\omega) = \\dfrac{2\\sin\\omega}{\\omega}$; scaling $x(at) \\leftrightarrow \\frac1{|a|}X(\\omega/a)$; convolution → product.

**Steps:** $x(2t) \\leftrightarrow \\frac12X(\\omega/2) = \\dfrac{2\\sin(\\omega/2)}{\\omega}$. $x(t/2) \\leftrightarrow 2X(2\\omega) = \\dfrac{2\\sin2\\omega}{\\omega}$. Product: **$\\dfrac{4}{\\omega^2}\\sin\\dfrac\\omega2\\sin2\\omega$**.

**Trap:** Forgetting the $1/|a|$ factor.

**Also remember:** compressing in time widens the spectrum.""", nature="NUMERICAL", diff=2)

Q(FT, "gate-2023-18", "sg4-transform", [("GATE-2023", 18, 1)],
  "The Fourier transform $X(\\omega)$ of the signal $x(t)$ is $X(\\omega) = 1$ for $|\\omega| < W_0$ and $0$ for $|\\omega| > W_0$. Which one of the following statements is true?",
  ["$x(t)$ tends to be an impulse as $W_0 \\to \\infty$.", "$x(0)$ decreases as $W_0$ increases.",
   "At $t = \\dfrac{\\pi}{2W_0}$, $x(t) = -\\dfrac1\\pi$", "At $t = \\dfrac{\\pi}{2W_0}$, $x(t) = \\dfrac1\\pi$"], "A",
  """**Idea:** $x(t) = \\dfrac{\\sin W_0t}{\\pi t}$ (the sinc pulse).

**Steps:** $x(0) = W_0/\\pi$ grows with $W_0$ (B false). At $t = \\pi/2W_0$: $x = \\dfrac{1}{\\pi\\cdot\\pi/2W_0} = \\dfrac{2W_0}{\\pi^2}$ (C, D false). As $W_0 \\to \\infty$ the spectrum becomes flat (=1 everywhere), which is the transform of $\\delta(t)$: **(A)**.

**Trap:** Option D looks right only if you forget the $W_0$.

**Also remember:** a wider spectrum ↔ a narrower pulse.""", diff=2)

Q(FT, "apdcl-2023-58", "sg4-transform", [("APDCL-2023", 58, 1.5)],
  "Let $f(t)$ be a continuous-time signal and $F(\\omega) = \\int f(t)e^{-j\\omega t}dt$ its Fourier transform. Let $g(t) = \\int F(u)e^{-jut}du$. The relationship between $f(t)$ and $g(t)$ is",
  ["$g(t)$ would always be proportional to $f(t)$", "$g(t)$ would be proportional to $f(t)$ if $f(t)$ is an even function",
   "$g(t)$ would be proportional to $f(t)$ if $f(t)$ is a sinusoidal function", "$g(t)$ would never be proportional to $f(t)$"], "B",
  """**Idea:** The inverse transform has $e^{+jut}$; here the sign is $e^{-jut}$.

**Steps:** $g(t) = \\int F(u)e^{ju(-t)}du = 2\\pi f(-t)$. This equals $2\\pi f(t)$ only when $f$ is **even**.

**Trap:** Treating $g$ as the inverse transform (option A).

**Also remember:** this is the **duality** property: transforming twice gives $2\\pi f(-t)$.""", diff=2)

Q(FT, "gate-2019-6", "sg4-filters", [("GATE-2019", 6, 1)],
  "A system transfer function is $H(s) = \\dfrac{a_1s^2 + b_1s + c_1}{a_2s^2 + b_2s + c_2}$. If $a_1 = b_1 = 0$ and all other coefficients are positive, the transfer function represents a",
  ["low pass filter", "high pass filter", "band pass filter", "notch filter"], "A",
  """**Idea:** Check $|H|$ at $\\omega = 0$ and $\\omega \\to \\infty$.

**Steps:** $H = \\dfrac{c_1}{a_2s^2 + b_2s + c_2}$: at DC $= c_1/c_2$ (finite), at high frequency → 0. **Low pass.**

**Trap:** Numerator $s^2$ would make high pass; $s$ alone band pass.

**Also remember:** numerator $s^2 + \\omega_0^2$ → notch.""")

# ---------------- Routh ----------------
Q(RH, "apgcl-2023-56", "ct3-routh", [("APGCL-2023", 56, 1.5)],
  "The range of $K$ for which all the roots of the equation $s^3 + 3s^2 + 2s + K = 0$ are in the left half of the complex $s$-plane is",
  ["$0 < K < 6$", "$0 < K < 16$", "$6 < K < 36$", "$6 < K < 16$"], "A",
  """**Idea:** Cubic $s^3 + a s^2 + b s + c$: stable iff all positive and $ab > c$.

**Steps:** $3\\times2 = 6 > K$ and $K > 0$: **$0 < K < 6$**.

**Trap:** Forgetting $K > 0$.

**Also remember:** at $K = 6$ the roots are $\\pm j\\sqrt2$ (oscillation at $\\sqrt2$ rad/s).""", nature="NUMERICAL")

Q(RH, "aegcl-2023-49", "ct3-routh", [("AEGCL-2023", 49, 1.5)],
  "The open-loop transfer function of a unity feedback control system is $G(s) = \\dfrac{K}{s(s^2 + 6s + 6)}$, and the system is unstable for",
  ["$0 < K < 36$", "$K > 36$", "$K < 36$", "$K = 36$"], "B",
  """**Idea:** Characteristic equation $s^3 + 6s^2 + 6s + K = 0$.

**Steps:** Stable for $6\\times6 > K$, i.e. $0 < K < 36$. Unstable for **$K > 36$** (at 36 it oscillates).

**Trap:** $K = 36$ is marginal, not unstable in the usual sense.

**Also remember:** frequency at $K = 36$: $\\omega^2 = 6$.""", nature="NUMERICAL")

Q(RH, "apgcl-2023-53", "ct3-routh", [("APGCL-2023", 53, 1.5)],
  "The loop gain of a closed-loop system is $GH = \\dfrac{K}{s(s + 2)(s + 4)}$. The value of $K$ for which the system just becomes unstable is",
  ["6", "8", "48", "96"], "C",
  """**Idea:** $s(s + 2)(s + 4) + K = s^3 + 6s^2 + 8s + K$.

**Steps:** Marginal when $6\\times8 = K$: **$K = 48$**; then $\\omega = \\sqrt8$ rad/s.

**Trap:** 8 is just the coefficient of $s$.

**Also remember:** gain margin at $K$ = 48/K.""", nature="NUMERICAL")

Q(RH, "gate-2017-1-11", "ct3-routh", [("GATE-2017_1", 11, 1)],
  "A closed loop system has the characteristic equation given by $s^3 + Ks^2 + (K + 2)s + 3 = 0$. For this system to be stable, which one of the following conditions should be satisfied?",
  ["$0 < K < 0.5$", "$0.5 < K < 1$", "$0 < K < 1$", "$K > 1$"], "D",
  """**Idea:** Cubic rule: $K(K + 2) > 3$ with all coefficients positive.

**Steps:** $K^2 + 2K - 3 > 0$ → $(K + 3)(K - 1) > 0$ → **$K > 1$**.

**Trap:** Solving the equality and picking the wrong side.

**Also remember:** check $K > 0$ as well (coefficient of $s^2$).""", nature="NUMERICAL")

Q(RH, "gate-2019-15", "ct3-routh", [("GATE-2019", 15, 1)],
  "The characteristic equation of a linear time-invariant (LTI) system is given by $\\Delta(s) = s^4 + 3s^3 + 3s^2 + s + k = 0$. The system is BIBO stable if",
  ["$0 < k < \\dfrac89$", "$k > 3$", "$0 < k < 3$", "$k > \\dfrac89$"], "A",
  """**Idea:** Routh array.

**Steps:** Rows: $s^4$: 1, 3, $k$; $s^3$: 3, 1; $s^2$: $\\frac{9 - 1}{3} = \\frac83$, $k$; $s^1$: $\\dfrac{\\frac83\\cdot1 - 3k}{8/3} = 1 - \\dfrac{9k}{8}$; $s^0$: $k$. Need $1 - 9k/8 > 0$ and $k > 0$: **$0 < k < 8/9$**.

**Trap:** Using the cubic shortcut on a quartic.

**Also remember:** at $k = 8/9$ the auxiliary equation $\\frac83s^2 + \\frac89 = 0$ gives $s = \\pm j/\\sqrt3$.""", nature="NUMERICAL", status="UNVERIFIED", diff=2)

Q(RH, "gate-2014-s1-17", "ct3-routh", [("GATE-2014", "S1-Q17", 1)],
  "In the formation of Routh-Hurwitz array for a polynomial, all the elements of a row have zero values. This premature termination of the array indicates the presence of",
  ["only one root at the origin", "imaginary roots", "only positive real roots", "only negative real roots"], "B",
  """**Idea:** A row of zeros means the polynomial has a factor (the auxiliary polynomial) whose roots are **symmetric about the origin**.

**Steps:** Such pairs are $\\pm j\\omega$, $\\pm\\sigma$ or quadruplets. The standard answer: **imaginary roots** (the usual case, giving sustained oscillation).

**Trap:** A single root at the origin shows up as a zero last coefficient, not a zero row.

**Also remember:** replace the zero row with the derivative of the auxiliary polynomial and continue.""")

Q(RH, "aephe-2024-35", "ct3-routh", [("AEPHE-2024", 35, 1)],
  "The characteristic equation of a system is given by $3s^4 + 10s^3 + 5s^2 + 2 = 0$. This system is",
  ["unstable", "marginally stable", "stable", "conditionally stable"], "A",
  """**Idea:** Necessary condition: every coefficient present and of the same sign.

**Steps:** The $s^1$ term is **missing**, so not all roots can be in the left half: **unstable** (a Routh array would show 2 sign changes).

**Trap:** All present coefficients are positive, but that is not enough.

**Also remember:** a missing term or a sign change is enough to say "not stable" without the array.""")

Q(RH, "apgcl-2023-57", "ct3-routh", [("APGCL-2023", 57, 1.5)],
  "A unity feedback system has forward transfer function $\\dfrac{K(s + 1)}{s^3 + as^2 + 2s + 1}$. The system oscillates at 2 rad/s when",
  ["$K = 2$ and $a = 0.75$", "$K = 3$ and $a = 0.75$", "$K = 4$ and $a = 0.5$", "$K = 2$ and $a = 0.5$"], "A",
  """**Idea:** Closed loop: $s^3 + as^2 + (2 + K)s + (1 + K) = 0$. Sustained oscillation: the $s^1$ row is zero and $\\omega^2 = (2 + K)$ from the $s^3$ and $s^1$ coefficients.

**Steps:** $\\omega = 2$ → $2 + K = 4$ → $K = 2$. Zero row: $a(2 + K) = 1 + K$ → $4a = 3$ → $a = 0.75$. **K = 2, a = 0.75.**

**Trap:** Using the open-loop denominator alone.

**Also remember:** for $s^3 + As^2 + Bs + C$ at the margin, $\\omega = \\sqrt B = \\sqrt{C/A}$.""", nature="NUMERICAL", diff=2, asked=["GATE 2008 (same question)"])

# ---------------- root locus ----------------
Q(RL, "aegcl-2023-50", "ct4-rules", [("AEGCL-2023", 50, 1.5)],
  "A control system has the open-loop transfer function $GH(s) = \\dfrac{K}{s(s + 3)(s + 4)}$. The root loci intersect the imaginary axis at",
  ["0 and $j\\sqrt{12}$", "0 and $-j\\sqrt{12}$", "$j\\sqrt{12}$ and $-j\\sqrt{12}$", "$j12$ and $-j12$"], "C",
  """**Idea:** Crossing = marginal stability from Routh.

**Steps:** $s^3 + 7s^2 + 12s + K$: marginal at $K = 84$; $\\omega^2 = 12$ → **$\\pm j\\sqrt{12}$**.

**Trap:** The branch starting at 0 moves left, so 0 is not a crossing for $K > 0$.

**Also remember:** the root locus is symmetric about the real axis, so crossings come in ± pairs.""", nature="NUMERICAL")

Q(RL, "apdcl-2023-87", "ct4-rules", [("APDCL-2023", 87, 1.5)],
  "The open-loop transfer function of a feedback control system is $G(s)H(s) = \\dfrac{K}{s(s + 6)^2}$. The breakaway point on the root locus is",
  ["$-2$", "$-6$", "$-4$", "$-12$"], "A",
  """**Idea:** Breakaway: $dK/ds = 0$ with $K = -s(s + 6)^2$.

**Steps:** $\\dfrac{d}{ds}[s(s + 6)^2] = (s + 6)^2 + 2s(s + 6) = (s + 6)(3s + 6) = 0$ → $s = -2$ (or $-6$, the double pole). The breakaway between 0 and −6 is **$s = -2$**.

**Trap:** $-3$ (the midpoint) is right only for two simple poles.

**Also remember:** a breakaway point must lie on a real-axis part of the locus.""", nature="NUMERICAL", status="UNVERIFIED")

Q(RL, "apgcl-2023-58", "ct4-rules", [("APGCL-2023", 58, 1.5)],
  "The root locus of the feedback control system having the characteristic equation $s^2 + 6Ks + 2s + 5 = 0$, where $K > 0$, enters into the real axis at",
  ["$s = -1$", "$s = -\\sqrt5$", "$s = -5$", "$s = \\sqrt5$"], "B",
  """**Idea:** Rewrite as $1 + K\\dfrac{6s}{s^2 + 2s + 5} = 0$: poles $-1 \\pm j2$, zero at 0. Break-in from $dK/ds = 0$.

**Steps:** $K = -\\dfrac{s^2 + 2s + 5}{6s}$; $\\dfrac{dK}{ds} = 0$ → $s^2 - 5 = 0$ → $s = \\pm\\sqrt5$. On the locus (left of the zero): **$-\\sqrt5$**.

**Trap:** $+\\sqrt5$ is not on the locus.

**Also remember:** with complex poles and one zero, the locus is a circle centred at the zero, radius $\\sqrt5$.""", nature="NUMERICAL", diff=2)

# ---------------- bridges ----------------
Q(BR, "gate-2012-13", "me2-ac-bridges", [("GATE-2012", 13, 1)],
  "The bridge method commonly used for finding mutual inductance is",
  ["Heaviside Campbell bridge", "Schering bridge", "De Sauty bridge", "Wien bridge"], "A",
  """**Idea:** Learn the "which bridge measures what" list.

**Steps:** Mutual inductance → **Heaviside–Campbell** (also Campbell's bridge). Schering, De Sauty → capacitance; Wien → frequency.

**Trap:** Maxwell's bridge measures self inductance.

**Also remember:** Hay's bridge → high-Q inductors; Anderson → precise inductance.""")

Q(BR, "gate-2021-12", "me2-ac-bridges", [("GATE-2021", 12, 1)],
  "Inductance is measured by",
  ["Schering bridge", "Maxwell bridge", "Kelvin bridge", "Wien bridge"], "B",
  """**Idea:** Maxwell's inductance (or inductance–capacitance) bridge.

**Steps:** **Maxwell bridge**. Schering → capacitance; Kelvin → low resistance; Wien → frequency.

**Trap:** Kelvin's double bridge is for resistance.

**Also remember:** Maxwell's L-C bridge suits medium-Q coils (1 < Q < 10).""")

Q(BR, "aegcl-2023-56", "me2-ac-bridges", [("AEGCL-2023", 56, 1.5)],
  "The bridge used for measurement of capacitance is",
  ["Wheatstone bridge", "Wien's bridge", "Hay's bridge", "Schering bridge"], "D",
  """**Idea:** Capacitance and its loss angle → Schering.

**Steps:** **Schering bridge.**

**Trap:** Wien's bridge does involve capacitors but is mainly for frequency.

**Also remember:** Schering bridge also gives tan δ (dissipation factor) of insulation.""", asked=["APDCL 2023 Q100 (Schering bridge → testing capacitors)"])

Q(BR, "forest-2025-19", "me2-ac-bridges", [("FOREST-2025", 19, 1)],
  "Which of the following bridges is generally used for the measurement of frequency and also capacitance?",
  ["Hay's bridge", "Wien's bridge", "Owen's bridge", "Schering bridge"], "B",
  """**Idea:** The Wien bridge's balance depends on frequency.

**Steps:** **Wien's bridge** ($f = \\frac{1}{2\\pi\\sqrt{R_1R_2C_1C_2}}$); with known frequency it can find a capacitance.

**Trap:** Schering does capacitance but not frequency.

**Also remember:** the same network is the feedback path of the Wien-bridge oscillator.""", asked=["JM APGCL 2023 Q72 (frequency → Wien's bridge)"])

Q(BR, "apdcl-2023-1", "me2-potentiometer", [("APDCL-2023", 1, 1.5)],
  "In d.c. potentiometer measurements, a second reading is often taken after reversing the polarities of the d.c. supply and the unknown voltage source, and the average of the 2 readings is taken. This is done to eliminate the effects of",
  ["ripples in the d.c. supply", "stray magnetic fields", "stray thermal e.m.f.s", "erroneous standardization"], "C",
  """**Idea:** Thermocouple emfs at junctions of different metals do not reverse when the supply is reversed.

**Steps:** Reversing and averaging cancels the **stray thermal emfs**.

**Trap:** Standardization errors are removed by re-standardizing against the standard cell.

**Also remember:** potentiometer = null method, draws no current from the unknown at balance.""")

Q(BR, "gate-2004-24", "me2-potentiometer", [("GATE-2004", 24, 1), ("APGCL-2023", 68, 1.5)],
  "A dc potentiometer is designed to measure up to about 2 V with a slide wire of 800 mm. A standard cell of emf 1.18 V obtains balance at 600 mm. A test cell is seen to obtain balance at 680 mm. The emf of the test cell is",
  ["1.00 V", "1.34 V", "1.50 V", "1.70 V"], "B",
  """**Idea:** At balance, emf ∝ balancing length.

**Steps:** $E = 1.18\\times\\dfrac{680}{600} = 1.18\\times1.133 = $ **1.34 V**.

**Trap:** The 2 V range and wire length do not enter.

**Also remember:** volts per mm $= 1.18/600 = 1.97$ mV/mm.""", nature="NUMERICAL")

Q(BR, "aephe-2024-23", "me2-dc-bridges", [("AEPHE-2024", 23, 1)],
  "A Wheatstone bridge is balanced with all the four resistances equal to 1 kΩ each. The bridge supply voltage is 100 V. The value of one of the resistances is changed to 1010 Ω. The output voltage is measured with a voltage-measuring device of infinite resistance. The bridge sensitivity is",
  ["10 V/Ω", "2.5 mV/Ω", "25 mV/Ω", "None of these"], "C",
  """**Idea:** For an equal-arm bridge, $\\Delta V \\approx \\dfrac{E}{4}\\dfrac{\\Delta R}{R}$.

**Steps:** $\\Delta V = \\dfrac{100}{4}\\times\\dfrac{10}{1000} = 0.25$ V for 10 Ω → **25 mV/Ω**.

**Trap:** Dividing by $2R$ instead of $4R$ gives 50 mV/Ω.

**Also remember:** exact: $100\\left(\\frac{1010}{2010} - \\frac12\\right) = 0.249$ V.""", nature="NUMERICAL")

Q(BR, "jmaegcl-2023-29", "me2-potentiometer", [("JMAEGCL-2023", 29, 1)],
  "Which one of the following does not employ a null method of measurement?",
  ["AC potentiometer", "Megger", "DC potentiometer", "Kelvin double bridge"], "B",
  """**Idea:** Null methods adjust until a detector reads zero.

**Steps:** Potentiometers and bridges are null methods; the **Megger** is a direct-reading (deflection) ohmmeter.

**Trap:** The Megger measures resistance too, but by deflection.

**Also remember:** null methods are more accurate because the detector only has to show zero.""")

# ---------------- combinational ----------------
Q(CB, "gate-2012-19", "ad2-comparator", [("GATE-2012", 19, 1), ("APGCL-2023", 80, 1.5)],
  "The output Y of a 2-bit comparator is logic 1 whenever the 2-bit input A is greater than the 2-bit input B. The number of combinations for which the output is logic 1, is",
  ["4", "6", "8", "10"], "B",
  """**Idea:** Count pairs (A, B) from 0–3 with A > B.

**Steps:** A=1: B=0 (1); A=2: B=0,1 (2); A=3: B=0,1,2 (3). Total **6**.

**Trap:** 10 counts $A \\ge B$.

**Also remember:** of 16 combinations, 4 are equal, 6 are A > B, 6 are A < B.""", nature="NUMERICAL")

Q(CB, "aegcl-2023-66", "ad2-mux", [("AEGCL-2023", 66, 1.5)],
  "The number of 2×1 multiplexers required to implement a 16×1 multiplexer is",
  ["8", "4", "15", "16"], "C",
  """**Idea:** A tree of 2:1 MUXes: 8 + 4 + 2 + 1.

**Steps:** $8 + 4 + 2 + 1 = $ **15** (in general $n - 1$ for $n$:1).

**Trap:** 8 is only the first level.

**Also remember:** 4:1 MUXes for 16:1 → 4 + 1 = 5.""", nature="NUMERICAL")

Q(CB, "apdcl-2023-14", "ad2-mux", [("APDCL-2023", 14, 1.5)],
  "For a design of (16:1) multiplexer, how many select lines will be required?",
  ["1", "3", "4", "2"], "C",
  """**Idea:** $n$ select lines choose among $2^n$ inputs.

**Steps:** $2^4 = 16$ → **4** select lines.

**Trap:** 16/4 is not the rule.

**Also remember:** a 1:16 demultiplexer also needs 4 select lines.""", nature="NUMERICAL")

Q(CB, "aephe-2024-29", "ad2-mux", [("AEPHE-2024", 29, 1)],
  "Two 16:1 multiplexers and one 2:1 multiplexer can be connected to form a/an",
  ["16:1 multiplexer", "32:1 multiplexer", "64:1 multiplexer", "8:1 multiplexer"], "B",
  """**Idea:** The 2:1 MUX picks one of the two 16:1 outputs with a fifth select line.

**Steps:** $2\\times16 = 32$ inputs, 5 select lines: **32:1**.

**Trap:** 64:1 would need four 16:1 MUXes and a 4:1.

**Also remember:** the extra select line is the MSB.""", nature="NUMERICAL")

Q(CB, "gate-2015-s1-25", "ad2-mux", [("GATE-2015", "S1-Q25", 1)],
  "In a 4×1 multiplexer with select lines $S_1 = A$ (MSB) and $S_0 = B$, the output is $F = A \\oplus B$. The required inputs $I_3I_2I_1I_0$ are",
  ["1010", "0110", "1000", "1110"], "B",
  """**Idea:** Input $I_k$ is the value of F when $AB = k$ in binary.

**Steps:** $AB = 00 \\to 0$ ($I_0$), $01 \\to 1$ ($I_1$), $10 \\to 1$ ($I_2$), $11 \\to 0$ ($I_3$). $I_3I_2I_1I_0 = $ **0110**.

**Trap:** Writing the bits in the order $I_0I_1I_2I_3$.

**Also remember:** any function of $n$ variables fits a $2^n$:1 MUX by putting its truth table on the inputs.""")

Q(CB, "gate-2024-26", "ad2-mux", [("GATE-2024", 26, 1)],
  "To obtain the Boolean function $F(X, Y) = X\\bar Y + \\bar X$ with a 4:1 multiplexer whose inputs 0, 1, 2, 3 are P, Q, R, S and whose select lines are $S_1 = X$ (MSB) and $S_0 = Y$ (LSB), the inputs PQRS should be",
  ["1110", "0111", "1010", "0101"], "A",
  """**Idea:** Truth table on the data inputs.

**Steps:** $XY = 00$: $F = 1$ (P). $01$: $F = 1$ (Q). $10$: $F = 1\\cdot1 = 1$ (R). $11$: $F = 0$ (S). **PQRS = 1110**.

**Trap:** Reading S as input 0.

**Also remember:** $X\\bar Y + \\bar X = \\bar X + \\bar Y$ = NAND.""")

Q(CB, "gate-2004-20", "ad2-comparator", [("GATE-2004", 20, 1)],
  "A voltage comparator (op-amp with $V_1$ on the + input and $V_2$ on the − input, no feedback) can be used in analog-to-digital conversion as",
  ["a 1-bit quantizer", "a 2-bit quantizer", "a 4-bit quantizer", "an 8-bit quantizer"], "A",
  """**Idea:** A comparator output has only two levels.

**Steps:** Two levels = one bit: **1-bit quantizer**.

**Trap:** A flash ADC of $n$ bits needs $2^n - 1$ comparators.

**Also remember:** comparators are the building blocks of flash ADCs.""")

# ---------------- choppers ----------------
Q(CH, "apgcl-2023-90", "pe4-buck-boost", [("APGCL-2023", 90, 1.5)],
  "A step-down chopper is operated in the continuous conduction mode in steady state with a constant duty ratio $D$. If $V_o$ is the DC output voltage and $V_s$ is the DC input voltage, the ratio $V_o/V_s$ is",
  ["$D$", "$1 - D$", "$\\dfrac{1}{1 - D}$", "$\\dfrac{D}{1 - D}$"], "A",
  """**Idea:** Inductor volt-seconds balance: $(V_s - V_o)DT = V_o(1 - D)T$.

**Steps:** $V_o = DV_s$: **D**.

**Trap:** $1/(1 - D)$ is the boost.

**Also remember:** buck-boost $\\dfrac{D}{1 - D}$ (inverted).""")

Q(CH, "apdcl-2023-24", "pe4-buck-boost", [("APDCL-2023", 24, 1.5)],
  "When a buck converter is used in an application like regulated d.c. power supply, then",
  ["input voltage remains essentially constant and output voltage is controlled by adjusting the converter duty ratio",
   "input voltage may fluctuate but output voltage is kept constant by adjusting the duty ratio",
   "both input voltage and output voltage are varied by adjusting the converter duty ratio",
   "both input voltage and output voltage are maintained constant by adjusting the converter duty ratio"], "B",
  """**Idea:** A regulated supply must hold $V_o$ fixed whatever the input does.

**Steps:** The controller changes $D = V_o/V_s$ as $V_s$ fluctuates: **(B)**.

**Trap:** (A) describes a variable-voltage DC drive, not a regulated supply.

**Also remember:** this is closed-loop (feedback) control of $D$.""")

Q(CH, "aegcl-2023-71", "pe4-buck-boost", [("AEGCL-2023", 71, 1.5)],
  "A step-up chopper is fed with 200 V. The conduction time of the thyristor is 200 µs and the required output is 600 V. If the frequency of operation is kept constant and the pulse width is halved, what will be the new output voltage?",
  ["600 V", "300 V", "400 V", "200 V"], "B",
  """**Idea:** Boost: $V_o = \\dfrac{V_s}{1 - D}$.

**Steps:** $600 = 200/(1 - D)$ → $D = 2/3$ → $T = 200/(2/3) = 300\\ \\mu$s. Halved: $T_{on} = 100\\ \\mu$s → $D = 1/3$ → $V_o = 200/(2/3) = $ **300 V**.

**Trap:** 400 V assumes the output falls in proportion to the pulse width; a boost does not work that way.

**Also remember:** boost output rises steeply as $D \\to 1$.""", nature="NUMERICAL")

Q(CH, "gate-2014-s2-24", "pe4-buck-boost", [("GATE-2014", "S2-Q24", 1)],
  "A step-up chopper is used to feed a load at 400 V dc from a 250 V dc source. The inductor current is continuous. If the 'off' time of the switch is 20 µs, the switching frequency of the chopper in kHz is",
  ["12.5", "31.25", "50", "62.5"], "B",
  """**Idea:** Boost: $\\dfrac{V_o}{V_s} = \\dfrac{1}{1 - D} = \\dfrac{T}{T_{off}}$.

**Steps:** $T = 20\\times\\dfrac{400}{250} = 32\\ \\mu$s → $f = 1/32\\ \\mu\\text{s} = $ **31.25 kHz**.

**Trap:** Using $D$ in place of $1 - D$.

**Also remember:** $T_{off} = (1 - D)T$.""", nature="NUMERICAL", typ="NAT", nat=(31, 31.5))

Q(CH, "gate-2010-23", "pe4-buck-boost", [("GATE-2010", 23, 1)],
  "A converter has a single-pole double-throw switch whose pole P is connected alternately to throw A (the + terminal of a DC input $V_{in}$) and throw B (the − terminal). The pole P feeds the output through a series inductor L. The converter is a",
  ["step-down chopper (buck converter)", "half-wave rectifier", "step-up chopper (boost converter)", "full-wave rectifier"], "A",
  """**Idea:** The pole voltage is a pulse train between $V_{in}$ and 0; the inductor (with the load) averages it.

**Steps:** Average output $= DV_{in} \\le V_{in}$: a **buck** converter (the SPDT switch = transistor + freewheeling diode).

**Trap:** A boost has the inductor on the input side.

**Also remember:** the two throws are the switch and the diode of a real buck.""", status="UNVERIFIED")

Q(CH, "gate-2024-35", "pe4-commutation", [("GATE-2024", 35, 1)],
  "A forced-commutated thyristor step-down chopper uses a 10 µF commutating capacitor initially charged to 50 V. The load current is constant at 10 A. When the auxiliary thyristor is triggered, the capacitor reverse-biases the main thyristor. The turn-off time available to the main thyristor, in microseconds, is",
  ["5", "25", "50", "100"], "C",
  """**Idea:** The constant load current discharges the capacitor linearly; the main SCR stays reverse biased until the capacitor voltage reaches zero.

**Steps:** $t = \\dfrac{CV}{I} = \\dfrac{10\\times10^{-6}\\times50}{10} = 50\\ \\mu$s.

**Trap:** Using $CV/2I$.

**Also remember:** circuit turn-off time must exceed the SCR's $t_q$.""", nature="NUMERICAL", typ="NAT", nat=(50, 50))

# ---------------- inverters ----------------
Q(IV, "apdcl-2023-23", "pe5-single-phase", [("APDCL-2023", 23, 1.5)],
  "A single-phase full-bridge inverter has the d.c. voltage input of 230 V. Find the r.m.s. value of the fundamental component of output voltage.",
  ["90 V", "207 V", "196 V", "325 V"], "B",
  """**Idea:** Square wave $\\pm V_{dc}$: fundamental peak $= \\dfrac{4V_{dc}}{\\pi}$, rms $= \\dfrac{2\\sqrt2}{\\pi}V_{dc} = 0.9V_{dc}$.

**Steps:** $0.9\\times230 = $ **207 V**.

**Trap:** Half-bridge would give $0.45V_{dc}$.

**Also remember:** the square wave's own rms is $V_{dc}$.""", nature="NUMERICAL")

Q(IV, "apgcl-2023-91", "pe5-single-phase", [("APGCL-2023", 91, 1.5)],
  "A single-phase full-bridge voltage source inverter (VSI) is fed from a 300 V battery. A pulse of 120° duration is used to trigger the appropriate devices in each half cycle. The r.m.s. value of the fundamental component of the output voltage, in volts, is",
  ["234", "245", "300", "331"], "A",
  """**Idea:** Single pulse of width $2d$ per half cycle: $V_{1,rms} = 0.9V_{dc}\\sin d$.

**Steps:** $2d = 120^\\circ$ → $\\sin60^\\circ = 0.866$. $0.9\\times300\\times0.866 = $ **234 V**.

**Trap:** 270 V would be the full square wave.

**Also remember:** a 120° pulse also removes the 3rd harmonic.""", nature="NUMERICAL")

Q(IV, "gate-2005-30", "pe5-three-phase", [("GATE-2005", 30, 1), ("APGCL-2023", 92, 1.5)],
  "The output voltage waveform of a three-phase square-wave inverter contains",
  ["only even harmonics", "both odd and even harmonics", "only odd harmonics", "only triplen harmonics"], "C",
  """**Idea:** The output has half-wave symmetry → no even harmonics.

**Steps:** **Only odd harmonics** (and in the line voltage the triplens also cancel, leaving $6k \\pm 1$).

**Trap:** "Only triplen" is the opposite of what happens.

**Also remember:** lowest harmonic in a 3-phase square-wave line voltage: 5th.""")

Q(IV, "gate-2008-18", "pe5-three-phase", [("GATE-2008", 18, 1)],
  "A 3-phase Voltage Source Inverter is operated in 180° conduction mode. Which one of the following statements is true?",
  ["Both pole-voltage and line-voltage will have 3rd harmonic components", "Pole-voltage will have 3rd harmonic component but line-voltage will be free from 3rd harmonic",
   "Line-voltage will have 3rd harmonic component but pole-voltage will be free from 3rd harmonic", "Both pole-voltage and line-voltage will be free from 3rd harmonic components"], "B",
  """**Idea:** Pole voltages are square waves (all odd harmonics). Third harmonics of the three poles are **in phase** (120° × 3 = 360°).

**Steps:** Line voltage = difference of two pole voltages → in-phase triplens cancel. **Pole has 3rd; line does not.**

**Trap:** Thinking each line voltage also carries the 3rd.

**Also remember:** the load phase voltage (star, isolated neutral) is also free of triplens.""")

Q(IV, "gate-2017-1-25", "pe5-three-phase", [("GATE-2017_1", 25, 1)],
  "A 3-phase voltage source inverter is supplied from a 600 V DC source. For a star connected resistive load of 20 Ω per phase, the load power for 120° device conduction, in kW, is",
  ["9", "12", "18", "27"], "A",
  """**Idea:** In 120° mode only two switches conduct at a time: two phases in series across $V_{dc}$, third open.

**Steps:** Current $= 600/40 = 15$ A. Power $= 600\\times15 = $ **9 kW** (constant, all the time).

**Trap:** 180° mode would give 12 kW ($V_{dc}^2/(1.5R)$).

**Also remember:** each phase conducts for 120°, idle for 60° in each half cycle.""", nature="NUMERICAL")

Q(IV, "gate-2017-2-13", "pe5-three-phase", [("GATE-2017_2", 13, 1)],
  "A three-phase voltage source inverter with ideal devices operating in 180° conduction mode is feeding a balanced star-connected resistive load. The DC voltage input is $V_{dc}$. The peak of the fundamental component of the phase voltage is",
  ["$\\dfrac{V_{dc}}{\\pi}$", "$\\dfrac{2V_{dc}}{\\pi}$", "$\\dfrac{3V_{dc}}{\\pi}$", "$\\dfrac{4V_{dc}}{\\pi}$"], "B",
  """**Idea:** The phase voltage is a six-step wave (levels $\\pm V_{dc}/3$, $\\pm2V_{dc}/3$). Its fundamental equals that of the pole voltage.

**Steps:** Pole voltage is a square wave $\\pm V_{dc}/2$ → fundamental peak $\\dfrac4\\pi\\cdot\\dfrac{V_{dc}}{2} = $ **$\\dfrac{2V_{dc}}{\\pi}$**.

**Trap:** $4V_{dc}/\\pi$ is for a square wave of $\\pm V_{dc}$.

**Also remember:** fundamental line voltage peak $= \\sqrt3\\cdot2V_{dc}/\\pi = 1.1V_{dc}$.""", status="UNVERIFIED")

Q(IV, "gate-2007-20", "pe5-single-phase", [("GATE-2007", 20, 1)],
  "\"Six MOSFETs connected in a bridge configuration (having no other power device) MUST be operated as a Voltage Source Inverter (VSI)\". This statement is",
  ["True, because being majority carrier devices, MOSFETs are voltage driven", "True, because MOSFETs have inherently anti-parallel diodes",
   "False, because it can be operated both as Current Source Inverter (CSI) or a VSI", "False, because MOSFETs can be operated as excellent constant current sources in the saturation region"], "B",
  """**Idea:** A CSI needs switches that block **reverse** voltage; a MOSFET has a built-in body diode across it.

**Steps:** The body diode conducts in reverse, so the bridge cannot block reverse voltage: it can only be a **VSI**. **(B)**.

**Trap:** Being voltage-driven at the gate has nothing to do with VSI/CSI.

**Also remember:** a VSI needs anti-parallel diodes (for reactive current); a CSI needs series diodes or reverse-blocking switches.""")

Q(IV, "apdcl-2023-25", "pe5-single-phase", [("APDCL-2023", 25, 1.5)],
  "Force-commutated current source inverters need",
  ["capacitors for their commutation", "inductors for their commutation", "diodes for their commutation", "only resistors for their commutation"], "A",
  """**Idea:** In a CSI the current is fixed by a big DC-link inductor; to turn off a thyristor we need a reverse voltage.

**Steps:** **Capacitors** charged in each cycle provide that reverse voltage (auto-sequential commutated inverter).

**Trap:** The big inductor is the DC source, not the commutating element.

**Also remember:** a CSI is naturally short-circuit proof.""")

Q(IV, "gate-2019-25", "pe5-single-phase", [("GATE-2019", 25, 1)],
  "The output voltage of a single-phase full bridge voltage source inverter is controlled by unipolar PWM with one pulse per half cycle. For the fundamental rms component of output voltage to be 75 % of DC voltage, the required pulse width in degrees is",
  ["90.0", "112.9", "120.0", "135.4"], "B",
  """**Idea:** $V_{1,rms} = \\dfrac{4V_{dc}}{\\pi\\sqrt2}\\sin\\dfrac{w}{2} = 0.9V_{dc}\\sin\\dfrac w2$.

**Steps:** $\\sin\\dfrac w2 = 0.75/0.9 = 0.833$ → $\\dfrac w2 = 56.4^\\circ$ → $w = $ **112.9°**.

**Trap:** Forgetting to double the half-angle.

**Also remember:** full square wave ($w = 180^\\circ$) gives the maximum, 0.9.""", nature="NUMERICAL", typ="NAT", nat=(112, 114))

# ---------------- time-varying fields ----------------
Q(TV, "apdcl-2023-50", "ef4-maxwell", [("APDCL-2023", 50, 1.5)],
  "Which of the following expressions is not Maxwell's equation for time-varying fields?",
  ["$\\nabla\\times\\mathbf H = \\mathbf J + \\dfrac{\\partial\\mathbf D}{\\partial t}$", "$\\nabla\\cdot\\mathbf D = \\rho_v$",
   "$\\nabla\\cdot\\mathbf E = -\\dfrac{\\partial\\mathbf B}{\\partial t}$", "$\\oint\\mathbf B\\cdot d\\mathbf S = 0$"], "C",
  """**Idea:** Faraday's law is about the **curl** of E.

**Steps:** The correct form is $\\nabla\\times\\mathbf E = -\\partial\\mathbf B/\\partial t$; a **divergence** of E equal to $-\\partial\\mathbf B/\\partial t$ is not a Maxwell equation (and mixes a scalar with a vector). **(C)**.

**Trap:** (D) is the integral form of $\\nabla\\cdot\\mathbf B = 0$, which is valid.

**Also remember:** the four: $\\nabla\\cdot\\mathbf D = \\rho_v$, $\\nabla\\cdot\\mathbf B = 0$, $\\nabla\\times\\mathbf E = -\\dot{\\mathbf B}$, $\\nabla\\times\\mathbf H = \\mathbf J + \\dot{\\mathbf D}$.""", asked=["AE PHE 2024 Q15 (identify Maxwell's equation: $\\nabla\\cdot\\mathbf D = \\rho_v$)"])

Q(TV, "apdcl-2023-51", "ef4-maxwell", [("APDCL-2023", 51, 1.5)],
  "Which law was given by Maxwell for the correction of the inconsistency of continuity equation for the time-varying field?",
  ["Ampere's circuital law", "Gauss' law", "Faraday's law", "None of the above"], "A",
  """**Idea:** $\\nabla\\times\\mathbf H = \\mathbf J$ implies $\\nabla\\cdot\\mathbf J = 0$, which contradicts the continuity equation $\\nabla\\cdot\\mathbf J = -\\partial\\rho_v/\\partial t$ when charge changes.

**Steps:** Maxwell added the **displacement current** $\\partial\\mathbf D/\\partial t$ to **Ampère's circuital law**.

**Trap:** Faraday's law was already complete.

**Also remember:** displacement current lets current "flow" through a capacitor's gap.""")

Q(TV, "gate-2015-s1-21", "ef4-faraday", [("GATE-2015", "S1-Q21", 1)],
  "A one-turn rectangular loop of wire, 10 cm × 5 cm, is placed in a uniform magnetic field with its plane perpendicular to the field. The resistance of the loop is 0.4 Ω and its inductance is negligible. The flux density is $B(t) = 0.25\\sin\\omega t$ T, with $\\omega = 2\\pi\\times50$ rad/s. The power absorbed (in W) by the loop from the magnetic field is",
  ["0.04", "0.10", "0.19", "0.39"], "C",
  """**Idea:** $e = -\\dfrac{d\\phi}{dt}$, $\\phi = BA$; power $= E_{rms}^2/R$.

**Steps:** $A = 0.1\\times0.05 = 0.005$ m². Peak emf $= \\omega B_mA = 314.16\\times0.25\\times0.005 = 0.3927$ V. $E_{rms} = 0.2777$ V. $P = 0.0771/0.4 = $ **0.19 W**.

**Trap:** Using the peak emf gives 0.39 W.

**Also remember:** this is the "transformer emf" (loop fixed, field changing).""", nature="NUMERICAL", typ="NAT", nat=(0.17, 0.2))

Q(TV, "gate-1998-1-5", "ef4-faraday", [("GATE-1998", "1.5", 1)],
  "The laws of electromagnetic induction (Faraday's and Lenz's law) are summarized in the following equation:",
  ["$e = iR$", "$e = L\\dfrac{di}{dt}$", "$e = -\\dfrac{d\\psi}{dt}$", "None of the above"], "C",
  """**Idea:** Faraday: emf = rate of change of flux linkage; Lenz: the minus sign (it opposes the change).

**Steps:** **$e = -d\\psi/dt$** with $\\psi = N\\phi$.

**Trap:** $L\\,di/dt$ is only the self-induced case.

**Also remember:** point form: $\\nabla\\times\\mathbf E = -\\partial\\mathbf B/\\partial t$.""")
