## What we want to find

A sinusoidal voltage at frequency $f$ is applied to the primary. The core flux then goes up and down as a sine wave between $+\Phi_m$ and $-\Phi_m$. How big is the EMF this flux induces in a winding of $N$ turns? The answer, $E = 4.44\,f\,N\,\Phi_m$, is the most used formula in the whole of transformers.

We already know the idea from the topic *Induced EMF*: a coil turning in a field gave $E_m = N\Phi_m\omega$. A transformer is the same story with nothing turning: the coil stands still and the flux through it rises and falls by itself. Here we turn that idea into the transformer's own formula, and then use the formula backwards to learn something surprising: **the supply, not the load, decides the flux in the core.**

## Deriving the EMF equation

Let the flux be $\phi = \Phi_m \sin\omega t$, with $\omega = 2\pi f$.

```definition
- $\phi$ = the flux at any instant, in Wb; $\Phi_m$ = its **maximum** (peak) value.
- $f$ = supply frequency in Hz; $\omega = 2\pi f$ = angular frequency in rad/s.
- $N$ = number of turns of the winding.
- **rms** (root mean square) value of an alternating quantity: the steady (DC) value that would give the same heating. For a sine wave, rms = peak ÷ $\sqrt2$ = 0.707 × peak. Voltmeters and nameplates give rms values.
```

By Faraday's law, the size of the induced EMF is $e = N\dfrac{d\phi}{dt}$. Take it one step at a time:

1. $\dfrac{d\phi}{dt} = \dfrac{d}{dt}(\Phi_m \sin\omega t) = \Phi_m\,\omega\cos\omega t$
2. $e = N\,\Phi_m\,\omega\cos\omega t$
3. The largest value of $\cos\omega t$ is 1, so the **peak EMF** is $E_m = N\,\Phi_m\,\omega = 2\pi f\,N\,\Phi_m$.
4. For a sine wave, rms = peak ÷ $\sqrt2$, so $E = \dfrac{2\pi f N \Phi_m}{\sqrt2}$.
5. Simplify the number: $\dfrac{2\pi}{\sqrt2} = \sqrt2\,\pi = 1.4142 \times 3.1416 = 4.443$.

Step 1 in plain words: a sine wave is steepest where it crosses zero and flat at its peaks. Its slope is therefore largest at the zeros and zero at the peaks, which is exactly what a cosine does. The factor $\omega$ appears because a faster wave climbs the same height in less time: double the frequency, double the slope.

```formula
$$\fx{E = 4.44\,f\,N\,\Phi_m = 4.44\,f\,N\,B_m\,A}$$

- $E$ = **rms** EMF (volt); $\Phi_m$ = **peak** flux (Wb); $B_m$ = peak flux density (T); $A$ = net core area (m²).
- For the two windings: $E_1 = 4.44 f N_1 \Phi_m$ and $E_2 = 4.44 f N_2 \Phi_m$.
- **EMF per turn** $= E/N = 4.44\,f\,\Phi_m$ is the **same in both windings**.
- Since $\cos$ is a sine shifted by 90°, the induced EMF is **90° out of phase with the flux** (the flux lags the applied voltage by 90°).
```

```watchout
The formula mixes an **rms** EMF with a **peak** flux. Putting in an rms flux, or reading the answer as a peak EMF, gives an answer wrong by a factor of $\sqrt2$. Also use the **net** iron area: the stacking of insulated laminations means the iron fills only about 90 % of the gross area.
```

```remember
**Where the 4.44 comes from, another way:** in each half cycle the flux changes from $-\Phi_m$ to $+\Phi_m$, a change of $2\Phi_m$, in a time of $\dfrac{1}{2f}$. So the average EMF $= N \times 2\Phi_m \div \dfrac{1}{2f} = 4 f N \Phi_m$. For a sine wave, rms = 1.11 × average (form factor 1.11), and $4 \times 1.11 = 4.44$.
```

![Average and rms EMF over half a cycle: the flux changes by 2Φm in time 1/2f](fig:em1-avg-emf)

(The **form factor** of a wave is its rms value divided by its average value over a half cycle. For a sine wave it is $0.707 \div 0.637 = 1.11$.)

```example Worked example 1: EMF from the flux
A sinusoidal flux of peak value $\given{0.02\ \text{Wb}}$ links a winding of $\given{100}$ turns at $\given{50\ \text{Hz}}$. Find the rms EMF.
:::given $\Phi_m = 0.02\ \text{Wb}$, $N = 100$, $f = 50\ \text{Hz}$
:::find rms EMF $E$
:::idea A flux swinging f times a second through N turns makes a voltage. 4.44 collects the 2π of the swing and the √2 of the rms.
:::step Use $\fx{E = 4.44 f N \Phi_m}$. First multiply 4.44 by f.
$4.44 \times 50 = 222$
:::step Multiply by N.
$222 \times 100 = 22\,200$
:::step Multiply by the flux.
$22\,200 \times 0.02 = 444$
:::answer $\ans{E = 444\ \text{V}}$
**Without a calculator:** $4.44 \times 50 \times 100 \times 0.02 = 4.44 \times 100 = 444$ (because $50 \times 0.02 = 1$).
:::more **Where 4.44 comes from:** in a quarter cycle the flux grows from 0 to $\Phi_m$: average $4f\Phi_m$ per turn. Sine: rms = 1.11 × average: $4\times1.11 = 4.44$. Or: peak $2\pi f\Phi_m$, ÷ √2 = 4.44 ✓.

**Wrong turns**
- Flux given as rms: multiply by √2 first.
- Forgetting N or f.

**Volts per turn:** 4.44 V: so a second winding with 27 turns gives 120 V.

**Two families of questions:** (1) Φ given, E asked: this one. (2) E given, Φ asked: the usual case in life: the mains fixes E, and the flux must follow. If the voltage is fixed, more turns mean **less** flux.

**Change one thing:** 400 Hz: 3550 V with the same iron: or for 444 V one eighth of the flux: small transformers in aeroplanes.
:::remember **E = 4.44 f N Φ_m.**
```

```example Worked example 2: number of turns for a design
A $\given{2200/220\ \text{V}}$, $\given{50\ \text{Hz}}$ transformer has a net core area of $\given{250\ \text{cm}^2}$ and is to work at a peak flux density of $\given{1.2\ \text{T}}$. Find the turns on each winding.
:::given $V_1 = 2200\ \text{V}$, $V_2 = 220\ \text{V}$, $f = 50\ \text{Hz}$, $A = 250\ \text{cm}^2$, $B_m = 1.2\ \text{T}$
:::find $N_1$ and $N_2$
:::idea First the flux the iron can bear, then what one turn gives, then count turns.
:::step Peak flux. $\fx{\Phi_m = B_m A}$
$A = 250 \times 10^{-4} = 0.025\ \text{m}^2$
$\Phi_m = 1.2 \times 0.025 = 0.03\ \text{Wb}$
:::step EMF per turn. $\fx{4.44 f \Phi_m}$
$4.44 \times 50 = 222$
$222 \times 0.03 = 6.66\ \text{V per turn}$
:::step Primary turns: total EMF ÷ EMF per turn.
$N_1 = 2200 \div 6.66$
$6.66 \times 330 = 2197.8$
$N_1 \approx 330$
:::step Secondary turns.
$N_2 = 220 \div 6.66 \approx 33$
:::answer $\ans{N_1 \approx 330,\ N_2 \approx 33}$
**Sense check:** $330 \div 33 = 10 = 2200 \div 220$. ✓
:::more **Three questions, always in this order:** How much flux can the iron carry? What does one turn give? How many turns?

**Wrong turns**
- 1.2 T × 250 = 300 Wb: cm².
- Rounding the **secondary** first and then multiplying by 10: 33 → 330 ✓ here; in general one rounds the winding with fewer turns and then takes the other from it, to keep the ratio.

**What if one wants less copper?** Larger core: more volts per turn, fewer turns. More iron, less copper: the designer balances the prices of both.

**Quick check:** at 50 Hz and 1.2 T each cm² gives 0.0266 V per turn: 250 cm²: 6.66 ✓.

**Wire:** for 22 kVA: 10 A and 100 A: with 2.5 A/mm²: 4 and 40 mm².
:::remember **B·A → volts per turn → N.**
```

```example Peak flux density from the nameplate
A $\given{230\ \text{V}}$, $\given{50\ \text{Hz}}$ winding has $\given{300}$ turns on a core of net area $\given{30\ \text{cm}^2}$. Find the peak flux and the peak flux density.
:::given $E = 230\ \text{V}$, $f = 50\ \text{Hz}$, $N = 300$, $A = 30\ \text{cm}^2$
:::find $\Phi_m$ and $B_m$
:::idea The nameplate voltage fixes the flux, whatever the load. So turn the equation round.
:::step Turn the formula round. $\fx{\Phi_m = E \div (4.44 f N)}$
$4.44 \times 50 = 222$
$222 \times 300 = 66\,600$
$\Phi_m = 230 \div 66\,600 = 3.45 \times 10^{-3}\ \text{Wb}$
:::step Area in m².
$A = 30 \times 10^{-4} = 3 \times 10^{-3}\ \text{m}^2$
:::step $\fx{B_m = \Phi_m \div A}$
$B_m = 3.45 \times 10^{-3} \div (3 \times 10^{-3}) = 1.15\ \text{T}$
:::answer $\ans{\Phi_m \approx 3.45\ \text{mWb};\ B_m \approx 1.15\ \text{T}}$
**Sense check:** 1.15 T sits just below the knee of silicon steel, where designers like to work. ✓
:::more **Does the load change it?** No: from no load to full load the flux stays nearly the same (within 2%). The question often adds "at full load" just to confuse.

**Wrong turns**
- Turns of the wrong winding: E and N must belong together.
- $\sqrt2$ once more: 4.44 already contains it.

**In short:** $B_m = \dfrac{E}{4.44fNA}$. Here the four things that a designer can change: more turns, more area, more frequency, less voltage: all make B smaller.

**Change one thing:** put this 230 V winding on 260 V: 1.3 T: possible. On 60 Hz: 0.96 T: safe. On 40 Hz: 1.44 T: just at the knee: the no-load current rises much. So a 60 Hz device on 50 Hz is the dangerous direction.
:::remember **Φ = E/(4.44 f N).**
```

## The core flux is set by the supply, not by the load

Turn the EMF equation round: $\Phi_m = \dfrac{E_1}{4.44\,f\,N_1}$. In a practical transformer the applied voltage $V_1$ is almost equal to $E_1$ (the drop in the winding is small). So

$$\Phi_m \approx \dfrac{V_1}{4.44\,f\,N_1}, \qquad B_m \propto \dfrac{V}{f}$$

Why must $E_1$ be almost equal to $V_1$? Think of the primary as a coil connected straight across the supply. By Kirchhoff's voltage law, the supply voltage must be balanced by the voltages in the coil: the tiny drop in its resistance and the EMF of self-induction. With a small resistance, almost all of $V_1$ has to be balanced by $E_1$. The coil therefore draws **just enough** current to set up the flux whose EMF balances the supply, no more and no less. It is like a self-adjusting valve.

```remember
- With $V_1$ and $f$ fixed, the core flux is **almost constant from no load to full load**. (It falls very slightly with load, because a little more of $V_1$ is used up in the primary's resistance and leakage reactance.) This is why the core loss of a transformer is a **constant loss**.
- **Raise the voltage** at the same frequency: $B_m$ rises; the core goes towards saturation and the magnetising current rises sharply.
- **Lower the frequency** at the same voltage: $B_m$ **rises** in proportion. A 50 Hz transformer on 40 Hz at full voltage runs at 25 % more flux density.
- To use a transformer at another frequency **without changing its flux**, change the voltage in the **same ratio** as the frequency (keep V/f constant). For instance, a winding rated 230 V at 50 Hz should get 115 V at 25 Hz.
```

```example New flux density when V and f change
A $\given{400\ \text{V}}$, $\given{50\ \text{Hz}}$ transformer works at $B_m = \given{1.3\ \text{T}}$. Find $B_m$ when it is fed at (a) $\given{440\ \text{V}}$, $\given{50\ \text{Hz}}$ and (b) $\given{200\ \text{V}}$, $\given{25\ \text{Hz}}$.
:::given rated $400\ \text{V}$, $50\ \text{Hz}$, $1.3\ \text{T}$; (a) $440\ \text{V}$, $50\ \text{Hz}$; (b) $200\ \text{V}$, $25\ \text{Hz}$
:::find the new $B_m$ in each case
:::idea The flux must make the voltage. More volts need more flux, fewer cycles too. So only V/f counts.
:::step Rated V/f.
$400 \div 50 = 8\ \text{V/Hz}$
:::step (a) New V/f.
$440 \div 50 = 8.8\ \text{V/Hz}$
:::step (a) B goes in the same ratio. $\fx{B_{new} = B_{old} \times (V/f)_{new} \div (V/f)_{old}}$
$B = 1.3 \times 8.8 \div 8 = 1.3 \times 1.1 = 1.43\ \text{T}$
:::step (b) New V/f.
$200 \div 25 = 8\ \text{V/Hz}$, the same as rated
$B = 1.3\ \text{T}$
:::answer $\ans{(a)\ 1.43\ \text{T};\ (b)\ 1.3\ \text{T}\ (\text{unchanged})}$
**Sense check:** 10 % over-voltage pushes the core 10 % harder, past the knee, so the magnetising current will rise much more than 10 %. Halving both V and f leaves the flux alone. ✓
:::more **V per Hz is the "filling" of the iron.** Think of water in a bucket: the voltage is the flow, half a cycle the time: level = flow × time. Lower frequency: longer time: fuller.

**Wrong turns**
- (b) half the voltage, so half the flux: 0.65 T: forgot f.
- (b) half the frequency, so double: 2.6 T: forgot V.

**Three rules from it**
- drives: keep V/f constant: the motor keeps its flux and its torque
- "over-fluxing" relay of a generator transformer: measures V/f, trips above about 1.1 to 1.2
- a 60 Hz transformer on 50 Hz: only up to 83% voltage

**The other direction:** 400 V, 60 Hz: 6.67: 1.08 T: less filling, less core loss: harmless.
:::remember **B ∝ V/f.**
```

## When the flux is not a sine wave

Faraday's law works for any shape: **the EMF at each instant is N × (slope of the flux curve at that instant)**.

![A trapezoidal flux and the EMF it induces: N times the slope at each moment](fig:em1-trapezoid)

```remember
- Flux rising in a straight line: constant positive EMF.
- Flux flat (constant): **zero** EMF.
- Flux falling in a straight line: constant negative EMF.
- So a **triangular** flux wave gives a **square** EMF wave, and a **trapezoidal** flux wave gives rectangular pulses of EMF with gaps of zero where the flux is flat.

**Turned round:** the flux is the area under the voltage curve, divided by N. A square voltage gives a triangular flux.
```

```example Worked example 3: EMF from a trapezoidal flux
The flux in a core rises in a straight line from $\given{0}$ to $\given{0.01\ \text{Wb}}$ in $\given{2\ \text{ms}}$, stays at 0.01 Wb for 2 ms, then falls to 0 in 2 ms. A winding of $\given{50}$ turns is on the core. Find the EMF in each part.
:::given $N = 50$; rise 0.01 Wb in 2 ms; flat 2 ms; fall 0.01 Wb in 2 ms
:::find the EMF in each of the three parts
:::idea The voltage is the slope of the flux. Straight up: steady plus. Flat: nothing. Straight down: steady minus.
:::step Rising part: slope of the flux.
$\Delta\phi \div \Delta t = 0.01 \div 0.002 = 5\ \text{Wb/s}$
$e = N \times 5 = 50 \times 5 = 250\ \text{V}$
:::step Flat part: the flux does not change.
$\Delta\phi = 0$, so $e = 0$
:::step Falling part: same size of slope, opposite sign.
$\Delta\phi \div \Delta t = -0.01 \div 0.002 = -5\ \text{Wb/s}$
$e = 50 \times (-5) = -250\ \text{V}$
:::answer $\ans{+250\ \text{V},\ 0,\ -250\ \text{V}}$: rectangular pulses with a gap.
:::more **Draw slope by slope:** flux: a trapezium. Voltage: a block up, a pause, a block down. If the flux were a triangle (no flat part): a square wave without pause.

**Wrong turns**
- Voltage follows the flux: a trapezium: wrong.
- 0 V in the flat part "since there is no flux": there is a lot of it, but it does not change.

**Areas:** +250 V × 2 ms = 0.5 V·s; −0.5: sum zero ✓: over a full cycle the voltage area must vanish, or the flux would not come back.

**Its rms:** 250 V during 4 of 6 ms: $250\sqrt{\frac46} = 204$ V. So 4.44 does **not** hold here: it is only for sines.

**Where you meet it:** full-bridge converters: just this voltage with pauses.
:::remember **e = N · slope.**
```

```example Peak flux from a square-wave voltage
An inverter applies a square wave of $\given{\pm 100\ \text{V}}$ at $\given{50\ \text{Hz}}$ to a winding of $\given{200}$ turns. Find the peak flux. Compare with a sine wave of the same rms value (100 V).
:::given square wave $\pm 100\ \text{V}$, $f = 50\ \text{Hz}$, $N = 200$
:::find $\Phi_m$ for the square wave and for a 100 V rms sine wave
:::idea With a square wave the voltage pushes with full force the whole half cycle, so the flux gets a little higher than with a sine of the same rms.
:::step Each half cycle lasts $1/(2f)$.
$1 \div 100 = 0.01\ \text{s}$
:::step In a half cycle the flux climbs from $-\Phi_m$ to $+\Phi_m$, and the change is (voltage × time) ÷ N.
$2\Phi_m = 100 \times 0.01 \div 200 = 0.005\ \text{Wb}$
$\Phi_m = 0.0025\ \text{Wb} = 2.5\ \text{mWb}$
:::step Sine wave of 100 V rms. $\fx{\Phi_m = E \div (4.44 f N)}$
$4.44 \times 50 \times 200 = 44\,400$
$\Phi_m = 100 \div 44\,400 = 2.25\ \text{mWb}$
:::answer $\ans{2.5\ \text{mWb (square)};\ 2.25\ \text{mWb (sine)}}$
**Why different?** A square wave's rms and average are equal (form factor 1), so its "4.44" becomes 4. Same rms, 11 % more flux. ✓
:::more **Volt-seconds:** half a cycle: 100 V × 10 ms = 1 V·s; in 200 turns: 5 mWb: from −2.5 to +2.5 ✓.

**Wrong turns**
- 5 mWb as peak: that is peak to peak.
- Time 20 ms.

**Compare the average voltages:** what fills the iron is the **average** of the half cycle, not the rms. Square: 100. Sine of 100 V rms: 90. Ratio 1.11 ✓: the form factor.

**What follows:** a transformer behind a cheap square-wave inverter gets 11% more flux than on the mains at the same rms: if it already works near the knee, it hums and gets warm.

**The other extreme:** a peaky voltage with the same rms has a smaller average: less flux: less hysteresis loss.
:::remember **Φ_m = V/(4fN), against 4.44.**
```

## Why the magnetising current is not a sine wave

Because the applied voltage is a sine wave, the flux **must** also be a sine wave (Faraday's law fixes the flux from the voltage). But the iron's B-H curve is not straight: near the peaks of the flux the iron saturates, and much **more** current is needed for the last bit of flux.

So to make a sinusoidal flux, the coil must draw a current that is **peaky**: flat near zero and sharp near the peaks. Such a wave is a sine wave plus extra sine waves of 3, 5, 7… times the frequency (harmonics).

![Building the magnetising current point by point from the flux wave and the B-H curve](fig:em1-mag-current)

The picture shows how the current is found. Take a moment in time, read the flux off the sine wave, go across to the magnetisation curve to find the current that this flux needs, and plot that current at the same moment. Repeat for many moments. Where the flux is small the curve is steep, so a little current does; near the peaks the curve is flat, so the current shoots up.

Why the **third** harmonic? The peaky wave is the same shape on its positive and negative halves (the iron does not care about direction), so it can contain only odd harmonics (3rd, 5th, 7th…). The third is the biggest of these.

```remember
- The magnetising current of an iron-cored transformer is **non-sinusoidal**; its main harmonic is the **third** (it is "rich in third harmonic"). The more the iron is saturated, the more distorted the current.
- Hysteresis also tilts the current wave a little, and adds a small in-phase part that supplies the core loss.
- With an **air core** (straight-line B-H, no saturation, no hysteresis), the magnetising current is a **pure sine wave**, in step with the flux.
- When a saturated transformer feeds a resistive load from a sinusoidal supply: the flux, the induced voltages and the load current all stay sinusoidal. Only the current drawn **from the source** (load current + magnetising current) is distorted.
```

## Inrush current when switching on

The flux is the area under the voltage wave. In steady running the flux lags the voltage by 90°: when the voltage passes through zero, the flux is at its peak $\pm\Phi_m$.

- **Switched on at a voltage zero:** the flux has to start from zero (there is no flux yet in the core), but the voltage area over the next half cycle builds up $2\Phi_m$. The flux therefore swings up to about **$2\Phi_m$** (more, if residual flux adds to it). The core saturates hard and the transformer draws a huge current, many times rated current, for a few cycles. This is the **inrush current**.
- **Switched on at a voltage peak:** at that instant the steady flux should be zero, which is exactly where it starts. So the flux follows its normal path from the first moment: **no inrush**.

![Switching on at a voltage zero (red) and at a voltage peak (blue)](fig:em1-inrush)

Why does the offset die away? The winding resistance slowly eats the extra flux, over some cycles (tenths of a second in small units, seconds in big ones). Meanwhile the huge current can fool the protection into thinking there is a fault, which is why differential relays are made to ignore currents rich in second harmonic, the fingerprint of inrush.

So inrush is **least** when the transformer is switched on at the **peak** of the voltage, and worst at a voltage zero. It comes from the non-linear (saturating) magnetising inductance.

```example Worst-case flux at switch-on
A transformer runs normally with a peak flux of $\given{2\ \text{mWb}}$, which is a flux density of $\given{1.4\ \text{T}}$. It is left with a residual flux of $\given{0.6\ \text{mWb}}$ in the same direction as the first half cycle of flux. Find the worst peak flux and flux density at switch-on.
:::given steady $\Phi_m = 2\ \text{mWb}$ ($1.4\ \text{T}$); residual $0.6\ \text{mWb}$, same direction
:::find worst-case peak flux and $B$
:::idea Switched on at a voltage zero, the flux wants to climb twice its usual height, and what was left in the iron comes on top.
:::step Worst case: switched on at a voltage zero, so the flux swing in the first half cycle is $2\Phi_m$.
$2 \times 2 = 4\ \text{mWb}$
:::step The swing starts from the residual flux, not from zero.
$4 + 0.6 = 4.6\ \text{mWb}$
:::step Flux density goes in the same ratio.
$4.6 \div 2 = 2.3$
$B = 1.4 \times 2.3 = 3.22\ \text{T}$ (if the iron could carry it)
:::answer $\ans{\text{about}\ 4.6\ \text{mWb},\ \text{i.e.}\ 2.3\ \text{times normal}}$
**Sense check:** steel saturates near 2 T, so the core cannot reach 3.2 T; the extra flux has to be forced through like air, and the current shoots up to many times its rated value. ✓
:::more **Why double?** In normal work the flux swings from −1 to +1: a way of 2. At switching on it starts at 0 (not at −1) and still has to go the same way of 2: so up to 2. And if it starts at +0.3: 2.3 ✓.

**Wrong turns**
- $2 + 0.6 = 2.6$: single instead of double.
- "Every time": only if one switches at the zero of the voltage; at the **peak** there is no shift at all. It is a matter of luck.

**What does one see?** A current of 5 to 10 times the rated one, only on the primary, with one-sided peaks, dying away in some cycles or seconds.

**The relay's problem:** it looks like a fault inside. But it contains much **second harmonic** (from the one-sided form): the relay looks for this and waits.
:::remember **Worst: 2Φ_m + Φ_r → saturation, inrush.**
```

## Summary of this topic

- $E = 4.44 f N \Phi_m = 4.44 f N B_m A$ (rms EMF, peak flux); EMF per turn is the same in both windings; EMF is 90° from the flux.
- 4.44 = $\sqrt2\pi$ = 4 × form factor 1.11.
- Core flux $\Phi_m \approx V/(4.44 f N)$: fixed by the supply, nearly the same at all loads; $B_m$ is proportional to $V/f$.
- Keep V/f constant to keep the flux constant at another frequency.
- For any flux wave, EMF = N × slope. Triangle flux → square EMF; a square voltage gives a triangular flux.
- Magnetising current of an iron core: peaky, rich in 3rd harmonic; of an air core: sinusoidal.
- Inrush is least when switched on at a voltage peak and worst at a voltage zero (flux can reach about $2\Phi_m$ plus the residual flux).

## How the exam asks it

```remember
$E = 4.44fN\Phi_m$ and $B_m \propto V/f$. Change $V$ or $f$, find the new flux first, then the losses.
```

**Typical GATE-style question:** *"A 50 Hz transformer is used on 60 Hz at the same voltage. The core flux…"* **Falls to 5/6 of its value** ($B_m \propto V/f$).
