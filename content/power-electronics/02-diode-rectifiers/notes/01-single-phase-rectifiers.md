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
:::more **A gate that must hold back the highest flood:** its height is chosen for the peak, not for the average.

**Wrong turns**
- 48 V: diode drop forgotten.
- 97.4 V: factor 2 belongs to the centre tap **or** to a capacitor filter.
- Load resistor in the reverse half: no current, no drop: all on the diode.

**With a capacitor across the load** the output stays near +V_m while the supply goes to −V_m: PIV = 2V_m = 96 V: the most frequent trap in this question.

**Choosing the diode:** 48.7 V × 1.5 to 2 as reserve for mains peaks: 100 V type.

**Other numbers of this circuit:** dc current 40/π = 12.7 mA; supply rms 34.4 V.

**With a bridge:** drop of two diodes: V_m = 49.4 V, PIV = V_m − 0.7 = 48.7 V: interesting: the other conducting diode takes 0.7 V off.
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
:::more **Count the hills between two church bells:** one per period.

**Wrong turns**
- 120: full wave.
- 50: Indian mains taken by habit.

**Table for 50 Hz**

| rectifier | pulses | ripple |
|---|---|---|
| half wave | 1 | 50 Hz |
| bridge, centre tap | 2 | 100 Hz |
| three-phase, 3 diodes | 3 | 150 Hz |
| three-phase bridge | 6 | 300 Hz |
| 12-pulse | 12 | 600 Hz |

**Why does it matter?** The higher, the smaller and quicker the hills: smaller coil and capacitor: L and C needed fall with the frequency.

**A fault finder's trick:** if the hum of an amplifier changes from 100 to 50 Hz, one diode of the bridge is broken: half wave only: heard or seen on the oscilloscope.

**On the ac side** the harmonics are p·k ± 1: bridge: 3, 5, 7; three-phase bridge: 5, 7, 11, 13.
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
:::more **A shop with full rent but open only half the day.**

**Wrong turns**
- pf = 1: "resistor".
- 0.5.
- rms of the half wave: 10/√2: this is the full sine; half wave: V_m/2R.
- $P = \dfrac{V_{dc}^2}{R}$ = 101 W.

**Split into two reasons:** the fundamental of the current is in phase: displacement factor 1. Distortion factor = I₁/I = 3.54/5 = 0.707 ✓: the whole loss comes from the shape. THD = √(1/0.707² − 1) = 100%.

**Short proof for all R:** P = I²R, S = V_rms·I: pf = IR/V_rms = V_o,rms/V_rms = (V_m/2)/(V_m/√2) ✓: for a resistor load always pf = output rms ÷ input rms: valid for ac choppers and phase control too: a strong shortcut.

**Bridge with R:** 1. With constant current: 0.9.

**DC in the mains current:** 3.18 A: saturates the transformer: the reason why half wave is used only for small things.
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
:::more **Level the hills into the valleys:** what height remains?

**Wrong turns**
- 230 V: rms.
- 102.5: half wave.
- 322/√2 × 2/π.

**Two versions:** 2V_m/π = 0.637V_m = 0.9V_rms: 0.9 × 228 = 205 ✓.

**With diode drops:** two in series: 205 − 1.4 = 203.6 V. For a 5 V supply these 1.4 V matter much, here not.

**With a large capacitor:** near V_m = 322 V (minus ripple): the average depends on the filter: "capacitor-filtered bridge on 230 V: 325 V": inside every phone charger.

**With a large coil:** 205 V, the same as with R: the coil takes no average voltage.

**Ripple factor** without filter: √((π²/8) − 1) = 0.483. Half wave: 1.21.

**Form factor:** 1.11: well known from moving-coil meters: such a meter reads the average, but its scale shows 1.11 times.
:::remember **2V_m/π = 0.9V_rms. Half wave: half of it.**
```

<!-- paper: 2022 -->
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
:::more **An iron gets equally hot, whether the current runs to and fro or always one way.**

**Wrong turns**
- 648 W.
- 200²/(2 × 50): that is half wave: 400 W.
- V_m²/R = 1600.

**When is V_dc·I_dc right?** With a battery as load, or constant current through a big coil: then the power is average voltage × that current: 180 × I. Look at the load first.

**The rest 152 W** come from the ripple: rms of the ripple 87 V: 87²/50 = 152 ✓: 180² + 87² = 200².

**Rectification efficiency** = 648/800 = 81%: this is what is meant by "rectifier efficiency 81.2%" (half wave 40.6%): not a loss in the diodes!

**With the pf rule of example 3:** output rms = input rms: pf = 1 ✓.

**With 0.7 V diodes:** about 2 × 0.7 × average current 3.6 A = 5 W heat in the bridge: needs a small heat sink.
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
:::more **A man between two giants on a seesaw:** one end up, the other down: he feels both.

**Wrong turns**
- 70.7: one half only.
- 230√2.
- 100: rms.

**By steps:** diode 1 conducts: the output = +V_m; the other end = −V_m; so across diode 2: 2V_m ✓.

**Compare for the same dc voltage** (45 V here):

| | centre tap | bridge |
|---|---|---|
| diodes | 2 | 4 |
| PIV | 141 V | 70.7 V |
| drops in series | 1 | 2 |
| transformer | larger, with tap | normal |

**So:** low voltage and high current (5 V, 100 A): centre tap, as only one drop; high voltage: bridge.

**Transformer rating:** each half carries current only half the time: utilisation factor 0.693 mean against 0.812 for the bridge.

**With thyristors** the same: 2V_m also in the forward direction.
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
:::more **Two shops with the same truck traffic but different goods:** the lines get equally hot.

**Wrong turns**
- 230√2/10 or 0.9 × 230/10 = 20.7: that gives the same **power**: another question!
- Peak compared with rms.

**The same power:** bridge: 207 × 10 = 2070 W; resistor 23 Ω: 2300 W: so for the same line current the rectifier brings 10% less: pf = 0.9 ✓.

**Square wave in numbers:** rms 10, fundamental $\dfrac{4\times10}{\pi\sqrt2} = 9$ A, THD = √(100 − 81)/9 = 48.4%; third harmonic 3 A, fifth 1.8 A.

**What does the neighbour feel?** The harmonics make extra drops in the line and heat in transformers; the third ones add up in the neutral.

**Diode currents:** average 5 A, rms 7.07 A.

**Where does "constant current" come from?** A large L: ωL at 100 Hz much greater than R.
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
:::more **A relay race with a hand-over zone:** for some metres both hold the stick.

**Wrong turns**
- 180.
- $\dfrac{\omega L_sI}{V_m}$ without 2: that belongs to the half-wave or three-pulse type; in the bridge the source current goes from −I to +I: change 2I.
- 180° − μ.

**Loss of dc voltage:** during μ the output is zero: $V_{dc} = \dfrac{2V_m}{\pi} - \dfrac{2\omega L_sI}{\pi} = 198.1 - 28 = 170$ V. No heat: only volts are missing: like a resistance of 2ωL_s/π = 2 Ω (written also as 4fL_s).

**Longest hand-over:** bigger I: larger μ.

**Good side:** the edges of the source current become softer: less harmonics; bad: later current: displacement factor ≈ cos(μ/2) = 0.927.

**With thyristors:** cos α − cos(α + μ) = the same right side: with α = 0 this example ✓.

**μ in ms:** 44.17/18 = 2.45 ms.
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
