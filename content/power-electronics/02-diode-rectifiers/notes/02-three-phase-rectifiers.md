With three phases the diodes simply hand over to whichever phase is highest at each moment, so the output never dips far. More pulses per cycle means a smoother dc and smaller harmonics on the supply side. That is why big rectifiers are three-phase.

## Three-phase half-wave (3-pulse) rectifier

Three diodes, one per phase, with a common cathode. At any instant the diode on the **most positive** phase conducts; each conducts for 120°.

```formula
$V_{mp}$ = peak **phase** voltage, $V_{ml}$ = peak **line** voltage $= \sqrt3V_{mp}$.
$$V_{dc} = \frac{3\sqrt3}{2\pi}V_{mp} = 0.827V_{mp}$$
Ripple frequency $= 3f$ (150 Hz). PIV of each diode $= \sqrt3V_{mp} = V_{ml}$.
```

## Three-phase bridge (6-pulse) rectifier

Six diodes. At any time, one diode of the top group (most positive phase) and one of the bottom group (most negative phase) conduct; the output is the **largest line voltage**. Each diode conducts for 120°; the output has six pulses per cycle.

```formula
$$V_{dc} = \frac{3V_{ml}}{\pi} = \frac{3\sqrt3V_{mp}}{\pi} = 1.35V_L$$
($V_L$ = rms line voltage.)
Ripple frequency $= 6f$ (300 Hz). PIV of each diode $= V_{ml}$.
Output rms $\approx 1.352V_L$ — very close to $V_{dc}$: ripple factor only about 4 %.
```

```example DC output of a 3-phase bridge
:::given
3-phase bridge rectifier on a 415 V (line), 50 Hz supply, resistive load.
:::find
Average output voltage and ripple frequency.
:::step $V_{dc} = 1.35V_L = 1.35\times415$
$560$ V
:::step Ripple frequency $= 6\times50$
$300$ Hz
:::answer
**About 560 V DC with 300 Hz ripple.**
```

## Pulse number

```remember
| Rectifier | Pulse number $p$ | Ripple frequency | $V_{dc}$ |
|---|---|---|---|
| 1-ph half-wave | 1 | $f$ | $0.318V_m$ |
| 1-ph full-wave (bridge or centre-tap) | 2 | $2f$ | $0.637V_m$ |
| 3-ph half-wave | 3 | $3f$ | $0.827V_{mp}$ |
| 3-ph bridge | 6 | $6f$ | $1.654V_{mp} = 1.35V_L$ |
| 12-pulse (two bridges, Y and Δ fed) | 12 | $12f$ | — |
The same pulse numbers apply to **controlled** (thyristor) converters: a 3-phase full converter is 6-pulse, so its ripple is **300 Hz** on 50 Hz.
```

## Source current harmonics

With a highly inductive load, each line current of a 6-pulse bridge is a quasi-square wave (120° positive, 60° zero, 120° negative). It contains harmonics of order

```formula
$$n = 6k \pm 1 = 5, 7, 11, 13, \ldots$$
No triplen (3rd, 9th) and no even harmonics. A 12-pulse rectifier removes the 5th and 7th as well ($n = 12k \pm 1$).
Input power factor of a 6-pulse diode bridge (large L): $3/\pi = 0.955$.
```

```watchout
- Use **line** voltage with the bridge formula ($1.35V_L$) and **phase** voltage with the half-wave formula ($0.827V_{mp}$). Mixing them is the most common error.
- Diode rectifiers draw harmonic currents; large ones need filters or multi-pulse transformers.
```

## How the exam asks it

```remember
- 3-pulse (half-wave): $V_{dc} = \dfrac{3\sqrt3\,V_m}{2\pi} \approx 0.827V_m$ (phase peak), each diode conducts 120°.
- 6-pulse bridge: $V_{dc} = \dfrac{3V_{mL}}{\pi} \approx 1.35V_L$ (line rms), ripple at $6f$.
- A p-pulse converter's supply current has harmonics of order $kp \pm 1$.
```

**Typical GATE-style question:** The output ripple frequency of a three-phase full-wave (6-pulse) bridge rectifier on a 50 Hz supply is (A) 50 Hz (B) 150 Hz (C) 300 Hz (D) 100 Hz. Answer: (C)
