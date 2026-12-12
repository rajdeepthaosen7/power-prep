## What a chopper is

```definition
A **chopper (DC–DC converter)** turns a fixed DC voltage into a variable DC voltage by switching a semiconductor switch (MOSFET, IGBT, or thyristor) **on and off** at high frequency.
- $T_{on}$ = on time, $T_{off}$ = off time, $T = T_{on} + T_{off}$ = period, $f = 1/T$.
- **Duty ratio** $D = \dfrac{T_{on}}{T}$ (between 0 and 1).
```

The output is controlled by changing $D$: either by changing $T_{on}$ at fixed $f$ (**PWM**, the usual method) or by changing $f$.

## The key tool: inductor volt-second balance

In steady state, the inductor current at the end of a period equals its value at the start. Since $v_L = L\,di/dt$, the **average inductor voltage over a period must be zero**:

$$(\text{voltage during } T_{on})\times T_{on} + (\text{voltage during } T_{off})\times T_{off} = 0$$

This one rule gives every chopper's output formula (continuous conduction, ideal parts).

## Step-down (buck) chopper

Switch in series from the source; a free-wheeling diode across the output side; inductor in series with the load.

- Switch ON: $v_L = V_s - V_o$.
- Switch OFF: the diode carries the inductor current; $v_L = -V_o$.

```example Derive the buck output
:::given
Buck chopper, duty $D$.
:::find
$V_o$.
:::step Volt-second balance
$(V_s - V_o)DT + (-V_o)(1 - D)T = 0$
:::step Expand
$V_sD - V_oD - V_o + V_oD = 0$
:::step Simplify
$V_o = DV_s$
:::answer
$V_o = DV_s$: the output is always **less than** the input. Average output = the average of a pulse wave of height $V_s$ and width $DT$.
```

```remember
- A switch that connects a node alternately to $V_s$ and to 0 (an SPDT switch, or a transistor + diode), followed by an LC filter, is a buck converter.
- In a **regulated power supply**, the input may fluctuate; a controller changes $D = V_o/V_s$ to hold $V_o$ constant.
```

![Buck chopper waveforms: output pulses and inductor current](fig:pe4-buck)

## Step-up (boost) chopper

Inductor in series with the source; switch across the output side (to ground); diode to the output capacitor.

- Switch ON: the inductor is across the source: $v_L = V_s$ (stores energy).
- Switch OFF: the inductor's energy is pushed to the output with the source: $v_L = V_s - V_o$.

```formula
$$V_sDT + (V_s - V_o)(1 - D)T = 0 \ \Rightarrow\ V_o = \frac{V_s}{1 - D} = V_s\frac{T}{T_{off}}$$
```

```example Boost frequency
:::given
250 V in, 400 V out, $T_{off} = 20\ \mu$s.
:::find
Switching frequency.
:::step $T/T_{off} = 400/250$
$1.6$
:::step $T = 1.6\times20$
$32\ \mu$s
:::step $f = 1/T$
$31.25$ kHz
:::answer
31.25 kHz.
```

```example Halving the pulse width
:::given
Boost: 200 V in, 600 V out, $T_{on} = 200\ \mu$s; frequency fixed; pulse width halved.
:::find
New output.
:::step $600 = 200/(1 - D)$
$D = 2/3$
:::step $T = T_{on}/D = 200/(2/3)$
$300\ \mu$s
:::step New $D = 100/300$
$1/3$
:::step $V_o = 200/(1 - 1/3)$
$300$ V
:::answer
300 V.
```

## Buck-boost chopper

```formula
$$V_o = -\frac{D}{1 - D}V_s \quad\text{(polarity inverted)}$$
$D < 0.5$ → bucks; $D > 0.5$ → boosts. The Ćuk converter has the same ratio.
```

```remember
- Peak voltage across the buck-boost switch $= V_s + |V_o|$.
- **Boost** output rises very steeply as $D \to 1$; in practice $D$ is kept below about 0.9.
```

![Output-to-input ratio against duty ratio for the three basic choppers](fig:pe4-gain)

## Chopper classes (quadrants)

```formula
| Class | $V_o$ | $I_o$ | Use |
|---|---|---|---|
| A | + | + | motoring (buck) |
| B | + | − | regenerative braking (boost back into the source) |
| C | + | ± | two-quadrant: motoring + braking |
| D | ± | + | two-quadrant |
| E | ± | ± | four-quadrant (full bridge) |
```

## How the exam asks it

```remember
- Volt-second balance on L.
- Buck $V_o = DV_s$; boost $V_o = V_s/(1 - D)$; buck-boost $-\frac{D}{1-D}V_s$.
- $D = T_{on}/T$; boost: $V_o/V_s = T/T_{off}$.
```

```watchout
- Boost uses $1 - D$ in the denominator, not $D$.
```

**Typical GATE-style question:** An ideal boost converter has an input of 12 V and duty ratio 0.75. The output is (A) 9 V (B) 16 V (C) 36 V (D) 48 V. Answer: (D), because 12 / (1 − 0.75) = 48 V.
