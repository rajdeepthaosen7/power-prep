Motors in factories, pumps and electric trains run on **three-phase** ac. A three-phase inverter is simply **three half-bridge legs** sharing one dc supply, switched 120° apart. This note starts from one leg (its pole voltage), builds the line and phase voltages by subtraction, and so explains why the triplen harmonics vanish, what the famous "six-step" wave is, and where every number for 180° and 120° conduction comes from.

## The three-phase bridge inverter

**How it is connected.** Three legs across one dc supply $V_{dc}$:
- leg a: S1 (top) and S4 (bottom), pole a;
- leg b: S3 (top) and S6 (bottom), pole b;
- leg c: S5 (top) and S2 (bottom), pole c.

Each switch has its feedback diode. The three poles go to the three load terminals (a star or a delta). It helps to imagine the dc supply split into two halves with a midpoint O, even if O is not wired anywhere: then each pole is at $+V_{dc}/2$ (top switch on) or $-V_{dc}/2$ (bottom switch on) **from O**.

![The three-phase bridge inverter: legs S1/S4, S3/S6, S5/S2, a star load with neutral N, and the imaginary dc midpoint O](fig:pe5-3ph-ckt)

The switches are numbered in the order they are **turned on**: S1, S2, S3, S4, S5, S6, one every 60°. (That is why the bottom switch of leg c is S2: it turns on 60° after S1.)

## 180° conduction

### The switching sequence

In **180° mode** each switch is on for half a period, 180°, and its partner in the same leg for the other half. With one switch turning on every 60°, there are always **three switches on**: one in every leg.

| Interval | Switches on | Poles at + | Poles at − |
|---|---|---|---|
| 0° to 60° | S5, S6, S1 | a, c | b |
| 60° to 120° | S6, S1, S2 | a | b, c |
| 120° to 180° | S1, S2, S3 | a, b | c |
| 180° to 240° | S2, S3, S4 | b | a, c |
| 240° to 300° | S3, S4, S5 | b, c | a |
| 300° to 360° | S4, S5, S6 | c | a, b |

Every leg is always connected to one rail or the other, so the output voltages are set by the switches alone, whatever the load. This is the great strength of 180° mode.

### Pole, line and phase voltages

**Pole voltages** ($v_{aO}, v_{bO}, v_{cO}$, measured from O): each is a square wave, $+V_{dc}/2$ for 180° and $-V_{dc}/2$ for 180°, the three shifted by 120°.

**Line voltages** are differences of pole voltages, because O cancels: $v_{ab} = v_{aO} - v_{bO}$. Look at the table: $v_{ab} = +V_{dc}$ when a is + and b is − (0° to 120°), zero when both are on the same rail (120° to 180°), $-V_{dc}$ from 180° to 300°, zero again to 360°. So the line voltage is a **quasi-square wave with 120° blocks** of height $V_{dc}$.

**Phase voltages** of a balanced star load (neutral N not connected to O). In every interval, two phases are joined to one rail and one phase to the other. Take 0° to 60°: a and c are on the + rail, b on the − rail. The load is then $R_a \parallel R_c$ (that is $R/2$) in series with $R_b$ ($R$), across $V_{dc}$. The voltage divides 1 : 2:
- $v_{aN} = v_{cN} = +\dfrac{V_{dc}}{3}$, $v_{bN} = -\dfrac{2V_{dc}}{3}$.

From 60° to 120°, a is alone on the + rail, so $v_{aN} = +\dfrac{2V_{dc}}{3}$. Going round all six intervals, $v_{aN}$ takes the values $\frac13, \frac23, \frac13, -\frac13, -\frac23, -\frac13$ (times $V_{dc}$): a staircase of six steps, the **six-step wave**.

There is a neat formula behind this. With a balanced star, $v_{aN} + v_{bN} + v_{cN} = 0$, and $v_{aN} = v_{aO} - v_{NO}$ (and the same for b, c). Adding the three: $0 = (v_{aO} + v_{bO} + v_{cO}) - 3v_{NO}$, so
$$v_{NO} = \frac{v_{aO} + v_{bO} + v_{cO}}{3}, \qquad v_{aN} = \frac{2v_{aO} - v_{bO} - v_{cO}}{3}$$

![180° mode: the three pole voltages (square waves 120° apart), the line voltage vab (120° blocks of Vdc) and the phase voltage vaN (six steps of Vdc/3 and 2Vdc/3)](fig:pe5-180)

### The harmonics in 180° mode

Start from the pole voltage. It is a square wave of height $V_{dc}/2$, so (first note of this chapter) its fundamental peak is
$$\frac4\pi\cdot\frac{V_{dc}}{2} = \frac{2V_{dc}}{\pi} = 0.637V_{dc}$$
and it has **every odd harmonic**, the $n$th being $\frac1n$ of the fundamental.

**What happens to the 3rd harmonic.** Pole b is 120° behind pole a. Its 3rd harmonic is therefore $3 \times 120° = 360°$ behind: that is, **in phase** with the 3rd harmonic of pole a. The same holds for every **triplen** harmonic (3rd, 9th, 15th...). So:
- In the **line voltage** $v_{aO} - v_{bO}$, two equal in-phase triplens cancel: **no triplen harmonics**.
- The neutral shift $v_{NO}$ is the average of the three poles. Non-triplen harmonics of the three poles are 120° apart and add to zero; triplens add up. So $v_{NO}$ holds **only** the triplens, and the **phase voltage** $v_{aN} = v_{aO} - v_{NO}$ is the pole voltage **with its triplens removed**. Its fundamental is the same as the pole's, $2V_{dc}/\pi$.
- Every wave has half-wave symmetry, so there are **no even harmonics** anywhere.

So the phase and line voltages contain only harmonics of order $6k \pm 1$: 5, 7, 11, 13 ... The line fundamental is $\sqrt3$ times the phase fundamental (as in any balanced three-phase set).

```formula
| 180° mode | Fundamental peak | Fundamental rms | Total rms | Harmonics |
|---|---|---|---|---|
| Pole $v_{aO}$ (square $\pm V_{dc}/2$) | $\dfrac{2V_{dc}}{\pi} = 0.637V_{dc}$ | $0.45V_{dc}$ | $0.5V_{dc}$ | all odd |
| Phase $v_{aN}$ (six-step) | $\dfrac{2V_{dc}}{\pi} = 0.637V_{dc}$ | $0.45V_{dc}$ | $\dfrac{\sqrt2}{3}V_{dc} = 0.471V_{dc}$ | $6k \pm 1$ |
| Line $v_{ab}$ (120° blocks) | $\dfrac{2\sqrt3V_{dc}}{\pi} = 1.1V_{dc}$ | $0.78V_{dc}$ | $\sqrt{\dfrac23}V_{dc} = 0.816V_{dc}$ | $6k \pm 1$ |
```

```example Worked example 1: peak fundamental of the phase voltage
:::given
A three-phase VSI with ideal devices in 180° conduction feeds a balanced star resistive load from $V_{dc}$.
:::find
The peak of the fundamental of the phase voltage.
:::idea The star point takes away the 3rd harmonics but leaves the fundamental.
:::step Pole voltage
square wave $\pm V_{dc}/2$, fundamental peak $\dfrac4\pi \cdot \dfrac{V_{dc}}{2}$
:::step Phase voltage
pole voltage minus $v_{NO}$, which holds only triplens: the fundamental is unchanged
:::answer
$\dfrac{2V_{dc}}{\pi}$, option **(B)**. ($4V_{dc}/\pi$ is the full-bridge square wave of $\pm V_{dc}$.)
:::more **Three people on a raft:** they all rise and sink together with the common wave (the 3rd), only the differences are felt.

**Wrong turns**
- 4V/π: full bridge.
- 0.45 V_dc: the rms.
- √3 · 2V/π = 1.10 V: line voltage peak.

**From the steps directly:** the phase wave has levels ⅓, ⅔, ⅓: Fourier: (4/π)V[⅓ + ⅓ sin 30°] = (4/π) · ½ V = 2V/π ✓.

**A ladder of peak values**

| | peak of the fundamental |
|---|---|
| pole or phase, six-step | 0.637 V |
| sine PWM limit | 0.5 V |
| space vector limit | 0.577 V |
| line, six-step | 1.10 V |

✓ asked in turn over the years.

**Harmonics left:** 5, 7, 11, 13 with 1/n.

**For 415 V motors:** V_dc = 587 V (√2 · 415): six-step line rms 0.78 · 587 = 458 V ✓ more than enough.
:::remember **Phase peak 2V/π, pole peak 2V/π.**
```

```example Worked example 2: 3rd harmonic in pole and line voltages
:::given
A three-phase VSI in 180° conduction mode.
:::find
Which of the pole and line voltages carries a 3rd harmonic.
:::idea The three 3rd harmonics are in step, so between two poles they cancel.
:::step Pole voltage
a square wave: it has every odd harmonic, the 3rd included
:::step Line voltage
the difference of two poles whose 3rd harmonics are in phase ($3 \times 120° = 360°$): they cancel
:::answer
**The pole voltage has a 3rd harmonic; the line voltage is free of it**, option (B).
:::more **Three friends jump at the same moment:** seen from each other nobody has moved.

**Wrong turns**
- Both have it.
- Neither.
- Phase voltage (to the star point) mixed with pole voltage (to the dc middle): the **phase** voltage is free of it too ✓.

**Where does the 3rd go?** It stands between star point and dc middle: v_NO: a square wave of three times the frequency, height V/6 ✓: with a connected neutral a big 3rd current would flow: so the neutral stays open.

**Useful:** one may add a 3rd harmonic on purpose to the reference: 15% more output, nobody notices: 0.577 instead of 0.5 ✓.

**Bearing currents** of motors come from this common-mode voltage.

**The same law** in transformers: 3rd harmonic flux in star without neutral; in a delta it circulates.
:::remember **Line voltage: no 3, 9, 15.**
```

```example Worked example 3: harmonics of a three-phase square-wave inverter
:::given
The output voltage of a three-phase square-wave inverter.
:::find
Which harmonics it contains: only even, odd and even, only odd, or only triplen.
:::idea The second half is the mirror of the first.
:::step Symmetry
every output wave has half-wave symmetry (the second half is the first turned upside down)
:::step Consequence
no even harmonics
:::answer
**Only odd harmonics** (C). In the line voltage the triplens also cancel, so the lowest harmonic there is the 5th.
:::more **A mirror makes the second half:** what is up becomes down.

**Wrong turns**
- "Only triplen": that is what is missing.
- "Odd and even".

**One-line proof:** f(t + T/2) = −f(t); an even harmonic would repeat itself after T/2 with the **same** sign: contradiction ✓.

**When do even ones appear?** Unequal halves: a faulty switch, dead time unequal, half-controlled converters ✓: even harmonics are a sign of illness.

**Order list for six-step:** 6k ± 1: 5, 7, 11, 13, 17, 19.

**Direction of turning:** 5th backward (negative sequence), 7th forward: in a motor both produce a pulsating torque of the **6th** order ✓ favourite follow-up.

**At low speed** (5 Hz) this is a 30 Hz shaking: cogging: reason for PWM.
:::remember **Half-wave symmetry → only odd ones.**
```

### Rms values and power with a resistive load

**Rms of the phase voltage.** $|v_{aN}|$ is $V_{dc}/3$ for two-thirds of the time and $2V_{dc}/3$ for one-third:
$$V_{ph}^2 = \frac23\cdot\frac{V_{dc}^2}{9} + \frac13\cdot\frac{4V_{dc}^2}{9} = \frac{6V_{dc}^2}{27} = \frac{2V_{dc}^2}{9} \quad\Rightarrow\quad V_{ph} = \frac{\sqrt2}{3}V_{dc} = 0.471V_{dc}$$
**Rms of the line voltage.** $|v_{ab}| = V_{dc}$ for 240° out of 360°: $V_L = \sqrt{\tfrac23}\,V_{dc} = 0.816V_{dc}$ (and indeed $V_L = \sqrt3V_{ph}$).

**Power into a star of resistors.** At every instant one resistor is in series with the other two in parallel, $R + R/2 = 1.5R$ across $V_{dc}$. That never changes, so the power is constant:
$$P = \frac{V_{dc}^2}{1.5R} = 3\cdot\frac{V_{ph}^2}{R}$$
**Power into a delta.** Each resistor has a line voltage across it: $P = 3\dfrac{V_L^2}{R} = \dfrac{2V_{dc}^2}{R}$.

```example Worked example 4: rms load phase voltage
:::given
A three-phase inverter in 180° mode feeds a balanced star load, $R = 20\ \Omega$ per phase. (The dc bus voltage $V_d = 300$ V is given with the next question, and the official key uses it here too.)
:::find
The rms value of the load phase voltage.
:::idea The steps are ⅓ and ⅔ of the DC.
:::step Formula
$V_{ph} = \dfrac{\sqrt2}{3}V_d$
:::step Numbers
$\dfrac{1.414}{3} \times 300 = 0.471 \times 300$
:::answer
**141.4 V**, option (B). (R does not matter for the voltage.)
:::more **A staircase of one and two steps.**

**Wrong turns**
- 0.816 · 300 = 245: line.
- 0.45 · 300 = 135: fundamental ✓ both in the options.
- 300/√3 = 173.

**By hand:** squares over six pieces: (1 + 4 + 1)/9 · 2/6 = 2/9: root 0.471 ✓.

**√2/3 and √(2/3):** 0.471 and 0.816: they look alike: phase = line/√3 ✓.

**Compare with 135:** harmonics: √(141.4² − 135²) = 42 V: 31%.

**Is voltage independent of the load?** For a balanced R star yes; also for R-L in 180° mode (each pole is always tied to a rail) ✓; in 120° mode no: open legs float.

**Question belongs to a pair:** the missing number stands in the partner: look at the common data before giving up.
:::remember **V_ph = 0.471V, V_L = 0.816V.**
```

```example Worked example 5: power of that star load
:::given
The same inverter, $V_d = 300$ V, star load of 20 Ω per phase.
:::find
The power consumed by the load.
:::idea At each moment two resistors lie side by side and the third behind them.
:::step Always 1.5R across the supply
$1.5 \times 20 = 30\ \Omega$
:::step Power
$\dfrac{300^2}{30} = \dfrac{90\,000}{30}$
:::answer
**3.0 kW**, option (D). Check: $3 \times 141.4^2/20 = 3 \times 20\,000/20 = 3000$ W.
:::more **Two pipes side by side, then one alone:** the total resistance never changes while they swap places.

**Wrong turns**
- 300²/20 = 4.5 kW.
- 135² · 3/20 = 2.73 kW: fundamental only.
- 300²/60.

**dc current:** 10 A, perfectly smooth ✓.

**Each phase:** 10 A for a third of the time, 5 A for two thirds: rms √(100/3 + 50/3) = 7.07 ✓ = 141.4/20.

**Switch:** half of the time: 5 A rms.

**Fundamental share:** 91%.

**In 120° mode:** 300²/40 = 2.25 kW ✓ ¾.

**Delta with 20 Ω each:** three times: 9 kW: star-delta.

**General line:** star 180°: 2V²/(3R); star 120°: V²/(2R); delta 180°: 2V²/R ✓ three formulas for this whole question family.
:::remember **1.5R across V: P = V²/1.5R.**
```

```example Worked example 6: power of a delta load
:::given
A three-phase VSI fed from a 600 V battery, 180° conduction, delta load of 30 Ω per phase.
:::find
The power consumed by the load in kW.
:::idea In delta each resistor sees the line voltage.
:::step Line voltage squared
$V_L^2 = \dfrac23 \times 600^2 = 240\,000$ V²
:::step One resistor
$240\,000/30 = 8000$ W
:::answer
Three resistors: **24 kW**. (Same as $2V_{dc}^2/R = 2 \times 360\,000/30$.)
:::more **Each resistor stands directly between two poles.**

**Wrong turns**
- 600²/30 · 3 = 36 kW: as if the voltage were there all the time: it is there ⅔ of the time ✓: 36 · ⅔ = 24: the quickest way!
- 600²/45 = 8 kW: treated as a star.
- 0.78 used: 21.9 kW.

**Second way:** delta 30 = star 10: 600²/15 = 24 kW ✓.

**dc current:** 40 A.

**Resistor current rms** 16.3 A; line √3 · 16.3 = 28.3 ✓ (three-phase waves without triplens: √3 holds).

**At each moment:** two resistors parallel to the dc, the third shorted (both ends on the same rail) ✓: R/2 = 15 Ω: 24 kW constant. Lovely picture: check it in the interval table.

**From mains:** 40 A dc: 32 A line current of the rectifier.
:::remember **P = 3·(0.816V)²/R = 2V²/R.**
```

### Harmonic currents in an inductive load

A motor is mostly inductive. Its reactance at the $h$th harmonic is $h\omega L$, so a voltage harmonic of size $\alpha_hV_1$ drives a current
$$I_h = \frac{\alpha_hV_1}{h\omega L} = \frac{\alpha_h}{h}\cdot\frac{V_1}{\omega L} = \frac{\alpha_h}{h}I_1$$
The inductance divides each harmonic by its order. With $\alpha_h = \frac1h$ (as in a square wave), the current harmonics fall as $\frac1{h^2}$: the 5th is only 4 % of the fundamental current. This is why a six-step drive's current is close to a sine.

```example Worked example 7: harmonic current in a purely inductive load
:::given
A three-phase VSI feeds a purely inductive load. The output voltage has an $h$th harmonic of $\alpha_h$ times the fundamental ($\alpha_h < 1$).
:::find
The $h$th harmonic of the load current, as a fraction of the fundamental current.
:::idea A coil resists the higher frequency more, and so cleans the current.
:::step Reactance grows with order
$X_h = hX_1$
:::step Current
$I_h = \dfrac{\alpha_hV_1}{hX_1}$
:::answer
$\dfrac{\alpha_h}{h}$ times the fundamental current, option **(D)**.
:::more **A heavy door swings with the slow push, not with the quick knocking.**

**Wrong turns**
- α_h · h.
- α_h.
- α_h/h².

**For the six-step wave** α_h = 1/h: current 1/h²: 5th 4%, 7th 2% ✓.

**THD of current:** about 4.6% against 31% of the voltage.

**Motor as a load:** for harmonics it is nearly a pure (leakage) inductance of about 0.2 pu, while the fundamental sees 1 pu: so the 5th current is 0.2/(5 · 0.2) = 20% of rated ✓: larger than the formula with one L says.

**Capacitive load:** α_h · h: grows: square wave on a capacitor: spikes ✓ mirror question.

**Resistive:** α_h.

**A quick unit check** decides: at h = 1 all are 1.
:::remember **I_h = α_h/h.**
```

## 120° conduction

In **120° mode** each switch is on for only 120°, and a new one still turns on every 60°. So only **two switches** are on at any time: one top switch and one bottom switch, in different legs. The third leg has **both switches off**: its phase is disconnected (for a resistive load).

In each 60° interval, two phase resistors are in series across $V_{dc}$ and the third carries nothing:
- the two connected phases get $+V_{dc}/2$ and $-V_{dc}/2$;
- the open phase gets 0.

So each phase voltage is $+V_{dc}/2$ for 120°, 0 for 60°, $-V_{dc}/2$ for 120°, 0 for 60°: a quasi-square wave with 120° blocks. The line voltage has steps of $V_{dc}/2$ and $V_{dc}$.

![120° mode: each phase voltage is plus Vdc/2 for 120°, zero for 60°, minus Vdc/2 for 120°; the line voltage steps between Vdc/2 and Vdc](fig:pe5-120)

```formula
| 120° mode (resistive star load) | Value |
|---|---|
| Switches on at a time | 2 |
| Phase voltage | $\pm V_{dc}/2$ for 120°, 0 for 60° |
| Phase rms | $\dfrac{V_{dc}}{2}\sqrt{\dfrac23} = 0.408V_{dc}$ |
| Phase fundamental peak | $\dfrac4\pi\cdot\dfrac{V_{dc}}{2}\sin60° = \dfrac{\sqrt3}{\pi}V_{dc} = 0.551V_{dc}$ |
| Power | $\dfrac{V_{dc}^2}{2R}$ (always two resistors in series) |
```

| | 180° mode | 120° mode | Why |
|---|---|---|---|
| Switches on at a time | 3 | 2 | conduction 180° versus 120°, one turn-on every 60° |
| Output voltage set by | the switches alone | the switches and the load (an open phase's voltage depends on the load) | in 120° one leg floats |
| Risk of shoot-through | higher: one switch turns off as its partner turns on | low: a 60° gap between the two switches of a leg | the gap is a built-in dead time |
| Power into a star of R | $V_{dc}^2/1.5R$ | $V_{dc}^2/2R$ | 1.5R versus 2R across the supply |
| Use | voltage source inverters (most drives) | current source inverters, and brushless dc motors | |

```example Worked example 8: load power in 120° mode
:::given
A three-phase VSI from a 600 V dc source feeds a star resistive load of 20 Ω per phase, with 120° conduction.
:::find
The load power in kW.
:::idea At 120° only two phases carry current at a time.
:::step Two phases in series, third open
$2 \times 20 = 40\ \Omega$ across 600 V
:::step Current and power
$600/40 = 15$ A; $P = 600 \times 15$
:::answer
**9 kW** (official range 8.5 to 9.5), the same at every instant. (180° mode would give $600^2/30 = 12$ kW.)
:::more **In a team of three, one always rests.**

**Wrong turns**
- 12 kW.
- 600²/20 = 18 kW: one resistor alone across the dc.
- (0.707 · 600)² · 3/20 = 27: line formula wrongly used.

**Phase rms:** ±300 V for ⅔ of the time: 300 · 0.816 = 245 V: 3 · 245²/20 = 9 kW ✓.

**Compare**

| | 180° | 120° |
|---|---|---|
| phase rms | 0.471 V | 0.408 V |
| line rms | 0.816 V | 0.707 V |
| power, star R | V²/1.5R | V²/2R |
| safety against shoot-through | dead time needed | 60° pause built in |

✓.

**Phase wave** at 120° is a 120° pulse, the line wave has six steps: exactly exchanged against 180° mode: a pretty MCQ.

**Brushless dc motors** run so: two phases carry, the third is used to sense the position ✓.
:::remember **P = V²/2R.**
```

## Three-phase sinusoidal PWM

Give each leg its own sine reference, the three 120° apart, all compared with **one** triangular carrier. By the averaging argument of the PWM note, each pole voltage has a fundamental of peak $m_a\dfrac{V_{dc}}{2}$, at the reference frequency.

The phase voltage of a balanced star is the pole voltage minus $v_{NO}$; $v_{NO}$ holds only the parts common to all three poles, never the fundamental. So:

```formula
$$V_{ph1,peak} = m_a\frac{V_{dc}}{2} \qquad V_{ph1,rms} = \frac{m_aV_{dc}}{2\sqrt2} = 0.354\,m_aV_{dc} \qquad V_{L1,rms} = \sqrt3 \times 0.354\,m_aV_{dc} = 0.612\,m_aV_{dc}$$
- Linear range $m_a \le 1$. Six-step (180° mode) is the most a three-phase bridge can give: phase fundamental peak $\frac{2V_{dc}}{\pi}$, which is $\frac4\pi = 1.27$ times the SPWM value at $m_a = 1$.
- To change speed of a motor, change the reference frequency and $m_a$ together (constant $V/f$).
```

<!-- paper: 2025 -->
```example Worked example 9: phase voltage of an SPWM motor drive
:::given
Three-phase sinusoidal PWM with references $0.8\sin(\omega t)$, $0.8\sin(\omega t - 2\pi/3)$, $0.8\sin(\omega t + 2\pi/3)$ V, $\omega = 2\pi \times 40$ rad/s, compared with a 10 kHz triangle between +1 and −1. The VSI has a 600 V dc link and feeds a star-connected motor.
:::find
The per-phase fundamental rms motor voltage.
:::idea With sine PWM the phase peak is m times half the DC.
:::step Modulation index
$m_a = 0.8/1 = 0.8$
:::step Phase fundamental peak
$0.8 \times \dfrac{600}{2} = 240$ V
:::answer
$240/\sqrt2 = $ **169.71 V**, option (A). (The 40 Hz and 10 kHz do not change the size.)
:::more **Three amplifiers, each with half of the supply up and half down.**

**Wrong turns**
- 480/√2 = 339: whole 600.
- 240: the peak.
- 294: line rms (√3 · 169.7).
- 0.8 · 0.45 · 600 = 216.

**Line rms:** 0.612 · m · V_dc = 294 V ✓ formula in books.

**Speed:** 40 Hz, 4 poles: 1200 rpm; V/f: 294/40 = 7.35 V/Hz: a 368 V, 50 Hz machine; at 50 Hz one would want m = 1 ✓.

**How to get 415 V from 600 V:** needs m = 1.13: third harmonic injection.

**What does the motor hear?** 10 kHz whine; current nearly a sine.

**Pulse number:** 10,000/40 = 250 per cycle.

**Trick numbers:** 169.71 = 120√2 ✓.
:::remember **V_ph,rms = m·V/(2√2).**
```

<!-- paper: 2022 -->
```example Worked example 10: modulation index from the power
:::given
A three-phase grid-connected VSC with a 1000 V dc link uses sinusoidal PWM. The grid phase current is 10 A and the three-phase complex power of the converter is $(-4000 - j3000)$ VA.
:::find
The modulation index (to two decimals).
:::idea S gives the voltage, the voltage gives m.
:::step Size of the complex power
$|S| = \sqrt{4000^2 + 3000^2} = 5000$ VA
:::step Phase voltage
$V_{ph} = \dfrac{5000}{3 \times 10} = 166.7$ V rms, peak $166.7\sqrt2 = 235.7$ V
:::step Modulation index
$m_a = \dfrac{235.7}{1000/2}$
:::answer
**0.47.** (The signs of P and Q say which way power flows; they do not change the voltage needed.)
:::more **From the bill (VA) to the tariff (m).**

**Wrong turns**
- 5000/(√3 · 10) = 289 V taken as phase.
- m = 235.7/1000 = 0.24.
- 4000 W only.
- rms used: 0.33.

**Signs:** −4000: power goes into the converter (it rectifies: charging); −3000: it takes VARs as well ✓: they do not change |S|.

**Line voltage:** 289 V.

**Where else?** Solar inverter, STATCOM (P = 0): the same four steps.

**Largest S with 10 A at m = 1:** 353.6 V · 3 · 10 = 10.6 kVA.

**Rounding:** 0.4714 → "0.47" ✓ two decimals: exactly √2/3: chance.

**Angle:** tan⁻¹(3/4): inside the third quadrant: 216.9°.

**Two-step rule:** S = 3VI*, then peak = m V_dc/2.
:::remember **S = 3VI → V → peak → ÷ V_dc/2.**
```

## The inverter connected to the grid
<!-- exam: gate -->

Solar inverters, battery chargers and HVDC converters connect a VSI to the **grid** through a small inductor $L_s$ (reactance $X_s$). Seen at the fundamental frequency, the converter is just an ac voltage source $V_C$ whose **size** we set with $m_a$ and whose **phase** we set by shifting the reference. Then the grid and the converter are two sources joined by a reactance, exactly like two machines on a line:
$$V_s = V_C + jX_sI_s$$
- To take power from the grid (charging a battery), the converter voltage **lags** the grid voltage by an angle $\delta$.
- To feed power into the grid (solar), it **leads**.
- Making $I_s$ in phase with $V_s$ (unity power factor) fixes the right triangle below: $\tan\delta = \dfrac{X_sI_s}{V_s}$.

![Phasors at unity power factor: Vs along the reference, Is along Vs, the inductor drop at right angles, and the converter voltage VC1 lagging Vs by δ](fig:pe5-grid)

```example Worked example 11: phase shift of a battery-charging converter
:::given
A single-phase bidirectional VSC charges a 400 V battery at 5 kW from 220 V (rms), 50 Hz mains at unity power factor. The ac-side inductor is 5 mH; switching at 20 kHz.
:::find
The phase shift $\delta$ between the mains voltage and the fundamental converter voltage.
:::idea At unity pf mains voltage and coil drop are at right angles.
:::step Current
$I_s = 5000/220 = 22.7$ A, in phase with $V_s$
:::step Inductor drop
$X_s = 2\pi \times 50 \times 0.005 = 1.571\ \Omega$; $I_sX_s = 35.7$ V, at 90°
:::step Angle
$\tan\delta = 35.7/220 = 0.162$
:::answer
$\delta = $ **9.2°** (official range 9.1 to 9.3). The 400 V and 20 kHz are not needed.
:::more **A right triangle again:** 220 along, 35.7 upright.

**Wrong turns**
- sin δ = 0.162: 9.3: still in the range by luck.
- Peak and rms mixed.
- 400 V used.

**Converter voltage:** √(220² + 35.7²) = 222.9 V rms, 315 V peak: m = 315/400 = 0.79 ✓ next question of the pair.

**Lag or lead?** Charging: power into the converter: its voltage **lags** the mains ✓.

**Power check:** 220 · 222.9 · sin 9.2°/1.571 = 4990 W ✓.

**Discharging:** the same with δ = −9.2°, current turned: vehicle-to-grid.

**If only the size of the voltage is raised:** VARs are sent: δ for P, size for Q: like a synchronous machine ✓ the best thought of this lesson.

**Smaller L:** smaller angle, more ripple.
:::remember **tan δ = IX/V.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- The output of a three-phase square-wave inverter has only odd harmonics (APGCL 2023, a copy of GATE 2005).
- In 180° mode three switches conduct at a time, in 120° mode two.
- The line voltage has no triplen harmonics.

```remember
- 180°: pole square $\pm V_{dc}/2$; phase six-step $V_{dc}/3$, $2V_{dc}/3$; line 120° blocks of $V_{dc}$.
- Phase fundamental peak $2V_{dc}/\pi$; line $\sqrt3$ times that.
- Rms: phase $0.471V_{dc}$, line $0.816V_{dc}$.
- Harmonics $6k \pm 1$ in line and phase; the pole also has triplens.
```

### What GATE asks
<!-- exam: gate -->

- Rms and power with a resistive load in 180° ($V_{dc}^2/1.5R$ star, $2V_{dc}^2/R$ delta) and 120° ($V_{dc}^2/2R$).
- Peak fundamental of the phase voltage, and which voltages carry the 3rd harmonic.
- SPWM: $V_{ph1,peak} = m_aV_{dc}/2$; modulation index from power and current.
- A grid-tied converter: $\tan\delta = X_sI_s/V_s$ at unity power factor.

```watchout
- The six-step phase fundamental equals the pole fundamental, $2V_{dc}/\pi$, not $4V_{dc}/\pi$.
- In 120° mode the power is with $2R$ in series; in 180° it is with $1.5R$.
```
