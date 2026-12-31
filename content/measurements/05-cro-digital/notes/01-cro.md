A voltmeter gives you one number. But suppose a wave is bent, or two waves are out of step, or a pulse lasts a millionth of a second. No pointer can show that; the lightest pointer is far too heavy. So engineers looked for a pointer with almost **no weight**, and found one: a beam of electrons. It can swing up and down millions of times a second. The cathode ray oscilloscope is a voltmeter whose pointer is a beam, and whose scale is a glowing screen.

## What a CRO does

It **draws voltage against time**. From one picture you can read the height, the period, the shape, and how one wave stands against another.

## Main parts

![The cathode ray tube](fig:me5-crt)

1. **Electron gun.** A hot cathode gives off electrons. Positive anodes pull them into a fine, fast beam.
2. **Vertical (Y) plates.** The **signal** is put on them. A positive upper plate pulls the beam up.
3. **Horizontal (X) plates.** They pull the beam from left to right.
4. **Screen.** It is coated with phosphor, which glows where the beam lands.

How far does the spot move for one volt? Longer plates act on the beam for a longer time. A longer distance to the screen lets a small angle grow. Plates that are closer give a stronger field. A faster beam (higher accelerating voltage $V_a$) is harder to bend.

```formula
$$D = \frac{L\,l\,V_d}{2\,d\,V_a}, \qquad \text{deflection sensitivity} = \frac{D}{V_d} = \frac{L\,l}{2\,d\,V_a}$$
$L$ = plates to screen, $l$ = plate length, $d$ = gap between plates, $V_d$ = voltage on the plates. Deflection factor = 1 ÷ sensitivity.
```

Higher $V_a$ makes the picture brighter but **less sensitive**.

### The time base: why a saw-tooth?

If only the signal acts, the spot runs up and down on one vertical line. To spread the wave out, the spot must also travel to the right at a **steady speed**, then jump back and start again. A voltage that rises in a straight line and drops suddenly does that. It is a **saw-tooth**, and it is called the **time base** or linear sweep.

![Signal, sweep and picture](fig:me5-sweep)

Now the picture is drawn again and again. If each sweep started at a different point of the wave, you would see a tangle. The **trigger** circuit waits and starts every sweep at the same point of the signal, so the pictures lie on top of each other and stand still.

```remember
- **Signal → Y (vertical) plates. Linear sweep (saw-tooth) → X (horizontal) plates.**
- Trigger: starts each sweep at the same point, so the picture is steady.
- An ordinary CRO needs a **repeating** signal. A single event needs a **storage** oscilloscope.
```

If you feed the CRO's own sweep to its input as well, both plates get the same ramp, and you see a **diagonal line**.

## Delay line

The trigger needs a moment to notice the signal and start the sweep. By then the first edge of the pulse has gone past, and it is lost. The cure is not a faster trigger but a **slower signal**: hold the signal back in a delay line, on its way to the **Y** plates, for as long as the trigger circuit needs.

```example Delay line needed
:::given
Trigger (slope and level detector) delay 100 ns; sweep generator response time 50 ns.
:::find
Delay line needed and where.
:::idea The sweep starts a little late. So hold back the signal as long, and its front edge is not lost.
:::step Total time before the sweep starts
$100 + 50 = 150$ ns
:::step Delay the signal by the same amount
$150$ ns in the **Y channel**
:::answer
**Insert a 150 ns delay line in the vertical (y) channel.**
:::more **A photographer who needs a second to lift the camera:** ask the runner to start a second later.

**Wrong turns**
- 50 ns: difference.
- In the X channel or in the trigger way: this would make the sweep even later.
- 100 ns: only one of the two delays.

**What would one see without it?** The first 150 ns of each pulse are missing: just the rising edge, the most interesting part. A pulse of 100 ns would not appear at all.

**How is it built?** A coiled cable or a chain of small L and C: about 5 ns per metre: 150 ns = 30 m of cable. In a digital scope no delay line is needed: it writes into memory all the time and shows also what came **before** the trigger ✓: a favourite comparison question.

**The way through a CRO in order:** attenuator → preamplifier → (trigger is taken here) → delay line → vertical amplifier → plates. The trigger must be taken **before** the delay line, else nothing is won.

**Usual value** in real scopes: 200 to 250 ns.
:::remember **Delay line in the Y channel.**
```

## Measuring with a CRO

Count squares and multiply by the knob setting. That is all.

```formula
- Peak-to-peak voltage = (vertical divisions) × (volts per division). For a sine: rms = p-p ÷ $2\sqrt2$.
- Period = (horizontal divisions for one cycle) × (time per division); $f = 1/T$.
- Cycles on the screen = (total time across the screen) ÷ $T$.
```

```example RMS value from the screen
A sine wave is 14 cm high from peak to peak at 5 V/cm. Find its rms value.
:::given $\given{14}$ cm, $\given{5}$ V/cm
:::find rms
:::idea What one sees from top to bottom is twice the peak.
:::step Peak-to-peak.
$14 \times 5 = 70$ V
:::step Peak: half of it.
$70/2 = 35$ V
:::step rms: divide by $\sqrt2$.
$35 \times 0.707 \approx 24.8$ V
:::answer $\ans{24.8\ \text{V}}$
:::more **From the crest to the valley is twice the way from the sea level.**

**Wrong turns**
- 70/√2 = 49.5: pp taken as peak.
- 35: peak.
- 14/2 · 5/1.11.
- Probe ×10 forgotten, if the text names one: then 248 V.

**All in one factor:** rms = pp/(2√2) = pp · 0.3536: 70 · 0.3536 = 24.75 ✓.

**A meter beside it** (true rms) would show 24.75 V; an average-reading one also, since it is a sine.

**With other shapes on the screen:** triangle: 35/√3 = 20.2; square 35 ✓: the screen gives only pp; the rms needs the shape.

**Reading error:** ±0.1 cm of 14: 0.7%: use a scale at which the picture is large: at 20 V/cm it would be 3.5 cm: 3% error ✓ hence the 1-2-5 steps of the knob.

**dc part:** the picture shifted up by 2 cm: 10 V dc: total rms √(24.75² + 100) = 26.7 V: with the switch at "ac" it disappears from the picture.
:::remember **pp → ÷2 → ÷√2.**
```

```example How many cycles on the screen
The screen has 10 divisions at 5 ms per division. The signal is $5\sin(100\pi t + 45°)$ V. How many cycles are seen?
:::given $\given{10}$ divisions, $\given{5}$ ms each, $\given{\omega = 100\pi}$
:::find cycles
:::idea How long is the screen in time, and how long is one cycle?
:::step Time across the screen.
$10 \times 5 = 50$ ms
:::step Period: $f = 100\pi/2\pi = 50$ Hz.
$T = 1/50 = 20$ ms
:::step Divide.
$50/20 = 2.5$
:::answer $\ans{2.5\ \text{cycles}}$
The 45° only moves the starting point.
:::more **A window 50 ms wide:** how many carriages of 20 ms length fit into it?

**Wrong turns**
- 100π read as 100 Hz: 5 cycles.
- 10 ms · 5.
- 45° = ⅛ cycle added: 2.6.
- One division only: ¼.

**Second way:** 50 ms · 50 Hz = 2.5 ✓: time × frequency.

**Divisions per cycle:** 4: from this one measures frequency in practice: count the divisions of one period × time/div → T → f.

**Best setting to measure 50 Hz exactly:** 2 ms/div: one period = 10 divisions: whole screen ✓.

**Phase between two traces:** shift in divisions/divisions per period × 360: here one division = 90°.

**Where does the 45° show?** The trace starts at 3.54 V rising, if triggered at t = 0; with normal triggering at zero crossing one would not see it at all ✓.

**Sweep frequency:** 1/50 ms = 20 Hz: signal/sweep = 2.5: no whole number: without trigger the picture would run.
:::remember **Cycles = screen time/T.**
```

A **probe** loads the circuit like any meter. A ×10 probe has ten times the input resistance and shows one-tenth of the voltage, so multiply by 10. At high frequency its capacitance matters too.

## X-Y mode and Lissajous figures

Switch off the time base and give the X plates a **second signal**. Now time is gone from the picture, and you see how one wave stands against the other. These patterns are called **Lissajous figures**.

![Four figures worth knowing](fig:me5-lissajous)

**Same frequency: they show the phase.** If both waves are exactly in step, $x$ and $y$ rise and fall together, so the spot runs on a **straight line at 45°** (equal amplitudes and settings). If one is at its peak when the other is at zero, 90° apart, the spot goes round a **circle**. Anything between gives an ellipse. At 180° it is a straight line leaning the other way.

To measure the angle: when $x = 0$, the spot is at $y_0 = Y_{max}\sin\phi$.

**Different frequencies: they count.** While the pattern is drawn once, the Y signal reaches its top as many times as the figure touches the top edge. The X signal reaches its right end as many times as it touches the side edge. So the two counts give the frequency ratio.

```formula
$$\sin\phi = \frac{y_0}{Y_{max}}, \qquad \frac{f_y}{f_x} = \frac{\text{touches on a horizontal edge}}{\text{touches on a vertical edge}}$$
```

```example Lissajous frequency
:::given
Stationary pattern with 3 horizontal and 2 vertical tangencies; horizontal input 3 kHz.
:::find
Vertical input frequency.
:::idea Count how often the figure touches the top and the side.
:::step $f_y = f_x\times\dfrac{3}{2}$
$3\times1.5$
:::answer
**4.5 kHz.**
:::more **Two dancers, one to and fro, one up and down:** count how often each touches the wall.

**Wrong turns**
- 2 kHz: ratio turned round.
- 6 kHz.
- Points of crossing counted instead of touches.

**Why this way round?** Each touch of the **top** line is one full vertical swing: 3 touches on top, while horizontally there are 2: so vertical is faster ✓. "More touches on the horizontal line = higher vertical frequency".

**If the figure is open** (a line with ends): an end at the edge counts ½.

**Equal frequencies:** ellipse: angle from sin φ = (height at x = 0)/(largest height): e.g. 3 : 6 → 30° ✓ the second type of question.

| φ | figure |
|---|---|
| 0° | line up right |
| 45° | ellipse leaning right |
| 90° | circle (equal size) |
| 135° | ellipse leaning left |
| 180° | line down right |

**Slowly turning figure:** the ratio is not exact: one turn per second = 1 Hz off: an old way to set a generator exactly ✓.

**Range:** useful up to about 10 : 1.
:::remember **f_y/f_x = horizontal touches/vertical touches.**
```

If the figure slowly turns from line to ellipse to circle and back, the phase is drifting: the two are sine waves with frequencies **very close but not equal**.

## Dual-trace CRO

One beam, two signals. How? It switches between them.

- **Alternate mode:** one full sweep for A, the next for B. At high frequency your eye sees both together. At low frequency you would see them flicker one after the other. The switch works once **every sweep**, so it follows the time base.
- **Chopped mode:** the beam jumps between A and B many times **during** each sweep. Good for **low** frequency.

```remember
**Alternate** for high frequency, **chopped** for low frequency. 
```

```watchout
In an ordinary (not isolated) oscilloscope the ground clips of **both** probes are joined to earth and to each other. Clip one to a live point and you short that part of the circuit. Both ground clips must go to the **same** point.
```

## How the exam asks it

- Signal to Y, linear sweep to X (**horizontal axis**).
- Delay line: total delay, in the **Y** channel.
- In step, X-Y mode: straight line at 45°. 90°: circle.
- $f_y/f_x$ = touches on horizontal ÷ touches on vertical.
- Volts from divisions, then ÷ $2\sqrt2$ for rms.

**Typical GATE-style question:** A Lissajous figure on a CRO touches the horizontal side twice and the vertical side once. If the horizontal (X) input is 1 kHz, the vertical (Y) input is (A) 500 Hz (B) 1 kHz (C) 2 kHz (D) 4 kHz. Answer: (C)
