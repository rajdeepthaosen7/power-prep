## The DC potentiometer

A **potentiometer** measures an unknown emf by **balancing** it against a known voltage drop along a uniform resistance wire (the slide wire). It is a **null** instrument.

How it works:
1. A steady **working battery** drives a constant current through the slide wire, so the drop per unit length is uniform (volts per mm).
2. The unknown emf is connected, through a galvanometer, between one end of the wire and a sliding contact.
3. The slider is moved until the galvanometer reads **zero**. At that point the unknown emf equals the drop across the length of wire up to the slider.

```remember
At balance **no current** is drawn from the unknown source, so its internal resistance causes no error: the potentiometer measures the true **emf**, not a terminal voltage. That is its great advantage over a voltmeter.
```

![The potentiometer: the unknown emf is balanced against the drop along a uniform wire](fig:me2-pot)

## Standardization

Before use, the drop per unit length is set accurately using a **standard cell** (Weston cadmium cell, 1.0186 V) of known emf:

```formula
$$\frac{E_1}{E_2} = \frac{l_1}{l_2} \qquad\text{(emf ∝ balancing length)}$$
```

```example Test cell emf
:::given
Standard cell 1.18 V balances at 600 mm; test cell balances at 680 mm.
:::find
Emf of the test cell.
:::step Volts per mm: $1.18/600$
$1.967$ mV/mm
:::step $E = 680\times1.967$ mV
$1.337$ V
:::answer
About 1.34 V. (The slide-wire length and 2 V range do not enter.)
```

## Sources of error and their cures

```remember
- **Stray thermal emfs** (thermocouple effects where different metals meet): take a second reading with the polarities of the supply and the unknown **reversed**, and average. Thermal emfs do not reverse, so they cancel.
- **Drift of the working current**: re-standardize often against the standard cell.
- Non-uniform slide wire: calibrate.
```

## Uses of the DC potentiometer

```remember
- Measuring emf precisely; calibrating voltmeters (with a volt-ratio box for high voltages).
- Calibrating ammeters (measure the drop across a standard resistance).
- **Precision measurement of resistance**: compare the drops across the unknown and a standard resistance carrying the same current.
- Calibrating wattmeters (Power and energy, topic 2).
```

## AC potentiometers

```formula
| Type | Reads |
|---|---|
| **Polar** (Drysdale) | magnitude and phase angle of the unknown voltage |
| **Coordinate** (Gall) | in-phase and quadrature components |
```

They must be standardized with a **transfer instrument** (an electrodynamometer or thermal instrument, which reads the same on AC and DC), because there is no AC standard cell.

## How the exam asks it

```remember
- Potentiometer = null method; draws no current from the unknown at balance → measures true emf.
- $E_1/E_2 = l_1/l_2$; standardize with a standard cell.
- Reverse and average → cancels thermal emfs.
- Precision resistance measurement → potentiometer method.
```

```watchout
- Megger, ammeter and voltmeter are deflection instruments; potentiometers and bridges are null methods.
```

**Typical GATE-style question:** A dc potentiometer is preferred for measuring emf because at balance (A) it draws maximum current (B) it draws no current from the source being measured (C) its wire has no resistance (D) it needs no standard cell. Answer: (B)
