## Structure of the thyristor (SCR)

The **silicon controlled rectifier** (SCR), the most common **thyristor**, is a four-layer **p-n-p-n** device with three terminals: **anode** (A, on the outer p layer), **cathode** (K, on the outer n layer) and **gate** (G, on the inner p layer next to the cathode). The four layers make three junctions; from the anode: $J_1$ (p-n), $J_2$ (n-p, the middle one), $J_3$ (p-n, next to the cathode). (Some books number them from the cathode; the middle junction is $J_2$ either way.)

```definition
- **Forward biased** (A positive with respect to K), no gate signal: $J_1$ and $J_3$ are forward biased but the middle junction $J_2$ is **reverse** biased, so only a small leakage flows: **forward blocking** state.
- **Reverse biased** (A negative): $J_1$ and $J_3$ are reverse biased: **reverse blocking** state.
- **Conducting** (ON): **all three junctions are forward biased**; the drop is about 1–1.5 V.
```

## V-I characteristic

```remember
- **Forward blocking**: small leakage up to the **forward breakover voltage** $V_{BO}$. If the anode voltage passes $V_{BO}$, the SCR turns on without a gate signal (not a normal way to use it).
- A **gate current** lowers the breakover voltage: the larger $I_G$, the lower the voltage at which it turns on. With enough gate current it turns on at a small forward voltage, like a diode.
- **Latching current** $I_L$: the **minimum anode current** that must flow, **while the gate pulse is still there**, for the SCR to stay on after the gate pulse is removed.
- **Holding current** $I_H$: the **minimum anode current** below which a conducting SCR turns **off**.
- $I_L > I_H$; typically $I_L$ is **2 to 3 times** $I_H$.
- Once on, the gate has **no control**: the SCR can be turned ON by the gate but **not OFF**. That is why it is called **semi-controlled**.
- **Reverse blocking** up to the reverse breakdown voltage; the SCR blocks both polarities when off.
```

![SCR V-I characteristic: it blocks both ways until it is triggered, then stays on above the holding current](fig:pe1-scr)

## Ways of turning an SCR on

```definition
1. **Gate triggering** (the normal way): a positive gate current pulse between gate and cathode.
2. **Forward voltage** above $V_{BO}$ (breakover): destructive if repeated.
3. **dv/dt triggering**: a fast-rising anode voltage charges the capacitance of the reverse-biased junction $J_2$; the charging current $i = C_j\dfrac{dv}{dt}$ acts like a gate current and may turn the SCR on falsely.
4. **Temperature**: leakage rises with temperature and can turn it on.
5. **Light** (LASCR): light falling on the junctions makes carriers; used in HVDC valves.

In every method the inner **two-transistor** (p-n-p and n-p-n) loop takes over once the current is large enough: each transistor's collector current is the other's base current, a **regenerative** (positive feedback) action that latches the device on.
```

```example Worked example 1: junction capacitance from the dv/dt rating
A thyristor turns on falsely when $dv/dt$ reaches 200 V/μs. The charging current that turns it on is 5 mA. Find the capacitance of junction $J_2$.
:::given $\given{dv/dt = 200 \times 10^6\ \text{V/s}}$, $\given{i = 5 \times 10^{-3}}$ A
:::find $C_j$
:::step From $i = C_j\,dv/dt$.
$C_j = \dfrac{5 \times 10^{-3}}{200 \times 10^6}$
:::step Divide.
$C_j = 0.025 \times 10^{-9} = 25 \times 10^{-12}$ F
:::answer $\ans{C_j = 25\ \text{pF}}$
```

## Latching current and the width of the gate pulse

In an inductive circuit the anode current rises slowly. The gate pulse must last until the anode current reaches the latching current.

```formula
- Pure inductance $L$ on a dc supply $V$: $i = \dfrac{V}{L}t$, so the minimum pulse width is $t = \dfrac{L\,I_L}{V}$.
- $R$ in series with $L$: $i = \dfrac{V}{R}\left(1 - e^{-tR/L}\right)$; set $i = I_L$ and solve for $t$ (or, for a given pulse, find the largest $R$ or the smallest current branch that gives $I_L$).
```

```example Worked example 2: gate pulse for an inductive load
A 100 V dc supply feeds a 10 H inductance through a thyristor whose latching current is 80 mA. Find the minimum gate pulse width.
:::given $\given{V = 100}$ V, $\given{L = 10}$ H, $\given{I_L = 0.08}$ A
:::find $t$
:::step Formula. $\fx{t = LI_L/V}$
$\dfrac{10 \times 0.08}{100}$
:::step Top.
$0.8$
:::step Divide.
$0.008$ s $= 8$ ms
:::answer $\ans{\text{more than } 8\ \text{ms}}$
A pulse shorter than 8 ms ends before the current reaches 80 mA, and the SCR falls off.
```

```example Worked example 3: a parallel resistor helps latching
An SCR feeds two branches in parallel from 100 V dc: 500 Ω in series with 200 mH, and a resistor R. Its latching current is 40 mA and the gate pulse lasts 50 μs. Find the largest R that ensures firing.
:::given $\given{V = 100}$ V; branch 1: $\given{500\ \Omega}$ + $\given{0.2}$ H; $\given{I_L = 40}$ mA; $\given{t = 50\ \mu\text{s}}$
:::find maximum $R$
:::step Time constant of branch 1.
$L/R = 0.2/500 = 0.4$ ms $= 400\ \mu\text{s}$
:::step $t/\tau$.
$50/400 = 0.125$
:::step $e^{-0.125}$ (about $1 - 0.125 + 0.0078$).
$\approx 0.8825$
:::step Branch-1 current at 50 μs.
$\dfrac{100}{500}(1 - 0.8825) = 0.2 \times 0.1175 = 0.0235$ A
:::step Branch R must supply the rest.
$0.040 - 0.0235 = 0.0165$ A
:::step $R = V/i$.
$100/0.0165 \approx 6060\ \Omega$
:::answer $\ans{R_{max} \approx 6.06\ \text{k}\Omega}$
```

## Gate circuit

```formula
- The gate–cathode junction behaves like a diode: a gate characteristic lies between minimum and maximum curves; the operating point must stay below the **gate power** curve $V_gI_g = P_g$.
- If the gate characteristic is a straight line through the origin, $V_g = kI_g$, then $P_g = V_gI_g = V_g^2/k$.
- A **pulse transformer** is used between the firing circuit and the gate to give **electrical isolation** between the low-voltage control circuit and the high-voltage power circuit.
- Gate resistor: $R = \dfrac{V_{supply} - \text{drops}}{I_G}$, using the **lowest** supply voltage so the gate current is enough even then.
```

## Turn-on time and protection

```remember
- Turn-on time = **delay time** + **rise time** (+ spread time). A larger gate current **reduces the delay time**; the rise time depends mainly on the load (inductance) and is not affected much.
- **di/dt protection**: at turn-on the current starts in a small area near the gate; a very fast rise makes a hot spot. A small **series inductor** limits it: $\left(\dfrac{di}{dt}\right)_{max} = \dfrac{V}{L}$.
- **dv/dt protection**: an **RC snubber** across the SCR slows the rise of the anode voltage.
- Overcurrent: fast-acting fuses ($I^2t$ rating). Overvoltage: snubbers, varistors.
```

## SCRs in series and parallel

```formula
- **String efficiency** $= \dfrac{\text{actual rating of the string}}{n \times \text{rating of one device}}$; **derating factor** DRF $= 1 -$ string efficiency.
- Number in series: $n_s = \dfrac{V_{string}}{V_{device}(1 - \text{DRF})}$.
- Series SCRs need equalising resistors (static) and RC networks (dynamic); parallel SCRs need current-sharing reactors or resistors.
```

```example Worked example 4: number of SCRs in series
A 3 kV, 750 A circuit uses thyristors rated 800 V, 175 A, with a derating of 25 %. How many are needed in series?
:::given $\given{3000}$ V, $\given{800}$ V each, DRF $\given{0.25}$
:::find $n_s$
:::step Usable voltage per device.
$800 \times (1 - 0.25) = 800 \times 0.75 = 600$ V
:::step Number.
$3000/600 = 5$
:::answer $\ans{5\ \text{in series}}$
```

## How the exam asks it

- p-n-p-n, three junctions; ON: all forward biased; forward blocking: middle junction reverse biased.
- Latching current (to stay on when the gate is removed) > holding current (to keep conducting); ratio about 2–3.
- Turn-on: gate, breakover voltage, dv/dt ($i = C_j\,dv/dt$), temperature, light. Gate turns it ON, not OFF.
- Gate pulse width on an L load: $t = LI_L/V$. Pulse transformer: isolation.
- di/dt: series L; dv/dt: RC snubber.

**Typical GATE-style question:** The minimum anode current needed to keep an SCR on just after the gate pulse is removed is the (A) holding current (B) latching current (C) gate current (D) leakage current. Answer: (B); latching current is larger than holding current.
