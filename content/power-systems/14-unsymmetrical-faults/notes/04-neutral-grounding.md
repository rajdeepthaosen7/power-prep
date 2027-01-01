## Grounded and ungrounded systems

```definition
**Neutral grounding (earthing)** means connecting the neutral point of a star-connected system (generator or transformer) to earth, either directly or through an impedance.
```

Why care where the neutral sits? Because the insulation of every phase is built for the voltage between that phase and **earth**. If the neutral is tied to earth, that voltage is fixed at $V_{ph}$. If the neutral is free, nothing holds it at earth potential, and the phase-to-earth voltages can move.

### What goes wrong in an ungrounded system

**1. Healthy phases rise to line voltage.** Suppose phase c touches earth. Phase c's terminal is now at earth potential. The three phase voltages still form the same triangle (the source does not change), so the whole triangle slides until its corner c sits on earth. Measured from earth, phase a is now at $V_a - V_c = V_{ac}$ and phase b at $V_{bc}$: both are **line voltages**, $\sqrt3V_{ph}$. The neutral itself has moved to $-V_c$, one full phase voltage away from earth.

![Ungrounded system: one phase to earth lifts the other two to line voltage](fig:c-ps14-ungrounded)

```example Healthy-phase voltage, ungrounded
An ungrounded $\given{11\ \text{kV}}$ system has an earth fault on one phase. Find the voltage to earth of the healthy phases.
:::given 11 kV line voltage, neutral not grounded
:::find voltage of healthy phases to earth
:::idea The faulted phase pulls earth up to itself. The other two are now a full line voltage away from earth.
:::step Normal phase-to-earth voltage $11/\sqrt3$
$6.35$ kV
:::step After the fault each healthy phase sits at line voltage
$\sqrt3\times6.35 = 11$ kV
:::answer $\ans{11\ \text{kV}}$, so the insulation of every phase must stand full line voltage, not 6.35 kV.
:::more **A floating raft:** hold one corner down on the ground and the others rise.

**Wrong turns**
- 6.35: nothing changes: true for solid grounding ✓.
- 19 kV: √3 once more.

**The line voltages** do not change at all: motors run on: this is the reason for ungrounded systems: no trip at the first fault ✓.

**Fault current:** only the capacitive 3ωCV_ph: a few amperes: hard for relays to find: search by voltage of the open delta: 3V₀.

**Danger:** arcing grounds: arc goes out and comes back, charging the line up to 3 to 5 times ✓; and a second fault on another phase is a full short circuit.

**Lightning arresters:** 100% arrester for ungrounded, 80% for effectively grounded ✓ MCQ: X₀/X₁ < 3 and R₀/X₁ < 1.

**Insulation price:** small at 11 kV, huge at 132 kV: so above 66 kV everything is solidly grounded.
:::remember **Ungrounded: × √3.**
```

**2. Arcing ground.** With the neutral free, the only path for earth-fault current is the line's capacitance to earth. That current is small, so the arc at the fault goes out at a current zero. But the capacitances are left charged, the voltage across the gap builds up again, and the arc restrikes. Each strike-and-quench cycle can leave more charge behind, like pushing a swing in time with its motion, and transient overvoltages of 5 to 6 times normal can build up.

**3. Earth faults are hard to see.** A small capacitive current gives relays little to measure, so the fault may sit on the system unnoticed until a second fault on another phase turns it into a line-to-line fault.

Grounding the neutral fixes the neutral at earth potential. Phase voltages stay at normal value, arcing grounds disappear, and an earth fault produces a clear fault current that relays can detect.

## Methods of grounding

The choice is a trade-off. A direct connection keeps voltages lowest (cheaper insulation) but makes earth-fault current largest. Putting an impedance in the neutral limits that current, and through note 03's formula the neutral impedance appears as $3Z_n$ in the zero-sequence path, so a modest $Z_n$ has a large effect.

```formula
| Method | How | Fault current | Used for |
|---|---|---|---|
| **Solid (effective) grounding** | neutral joined directly to earth | very large | low voltage (below 660 V) and EHV (above 33 kV), where insulation saving matters |
| **Resistance grounding** | resistor in neutral | limited | medium voltage, **3.3 kV to 11 kV** (some books up to 22 kV) |
| **Reactance grounding** | reactor in neutral | limited | between solid and resistance; generators |
| **Resonant (Peterson coil / arc-suppression coil) grounding** | reactor tuned to the line capacitance | almost zero (cancels the capacitive current) | 33 kV lines with frequent transient faults |
| **Grounding transformer** | zig-zag or Y-Δ transformer gives an artificial neutral | | systems with delta windings (no neutral) |
```

Why solid at EHV? At 220 kV or 400 kV, insulation is the costliest part of the line. Solid grounding means insulators sized for $V_{ph}$, not $\sqrt3V_{ph}$, and the large fault current is cleared fast by relays and breakers anyway.

## The Peterson coil
<!-- gate: skip -->

**The idea.** In an ungrounded system the earth-fault current is purely capacitive, and that is what keeps the arc restriking. Put an inductor in the neutral. On an earth fault, the inductor sees the neutral's shift of one phase voltage and passes a **lagging** current through the fault. The line capacitance passes a **leading** current through the same fault. Size the inductor so the two are equal and opposite, and the fault current is almost zero: the arc has nothing to feed on and goes out by itself.

![Peterson coil: the coil's lagging current cancels the capacitive current at the fault](fig:c-ps14-peterson)

**Where the 3 comes from.** With phase c earthed, each healthy phase sees line voltage across its capacitance to earth, so each charging current is $\sqrt3\,\omega CV_{ph}$. The two voltages $V_{ac}$ and $V_{bc}$ are 60° apart, so their currents add like two equal vectors 60° apart: the sum is $\sqrt3$ times one of them. Total:
$$I_C = \sqrt3\times\sqrt3\,\omega CV_{ph} = 3\omega CV_{ph}$$
The coil sees the neutral shift $V_{ph}$, so $I_L = V_{ph}/(\omega L)$. Set them equal:

```formula
$$I_L = I_C \quad\Rightarrow\quad \frac{V_{ph}}{\omega L} = 3\omega CV_{ph} \quad\Rightarrow\quad L = \frac{1}{3\omega^2C}$$
$C$ = capacitance of each line to earth. Equivalently, $X_L = \dfrac{1}{3\omega C} = \dfrac{X_C}{3}$.
```

```example Peterson coil inductance
A $\given{50\ \text{Hz}}$ line has a capacitance to earth of $\given{1\ \mu\text{F}}$ per phase. Find the inductance of the Peterson coil.
:::given $f = 50$ Hz, $C = 1\ \mu$F per phase
:::find $L$
:::idea The coil draws just as much lagging current as the line's capacitors lead.
:::step $\omega^2 = (314)^2$
$98\,596$
:::step $3\omega^2C = 3\times98\,596\times10^{-6}$
$0.2958$
:::step $L = 1/0.2958$
$3.38$ H
:::answer $\ans{L \approx 3.4\ \text{H}}$. Then the fault current is almost zero and the arc puts itself out.
:::more **A swing in balance:** what the capacitors take, the coil gives.

**Wrong turns**
- 1/(ω²C) = 10.1 H: the 3 forgotten.
- C given for the whole line: read "per phase".
- Farad and µF.

**Numbers for 33 kV:** capacitive fault current: 3 · 314 · 10⁻⁶ · 19,050 = 17.95 A; coil: 19,050/(314 · 3.38) = 17.95 A ✓ equal and opposite: zero at the fault.

**Rating of the coil:** 19.05 kV · 17.95 A = 342 kVA, short time ✓ a frequent second part.

**Why 3C?** Seen from the neutral the three capacitors are parallel.

**Under- or over-compensated?** Lines are switched: C changes: taps on the coil; one stays some percent off resonance.

**Where?** Overhead lines at medium voltage with much lightning: 80% of the faults heal by themselves ✓.

**Names:** arc suppression coil, ground fault neutralizer: the same thing.
:::remember **ωL = 1/(3ωC).**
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
- Peterson coil $L = 1/(3\omega^2C)$, from $I_C = 3\omega CV_{ph}$.
```

```watchout
- The 3 in the Peterson coil formula: each healthy phase now sees line voltage ($\sqrt3$ times normal), and their two charging currents are 60° apart, so together they give $\sqrt3\times\sqrt3 = 3$ times one normal charging current.
```

**Typical GATE-style question:** *"A Peterson coil is used to…"* **Cancel the capacitive earth-fault current (arc suppression).**
