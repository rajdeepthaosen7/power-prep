## Grounded and ungrounded systems

```definition
**Neutral grounding (earthing)** means connecting the neutral point of a star-connected system (generator or transformer) to earth, either directly or through an impedance.
```

### What goes wrong in an ungrounded system

1. **Overvoltage on healthy phases.** When one phase touches earth, that phase is at earth potential, so the other two phases rise to **line voltage** ($\sqrt3$ times normal) above earth. Insulation must be designed for this.
2. **Arcing ground.** The earth-fault current is only the capacitive charging current. It can strike and go out repeatedly; each restrike builds up charge and voltage, producing transient overvoltages up to 5–6 times normal.
3. Earth faults are hard to detect, and relays are hard to set.

Grounding the neutral fixes the neutral at earth potential, so phase voltages stay at normal value, arcing grounds disappear, and an earth fault produces a clear fault current that relays can detect.

## Methods of grounding

```formula
| Method | How | Fault current | Used for |
|---|---|---|---|
| **Solid (effective) grounding** | neutral joined directly to earth | very large | low voltage (below 660 V) and EHV (above 33 kV), where insulation saving matters |
| **Resistance grounding** | resistor in neutral | limited | medium voltage, **3.3 kV to 11 kV** (some books up to 22 kV) |
| **Reactance grounding** | reactor in neutral | limited | between solid and resistance; generators |
| **Resonant (Peterson coil / arc-suppression coil) grounding** | reactor tuned to the line capacitance | almost zero (cancels the capacitive current) | 33 kV lines with frequent transient faults |
| **Grounding transformer** | zig-zag or Y-Δ transformer gives an artificial neutral | | systems with delta windings (no neutral) |
```

### The Peterson coil

When phase c touches earth in a system grounded through a reactor $L$, two currents flow in the fault: the **capacitive** current of the healthy phases (leading) and the **inductive** current of the reactor (lagging). Choose $L$ so they cancel:

```formula
$$I_L = I_C \quad\Rightarrow\quad \frac{V_{ph}}{\omega L} = 3\omega CV_{ph} \quad\Rightarrow\quad L = \frac{1}{3\omega^2C}$$
$C$ = capacitance of each line to earth.
```

```example Peterson coil inductance
:::given
50 Hz line, capacitance to earth 1 µF per phase.
:::find
Inductance of the Peterson coil.
:::step $\omega^2 = (314)^2$
$98\,596$
:::step $3\omega^2C = 3\times98\,596\times10^{-6}$
$0.2958$
:::step $L = 1/0.2958$
$3.38$ H
:::answer
About 3.4 H. Then the fault current is almost zero and the arc puts itself out.
```

```remember
- Grounding is done at **every voltage level**, normally at the **source** (generator or transformer neutral).
- An ungrounded system: phase-to-earth voltage of healthy phases rises to $\sqrt3$ times on an earth fault.
- Equipment grounding (earthing the metal body) is for safety; system/neutral grounding is for the system's behaviour.
```

## How the exam asks it

```remember
- Ungrounded: healthy phases rise to line voltage; arcing grounds.
- Solid: LV and EHV. Resistance: 3.3–11 kV. Resonant (Peterson coil): ~33 kV.
- Peterson coil $L = 1/(3\omega^2C)$.
```

```watchout
- The 3 in the Peterson coil formula: each healthy phase now sees line voltage ($\sqrt3$ times normal), and their two charging currents are 60° apart, so together they give $\sqrt3\times\sqrt3 = 3$ times one normal charging current.
```

**Typical GATE-style question:** *"A Peterson coil is used to…"* **Cancel the capacitive earth-fault current (arc suppression).**
