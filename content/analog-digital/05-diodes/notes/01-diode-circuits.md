A diode is a one-way door for current. Almost every diode question becomes easy if you first guess which diodes are on, replace each one by its model (a short, or a 0.7 V drop), solve the circuit, and then check that your guess was right. Clippers and clampers are just clever ways of using that one-way door to cut or shift a waveform.

## The p-n junction diode

```definition
**Diode:** a p-n junction that conducts easily in one direction (forward bias: p side positive) and blocks in the other (reverse bias).
**Diode equation:** $$I = I_s\left(e^{V/\eta V_T} - 1\right), \quad V_T = \frac{kT}{q} \approx 26\text{ mV at room temperature}$$
Cut-in voltage: about **0.7 V for silicon**, 0.3 V for germanium.
```

## Diode models (for circuit problems)

| Model | Forward | Reverse |
|---|---|---|
| Ideal | short circuit (0 V) | open circuit |
| Constant drop | 0.7 V battery | open |
| Piecewise linear | 0.7 V + resistance $r_d$ | open |

```example Piecewise-linear diode
:::given
Diode: $i = (v - 0.7)/500$ for $v \ge 0.7$ V; in series with 1 kΩ across 10 V (forward).
:::find
Current.
:::idea This diode is a 0.7 V battery with 500 Ω. Put that in and it is a simple circuit.
:::step KVL: $10 = 0.7 + 500i + 1000i$
$1500i = 9.3$
:::step Solve
$i = 6.2$ mA
:::answer
**6.2 mA.**
:::remember **I = (V − 0.7)/(R + r).**
```

```remember
**Method for circuits with several diodes:** assume each diode ON or OFF, solve, then check: an ON diode must carry forward current; an OFF diode must have reverse (or < 0.7 V) voltage. If a check fails, change the assumption.
```

## Rectifiers and filters (quick recap)

```formula
| Circuit | $V_{dc}$ (no filter) | PIV |
|---|---|---|
| Half-wave | $V_m/\pi$ | $V_m$; **$2V_m$ with a capacitor filter** |
| Centre-tap full-wave | $2V_m/\pi$ | $2V_m$ |
| Bridge | $2V_m/\pi$ | $V_m$ |
```

```example PIV with a capacitor filter
:::given
Half-wave rectifier with capacitor-input filter, input 10 V rms.
:::find
Peak reverse voltage on the diode.
:::idea The capacitor holds the top at +V_m while the input swings to −V_m.
:::step $V_m = 10\sqrt2$
$14.14$ V
:::step Capacitor holds $+V_m$ while the input swings to $-V_m$
PIV $= 2V_m = 28.3$ V
:::answer
**28.3 V.**
:::remember **With capacitor: PIV = 2V_m.**
```

![Clipper and clamper outputs for a sine input](fig:ad5-clip)

## Clippers and clampers

```definition
- **Clipper (limiter):** removes the part of the signal above (or below) a set level. Diode + reference battery; output limited to $V_{ref} + 0.7$ V.
- **Clamper (DC restorer):** shifts the whole waveform up or down without changing its shape. Capacitor + diode; the capacitor charges to the peak, so the output swings between 0 and $\pm2V_m$.
- **Voltage doubler:** two diodes + two capacitors give $2V_m$ DC.
```

```remember
- Clipper: shape changes, no capacitor (needed).
- Clamper: shape same, DC level changes; needs $RC \gg T$.
```

## How the exam asks it

```remember
- Silicon diode drop about 0.7 V; germanium about 0.3 V.
- Clipper: removes the part of the wave beyond a level.
- Clamper (capacitor + diode): shifts the whole wave so a peak sits at a set level; peak-to-peak stays the same.
- Assume a state, solve, check the current direction and the voltage across each diode.
```

**Typical GATE-style question:** A sine wave of 10 V peak is applied to an ideal positive clamper. The output swings between (A) −10 V and +10 V (B) 0 and +20 V (C) 0 and +10 V (D) −20 V and 0. Answer: (B)
