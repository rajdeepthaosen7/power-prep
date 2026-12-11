## The power diode

A **power diode** is a p-n junction made to carry large currents and block large reverse voltages. To block a high voltage it has a thick, **lightly doped** middle (drift) region between the p and n layers. When it conducts, this region is flooded with carriers from both sides (**conductivity modulation**), so its resistance falls and the on-state drop stays about 0.7–1.5 V even at large current.

```definition
- **Forward bias** (anode positive): conducts after the knee voltage (about 0.7 V for silicon).
- **Reverse bias**: blocks, with only a tiny leakage current, up to the **peak inverse voltage** (PIV) rating; beyond it the diode breaks down.
- A diode is an **uncontrolled** switch: the circuit turns it on and off.
- Types: general purpose (rectifiers at 50 Hz, slow), fast recovery (choppers, inverters), Schottky (metal–semiconductor, very fast, low drop, low voltage).
```

## Conduction loss: the straight-line model

The forward characteristic of a power diode (and of other devices in the on state) is drawn as a straight line: no current until a threshold $V_0$, then a slope (resistance) $r$.

```formula
- On-state voltage: $v = V_0 + r\,i$.
- Conduction power loss at a steady current $I$: $P = V_0I + I^2r$.
- For a varying current: $P = V_0I_{avg} + I_{rms}^2\,r$.
- Slope $r = \dfrac{\Delta V}{\Delta I}$ read from the graph.
```

```example Worked example 1: diode loss from its graph
The straight-line forward characteristic of a power diode starts at 1.0 V and reaches 50 A at 1.8 V. Find the loss for a steady 15 A.
:::given $\given{V_0 = 1.0}$ V; 50 A at $\given{1.8}$ V; $\given{I = 15}$ A
:::find power loss
:::step Slope resistance.
$r = \dfrac{1.8 - 1.0}{50} = \dfrac{0.8}{50} = 0.016\ \Omega$
:::step Threshold part.
$V_0I = 1.0 \times 15 = 15$ W
:::step Resistance part.
$I^2r = 225 \times 0.016 = 3.6$ W
:::step Total.
$15 + 3.6 = 18.6$ W
:::answer $\ans{18.6\ \text{W}}$
Check: the drop at 15 A is $1 + 15 \times 0.016 = 1.24$ V, and $1.24 \times 15 = 18.6$ W. ✓
```

## Reverse recovery

When a conducting diode is suddenly reverse biased, its current does not stop at zero. The stored charge in the drift region must first be swept out, so a **reverse current** flows for a short time, the **reverse recovery time** $t_{rr}$. During this time the reverse current reaches a peak $I_{RR}$ and then falls to zero while the reverse voltage across the diode builds up.

```formula
With the current falling at a constant rate $\dfrac{di}{dt}$ and the reverse current drawn as a triangle:
- Peak reverse current: $I_{RR} = t_{rr}\dfrac{di}{dt}$ (if the whole $t_{rr}$ is on the rising part; textbook simplification).
- Stored (recovered) charge = area of the triangle: $Q_{RR} = \tfrac12 I_{RR}\,t_{rr} = \tfrac12\,t_{rr}^2\,\dfrac{di}{dt}$.
- So $t_{rr} = \sqrt{\dfrac{2Q_{RR}}{di/dt}}$ and $I_{RR} = \sqrt{2Q_{RR}\dfrac{di}{dt}}$.
```

```remember
- Reverse recovery causes extra loss in the diode and a current spike in the switch that turns on against it (the switch must carry the load current **plus** $I_{RR}$).
- Fast-recovery and Schottky diodes have small $t_{rr}$; Schottky diodes have almost none (majority carriers only).
- The time during which the reverse current falls and the reverse voltage grows is part of the **reverse recovery time**.
```

```example Worked example 2: stored charge
A diode has $t_{rr} = 3\ \mu\text{s}$ and the current falls at $30\ \text{A}/\mu\text{s}$. Find $I_{RR}$ and $Q_{RR}$.
:::given $\given{t_{rr} = 3\ \mu\text{s}}$, $\given{di/dt = 30\ \text{A}/\mu\text{s}}$
:::find $I_{RR}$, $Q_{RR}$
:::step Peak reverse current.
$I_{RR} = 3 \times 30 = 90$ A
:::step Charge (A × μs = μC).
$Q_{RR} = \tfrac12 \times 90 \times 3 = 135\ \mu\text{C}$
:::answer $\ans{I_{RR} = 90\ \text{A},\ Q_{RR} = 135\ \mu\text{C}}$
```

## Diodes in series and parallel

- In **series** (for high voltage), equal resistors across each diode share the reverse voltage (static sharing) and capacitors share it during switching (dynamic sharing).
- In **parallel** (for high current), small series resistors or inductors make them share current, because diodes with a lower drop would otherwise take more.

## How the exam asks it

- Power diode: lightly doped drift region; conductivity modulation keeps the drop low.
- Conduction loss $P = V_0I_{avg} + I_{rms}^2r$.
- Reverse recovery: $Q_{RR} = \frac12 I_{RR}t_{rr}$; $I_{RR} = t_{rr}\,di/dt$.
- Diodes are uncontrolled switches; Schottky diodes are fastest.

**Typical GATE-style question:** Reverse recovery charge of a power diode is reduced by (A) using a fast-recovery or Schottky diode (B) increasing forward current (C) increasing di/dt at turn-off with a bigger load (D) heating it. Answer: (A)
