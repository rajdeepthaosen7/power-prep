## Power BJT

The thyristor is a switch you can turn on but not off. Converters that run at thousands of switchings a second need a switch you can turn **off** from its control terminal too. Transistors do that. Think of a tap rather than a door latch: it stays open only while you hold it open, and it closes when you let go.

A power **bipolar junction transistor** (BJT) has three layers (n-p-n for a power BJT) and two junctions: base-emitter and base-collector. A small **base current** $I_B$ controls a large collector current $I_C$. So it is a **current-controlled** switch.

### The three regions, and which one a switch uses

Look at the two junctions, each as a small diode.

- **Cut-off**: both junctions reverse biased. No collector current: the switch is **OFF**.
- **Active region**: base-emitter forward, base-collector reverse. $I_C = \beta I_B$: the transistor works as an **amplifier**. A switch passes through this region quickly and never stays there, because both $v$ and $i$ are large there and the loss would be huge.
- **Saturation**: **both junctions forward biased**. The collector current is set by the load, not by $I_B$, and the drop $V_{CE(sat)}$ is small (about 1 to 2 V for a power BJT). The switch is **ON**.

```definition
- BJT: current controlled; base current holds it on.
- **Saturation** = both junctions forward biased = switch ON. **Cut-off** = both reverse biased = switch OFF.
- Active region (base-emitter forward, base-collector reverse) is for amplifiers, not switches.
```

### How much base current?

To keep the BJT saturated while it carries $I_C$, the base current must be at least $I_{BS} = I_C/\beta$. In practice the drive gives more than this, so that the transistor stays saturated even if $\beta$ is lower than expected (it falls with temperature and current). The ratio is the overdrive factor.

```formula
- **Overdrive factor** ODF $= \dfrac{I_B}{I_{BS}}$ (actual base current ÷ the base current just needed for saturation).
- Forced gain $\beta_f = I_C/I_B$ (smaller than $\beta$ when overdriven).
- BJT drawbacks: a large **continuous** base current (power-hungry drive), **second breakdown** (hot spots at high voltage and current that destroy it), and slow turn-off (stored charge from overdrive).
```

```example Worked example 1: base current and overdrive
A power BJT with $\beta = 20$ must carry 40 A in saturation. The drive gives 3 A of base current. Find the overdrive factor and the forced gain.
:::given $\given{\beta = 20}$, $\given{I_C = 40}$ A, $\given{I_B = 3}$ A
:::find ODF and $\beta_f$
:::step Base current just needed.
$I_{BS} = 40/20 = 2$ A
:::step Overdrive factor.
$3/2 = 1.5$
:::step Forced gain.
$40/3 \approx 13.3$
:::answer $\ans{\text{ODF} = 1.5,\ \beta_f \approx 13.3}$
```

## Power MOSFET

A **MOSFET** (metal-oxide-semiconductor field-effect transistor) is controlled by a **voltage**. Its gate is separated from the rest of the device by a thin layer of oxide (glass). So the gate draws almost no current: it is like charging a tiny capacitor. Once the gate voltage $V_{GS}$ is above the **threshold** $V_{GS(th)}$, a conducting channel forms between drain and source.

### Why the MOSFET is the fastest switch

In a BJT, a diode or a thyristor, both electrons and holes carry the current. Holes injected into n material (minority carriers) must be removed before the device can turn off, and that takes time. A MOSFET's current is carried by **majority carriers only**. There is no stored charge to remove, so it switches in tens of nanoseconds, at hundreds of kHz.

### Which regions a MOSFET switch uses

The MOSFET's output curves have two main regions above threshold.

- **Ohmic region** (also called the **linear** or triode region): small $V_{DS}$. The channel behaves like a **resistor** $R_{DS(on)}$: current is proportional to voltage. This is the **ON** state of a switch.
- **Saturation region** (also called the active region): larger $V_{DS}$. The current hardly changes with $V_{DS}$. This is the region an **amplifier** uses.
- **Cut-off**: $V_{GS}$ below threshold, no channel. This is the **OFF** state.

So a MOSFET switch moves between **cut-off and the ohmic (linear) region**.

```watchout
The word "saturation" means opposite things in the two transistors. A **BJT** switch is ON in *saturation*. A **MOSFET** switch is ON in the *ohmic (linear)* region, and the MOSFET's own *saturation* region is the amplifier region. Many question banks copy the BJT answer for the MOSFET by mistake.
```

### The body diode

The way a power MOSFET is built leaves a p-n junction between source and drain, pointing from source to drain. This **body diode** is always there. When the drain is made negative, it conducts. So:

- In the **ON** state, current can flow **both ways**: drain to source through the channel, and source to drain through the channel (or the body diode).
- In the **OFF** state, it blocks only **positive** $V_{DS}$. A negative $V_{DS}$ just turns the body diode on.

On a $V_{DS}$-$I$ plane (current on the vertical axis), the ON state is the **whole current axis** (up and down), and the OFF state is the **positive voltage axis** only. This is the same as a transistor with an anti-parallel diode.

```definition
- Voltage controlled: a gate-source voltage above the threshold $V_{GS(th)}$ turns it on; the gate is insulated by oxide and draws almost no current (very high input resistance). Simple, low-power drive.
- Majority-carrier device: **no stored charge**, so it is the **fastest** power switch (tens of nanoseconds, hundreds of kHz). Used in **SMPS** (switched-mode power supplies, 20 kHz to hundreds of kHz).
- As a switch it moves between **cut-off** (OFF) and the **ohmic (linear)** region (ON).
- ON state = a **resistor** $R_{DS(on)}$: conduction loss $= I_{rms}^2R_{DS(on)}$.
- A built-in **body diode** conducts from source to drain: the MOSFET cannot block reverse voltage.
- Limitation: $R_{DS(on)}$ rises steeply with the voltage rating, so high-voltage MOSFETs have a **high on-state drop** and lower power handling. No second breakdown; $R_{DS(on)}$ rises with temperature, which helps sharing when MOSFETs are paralleled.
```

```example Worked example 2: MOSFET conduction loss
A MOSFET with $R_{DS(on)} = 0.15\ \Omega$ carries 10 A for half of each period and zero for the other half. Find the average on-state loss.
:::given $\given{R = 0.15\ \Omega}$; $\given{10}$ A for half the period
:::find average loss
:::step Mean square current (100 for half the time).
$I_{rms}^2 = 100 \times \tfrac12 = 50$
:::step Loss.
$50 \times 0.15 = 7.5$ W
:::answer $\ans{7.5\ \text{W}}$
Using the average current (5 A) would give $25 \times 0.15 = 3.75$ W: wrong, because loss in a resistor goes with $I_{rms}^2$.
```

## IGBT

The MOSFET is easy to drive but has a high drop at high voltage. The BJT has a low drop but needs a large base current. The **insulated gate bipolar transistor** (IGBT) takes the good half of each: a MOSFET at the input and a bipolar transistor at the output.

```definition
The IGBT has a **MOS gate** (voltage controlled, high input impedance) and a **bipolar** output (low on-state drop by conductivity modulation). It combines the easy drive of the MOSFET with the low conduction loss of the BJT.
- No second breakdown problem.
- Slower than a MOSFET (minority carriers give a "tail current" at turn-off); used up to about 20 to 50 kHz.
- Preferred for high blocking voltage at lower switching frequency; the MOSFET for low voltage and high frequency.
- Its on-state characteristic is a threshold $V_0$ plus a slope resistance, like a diode: $P = V_0I + I^2r$.
- An IGBT conducts only from collector to emitter. In a module with an **anti-parallel diode**, current flowing the other way (emitter to collector) goes through the **diode**, so the diode's $V_0$ and $r$ decide the loss.
```

## GTO, TRIAC and others

```remember
- **GTO** (gate turn-off thyristor): turned on by a positive gate pulse, turned off by a **large negative gate current** (turn-off gain $I_A/I_{G,off}$ is **small**, only about 3 to 5). Asymmetric GTOs have **little reverse blocking**. Current controlled. No commutation circuit needed.
- **TRIAC**: two thyristors in anti-parallel on one chip with one gate; conducts in both directions; ac power control (fans, dimmers). Can carry dc in either direction when gated.
- **DIAC**: a two-terminal trigger device that conducts both ways after a breakover voltage; used to fire TRIACs.
- **MCT** (MOS-controlled thyristor) and **SIT** (static induction thyristor or transistor): voltage controlled.
- **UJT**: used in simple firing (relaxation oscillator) circuits for SCRs; not a power switch.
```

## Switching loss

During turn-on and turn-off, the voltage and current overlap for a short time; both are large at once. The energy lost in each transition is the area under $v \times i$ against time.

**Why the two formulas.** Take a turn-on of duration $t_s$ from voltage $V$ to current $I$.

- If the current rises from 0 to $I$ while the voltage stays at $V$, and then the voltage falls from $V$ to 0 while the current stays at $I$, each half is a triangle of $v\,i$: energy $\tfrac12VI$ times its own duration. This is what an **inductive load with a freewheeling diode** does (the diode holds the voltage until the switch has taken all the current).
- If the voltage falls and the current rises together in straight lines over $t_s$ (a **resistive load**), $v\,i = VI\,\tfrac{t}{t_s}(1 - \tfrac{t}{t_s})$, a parabola. Its area is $VIt_s/6$.

```formula
- Energy $E = \displaystyle\int v\,i\,dt$; for straight-line changes, use average $v$ × average $i$ × time **within each interval where one of them stays constant**.
- Resistive load, both changing together over $t_s$: $E = \dfrac{VIt_s}{6}$.
- One fixed while the other changes over $t_s$: $E = \dfrac{VIt_s}{2}$.
- Switching loss power $= (E_{on} + E_{off}) \times f_{sw}$: it grows with frequency.
```

```example Worked example 3: energy in a turn-on transition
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

### Voltage overshoot at turn-off
<!-- exam: gate -->

A switch feeding an **inductive** load cannot simply stop the current: the inductor would force a huge voltage ($L\,di/dt$) across the switch. So the inductor is given another path, a **freewheeling** branch across the load (a diode, often with a resistor $R_f$ in series).

At turn-off, the load current $I$ moves into the freewheeling branch. The switch now sees the supply voltage **plus** the drop across that branch:

$$v_{ds} = V_{DC} + IR_f + V_D$$

The current in the branch then dies away with time constant $L/R_f$, and $v_{ds}$ settles back to $V_{DC}$.

- A **larger** $R_f$ gives a **taller** overshoot ($IR_f$ is larger) that dies **faster** ($L/R_f$ is shorter).
- With $R_f = 0$ (a plain freewheeling diode) the overshoot is only the diode drop.

```example Worked example 4: ranking freewheeling resistors
A MOSFET drives an inductor that freewheels through a resistor $R_f$ and a diode. Three tests give $v_{ds}$ peaks at turn-off of $V_{DC} + 60$ V with $R_1$, $V_{DC} + 40$ V with $R_3$ and $V_{DC} + 15$ V with $R_2$, at the same load current. Rank the resistors.
:::given overshoot peaks 60, 40, 15 V above $V_{DC}$
:::find order of $R_1, R_2, R_3$
:::step The overshoot is $IR_f$, and $I$ is the same in each test.
overshoot $\propto R_f$
:::step Order the peaks.
$60 > 40 > 15$
:::answer $\ans{R_1 > R_3 > R_2}$
The tallest peak also decays fastest, a second check.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks which device does what, in one line.

- BJT: current controlled. ON = **saturation** = **both junctions forward biased**.
- MOSFET: **voltage controlled**, majority carrier, fastest; used in SMPS at 20 to 100 kHz. As a switch: cut-off and ohmic (linear) region.
- IGBT: MOSFET input + BJT output; high input impedance; no second breakdown.
- GTO: turned off by a negative gate current. TRIAC: conducts both ways (fans, dimmers). DIAC fires TRIACs. UJT fires SCRs.

**Typical APSC-style question:** The main switching device of an SMPS working at 20 to 100 kHz is the (A) thyristor (B) TRIAC (C) UJT (D) MOSFET. Answer: (D).

### What GATE asks
<!-- exam: gate -->

GATE asks for losses, regions on a graph, and waveforms.

- ODF $= I_B/I_{BS}$; MOSFET conduction loss $I_{rms}^2R_{DS(on)}$.
- MOSFET with body diode on the $V_{DS}$-$I$ plane: ON = current both ways, OFF = positive $V_{DS}$ only.
- Switching energy = area of $v \times i$; switching loss $= E \times f$.
- Turn-off overshoot with a freewheeling resistor: peak $= V_{DC} + IR_f$; larger $R_f$, taller and shorter.

**Typical GATE-style question:** The IGBT combines (A) the input of a BJT with the output of a MOSFET (B) the high input impedance of a MOSFET with the low on-state loss of a BJT (C) two SCRs back to back (D) a diode and a capacitor. Answer: (B).
