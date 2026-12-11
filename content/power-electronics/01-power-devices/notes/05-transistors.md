## Power BJT

A power **bipolar junction transistor** is a current-controlled switch: a base current $I_B$ holds it on in **saturation** (drop about 1–2 V). To keep it saturated for a collector current $I_C$ the base current must be at least $I_{BS} = I_C/\beta$.

```formula
- **Overdrive factor** ODF $= \dfrac{I_B}{I_{BS}}$ (actual base current ÷ the base current just needed for saturation).
- Forced gain $\beta_f = I_C/I_B$.
- BJT problems: large continuous base current (power-hungry drive), **second breakdown** (hot spots at high voltage and current), slower switching.
```

## Power MOSFET

```definition
- Voltage controlled: a gate–source voltage above the **threshold** $V_{GS(th)}$ turns it on; the gate is insulated by oxide, so the gate draws almost no current (input resistance very high, currents of the order of nA). Simple, low-power drive.
- Majority-carrier device: **no stored charge**, so it is the **fastest** power switch (switching in tens of nanoseconds, frequencies of hundreds of kHz).
- In the ON state the channel behaves like a **resistor** $R_{DS(on)}$: conduction loss $= I_{rms}^2R_{DS(on)}$.
- An integral **body diode** conducts in the reverse direction (source to drain): the MOSFET cannot block reverse voltage.
- Limitation: $R_{DS(on)}$ rises steeply with the voltage rating, so high-voltage MOSFETs have a **high on-state drop** and lower power-handling; ratings are modest. MOSFETs have no second breakdown (positive temperature coefficient of resistance helps paralleling).
```

```example Worked example 1: MOSFET conduction loss
A MOSFET with $R_{DS(on)} = 0.15\ \Omega$ carries 10 A for half of each period and zero for the other half. Find the average on-state loss.
:::given $\given{R = 0.15\ \Omega}$; $\given{10}$ A for half the period
:::find average loss
:::step Mean square current (100 for half the time).
$I_{rms}^2 = 100 \times \tfrac12 = 50$
:::step Loss.
$50 \times 0.15 = 7.5$ W
:::answer $\ans{7.5\ \text{W}}$
Using the average current (5 A) would give $25 \times 0.15 = 3.75$ W: wrong, loss in a resistor goes with $I_{rms}^2$.
```

## IGBT

```definition
The **insulated gate bipolar transistor** has a **MOS gate** (voltage controlled, high input impedance) and a **bipolar** output (low on-state drop by conductivity modulation). So it combines the easy drive of the MOSFET with the low conduction loss of the BJT.
- No second breakdown problem.
- Slower than a MOSFET (minority carriers, "tail current" at turn-off); used up to about 20–50 kHz.
- Preferred for high blocking voltage and lower switching frequency; MOSFET for low voltage and high frequency.
- Its on-state characteristic is a threshold $V_0$ plus a slope resistance, like a diode: $P = V_0I + I^2r$.
- An IGBT conducts only from collector to emitter. In a module with an **anti-parallel diode**, current flowing the other way (emitter to collector) goes through the **diode**, so the diode's $V_0$ and $r$ decide the loss.
```

## GTO, TRIAC and others

```remember
- **GTO** (gate turn-off thyristor): turned on by a positive gate pulse, turned off by a **large negative gate current** (turn-off gain $I_A/I_{G,off}$ is **small**, only about 3–5). Asymmetric GTOs have **little reverse blocking**. Current-controlled. No commutation circuit needed.
- **TRIAC**: two thyristors in anti-parallel on one chip with one gate; conducts in both directions; ac power control (fans, dimmers). Can carry dc in either direction when gated.
- **DIAC**: a two-terminal trigger device that conducts both ways after a breakover voltage; used to fire TRIACs.
- **MCT** (MOS-controlled thyristor) and **SIT** (static induction thyristor/transistor): voltage-controlled.
- **UJT**: used in simple firing (relaxation oscillator) circuits for SCRs.
```

## Switching loss

During turn-on and turn-off, voltage and current overlap; the energy lost in each transition is the area under $v \times i$ against time.

```formula
- With straight-line changes: energy $E = \displaystyle\int v\,i\,dt$; for a triangle or trapezium use average $v$ × average $i$ × time **within each interval where both change linearly in a known way**.
- Simple estimate for linear turn-on (or turn-off) of duration $t_s$ against voltage $V$ and current $I$: $E \approx \dfrac{VI\,t_s}{6}$ when both change together, or $\dfrac{VIt_s}{2}$ when one stays fixed while the other changes.
- Switching loss power $= (E_{on} + E_{off}) \times f_{sw}$: it grows with frequency.
```

```example Worked example 2: energy in a turn-on transition
During turn-on of a switch, first the current rises linearly from 0 to 150 A in 1 μs while the voltage stays at 600 V (the extra 50 A above the 100 A load is the diode's reverse recovery). Then in the next 1 μs the voltage falls linearly from 600 V to 0 while the current is 100 A. Find the energy lost.
:::given interval 1: $\given{600}$ V, $i: 0 \to 150$ A, $\given{1\ \mu\text{s}}$; interval 2: $v: 600 \to 0$, $\given{100}$ A, $\given{1\ \mu\text{s}}$
:::find total energy
:::step Interval 1: constant $v$, average current 75 A.
$600 \times 75 \times 10^{-6} = 0.045$ J
:::step Interval 2: average voltage 300 V, constant current.
$300 \times 100 \times 10^{-6} = 0.030$ J
:::step Total.
$0.045 + 0.030 = 0.075$ J
:::answer $\ans{75\ \text{mJ}}$
```

## How the exam asks it

- BJT: current controlled, ODF $= I_B/I_{BS}$, second breakdown.
- MOSFET: voltage controlled, majority carrier, fastest, acts as a resistor when on, body diode, high drop at high voltage.
- IGBT: MOS input + bipolar output; no second breakdown; medium frequency.
- GTO: off by large negative gate current, low turn-off gain. TRIAC: two-way.
- Switching loss $\propto$ frequency; conduction loss $= V_0I_{avg} + I_{rms}^2r$.

**Typical GATE-style question:** The IGBT combines (A) the input of a BJT with the output of a MOSFET (B) the high input impedance of a MOSFET with the low on-state loss of a BJT (C) two SCRs back to back (D) a diode and a capacitor. Answer: (B)
