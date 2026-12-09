"""Task #72: the 9 skipped APSC 2023 figure / OCR questions (written 9 Dec 2026 from the paper scans)."""
import sys; sys.path.insert(0, "/home/claude/pp-repo/tools/work/t72")
from lib import Q, write

# ---------------- Round 2 ----------------
Q("measurements/02-bridges-potentiometers", 2, "apdcl-2023-5", "me2-ac-bridges", [("APDCL-2023", 5, 1)],
r"""
In the balanced bridge shown in the figure below, Z should be

![Bridge with Z, L2-R2, R3, R4 and detector D](fig:q-apdcl2023-05)

(Figure in words: the source V is connected between the top and bottom corners. Upper-left arm: the unknown Z. Upper-right
arm: an inductor $L_2$ in series with $R_2$. Lower-left arm: $R_3$. Lower-right arm: $R_4$. The detector D is between the
left and right corners.)
""", ["self-inductance having resistance", "a capacitance", "non-inductive resistance", "an inductance and capacitance in parallel"], "A",
r"""
**Idea:** at balance, the products of **opposite** arms are equal (as complex impedances).

**Steps:**
1. Z is opposite $R_4$; the $L_2$–$R_2$ arm is opposite $R_3$.
2. $Z \times R_4 = (R_2 + j\omega L_2) \times R_3$.
3. $Z = \dfrac{R_3}{R_4}R_2 + j\omega\dfrac{R_3}{R_4}L_2$: a resistance plus a positive reactance, i.e. an **inductance with resistance**.

**Trap:** a pure resistance (C) cannot balance the $j\omega L_2$ term; a capacitance (B) gives a negative reactance.

**Also remember:** this is the Maxwell inductance-comparison bridge: an unknown coil is compared with a standard inductor.
""", nature="THEORY", diff=2, status="OFFICIAL_KEY")

Q("analog-digital/02-combinational-circuits", 2, "apdcl-2023-13", "ad2-adders", [("APDCL-2023", 13, 1)],
r"""
A logic gate circuit is shown in the figure below:

![Five NAND gates with inputs X, Y and output Z](fig:q-apdcl2023-13)

(Figure in words: all five gates are NAND gates. X feeds a NAND gate used as an inverter (giving $\overline X$), and Y feeds
another one (giving $\overline Y$). The upper middle NAND gate gets $\overline X$ and Y; the lower middle NAND gate gets X
and $\overline Y$ (the two input lines cross). The last NAND gate combines the two middle outputs to give Z.)

The logic function realized by the above logic circuit is
""", ["full-adder", "half-adder", "XOR", "XNOR"], "C",
r"""
**Idea:** a NAND-NAND pair is the same as AND-OR.

**Steps:**
1. Upper middle gate: $\overline{\overline X Y}$; lower middle gate: $\overline{X\overline Y}$.
2. $Z = \overline{\overline{\overline X Y}\cdot\overline{X\overline Y}} = \overline X Y + X\overline Y$ (De Morgan).
3. $\overline X Y + X\overline Y = X \oplus Y$: **XOR**.

**Quick check:** X = Y = 1 → middle gates both output 1 → Z = 0 ✓ (XOR of equal inputs is 0).

**Trap:** a half-adder needs **two** outputs (sum and carry); this circuit has only one.
""", nature="THEORY", diff=2, status="OFFICIAL_KEY")

Q("analog-digital/02-combinational-circuits", 2, "aegcl-2023-67", "ad2-adders", [("AEGCL-2023", 67, 1)],
r"""
The outputs S and C of the digital circuit shown in the figure, for A = 0 and B = 1, are

![XOR gate giving S and AND gate giving C](fig:q-aegcl2023-67)

(Figure in words: A and B both go to an XOR gate whose output is S, and to an AND gate whose output is C.)
""", ["S = 0 and C = 1", "S = 1 and C = 0", "S = 0 and C = 0", "S = 1 and C = 1"], "B",
r"""
**Idea:** this is a **half-adder**: $S = A \oplus B$, $C = A \cdot B$.

**Steps:**
1. $S = 0 \oplus 1 = 1$.
2. $C = 0 \cdot 1 = 0$.

**Trap:** swapping the gates gives (A).

**Also remember:** 0 + 1 = 1 with no carry; only 1 + 1 gives a carry (S = 0, C = 1).
""", nature="THEORY", diff=1, status="OFFICIAL_KEY")

Q("power-electronics/04-dc-dc-converters", 2, "apdcl-2023-20", "pe4-buck-boost", [("APDCL-2023", 20, 1)],
r"""
In a d.c.-to-d.c. converter chopper, for eliminating 3rd harmonic from the output voltage wave, the duty cycle should be equal to
""", [r"$\dfrac15$", r"$\dfrac14$", r"$\dfrac13$", r"$\dfrac12$"], "C",
r"""
**Idea:** the chopper output is a pulse train of height $V_s$ and duty D. Its nth harmonic has amplitude
$\dfrac{2V_s}{n\pi}\sin(n\pi D)$.

**Steps:**
1. For n = 3 the harmonic is zero when $\sin(3\pi D) = 0$, i.e. $3\pi D = \pi$ (or $2\pi$).
2. $D = \dfrac13$ (or $\dfrac23$). Only 1/3 is an option.

**Trap:** D = 1/2 removes the **even** harmonics, not the 3rd.

**Also remember:** a pulse of width $T/n$ (or a multiple of it) has no nth harmonic: the same rule as "pulse width 2d removes the harmonic with $\sin(nd) = 0$" in PWM inverters.
""", nature="NUMERICAL", diff=2, status="OFFICIAL_KEY")

Q("signals-systems/03-fourier-series", 2, "apgcl-2023-19", "sg3-periodicity", [("APGCL-2023", 19, 1)],
r"""
Which of the following is a Fourier series expansion of periodic signal?
""", [r"$\cos\pi t + \cos\pi t$", r"$\cos(\sqrt3 t) + \cos(3\sqrt3 t)$", r"$\sin t + \cos(5t)$", r"$\sin t + \cos(\sqrt3 t)$"], "A",
r"""
**Idea:** a sum of sinusoids is periodic only when the ratio of every pair of frequencies is a **rational** number.

**Steps:**
1. (A) $\cos\pi t + \cos\pi t = 2\cos\pi t$: one frequency, periodic (period 2).
2. (B) ratio $\dfrac{3\sqrt3}{\sqrt3} = 3$: rational, so periodic (fundamental $\sqrt3$ rad/s).
3. (C) ratio $\dfrac51 = 5$: rational, so periodic (period 2π).
4. (D) ratio $\sqrt3$: irrational, so **not** periodic.

**Official key:** (A). Strictly, (B) and (C) are also periodic, so the question really has three correct options; only (D) is
certainly wrong. In the exam, mark the key's answer (A); for learning, remember the rule above.

**Also remember:** the fundamental frequency of a periodic sum is the HCF of its frequencies (here 1 rad/s for C, √3 rad/s for B).
""", nature="THEORY", diff=2, status="REVIEWED")

# ---------------- Round 3 ----------------
Q("electrical-machines/04-three-phase-transformers", 3, "aegcl-2023-18", "em4-auto", [("AEGCL-2023", 18, 1)],
r"""
A single-phase, 10 kVA, 2000/200 V, 50 Hz transformer is connected to form an auto-transformer as shown in the figure.
What are the values of $V_1$ and $I_2$, respectively?

![Two-winding transformer reconnected as an auto-transformer](fig:q-aegcl2023-18)

(Figure in words: the 200 V winding (top) and the 2000 V winding (bottom) are in series. The input $V_1$ is across both
windings and the input current is 50 A. The output, 2000 V with current $I_2$, is taken across the 2000 V winding alone.
The dots of the two windings are both at the junction between them, so the 200 V winding **opposes** the 2000 V winding.)
""", ["2200 V, 55 A", "2200 V, 45 A", "2000 V, 45 A", "1800 V, 45 A"], "D",
r"""
**Idea:** the polarity dots decide whether the series winding adds (2200 V) or subtracts (1800 V). Then power in = power out.

**Steps:**
1. The 50 A input current flows in the 200 V winding: that is its rated current ($10000/200 = 50$ A).
2. Dots at the junction on both windings: going from the input + terminal down to the junction you **lose** 200 V, then
   the 2000 V winding adds 2000 V. So $V_1 = 2000 - 200 = 1800$ V.
3. Ideal: $V_1I_1 = V_2I_2$, so $I_2 = \dfrac{1800 \times 50}{2000} = 45$ A.
4. Check: the common (2000 V) winding carries $50 - 45 = 5$ A, its rated current ($10000/2000 = 5$ A) ✓.

**Trap:** ignoring the dots and adding the voltages gives 2200 V and 55 A (A).

**Also remember:** additive connection: $V_1 = 2200$ V, output kVA $= 2200 \times 50 = 110$ kVA; subtractive: $1800 \times 50 = 90$ kVA.
""", nature="NUMERICAL", diff=3, status="OFFICIAL_KEY")

Q("control-systems/05-frequency-response", 3, "aegcl-2023-51", "ct5-bode", [("AEGCL-2023", 51, 1)],
r"""
The slope of the asymptotic Bode magnitude plot for the transfer function $G(j\omega) = \dfrac{100}{(j\omega)^2}$ is
""", ["−40 dB/decade", "−20 dB/decade", "+20 dB/decade", "+40 dB/decade"], "A",
r"""
**Idea:** each pole at the origin gives a slope of −20 dB/decade.

**Steps:**
1. $(j\omega)^2$ in the denominator: two poles at the origin.
2. Slope $= 2 \times (-20) = -40$ dB/decade (at all frequencies; the 100 only shifts the line up by 40 dB).

**Trap:** the gain 100 does not change the slope.

**Also remember:** this line crosses 0 dB where $100/\omega^2 = 1$, i.e. at ω = 10 rad/s.
""", nature="THEORY", diff=1, status="OFFICIAL_KEY")

Q("signals-systems/02-lti-convolution", 3, "apgcl-2023-12", "sg2-causality-stability", [("APGCL-2023", 12, 1)],
r"""
An LTI system is described by the equation $y[n] - 2ay[n-1] + a^2y[n-2] = x[n] - ax[n-1]$.
If the LTI system is causal and unstable, then
""", [r"$|a| < 1$", r"$|a| > 0.5$", r"$|a| \ge 1$", "Not possible"], "C",
r"""
**Idea:** take the z-transform; a causal system is stable only if all its poles are inside the unit circle.

**Steps:**
1. $H(z) = \dfrac{1 - az^{-1}}{1 - 2az^{-1} + a^2z^{-2}} = \dfrac{1 - az^{-1}}{(1 - az^{-1})^2} = \dfrac{1}{1 - az^{-1}}$.
2. One pole is cancelled by the zero; one pole remains at $z = a$.
3. Causal and **unstable** means this pole is on or outside the unit circle: $|a| \ge 1$.

**Trap:** forgetting the cancellation and reasoning with a double pole gives the same condition here, but always cancel first.

**Also remember:** $h[n] = a^nu[n]$; it decays only when $|a| < 1$.
""", nature="THEORY", diff=2, status="OFFICIAL_KEY")

Q("analog-digital/03-sequential-circuits", 3, "apdcl-2023-15", "ad3-flip-flops", [("APDCL-2023", 15, 1)],
r"""
In the figure shown below, the initial state of Q is 0. The output is observed after the application of each clock pulse:

![JK flip-flop with J = 1 and K tied to Q-bar](fig:q-apdcl2023-15)

(Figure in words: a JK flip-flop with J tied to logic 1 and K connected to its own $\overline Q$ output; CLOCK drives the
clock input.)

The output sequence at Q is
""", ["0000…", "1010…", "1111…", "1000…"], "C",
r"""
**Idea:** use the JK table: J = 1, K = 1 toggles; J = 1, K = 0 sets Q = 1.

**Steps:**
1. Start: Q = 0, so $K = \overline Q = 1$. With J = K = 1 the first clock **toggles**: Q = 1.
2. Now $K = \overline Q = 0$. With J = 1, K = 0 every next clock **sets**: Q stays 1.
3. Sequence: 1, 1, 1, 1, …

**Trap:** assuming it keeps toggling gives 1010… (B).

**Also remember:** J = 1 with $K = \overline Q$ makes the next Q always 1, whatever the present state.
""", nature="THEORY", diff=2, status="OFFICIAL_KEY")

print(write())
