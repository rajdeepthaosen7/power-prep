The mains gives you ac, but a phone charger, a battery bank or a dc motor wants dc. A rectifier is a set of one-way valves (diodes) that let current flow only one way, so the negative halves of the sine get blocked or flipped. The output is bumpy dc, and most questions ask just two things: what its average value is, and what changes when the load is a big inductor or has a capacitor across it.

## What a rectifier does

```definition
**Rectifier:** converts AC to DC. A **diode** rectifier is **uncontrolled**: the diodes turn on by themselves whenever they are forward biased, so the output voltage cannot be adjusted (for a given input).
```

Notation: supply $v_s = V_m\sin\omega t$, $V_m = \sqrt2V_s$.

## 1. Single-phase half-wave, resistive load

The diode conducts only in the positive half cycle.

```formula
$$V_{dc} = \frac{V_m}{\pi} = 0.318V_m, \qquad V_{rms} = \frac{V_m}{2}$$
PIV of the diode $= V_m$. Ripple frequency $= f$ (50 Hz).
```

## 2. Single-phase full-wave

Two forms:
- **Centre-tapped:** two diodes, transformer with a centre-tapped secondary. Each diode's **PIV $= 2V_m$** (the off diode sees the whole secondary).
- **Bridge:** four diodes, no centre tap. Each diode's **PIV $= V_m$**.

```formula
With a resistive load:
$$V_{dc} = \frac{2V_m}{\pi} = 0.637V_m = 0.9V_s, \qquad V_{rms} = \frac{V_m}{\sqrt2} = V_s$$
Ripple frequency $= 2f$ (100 Hz).
Form factor $= V_{rms}/V_{dc} = 1.11$; ripple factor $= \sqrt{FF^2 - 1} = 0.483$.
```

```example Power in a bridge rectifier load
:::given
Bridge rectifier, 200 V, 50 Hz supply, 50 Ω resistive load.
:::find
Load power.
:::step Output rms equals input rms (full-wave)
$V_{rms} = 200$ V
:::step $P = V_{rms}^2/R = 200^2/50$
$800$ W
:::answer
**800 W.** (Using $V_{dc}$ would give only the DC part of the power.)
```

```example PIV in a centre-tapped rectifier
:::given
Transformer 230 V / 50–0–50 V, two diodes.
:::find
PIV of each diode.
:::step Peak of each half
$50\sqrt2$ V
:::step Off diode sees both halves
$2\times50\sqrt2 = 100\sqrt2$ V
:::answer
**$100\sqrt2 = 141$ V.**
```

![Half-wave and full-wave outputs: the full-wave output has twice the average value](fig:pe2-rect)

## Highly inductive load (constant current)

If the load has a very large inductance, the load current is almost **constant** ($I_d$). The diodes simply steer this current, so the **AC source current is a square wave** of $\pm I_d$.

```remember
- Source current rms $= I_d$.
- A square wave contains only **odd** harmonics: $I_n = \dfrac{4I_d}{n\pi\sqrt2}$ rms (fundamental $0.9I_d$, 3rd $= 1/3$ of fundamental, 5th $= 1/5$, …). So the dominant source frequencies are **50 Hz and 150 Hz**.
- Displacement factor $= 1$ (fundamental in phase with voltage); distortion factor $= 0.9$ → input power factor $= 0.9$.
- Output voltage is still $0.9V_s$ average.
```

```example Equivalent resistor
:::given
Bridge on 230 V, 50 Hz feeding a constant 10 A load.
:::find
Resistor that would draw the same rms source current.
:::step Source current is a ±10 A square wave: rms
$10$ A
:::step With a resistor the source current is a sine with rms $230/R$; set $230/R = 10$
$R = 23$ Ω
:::answer
**23 Ω.**
```

## Capacitor filter

A capacitor across the load charges to the peak $V_m$ and discharges slowly between peaks. The diodes conduct only in short pulses near each peak (large, peaky current).

```formula
Peak-to-peak ripple (full-wave): $$\Delta V \approx \frac{I_{dc}}{2fC} = \frac{V_m}{2fRC}$$
(half-wave: $f$ instead of $2f$). Average output $\approx V_m - \Delta V/2$.
```

## Freewheeling diode

In a half-wave rectifier with an R–L load, a diode across the load (**freewheeling diode**) carries the inductor current when the supply reverses. It stops the output going negative, raises the average output voltage and makes the load current smoother.

## How the exam asks it

```remember
- Half-wave (R load): $V_{dc} = V_m/\pi$, $V_{rms} = V_m/2$.
- Full-wave: $V_{dc} = 2V_m/\pi$, $V_{rms} = V_m/\sqrt2$; ripple frequency $2f$.
- Peak inverse voltage: centre-tap $2V_m$, bridge $V_m$.
- A freewheeling diode stops the output going negative with an inductive load.
```

**Typical GATE-style question:** A single-phase full-wave diode bridge is fed from 230 V rms with a resistive load. The average output voltage is about (A) 103.5 V (B) 207 V (C) 230 V (D) 325 V. Answer: (B), because 2 × 325 / π ≈ 207 V.
