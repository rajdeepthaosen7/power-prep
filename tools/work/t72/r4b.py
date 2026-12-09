import sys; sys.path.insert(0, "/home/claude/work/t72")
from lib import Q, write
D = "analog-digital/05-diodes"; T = "analog-digital/06-transistors-amplifiers"

Q(T, 4, "gate-2007-1", "ad6-bjt", [("GATE-2007", 1, 1)],
r"""
The common emitter forward current gain of the transistor shown is $\beta_F = 100$.

![Circuit](fig:q-gate2007-01)

(In words: a **pnp** transistor. Its emitter goes through 1 kΩ to +10 V, its collector goes through 1 kΩ to ground, and its
base goes through 270 kΩ to ground.)

The transistor is operating in
""",
["Saturation region", "Cutoff region", "Reverse active region", "Forward active region"], "D", r"""
**Idea:** Find the base current with the base-emitter loop, then check whether $V_{EC}$ stays above about 0.2 V.

**Steps:**
1. Loop: $10 = I_E(1\text{ k}) + 0.7 + I_B(270\text{ k})$, with $I_E = 101\,I_B$.
2. $9.3 = I_B(101\text{ k} + 270\text{ k}) = I_B \times 371\text{ k}$ → $I_B \approx 25\ \mu$A.
3. $I_C = 100 \times 25\ \mu\text{A} = 2.5$ mA; $I_E \approx 2.5$ mA.
4. $V_E = 10 - 2.5 = 7.5$ V; $V_C = 2.5 \times 1 = 2.5$ V → $V_{EC} = 5$ V (well above 0.2 V).
5. Emitter junction forward, collector junction reverse → **forward active**: option **D**.

**Trap:** Taking it as an npn with the base tied to ground and calling it cut off; the arrow (pointing in) shows a pnp, and grounding its base turns it **on**.

**Also remember:** saturation check: if the calculated $V_{CE}$ (or $V_{EC}$) comes out below about 0.2 V, the transistor is saturated and $I_C < \beta I_B$.
""", nature="NUMERICAL", diff=2)

Q(D, 4, "gate-2007-2", "ad5-zener", [("GATE-2007", 2, 1)],
r"""
The three-terminal linear voltage regulator is connected to a 10 Ω load resistor as shown in the figure. If $V_{in}$ is
10 V, what is the power dissipated in the transistor?

![Series regulator](fig:q-gate2007-02)

(In words: an npn series-pass transistor with its collector at $V_{in} = +10$ V and its emitter feeding $R_L = 10\ \Omega$.
A 1 kΩ resistor from the collector to the base and a 6.6 V Zener from the base to ground hold the base at 6.6 V.)
""",
["0.6 W", "2.4 W", "4.2 W", "5.4 W"], "B", r"""
**Idea:** The Zener fixes the base voltage; the emitter (output) is one $V_{BE}$ below it. Transistor power $= V_{CE} \times I_C$.

**Steps:**
1. $V_{out} = 6.6 - 0.6 = 6$ V (taking $V_{BE} \approx 0.6$ V).
2. $I_L = \dfrac{6}{10} = 0.6$ A ($\approx I_C$).
3. $V_{CE} = 10 - 6 = 4$ V.
4. $P = 4 \times 0.6 = $ **2.4 W**. (With $V_{BE} = 0.7$ V: $V_{out} = 5.9$ V, $I_L = 0.59$ A, $P = 4.1 \times 0.59 \approx 2.42$ W, the same answer.)

**Trap:** Using the load power ($6 \times 0.6 = 3.6$ W) or the full 10 V across the transistor.

**Also remember:** a series regulator wastes $(V_{in} - V_{out})I_L$ in the pass transistor, so its efficiency is about $V_{out}/V_{in}$.
""", nature="NUMERICAL", diff=2)

Q(D, 4, "gate-2008-8", "ad5-diode-circuits", [("GATE-2008", 8, 1)],
r"""
The equivalent circuits of a diode, during forward biased and reverse biased conditions, are shown in the figure.

![Diode model, clipper circuit and four output waveforms](fig:q-gate2008-08)

(In words: forward biased, the diode is a 0.7 V cell in series with $R_f$; reverse biased, it is an open switch. In the
clipper, a source $10\sin\omega t$ feeds, through a series 10 kΩ, an output across a 10 kΩ load. A diode in series with a
5 V cell is also connected across the output.)

If such a diode is used in clipper circuit of figure given above, the output voltage ($v_o$) of the circuit will be
""",
["A sine wave of peak +5 V and −5 V (no clipping)",
 "Clipped at +5.7 V on the positive side, reaching −10 V on the negative side",
 "Flat at +5.7 V on the positive side, reaching −10 V on the negative side (clipped earlier)",
 "Reaching +10 V on the positive side, clipped at −5.7 V on the negative side"], "A", r"""
**Idea:** First find what the output would be with the diode branch removed, then see if it ever reaches the diode's turn-on level ($5 + 0.7 = 5.7$ V).

**Steps:**
1. Without the diode: two equal 10 kΩ resistors halve the input → $v_o = 5\sin\omega t$, peak ±5 V.
2. The diode branch needs $5.7$ V to conduct. The output never goes above 5 V, so the diode **never** conducts.
3. On the negative side the diode is reverse biased anyway.
4. Output = plain sine of ±5 V: option **A**.

**Trap:** Forgetting the 10 kΩ load and taking the full 10 V peak; then the circuit seems to clip at 5.7 V (B or C).

**Also remember:** a shunt clipper's level = battery voltage + cut-in voltage, but only if the unclipped output can reach it.
""", diff=2)

Q(D, 4, "gate-2010-22", "ad5-diode-circuits", [("GATE-2010", 22, 1)],
r"""
Assuming that the diodes in the given circuit are ideal, the voltage $V_o$ is

![Circuit](fig:q-gate2010-22)

(In words: a node X is fed from a 10 V source through a diode pointing into X, and from a 15 V source through a diode
pointing towards X in series with 10 kΩ. From X two 10 kΩ resistors in series go to ground; $V_o$ is their middle point.)
""",
["4 V", "5 V", "7.5 V", "12.12 V"], "B", r"""
**Idea:** Assume one diode is off, solve, then check the assumption.

**Steps:**
1. Assume the 10 V diode is off. The 15 V source drives 10 kΩ + 20 kΩ: $I = \dfrac{15}{30\text{ k}} = 0.5$ mA.
2. Node X: $V_X = 0.5\text{ mA} \times 20\text{ k} = 10$ V.
3. Check the 10 V diode: anode 10 V, cathode 10 V → zero voltage across it, so it does not conduct (assumption holds).
4. $V_o = V_X/2 = $ **5 V**.

**Trap:** Letting the 15 V source drive X straight to 15 V and halving it to 7.5 V; the 10 kΩ series resistor drops 5 V.

**Also remember:** with ideal diodes, the diode with the higher anode voltage (in a diode OR) wins; check every "on" diode carries forward current and every "off" diode is reverse biased.
""", nature="NUMERICAL", diff=2)

Q(T, 4, "gate-2014-s2-22", "ad6-bjt", [("GATE-2014", "S2-Q22", 1)],
r"""
The transistor in the given circuit should always be in active region. Take $V_{CE(sat)} = 0.2$ V, $V_{BE} = 0.7$ V. The
maximum value of $R_c$ in Ω which can be used, is ______.

![Circuit](fig:q-gate2014-s2-22)

(In words: a 5 V source drives the base through $R_s = 2$ kΩ; the emitter is grounded; the collector goes through $R_c$
to a separate 5 V supply; $\beta = 100$.)
""",
["2.23", "11.2", "22.3", "223"], "C", r"""
**Idea:** The base current is fixed by the base loop, so $I_C = \beta I_B$ is fixed. The bigger $R_c$, the lower $V_{CE}$; stop when $V_{CE}$ hits 0.2 V.

**Steps:**
1. $I_B = \dfrac{5 - 0.7}{2\text{ k}} = \dfrac{4.3}{2000} = 2.15$ mA.
2. $I_C = 100 \times 2.15 = 215$ mA $= 0.215$ A.
3. Edge of saturation: $5 - 0.215R_c = 0.2$ → $R_c = \dfrac{4.8}{0.215}$.
4. Hand division: $0.215 \times 22 = 4.73$, remainder 0.07 → $0.07/0.215 \approx 0.33$ → $R_c \approx$ **22.3 Ω**.

**Trap:** Using 5 V instead of $5 - 0.2 = 4.8$ V (gives 23.3 Ω), or forgetting to multiply by $\beta$.

**Also remember:** larger $R_c$ (or larger base drive) pushes a BJT into saturation.
""", nature="NUMERICAL", diff=2, nat=(22, 23))

Q(D, 4, "gate-2014-s2-23", "ad5-zener", [("GATE-2014", "S2-Q23", 1)],
r"""
The sinusoidal ac source in the figure has an rms value of $\dfrac{20}{\sqrt2}$ V. Considering all possible values of
$R_L$, the minimum value of $R_s$ in Ω to avoid burnout of the Zener diode is ______.

![Bridge rectifier, capacitor, Rs and Zener](fig:q-gate2014-s2-23)

(In words: a bridge rectifier with a capacitor across its output; from there $R_s$ feeds a 5 V, 1/4 W Zener with the load
$R_L$ in parallel.)
""",
["100", "250", "300", "400"], "C", r"""
**Idea:** The worst case for the Zener is **no load** ($R_L = \infty$): all the current through $R_s$ goes into the Zener.

**Steps:**
1. Peak of the source: $\dfrac{20}{\sqrt2} \times \sqrt2 = 20$ V; the capacitor holds the rectified output at about 20 V (ideal diodes).
2. Largest Zener current allowed: $I_{Z,max} = \dfrac{P}{V_Z} = \dfrac{0.25}{5} = 50$ mA.
3. No load: $I = \dfrac{20 - 5}{R_s} \le 0.05$ → $R_s \ge \dfrac{15}{0.05} = $ **300 Ω**.

**Trap:** Using the rms value ($14.1$ V) instead of the peak held by the capacitor.

**Also remember:** design $R_s$ for the **maximum** input and **minimum** load current (Zener current is then largest).
""", nature="NUMERICAL", diff=2, nat=(300, 300))

Q(T, 4, "gate-2015-s1-24", "ad6-bjt", [("GATE-2015", "S1-Q24", 1)],
r"""
In the given circuit, the silicon transistor has $\beta = 75$ and a collector voltage $V_C = 9$ V. Then the ratio of $R_B$
and $R_C$ is ______.

![Collector-feedback bias](fig:q-gate2015-s1-24)

(In words: collector-to-base feedback bias. $R_C$ goes from 15 V to the collector; $R_B$ goes from the collector to the
base; the emitter is grounded.)
""",
["75", "105", "125", "150"], "B", r"""
**Idea:** $R_C$ carries both the collector current and the base current ($I_E = (\beta+1)I_B$), and $R_B$ takes its current from the collector at 9 V.

**Steps:**
1. Base current: $I_B = \dfrac{9 - 0.7}{R_B} = \dfrac{8.3}{R_B}$.
2. Current in $R_C$: $\dfrac{15 - 9}{R_C} = \dfrac{6}{R_C} = (\beta + 1)I_B = 76 \times \dfrac{8.3}{R_B}$.
3. $\dfrac{R_B}{R_C} = \dfrac{76 \times 8.3}{6} = \dfrac{630.8}{6} \approx$ **105**.

**Trap:** Taking only $\beta I_B$ through $R_C$ (gives about 104) is close; using 9 V instead of $9 - 0.7$ gives 114. The official range is 100 to 110.

**Also remember:** collector-feedback bias is more stable than fixed bias: if $I_C$ rises, $V_C$ falls, which cuts $I_B$.
""", nature="NUMERICAL", diff=2, status="OFFICIAL_KEY", nat=(100, 110))

Q(D, 4, "gate-2015-s2-18", "ad5-diode-circuits", [("GATE-2015", "S2-Q18", 1)],
r"""
In the following circuit, the input voltage $V_{in}$ is $100\sin(100\pi t)$. For $100\pi RC = 50$, the average voltage
across $R$ (in Volts) under steady-state is nearest to

![Voltage doubler](fig:q-gate2015-s2-18)

(In words: a full-wave voltage doubler: two diodes and two equal capacitors $C$ in series, with the source between the
diode junction and the capacitor junction; the load $R$ is across both capacitors.)
""",
["100", "31.8", "200", "63.6"], "C", r"""
**Idea:** In a doubler each capacitor charges to the peak $V_m$ on alternate half cycles; the load sees both in series, $2V_m$, if $RC$ is large.

**Steps:**
1. $V_m = 100$ V.
2. $\omega RC = 100\pi RC = 50$ → $RC = 50/314 \approx 0.16$ s, eight times the 20 ms period → very little ripple.
3. Output $\approx 2V_m = $ **200 V**.

**Trap:** 63.6 V is $2V_m/\pi$, the average of a full-wave rectifier with **no** capacitor.

**Also remember:** a half-wave doubler and a full-wave doubler both give $2V_m$ at no load; a capacitor filter pushes the dc output towards the peak.
""", nature="NUMERICAL", diff=2, status="OFFICIAL_KEY")

Q(T, 4, "gate-2015-s2-22", "ad6-bjt", [("GATE-2015", "S2-Q22", 1)],
r"""
In the following circuit, the transistor is in active mode and $V_C = 2$ V. To get $V_C = 4$ V, we replace $R_C$ with
$R_C'$. Then the ratio $R_C'/R_C$ is ______.

![Fixed-bias circuit](fig:q-gate2015-s2-22)

(In words: fixed bias from +10 V: $R_B$ from +10 V to the base, $R_C$ from +10 V to the collector ($V_C$), emitter grounded.)
""",
["0.5", "0.75", "1.33", "2"], "B", r"""
**Idea:** In fixed bias, $I_B = (10 - 0.7)/R_B$ does not depend on $R_C$. In active mode $I_C = \beta I_B$, so $I_C$ stays the same when $R_C$ changes.

**Steps:**
1. Drop across $R_C$ now: $10 - 2 = 8$ V $= I_CR_C$.
2. Needed drop: $10 - 4 = 6$ V $= I_CR_C'$.
3. Same $I_C$ → $\dfrac{R_C'}{R_C} = \dfrac68 = $ **0.75**.

**Trap:** Taking the ratio of collector voltages, $4/2 = 2$.

**Also remember:** this works only while the transistor stays in the active region (a smaller $R_C$ keeps it further from saturation).
""", nature="NUMERICAL", diff=1, status="OFFICIAL_KEY", nat=(0.74, 0.76))

Q(D, 4, "gate-2017-1-14", "ad5-diode-circuits", [("GATE-2017_1", 14, 1)],
r"""
For the circuit shown in the figure below, assume that diodes $D_1$, $D_2$ and $D_3$ are ideal.

![Circuit](fig:q-gate2017-1-14)

(In words: source $v(t) = \pi\sin(100\pi t)$ V in series with a resistor $R$ (voltage $v_1$, + on the source side), then
two antiparallel diodes $D_1$ (forward towards the load) and $D_2$ (forward back towards the source), then a load $R$
with voltage $v_2$. $D_3$ is across the load, pointing up (it conducts when $v_2$ would go negative).)

The DC components of voltages $v_1$ and $v_2$, respectively are
""",
["0 V and 1 V", "−0.5 V and 0.5 V", "1 V and 0.5 V", "1 V and 1 V"], "B", r"""
**Idea:** Work out each half cycle, then average. The average of $V_m\sin$ over a half cycle is $\dfrac{2V_m}{\pi}$ per half cycle, that is $\dfrac{V_m}{\pi}$ over the full cycle.

**Steps:**
1. Positive half: $D_1$ on, $D_3$ off → two equal $R$ share the voltage: $v_1 = v_2 = \dfrac{v}{2}$ (peak $\pi/2$).
2. Negative half: $D_2$ on and $D_3$ on (it shorts the load) → $v_2 = 0$, $v_1 = v$ (peak $-\pi$).
3. DC of $v_2$: $\dfrac{1}{2\pi}\left(\dfrac{\pi}{2} \times 2\right) = \dfrac{\pi}{2\pi} = 0.5$ V.
4. DC of $v_1$: $\dfrac{1}{2\pi}\left(\dfrac{\pi}{2} \times 2 - \pi \times 2\right) = \dfrac{\pi - 2\pi}{2\pi} = -0.5$ V.
5. Option **B**.

**Trap:** Thinking the antiparallel pair blocks the negative half; $D_2$ lets it through, and $D_3$ dumps it.

**Also remember:** $\int_0^\pi \sin\theta\,d\theta = 2$; the amplitude $\pi$ is chosen so the answers are clean.
""", nature="NUMERICAL", diff=2)

Q(T, 4, "gate-2020-25", "ad6-mosfet-feedback", [("GATE-2020", 25, 1)],
r"""
The cross-section of a metal-oxide-semiconductor structure is shown schematically. Starting from an uncharged condition, a
bias of +3 V is applied to the gate contact with respect to the body contact. The charge inside the silicon dioxide layer
is then measured to be $+Q$. The total charge contained within the dashed box shown, upon application of bias, expressed as
a multiple of $Q$ (absolute value in Coulombs, rounded off to the nearest integer) is ______.

(In words: the dashed box encloses the whole stack: gate metal, silicon dioxide, silicon and the body contact.)
""",
["0", "1", "2", "3"], "A", r"""
**Idea:** Charge is conserved. The bias source only **moves** charge from one contact to the other; both contacts and everything between them are inside the box.

**Steps:**
1. Before bias the structure is neutral: total charge 0.
2. The source takes some charge from the body side and puts the same amount on the gate side (both inside the box).
3. Whatever the split (gate, oxide $+Q$, silicon), the total inside the box stays **0**.

**Trap:** Adding up only the charges you can name (gate +, oxide $+Q$) and forgetting the equal negative charge in the silicon.

**Also remember:** a MOS structure is a capacitor: equal and opposite charges on the two sides of the oxide.
""", diff=2, nat=(0, 0))

Q(D, 4, "gate-2021-24", "ad5-diode-circuits", [("GATE-2021", 24, 1)],
r"""
In the circuit shown, the input $V_i$ is a sinusoidal AC voltage having an RMS value of $230\text{ V} \pm 20\%$. The
worst-case peak-inverse voltage seen across any diode is ______ V. (Round off to 2 decimal places.)

![Bridge rectifier with capacitor filter](fig:q-gate2021-24)

(In words: a four-diode bridge rectifier feeding a capacitor $C$ with a load $R$ across it.)
""",
["276.00", "325.27", "390.32", "780.64"], "C", r"""
**Idea:** In a bridge, each off diode sees the peak input $V_m$ (the capacitor does not change that for a bridge). Worst case = highest input.

**Steps:**
1. Highest rms: $230 \times 1.2 = 276$ V.
2. Peak: $276 \times \sqrt2 = 276 \times 1.4142$.
3. $276 \times 1.4 = 386.4$ and $276 \times 0.0142 = 3.92$ → $V_m = 390.32$ V.
4. PIV $= V_m = $ **390.32 V**.

**Trap:** Using $2V_m$ (780.64 V): that is the PIV of a **centre-tap** rectifier, or of a half-wave rectifier with a capacitor.

**Also remember:** PIV: half-wave with C → $2V_m$; centre-tap → $2V_m$; bridge → $V_m$.
""", nature="NUMERICAL", diff=1, nat=(390, 391))

Q(D, 4, "gate-2022-25", "ad5-diode-circuits", [("GATE-2022", 25, 1)],
r"""
For the circuit shown below with ideal diodes, the output will be

![Circuit](fig:q-gate2022-25)

(In words: the + input terminal goes through $D_1$ (pointing towards the output) to the + output terminal; $R_1$ is across
the output; the − output terminal returns through $D_2$ (pointing towards the input) to the − input terminal.)
""",
[r"$V_{out} = V_{in}$ for $V_{in} > 0$", r"$V_{out} = V_{in}$ for $V_{in} < 0$", r"$V_{out} = -V_{in}$ for $V_{in} > 0$", r"$V_{out} = -V_{in}$ for $V_{in} < 0$"],
"A", r"""
**Idea:** Both diodes are in the **same** current loop, pointing the same way round it. Current can flow round the loop only in one direction.

**Steps:**
1. $V_{in} > 0$: current leaves the + terminal, goes forward through $D_1$, down through $R_1$, and back forward through $D_2$ → both on → $V_{out} = V_{in}$.
2. $V_{in} < 0$: the loop current would have to go backwards through both diodes → both off → $V_{out} = 0$.
3. Option **A** (a half-wave rectifier with a diode in each line).

**Trap:** Treating $D_2$ as a separate path; it is in series with $D_1$ through $R_1$.

**Also remember:** two series diodes in one loop act as one diode (with ideal diodes); with real diodes the drop doubles.
""", diff=1)

Q(D, 4, "gate-2026-33", "ad5-zener", [("GATE-2026", 33, 1)],
r"""
In the linear regulator circuit shown, the base to emitter voltage $V_{BE}$ of the BJT is 0.6 V. The Zener diode clamps the
base voltage to 5.4 V. Ignore the biasing current of the Zener diode and BJT. The maximum possible efficiency of the
regulator circuit is ______ % (Round off to one decimal place)

![Series regulator](fig:q-gate2026-33)

(In words: a 10 V source; an npn pass transistor with collector at 10 V and emitter feeding a 100 mA load $I_L$; the base is
fed from 10 V through 5 kΩ and held at 5.4 V by the Zener.)
""",
["4.8", "48.0", "54.0", "60.0"], "B", r"""
**Idea:** Efficiency = output power / input power. With bias currents ignored, the same current $I_L$ flows from the 10 V source and into the load.

**Steps:**
1. $V_{out} = 5.4 - 0.6 = 4.8$ V.
2. $\eta = \dfrac{V_{out} I_L}{V_{in} I_L} = \dfrac{4.8}{10} = 0.48 = $ **48.0 %**.

**Trap:** Using the Zener voltage (5.4 V → 54 %) as the output.

**Also remember:** a linear series regulator can never beat $V_{out}/V_{in}$; switching regulators do much better.
""", nature="NUMERICAL", diff=1, nat=(48, 48))

if __name__ == "__main__":
    print(write(dry="--dry" in sys.argv))
