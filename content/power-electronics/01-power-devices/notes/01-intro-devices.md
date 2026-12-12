## What power electronics does

**Power electronics** changes electric power from one form to another using semiconductor **switches**: ac to dc (rectifier), dc to dc (chopper), dc to ac (inverter), ac to ac (ac voltage controller, cycloconverter). A phone charger, a UPS, a solar inverter, a locomotive drive and an HVDC terminal are all power electronic converters.

The key idea: a switch is either fully **ON** (current flows, almost no voltage across it) or fully **OFF** (voltage across it, almost no current). In both states the power in the switch, $v \times i$, is nearly zero. So a converter made of switches can handle kilowatts with very little loss. A transistor used as a variable resistor (as in a linear amplifier) would waste a large part of the power as heat.

```definition
**Ideal switch:**
- ON: zero voltage drop, any current.
- OFF: zero leakage current, any voltage.
- Switches between the two in zero time, with zero power to control it.

Real devices come close but have an on-state drop, a small leakage, a finite switching time and need some gate (control) power. These cause **conduction losses** and **switching losses**.
```

## Three kinds of switch by control

```remember
| Kind | Turned ON by | Turned OFF by | Examples |
|---|---|---|---|
| **Uncontrolled** | the circuit (forward voltage) | the circuit (current tries to reverse) | power diode |
| **Semi-controlled** | a gate pulse | the circuit only (current must fall below holding current) | thyristor (SCR), TRIAC |
| **Fully controlled** | a gate/base signal | a gate/base signal | BJT, MOSFET, IGBT, GTO |
```

```definition
Two more ways of sorting devices:
- **Current-controlled** devices need a continuous base or gate **current** to stay on (BJT, and the GTO's turn-off pulse is a large current). **Voltage-controlled** devices need only a gate **voltage**, almost no gate current (MOSFET, IGBT): simple, low-power drive circuits.
- **Majority-carrier** (unipolar) device: current carried by one type of carrier: the **MOSFET** only. No stored minority charge, so it switches **fastest**. **Minority-carrier** (bipolar) devices: diode, BJT, thyristor, GTO, and the **IGBT** (its output part is bipolar). They have stored charge, so they switch more slowly, but they have a lower on-state drop at high voltage (conductivity modulation).
```

## Switch quadrants

Draw the switch's current $i$ (into its + terminal) against its voltage $v$. A switch may need to:
- **carry** current in one or both directions when ON, and
- **block** voltage of one or both polarities when OFF.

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

```example Worked example 1: which switch blocks both polarities?
Four switches: (i) IGBT with an anti-parallel diode, (ii) IGBT with a series diode, (iii) thyristor, (iv) thyristor with an anti-parallel diode. Which can block voltage of either polarity when OFF?
:::given the four arrangements
:::find which block both polarities
:::step (i): reverse voltage forward-biases the anti-parallel diode.
cannot block reverse
:::step (ii): forward voltage is blocked by the IGBT, reverse voltage by the series diode.
blocks both
:::step (iii): a thyristor has two blocking junctions.
blocks both
:::step (iv): the anti-parallel diode conducts on reverse voltage.
cannot block reverse
:::answer $\ans{\text{(ii) and (iii)}}$
```

## Choosing a device

```remember
- **Highest switching speed**: power **MOSFET** (hundreds of kHz; majority carrier). Use it in low-voltage, high-frequency supplies such as a 100 W, 20 V laptop charger at 200 kHz.
- **IGBT**: medium and high power (hundreds of volts to a few kV), up to about 20–50 kHz: motor drives, inverters, UPS.
- **Thyristor (SCR)**: highest voltage and current ratings (several kV, several kA), low frequency (mains, 50 Hz), cheap: HVDC, large rectifiers, soft starters.
- **GTO**: like a thyristor that can also be turned off by a negative gate current; high power, low frequency.
- **BJT**: largely replaced by the IGBT and MOSFET.
- Order of speed (fastest first): MOSFET > IGBT > BJT > GTO > SCR. Order of power rating (highest first): SCR > GTO > IGBT > BJT > MOSFET.
```

## How the exam asks it

- Switches are ON or OFF, so the converter loss is small.
- Uncontrolled (diode), semi-controlled (SCR, TRIAC), fully controlled (BJT, MOSFET, IGBT, GTO).
- MOSFET: majority carrier, voltage controlled, fastest. IGBT: MOS input, bipolar output.
- SCR blocks both polarities and conducts one way; transistor + series diode does the same; transistor + anti-parallel diode conducts both ways.

**Typical GATE-style question:** Which of these is a fully controlled device (can be turned on and off from its control terminal)? (A) diode (B) SCR (C) IGBT (D) TRIAC. Answer: (C)
