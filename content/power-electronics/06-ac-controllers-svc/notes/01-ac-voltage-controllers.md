A light dimmer or a fan regulator is an ac voltage controller. It does not change the frequency; it just waits a little after each zero crossing before letting the sine through. The longer it waits (the bigger α), the less of each half-cycle reaches the load and the lower the rms voltage. A cycloconverter goes one step further and builds a lower-frequency ac out of pieces of the supply wave.

## AC voltage controller

```definition
**AC voltage controller (AC regulator):** changes the rms value of AC voltage at the **same frequency**, using two thyristors in **anti-parallel** (or one **TRIAC**, which behaves like two anti-parallel SCRs).
Uses: fan regulators, light dimmers, soft starters for induction motors, heating control.
```

Two methods:
- **Phase control:** each thyristor is fired at angle α in its half-cycle; the output is a "chopped" sine.
- **Integral-cycle (on–off) control:** whole cycles are passed or blocked; used for heaters (slow thermal loads).

## Resistive load

```formula
$$V_{o,rms} = V_s\sqrt{\frac1\pi\left[(\pi - \alpha) + \frac{\sin2\alpha}{2}\right]}$$
α = 0 → full voltage; α = 180° → zero. Power $P = V_{o,rms}^2/R$.
Integral cycle control (n cycles ON out of N): $V_{o,rms} = V_s\sqrt{n/N}$.
```

```example Phase control at 90°
:::given
230 V supply, resistive load 10 Ω, α = 90°.
:::find
Output rms voltage and power.
:::step $(\pi - \pi/2) + \sin180^\circ/2$
$\pi/2$
:::step $V_o = 230\sqrt{\frac1\pi\cdot\frac\pi2}$
$230/\sqrt2 = 162.6$ V
:::step $P = 162.6^2/10$
$2645$ W
:::answer
**162.6 V, 2.65 kW** (half the full power of 5.29 kW).
```

![AC voltage controller with a resistive load](fig:pe6-acvc)

## R–L load

The current lags by the load angle $\phi = \tan^{-1}(\omega L/R)$. A thyristor keeps conducting after the voltage zero until its current falls to zero.

```remember
- If **α ≤ φ**, the current is a continuous full sine wave: the output voltage is **not controllable**.
- Control range: **φ ≤ α ≤ 180°**.
- With gate pulses (not continuous gate signal) and α < φ, one thyristor may not fire at all → DC current, unwanted; so a **pulse train** or wide pulse is used.
```

```example Minimum firing angle
:::given
R = 10 Ω, L = 18.37 mH, 50 Hz.
:::find
Minimum α for control.
:::step $X_L = 2\pi\times50\times0.01837$
$5.77$ Ω
:::step $\phi = \tan^{-1}(5.77/10)$
$30^\circ$
:::answer
**α must be at least 30°.**
```

## Cycloconverter

Converts AC at one frequency directly to AC at a **lower** (usually) frequency, without a DC link. Used in large, slow drives (cement mills, ship propulsion). Output frequency typically below one-third of the input.

## How the exam asks it

```remember
- Two SCRs in anti-parallel (or a TRIAC); output frequency = supply frequency.
- R load: control range of α is 0 to 180°.
- R–L load: control works only for α > φ (load angle); for α ≤ φ the output is the full sine.
- Cycloconverter: ac to ac at **lower** frequency directly, without a dc link.
```

**Typical GATE-style question:** For a single-phase ac voltage controller feeding an R–L load with load angle φ, the firing angle range over which the output can be controlled is (A) 0 to π (B) φ to π (C) 0 to φ (D) π/2 to π. Answer: (B)
