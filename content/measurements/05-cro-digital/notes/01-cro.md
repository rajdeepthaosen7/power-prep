## What a CRO does

```definition
**Cathode ray oscilloscope (CRO):** an instrument that **draws a voltage waveform** on a screen. It shows amplitude, period (frequency), phase and shape at a glance.
```

## Main parts

- **Cathode ray tube (CRT):** an electron gun shoots a fine beam at a phosphor screen; the spot glows where the beam lands.
- **Vertical (Y) deflection plates:** fed by the **signal** (through the vertical amplifier and attenuator) → beam moves up and down.
- **Horizontal (X) deflection plates:** fed by the **time base** (sweep generator) → beam moves left to right.
- **Time base:** produces a **sawtooth (linear ramp)** voltage. The spot moves across the screen at constant speed, then flies back quickly (flyback is blanked).
- **Trigger circuit:** starts each sweep at the same point of the signal, so the picture stands still.
- **Delay line** in the Y channel.

```remember
- Signal → **vertical** plates. Linear sweep (sawtooth) → **horizontal** plates.
- **Deflection sensitivity** $S = \dfrac{D}{V}$ (m/V); **deflection factor** $G = 1/S$.
$$D = \frac{LlV_d}{2dV_a}$$
($L$ = plate-to-screen distance, $l$ = plate length, $d$ = plate spacing, $V_a$ = accelerating voltage). More $V_a$ → brighter but **less sensitive**.
```

## Delay line

The trigger circuit and sweep generator take time to start the sweep. Without help, the start of the signal (the edge that triggered the sweep) would already be gone.

```example Delay line needed
:::given
Trigger (slope and level detector) delay 100 ns; sweep generator response time 50 ns.
:::find
Delay line needed and where.
:::step Total time before the sweep starts
$100 + 50 = 150$ ns
:::step Delay the signal by the same amount
$150$ ns in the **Y channel**
:::answer
**Insert a 150 ns delay line in the vertical (y) channel.**
```

## Measuring with a CRO

```formula
- Peak-to-peak voltage $=$ (vertical divisions) × (V/div).
- Period $T =$ (horizontal divisions for one cycle) × (time/div); $f = 1/T$.
- Probe ×10: actual voltage = 10 × displayed (and 10 times the input impedance).
```

## X-Y mode and Lissajous figures

With the time base switched off, signal 1 drives X and signal 2 drives Y. The picture is a **Lissajous figure**.

```remember
**Phase:** two sines of the **same frequency**:
- in phase → a straight line at 45° (equal amplitudes and settings);
- 180° → a line at 135°;
- 90° with equal amplitudes → a **circle**; otherwise an ellipse.
$$\sin\phi = \frac{y_{\text{intercept}}}{y_{\text{max}}}$$
**Frequency ratio** (stationary pattern):
$$\frac{f_y}{f_x} = \frac{\text{number of horizontal tangencies}}{\text{number of vertical tangencies}}$$
If the frequencies are very close but not equal, the figure slowly rolls: line → ellipse → circle → ellipse … because the phase difference keeps drifting.
```

```example Lissajous frequency
:::given
Stationary pattern with 3 horizontal and 2 vertical tangencies; horizontal input 3 kHz.
:::find
Vertical input frequency.
:::step $f_y = f_x\times\dfrac{3}{2}$
$3\times1.5$
:::answer
**4.5 kHz.**
```

## Dual-trace CRO

One electron beam shows two signals by switching between them:
- **Alternate mode:** channel A on one complete sweep, channel B on the next. Good for **high** frequencies.
- **Chopped mode:** the beam switches between A and B many times during each sweep. Good for **low** frequencies (alternate mode would flicker).

```watchout
On a **non-isolated** (earthed) oscilloscope, the probe ground clips of both channels are connected to earth. Clipping a ground lead to a non-earth point of the circuit short-circuits that part of the circuit.
```
