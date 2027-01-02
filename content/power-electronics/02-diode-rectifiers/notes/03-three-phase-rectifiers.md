With three phases, the diodes simply hand over to whichever phase is highest at each moment, so the output never dips far. More pulses per cycle means a smoother dc and smaller harmonics on the supply side. That is why big rectifiers (HVDC, traction, industrial drives) are three-phase.

Notation: $V_{mp}$ = peak **phase** voltage, $V_{ml} = \sqrt3V_{mp}$ = peak **line** voltage, $V_L$ = rms line voltage.

## Three-phase half-wave (3-pulse) rectifier

Three diodes, one in each phase, with their cathodes joined to the load. The diode on the **most positive** phase conducts, and its cathode voltage then reverse-biases the other two. Each phase is the highest for 120° (from 30° to 150° of its own sine), so each diode conducts for **120°**.

**Average output.** The output follows one phase from 30° to 150°, and this repeats three times per cycle:
$$V_{dc} = \frac{3}{2\pi}\int_{30°}^{150°}V_{mp}\sin\theta\,d\theta = \frac{3V_{mp}}{2\pi}(\cos30° + \cos30°) = \frac{3\sqrt3}{2\pi}V_{mp}$$

```formula
$$V_{dc} = \frac{3\sqrt3}{2\pi}V_{mp} = 0.827V_{mp} = 1.17V_{ph}$$
Ripple frequency $= 3f$ (150 Hz). PIV of each diode $= V_{ml} = \sqrt3V_{mp}$ (an off diode sees the line voltage between its phase and the conducting phase).
```

## Three-phase bridge (6-pulse) rectifier
<!-- exam: gate -->

Six diodes in two groups. In the top group, the diode on the most positive phase conducts; in the bottom group, the diode on the most negative phase. So the load always gets the **largest line voltage**. A new line voltage takes over every 60°, so the output has six humps per cycle.

**Average output.** The output follows one line voltage for 60° around its peak (from 60° to 120°):
$$V_{dc} = \frac{6}{2\pi}\int_{60°}^{120°}V_{ml}\sin\theta\,d\theta = \frac{3V_{ml}}{\pi}(\cos60° + \cos60°) = \frac{3V_{ml}}{\pi}$$

```formula
$$V_{dc} = \frac{3V_{ml}}{\pi} = \frac{3\sqrt2}{\pi}V_L = 1.35V_L$$
Ripple frequency $= 6f$ (300 Hz). PIV of each diode $= V_{ml}$.
Output rms $\approx 1.352V_L$, almost equal to $V_{dc}$: the ripple factor is only about 4 %.
```

### Diode and line currents with a constant load current

With a large inductor, the load current is a constant $I_d$. Each diode carries $I_d$ for 120° out of 360°, one third of the time.

```formula
- Diode: average $I_d/3$, rms $\sqrt{\tfrac13I_d^2} = I_d/\sqrt3 = 0.577I_d$.
- Line current: $+I_d$ for 120°, zero for 60°, $-I_d$ for 120°, zero for 60°; rms $= \sqrt{\tfrac23}I_d = 0.816I_d$.
- Fundamental of the line current: $\dfrac{\sqrt6}{\pi}I_d = 0.78I_d$.
- Input pf $= \dfrac{0.78}{0.816} = \dfrac{3}{\pi} = 0.955$ (the fundamental is in phase with the phase voltage).
```

```example Worked example 1: dc output of a 3-phase bridge
:::given
3-phase bridge on 415 V (line), 50 Hz, resistive load.
:::find
Average output voltage and ripple frequency.
:::idea Six humps close together, almost flat.
:::step $V_{dc} = 1.35V_L$
$1.35\times415 = 560$ V
:::step Ripple frequency $= 6f$
$300$ Hz
:::answer
**About 560 V dc, with 300 Hz ripple.**
:::more **Six men carry a beam in turns, always the tallest pair:** the beam hardly moves up and down.

**Wrong turns**
- 1.17V_L or 2.34V_L: 2.34 goes with the **phase** voltage: 2.34 × 239.6 = 560 ✓.
- 2V_m/π.
- 150 Hz.

**Where does 1.35 come from?** 3√2/π: average of the top 60° of a sine with peak √2V_L.

**Limits of the ripple:** highest 587 V, lowest 587 × cos 30° = 508: 13.4% from top to bottom; rms ripple only 4.2%: one can often leave out the filter.

**Each diode:** 120° long; PIV = √2V_L = 587 V: low compared with the output (1.05 times): another advantage.

**Current of a resistor load** never reaches zero.

**Where?** Every frequency converter for motors begins with this bridge: 415 V → 560 to 587 V dc link.

**With α:** 560 cos α: next chapter.
:::remember **V_dc = 1.35V_L, ripple 6f.**
```

```example Worked example 2: rms current of one diode
:::given
3-phase diode bridge feeding a constant 100 A to a highly inductive load, from 415 V, 50 Hz.
:::find
rms current in each diode.
:::idea Each diode works a third of the time.
:::step Each diode carries 100 A for one third of the time
$I_{rms} = \sqrt{\tfrac13\times100^2}$
:::answer
**57.7 A.** (The 415 V is not needed. 33.3 A is the average; 81.6 A is the line rms.)
:::more **Three guards share the day:** eight hours each.

**Wrong turns**
- 33.3 (average), 81.6 (line), 50.
- 100/√2: single-phase bridge.

**Why √?** Heat: 100² for a third of the time: 3333; root 57.7 ✓.

**The line:** +100 for 120°, −100 for 120°, 0 for 120°: two thirds: 81.6 A. Fundamental: $\dfrac{\sqrt6}{\pi}\times100 = 78$ A; THD 31%; pf = 0.955 (α = 0). These four numbers (0.816, 0.78, 31%, 0.955) are worth learning.

**Check by power:** 1.35 × 415 × 100 = 56 kW; √3 × 415 × 78 = 56 kW ✓.

**Heat in a diode:** 1.0 V × 33.3 A (+ r × 57.7²): the average counts for the fixed drop, the rms for the resistance.

**Harmonics:** no 3rd: 5th 20%, 7th 14%, 11th 9%: 1/n: the reason for 12-pulse circuits with star and delta secondaries.
:::remember **avg I/3, rms I/√3, line I√(2/3).**
```

## Pulse number

```remember
| Rectifier | Pulse number $p$ | Ripple frequency | $V_{dc}$ |
|---|---|---|---|
| 1-ph half-wave | 1 | $f$ | $0.318V_m$ |
| 1-ph full-wave (bridge or centre-tap) | 2 | $2f$ | $0.637V_m$ |
| 3-ph half-wave | 3 | $3f$ | $0.827V_{mp}$ |
| 3-ph bridge | 6 | $6f$ | $1.654V_{mp} = 1.35V_L$ |
| 12-pulse (two bridges, one fed from Y, one from Δ) | 12 | $12f$ | — |

The same pulse numbers apply to **controlled** (thyristor) converters: a 3-phase full converter is 6-pulse, so its ripple is **300 Hz** on 50 Hz.
```

## Source current harmonics

A $p$-pulse rectifier with a constant load current draws line currents whose harmonics are of order

```formula
$$n = kp \pm 1 \qquad\text{6-pulse: } 5, 7, 11, 13, \ldots \qquad \text{12-pulse: } 11, 13, 23, 25, \ldots$$
No triplen (3rd, 9th) and no even harmonics in a 6-pulse bridge. Each harmonic has size $I_1/n$.
```

```watchout
- Use **line** voltage with the bridge formula ($1.35V_L$) and **phase** voltage with the half-wave formula ($0.827V_{mp}$ or $1.17V_{ph}$). Mixing them is the most common error.
- Diode rms current is $I_d/\sqrt3$, line rms current is $\sqrt{2/3}\,I_d$: do not swap them.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

```remember
- Ripple frequency $= p\times f$: a 3-phase bridge (or full converter) on 50 Hz gives **300 Hz**; a 3-phase half-wave gives 150 Hz.
- Higher pulse number: smaller ripple, smaller and fewer harmonics.
```

### What GATE asks
<!-- exam: gate -->

```remember
- 3-pulse: $V_{dc} = 0.827V_{mp}$; 6-pulse: $V_{dc} = 1.35V_L$.
- Constant load current: diode rms $I_d/\sqrt3$, line rms $0.816I_d$, pf 0.955, harmonics $6k \pm 1$.
```
