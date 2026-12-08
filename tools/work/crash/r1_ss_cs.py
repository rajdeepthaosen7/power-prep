from r1_lib import Q
S = ("signals-systems", "05-laplace-transform")
LT, LS = "laplace-transform-incl-final-value-theorem-58", "lti-system-response-laplace-52"

Q(S, "gate-2012-15", LT, [("GATE-2012", 15, 1)],
  "The unilateral Laplace transform of $f(t)$ is $\\dfrac{1}{s^2+s+1}$. The unilateral Laplace transform of $t\\,f(t)$ is",
  ["$-\\dfrac{s}{(s^2+s+1)^2}$", "$-\\dfrac{2s+1}{(s^2+s+1)^2}$", "$\\dfrac{s}{(s^2+s+1)^2}$", "$\\dfrac{2s+1}{(s^2+s+1)^2}$"], "D",
  """**Idea:** $\\mathcal{L}\\{t f(t)\\} = -\\dfrac{dF}{ds}$.

**Steps:** $\\dfrac{d}{ds}(s^2+s+1)^{-1} = -\\dfrac{2s+1}{(s^2+s+1)^2}$. With the minus sign: **$\\dfrac{2s+1}{(s^2+s+1)^2}$**.

**Trap:** Forgetting the minus sign picks option B.

**Also remember:** $\\mathcal{L}\\{e^{-at}f(t)\\} = F(s+a)$ (shift in $s$).""",
  nature="NUMERICAL", diff=2)

Q(S, "gate-2014-s1-4", LT, [("GATE-2014", "S1-Q4", 1)],
  "Let $X(s) = \\dfrac{3s+5}{s^2+10s+21}$ be the Laplace transform of a signal $x(t)$. Then $x(0^+)$ is",
  ["0", "3", "5", "21"], "B",
  """**Idea:** Initial value theorem: $x(0^+) = \\lim_{s\\to\\infty} sX(s)$.

**Steps:** $\\lim \\dfrac{3s^2+5s}{s^2+10s+21} = $ **3** (ratio of leading terms).

**Trap:** 5/21 would be $X(0)$, not $x(0^+)$.

**Also remember:** if the degree of the numerator equals that of the denominator, $x(t)$ has an impulse at $t = 0$.""",
  nature="NUMERICAL")

Q(S, "gate-2014-s2-10", LS, [("GATE-2014", "S2-Q10", 1)],
  "Consider an LTI system with impulse response $h(t) = e^{-5t}u(t)$. If the output of the system is $y(t) = e^{-3t}u(t) - e^{-5t}u(t)$, then the input $x(t)$ is given by",
  ["$e^{-3t}u(t)$", "$2e^{-3t}u(t)$", "$e^{-5t}u(t)$", "$2e^{-5t}u(t)$"], "B",
  """**Idea:** $X(s) = Y(s)/H(s)$.

**Steps:** $Y = \\dfrac{1}{s+3} - \\dfrac{1}{s+5} = \\dfrac{2}{(s+3)(s+5)}$, $H = \\dfrac{1}{s+5}$. So $X = \\dfrac{2}{s+3}$, i.e. **$2e^{-3t}u(t)$**.

**Trap:** Missing the factor 2 from the subtraction.

**Also remember:** convolution in time = product in $s$.""",
  nature="NUMERICAL", diff=2)

Q(S, "gate-2015-s1-19", LS, [("GATE-2015", "S1-Q19", 1)],
  "A moving average function is given by $y(t) = \\dfrac{1}{T}\\displaystyle\\int_{t-T}^{t} u(\\tau)\\,d\\tau$. If the input $u$ is a sinusoidal signal of frequency $\\dfrac{1}{2T}$ Hz, then in steady state, the output $y$ will lag $u$ (in degrees) by",
  ["45", "90", "135", "180"], "B",
  """**Idea:** A moving average over $T$ has $H(j\\omega) = \\dfrac{1 - e^{-j\\omega T}}{j\\omega T}$, whose phase is $-\\omega T/2$ (a pure delay of $T/2$).

**Steps:** $\\omega = 2\\pi\\cdot\\dfrac{1}{2T} = \\pi/T$. Lag $= \\omega T/2 = \\pi/2 = $ **90°**.

**Trap:** The averaging window is $T$ but the delay is only $T/2$.

**Also remember:** a moving average is a linear-phase low-pass filter.""",
  nature="NUMERICAL", diff=2, status="OFFICIAL_KEY", nat=(90, 90), typ="NAT")

Q(S, "gate-2015-s2-14", LT, [("GATE-2015", "S2-Q14", 1)],
  "The Laplace transform of $f(t) = 2\\sqrt{t/\\pi}$ is $s^{-3/2}$. The Laplace transform of $g(t) = \\sqrt{1/(\\pi t)}$ is",
  ["$3s^{-5/2}/2$", "$s^{-1/2}$", "$s^{1/2}$", "$s^{3/2}$"], "B",
  """**Idea:** $g(t) = f'(t)$, and $\\mathcal{L}\\{f'\\} = sF(s) - f(0)$.

**Steps:** $\\dfrac{d}{dt}\\,2\\sqrt{t/\\pi} = \\dfrac{1}{\\sqrt{\\pi t}} = g(t)$, $f(0) = 0$. So $G = s\\cdot s^{-3/2} = $ **$s^{-1/2}$**.

**Trap:** Differentiating in $s$ instead of in $t$.

**Also remember:** integration in time divides by $s$.""",
  nature="NUMERICAL", diff=2, status="OFFICIAL_KEY")

Q(S, "gate-2016-s1-3", LT, [("GATE-2016", "S1-Q3", 1)],
  "The Laplace Transform of $f(t) = e^{2t}\\sin(5t)\\,u(t)$ is",
  ["$\\dfrac{5}{s^2-4s+29}$", "$\\dfrac{5}{s^2+5}$", "$\\dfrac{s-2}{s^2-4s+29}$", "$\\dfrac{5}{s+5}$"], "A",
  """**Idea:** $\\mathcal{L}\\{\\sin 5t\\} = \\dfrac{5}{s^2+25}$; multiplying by $e^{2t}$ replaces $s$ by $s-2$.

**Steps:** $\\dfrac{5}{(s-2)^2+25} = $ **$\\dfrac{5}{s^2-4s+29}$**.

**Trap:** The exponent is $+2t$ (growing), so the shift is $s-2$, not $s+2$.

**Also remember:** option C is the transform of $e^{2t}\\cos 5t$.""",
  nature="NUMERICAL")

Q(S, "gate-2016-s2-4", LS, [("GATE-2016", "S2-Q4", 1)],
  "Consider a causal LTI system characterized by the differential equation $\\dfrac{dy(t)}{dt} + \\dfrac{1}{6}y(t) = 3x(t)$. The response of the system to the input $x(t) = 3e^{-t/3}u(t)$ is",
  ["$9e^{-t/3}u(t)$", "$9e^{-t/6}u(t)$", "$9e^{-t/3}u(t) - 6e^{-t/6}u(t)$", "$54e^{-t/6}u(t) - 54e^{-t/3}u(t)$"], "D",
  """**Idea:** $H(s) = \\dfrac{3}{s+1/6}$, $X(s) = \\dfrac{3}{s+1/3}$; use partial fractions.

**Steps:** $Y = \\dfrac{9}{(s+1/6)(s+1/3)} = 54\\left(\\dfrac{1}{s+1/6} - \\dfrac{1}{s+1/3}\\right)$, so **$54e^{-t/6} - 54e^{-t/3}$**.

**Trap:** Quick check: $y(0) = 0$ (zero initial state, no impulse), which only option D satisfies.

**Also remember:** checking $y(0)$ or the final value often kills wrong options without full working.""",
  nature="NUMERICAL", diff=2)

Q(S, "gate-2019-1", LT, [("GATE-2019", 1, 1)],
  "The inverse Laplace transform of $H(s) = \\dfrac{s+3}{s^2+2s+1}$ for $t \\ge 0$ is",
  ["$3te^{-t} + e^{-t}$", "$3e^{-t}$", "$2te^{-t} + e^{-t}$", "$4te^{-t} + e^{-t}$"], "C",
  """**Idea:** Write $\\dfrac{s+3}{(s+1)^2} = \\dfrac{1}{s+1} + \\dfrac{2}{(s+1)^2}$.

**Steps:** $\\mathcal{L}^{-1} = e^{-t} + 2te^{-t}$: **option C**.

**Trap:** Taking the "3" straight from the numerator gives option A.

**Also remember:** $\\dfrac{1}{(s+a)^2} \\leftrightarrow te^{-at}$.""",
  nature="NUMERICAL")

Q(S, "gate-2019-13", LT, [("GATE-2019", 13, 1)],
  "The output response of a system is denoted as $y(t)$, and its Laplace transform is given by $Y(s) = \\dfrac{10}{s(s^2+s+100\\sqrt2)}$. The steady state value of $y(t)$ is",
  ["$\\dfrac{1}{10\\sqrt2}$", "$10\\sqrt2$", "$\\dfrac{1}{100\\sqrt2}$", "$100\\sqrt2$"], "A",
  """**Idea:** Final value $= \\lim_{s\\to0} sY(s)$ (valid: the poles of $sY$ are in the left half).

**Steps:** $\\dfrac{10}{100\\sqrt2} = $ **$\\dfrac{1}{10\\sqrt2}$**.

**Trap:** Always check the poles first; a pole in the right half or on the $j\\omega$ axis (other than one at 0) means no final value.

**Also remember:** $s^2 + s + 100\\sqrt2$ has positive coefficients, so its roots are in the left half.""",
  nature="NUMERICAL")

Q(S, "gate-2023-17", LS, [("GATE-2023", 17, 1)],
  "A system is described by $\\dfrac{dy(t)}{dt} + 3y(t) = 2x(t)$, where $x(t)$ is the input voltage and $y(t)$ is the output voltage. The impulse response of the system is",
  ["$3e^{-2t}$", "$\\dfrac{1}{3}e^{-2t}u(t)$", "$2e^{-3t}u(t)$", "$2e^{-3t}$"], "C",
  """**Idea:** $H(s) = \\dfrac{2}{s+3}$.

**Steps:** $h(t) = $ **$2e^{-3t}u(t)$**.

**Trap:** Option D drops $u(t)$, so it is not causal.

**Also remember:** first-order: time constant $= 1/3$ s.""",
  nature="NUMERICAL")

Q(S, "gate-1995-1-1", LS, [("GATE-1995", "1.1", 1)],
  "The impulse response of an initially relaxed linear system is $e^{-2t}u(t)$. To produce a response of $te^{-2t}u(t)$, the input must be equal to",
  ["$2e^{-t}u(t)$", "$\\tfrac12 e^{-2t}u(t)$", "$e^{-2t}u(t)$", "$e^{-t}u(t)$"], "C",
  """**Idea:** $X = Y/H$.

**Steps:** $Y = \\dfrac{1}{(s+2)^2}$, $H = \\dfrac{1}{s+2}$, so $X = \\dfrac{1}{s+2}$: **$e^{-2t}u(t)$**.

**Trap:** None; just remember $te^{-at} \\leftrightarrow 1/(s+a)^2$.

**Also remember:** feeding a system its own impulse response gives $t\\,h(t)$ for first-order systems.""",
  nature="NUMERICAL")

Q(S, "gate-1995-1-3", LT, [("GATE-1995", "1.3", 1)],
  "The Laplace transformation of $f(t)$ is $F(s) = \\dfrac{\\omega}{s^2+\\omega^2}$. The final value of $f(t)$ is",
  ["infinity", "zero", "one", "none of the above"], "D",
  """**Idea:** The final value theorem works only if all poles of $sF(s)$ are in the left half plane.

**Steps:** $f(t) = \\sin\\omega t$ (poles at $\\pm j\\omega$) keeps oscillating, so it has no final value: **none of the above**.

**Trap:** Blindly applying $\\lim_{s\\to0} sF(s) = 0$ gives "zero", which is wrong.

**Also remember:** same trap with a pole in the right half (e.g. $1/(s(s-1))$, unbounded).""")

Q(S, "gate-2004-22", LT, [("GATE-2004", 22, 1), ("AEPHE-2024", 34, 1)],
  "Consider the function $F(s) = \\dfrac{5}{s(s^2+3s+2)}$, where $F(s)$ is the Laplace transform of the function $f(t)$. The initial value of $f(t)$ is equal to",
  ["5", "5/2", "5/3", "0"], "D",
  """**Idea:** $f(0^+) = \\lim_{s\\to\\infty} sF(s)$.

**Steps:** $\\lim \\dfrac{5}{s^2+3s+2} = $ **0**.

**Trap:** 5/2 is the **final** value ($s \\to 0$).

**Also remember:** a denominator two degrees higher than the numerator always gives $f(0^+) = 0$.""",
  nature="NUMERICAL", asked=["APSC Assistant Engineer (PHE) 2024 Q34, word for word."])

Q(S, "aegcl-2023-98", LT, [("AEGCL-2023", 98, 1.5)],
  "If the Laplace transform of a signal $y(t)$ is $Y(s) = \\dfrac{1}{s(s-1)}$, then its final value is",
  ["−1", "0", "1", "unbounded"], "D",
  """**Idea:** Check poles before using the final value theorem.

**Steps:** Pole at $s = +1$ (right half): $y(t) = e^t - 1$ grows without limit: **unbounded**.

**Trap:** $\\lim_{s\\to0} sY = -1$ is a false answer.

**Also remember:** GATE EC 2007 asked this exact question.""")

Q(S, "aegcl-2023-100", LT, [("AEGCL-2023", 100, 1.5)],
  "$u(t)$ represents the unit step function. The Laplace transform of $u(t-1)$ is",
  ["$\\dfrac{1}{s}$", "$\\dfrac{e^{s}}{s}$", "$\\dfrac{e^{-s}}{s}$", "$e^{-s}$"], "C",
  """**Idea:** Time shift: $f(t-a)u(t-a) \\leftrightarrow e^{-as}F(s)$.

**Steps:** $\\mathcal{L}\\{u(t)\\} = 1/s$, so $u(t-1) \\leftrightarrow$ **$e^{-s}/s$**.

**Trap:** $e^{-s}$ alone is a delayed impulse $\\delta(t-1)$.

**Also remember:** a delay changes phase only, never the magnitude.""")

Q(S, "apgcl-2023-20", LS, [("APGCL-2023", 20, 1.5)],
  "The unit step response of an LTI system has a Laplace transform $\\dfrac{1}{s^2+4s}$. Then the impulse response of the system is",
  ["$\\tfrac14(1 - e^{-4t})u(t)$", "$e^{-4t}u(t)$", "$-e^{-4t}u(t)$", "$4e^{-4t}u(t)$"], "B",
  """**Idea:** Impulse response = derivative of step response, i.e. $H(s) = s\\,Y_{step}(s)$.

**Steps:** $H = \\dfrac{s}{s(s+4)} = \\dfrac{1}{s+4}$: **$e^{-4t}u(t)$**.

**Trap:** Option A is the step response itself.

**Also remember:** step response = integral of impulse response.""",
  nature="NUMERICAL")

Q(S, "uto-2025-18", LT, [("UTO-2025", 18, 1)],
  "The Laplace transform of $x(t)$ is $X(s) = \\dfrac{s+2}{s^2+2s-2}$. The initial value of $x(t)$ is",
  ["1", "−3", "−1", "0"], "A",
  """**Idea:** $x(0^+) = \\lim_{s\\to\\infty} sX(s)$.

**Steps:** $\\lim \\dfrac{s^2+2s}{s^2+2s-2} = $ **1**.

**Trap:** The initial value theorem works even though the system has a right-half pole; only the final value theorem needs stability.

**Also remember:** $-1 = X(0)$ is not an initial value.""",
  nature="NUMERICAL")

# =========================== Control: time response ===========================
C = ("control-systems", "02-time-response")
FO, SO, SS, SSK, TF, DOM = ("first-order-system-time-constant-80", "second-order-system-damping-overshoot-79",
                            "steady-state-error-196", "steady-state-error-error-constants-312",
                            "transfer-function-basics-type-order-81", "dominant-pole-approximation-357")

Q(C, "gate-2010-11", FO, [("GATE-2010", 11, 1)],
  "For the system $\\dfrac{2}{s+1}$, the approximate time taken for a step response to reach 98 % of its final value is",
  ["1 s", "2 s", "4 s", "8 s"], "C",
  """**Idea:** First-order step response: $1 - e^{-t/\\tau}$; 98 % needs $t \\approx 4\\tau$.

**Steps:** $\\tau = 1$ s, so **4 s**. The gain 2 changes the final value, not the time.

**Trap:** Picking 2 s because of the gain.

**Also remember:** 63 % at $\\tau$, 95 % at $3\\tau$, 98 % at $4\\tau$; rise time (10-90 %) $= 2.2\\tau$.""",
  nature="NUMERICAL")

Q(C, "gate-2011-9", SS, [("GATE-2011", 9, 1)],
  "The steady state error of a unity feedback linear system for a unit step input is 0.1. The steady state error of the same system, for a pulse input $r(t)$ having a magnitude of 10 and a duration of one second, is",
  ["0", "0.1", "1", "10"], "A",
  """**Idea:** Steady state means $t \\to \\infty$.

**Steps:** The pulse is $10u(t) - 10u(t-1)$; after 1 s the input is zero and the stable system settles to zero output. Error $\\to$ **0**.

**Trap:** Multiplying 0.1 by 10 gives 1, the error a step of 10 would leave.

**Also remember:** steady-state error depends on what the input does at $t\\to\\infty$.""",
  nature="NUMERICAL", diff=2)

Q(C, "gate-2014-s2-17", SS, [("GATE-2014", "S2-Q17", 1)],
  "The closed-loop transfer function of a unity feedback system is $T(s) = \\dfrac{4}{s^2+0.4s+4}$. The steady state error due to a unit step input is",
  ["0", "0.1", "0.5", "1"], "A",
  """**Idea:** For unity feedback, $e_{ss} = 1 - T(0)$ for a unit step.

**Steps:** $T(0) = 4/4 = 1$, so $e_{ss} = $ **0**.

**Trap:** The low damping (0.1) affects overshoot, not steady state.

**Also remember:** $T(0) = 1$ means the open loop is type 1 or higher.""",
  nature="NUMERICAL", nat=(0, 0), typ="NAT")

Q(C, "gate-2017-s2-6", SS, [("GATE-2017_2", 6, 1)],
  "When a unit ramp input is applied to the unity feedback system having closed loop transfer function $\\dfrac{C(s)}{R(s)} = \\dfrac{Ks+b}{s^2+as+b}$ $(a>0, b>0, K>0)$, the steady state error will be",
  ["0", "$\\dfrac{a}{b}$", "$\\dfrac{a+K}{b}$", "$\\dfrac{a-K}{b}$"], "D",
  """**Idea:** $E(s) = R(s)[1 - T(s)]$, then final value.

**Steps:** $1 - T = \\dfrac{s^2 + (a-K)s}{s^2+as+b}$. With $R = 1/s^2$: $e_{ss} = \\lim_{s\\to0} s\\cdot\\dfrac{1}{s^2}\\cdot\\dfrac{s(s+a-K)}{s^2+as+b} = $ **$\\dfrac{a-K}{b}$**.

**Trap:** The zero ($Ks$) reduces the ramp error.

**Also remember:** ramp error $= 1/K_v$.""",
  nature="NUMERICAL", diff=2)

Q(C, "gate-2018-25", SSK, [("GATE-2018", 25, 1)],
  "Consider a unity feedback system with forward transfer function $G(s) = \\dfrac{1}{(s+1)(s+2)}$. The steady-state error in the output of the system for a unit-step input is (up to 2 decimal places)",
  ["0.33", "0.50", "0.67", "1.00"], "C",
  """**Idea:** Type 0: $e_{ss} = \\dfrac{1}{1+K_p}$, $K_p = G(0)$.

**Steps:** $K_p = 1/2$, $e_{ss} = 1/1.5 = $ **0.67**.

**Trap:** 0.5 is $K_p$ itself.

**Also remember:** type 0 gives finite step error, infinite ramp error.""",
  nature="NUMERICAL", nat=(0.65, 0.68), typ="NAT")

Q(C, "gate-2018-9", SO, [("GATE-2018", 9, 1)],
  "Match the transfer functions of the second-order systems with the nature of the systems.\n\nP: $\\dfrac{15}{s^2+5s+15}$; Q: $\\dfrac{25}{s^2+10s+25}$; R: $\\dfrac{35}{s^2+18s+35}$\n\nI: Overdamped; II: Critically damped; III: Underdamped",
  ["P-I, Q-II, R-III", "P-II, Q-I, R-III", "P-III, Q-II, R-I", "P-III, Q-I, R-II"], "C",
  """**Idea:** Compare $2\\zeta\\omega_n$ with $2\\omega_n$, i.e. check if $(\\text{s-coefficient})^2$ is less, equal or more than $4\\times$constant.

**Steps:** P: $25 < 60$, underdamped. Q: $100 = 100$, critical. R: $324 > 140$, overdamped. So **P-III, Q-II, R-I**.

**Trap:** None; the discriminant test is fastest.

**Also remember:** $\\zeta = \\dfrac{b}{2\\sqrt{c}}$ for $s^2+bs+c$.""",
  nature="NUMERICAL")

Q(C, "gate-2024-21", SO, [("GATE-2024", 21, 1)],
  "Consider the standard second-order system $\\dfrac{\\omega_n^2}{s^2+2\\zeta\\omega_n s+\\omega_n^2}$ whose poles have negative real parts. $\\theta$ is the angle that a pole makes with the negative real axis. System 1: $\\omega_n = 3$ rad/s and $\\theta = 60^\\circ$. System 2: $\\omega_n = 1$ rad/s and $\\theta = 70^\\circ$. Which one of the following statements is correct?",
  ["Settling time of System 1 is more than that of System 2.", "Settling time of System 2 is more than that of System 1.",
   "Settling times of both the systems are the same.", "Settling time cannot be computed from the given information."], "B",
  """**Idea:** $T_s = 4/(\\zeta\\omega_n)$ and $\\zeta\\omega_n = \\omega_n\\cos\\theta$ (real part of the pole).

**Steps:** System 1: $3\\cos60^\\circ = 1.5$; System 2: $\\cos70^\\circ = 0.34$. Smaller real part, slower decay: **System 2 settles later**.

**Trap:** Comparing angles alone.

**Also remember:** angle sets overshoot ($\\zeta = \\cos\\theta$); real part sets settling time.""",
  nature="NUMERICAL")

Q(C, "gate-2024-22", DOM, [("GATE-2024", 22, 1)],
  "A system is a cascade of $\\dfrac{1}{s+1}$ and $\\dfrac{s+40}{s+20}$. Neglecting the faster component of the transient response, which one of the following is a first-order pole-only approximation such that the steady-state values of the unit step responses of the original and the approximated systems are the same?",
  ["$\\dfrac{1}{s+1}$", "$\\dfrac{2}{s+1}$", "$\\dfrac{1}{s+20}$", "$\\dfrac{2}{s+20}$"], "B",
  """**Idea:** Keep the slow (dominant) pole at −1 and keep the same DC gain.

**Steps:** DC gain $= 1\\times40/20 = 2$. So **$\\dfrac{2}{s+1}$**.

**Trap:** $\\dfrac{1}{s+1}$ drops the gain of the fast part.

**Also remember:** a pole is dominant when the others are about 5 times or more farther from the axis.""",
  nature="NUMERICAL")

Q(C, "gate-2025-22", FO, [("GATE-2025", 22, 1)],
  "Selected data points of the step response of a stable first-order LTI system are: at 0.6 s output 0.78; 1.6 s, 1.65; 2.6 s, 2.18; 10 s, 2.98; ∞, 3. The closest value of the time-constant, in sec, of the system is",
  ["1", "2", "3", "4"], "B",
  """**Idea:** $y = 3(1 - e^{-t/\\tau})$; find $t$ where $y = 0.632\\times3 = 1.9$.

**Steps:** Check $\\tau = 2$: at 1.6 s, $3(1-e^{-0.8}) = 1.65$ ✓; at 0.6 s, $3(1-e^{-0.3}) = 0.78$ ✓. **2 s**.

**Trap:** The data start at 0.6 s, not 0.

**Also remember:** 63.2 % at one time constant.""",
  nature="NUMERICAL", diff=2)

Q(C, "gate-2026-13", FO, [("GATE-2026", 13, 1)],
  "The Laplace transform of the step response of a system is $Y(s) = \\dfrac{100}{s(s+100)}$. Rise time is the time from 0.1 to 0.9 of the final value; settling time is the time to reach 0.98 of the final value. The rise time $T_r$, settling time $T_s$ and time constant $T_c$, in seconds, are",
  ["$T_r = 0.022$, $T_s = 0.04$, $T_c = 0.01$", "$T_r = 0.22$, $T_s = 0.404$, $T_c = 0.01$",
   "$T_r = 2.2$, $T_s = 4.04$, $T_c = 1.01$", "$T_r = 22$, $T_s = 40.4$, $T_c = 10.1$"], "A",
  """**Idea:** First order with $\\tau = 1/100$ s.

**Steps:** $T_r = 2.2\\tau = 0.022$, $T_s = 4\\tau = 0.04$, $T_c = 0.01$: **option A**.

**Trap:** Mixing up $\\tau$ with the pole value 100.

**Also remember:** $T_r = \\tau\\ln 9 = 2.197\\tau$.""",
  nature="NUMERICAL")

Q(C, "gate-1995-1-2", TF, [("GATE-1995", "1.2", 1)],
  "The closed loop transfer function of a control system is $\\dfrac{C(s)}{R(s)} = \\dfrac{2(s-1)}{(s+2)(s+1)}$. For a unit step input the output is",
  ["$-3e^{-2t} + 4e^{-t} - 1$", "$-3e^{-2t} - 4e^{-t} + 1$", "zero", "infinity"], "A",
  """**Idea:** Partial fractions of $\\dfrac{2(s-1)}{s(s+1)(s+2)}$.

**Steps:** At $s=0$: $-1$. At $s=-1$: $\\frac{2(-2)}{(-1)(1)} = 4$. At $s=-2$: $\\frac{2(-3)}{(-2)(-1)} = -3$. So **$-3e^{-2t} + 4e^{-t} - 1$**.

**Trap:** Quick check: the final value $T(0) = -1$ (a negative step); only option A ends at −1.

**Also remember:** the zero at $s = +1$ makes the response start in the wrong direction (non-minimum phase).""",
  nature="NUMERICAL")

Q(C, "gate-2000-1-24", SSK, [("GATE-2000", "1.24", 1)],
  "A unity feedback system has open loop transfer function $G(s)$. The steady-state error is zero for",
  ["step input and type-1 $G(s)$", "ramp input and type-1 $G(s)$", "step input and type-0 $G(s)$", "ramp input and type-0 $G(s)$"], "A",
  """**Idea:** Each integrator in $G(s)$ removes the error for one more input order.

**Steps:** Type 1: zero error for step, finite for ramp. Answer: **step input, type 1**.

**Trap:** Type 1 with ramp gives a finite (non-zero) error.

**Also remember:** type 2: zero error for step and ramp, finite for parabola.""")

Q(C, "gate-2000-1-25", TF, [("GATE-2000", "1.25", 1)],
  "A linear time-invariant system initially at rest, when subjected to a unit-step input, gives a response $y(t) = te^{-t}$, $t > 0$. The transfer function of the system is",
  ["$\\dfrac{1}{(s+1)^2}$", "$\\dfrac{1}{s(s+1)^2}$", "$\\dfrac{s}{(s+1)^2}$", "$\\dfrac{1}{s(s+1)}$"], "C",
  """**Idea:** $T(s) = Y(s)/R(s) = Y(s)\\cdot s$.

**Steps:** $Y = \\dfrac{1}{(s+1)^2}$, so $T = $ **$\\dfrac{s}{(s+1)^2}$**.

**Trap:** Option A is $Y(s)$, not the transfer function.

**Also remember:** the response goes back to 0, so $T(0) = 0$: a zero at the origin.""",
  nature="NUMERICAL")

Q(C, "gate-2003-21", TF, [("GATE-2003", 21, 1)],
  "A control system is defined by $\\dfrac{d^2x}{dt^2} + 6\\dfrac{dx}{dt} + 5x = 12(1 - e^{-2t})$. The response of the system as $t \\to \\infty$ is",
  ["$x = 6$", "$x = 2$", "$x = 2.4$", "$x = -2$"], "C",
  """**Idea:** In steady state all derivatives are zero.

**Steps:** $5x = 12 \\Rightarrow x = $ **2.4**.

**Trap:** No need to solve the full equation.

**Also remember:** the system is stable (roots −1, −5), so a steady state exists.""",
  nature="NUMERICAL")

Q(C, "gate-1997-1-15", SS, [("GATE-1997", "1.15", 1)],
  "Introduction of integral action in the forward path of a unity feedback system results in a",
  ["marginally stable system", "system with no steady state error", "system with increased stability margin", "system with better speed of response"], "B",
  """**Idea:** An integrator raises the system type by one.

**Steps:** Type rises, so the step error becomes zero: **no steady state error** (for the step input).

**Trap:** Integral action **reduces** stability margin and slows the response.

**Also remember:** PI = lag-type; PD = lead-type (faster, more stable).""")

Q(C, "gate-1998-1-12", TF, [("GATE-1998", "1.12", 1)],
  "The output of a linear time invariant control system is $c(t)$ for a certain input $r(t)$. If $r(t)$ is modified by passing it through a block whose transfer function is $e^{-s}$ and then applied to the system, the modified output of the system would be",
  ["$\\dfrac{c(t)}{1+e^{t}}$", "$\\dfrac{c(t)}{1+e^{-t}}$", "$c(t-1)\\,u(t-1)$", "$c(t)\\,u(t-1)$"], "C",
  """**Idea:** $e^{-s}$ is a 1-second delay, and an LTI system turns a delayed input into an equally delayed output.

**Steps:** Output: **$c(t-1)u(t-1)$**.

**Trap:** Option D just cuts $c(t)$ before 1 s; it does not shift it.

**Also remember:** time invariance = shifting the input shifts the output by the same amount.""")

Q(C, "aegcl-2023-48", SO, [("AEGCL-2023", 48, 1.5)],
  "A linear second-order control system with characteristic equation $s^2 + 16s + 49 = 0$ is initially at rest and subjected to a step input signal. The response of the system will exhibit a peak overshoot of",
  ["16 %", "9 %", "zero", "infinity"], "C",
  """**Idea:** Overshoot only when $\\zeta < 1$.

**Steps:** $\\omega_n = 7$, $2\\zeta\\omega_n = 16 \\Rightarrow \\zeta = 1.14 > 1$: overdamped, overshoot **zero**.

**Trap:** Plugging numbers into the overshoot formula without checking $\\zeta$.

**Also remember:** $M_p = e^{-\\pi\\zeta/\\sqrt{1-\\zeta^2}}$, only for $\\zeta < 1$.""",
  nature="NUMERICAL")

Q(C, "forest-2025-64", SSK, [("FOREST-2025", 64, 1)],
  "If a ramp input is applied to a Type-2 system, the steady-state error is",
  ["a positive constant", "a negative constant", "zero", "positive infinity"], "C",
  """**Idea:** Type 2 has $K_v = \\infty$.

**Steps:** $e_{ss} = 1/K_v = $ **0**.

**Trap:** Type 1 would give a constant.

**Also remember:** type 2 with a parabolic input gives a constant error $1/K_a$.""")

Q(C, "forest-2025-65", SO, [("FOREST-2025", 65, 1)],
  "For the transfer function $\\dfrac{121}{s^2+13.2s+121}$ of a system, which of the following is true?",
  ["Overdamped, settling time 11 s", "Underdamped, settling time 0.6 s", "Critically damped, settling time 1.1 s", "Undamped, settling time infinite"], "B",
  """**Idea:** Read $\\omega_n$ and $\\zeta$, then $T_s = 4/(\\zeta\\omega_n)$.

**Steps:** $\\omega_n = 11$, $\\zeta = 13.2/22 = 0.6$ (underdamped). $T_s = 4/6.6 = $ **0.6 s**.

**Trap:** $\\zeta\\omega_n = 6.6$ is half the $s$-coefficient.

**Also remember:** 2 % band uses 4; 5 % band uses 3.""",
  nature="NUMERICAL")

Q(C, "eiped-2024-100", SSK, [("EIPED-2024", 100, 1)],
  "The steady-state performance of a control system yields a non-zero finite value of the velocity error constant. The type of the system is",
  ["Type 0", "Type 1", "Type 2", "Type 3"], "B",
  """**Idea:** $K_v = \\lim_{s\\to0} sG(s)$.

**Steps:** Finite non-zero $K_v$ needs exactly one pole at the origin: **Type 1**.

**Trap:** Type 0 gives $K_v = 0$, Type 2 gives $K_v = \\infty$.

**Also remember:** same rule: finite $K_p$ means type 0, finite $K_a$ means type 2.""")
