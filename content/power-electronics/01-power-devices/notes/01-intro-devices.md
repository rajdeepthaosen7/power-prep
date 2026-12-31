## What power electronics does

**Power electronics** changes electric power from one form to another, using semiconductor devices as **switches**. Four changes cover almost every converter:

| Change | Converter | Everyday example |
|---|---|---|
| ac to dc | **rectifier** | phone charger, battery charger, HVDC sending end |
| dc to dc | **chopper** (dc-dc converter) | laptop supply, electric car's 12 V system, solar charge controller |
| dc to ac | **inverter** | UPS, solar inverter, variable-speed motor drive |
| ac to ac | **ac voltage controller**, **cycloconverter** | fan regulator, light dimmer, soft starter |

All of them work the same way. Switches open and close many times a second, and the load sees only the pieces of the supply that the switches let through. A filter (an inductor or a capacitor) then smooths those pieces.

### Why switches and not a variable resistor

Suppose a 24 V battery must give 12 V to a 5 A load. There are two ways:

1. **Variable resistor (linear regulator).** Put a resistor (or a transistor used as one) in series and let it drop the extra 12 V. Its loss is $12 \times 5 = 60$ W. The load gets $12 \times 5 = 60$ W. Efficiency $= 60/120 = 50\,\%$.
2. **Switch.** Turn a switch fully ON for half the time and fully OFF for the other half, and smooth the result. The average output is $24 \times \tfrac12 = 12$ V.

Now look at the power **in the switch**, $p = v \times i$:
- When it is ON, the current flows but the voltage across it is almost zero (about 1 V). So $p \approx 1 \times 5 = 5$ W, and only for half the time: 2.5 W on average.
- When it is OFF, the full voltage is across it but almost no current flows. So $p \approx 0$.

The switch loses a few watts, where the resistor lost 60 W. **That is the whole reason power electronics exists.** A device that is always either fully ON or fully OFF has either almost no voltage or almost no current, so the product $v \times i$ is always small.

```definition
**Ideal switch:**
- **ON:** zero voltage drop, carries any current.
- **OFF:** zero leakage current, blocks any voltage.
- Changes from one state to the other in **zero time**.
- Needs **zero power** at its control terminal.

A real device falls short on each point, and each shortfall gives a loss or a limit:
- on-state drop: **conduction loss**;
- leakage when off: a small **blocking loss** (usually ignored);
- finite switching time: **switching loss** (lesson 5);
- control power: the **drive circuit** must supply it.
```

## Three kinds of switch by control

The question "what turns it ON, and what turns it OFF?" sorts every device into three families. Think of three ways of controlling water in a pipe.

**A non-return valve: the diode.** A non-return valve opens by itself when the water pushes forward, and shuts by itself when the water tries to flow back. Nobody works it. A power diode is a single p-n junction and behaves the same way: forward voltage makes it conduct, and when the current tries to reverse, it blocks (lesson 2). It has no control terminal at all. So it is **uncontrolled**: the circuit alone turns it on and off.

**A door latch: the SCR and the TRIAC.** Push a latched door once and it clicks shut and stays shut. Pushing the handle again does nothing; it opens only when someone pulls it from the other side. The SCR is four layers, p-n-p-n, which act as two transistors feeding each other (lesson 3). A gate pulse starts that loop, and then the loop holds itself on. The gate has done its job and has no further say. Only the circuit can turn it off, by bringing its current down below the holding current. So it is **semi-controlled**: ON by the gate, OFF by the circuit. A TRIAC is two SCRs built into one chip (lesson 6), so it is semi-controlled too.

**A tap: the transistors and the GTO.** Water flows from a tap only while you hold it open. A BJT, MOSFET or IGBT has no latching loop: it conducts only while its base or gate signal is there, and stops when the signal is taken away (lesson 5). The GTO is a thyristor whose gate is built strong enough to pull the latch open again with a large negative current (lesson 6). These are **fully controlled**: the control signal turns them both ON and OFF.

At least one APSC or GATE question in most years is built on this sorting. Here it is as a table, with the reason for each row:

```remember
| Kind | Turned ON by | Turned OFF by | Examples | Why |
|---|---|---|---|---|
| **Uncontrolled** | the circuit (forward voltage) | the circuit (current tries to reverse) | power diode | a single p-n junction, no control terminal |
| **Semi-controlled** | a gate pulse | the circuit only (current must fall below holding current) | thyristor (SCR), TRIAC | the p-n-p-n loop latches and holds itself on |
| **Fully controlled** | a gate/base signal | a gate/base signal | BJT, MOSFET, IGBT, GTO | no latch (transistors), or a gate strong enough to break it (GTO) |
```

### Current-controlled and voltage-controlled devices

The second way of sorting asks **what the control terminal needs**:

- A **current-controlled** (current-triggered) device needs a **current** into its control terminal. Why a current? Because its control terminal is a p-n junction, and the device works only when carriers are actually pushed across that junction. The BJT needs a steady base current all the time it is on ($I_B \ge I_C/\beta$). The SCR, GTO and TRIAC need a gate **current** pulse to turn on, and the GTO needs a large negative gate current to turn off.
- A **voltage-controlled** device needs only a **voltage** at its gate. The gate is insulated by a thin oxide layer, so almost no gate current flows. (It behaves like a small capacitor that is charged once.) The MOSFET and IGBT are voltage controlled. Two less common devices are also voltage controlled: the **MCT**, a thyristor with small MOSFETs built into its gate, and the **SIT**, whose channel is pinched shut by a gate voltage. Lesson 6 shows how both work.

This matters because a voltage-controlled device has a simple, low-power **drive circuit**. A large BJT carrying 100 A with $\beta = 10$ needs a 10 A base current, so its drive circuit is itself a power circuit.

### Majority-carrier and minority-carrier devices

The third way of sorting asks **which charge carriers carry the current**:

- In a **majority-carrier** (unipolar) device, the current is carried by one type of carrier only: the one that is already plentiful in that region (electrons in an n-channel). The power **MOSFET** is the only common example. No carriers of the other type are stored, so nothing has to be swept out when it turns off. As a result it switches **fastest**.
- In a **minority-carrier** (bipolar) device, both holes and electrons take part. When it conducts, carriers of the "wrong" type are injected into a region and **stored** there. The diode, BJT, thyristor, GTO and **IGBT** (its output part is a bipolar transistor) are of this type.

The stored charge has a good side and a bad side:
- **Good:** it floods the thick, lightly doped region of a high-voltage device with carriers, so that region's resistance falls sharply while the device conducts. This is called **conductivity modulation**. It gives bipolar devices a **low on-state drop even at high voltage ratings**.
- **Bad:** at turn-off the stored charge must be removed first, by recombination or by a reverse current. That takes time, so the device **switches more slowly** and loses extra energy.

```definition
- **Current controlled:** BJT, SCR, GTO, TRIAC. **Voltage controlled:** MOSFET, IGBT (and MCT, SIT).
- **Majority carrier:** MOSFET (and the Schottky diode). **Minority carrier:** diode, BJT, SCR, GTO, IGBT.
- Majority-carrier devices are fast but have a high drop at high voltage. Minority-carrier devices are slower but have a low drop at high voltage.
```

## Switch quadrants

When designing a converter, first ask two questions about each switch position in the circuit:
1. When the switch is **ON**, which way must the current flow: one direction, or both?
2. When the switch is **OFF**, which polarity of voltage must it block: one, or both?

Draw the switch current $i$ (flowing in at terminal P and out at Q) on the vertical axis, and the voltage $v$ (P with respect to Q) on the horizontal axis. Then:
- the **ON** state of a switch is a stretch of the **vertical axis** ($v \approx 0$, current up or down);
- the **OFF** state is a stretch of the **horizontal axis** ($i \approx 0$, voltage to the right or left).

Here is each device read this way:

- **Diode.** It conducts forward current (up the vertical axis) and blocks reverse voltage (left on the horizontal axis). It cannot block forward voltage: put forward voltage on it and it simply conducts.
- **Thyristor (SCR).** It conducts forward current only, and it blocks **both** forward and reverse voltage. (It blocks forward voltage until it gets a gate pulse, and it blocks reverse voltage naturally.) So it is **voltage-bidirectional** and current-unidirectional: a **two-quadrant** switch.
- **Transistor alone (BJT, IGBT, MOSFET).** It conducts forward current and blocks forward voltage. It blocks reverse voltage poorly: a few volts for a BJT or IGBT, and none for a MOSFET, because its built-in **body diode** conducts in reverse. So it is a one-quadrant switch.
- **Transistor + series diode** (the diode points the same way as the transistor's current). Forward current flows through both. Forward voltage is blocked by the transistor, reverse voltage by the diode. The result has the same quadrants as an SCR, but it is **fully controlled**. This is the switch of a **current source inverter**.
- **Transistor + anti-parallel diode** (the diode is across the transistor, pointing the other way). Forward current flows through the transistor, and reverse current through the diode, so current flows in **both** directions. Forward voltage is blocked by the transistor. Reverse voltage forward-biases the diode, so the pair **cannot** block reverse voltage. This is the switch of a **voltage source inverter**, and of every chopper that regenerates.
- **TRIAC, two SCRs in anti-parallel, or two transistor + series-diode pairs in anti-parallel.** These carry current both ways and block voltage both ways: a **four-quadrant** (ac) switch.

```remember
| Switch | ON: carries current | OFF: blocks voltage | Name |
|---|---|---|---|
| Diode | forward only | reverse only (it cannot block forward) | uncontrolled |
| Thyristor (SCR) | forward only | **both** forward and reverse | **voltage-bidirectional**, two-quadrant |
| MOSFET, IGBT, BJT alone | forward | forward only (MOSFET has a body diode that conducts in reverse) | one-quadrant |
| Transistor + **series** diode | forward only | **both** polarities | voltage-bidirectional (current source inverter switch) |
| Transistor + **anti-parallel** diode | **both** directions | forward only | **current-bidirectional** (voltage source inverter switch) |
| TRIAC, or two SCRs in anti-parallel | both | both | four-quadrant (ac switch) |
```

To check any combination quickly, ask four questions: can it carry forward current, can it carry reverse current, can it block forward voltage, can it block reverse voltage? For each one, trace which element carries the current or blocks the voltage. If some element conducts when a voltage is applied, the combination cannot block that polarity.

```example Worked example 1: which switch blocks both polarities?
Four switches: (i) IGBT with an anti-parallel diode, (ii) IGBT with a series diode, (iii) thyristor, (iv) thyristor with an anti-parallel diode. Which can block voltage of either polarity when OFF?
:::given the four arrangements
:::find which block both polarities
:::idea Follow the reverse voltage: is there any diode that would let it through?
:::step (i): reverse voltage forward-biases the anti-parallel diode.
cannot block reverse
:::step (ii): forward voltage is blocked by the IGBT, reverse voltage by the series diode.
blocks both
:::step (iii): a thyristor has two blocking junctions.
blocks both
:::step (iv): the anti-parallel diode conducts on reverse voltage.
cannot block reverse
:::answer $\ans{\text{(ii) and (iii)}}$
:::more **A finger walks backwards:** start at the lower terminal with +, go up. Is there a diode whose arrow points your way? Then the switch lets the reverse voltage through.

**Wrong turns**
- "(ii) can also carry reverse current": no: it only **blocks** both ways and carries one way. Blocking and carrying are two different questions.
- A plain IGBT without diode: most types stand only some ten volts backwards: count it as not blocking.

**Where is it needed?**
- blocks both: current source inverter, ac side of rectifiers, matrix converter
- blocks one, carries both: voltage source inverter: IGBT + antiparallel diode: the most used switch of all

**The price of (ii):** current passes two devices: two drops, about 3 V instead of 1.7: more loss. So one takes it only if blocking in both directions is really needed.
:::remember **Series diode or thyristor: blocks both. Antiparallel diode: never.**
```

```example Worked example 2: block one polarity, carry both ways
A switch must block only positive voltage $V$ (P positive) when OFF, but carry current in both directions when ON. Which arrangement works: (a) IGBT alone, (b) IGBT with anti-parallel diode, (c) IGBT with series diode, (d) IGBT with series diode and an extra diode across the pair?
:::given block $\given{+V}$ only; carry $\given{\pm I}$
:::find the arrangement
:::idea Two questions: is there a way back for the current? And does a transistor stand in the forward way?
:::step (a) IGBT alone: no path for reverse current.
fails
:::step (b) Forward current flows through the IGBT and reverse current through the diode. Positive voltage is blocked by the IGBT, and the diode is reverse biased by it.
works
:::step (c) The series diode stops reverse current.
fails
:::step (d) The extra diode across the pair carries the reverse current. Positive voltage is blocked by the IGBT and series diode, and the extra diode is reverse biased by it.
works
:::answer $\ans{\text{(b) and (d)}}$. Any arrangement that gives a path for reverse current and blocks positive voltage will do.
:::more **Why must an inverter switch carry both ways?** A motor is a coil: when the voltage has already turned round, the current still runs in the old direction for a while. It needs a way back: the diode.

**Wrong turns**
- Forgetting (d), since it looks strange. In GATE questions of the type "which are correct" check **each** arrangement by itself.
- (c): it blocks both ways, but there is no way back.

**Table with quadrants**

| switch | voltage blocked | current |
|---|---|---|
| diode | − | + |
| MOSFET, IGBT with diode | + | + and − |
| thyristor, IGBT + series diode | + and − | + |
| TRIAC, two IGBTs back to back | + and − | + and − |

Learn this table: nearly every question of the kind "V-I plane of the switch" is one of its rows.
:::remember **Current both ways = antiparallel diode.**
```

## Heat and thermal resistance
<!-- exam: gate -->

Every watt lost in a device turns into heat in its junction. The heat flows out through the case and the heat sink into the air. A junction that gets too hot (above about 125 to 175 °C for silicon) destroys the device. So the designer must know how hot the junction gets.

Heat flows just as current flows through resistors:

| Electric circuit | Heat flow |
|---|---|
| current $I$ (A) | heat flow (power lost) $P$ (W) |
| voltage difference $V$ (V) | temperature difference $\Delta T$ (°C) |
| resistance $R = V/I$ (Ω) | **thermal resistance** $\theta = \Delta T/P$ (°C/W) |

So thermal resistance is the **temperature difference divided by the power** flowing through it. A large $\theta$ means a small power heats the junction a lot.

Heat leaves the junction through three "resistors" in series: junction to case ($\theta_{jc}$), case to sink ($\theta_{cs}$) and sink to air ($\theta_{sa}$). They add, just as series resistors do:

```formula
$$\fx{\theta = \frac{\Delta T}{P}} \qquad (\text{°C/W})$$
$$T_j = T_a + P\,(\theta_{jc} + \theta_{cs} + \theta_{sa})$$
- $T_j$ = junction temperature, $T_a$ = ambient (air) temperature, $P$ = average power lost in the device.
- Thermal resistance between the body (case) and the ambient = (temperature difference from body to ambient) ÷ (average power dissipated).
```

```example Worked example 3: how hot is the junction?
A device loses $\given{30\ \text{W}}$. $\theta_{jc} = \given{0.5}$, $\theta_{cs} = \given{0.3}$ and $\theta_{sa} = \given{1.2}$ °C/W. The air is at $\given{40}$ °C. Find the junction temperature.
:::given $P = 30$ W, the three thermal resistances, $T_a = 40$ °C
:::find $\find{T_j}$
:::idea Heat flows like current, temperature is like voltage, and the layers are resistors in series.
:::step Total thermal resistance (series, so add).
$0.5 + 0.3 + 1.2 = 2.0$ °C/W
:::step Temperature rise $= P\theta$.
$30 \times 2.0 = 60$ °C
:::step Add the air temperature.
$40 + 60 = 100$ °C
:::answer $\ans{T_j = 100\ \text{°C}}$. This is safe for a silicon device rated for 125 °C or more.
:::more **A chain of three doors:** junction → case → heat sink → air. At each door the temperature falls: 15, 9 and 36 °C. So the sink stands at 76 °C, the case at 85 °C ✓ (40 + 36, + 9).

**Wrong turns**
- Forgetting the 40 °C of the air: "60 °C".
- Adding the resistances in parallel.

**What may be the largest loss** at 125 °C? $\dfrac{85}{2.0} = 42$ W. In summer with 50 °C air: 37 W. So devices give less in hot places.

**What helps most?** The largest resistance is the sink to air (1.2): a fan makes 0.4 of it: junction $40 + 30\times1.2 = 76$ °C. The $\theta_{jc}$ cannot be changed: it is built in.

**For short pulses** the heat has no time to spread: then one uses the transient impedance Z(t), which is smaller.
:::remember **T_j = T_a + P·Σθ.**
```

## Choosing a device

Each device wins on one thing and loses on another. Two numbers decide the choice: the **power** (voltage × current) and the **switching frequency**.

- **High frequency means many switching events per second.** Each event loses some energy, so the switching loss is (energy per event) × (frequency). Only a fast device, with a small energy per event, can work at hundreds of kHz.
- **High voltage needs a thick, lightly doped layer.** In a majority-carrier device (the MOSFET) that layer stays highly resistive, so its on-resistance rises very steeply with the voltage rating. In a minority-carrier device, the stored charge lowers that resistance (conductivity modulation), so the drop stays low.

Putting the two together gives a map. Each device has its own patch of it:

![Map of power rating against switching frequency (both on log scales): the SCR holds the high-power, low-frequency corner (kV and kA at 50 Hz); the GTO sits a little lower and faster; the IGBT covers the middle (drives, UPS, up to tens of kHz); the MOSFET holds the low-power, high-frequency corner (SMPS and chargers, up to MHz)](fig:pe1-device-map)

Read the map with the two reasons above in mind:

- **Bottom right, the MOSFET.** It stores no charge, so each switching wastes very little energy: it can switch at hundreds of kHz. But with no conductivity modulation its drop grows steeply with voltage, so it stays at low voltage. Example: a 100 W, 20 V laptop charger at 200 kHz, or any SMPS at 20 to 100 kHz and above.
- **The middle, the IGBT.** Its MOS gate is easy to drive and its bipolar output keeps the drop low at hundreds of volts to a few kV. The tail current at turn-off limits it to about 20 to 50 kHz. Motor drives, inverters, UPS.
- **Top left, the thyristor (SCR).** Its p-n-p-n latch floods the whole chip with carriers, so it has the lowest drop at the highest ratings (several kV, several kA), and it needs only a short gate pulse. But it cannot be turned off by its gate and has a long turn-off time, so it stays at mains frequency. HVDC, large rectifiers, soft starters.
- **Next to it, the GTO.** A thyristor whose gate can turn it off, but only with a huge negative gate current and a big snubber, and with a tail: high power, low frequency.
- **The BJT** is not on the map any more: it needs a large continuous base current and suffers second breakdown, so the IGBT and MOSFET have replaced it.

```remember
- **Highest switching speed**: power **MOSFET** (majority carrier, nothing stored): SMPS, chargers.
- **IGBT**: medium and high power, up to about 20 to 50 kHz (tail current): motor drives, inverters, UPS.
- **Thyristor (SCR)**: highest voltage and current ratings, mains frequency (no gate turn-off, long turn-off time): HVDC, large rectifiers, soft starters.
- **GTO**: thyristor turned off by a large negative gate current; high power, low frequency.
- **BJT**: largely replaced (large base current, second breakdown).
- Order of speed (fastest first): MOSFET > IGBT > BJT > GTO > SCR, because the stored charge grows down the list. Order of power rating (highest first): SCR > GTO > IGBT > BJT > MOSFET, because conductivity modulation (and the latch) keeps the drop low at high ratings.
```

```example Worked example 4: pick the device
Pick a device for each: (a) a 100 W laptop charger giving 20 V, switching at 200 kHz; (b) a 75 kW motor drive on a 600 V dc link at 8 kHz; (c) a 500 MW HVDC converter valve at 50 Hz.
:::given three applications
:::find the best device for each
:::idea First voltage and power, then frequency.
:::step (a) Low voltage, very high frequency: switching loss decides.
power MOSFET
:::step (b) Medium voltage and power, a few kHz: it needs a low drop and moderate speed.
IGBT
:::step (c) Thousands of volts and amperes at mains frequency: the ratings decide, and speed does not matter.
thyristor (often light-triggered)
:::answer $\ans{\text{(a) MOSFET, (b) IGBT, (c) thyristor}}$
:::more **Two questions decide:** how much voltage and current? How often per second?

**Why not a MOSFET at 600 V dc and 75 kW?** Its on-resistance grows with about $V^{2.5}$: at more than 100 A it would burn hundreds of watts. **Why not an IGBT at 200 kHz?** Its current dies slowly ("tail"): each switching costs energy: 200 000 times a second is too much.

**Wrong turns**
- Choosing by power alone.
- Thyristor in a chopper: it cannot be switched off by its gate.

**Newer devices:** SiC MOSFET: 1200 V and fast: electric cars. GaN: up to 650 V, very fast: tiny phone chargers.

**Typical frequencies:** thyristor 50 Hz to 1 kHz, GTO some 100 Hz, IGBT up to 20 kHz (just above what we can hear), MOSFET 50 kHz to 1 MHz.
:::remember **Small and fast: MOSFET. Middle: IGBT. Huge and slow: thyristor.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks which kind of switch each device is, in one line. If you can picture the valve, the latch and the tap in *Three kinds of switch by control*, you can answer most of them.

- Switches are fully ON or fully OFF, so $v \times i$ in them is small. That is why converters are efficient.
- A p-n junction (a diode) is a **unidirectional** switch: it lets current pass one way only, and nobody controls it.
- A thyristor is a **controlled switch**: the gate decides when it turns on.
- Uncontrolled: diode. Semi-controlled: SCR, TRIAC. Fully controlled: BJT, MOSFET, IGBT, GTO.
- Current controlled: BJT, SCR, GTO, TRIAC. Voltage controlled: **MOSFET**, IGBT.
- Fastest: MOSFET (laptop chargers, SMPS at 20 to 100 kHz and more). Highest power: SCR.

**Typical APSC-style question:** A p-n junction acts as a (A) controlled switch (B) bidirectional switch (C) unidirectional switch (D) none of these. Answer: (C).

### What GATE asks
<!-- exam: gate -->

GATE draws the switch and asks what it can do, or gives numbers for heat.

- Only the MOSFET is a majority-carrier device; the IGBT, diode and thyristor are minority-carrier devices.
- Switch quadrants: draw $i$ against $v$. ON = a stretch of the current axis, OFF = a stretch of the voltage axis.
- SCR, and transistor + series diode: block both polarities, conduct one way (voltage-bidirectional). Transistor + anti-parallel diode: conducts both ways, blocks one polarity (current-bidirectional).
- To check any combination, trace which element carries each current and which element blocks each voltage.
- Thermal resistance $= \Delta T / P$; resistances in the heat path add like series resistors.

**Typical GATE-style question:** A switch must block positive voltage only and carry current both ways. Which works: (A) IGBT alone (B) IGBT with an anti-parallel diode (C) IGBT with a series diode (D) SCR? Answer: (B).
