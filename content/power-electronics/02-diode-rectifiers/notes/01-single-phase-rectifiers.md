The mains gives you ac, but a phone charger, a battery or a dc motor wants dc. A **rectifier** is a set of one-way valves (diodes) that let current flow only one way. The negative halves of the sine wave are either blocked (half-wave) or flipped over (full-wave). The output is bumpy dc. Almost every exam question asks one of a few things: its average value, its rms value, the diode's peak inverse voltage, the ripple frequency, or what the **supply current** looks like.

## What a rectifier does

```definition
**Rectifier:** converts ac to dc. A **diode** rectifier is **uncontrolled**: each diode turns on by itself whenever it is forward biased, so the output voltage cannot be adjusted for a given input.
```

Notation used in the whole chapter: supply $v_s = V_m\sin\omega t$, rms value $V_s = V_m/\sqrt2$, supply frequency $f$ (50 Hz in India), $\theta = \omega t$.

Two averages appear again and again. Every formula below is built from them:

$$\frac{1}{2\pi}\int_0^{\pi}V_m\sin\theta\,d\theta = \frac{V_m}{2\pi}\Big[-\cos\theta\Big]_0^{\pi} = \frac{V_m}{2\pi}(1+1) = \frac{V_m}{\pi}$$

$$\frac{1}{2\pi}\int_0^{\pi}V_m^2\sin^2\theta\,d\theta = \frac{V_m^2}{2\pi}\cdot\frac{\pi}{2} = \frac{V_m^2}{4} \quad\text{(using } \sin^2\theta = \tfrac12(1-\cos2\theta)\text{)}$$

## Single-phase half-wave, resistive load
<!-- exam: apsc -->

One diode in series with the load $R$. In the positive half cycle the diode is forward biased and the load gets the supply voltage. In the negative half cycle the diode is reverse biased, no current flows, and the load voltage is zero.

### Average and rms output

The load voltage is $V_m\sin\theta$ from $0$ to $\pi$ and zero from $\pi$ to $2\pi$. So, from the two averages above:

```formula
$$V_{dc} = \frac{V_m}{\pi} = 0.318V_m = 0.45V_s, \qquad V_{rms} = \sqrt{\frac{V_m^2}{4}} = \frac{V_m}{2}$$
$I_{dc} = V_{dc}/R$, $I_{rms} = V_m/(2R)$.
```

From these come the "figures of merit" that APSC likes to ask:

- **Form factor** $= V_{rms}/V_{dc} = (V_m/2)/(V_m/\pi) = \pi/2 = 1.57$.
- **Ripple factor** $= \sqrt{FF^2 - 1} = \sqrt{1.57^2 - 1} = 1.21$ (the ac part is bigger than the dc part).
- **Rectification efficiency** $= P_{dc}/P_{ac} = V_{dc}^2/V_{rms}^2 = (1/\pi)^2/(1/2)^2 = 4/\pi^2 = 40.5\,\%$.

### Peak inverse voltage (PIV)

In the negative half cycle the diode is off and the load current is zero, so there is no drop across $R$. The **whole** supply voltage sits across the diode, in the reverse direction. Its largest value is $V_m$.

```remember
- PIV of the half-wave diode $= V_m$.
- With a real diode (forward drop $V_D$, about 0.7 V for silicon), the load peak is $V_m - V_D$. So if a question gives the **load** peak, add $V_D$ back to get $V_m$; the PIV is $V_m$.
```

```example Worked example 1: PIV with a silicon diode
:::given
Half-wave rectifier, silicon diode (drop 0.7 V), peak load current 40 mA through a 1200 Ω load.
:::find
PIV of the diode.
:::idea In the blocked half all the supply voltage stands across the diode.
:::step Peak load voltage
$0.04 \times 1200 = 48$ V
:::step Supply peak = load peak + diode drop
$V_m = 48 + 0.7 = 48.7$ V
:::step In the negative half the diode blocks the whole supply
PIV $= V_m = 48.7$ V
:::answer
**48.7 V.**
:::remember **Half wave and bridge: V_m. Centre tap: 2V_m.**
```

### Ripple frequency

The output repeats once every supply cycle (one hump, one gap). So the ripple frequency equals the supply frequency.

```example Worked example 2: ripple at 60 Hz
:::given
Half-wave rectifier on a 60 Hz supply.
:::find
Frequency of the ac ripple at the output.
:::idea Count the humps per cycle.
:::step One hump per supply cycle
ripple frequency $= f$
:::answer
**60 Hz.** (A full-wave rectifier would give 120 Hz.)
:::remember **Half wave f, full wave 2f, three-phase bridge 6f.**
```

### Input power factor
<!-- exam: gate -->

Power factor of the source $= \dfrac{\text{real power}}{V_s \times I_s}$, where $I_s$ is the rms **source** current. Do not use $\cos\phi$ here: the current is not a sine wave.

- Real power: the only resistor is $R$, so $P = I_{rms}^2R = \left(\dfrac{V_m}{2R}\right)^2R = \dfrac{V_m^2}{4R}$.
- The source current is the load current, so $I_s = \dfrac{V_m}{2R}$.
- Apparent power: $S = \dfrac{V_m}{\sqrt2}\cdot\dfrac{V_m}{2R} = \dfrac{V_m^2}{2\sqrt2R}$.

```formula
$$\text{pf} = \frac{V_m^2/4R}{V_m^2/2\sqrt2R} = \frac{2\sqrt2}{4} = \frac{1}{\sqrt2} = 0.707$$
$V_m$ and $R$ cancel: a half-wave rectifier with a resistor always has input pf 0.707.
```

```example Worked example 3: input power factor
:::given
$v_s = 100\sin(100\pi t)$ V, ideal diode in series with 10 Ω.
:::find
Input power factor.
:::idea The source works only half of the time, so the pf falls although the load is a resistor.
:::step Real power
$P = 100^2/(4\times10) = 250$ W
:::step rms source current and apparent power
$I_s = 100/(2\times10) = 5$ A; $S = (100/\sqrt2)\times5 = 353.6$ VA
:::step pf
$250/353.6 = 0.707$
:::answer
**0.71.**
:::remember **Half wave: 1/√2.**
```

## Single-phase full-wave
<!-- exam: apsc -->

Now both halves are used: the negative half is flipped over. Two circuits do it:
- **Centre-tapped:** two diodes and a transformer whose secondary has a centre tap. Each half of the secondary feeds one diode.
- **Bridge:** four diodes, no centre tap. In the positive half D1 and D2 conduct; in the negative half D3 and D4 conduct, and the current still goes through the load the same way.

![Half-wave and full-wave outputs: the full-wave output has twice the average value](fig:pe2-rect)

### Full-wave average and rms output

The output is $|V_m\sin\theta|$: the half-wave hump now appears in **both** halves. So the average doubles, and the mean square doubles too.

```formula
$$V_{dc} = \frac{2V_m}{\pi} = 0.637V_m = 0.9V_s, \qquad V_{rms} = \sqrt{2\cdot\frac{V_m^2}{4}} = \frac{V_m}{\sqrt2} = V_s$$
Ripple frequency $= 2f$ (100 Hz). Form factor $= \pi/(2\sqrt2) = 1.11$; ripple factor $= \sqrt{1.11^2 - 1} = 0.483$; efficiency $= 8/\pi^2 = 81\,\%$.
With a resistor, the source current is a pure sine in phase with the voltage, so the input pf $= 1$.
```

The rms output equals the rms input. A resistor on a full-wave rectifier takes **the same power** as it would straight from the ac supply: flipping the negative half does not change $v^2$.

### PIV: centre-tap against bridge

- **Centre-tapped:** when the top diode conducts, the top end of the secondary is at $+V_m$ (measured from the centre tap) and the bottom end is at $-V_m$. The off diode has $+V_m$ on its cathode (through the load and the on diode) and $-V_m$ on its anode: it sees $2V_m$.
- **Bridge:** each off diode is directly across the secondary through an on diode, so it sees only $V_m$.

```remember
PIV: half-wave $V_m$; centre-tapped $2V_m$; bridge $V_m$. That is why the bridge is preferred for high voltage. The centre-tap suits low voltage (only one diode drop in the path instead of two).
```

```example Worked example 4: average output of a bridge
:::given
$v = 322\sin314t$ rectified by a bridge, resistive load.
:::find
Average output voltage.
:::idea The average height of the humps.
:::step $V_{dc} = 2V_m/\pi$
$2\times322/\pi = 205$ V
:::answer
**205 V.** (230 V is the rms value of the supply, not the dc output.)
:::remember **2V_m/π = 0.9V_rms. Half wave: half of it.**
```

```example Worked example 5: power in a bridge rectifier load
:::given
Bridge, 200 V, 50 Hz supply, 50 Ω resistive load, ideal diodes.
:::find
Load power.
:::idea Turning the negative half up does not change the heat.
:::step Output rms equals input rms
$V_{rms} = 200$ V
:::step $P = V_{rms}^2/R$
$200^2/50 = 800$ W
:::answer
**800 W.** (Using $V_{dc} = 180$ V gives 648 W, which is only the dc part of the power.)
:::remember **Resistor: use the rms, V²/R.**
```

```example Worked example 6: PIV in a centre-tapped rectifier
:::given
Transformer 230 V / 50–0–50 V, two diodes.
:::find
PIV of each diode.
:::idea The diode that is off sees both halves of the winding.
:::step Peak of each half of the secondary
$50\sqrt2$ V
:::step The off diode sees both halves
$2\times50\sqrt2 = 100\sqrt2$ V
:::answer
**$100\sqrt2 = 141$ V.**
:::remember **Centre tap: 2V_m.**
```

## Highly inductive load (constant current)
<!-- exam: gate -->

Put a very large inductor in series with the load. An inductor resists any change of current, so the load current becomes almost **constant**, $I_d$. The bridge now only **steers** this constant current: in the positive half it flows out of the source one way (D1, D2 on), in the negative half the other way (D3, D4 on). So the **ac source current is a square wave** of $\pm I_d$.

The output **voltage** is still $|V_m\sin\omega t|$ (the diodes still connect the load to the supply), so $V_{dc} = 0.9V_s$ as before.

### Harmonics of the square wave

A square wave of height $I_d$ has the Fourier series
$$i_s = \frac{4I_d}{\pi}\left(\sin\omega t + \frac13\sin3\omega t + \frac15\sin5\omega t + \dots\right)$$
It has no dc part and no even harmonics, because its two halves are mirror images.

```formula
- rms of the whole wave: $I_s = I_d$ (its square is $I_d^2$ all the time).
- rms of the $n$th harmonic: $I_n = \dfrac{4I_d}{n\pi\sqrt2} = \dfrac{0.9I_d}{n}$, $n$ odd.
- Fundamental $I_1 = 0.9I_d$; distortion factor $= I_1/I_s = 0.9$.
- THD $= \sqrt{(I_s/I_1)^2 - 1} = \sqrt{1/0.81 - 1} = 48.4\,\%$.
- The fundamental is in phase with the voltage (displacement factor 1), so the input **pf $= 0.9$**.
- The two largest source-current components: **50 Hz and 150 Hz**.
```

```example Worked example 7: the equal-rms resistor
:::given
Bridge on 230 V, 50 Hz, feeding a constant 10 A load.
:::find
The resistor that would draw the same rms source current.
:::idea A constant load makes a square current at the source. Its rms is just its height.
:::step Square-wave source current: rms
$10$ A
:::step With a resistor the source current is a sine of rms $230/R$; set $230/R = 10$
$R = 23$ Ω
:::answer
**23 Ω.**
:::remember **Square: rms = I.**
```

## Source inductance: overlap
<!-- exam: gate -->

A real supply has some inductance $L_s$ (the transformer's leakage). The source current cannot jump from $-I_d$ to $+I_d$ in zero time. During the change, called **commutation**, all four diodes of the bridge conduct together for an angle $\mu$, the **overlap angle**. While all four conduct, the load is short-circuited, so the output voltage is zero.

**Finding $\mu$.** During the overlap the source is shorted through $L_s$, so $V_m\sin\theta = \omega L_s\,\dfrac{di_s}{d\theta}$. From the voltage zero ($\theta = 0$) to $\theta = \mu$, the source current changes by $2I_d$ (from $-I_d$ to $+I_d$):
$$\int_0^{\mu}V_m\sin\theta\,d\theta = \omega L_s\cdot2I_d \;\Rightarrow\; V_m(1-\cos\mu) = 2\omega L_sI_d$$

```formula
$$\cos\mu = 1 - \frac{2\omega L_sI_d}{V_m}$$
- Each diode conducts for $180° + \mu$.
- Output voltage lost: $V_m(1 - \cos\mu)/\pi = \dfrac{2\omega L_s}{\pi}I_d$, so $V_{dc} = \dfrac{2V_m}{\pi} - \dfrac{2\omega L_s}{\pi}I_d$.
```

```example Worked example 8: conduction angle of a bridge diode
:::given
Bridge on 220 V, 50 Hz, $L_s = 10$ mH, constant load current 14 A.
:::find
Conduction angle of D1.
:::idea The source inductance makes the current change over slowly. During this time both diodes conduct.
:::step $\omega L_s$ and $V_m$
$\omega L_s = 314.16\times0.01 = 3.1416$ Ω; $V_m = 220\sqrt2 = 311.13$ V
:::step $\cos\mu = 1 - 2\omega L_sI_d/V_m$
$1 - 2\times3.1416\times14/311.13 = 0.7173$, so $\mu = 44.17°$
:::step Conduction angle $= 180° + \mu$
$224.17°$
:::answer
**About 224.17°.**
:::remember **cos μ = 1 − 2ωL_sI/V_m; conducts 180° + μ.**
```

The same idea explains a half-wave rectifier with a freewheeling diode and a little source inductance: each hand-over between the main diode and the freewheeling diode takes an overlap, so **both** diodes conduct for more than 180°.

## Capacitor filter

A capacitor across the load charges up to the peak $V_m$ and then discharges slowly into the load until the next peak. The diodes conduct only in short pulses near each peak, so the diode current is large and peaky.

Between peaks (almost a full output period, $T = 1/2f$ for full-wave) the capacitor alone feeds the load current $I_{dc}$. It loses charge $I_{dc}T$, so its voltage falls by $\Delta V = I_{dc}T/C$.

```formula
Peak-to-peak ripple (full-wave): $$\Delta V \approx \frac{I_{dc}}{2fC} = \frac{V_m}{2fRC}$$
Half-wave: use $f$ instead of $2f$. Average output $\approx V_m - \Delta V/2$.
```

## R–L load and the freewheeling diode
<!-- exam: gate -->

With an R–L load on a half-wave rectifier, the inductor keeps the current flowing after $\omega t = \pi$, even though the supply has gone negative. The diode conducts until the current falls to zero at an **extinction angle** $\beta > \pi$. Between $\pi$ and $\beta$ the load voltage is negative, so the average output **falls**.

How far past $\pi$? It depends on $\omega L/R$. If $\omega L$ is tiny compared with $R$, the circuit is almost a resistor: $\beta \approx \pi$ and the peak current $\approx V_m/R$. Always compare $\omega L$ with $R$ first.

A **freewheeling diode** across the load fixes the negative part. When the supply goes negative, the freewheeling diode turns on and carries the inductor current, clamping the load voltage at zero. Result: higher average output voltage, smoother load current, and the main diode is relieved.

## Mercury arc rectifiers and arc-back
<!-- exam: apsc -->

Before silicon diodes, large rectifiers (railway traction, electrolysis) used the **mercury arc rectifier**: a tank with a pool of mercury as the cathode and graphite anodes. An arc in the mercury vapour conducts only from anode to cathode, so it acts like a diode.

```remember
**Arc-back** (backfire): a fault in the **mercury arc rectifier** in which the arc conducts in the **reverse** direction, from the cathode to an anode. It short-circuits the supply. It is the mercury arc rectifier's version of a diode breaking down.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

```remember
- Half-wave: $V_{dc} = V_m/\pi$, $V_{rms} = V_m/2$, PIV $V_m$, ripple frequency $f$, efficiency 40.5 %, ripple factor 1.21.
- Full-wave: $V_{dc} = 2V_m/\pi$, $V_{rms} = V_m/\sqrt2$, ripple frequency $2f$, efficiency 81 %, ripple factor 0.48, FF 1.11.
- PIV: centre-tap $2V_m$, bridge $V_m$. With a diode drop, the supply peak = load peak + 0.7 V.
- Highly inductive load on a bridge: the supply current is a **square wave**.
- Arc-back happens in mercury arc rectifiers.
```

### What GATE asks
<!-- exam: gate -->

```remember
- Power in a resistive load: use $V_{rms}$, not $V_{dc}$.
- Constant-current load: square source current, $I_s = I_d$, pf 0.9, largest harmonics 50 Hz and 150 Hz.
- Input pf of a half-wave rectifier with R: 0.707.
- Source inductance: $\cos\mu = 1 - 2\omega L_sI_d/V_m$; diodes conduct $180° + \mu$.
- Small $L$ in R–L: compare $\omega L$ with $R$ before using a big formula.
```
