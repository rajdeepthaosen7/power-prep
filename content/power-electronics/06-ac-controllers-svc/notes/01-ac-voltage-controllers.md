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
