## The ideal op-amp

```definition
An op-amp is a very high-gain **differential** amplifier: $v_o = A(v_+ - v_-)$. Ideal values:
- open-loop gain $A = \infty$, bandwidth $= \infty$
- input resistance $= \infty$ (no current into either input)
- output resistance $= 0$
- CMRR $= \infty$, offset $= 0$
```

Two golden rules (with **negative** feedback and no saturation):
1. **No current** flows into the + or − input.
2. **Virtual short**: $v_- = v_+$ (if + is grounded, $v_-$ is a "virtual ground").

```remember
- The output can never go beyond the supply rails ($\pm V_{sat}$, about 1–2 V less than the supply in real chips). Always check your answer against the rails.
- Without negative feedback (open loop, or positive feedback), the output simply sits at $+V_{sat}$ or $-V_{sat}$: the virtual-short rule does **not** apply.
- An **integrator** with a DC input (only a capacitor in feedback) keeps ramping until it **saturates**.
```

## Negative or positive feedback?

Trace the loop from the output back to an input and count sign inversions:

```remember
- Feedback to the **−** input through a passive network → **negative** feedback.
- Feedback to the **+** input → positive, **unless** another inverting stage in the loop flips it. Two inversions = negative feedback overall. (Example: a second op-amp acting as an inverter, its output fed to the first op-amp's + input: negative feedback.)
```

## Four feedback types

Name = (what is sampled at the output) – (how it is mixed at the input):

```formula
| Type | Sampling | Mixing | Effect on $R_{in}$, $R_{out}$ | Example |
|---|---|---|---|---|
| **Voltage–voltage** (series-shunt) | output voltage | series voltage at input | $R_{in}\uparrow$, $R_{out}\downarrow$ | non-inverting amp |
| Voltage–current (shunt-shunt) | output voltage | current at input node | $R_{in}\downarrow$, $R_{out}\downarrow$ | inverting amp |
| Current–voltage (series-series) | output current | series voltage | $R_{in}\uparrow$, $R_{out}\uparrow$ | emitter-degenerated stage |
| Current–current (shunt-series) | output current | input current | $R_{in}\downarrow$, $R_{out}\uparrow$ | |
```

## Instrumentation amplifier

```remember
- Built with **three op-amps** (two input buffers + a difference amplifier); gain set by **one resistor**.
- Requirements: **high CMRR**, **high input impedance**, **high linearity**, **low** output impedance, low offset and drift.
- Used for small sensor signals riding on large common-mode noise (strain gauges, thermocouples, ECG).
```

```watchout
- "High output impedance" is the opposite of what an amplifier output should have.
- Do not use the virtual-short rule for a comparator or Schmitt trigger.
```
