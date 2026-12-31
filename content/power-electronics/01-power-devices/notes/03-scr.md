## Structure of the thyristor (SCR)

Think of a door with a latch. You push it once and it clicks shut and stays shut; pushing the handle again does nothing until someone pulls it from the other side. The **silicon controlled rectifier** (SCR) behaves the same way: one short gate pulse turns it on, and after that the gate has no say. Only the main circuit can turn it off, by bringing its current to zero.

The SCR is the most common member of the **thyristor** family. It is a **four-layer p-n-p-n** device with three terminals:

- **Anode** (A) on the outer p layer,
- **Cathode** (K) on the outer n layer,
- **Gate** (G) on the inner p layer, next to the cathode.

![SCR layers: anode on p1, a thick lightly doped n1, p2 with the gate, n2 and the cathode; junctions J1, J2 and J3 between them. Forward blocking: J2 reverse biased. Reverse blocking: J1 and J3 reverse biased. ON: all three forward biased](fig:pe1-scr-layers)

Four layers make **three junctions**. Counting from the anode: $J_1$ (p-n), $J_2$ (n-p, the middle one), $J_3$ (p-n, next to the cathode). Some books count from the cathode, so $J_1$ and $J_3$ swap names, but the **middle junction is $J_2$ in every book**.

### Which junction blocks, and when

Apply a voltage and look at each junction as a small diode.

- **Anode positive** (forward voltage): $J_1$ and $J_3$ point the right way and are forward biased, but $J_2$ points the other way and is **reverse biased**. One reverse-biased junction is enough to stop the current, so only a tiny leakage flows. This is the **forward blocking** state.
- **Anode negative** (reverse voltage): now $J_1$ and $J_3$ are reverse biased and $J_2$ is forward biased. Two junctions block. This is the **reverse blocking** state.
- **Conducting** (ON): the middle junction $J_2$ has been flooded with carriers and is also forward biased, so **all three junctions are forward biased**. The drop across the whole device is only about 1 to 1.5 V.

```definition
- SCR: p-n-p-n, three junctions $J_1, J_2, J_3$; gate on the p layer next to the cathode.
- **Forward blocking**: A positive, no gate pulse; $J_1$, $J_3$ forward biased, **$J_2$ reverse biased**.
- **Reverse blocking**: A negative; $J_1$, $J_3$ reverse biased.
- **ON state**: **all three junctions forward biased**; drop about 1 to 1.5 V.
```

```remember
Why the thick, lightly doped n layer: like the drift layer of a power diode, it lets the device block thousands of volts. The p layer next to it is also thick, so the SCR can block in both directions.
```

## V-I characteristic

Draw anode current against anode voltage and follow the device around the graph.

![SCR V-I characteristic: it blocks both ways until it is triggered, then stays on above the holding current](fig:pe1-scr)

**Step 1, forward blocking.** Raise the anode voltage with no gate current. Only leakage flows, because $J_2$ blocks.

**Step 2, breakover.** At the **forward breakover voltage** $V_{BO}$ the leakage becomes large enough to start the inner feedback (explained in the next section). The device snaps on: the voltage falls to about 1 V and the current is set by the load. Using breakover to turn on is not the normal way and can damage the SCR.

**Step 3, gate current lowers the breakover voltage.** With a gate current $I_G$, the feedback starts at a lower anode voltage. The larger $I_G$, the lower the voltage at which it turns on. With enough gate current the SCR turns on at a small forward voltage, almost like a diode.

**Step 4, ON state.** The SCR now behaves like a diode with about 1 V drop. Removing the gate current changes nothing.

**Step 5, turning off.** Reduce the anode current. Below the **holding current** $I_H$ the feedback can no longer sustain itself, and the SCR returns to forward blocking.

**Step 6, reverse side.** With the anode negative it blocks up to the reverse breakdown voltage, like a reverse-biased diode.

### Latching current and holding current

Two currents are easy to mix up. Both are "minimum anode currents", but at different moments.

- **Latching current** $I_L$: the minimum anode current that must already be flowing **when the gate pulse is removed**, so that the SCR stays on. It is measured at the moment of turn-on.
- **Holding current** $I_H$: the minimum anode current that keeps an SCR, **already fully on**, from turning off.

Why is $I_L$ larger? Just after the gate pulse, conduction has spread over only a small area near the gate, and the carriers in $J_2$ are still few. More current is needed to make the feedback self-sustaining then than later, when the whole cathode area is conducting and $J_2$ is flooded with carriers. So $I_L > I_H$, typically **$I_L \approx 2$ to $3\,I_H$**.

```remember
- **Latching current** $I_L$: minimum anode current, reached **while the gate pulse is still there**, for the SCR to stay on after the pulse ends.
- **Holding current** $I_H$: minimum anode current below which a conducting SCR turns **off**.
- $I_L > I_H$; usually $I_L \approx 2$ to $3$ times $I_H$.
- Once on, the gate has **no control**: it can turn the SCR **ON but not OFF**. That is why the SCR is **semi-controlled**.
- The SCR blocks **both** polarities when off and conducts **one** way: a voltage-bidirectional, current-unidirectional switch.
```

```example Worked example 1: will it latch?
An SCR has $I_L = 50$ mA and $I_H = 20$ mA. A gate pulse is applied while a resistive load circuit allows an anode current of 35 mA. Does the SCR stay on after the pulse ends? If it were already conducting 35 mA, would it stay on?
:::given $\given{I_L = 50}$ mA, $\given{I_H = 20}$ mA, $\given{I_A = 35}$ mA
:::find state after the pulse; state if already on
:::idea To catch fire it needs more current than to keep burning.
:::step At turn-on, compare with the latching current.
$35 < 50$: it does **not** latch, and turns off when the gate pulse ends.
:::step If it were already fully on, compare with the holding current.
$35 > 20$: it **stays** on.
:::answer $\ans{\text{Turns off after the pulse; but an SCR already on at 35 mA stays on}}$
:::more **Lighting a fire:** to get the wood burning you need a large flame (latching current). Once it burns, a small ember is enough to keep it (holding current).

**Wrong turns**
- Comparing with $I_H$ at turn-on: "35 > 20, so it stays".
- Thinking that the gate can turn it off later.

**Typical ratio:** $I_L$ = 2 to 3 × $I_H$. Latching belongs to turning **on**, holding to turning **off**: L comes with "start", H with "stop".

**In the laboratory** this really happens: a student tests a big SCR with a small lamp, and it goes out as soon as the gate is released: the lamp takes too little current.

**With an inductive load** the current rises slowly, so a single short pulse may end too early: next examples. The cure in practice: a train of pulses.
:::remember **Latching > holding. First compare I_L, later I_H.**
```

## Ways of turning an SCR on

```definition
1. **Gate triggering** (the normal way): a positive gate current pulse from gate to cathode.
2. **Forward voltage** above $V_{BO}$ (breakover): not used on purpose; repeated breakover can destroy it.
3. **dv/dt triggering**: a fast-rising anode voltage pushes a charging current through the capacitance of the blocking junction $J_2$: $i = C_j\,\dfrac{dv}{dt}$. This current acts like a gate current and can turn the SCR on falsely.
4. **Temperature**: leakage roughly doubles every 8 to 10 °C; enough leakage starts the feedback.
5. **Light** (LASCR, light-activated SCR): light falling near $J_2$ makes electron-hole pairs, which act as gate current. Used in HVDC valves because the firing signal is a light fibre, perfectly isolated from the high voltage.
```

All five methods do the same thing in the end: they put enough current into the device to start the **regenerative** action inside it. The next part shows what that action is.

### Why it latches: the two-transistor model
<!-- exam: gate -->

Cut the p-n-p-n block in two along a slanting line, keeping the middle layers in both halves. You get two transistors:

![The SCR's four layers split into two transistors: Q1 (p-n-p) made of p1, n1, p2 and Q2 (n-p-n) made of n1, p2, n2. The collector of each is the base of the other, so each feeds the other](fig:pe1-scr-2t)


- $Q_1$: **p-n-p** made of the layers $p_1 n_1 p_2$ (anode is its emitter);
- $Q_2$: **n-p-n** made of the layers $n_1 p_2 n_2$ (cathode is its emitter).

The collector of each transistor feeds the base of the other. If $Q_2$ draws a little more collector current, that current is the base current of $Q_1$, which then draws more collector current, which is the base current of $Q_2$, and so on round the loop. This is **positive feedback**.

Now write the currents. With common-base gains $\alpha_1$, $\alpha_2$ and leakages $I_{CBO1}$, $I_{CBO2}$:

$$I_{C1} = \alpha_1 I_A + I_{CBO1}, \qquad I_{C2} = \alpha_2 I_K + I_{CBO2}$$

The anode current leaves through the two collectors (the middle junction): $I_A = I_{C1} + I_{C2}$. The cathode current is $I_K = I_A + I_G$. Substitute:

$$I_A = \alpha_1 I_A + I_{CBO1} + \alpha_2 (I_A + I_G) + I_{CBO2}$$

Collect the $I_A$ terms:

$$I_A\,[\,1 - (\alpha_1 + \alpha_2)\,] = \alpha_2 I_G + I_{CBO1} + I_{CBO2}$$

```formula
$$I_A = \frac{\alpha_2 I_G + I_{CBO1} + I_{CBO2}}{1 - (\alpha_1 + \alpha_2)}$$
- At small currents the gains $\alpha$ are small, so the denominator is close to 1 and $I_A$ is just leakage: **blocking**.
- The gains grow with current. When $\alpha_1 + \alpha_2 \to 1$, the denominator $\to 0$ and $I_A$ would become unlimited: the device **turns on**, and the load alone limits the current.
- Gate current, high voltage (more leakage), dv/dt current, heat and light all raise the current inside, which raises $\alpha_1 + \alpha_2$ towards 1. That is why all of them can turn it on.
```

```watchout
Once $\alpha_1 + \alpha_2$ has reached 1, the loop holds itself. Taking away $I_G$ removes only one small term in the top of the fraction: the device stays on. This is the reason a gate pulse can turn the SCR on but not off.
```

```example Worked example 2: junction capacitance from the dv/dt rating
A thyristor turns on falsely when $dv/dt$ reaches 200 V/μs. The charging current that turns it on is 5 mA. Find the capacitance of junction $J_2$.
:::given $\given{dv/dt = 200 \times 10^6\ \text{V/s}}$, $\given{i = 5 \times 10^{-3}}$ A
:::find $C_j$
:::idea A quickly rising voltage pushes a current through the junction as through a capacitor, and that acts like a gate pulse.
:::step From $i = C_j\,dv/dt$.
$C_j = \dfrac{5 \times 10^{-3}}{200 \times 10^6}$
:::step Divide.
$C_j = 0.025 \times 10^{-9} = 25 \times 10^{-12}$ F
:::answer $\ans{C_j = 25\ \text{pF}}$
:::more **A capacitor nobody wanted:** each blocked junction has two charged sides with an empty layer between: a capacitor. Voltage rising quickly: current $C\,dv/dt$. This current flows through the inner transistors like a gate current.

**Wrong turns**
- µs not changed: $200\times10^6$ V/s.
- nF instead of pF.

**The cure:** an R-C **snubber** in parallel: the capacitor outside takes the current and slows the voltage; the resistor limits its discharge when the SCR fires. And a resistor between gate and cathode leads the small current away.

**The pair to remember:** dv/dt: capacitor **parallel** (voltage cannot jump). di/dt: coil in **series** (current cannot jump).

**Change one thing:** with 100 V/µs: 2.5 mA: no firing. So the rating is a limit of steepness, not of height.
:::remember **i = C·dv/dt. Cure: snubber.**
```

## Latching current and the width of the gate pulse

The gate pulse must not end before the anode current has reached the latching current. With a resistive load the current jumps up at once, so a short pulse is enough. With an **inductive** load the current grows slowly, so the pulse must last longer.

### Pure inductance on a dc supply

When the SCR turns on, the full supply voltage $V$ appears across $L$ (the SCR drop is small):

$$V = L\frac{di}{dt} \quad\Rightarrow\quad i = \frac{V}{L}\,t$$

The current is a straight ramp. It reaches $I_L$ when $\dfrac{V}{L}t = I_L$:

```formula
- Pure $L$: $\;t_{min} = \dfrac{L\,I_L}{V}$
- $R$ in series with $L$: $\;i = \dfrac{V}{R}\left(1 - e^{-tR/L}\right)$; put $i = I_L$ and solve: $\;t_{min} = -\dfrac{L}{R}\ln\!\left(1 - \dfrac{I_L R}{V}\right)$
- If $\dfrac{V}{R} < I_L$, the final current itself is below the latching current: no pulse width is long enough.
```

```example Worked example 3: gate pulse for an inductive load
A 100 V dc supply feeds a 10 H inductance through a thyristor whose latching current is 80 mA. Find the minimum gate pulse width.
:::given $\given{V = 100}$ V, $\given{L = 10}$ H, $\given{I_L = 0.08}$ A
:::find $t$
:::idea The coil lets the current grow only slowly. The gate must hold on until it has latched.
:::step Formula. $\fx{t = LI_L/V}$
$\dfrac{10 \times 0.08}{100}$
:::step Top.
$0.8$
:::step Divide.
$0.008$ s $= 8$ ms
:::answer $\ans{\text{more than } 8\ \text{ms}}$
A pulse shorter than 8 ms ends before the current reaches 80 mA, and the SCR falls off.
:::more **A heavy cart** with 10 H: it needs 8 ms until its speed (80 mA) is enough. Till then somebody has to push at the gate.

**Wrong turns**
- 80 A or 80 instead of 0.08.
- Taking 80/100 without L.

**Check:** slope $100/10 = 10$ A/s; after 8 ms 0.08 A ✓.

**With resistance** in the load the current grows more slowly than the straight line: then $i = \dfrac VR(1 - e^{-t/\tau})$: the time gets longer. And if V/R is smaller than $I_L$, it will never latch: check this first.

**In practice** 10 H is a big coil (field winding of a machine). One uses a long pulse or a train of pulses, so that the gate does not get hot: that is why pulse transformers with high-frequency trains exist.
:::remember **t = LI_L/V.**
```

### A resistor in parallel helps
<!-- exam: gate -->

If a pulse is fixed and the inductive branch is too slow, put a resistor in parallel with the load. Its current rises instantly to $V/R$, so the total anode current reaches $I_L$ sooner.

```example Worked example 4: a parallel resistor helps latching
An SCR feeds two branches in parallel from 100 V dc: 500 Ω in series with 200 mH, and a resistor R. Its latching current is 40 mA and the gate pulse lasts 50 μs. Find the largest R that ensures firing.
:::given $\given{V = 100}$ V; branch 1: $\given{500\ \Omega}$ + $\given{0.2}$ H; $\given{I_L = 40}$ mA; $\given{t = 50\ \mu\text{s}}$
:::find maximum $R$
:::idea A resistor next to the coil gives current at once and helps over the line.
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
A larger R gives less than 16.5 mA, the total stays below 40 mA when the pulse ends, and the SCR does not latch.
:::more **A shortcut for the coil:** at the beginning the rise is nearly straight: $\dfrac{V}{L}t = 500\times50\times10^{-6} = 25$ mA; exact 23.5: a bit less because of the 500 Ω. With 25 mA the result would be 6.7 kΩ: too large: the SCR would just fail. So here use the exact form.

**Wrong turns**
- "Smallest R" instead of largest: a larger R brings less help.
- Time constant with the wrong resistor.

**What does it cost?** $100^2/6060 = 1.65$ W all the time.

**The other cures:** longer pulse: until 40 mA: $1 - e^{-t/\tau} = 0.2$: t = 89 µs.

**Idea behind it:** a resistor reacts at once, a coil slowly. Whenever something must have current "immediately", a parallel resistor is the simple answer.
:::remember **i_L + V/R ≥ I_L at the end of the pulse.**
```

## Gate circuit

The gate-to-cathode path is a p-n junction, so it behaves like a diode. Makers give its V-I curve as a band between a **minimum** and a **maximum** curve (devices of the same type differ). Three limits fence the safe area:

- the **maximum gate voltage** $V_{g,max}$ and **maximum gate current** $I_{g,max}$;
- the **maximum gate power** $P_g = V_g I_g$, a hyperbola on the $V_g$-$I_g$ plane;
- below a minimum voltage and current, **no device** is guaranteed to fire.

The gate is driven from a source $E_s$ through a resistor $R_s$, so the operating point lies on the **load line** $V_g = E_s - I_g R_s$. A good design puts the load line just below the power hyperbola.

### Working the formulas out

- If the gate characteristic is a straight line through the origin, $V_g = k I_g$, then $P_g = V_g I_g = V_g \cdot \dfrac{V_g}{k} = \dfrac{V_g^2}{k}$.
- For a **pulse** of duty ratio $\delta$ (on time ÷ period), the average power is $\delta P_{g,peak}$. So a short pulse may have a higher peak power: $P_{g,peak} \le \dfrac{P_{g,avg}}{\delta}$.
- The gate resistor must give enough gate current even at the **lowest** supply voltage: $R = \dfrac{E_{min} - V_{drops}}{I_G}$.

```formula
- $V_g = kI_g \Rightarrow P_g = V_g^2/k$
- Pulse firing: $P_{g,peak} \le P_{g,avg}/\delta$
- Gate resistor (worst case): $R = \dfrac{E_{min} - V_{drops}}{I_G}$
- **Pulse transformer** between the firing circuit and the gate: **electrical isolation** of the low-voltage control circuit from the high-voltage power circuit. An **opto-coupler** does the same job with light.
```

```example Worked example 5: gate power with a straight-line characteristic
The gate characteristic of an SCR is $V_g = 1 + 10 I_g$. The gate is fired by pulses; the average gate power must not exceed 0.5 W and the pulse duty ratio is 0.2. Find the peak gate voltage and current if the gate is driven at the peak power limit, given $V_g \approx 10 I_g$ near the operating point.
:::given average power $\given{0.5}$ W, $\given{\delta = 0.2}$, $V_g \approx \given{10I_g}$
:::find $V_g$, $I_g$
:::idea Short pulses may be stronger, as long as the average stays right.
:::step Peak power allowed.
$P_{peak} = 0.5/0.2 = 2.5$ W
:::step $P = V_gI_g = 10I_g^2$.
$10 I_g^2 = 2.5 \Rightarrow I_g^2 = 0.25$
:::step Gate current.
$I_g = 0.5$ A
:::step Gate voltage.
$V_g \approx 10 \times 0.5 = 5$ V (with the 1 V offset, $V_g = 1 + 5 = 6$ V)
:::answer $\ans{I_g \approx 0.5\ \text{A},\ V_g \approx 5\ \text{to}\ 6\ \text{V}}$
:::more **Sprint and marathon:** nobody can sprint for an hour, but for ten seconds. The gate can bear 2.5 W for a fifth of the time.

**Wrong turns**
- $0.5\times0.2 = 0.1$ W: turned round: short pulses may be **stronger**.
- Forgetting the 1 V: then exactly: $I_g(1 + 10I_g) = 2.5$: $I_g = 0.45$ A, $V_g = 5.5$ V: between the two rough values ✓.

**Why fire hard at all?** A strong gate pulse turns on a larger area at once: the SCR stands a higher di/dt and turns on faster. So good drivers give a high peak at the start and a small rest afterwards.

**Three limits of the gate:** largest voltage (~10 V), largest current (~2 A), largest average power (~0.5 W): the working point must lie inside the region, but above the least values that fire every SCR of this type.
:::remember **P_peak = P_avg/duty.**
```

## Turn-on time and protection

### Turn-on time

After the gate pulse starts, the anode current does not jump at once.

- **Delay time** $t_d$: from the gate pulse until the anode current reaches 10 % of its final value. Carriers are being injected near the gate. A **larger gate current shortens the delay time**, because the carriers are injected faster.
- **Rise time** $t_r$: from 10 % to 90 % of the final current. It depends mostly on the **load** (an inductive load slows the rise), not much on the gate.
- **Spread time** $t_s$: the conducting area spreads from the gate edge over the whole cathode.

$$t_{on} = t_d + t_r\ (+\,t_s)$$

### di/dt protection: a series inductor

At the start of turn-on only a small area near the gate conducts. If the current rises too fast, all of it crowds into that small area and makes a **hot spot**, which can burn the device. A small inductor $L_s$ in series slows the rise. Right after turn-on almost the whole supply voltage is across $L_s$:

$$V = L_s\frac{di}{dt} \quad\Rightarrow\quad \left(\frac{di}{dt}\right)_{max} = \frac{V}{L_s} \quad\Rightarrow\quad L_s \ge \frac{V}{(di/dt)_{rated}}$$

### dv/dt protection: the RC snubber

A capacitor $C_s$ across the SCR cannot change its voltage instantly, so the anode voltage rises slowly, and $i = C_j\,dv/dt$ stays below the firing level. The series resistor $R_s$ limits the large current the capacitor would dump into the SCR when it turns on.

```remember
- Turn-on time = delay + rise (+ spread). **Larger gate current → shorter delay time**; rise time hardly changes.
- **di/dt** → series inductor: $(di/dt)_{max} = V/L_s$.
- **dv/dt** → RC **snubber** across the SCR.
- Overcurrent → fast-acting fuse (its $I^2t$ must be **less** than the SCR's $I^2t$ rating). Overvoltage → snubber, metal-oxide varistor.
- Heat → heat sink (see *Power electronics and power switches → Heat and thermal resistance*).
```

```example Worked example 6: size of the di/dt inductor
An SCR on a 400 V dc supply has a di/dt rating of 50 A/μs. Find the smallest series inductance.
:::given $\given{V = 400}$ V, $\given{(di/dt)_{max} = 50 \times 10^6}$ A/s
:::find $L_s$
:::idea At first only a small spot conducts; too quick a rise burns it.
:::step $L_s = V/(di/dt)$.
$\dfrac{400}{50 \times 10^6}$
:::step Divide.
$8 \times 10^{-6}$ H
:::answer $\ans{L_s \ge 8\ \mu\text{H}}$
:::more **Why so sensitive?** In the first microsecond only a spot next to the gate conducts: like a crowd at a single open door. If the current grows faster than the spot, it melts there: a "hot spot".

**Wrong turns**
- Dividing the other way.
- 8 mH.

**In easy units:** V ÷ (A/µs) = µH: 400/50 = 8 ✓.

**On ac:** use the **peak**: 400 V rms: 566 V: 11.3 µH: a common trap.

**Side effect:** the coil makes a voltage step at turn-off: so it goes together with a snubber.

**Often no coil is needed:** wires and transformer have some µH already. A straight wire has about 1 µH per metre: 8 m of wire would do it: so in practice a few turns or a ferrite ring over the cable are enough.
:::remember **L ≥ V/(di/dt).**
```

## SCRs in series and parallel

One SCR may not block enough voltage or carry enough current, so several are joined.

- **In series** to block a higher voltage.
- **In parallel** to carry a larger current.

Devices of the same type are never exactly alike. In series, the one with the smallest leakage takes the largest share of the blocking voltage; in parallel, the one with the smallest on-state drop takes the largest share of the current. So the string cannot be trusted to its full sum, and the devices are **derated**.

```formula
- **String efficiency** $= \dfrac{\text{actual rating of the string}}{n \times \text{rating of one device}}$
- **Derating factor** DRF $= 1 -$ string efficiency.
- Number in series: $\;n_s = \dfrac{V_{string}}{V_{device}\,(1 - \text{DRF})}$; number in parallel: $\;n_p = \dfrac{I_{string}}{I_{device}\,(1 - \text{DRF})}$, rounded **up**.
```

```example Worked example 7: number of SCRs in series
A 3 kV, 750 A circuit uses thyristors rated 800 V, 175 A, with a derating of 25 %. How many are needed in series?
:::given $\given{3000}$ V, $\given{800}$ V each, DRF $\given{0.25}$
:::find $n_s$
:::idea Voltage too high: in series. Current too high: in parallel. Take each device a little below its rating.
:::step Usable voltage per device.
$800 \times (1 - 0.25) = 800 \times 0.75 = 600$ V
:::step Number.
$3000/600 = 5$
:::answer $\ans{5\ \text{in series}}$
In parallel: $750 / (175 \times 0.75) = 750/131.25 = 5.7$, so 6 in parallel.
:::more **Working below the limit:** 25% derating means: of 800 V we use only 600. The rest is reserve, because devices in a row do not share evenly.

**Wrong turns**
- 3000/800 = 3.75 → 4: derating forgotten.
- Rounding down 5.7: always **up**: 5 would be overloaded.
- $800\times0.25 = 200$: 15 devices.

**String efficiency** is the same idea: $\dfrac{3000}{5\times800} = 0.75 = 1 - 0.25$ ✓. If a question gives the efficiency instead of the derating, use: n = V/(η·V_D).

**Total:** 5 × 6 = 30 thyristors.

**How do they share?** In series: equal **resistors in parallel** for the steady state, R-C for fast changes. In parallel: matched drops, equal lengths of wire, one common sink, and firing at the same moment.
:::remember **n = V/(V_D(1 − DRF)), round up.**
```

### Equal sharing in a series string
<!-- exam: gate -->

**Static sharing (off state, steady).** Put an equal resistor $R$ across each SCR. Take the worst case: one SCR has a leakage smaller by $\Delta I_b$ than all the others. Less of the string current goes through it, so more goes through its resistor and it gets the highest voltage $V_{bm}$. The other $n-1$ share the rest, $V_s - V_{bm}$. Writing the resistor currents gives

$$R = \frac{n V_{bm} - V_s}{(n-1)\,\Delta I_b}$$

**Dynamic sharing (during switching).** Each SCR stores a different charge when it turns off. A capacitor $C$ across each SCR soaks up the difference $\Delta Q$ without much change in voltage:

$$C = \frac{(n-1)\,\Delta Q}{n V_{bm} - V_s}$$

The same shape, with $\Delta I_b$ replaced by $\Delta Q$.

### Equal sharing in parallel

Current shares by the on-state drops. Adding a small series resistor to each SCR makes the resistor drops, not the small differences in device drops, set the sharing. With equal device drops, the two branch voltages are equal:

$$I_x R_x = I_y R_y$$

```example Worked example 8: current sharing by series resistors
Two thyristors x and y share a load. x has 0.06 Ω in series, y has 0.05 Ω in series, and y carries 120 A. Take the thyristor drops as equal. Find the current in x.
:::given $\given{R_x = 0.06\ \Omega}$, $\given{R_y = 0.05\ \Omega}$, $\given{I_y = 120}$ A
:::find $I_x$
:::idea Both branches have the same voltage.
:::step Equal branch voltages. $\fx{I_xR_x = I_yR_y}$
$I_x \times 0.06 = 120 \times 0.05$
:::step Right side.
$120 \times 0.05 = 6$ V
:::step Divide.
$I_x = 6/0.06 = 100$ A
:::answer $\ans{I_x = 100\ \text{A}}$
The larger resistor carries the smaller current.
:::more **Two roads side by side:** more traffic on the wider one.

**Wrong turns**
- $120\times\dfrac{0.06}{0.05} = 144$: turned round.
- Thinking the sum is 120: 120 A is only y; the load takes 220 A.

**How well do they share?** 100 : 120: not bad. If the thyristor drops differ by 0.1 V: $0.1/0.05 = 2$ A more or less only: the resistors dominate.

**Losses:** $100^2\times0.06 = 600$ W and $120^2\times0.05 = 720$ W: 1.3 kW: too dear for daily use: so on ac one takes a small transformer (coupled reactor): each current presses against the other until both are equal, nearly without loss.

**Share of the total:** x: $\dfrac{0.05}{0.11}$: like the current divider with the **other** resistor ✓.
:::remember **I_xR_x = I_yR_y.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks one-line facts about the SCR, and a short number now and then.

- p-n-p-n, three junctions. ON: all three forward biased. Forward blocking: the middle junction $J_2$ reverse biased.
- Latching current (to stay on when the gate pulse ends) > holding current (to keep conducting); ratio about 2 to 3.
- Ways to turn on: gate (normal), breakover voltage, dv/dt, temperature, light. The gate turns it ON, not OFF: semi-controlled.
- Pulse transformer or opto-coupler: isolation. di/dt: series inductor. dv/dt: RC snubber. Overcurrent: fuse.
- Larger gate current: shorter delay time.
- String efficiency and derating factor; series for voltage, parallel for current.

**Typical APSC-style question:** The minimum anode current needed to keep an SCR on just after the gate pulse is removed is the (A) holding current (B) latching current (C) gate current (D) leakage current. Answer: (B); latching current is larger than holding current.

### What GATE asks
<!-- exam: gate -->

GATE turns the same ideas into numbers.

- Gate pulse width on an L or RL load: $t = LI_L/V$, or solve $\frac{V}{R}(1 - e^{-tR/L}) = I_L$; a parallel resistor helps it latch.
- $i = C_j\,dv/dt$ for false turn-on; $L_s = V/(di/dt)$ for the series inductor.
- Gate power with $V_g = kI_g$: $P_g = V_g^2/k$; pulse firing allows higher peak power.
- Two-transistor model: turn-on when $\alpha_1 + \alpha_2 \to 1$.
- Number in a string, and current sharing by series resistors: $I_xR_x = I_yR_y$.

**Typical GATE-style question:** An SCR feeds a pure 10 H inductor from 100 V dc and has a latching current of 80 mA. The minimum gate pulse width is (A) 0.8 ms (B) 8 ms (C) 80 ms (D) 0.08 ms. Answer: (B).
