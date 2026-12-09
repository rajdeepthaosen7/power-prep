"""Task #72 Round 5: GATE 1-mark questions of the Round 5 chapters that had no write-up (list made from the DB, 9 Dec 2026)."""
import sys; sys.path.insert(0, "/home/claude/pp-repo/tools/work/t72")
from lib import Q, write
NM = "electric-circuits/03-node-mesh"; CC = "electric-circuits/09-coupled-circuits"; TP = "electric-circuits/10-two-port"
DI = "power-systems/04-distribution"; LF = "power-systems/09-load-flow"; ED = "power-systems/10-economic-dispatch"; HV = "power-systems/17-hvdc-facts"
K = []

# ---------------- Node and mesh / graphs ----------------
K.append(Q(NM, 5, "gate-2008-1", "ec3-graph", [("GATE-2008", 1, 1)], r"""
The number of chords in the graph of the given circuit will be

(Circuit in words: four nodes, top-left (TL), top-right (TR), middle (M) and bottom (B). The six elements are: a voltage
source from B to TL; an inductor from TL to TR along the top; a resistor from TL to M and another from M to TR (the two
resistors sit below the inductor); a capacitor from M to B; a current source from B to TR.)
""", ["3", "4", "5", "6"], "A", r"""
**Idea:** chords (links) $= b - n + 1$, where b = branches and n = nodes.

**Steps:**
1. Branches: source, inductor, two resistors, capacitor, current source: $b = 6$.
2. Nodes: TL, TR, M, B: $n = 4$.
3. Chords $= 6 - 4 + 1 = 3$.

**Trap:** counting tree branches ($n - 1 = 3$) happens to give the same number here, but the formulas are different; with b = 7 they would differ.

**Also remember:** a tree has $n - 1$ branches; the rest of the branches are chords; number of chords = number of independent loops (meshes).
""", nature="NUMERICAL", diff=1))

K.append(Q(NM, 5, "gate-2024-12", "ec3-graph", [("GATE-2024", 12, 1)], r"""
The number of junctions in the circuit is

![Circuit with resistors, inductors, capacitors and two cells](fig:q-gate2024-12)

(A junction is a point where three or more elements meet.)
""", ["6", "7", "8", "9"], "B", r"""
**Idea:** a junction (principal node) is where **three or more** branches meet; a plain corner joining two elements does not count.

**Steps (go round the drawing):**
1. Top middle: two top resistors + the vertical capacitor: junction 1.
2. Top right: right top resistor + upper right inductor + wire to the far-right capacitor: junction 2.
3. Left middle: upper-left cell + horizontal capacitor + left inductor: junction 3.
4. Centre (the dot): horizontal capacitor + upper resistor + lower resistor + wire to the right: junction 4.
5. Right middle: that wire + upper inductor + lower inductor: junction 5.
6. Bottom middle: lower cell + centre lower resistor + bottom resistor: junction 6.
7. Bottom right: bottom resistor + lower inductor + far-right capacitor: junction 7.
8. The top-left and bottom-left corners join only two elements each: not junctions.

So there are **7** junctions.

**Trap:** counting the two corners gives 9.
""", nature="THEORY", diff=2))

K.append(Q(NM, 5, "gate-2019-19", "ec3-nodal", [("GATE-2019", 19, 1)], r"""
The current I flowing in the circuit shown below in amperes (round off to one decimal place) is ______

(Circuit in words: a 20 V source (+ at top) feeds node X through a 2 Ω resistor; I is the current in this 2 Ω resistor,
flowing towards X. A 2 A current source pushes current up from the bottom wire into X. From X a 3 Ω resistor goes to a
dependent voltage source $5I$ (+ at top), whose other end is the bottom wire.)
""", ["1.4", "2.0", "3.0", "0.6"], "A", r"""
**Idea:** one node equation at X; express everything in I.

**Steps:**
1. Voltage of X: $V_X = 20 - 2I$.
2. Current leaving X through 3 Ω to the dependent source: $\dfrac{V_X - 5I}{3}$.
3. KCL at X (in = out): $I + 2 = \dfrac{V_X - 5I}{3}$, so $3I + 6 = V_X - 5I$, i.e. $V_X = 8I + 6$.
4. $20 - 2I = 8I + 6$, so $10I = 14$ and $I = 1.4$ A.

**Check:** $V_X = 17.2$ V; 3 Ω current $= (17.2 - 7)/3 = 3.4$ A $= 1.4 + 2$ ✓.

**Trap:** forgetting the 2 A source gives $I = 2$ A.
""", nature="NUMERICAL", diff=2, nat=(1.4, 1.4)))

K.append(Q(NM, 5, "gate-2021-16", "ec3-nodal", [("GATE-2021", 16, 1)], r"""
In the given circuit, for voltage $V_y$ to be zero, the value of β should be ______ (Round off to 2 decimal places).

(Circuit in words: a 6 V source (+ at top) feeds node $V_x$ through 1 Ω. A 4 Ω resistor goes from $V_x$ to ground and a
2 Ω resistor from $V_x$ to node $V_y$. A 2 A current source pushes current from ground into $V_y$. From $V_y$ a 3 Ω
resistor goes to a dependent voltage source $\beta V_x$ (+ at top) whose other end is ground.)
""", ["−3.25", "3.25", "−2.17", "1.50"], "A", r"""
**Idea:** put $V_y = 0$ first; then node $V_x$ is easy, and node $V_y$ gives β.

**Steps:**
1. Node $V_x$ with $V_y = 0$: $\dfrac{6 - V_x}{1} = \dfrac{V_x}{4} + \dfrac{V_x}{2}$.
2. $6 = V_x(1 + 0.25 + 0.5) = 1.75V_x$, so $V_x = \dfrac{24}{7}$ V.
3. Into node $V_y$: from the 2 Ω, $\dfrac{V_x}{2} = \dfrac{12}{7}$ A; from the source, 2 A. Total $\dfrac{26}{7}$ A.
4. It must all leave through 3 Ω: $\dfrac{0 - \beta V_x}{3} = \dfrac{26}{7}$, so $\beta V_x = -\dfrac{78}{7}$.
5. $\beta = -\dfrac{78}{7} \div \dfrac{24}{7} = -\dfrac{78}{24} = -3.25$.

**Trap:** a sign slip in step 4 gives +3.25. The source must pull $V_y$'s 3 Ω end **below** zero to draw current out.
""", nature="NUMERICAL", diff=2, nat=(-3.25, -3.25)))

# ---------------- Coupled circuits / ideal transformers ----------------
K.append(Q(CC, 5, "gate-2015-s2-30", "ec9-transformer", [("GATE-2015", "S2-Q30", 1)], r"""
Find the transformer ratios a and b such that the impedance ($Z_{in}$) is resistive and equals 2.5 Ω when the network is
excited with a sine wave voltage of angular frequency of 5000 rad/s.

(Circuit in words: from the input, a capacitor C = 10 μF in series with the primary of an ideal transformer of ratio
1 : b. Its secondary feeds an inductor L = 1 mH in series with the primary of a second ideal transformer of ratio 1 : a,
whose secondary is loaded by R = 2.5 Ω.)
""", ["a = 0.5, b = 2.0", "a = 2.0, b = 0.5", "a = 1.0, b = 1.0", "a = 4.0, b = 0.5"], "B", r"""
**Idea:** an ideal 1 : n transformer moves an impedance to the primary side as $Z/n^2$.

**Steps:**
1. Reactances at 5000 rad/s: $X_C = \dfrac{1}{5000 \times 10\times10^{-6}} = 20$ Ω; $X_L = 5000 \times 10^{-3} = 5$ Ω.
2. R seen at the middle: $\dfrac{2.5}{a^2}$.
3. Seen at the input: $Z_{in} = -j20 + \dfrac{j5 + 2.5/a^2}{b^2}$.
4. Resistive: $\dfrac{5}{b^2} = 20$, so $b^2 = \dfrac14$ and $b = 0.5$.
5. Equal to 2.5 Ω: $\dfrac{2.5/a^2}{0.25} = 2.5$, so $a^2 = 4$ and $a = 2$.

**Quick check by options:** only (B) and (D) have b = 0.5; (D) gives $\dfrac{2.5/16}{0.25} = 0.625$ Ω, not 2.5 Ω.
""", nature="NUMERICAL", diff=2, status="OFFICIAL_KEY"))

# ---------------- Two-port ----------------
K.append(Q(TP, 5, "gate-2017-2-21", "ec10-parameters", [("GATE-2017_2", 21, 1)], r"""
For the given 2-port network, the value of transfer impedance $z_{21}$ in ohms is ______

(Network in words: from terminal 1, a 4 Ω resistor goes to an internal node N and a 2 Ω resistor goes from N to terminal 2.
A 2 Ω resistor goes from N down to the common bottom wire (1′–2′). Another 2 Ω resistor connects terminal 1 directly to
terminal 2, bridging the 4 Ω and 2 Ω.)
""", ["2", "3", "4", "1.5"], "B", r"""
**Idea:** $z_{21} = \dfrac{V_2}{I_1}$ with port 2 **open** ($I_2 = 0$).

**Steps:**
1. With port 2 open, the current $I_1$ goes from terminal 1 to N by two paths: the 4 Ω directly, or 2 Ω + 2 Ω through terminal 2 (also 4 Ω).
2. Equal paths, so each carries $I_1/2$; all of $I_1$ then flows down the 2 Ω shunt: $V_N = 2I_1$.
3. Terminal 2 is above N by the drop in its 2 Ω (current $I_1/2$ flowing from 2 to N): $V_2 = V_N + 2 \times \dfrac{I_1}{2} = 3I_1$.
4. $z_{21} = 3$ Ω.

**Trap:** taking $V_2 = V_N$ (ignoring the drop in the 2 Ω between 2 and N) gives 2 Ω.
""", nature="NUMERICAL", diff=2, nat=(3, 3)))

K.append(Q(TP, 5, "gate-2018-19", "ec10-parameters", [("GATE-2018", 19, 1)], r"""
In the two-port network shown, the $h_{11}$ parameter (where $h_{11} = \dfrac{V_1}{I_1}$ when $V_2 = 0$) in ohms is ______
(up to 2 decimal places).

(Network in words: from the + terminal of port 1, a 1 Ω resistor carries $I_1$ to node X. From X, a 1 Ω resistor goes down
to the common bottom wire and another 1 Ω resistor goes to the + terminal of port 2. A current-controlled current source
of value $2I_1$ is connected across this last 1 Ω, pushing current from X towards port 2.)
""", ["0.50", "1.00", "1.50", "0.25"], "A", r"""
**Idea:** short port 2 ($V_2 = 0$); then both the shunt 1 Ω and the X–port 2 branch go from X to ground.

**Steps:**
1. KCL at X: $I_1 = \dfrac{V_X}{1} + \dfrac{V_X}{1} + 2I_1$ (down the shunt, through the 1 Ω to the short, and the source).
2. $2V_X = -I_1$, so $V_X = -0.5I_1$.
3. $V_1 = 1 \times I_1 + V_X = 0.5I_1$.
4. $h_{11} = 0.5$ Ω.

**Trap:** leaving out the dependent source gives $1 + 0.5 = 1.5$ Ω.

**Also remember:** a dependent source can make an input resistance smaller than the series resistor alone (even negative).
""", nature="NUMERICAL", diff=2, nat=(0.49, 0.51)))

# ---------------- Distribution ----------------
K.append(Q(DI, 5, "gate-2024-19", "ps4-systems", [("GATE-2024", 19, 1)], r"""
The figure shows the single line diagram of a 4-bus power network. Branches $b_1$, $b_2$, $b_3$, and $b_4$ have impedances
4z, z, 2z, and 4z per-unit (pu), respectively, where $z = r + jx$, with $r > 0$ and $x > 0$. The current drawn from each
load bus (marked as arrows) is equal to I pu, where $I \ne 0$. If the network is to operate with minimum loss, the branch
that should be opened is

(Network in words: a ring of four buses. The source bus S is at the top. $b_1$ joins S to load bus L (left), $b_2$ joins S
to load bus R (right), $b_3$ joins L to load bus D (bottom) and $b_4$ joins R to D. Each of L, R and D draws I.)
""", ["$b_1$", "$b_2$", "$b_3$", "$b_4$"], "C", r"""
**Idea:** opening one branch makes the ring radial; loss $= \sum I_{branch}^2 r_{branch}$. Try each case (work in units of $I^2r$).

**Steps:**
1. Open $b_1$: path S–R–D–L. $b_2$ carries 3I (r ×1), $b_4$ carries 2I (×4), $b_3$ carries I (×2): $9 + 16 + 2 = 27$.
2. Open $b_2$: path S–L–D–R. $b_1$: 3I (×4) = 36; $b_3$: 2I (×2) = 8; $b_4$: I (×4) = 4. Total 48.
3. Open $b_3$: S–L via $b_1$ carries I (×4) = 4; S–R–D via $b_2$ carries 2I (×1) = 4, $b_4$ carries I (×4) = 4. Total **12**.
4. Open $b_4$: $b_1$ carries 2I (×4) = 16; $b_3$ carries I (×2) = 2; $b_2$ carries I (×1) = 1. Total 19.
5. Least loss when $b_3$ is opened.

**Trap:** opening the branch with the largest impedance is not the rule; what matters is how much current each remaining branch must carry.
""", nature="NUMERICAL", diff=2))

# ---------------- Load flow / Y-bus ----------------
K.append(Q(LF, 5, "gate-2012-9", "ps9-ybus", [("GATE-2012", 9, 1)], r"""
The bus admittance matrix of a three-bus three-line system is
$Y = j\begin{bmatrix} -13 & 10 & 5 \\ 10 & -18 & 10 \\ 5 & 10 & -13 \end{bmatrix}$.
If each transmission line between the two buses is represented by an equivalent π-network, the magnitude of the shunt
susceptance of the line connecting bus 1 and 2 is
""", ["4", "2", "1", "0"], "B", r"""
**Idea:** the sum of a row of $Y_{bus}$ is the total shunt admittance at that bus (the series parts cancel). Each line puts
half its shunt susceptance (B/2) at each end.

**Steps:**
1. Row sums: bus 1: $-13 + 10 + 5 = 2$; bus 2: $10 - 18 + 10 = 2$; bus 3: $5 + 10 - 13 = 2$ (all j, capacitive).
2. So $\dfrac{B_{12}}2 + \dfrac{B_{13}}2 = 2$, $\dfrac{B_{12}}2 + \dfrac{B_{23}}2 = 2$, $\dfrac{B_{13}}2 + \dfrac{B_{23}}2 = 2$.
3. Symmetric solution: each $\dfrac B2 = 1$, so each line's shunt susceptance $B = 2$.

**Trap:** answering 1 gives only the half (one end) of the π-network; the line's shunt susceptance is the total, 2.

**Note:** answer solved by us (no official key in our copy).
""", nature="NUMERICAL", diff=2))

K.append(Q(LF, 5, "gate-2015-s2-27", "ps9-ybus", [("GATE-2015", "S2-Q27", 1)], r"""
A 3-bus power system network consists of 3 transmission lines. The bus admittance matrix of the uncompensated system is
$\begin{bmatrix} -j6 & j3 & j4 \\ j3 & -j7 & j5 \\ j4 & j5 & -j8 \end{bmatrix}$ pu.
If the shunt capacitance of all transmission lines is 50% compensated, the imaginary part of the 3rd row 3rd column element
(in pu) of the bus admittance matrix after compensation is
""", ["−j7.0", "−j8.5", "−j7.5", "−j9.0"], "B", r"""
**Idea:** row sum = shunt admittance at the bus.

**Steps:**
1. Row 3: $-8 + 4 + 5 = +1$: the lines give $+j1$ of charging at bus 3.
2. 50% compensation removes half: $+j0.5$ is cancelled (by shunt reactors).
3. $Y_{33}$ new $= -j8 - j0.5 = -j8.5$.

**Trap:** adding 0.5 instead of taking it away gives −j7.5.
""", nature="NUMERICAL", diff=2, status="OFFICIAL_KEY"))

K.append(Q(LF, 5, "gate-2017-1-10", "ps9-ybus", [("GATE-2017_1", 10, 1)], r"""
A 3-bus power system is shown in the figure below, where the diagonal elements of Y-bus matrix are: $Y_{11} = -j12$ pu,
$Y_{22} = -j15$ pu and $Y_{33} = -j7$ pu. The per unit values of the line reactances p, q and r shown in the figure are

(Figure in words: three lines, no shunt elements. Bus 1–Bus 2 has reactance jq, Bus 2–Bus 3 has jp, Bus 1–Bus 3 has jr.)
""", ["p = −0.2, q = −0.1, r = −0.5", "p = 0.2, q = 0.1, r = 0.5", "p = −5, q = −10, r = −2", "p = 5, q = 10, r = 2"], "B", r"""
**Idea:** with no shunts, $Y_{ii}$ is the sum of the admittances of the lines at bus i; a line of reactance jx has admittance $-j/x$.

**Steps:**
1. $\dfrac1q + \dfrac1r = 12$, $\dfrac1q + \dfrac1p = 15$, $\dfrac1r + \dfrac1p = 7$.
2. Add all three: $2\left(\dfrac1p + \dfrac1q + \dfrac1r\right) = 34$, so the sum is 17.
3. $\dfrac1p = 17 - 12 = 5$, $\dfrac1q = 17 - 7 = 10$, $\dfrac1r = 17 - 15 = 2$.
4. $p = 0.2$, $q = 0.1$, $r = 0.5$ pu.

**Trap:** (D) gives the admittances, not the reactances; (A) and (C) have the wrong sign.
""", nature="NUMERICAL", diff=2))

K.append(Q(LF, 5, "gate-2017-2-15", "ps9-ybus", [("GATE-2017_2", 15, 1)], r"""
The figure shows the per-phase representation of a phase-shifting transformer connected between buses 1 and 2, where α is
a complex number with non-zero real and imaginary parts. (Figure in words: bus 1, a series impedance Z, then an ideal
transformer of ratio 1 : α, then bus 2.) For the given circuit, $Y_{bus}$ and $Z_{bus}$ are bus admittance matrix and bus
impedance matrix, respectively, each of size 2 × 2. Which one of the following statements is true?
""", ["Both $Y_{bus}$ and $Z_{bus}$ are symmetric", "$Y_{bus}$ is symmetric and $Z_{bus}$ is unsymmetric",
      "$Y_{bus}$ is unsymmetric and $Z_{bus}$ is symmetric", "Both $Y_{bus}$ and $Z_{bus}$ are unsymmetric"], "D", r"""
**Idea:** for an off-nominal transformer with complex ratio α, $Y_{12} = -\dfrac{y}{\alpha^*}$ but $Y_{21} = -\dfrac{y}{\alpha}$.

**Steps:**
1. α complex, so $\alpha \ne \alpha^*$: $Y_{12} \ne Y_{21}$; $Y_{bus}$ is **unsymmetric**.
2. $Z_{bus} = Y_{bus}^{-1}$; the inverse of an unsymmetric 2 × 2 matrix is unsymmetric too.

**Trap:** with a real ratio (ordinary tap changer) both matrices stay symmetric; it is the **phase shift** that breaks symmetry.
""", nature="THEORY", diff=2))

K.append(Q(LF, 5, "gate-2021-9", "ps9-nr", [("GATE-2021", 9, 1)], r"""
Consider a power system consisting of N number of buses. Buses in this power system are categorized into slack bus, PV
buses and PQ buses for load flow study. The number of PQ buses is $N_L$. The balanced Newton-Raphson method is used to
carry out load flow study in polar form. H, S, M, and R are sub-matrices of the Jacobian matrix J as shown below:
$\begin{bmatrix} \Delta P \\ \Delta Q \end{bmatrix} = J\begin{bmatrix} \Delta\delta \\ \Delta V \end{bmatrix}$, where
$J = \begin{bmatrix} H & S \\ M & R \end{bmatrix}$. The dimension of the sub-matrix M is
""", [r"$N_L \times (N - 1)$", r"$(N - 1) \times (N - 1 - N_L)$", r"$N_L \times (N - 1 + N_L)$", r"$(N - 1) \times (N - 1 + N_L)$"], "A", r"""
**Idea:** M links the ΔQ equations (rows) to the Δδ unknowns (columns).

**Steps:**
1. ΔQ equations: only at PQ buses (Q is not specified at PV buses): $N_L$ rows.
2. Δδ unknowns: every bus except the slack: $N - 1$ columns.
3. M is $N_L \times (N - 1)$.

**Also remember:** H is $(N-1)\times(N-1)$, S is $(N-1)\times N_L$, R is $N_L \times N_L$; the whole J is $(N - 1 + N_L)$ square.
""", nature="THEORY", diff=2))

K.append(Q(LF, 5, "gate-2023-28", "ps9-ybus", [("GATE-2023", 28, 1)], r"""
The bus admittance matrix ($Y_{bus}$) of a 3-bus power system is
$\begin{bmatrix} -j15 & j10 & j5 \\ j10 & -j13.5 & j4 \\ j5 & j4 & -j8 \end{bmatrix}$.
Considering that there is no shunt inductor connected to any of the buses, which of the following **can** be true?

(GATE asked which statements can NOT be true, with more than one answer; here it is turned round into a single-answer question.)
""", ["Line charging capacitor of finite value is present in all three lines", "Line charging capacitor of finite value is present in line 2-3 only",
      "Line charging capacitor of finite value is present in line 2-3 only and shunt capacitor of finite value is present in bus 1 only",
      "Line charging capacitor of finite value is present in line 2-3 only and shunt capacitor of finite value is present in bus 3 only"], "D", r"""
**Idea:** row sum of $Y_{bus}$ = total shunt admittance at that bus. With no inductors, every shunt is capacitive (positive j).

**Steps:**
1. Bus 1: $-15 + 10 + 5 = 0$: nothing in shunt at bus 1, so lines 1-2 and 1-3 have no charging and bus 1 has no capacitor (rules out A and C).
2. Bus 2: $10 - 13.5 + 4 = +0.5$: this can only come from line 2-3's charging (half of it, $B_{23}/2 = 0.5$).
3. Bus 3: $5 + 4 - 8 = +1$: line 2-3 gives 0.5, so another **0.5 must be a shunt capacitor at bus 3** (rules out B).
4. Only (D) fits.

**GATE answer:** the statements that can NOT be true are A, B and C.
""", nature="THEORY", diff=3))

# ---------------- Economic dispatch ----------------
K.append(Q(ED, 5, "gate-2007-4", "ps10-eld", [("GATE-2007", 4, 1)], r"""
The incremental cost curves in Rs/MWhr for two generators supplying a common load of 700 MW are shown in the figures. The
maximum and minimum generation limits are also indicated. The optimum generation schedule is:

(Curves in words: Generator A: a straight line from 450 Rs/MWh at 200 MW (its minimum) to 600 Rs/MWh at 450 MW (its
maximum). Generator B: a straight line from 650 Rs/MWh at 150 MW (minimum) to 800 Rs/MWh at 400 MW (maximum).)
""", ["Generator A: 400 MW, Generator B: 300 MW", "Generator A: 350 MW, Generator B: 350 MW",
      "Generator A: 450 MW, Generator B: 250 MW", "Generator A: 425 MW, Generator B: 275 MW"], "C", r"""
**Idea:** load the cheaper machine first; equal incremental cost only matters while both are inside their limits.

**Steps:**
1. Even at its **maximum** (450 MW), A's incremental cost is 600, which is below B's **minimum** cost of 650.
2. So A should run flat out: A = 450 MW.
3. B supplies the rest: $700 - 450 = 250$ MW (inside 150–400 ✓).

**Check:** B at 250 MW costs $650 + 0.6 \times 100 = 710$ Rs/MWh, still above A's 600, so no shift from A to B would help.

**Trap:** forcing equal incremental costs without limits gives A ≈ 542 MW, above its limit.
""", nature="NUMERICAL", diff=2))

K.append(Q(ED, 5, "gate-2012-21", "ps10-eld", [("GATE-2012", 21, 1)], r"""
The figure shows a two-generator system supplying a load of $P_D = 40$ MW, connected at bus 2 (G1 at bus 1 feeds bus 2
through a line; G2 is at bus 2). The fuel cost of generators $G_1$ and $G_2$ are:
$C_1(P_{G1}) = 10{,}000$ Rs/MWh and $C_2(P_{G2}) = 12{,}500$ Rs/MWh, and the loss in the line is
$P_{loss(pu)} = 0.5P^2_{G1(pu)}$, where the loss coefficient is specified in pu on a 100 MVA base. The most economic power
generation schedule in MW is
""", [r"$P_{G1} = 20$, $P_{G2} = 22$", r"$P_{G1} = 22$, $P_{G2} = 20$", r"$P_{G1} = 20$, $P_{G2} = 20$", r"$P_{G1} = 0$, $P_{G2} = 40$"], "A", r"""
**Idea:** with losses, equalise incremental cost × penalty factor: $L_1\lambda_1 = \lambda_2$, $L_1 = \dfrac{1}{1 - \partial P_{loss}/\partial P_{G1}}$.

**Steps:**
1. $\dfrac{\partial P_{loss}}{\partial P_{G1}} = P_{G1}$ (in pu). G2 is at the load bus, so its penalty factor is 1.
2. $\dfrac{10000}{1 - P_{G1}} = 12500$, so $1 - P_{G1} = 0.8$ and $P_{G1} = 0.2$ pu $= 20$ MW.
3. Loss $= 0.5 \times 0.2^2 = 0.02$ pu $= 2$ MW.
4. $P_{G2} = 40 + 2 - 20 = 22$ MW.

**Trap:** (C) forgets that G2 must also cover the 2 MW line loss.
""", nature="NUMERICAL", diff=2))

K.append(Q(ED, 5, "gate-2023-21", "ps10-eld", [("GATE-2023", 21, 1)], r"""
The expressions of fuel cost of two thermal generating units as a function of the respective power generation $P_{G1}$ and
$P_{G2}$ are given as $F_1(P_{G1}) = 0.1aP_{G1}^2 + 40P_{G1} + 120$ Rs/hour ($0 \le P_{G1} \le 350$ MW) and
$F_2(P_{G2}) = 0.2P_{G2}^2 + 30P_{G2} + 100$ Rs/hour ($0 \le P_{G2} \le 300$ MW), where a is a constant. For a given value
of a, optimal dispatch requires the total load of 290 MW to be shared as $P_{G1} = 175$ MW and $P_{G2} = 115$ MW. With the
load remaining unchanged, the value of a is increased by 10% and optimal dispatch is carried out. The changes in $P_{G1}$
and the total cost of generation, F (= F1 + F2) in Rs/hour will be as follows
""", [r"$P_{G1}$ will decrease and F will increase", r"Both $P_{G1}$ and F will increase", r"$P_{G1}$ will increase and F will decrease", r"Both $P_{G1}$ and F will decrease"], "A", r"""
**Idea:** raising a makes unit 1's incremental cost rise faster, so it gets less load; and a cost curve that went up can never give a lower optimum.

**Steps:**
1. $\lambda_1 = 0.2aP_{G1} + 40$, $\lambda_2 = 0.4P_{G2} + 30$.
2. Before: $\lambda_2 = 0.4 \times 115 + 30 = 76$; so unit 1 also runs at 76.
3. With a larger a, at 175 MW unit 1's λ is above 76, so load shifts to unit 2: $P_{G1}$ **decreases**.
4. Every cost value of unit 1 has gone up (for the same output), so the new minimum total cost is **higher**: F increases.

**Trap:** thinking "less load on the dearer unit, so cost falls"; the shift only reduces the **increase**, it cannot undo it.
""", nature="THEORY", diff=2))

K.append(Q(ED, 5, "gate-2024-34", "ps10-eld", [("GATE-2024", 34, 1)], r"""
The incremental cost curves of two generators (Gen A and Gen B) in a plant supplying a common load are shown in the figure.
If the incremental cost of supplying the common load is Rs. 7400 per MWh, then the common load in MW is ______ (rounded
off to the nearest integer).

(Curves in words: Gen A: a straight line from 8000 Rs/MWh at 0 MW to 10000 Rs/MWh at 100 MW (and on to 11200 at 160 MW).
Gen B: a straight line from 6000 Rs/MWh at 0 MW to 10000 Rs/MWh at 100 MW (and on to 12400 at 160 MW).)
""", ["35", "70", "50", "17"], "A", r"""
**Idea:** at the common λ, each unit runs where its own curve equals λ; a unit whose lowest cost is above λ stays at 0.

**Steps:**
1. Gen A starts at 8000 > 7400, so Gen A produces **0 MW**.
2. Gen B: slope $= \dfrac{10000 - 6000}{100} = 40$ Rs/MWh per MW. $6000 + 40P_B = 7400$, so $P_B = 35$ MW.
3. Load $= 0 + 35 = 35$ MW.

**Trap:** extending Gen A's line below zero output gives a negative value; a unit cannot go below 0 MW.
""", nature="NUMERICAL", diff=2, nat=(35, 35)))

# ---------------- HVDC ----------------
K.append(Q(HV, 5, "gate-2007-5", "ps17-hvdc", [("GATE-2007", 5, 1)], r"""
Two regional systems, each having several synchronous generators and loads are interconnected by an ac line and a HVDC link
(in parallel; $P_{dc}$ flows in the link and $P_{ac}$ in the ac line, both from Region 1 to Region 2). Which of the
following statements is true in the steady state:
""", ["Both regions need not have the same frequency",
      "The total power flow between the regions ($P_{ac} + P_{dc}$) can be changed by controlling the HVDC converters alone",
      "The power sharing between the ac line and the HVDC link can be changed by controlling the HVDC converters alone.",
      "The direction of power flow in the HVDC link ($P_{dc}$) cannot be reversed."], "C", r"""
**Idea:** the ac line ties the two regions together (same frequency); the dc link carries whatever power its converters are set to.

**Steps:**
1. (A) false: the ac line keeps both regions in synchronism, so one frequency.
2. (B) false: the total exchange is fixed by generation and load in each region; the converters cannot change it alone.
3. (C) true: changing $P_{dc}$ by converter control simply moves power between the dc link and the ac line.
4. (D) false: reversing the dc voltage polarity (rectifier ↔ inverter) reverses $P_{dc}$.

**Also remember:** fast dc power control in parallel with an ac line is used to damp oscillations on the ac line.
""", nature="THEORY", diff=2))

K.append(Q(HV, 5, "gate-2010-14", "ps17-hvdc", [("GATE-2010", 14, 1)], r"""
Power is transferred from system A to system B by an HVDC link as shown in the figure. If the voltages $V_{AB}$ and
$V_{CD}$ are as indicated in the figure, and $I > 0$, then

(Figure in words: a rectifier at system A has output terminals A (top) and B (bottom); an inverter at system B has dc
terminals C (top) and D (bottom). The top line A–C has the series inductance and resistance and carries current I from A to
C. $V_{AB}$ is A with respect to B, $V_{CD}$ is C with respect to D.)
""", [r"$V_{AB} < 0$, $V_{CD} < 0$, $V_{AB} > V_{CD}$", r"$V_{AB} > 0$, $V_{CD} > 0$, $V_{AB} < V_{CD}$",
      r"$V_{AB} > 0$, $V_{CD} > 0$, $V_{AB} > V_{CD}$", r"$V_{AB} > 0$, $V_{CD} < 0$"], "C", r"""
**Idea:** thyristor current flows one way only; power direction is set by the voltage signs.

**Steps:**
1. Rectifier delivers power with I > 0 leaving A: $V_{AB} > 0$.
2. Inverter **receives** power with I > 0 entering C: $V_{CD} > 0$ too (the inverter's internal emf is opposite to the current, so it absorbs power).
3. Current flows from A to C through the line resistance, so A must be higher: $V_{AB} > V_{CD}$.

**Trap:** (D) thinks "inverter means negative voltage", but with the voltage measured as drawn (C over D) it is positive.
""", nature="THEORY", diff=2))

K.append(Q(HV, 5, "gate-2015-s1-26", "ps17-hvdc", [("GATE-2015", "S1-Q26", 1)], r"""
Consider a HVDC link which uses thyristor based line-commutated converters (System 1 converter on the left, System 2
converter on the right; current I is taken from 1 towards 2 in the top line; $V_1$ and $V_2$ are the dc voltages at the two
ends, top positive). For a power flow of 750 MW from System 1 to System 2, the voltages at the two ends, and the current,
are given by: $V_1 = 500$ kV, $V_2 = 485$ kV and $I = 1.5$ kA. If the direction of power flow is to be reversed (that is,
from System 2 to System 1) without changing the electrical connections, then which one of the following combinations is
feasible?
""", [r"$V_1 = -500$ kV, $V_2 = -485$ kV and $I = 1.5$ kA", r"$V_1 = -485$ kV, $V_2 = -500$ kV and $I = 1.5$ kA",
      r"$V_1 = 500$ kV, $V_2 = 485$ kV and $I = -1.5$ kA", r"$V_1 = -500$ kV, $V_2 = -485$ kV and $I = -1.5$ kA"], "B", r"""
**Idea:** thyristors cannot reverse the current, so power is reversed by reversing **both** voltages; current still flows from the higher to the lower voltage end.

**Steps:**
1. I must stay +1.5 kA (rules out C and D).
2. With I flowing from end 1 to end 2 through the line resistance, $V_1 > V_2$.
3. (A): $-500 > -485$? No. (B): $-485 > -500$ ✓.
4. Now System 2 (at −500 kV, pushing current backwards against its voltage) sends power and System 1 receives it.

**Trap:** (A) reverses the signs but keeps the old sizes, which would drive the current the wrong way.
""", nature="THEORY", diff=2, status="OFFICIAL_KEY"))

print(write())
