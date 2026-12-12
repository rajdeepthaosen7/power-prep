## What an inverter does

```definition
An **inverter** converts **DC into AC** of the desired voltage and frequency, by switching a DC source across the load in alternate directions.
- **Voltage source inverter (VSI):** fed from a stiff DC **voltage** (large capacitor); the output voltage waveform is fixed by switching, the current depends on the load.
- **Current source inverter (CSI):** fed from a stiff DC **current** (large series inductor); the output current waveform is fixed.
```

```remember
- A VSI needs **anti-parallel (freewheeling) diodes** across the switches, to return reactive/inductive current to the DC side.
- A CSI needs switches that **block reverse voltage**. MOSFETs and IGBT modules have built-in anti-parallel diodes, so a bridge made only of MOSFETs **must** work as a VSI.
- A thyristor CSI uses **capacitors** for forced commutation; a CSI is naturally short-circuit proof.
```

## Half-bridge and full-bridge (square-wave operation)

- **Half bridge**: two switches and a split DC supply; output switches between $+V_{dc}/2$ and $-V_{dc}/2$.
- **Full bridge**: four switches (two legs); output switches between $+V_{dc}$ and $-V_{dc}$.

A square wave of amplitude $V$ has Fourier series $\dfrac{4V}{\pi}\left(\sin\omega t + \tfrac13\sin3\omega t + \tfrac15\sin5\omega t + \cdots\right)$:

```formula
| | Output levels | Fundamental rms | Total rms |
|---|---|---|---|
| Half bridge | $\pm V_{dc}/2$ | $\dfrac{4}{\pi\sqrt2}\cdot\dfrac{V_{dc}}{2} = 0.45V_{dc}$ | $V_{dc}/2$ |
| Full bridge | $\pm V_{dc}$ | $\dfrac{4V_{dc}}{\pi\sqrt2} = 0.9V_{dc}$ | $V_{dc}$ |
```

```example Fundamental of a full bridge
:::given
Full bridge from 230 V DC, square-wave output.
:::find
Fundamental rms.
:::step $0.9\times230$
$207$ V
:::answer
207 V.
```

## Controlling the output voltage: single-pulse (quasi-square) modulation

Instead of a full 180° block, apply $\pm V_{dc}$ for a pulse of width $2d$ (centred in each half cycle), and 0 V otherwise (unipolar). Then:

```formula
$$V_{n,rms} = \frac{4V_{dc}}{n\pi\sqrt2}\sin(nd) \qquad\Rightarrow\qquad V_{1,rms} = 0.9V_{dc}\sin d$$
```

```example 120° pulse
:::given
300 V DC, pulse width 120° ($d = 60^\circ$).
:::find
Fundamental rms.
:::step $\sin60^\circ$
$0.866$
:::step $0.9\times300\times0.866$
$233.8$ V
:::answer
About 234 V. Also, $\sin(3\times60^\circ) = 0$: a 120° pulse removes the 3rd harmonic.
```

```example Pulse width for a required output
:::given
Fundamental rms must be 75 % of $V_{dc}$.
:::find
Pulse width $2d$.
:::step $0.9\sin d = 0.75$
$\sin d = 0.833$
:::step $d$
$56.4^\circ$
:::answer
$2d \approx 112.9^\circ$.
```

```remember
- A harmonic $n$ is removed when $\sin(nd) = 0$, i.e. pulse width $2d = 360^\circ/n$ (3rd → 120°, 5th → 72°).
- **Multiple-pulse** and **sinusoidal PWM** push the harmonics to high frequencies (near the carrier), where a small filter removes them.
```

![Quasi-square output and its fundamental](fig:pe5-quasi)

## How the exam asks it

```remember
- VSI: voltage stiff, anti-parallel diodes; CSI: current stiff, reverse-blocking switches, capacitor commutation.
- Full bridge square wave: $V_1 = 0.9V_{dc}$; half bridge: $0.45V_{dc}$.
- Single pulse: $V_1 = 0.9V_{dc}\sin d$; harmonic $n$ vanishes when $nd = 180^\circ$.
```

```watchout
- 0.9 is for the **full** bridge; the half bridge gives half of it.
```

**Typical GATE-style question:** The peak of the fundamental of a square-wave output of a single-phase full-bridge inverter fed from Vdc is (A) Vdc (B) 4Vdc/π (C) 2Vdc/π (D) Vdc/√2. Answer: (B)
