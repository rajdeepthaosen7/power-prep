## Why three-phase converters

For large power (above a few kW) we use three-phase converters. They give a DC output with **more pulses per cycle**, so the ripple is smaller and of higher frequency (easier to filter), and they load the three phases equally.

```definition
**Pulse number $p$**: the number of output voltage pulses per supply cycle. The output ripple's lowest frequency is $p\times f$.
```

## Three-phase half-wave (3-pulse) converter

Three SCRs, one in each phase, with their cathodes joined to the load; the return is the neutral. At any instant the SCR on the phase with the **highest** voltage can conduct. With firing angle $\alpha$ measured from the natural commutation point (where two phase voltages cross, 30° after each phase's zero):

```formula
$$V_{dc} = \frac{3\sqrt3V_m}{2\pi}\cos\alpha = 1.17\,V_{ph}\cos\alpha \qquad(V_m = \text{peak phase voltage})$$
3 pulses per cycle → ripple at $3f$.
```

```example Ripple frequency
:::given
3-phase half-wave rectifier on a 400 Hz supply.
:::find
Output ripple frequency.
:::step Pulse number
$p = 3$
:::step $p\times f$
$3\times400 = 1200$ Hz
:::answer
1200 Hz.
```

## Three-phase full converter (6-pulse bridge)

Six SCRs in a bridge: T1, T3, T5 on the top (positive) rail and T4, T6, T2 on the bottom. Fired in the order T1, T2, T3, T4, T5, T6 at **60° intervals**. At any instant one top SCR and one bottom SCR conduct, so the output is one of the six **line** voltages ($v_{RY}$, $v_{RB}$, …), each for 60°.

```formula
$$V_{dc} = \frac{3V_{mL}}{\pi}\cos\alpha = 1.35\,V_L\cos\alpha \qquad(V_{mL} = \text{peak line voltage}, V_L = \text{rms line voltage})$$
6 pulses per cycle → ripple at $6f$ = 300 Hz on 50 Hz.
```

```remember
- For $\alpha > 90^\circ$: negative $V_{dc}$ → **line-commutated inverter** (as in the single-phase full converter).
- Each SCR conducts for **120°**; each line current is a **120° quasi-square wave**: $+I_d$ for 120°, zero for 60°, $-I_d$ for 120°, zero for 60°. Its **peak value equals the DC current** $I_d$.
```

### Currents in the bridge (constant $I_d$)

```formula
| Quantity | Value |
|---|---|
| SCR average current | $I_d/3$ (conducts one-third of the time) |
| SCR rms current | $I_d/\sqrt3 = 0.577I_d$ |
| Line current rms | $\sqrt{2/3}\,I_d = 0.816I_d$ |
| Line current peak | $I_d$ |
```

```example Inverter feeding the grid
:::given
3-phase full converter as a line-commutated inverter: 50 kW at 420 V DC into 415 V, 50 Hz mains; constant DC current.
:::find
Firing angle and rms SCR current.
:::step DC current
$I_d = 50000/420 = 119.05$ A
:::step $1.35\times415$
$560$ V
:::step Converter voltage is $-420$ V: $\cos\alpha = -420/560$
$-0.75$
:::step $\alpha$
$\approx 138.6^\circ$
:::step SCR rms $= I_d/\sqrt3$
$119.05/1.732 = 68.7$ A
:::answer
$\alpha \approx 139^\circ$; SCR rms current 68.7 A (average 39.7 A, line rms 97.2 A).
```

### Ripple of the 6-pulse output

Each output piece is a 60° slice of a line voltage $V_{mL}\sin\theta$, running from $\theta = 60^\circ + \alpha$ to $120^\circ + \alpha$.

```example Peak-to-peak ripple at α = 30°
:::given
6-pulse bridge, $\alpha = 30^\circ$.
:::find
Peak-to-peak ripple as a fraction of the peak output.
:::step The slice runs from
$90^\circ$ to $150^\circ$
:::step Maximum (at 90°)
$V_{mL}\sin90^\circ = V_{mL}$
:::step Minimum (at 150°)
$V_{mL}\sin150^\circ = 0.5V_{mL}$
:::step Ripple
$V_{mL} - 0.5V_{mL} = 0.5V_{mL}$
:::answer
0.5 of the peak.
```

## Three-phase semi-converter

Three SCRs on top, three diodes at the bottom.

```formula
$$V_{dc} = \frac{3V_{mL}}{2\pi}(1 + \cos\alpha)$$
```

```remember
- For $\alpha < 60^\circ$ it gives **6 pulses** per cycle; for $\alpha > 60^\circ$ the output has free-wheeling gaps and becomes **3-pulse**. So it is the converter that can work in **both 3-pulse and 6-pulse** modes.
- One quadrant only (no inverter mode).
```

## Discontinuous current with a motor load

When a converter feeds a DC motor at light load, the armature current may fall to **zero** for part of each cycle (discontinuous conduction). While the current is zero there is no $IR$ drop and no $L\,di/dt$, so the voltage at the armature terminals is just the motor's **back emf**. This raises the average output voltage and the motor speed.

## How the exam asks it

```remember
- Pulse number $p$ → ripple at $pf$: 1-ph bridge 2, 3-ph half-wave 3, 3-ph bridge 6.
- 3-ph half-wave: $1.17V_{ph}\cos\alpha$. 3-ph full: $1.35V_L\cos\alpha$. 3-ph semi: $\frac{3V_{mL}}{2\pi}(1+\cos\alpha)$.
- 6-pulse bridge: SCR conducts 120°; avg $I_d/3$, rms $I_d/\sqrt3$; line current 120° quasi-square, peak $I_d$.
- 3-ph semi: 6-pulse below 60°, 3-pulse above.
- Zero armature current → terminal voltage = back emf.
```

```watchout
- $1.35$ multiplies the **line** voltage; $1.17$ multiplies the **phase** voltage.
- The line current's **peak** (not rms) equals $I_d$.
```

**Typical GATE-style question:** A three-phase full converter on 400 V (line) with a highly inductive load is fired at α = 60°. The average output is about (A) 540 V (B) 270 V (C) 467 V (D) 0 V. Answer: (B), because 1.35 × 400 × cos 60° = 270 V.
