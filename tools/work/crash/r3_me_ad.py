from r3_lib import Q
IT = ("measurements", "04-instrument-transformers")
CR = ("measurements", "05-cro-digital")
SQ = ("analog-digital", "03-sequential-circuits")

# ---------------- instrument transformers ----------------
Q(IT, "gate-2015-s1-33", "me4-ct", [("GATE-2015", "S1-Q33", 1)],
  "The primary mmf is least affected by the secondary terminal conditions in a",
  ["power transformer", "potential transformer", "current transformer", "distribution transformer"], "C",
  """**Idea:** A CT primary is in **series** with the line; its current is fixed by the line load, not by the CT secondary.

**Steps:** So the primary mmf ($N_1I_1$) is set by the line → **current transformer**. In the others, secondary load changes the primary current.

**Trap:** In a PT (like a power transformer) the primary current follows the secondary burden.

**Also remember:** that is why a CT secondary must never be opened.""",
  asked=["GATE 1997 Q1.8 (CT primary current is dictated by the load current)"])

Q(IT, "gate-2019-23", "me4-ct", [("GATE-2019", 23, 1)],
  "The total impedance of the secondary winding, leads, and burden of a 5 A CT is 0.01 Ω. If the fault current is 20 times the rated primary current of the CT, the VA output of the CT is",
  ["1", "5", "20", "100"], "D",
  """**Idea:** VA $= I_s^2Z$.

**Steps:** Secondary current $= 20\\times5 = 100$ A. VA $= 100^2\\times0.01 = $ **100 VA**.

**Trap:** Using 5 A gives 0.25 VA (the normal burden).

**Also remember:** heavy fault currents can saturate the CT.""", nature="NUMERICAL", typ="NAT", nat=(100, 100))

Q(IT, "uto-2025-54", "me4-ct", [("UTO-2025", 54, 1)],
  "A 100 : 5 current transformer is used in conjunction with a 5 A ammeter. If the ammeter reads 2.5 A, the line current will be",
  ["25 A", "50 A", "100 A", "200 A"], "B",
  """**Idea:** Line current = ammeter reading × CT ratio.

**Steps:** $2.5\\times\\dfrac{100}{5} = $ **50 A**.

**Trap:** Dividing by the ratio.

**Also remember:** ratio error and phase angle error make the real ratio differ slightly from the nominal one.""", nature="NUMERICAL", status="UNVERIFIED")

Q(IT, "gate-2024-23", "me4-pt", [("GATE-2024", 23, 1)],
  "Match the instrument transformers X) Current Transformer (CT) and Y) Potential Transformer (PT) with the features P) Primary is connected in parallel to the grid, Q) Open circuited secondary is not desirable, R) Primary current is the line current, S) Secondary burden affects the primary current.",
  ["X matches with P and Q; Y matches with R and S", "X matches with P and R; Y matches with Q and S", "X matches with Q and R; Y matches with P and S", "X matches with R and S; Y matches with P and Q"], "C",
  """**Idea:** CT in series, PT in parallel.

**Steps:** CT: primary current is the line current (R); open secondary is dangerous (Q). PT: primary across the grid (P); its primary current changes with burden (S). **X–Q, R; Y–P, S.**

**Trap:** A PT secondary must not be **shorted**; a CT secondary must not be **opened**.

**Also remember:** CT secondary rated 5 A or 1 A; PT secondary 110 V.""", status="UNVERIFIED")

# ---------------- CRO and digital instruments ----------------
Q(CR, "gate-2014-s1-20", "me5-cro", [("GATE-2014", "S1-Q20", 1)],
  "In an oscilloscope screen, linear sweep is applied at the",
  ["vertical axis", "horizontal axis", "origin", "both horizontal and vertical axis"], "B",
  """**Idea:** The time base moves the spot left to right at a constant speed.

**Steps:** A **sawtooth** (linear ramp) on the **horizontal (X) plates** → $x \\propto t$, so the screen shows $v(t)$ against time.

**Trap:** The signal goes on the vertical plates.

**Also remember:** the fast flyback of the sawtooth is blanked.""")

Q(CR, "gate-2017-2-9", "me5-cro", [("GATE-2017_2", 9, 1)],
  "A stationary closed Lissajous pattern on an oscilloscope has 3 horizontal tangencies and 2 vertical tangencies for a horizontal input with frequency 3 kHz. The frequency of the vertical input is",
  ["1.5 kHz", "2 kHz", "3 kHz", "4.5 kHz"], "D",
  """**Idea:** $\\dfrac{f_y}{f_x} = \\dfrac{\\text{horizontal tangencies}}{\\text{vertical tangencies}}$.

**Steps:** $f_y = 3\\times\\dfrac32 = $ **4.5 kHz**.

**Trap:** Inverting the ratio gives 2 kHz.

**Also remember:** a horizontal line touches the pattern at the peaks of the **vertical** signal, so more horizontal tangencies → higher $f_y$.""", nature="NUMERICAL")

Q(CR, "gate-2009-4", "me5-cro", [("GATE-2009", 4, 1)],
  "The two inputs of a CRO are fed with two stationary periodic signals. In the X-Y mode, the screen shows a figure which changes from ellipse to circle and back to ellipse with its major axis changing orientation slowly and repeatedly. The following inference can be made from this.",
  ["The signals are not sinusoidal", "The amplitudes of the signals are very close but not equal", "The signals are sinusoidal with their frequencies very close but not equal", "There is a constant but small phase difference between the signals"], "C",
  """**Idea:** Two sines of equal frequency give a **fixed** ellipse whose shape depends on the phase difference.

**Steps:** A shape that keeps changing means the phase difference keeps drifting → frequencies **very close but not equal** (sinusoidal, since it is an ellipse/circle).

**Trap:** A constant phase difference gives a still figure.

**Also remember:** the pattern cycles once per $1/|f_1 - f_2|$ seconds.""")

Q(CR, "gate-2002-1-4", "me5-cro", [("GATE-2002", "1.4", 1), ("AEPHE-2024", 42, 1)],
  "Two in-phase, 50 Hz sinusoidal waveforms of unit amplitude are fed into channel 1 and channel 2 respectively of an oscilloscope. Assuming that the voltage scale, time scale and other settings are exactly the same for both the channels, what would be observed if the oscilloscope is operated in X-Y mode?",
  ["A circle of unit radius", "An ellipse", "A parabola", "A straight line inclined at 45° with respect to the x-axis"], "D",
  """**Idea:** In X-Y mode, $x = \\sin\\omega t$ and $y = \\sin\\omega t$.

**Steps:** $y = x$ → a **straight line at 45°**.

**Trap:** A circle needs 90° phase difference.

**Also remember:** phase angle from an ellipse: $\\sin\\phi = \\dfrac{y_0}{y_{max}}$ (intercept ÷ peak).""", status="UNVERIFIED")

Q(CR, "gate-2017-1-12", "me5-cro", [("GATE-2017_1", 12, 1)],
  "The slope and level detector circuit in a CRO has a delay of 100 ns. The start-stop sweep generator has a response time of 50 ns. In order to display correctly, a delay line of",
  ["150 ns has to be inserted into the y-channel", "150 ns has to be inserted into the x-channel", "150 ns has to be inserted into both x and y channels", "100 ns has to be inserted into both x and y channels"], "A",
  """**Idea:** The sweep starts only $100 + 50 = 150$ ns after the trigger event.

**Steps:** Delay the **signal (y-channel)** by **150 ns** so its leading edge reaches the screen after the sweep has started.

**Trap:** Delaying x makes it worse.

**Also remember:** this delay line lets you see the edge that triggered the sweep.""")

Q(CR, "gate-1999-1-7", "me5-digital", [("GATE-1999", "1.7", 1)],
  "A single channel digital storage oscilloscope uses a 10 bit, $10^7$ samples per second Analog-to-Digital Converter. For a 100 kHz sine wave input, the number of samples taken per cycle of the input will be",
  ["$10^7$", "$10^4$", "$10^3$", "$10^2$"], "D",
  """**Idea:** Samples per cycle = sampling rate ÷ signal frequency.

**Steps:** $10^7/10^5 = $ **$10^2$**. (The 10 bits give vertical resolution, not samples.)

**Trap:** Using $2^{10}$.

**Also remember:** Nyquist needs more than 2 samples per cycle; DSOs use ~10 or more.""", nature="NUMERICAL")

Q(CR, "forest-2025-20", "me5-digital", [("FOREST-2025", 20, 1)],
  "In a $3\\frac12$-digit voltmeter, the largest number that can be read is",
  ["9999", "0999", "1999", "5999"], "C",
  """**Idea:** "Half digit" = the leading digit can show only 0 or 1.

**Steps:** Three full digits (0–9) plus a leading 1 → **1999**.

**Trap:** 9999 is a 4-digit display.

**Also remember:** resolution $= 1/10^n$ of the range, $n$ = number of full digits (0.001 on a 1 V range for $3\\frac12$ digits).""")

Q(CR, "gate-1995-1-17", "me5-digital", [("GATE-1995", "1.17", 1)],
  "A 3 digit, 2 V full scale dual slope ADC has its integration time set to 300 ms. If the input to the ADC is $(1 + \\sin314t)$ V, then the ADC output will be",
  ["1.000", "1.999", "1.414", "1.500"], "A",
  """**Idea:** A dual-slope ADC measures the **average** over the integration time.

**Steps:** 314 rad/s = 50 Hz; 300 ms = 15 full cycles → the sine averages to zero. Output **1.000**.

**Trap:** Adding the peak (2) or rms of the sine.

**Also remember:** integration time = multiple of 20 ms rejects 50 Hz hum (normal-mode rejection).""", nature="NUMERICAL")

# ---------------- sequential circuits ----------------
Q(SQ, "gate-2002-1-10", "ad3-flip-flops", [("GATE-2002", "1.10", 1)],
  "The frequency of the clock signal applied to a rising edge triggered D flip-flop is 10 kHz. The $\\bar Q$ output is connected back to D. The frequency of the signal available at Q is",
  ["10 kHz", "2.5 kHz", "20 kHz", "5 kHz"], "D",
  """**Idea:** $D = \\bar Q$ → the flip-flop toggles on every rising edge (a T flip-flop with T = 1).

**Steps:** Two clock edges give one full output cycle → $10/2 = $ **5 kHz**.

**Trap:** 2.5 kHz needs two stages.

**Also remember:** each toggling stage divides frequency by 2.""", nature="NUMERICAL")

Q(SQ, "gate-2005-26", "ad3-flip-flops", [("GATE-2005", 26, 1)],
  "A D flip-flop has its D input driven by an XOR gate whose inputs are an external input X and the flip-flop output Q. The circuit works as a",
  ["JK flip-flop", "Clocked RS flip-flop", "T flip-flop", "Ring counter"], "C",
  """**Idea:** $Q^+ = D = X \\oplus Q$.

**Steps:** X = 0 → $Q^+ = Q$ (hold); X = 1 → $Q^+ = \\bar Q$ (toggle): a **T flip-flop**.

**Trap:** A JK needs two inputs.

**Also remember:** JK with J = K = T is also a T flip-flop.""", status="UNVERIFIED")

Q(SQ, "gate-2004-19", "ad3-flip-flops", [("GATE-2004", 19, 1)],
  "A digital circuit made of two inverters connected in a loop (the output of each feeds the input of the other) will act as",
  ["a bistable multi-vibrator", "an astable multi-vibrator", "a monostable multi-vibrator", "an oscillator"], "A",
  """**Idea:** Two inversions around the loop = positive feedback with no net inversion.

**Steps:** Either state (0-1 or 1-0) holds itself forever: two stable states → **bistable** (a basic latch / memory cell).

**Trap:** An odd number of inverters (ring) would oscillate.

**Also remember:** SRAM cells are exactly this pair of inverters.""")

Q(SQ, "gate-2024-25", "ad3-flip-flops", [("GATE-2024", 25, 1)],
  "A D flip-flop has input $D = S = X \\oplus Y \\oplus Z$, where $X = 1$, $Y = 0$ and $Z$ is the flip-flop output Q. The present value of Z is 1. Neglecting the delay in the combinational circuit, the values of S and Z, respectively, after the application of the clock will be",
  ["0 and 0", "0 and 1", "1 and 0", "1 and 1"], "C",
  """**Idea:** At the clock edge, Q takes the present value of D.

**Steps:** Now $S = 1\\oplus0\\oplus1 = 0$ → after the clock $Z = 0$. Then $S = 1\\oplus0\\oplus0 = $ **1**. **S = 1, Z = 0.**

**Trap:** Reporting S before the clock (0).

**Also remember:** with X⊕Y = 1 this is a toggle circuit.""", status="UNVERIFIED")

Q(SQ, "gate-2014-s1-21", "ad3-counters", [("GATE-2014", "S1-Q21", 1)],
  "A cascade of three identical modulo-5 counters has an overall modulus of",
  ["5", "25", "125", "625"], "C",
  """**Idea:** Cascaded counters **multiply** their moduli.

**Steps:** $5\\times5\\times5 = $ **125**.

**Trap:** Adding gives 15.

**Also remember:** the last stage's output frequency is $f_{clk}/125$.""", nature="NUMERICAL", asked=["AE PHE 2024 Q44 (same question)"])

Q(SQ, "gate-2022-26", "ad3-counters", [("GATE-2022", 26, 1)],
  "A MOD 2 and a MOD 5 up-counter when cascaded together results in a MOD ______ counter. (in integer)",
  ["7", "10", "25", "32"], "B",
  """**Idea:** Cascaded moduli multiply.

**Steps:** $2\\times5 = $ **10** (a decade counter, like the 7490).

**Trap:** 7 adds them.

**Also remember:** MOD-$N$ needs at least $\\lceil\\log_2N\\rceil$ flip-flops.""", nature="NUMERICAL", typ="NAT", nat=(10, 10))

Q(SQ, "gate-2022-29", "ad3-counters", [("GATE-2022", 29, 1)],
  "The maximum clock frequency in MHz of a 4-stage ripple counter, utilizing flip-flops, with each flip-flop having a propagation delay of 20 ns, is ______ (round off to one decimal place)",
  ["6.3", "12.5", "25.0", "50.0"], "B",
  """**Idea:** In a ripple counter the delays **add up** from stage to stage.

**Steps:** Total delay $= 4\\times20 = 80$ ns. $f_{max} = 1/80\\text{ ns} = $ **12.5 MHz**.

**Trap:** 50 MHz uses one flip-flop's delay (that is the synchronous counter's limit).

**Also remember:** synchronous counters are faster because all flip-flops switch together.""", nature="NUMERICAL", typ="NAT", nat=(12.5, 12.5))

Q(SQ, "gate-2021-22", "ad3-counters", [("GATE-2021", 22, 1)],
  "A 16-bit synchronous binary up-counter is clocked with a frequency $f_{CLK}$. The two most significant bits are OR-ed together to form an output Y. Measurements show that Y is periodic, and the duration for which Y remains high in each period is 24 ms. The clock frequency $f_{CLK}$ is ______ MHz. (Round off to 2 decimal places.)",
  ["1.37", "2.05", "2.73", "4.10"], "B",
  """**Idea:** Y = 0 only when both MSBs are 0: the first quarter of the count.

**Steps:** Y high for $\\frac34$ of $2^{16}$ states $= 49\\,152$ clocks $= 24$ ms → $f = 49152/0.024 = $ **2.05 MHz** (2.048).

**Trap:** Taking half the states (OR is high for 3 of the 4 MSB combinations).

**Also remember:** period of Y $= 2^{16}/f_{CLK}$.""", nature="NUMERICAL", typ="NAT", nat=(2.04, 2.06))

Q(SQ, "gate-2020-15", "ad3-counters", [("GATE-2020", 15, 1)],
  "A sequence detector is designed to detect precisely 3 digital inputs, with overlapping sequences detectable. For the sequence (1,0,1) and input data (1,1,0,1,0,0,1,1,0,1,0,1,1,0), what is the output of this detector?",
  ["1,1,0,0,0,0,1,1,0,1,0,0", "0,1,0,0,0,0,0,1,0,1,0,0", "0,1,0,0,0,0,0,1,0,1,1,0", "0,1,0,0,0,0,0,0,1,0,0,0"], "B",
  """**Idea:** Slide a 3-bit window one step at a time; output 1 when the window is 101.

**Steps:** Windows: 110, **101**, 010, 100, 001, 011, 110, **101**, 010, **101**, 011, 110 → **0,1,0,0,0,0,0,1,0,1,0,0**.

**Trap:** Missing the overlapping 101 starting at the 10th bit.

**Also remember:** a 101 detector needs a 3-state Mealy machine.""")
