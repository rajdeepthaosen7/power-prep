## The single-phase full converter

Four SCRs in a bridge: T1 and T2 are fired together at $\alpha$ in the positive half; T3 and T4 at $\pi + \alpha$ in the negative half. We assume a **highly inductive load**, so the load current $I_d$ is **continuous and nearly constant**.

What the output does over one half-cycle:
- At $\alpha$, T1–T2 are fired; the output follows $v_s$.
- At $\pi$, $v_s$ goes negative, but T1–T2 **keep conducting** (the inductor holds the current; no other pair has been fired yet). The output follows $v_s$ into the **negative** region.
- At $\pi + \alpha$, T3–T4 are fired; they take over the current and the output is $-v_s$ (positive again).

So each pulse of the output is a piece of the sine from $\alpha$ to $\pi + \alpha$:

```formula
$$V_{dc} = \frac1\pi\int_\alpha^{\pi+\alpha} V_m\sin\theta\,d\theta = \frac{2V_m}{\pi}\cos\alpha$$
```

```remember
- Maximum at $\alpha = 0$: $\dfrac{2V_m}{\pi} = 0.9V_{rms}$. On 230 V mains: $0.9\times230 = 207$ V.
- Because $V_{dc} \propto \cos\alpha$: if $V_{dc}(0) = 300$ V, then at $60^\circ$ it is $300\times0.5 = 150$ V.
- Two output pulses per supply cycle → the output ripple's fundamental is **$2f$ = 100 Hz** on 50 Hz.
```

### Inverter mode

For $\alpha > 90^\circ$, $\cos\alpha$ is negative → $V_{dc}$ is **negative**, while the current still flows the same way (SCRs pass current one way only). Voltage negative × current positive → power flows **from the DC side to the AC side**. This is **line-commutated inverter** operation.

```remember
- Needs a **DC source** on the load side to push the power (e.g. a DC motor being braked by regeneration, a battery, a solar array) and an inductance to keep the current continuous.
- Only a **full** converter can do this (two quadrants: $+V$ and $-V$, with $+I$).
- In practice $\alpha$ is limited to about 150°–165°, to leave the outgoing SCR time to turn off.
```

![Single-phase full converter at α = 60° with a highly inductive load](fig:pe3-full)

## The single-phase semi-converter (half-controlled bridge)

Two SCRs and two diodes. Now, when the supply goes negative, a **diode and the conducting SCR on the same side** (or the two diodes) form a short path across the load. The load current free-wheels through it, and the output is clamped at **zero** instead of going negative.

```formula
$$V_{dc} = \frac{V_m}{\pi}(1 + \cos\alpha)$$
```

```remember
- The output is never negative → **one quadrant only** (no inverter mode).
- The free-wheeling period is from $\pi$ to $\pi + \alpha$ in each half: a fraction $\dfrac{\alpha}{\pi}$ of the cycle.
- Better input power factor than the full converter (the supply does not take back energy during free-wheeling).
- A full converter with a **free-wheeling diode** across the load behaves the same way: $V_{dc} = \frac{V_m}{\pi}(1+\cos\alpha)$, $v_o \ge 0$, $i_o \ge 0$.
```

### Why an extra FWD in the "common-bus" semi-converter

If the two SCRs share the same DC bus (both cathodes on +), free-wheeling happens through one SCR and the diode below it. Now suppose one **gate pulse is missed**. The SCR that is already conducting never gets a chance to turn off: it free-wheels, then conducts again in the next half-cycle, and so on. The converter runs **uncontrolled**, like a half-wave rectifier, and that SCR overheats. An extra free-wheeling diode across the load takes the free-wheeling current, so the SCR turns off properly every cycle.

## Comparing the two bridges

```formula
| | Full converter | Semi-converter |
|---|---|---|
| Devices | 4 SCRs | 2 SCRs + 2 diodes |
| $V_{dc}$ | $\dfrac{2V_m}{\pi}\cos\alpha$ | $\dfrac{V_m}{\pi}(1+\cos\alpha)$ |
| Output range | $+$ and $-$ (rectifier + inverter) | $+$ only |
| Quadrants | 2 | 1 |
| Input pf | lower | better |
```

```example Compare at α = 60°
:::given
230 V mains ($V_m = 325$ V), $\alpha = 60^\circ$.
:::find
$V_{dc}$ of a full and a semi-converter.
:::step $\dfrac{2V_m}{\pi} = 0.9\times230$
$207$ V
:::step Full: $207\times\cos60^\circ$
$103.5$ V
:::step Semi: $\dfrac{V_m}{\pi}(1+0.5) = 103.5\times1.5$
$155$ V
:::answer
Full 103.5 V, semi 155 V. The semi-converter is higher because it cuts off the negative part.
```

## How the exam asks it

```remember
- Full: $V_{dc} = 0.9V\cos\alpha$; inverter for $\alpha > 90^\circ$ (needs DC source); ripple 100 Hz.
- Semi: $V_{dc} = 0.45V(1+\cos\alpha)$; never negative; free-wheels for $\alpha/\pi$ of the cycle.
- Full + FWD ≈ semi-converter.
```

```watchout
- 0.9 × rms (not 0.9 × peak) is the maximum of a single-phase bridge.
- A semi-converter cannot work as an inverter.
```

**Typical GATE-style question:** A single-phase full converter with a highly inductive load works as an inverter (power flows back to ac) when (A) α < 90° (B) α > 90° (C) α = 0 (D) a freewheeling diode is added. Answer: (B)
