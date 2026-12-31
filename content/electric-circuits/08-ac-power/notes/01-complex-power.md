## The story of this chapter

Your electricity meter at home counts energy. A big factory's meter counts something more: it also checks how well the factory uses the current it draws, and fines it if it uses it badly. Why should a current that "does no work" cost anyone money? This chapter answers that, one step at a time.

In Chapter 6 (lesson 2) we had a first look at AC power and simply wrote down $P = VI\cos\phi$. Here we build everything from the ground up:

1. **One number for a wave that keeps changing.** An AC voltage goes up, down and through zero 50 times a second. What single number tells us how strong it is? (This is the **RMS value**.)
2. **Where the energy goes, moment by moment.** Some energy is used up in heat or work. Some only visits a coil or a capacitor and comes back. (This gives **real power** $P$ and **reactive power** $Q$.)
3. **One complex number that carries both.** (This is **complex power** $\mathbf S = \mathbf V\mathbf I^*$.)
4. **Using it.** Power factor, why a poor power factor is costly, how a capacitor fixes it, and how to get the most power out of a source.

Throughout the chapter we use these names:
- $v$, $i$ (small letters): the voltage and current **at one instant** (V, A). They change all the time.
- $V_m$, $I_m$: the **peak** (maximum) values. For the mains, $V_m \approx 325$ V.
- $V$, $I$ (capital, no subscript): the **RMS** values, defined in the next section. For the mains, $V = 230$ V.
- $\mathbf V$, $\mathbf I$ (bold): **phasors** with RMS length, as in Chapter 6. For example $\mathbf V = 230\angle0^\circ$ V.
- $\omega$: angular frequency in rad/s; $\omega = 2\pi f$, so 50 Hz gives $\omega = 314.16$ rad/s.

## RMS: the "heating value" of a wave

### Why we need a new kind of average

Take $v = V_m\sin\omega t$. Over one cycle it is positive for half the time and negative for the other half, by the same amount. So its plain average is **zero**. Yet a heater on AC gets hot. The plain average is clearly the wrong number to describe the strength of an AC voltage.

Why does the heater not care about the sign? The heat made in a resistor at any instant is $p = v^2/R$ (or $i^2R$). Squaring removes the sign: $(-200)^2 = (+200)^2$. Current pushed to the left heats the wire just as much as current pushed to the right, like friction in a pipe, which heats the pipe whichever way the water rubs past.

So we define the strength of a wave by what it does to a resistor.

![The equal-heating idea (left) and why the mean of v² is Vm²/2 for a sine wave (right)](fig:ec8-rms-sine)

**The equal-heating test.** Put an AC voltage $v$ across a resistor $R$. Put a steady DC voltage across an identical resistor. Adjust the DC until both resistors give out the same heat in the same time. That DC value is the **RMS value** of $v$.

Now turn the test into a formula.
1. AC: the power at each instant is $v^2/R$. The average power is the average of this: $\dfrac{\overline{v^2}}{R}$. (A bar on top means "average over one full period".)
2. DC: the power is $\dfrac{V_{dc}^2}{R}$.
3. Equal heating: $\dfrac{V_{dc}^2}{R} = \dfrac{\overline{v^2}}{R}$. Cancel $R$: $V_{dc}^2 = \overline{v^2}$.
4. Take the square root: $V_{dc} = \sqrt{\overline{v^2}}$.

Read the name backwards and it tells you the recipe: **square** the wave, take the **mean**, then the **root**. Root of the Mean of the Square.

```definition
The **RMS (root mean square) value** of a periodic voltage $v(t)$ with period $T$ (seconds) is the DC voltage that would heat the same resistor equally:
$$V = \sqrt{\frac1T\int_0^T v^2\,dt}$$
The same for current: $I = \sqrt{\overline{i^2}}$. Average power in a resistor is then $P = I^2R = V^2/R$, exactly as in DC.
Every AC meter, nameplate and mains rating (230 V, 5 A) gives the RMS value unless it says "peak".
```

### RMS of a sine wave

We need the mean of $v^2 = V_m^2\sin^2\omega t$. Use the identity $\sin^2x = \dfrac{1 - \cos 2x}{2}$:

$$v^2 = \frac{V_m^2}{2} - \frac{V_m^2}{2}\cos2\omega t$$

The first part is a constant. The second part is a cosine wave; over a full period it is positive as often as negative, so its mean is zero. So

$$\overline{v^2} = \frac{V_m^2}{2} \quad\Rightarrow\quad V = \sqrt{\frac{V_m^2}{2}} = \frac{V_m}{\sqrt2}$$

The picture above shows it without any algebra: the red $v^2$ curve swings between 0 and $V_m^2$, and its humps above the dashed line at $V_m^2/2$ exactly fill the dips below it. So its average is half way, $V_m^2/2$.

```formula
**Sine wave** (and a cosine, or a sine with any phase shift):
$$V = \frac{V_m}{\sqrt2} = 0.707\,V_m, \qquad V_m = \sqrt2\,V = 1.414\,V$$
```

```example Peak of the mains
:::given
House supply $\given{V = 230}$ V (RMS), 50 Hz.
:::find
$\find{V_m}$, and the instant voltage at $t = 2.5$ ms if $v = V_m\sin\omega t$.
:::idea The number on the socket is the heating value. The wave itself reaches √2 times as high.
:::step Peak $= \sqrt2\times$ RMS
$V_m = 1.414\times230 = 325.3$ V
:::step $\omega t$ at 2.5 ms, with $\omega = 314.16$
$314.16\times0.0025 = 0.785$ rad $= 45^\circ$
:::step $v = 325.3\times\sin45^\circ$
$325.3\times0.7071 = 230$ V
:::answer
$\ans{V_m \approx 325\text{ V}}$; at 45° the instant value happens to equal the RMS value, 230 V.
Sense check: an insulator on a 230 V circuit must stand 325 V, not 230 V, because it sees the peak twice in every cycle.
:::more **A person of "average mood" also has peaks.**

**Wrong turns**
- 230 taken as the peak: v = 163 V.
- 45° read, but the calculator in radian mode with 45: 0.85.
- 2.5 ms seen as a quarter period: that is 5 ms.

**Second way:** 2.5 ms is ⅛ of 20 ms: 360°/8 = 45° ✓ without ω.

**Why rms at 45°?** sin² is ½ there: the moment when the heating is just average.

**Line to line:** 400 V rms: peak 566 V. Peak to peak of 230 V: 650 V.

**Average over a half wave:** 0.9 × 230 = 207 V; over the whole period: 0.

**Where the peak counts:** insulation, diode ratings (PIV), the dc behind a rectifier with capacitor: 325 V in every phone charger. Where rms counts: heat, fuses, cable size.

**Change one thing:** v at 6 ms: 108°: 309 V. After 10 ms negative.
:::remember **At 45° the sine is just at its rms value.**
```

### RMS of other waves

For other shapes we do the same three steps. One idea saves a lot of work:

**The RMS value depends only on how long the wave spends at each level, not on the order.** The mean of $v^2$ is just "each value of $v^2$, weighted by how long it lasts". Shuffle the pieces of the wave in time and the mean does not change.

![RMS values of six common waveforms; the dashed purple line marks the RMS level](fig:ec8-rms-waves)

**Square wave** ($+V_m$ for half the period, $-V_m$ for the other half). $v^2 = V_m^2$ all the time, so the mean is $V_m^2$ and $V = V_m$. A square wave heats like a DC of the same height.

**Sawtooth** (rising steadily from $-V_m$ to $+V_m$, then dropping back). Over one period $T$ the voltage is $v = V_m\left(\dfrac{2t}{T} - 1\right)$. Put $x = \dfrac{2t}{T} - 1$; as $t$ goes from 0 to $T$, $x$ goes evenly from $-1$ to $+1$. So
$$\overline{v^2} = V_m^2\,\overline{x^2} = V_m^2\cdot\frac{1}{2}\int_{-1}^{1}x^2\,dx = V_m^2\cdot\frac12\cdot\frac{2}{3} = \frac{V_m^2}{3}$$
so $V = V_m/\sqrt3$.

**Triangle** ($-V_m$ up to $+V_m$ and back down again). It passes through every level between $-V_m$ and $+V_m$ evenly, just like the sawtooth, only in a different order. By the "order does not matter" idea, it has the same RMS: $V_m/\sqrt3$.

**Pulse train** ($V_m$ for a fraction $D$ of the period, zero for the rest; $D$ is called the **duty ratio**, for example 0.25). $v^2 = V_m^2$ for a fraction $D$ of the time and 0 otherwise, so the mean is $DV_m^2$ and $V = V_m\sqrt D$.

**Half-wave rectified sine** (the positive halves of a sine kept, the negative halves made zero). For half the period $v^2$ is exactly what it was for the full sine; for the other half it is zero. So the mean of $v^2$ halves: $\dfrac{V_m^2}{2}\cdot\dfrac12 = \dfrac{V_m^2}{4}$, and $V = V_m/2$.

**Full-wave rectified sine** (negative halves flipped up). Flipping the sign does not change $v^2$ at all, so the RMS is the same as the sine: $V_m/\sqrt2$.

```formula
| Wave (peak $V_m$) | RMS value | Average value | Form factor | Peak factor |
|---|---|---|---|---|
| Sine | $V_m/\sqrt2 = 0.707V_m$ | $2V_m/\pi = 0.637V_m$ | 1.11 | 1.414 |
| Square | $V_m$ | $V_m$ | 1 | 1 |
| Triangle or sawtooth | $V_m/\sqrt3 = 0.577V_m$ | $V_m/2$ | 1.155 | 1.732 |
| Half-wave rectified sine | $V_m/2$ | $V_m/\pi = 0.318V_m$ | 1.57 | 2 |
| Full-wave rectified sine | $V_m/\sqrt2$ | $2V_m/\pi$ | 1.11 | 1.414 |
| Pulse, duty $D$ (0 to $V_m$) | $V_m\sqrt D$ | $DV_m$ | $1/\sqrt D$ | $1/\sqrt D$ |

"Average" for a wave that is symmetric about zero means the average over a **half** cycle (the same as the average of the rectified wave).
```

### Average value, form factor and peak factor

The full-cycle average of a symmetric AC wave is zero, which tells us nothing. So for AC the **average value** means the average over one positive half cycle (the same as the average of the rectified wave). For a sine, using $\int_0^\pi\sin x\,dx = [-\cos x]_0^\pi = 1 - (-1) = 2$:

$$V_{av} = \frac{1}{\pi}\int_0^\pi V_m\sin x\,dx = \frac{2V_m}{\pi} = 0.637\,V_m$$

For the triangle, the voltage rises evenly from 0 to $V_m$ in a quarter period, so its average there is half way: $V_m/2$.

Two ratios describe the **shape** of a wave:

```definition
- **Form factor** $= \dfrac{\text{RMS value}}{\text{average value}}$. Sine: $\dfrac{0.707}{0.637} = 1.11$.
- **Peak factor** (crest factor) $= \dfrac{\text{peak value}}{\text{RMS value}}$. Sine: $\sqrt2 = 1.414$.
A flat wave (square) has both equal to 1. A peaky wave has larger values.
```

Why does anyone care? Cheap meters measure the **average** of the rectified wave and then multiply by 1.11 to show RMS. That is right only for a sine. Feed them a square wave and they read 11% high. The peak factor matters for insulation: a peaky wave stresses insulation more than its RMS suggests.

```example A triangular wave in a resistor
:::given
A triangular voltage with peak $\given{V_m = 12}$ V across $\given{R = 4\ \Omega}$.
:::find
$\find{V}$ (RMS), the average value, form factor, and the power.
:::idea rms: square, average, root. For a triangle this gives peak over √3, whatever its slope.
:::step RMS $= V_m/\sqrt3$, so first $V^2 = V_m^2/3$
$V^2 = 144/3 = 48$
:::step Root
$V = \sqrt{48} = 6.93$ V
:::step Average over a half cycle $= V_m/2$
$12/2 = 6$ V
:::step Form factor $= 6.93/6$
$1.155$
:::step Power $= V^2/R$ (use $V^2 = 48$ directly)
$48/4 = 12$ W
:::answer
$\ans{V = 6.93\text{ V},\ V_{av} = 6\text{ V},\ \text{FF} = 1.155,\ P = 12\text{ W}}$.
Sense check: 6.93 V lies between the average (6 V) and the peak (12 V), as an RMS value always does for such a wave ✓.
:::more **A tent, a dome and a box of the same height:** the tent holds least, the box most.

**Wrong turns**
- 12/√2 = 8.49: sine formula.
- 6²/4 = 9 W: the average used for power.
- Average over the full period = 0: form factor endless: for the symmetrical wave the half cycle is meant.

**Where does √3 come from?** The mean of x² from 0 to 1 is ⅓: ∫x²dx. The same ⅓ as for the sawtooth: the slope does not matter, only how evenly the values are visited ✓.

**Table**

| wave | rms | average | form factor | peak factor |
|---|---|---|---|---|
| sine | 0.707 | 0.637 | 1.11 | 1.414 |
| triangle | 0.577 | 0.5 | 1.155 | 1.732 |
| square | 1 | 1 | 1 | 1 |

**A rectifier meter** (scaled with 1.11 for sine) shows here 6.66 V instead of 6.93: 3.9% low. GATE likes exactly this link.

**Energy in 1 minute:** 720 J.
:::remember **Sine √2, triangle √3, square 1.**
```

```example A pulse
:::given
A voltage is $\given{10}$ V for 25% of each period and 0 V for the rest.
:::find
$\find{V}$ (RMS) and the average.
:::idea The heat comes only in a quarter of the time. So the mean of the square is a quarter, and its root a half.
:::step RMS $= V_m\sqrt D$
$10\times\sqrt{0.25} = 10\times0.5 = 5$ V
:::step Average $= DV_m$
$0.25\times10 = 2.5$ V
:::answer
$\ans{V = 5\text{ V},\ V_{av} = 2.5\text{ V}}$. The RMS is twice the average: short tall pulses heat far more than their average suggests.
:::more **A cook who works one hour in four, but at full fire.**

**Wrong turns**
- rms = 2.5 V: mean taken.
- 10/√2.
- rms = D · V.

**By heat:** in 1 Ω: 100 W for a quarter of the time: 25 W on average = 5²/1 ✓.

**Form factor** 2 = 1/√D. For D = 1%: rms = 0.1, mean 0.01: factor 10: short pulses heat wires strongly in relation to the useful dc: the problem of rectifiers with large capacitors.

**With a floor:** 10 V for 25% and 2 V for the rest: √(0.25 · 100 + 0.75 · 4) = √28 = 5.29 V: each part: value² × share of time, add, root. This "staircase" recipe solves all exam figures with steps.

**Ripple (ac part):** √(25 − 6.25) = 4.33 V.

**Where it is met:** choppers and PWM: output D·V_s, rms √D·V_s. The heater sees √D, the motor sees D.
:::remember **rms = V√D, mean = V·D.**
```

### RMS of a mixed wave: DC plus harmonics

Many real waves are a DC part plus sine waves of several frequencies, for example
$$v = V_0 + V_{1m}\sin\omega t + V_{3m}\sin(3\omega t + \alpha)$$
Here $V_0$ is the DC part; $V_{1m}$ and $V_{3m}$ are the peaks of the **fundamental** (frequency $\omega$) and the **third harmonic** (frequency $3\omega$).

Square it. We get the three squares plus "cross terms", each a product of two different parts:
$$v^2 = V_0^2 + V_{1m}^2\sin^2\omega t + V_{3m}^2\sin^2(3\omega t + \alpha) + (\text{cross terms})$$

Now average each piece:
- $V_0^2$ is constant: mean $V_0^2$.
- $V_{1m}^2\sin^2\omega t$: mean $V_{1m}^2/2$ (as for any sine). Likewise $V_{3m}^2/2$.
- Cross term DC × sine, like $2V_0V_{1m}\sin\omega t$: the mean of a sine is zero, so this is **zero**.
- Cross term sine × sine of **different** frequencies, like $2V_{1m}V_{3m}\sin\omega t\,\sin(3\omega t + \alpha)$: the product formula turns it into two cosines, at $2\omega$ and $4\omega$. Each averages to zero, so this is **zero** too.

So only the squares survive:
$$\overline{v^2} = V_0^2 + \frac{V_{1m}^2}{2} + \frac{V_{3m}^2}{2} = V_0^2 + V_1^2 + V_3^2$$
where $V_1 = V_{1m}/\sqrt2$ and $V_3 = V_{3m}/\sqrt2$ are the RMS values of the two sines. It is like Pythagoras: the parts add "at right angles".

```formula
**Mixed wave** (DC plus sines of different frequencies):
$$V = \sqrt{V_0^2 + V_1^2 + V_2^2 + V_3^2 + \cdots}\qquad(V_n = \text{RMS of the } n\text{th harmonic} = V_{nm}/\sqrt2)$$
**Power with harmonics:** only a voltage and a current of the **same** frequency make average power:
$$P = V_0I_0 + V_1I_1\cos\phi_1 + V_2I_2\cos\phi_2 + \cdots$$
```

The power rule comes from the same argument: in $p = vi$, every product of two different frequencies averages to zero, so only matching pairs remain, each giving $V_nI_n\cos\phi_n$ (derived in the next section).

```watchout
The Pythagoras rule is only for **different** frequencies. Two sines of the **same** frequency must be added as phasors first. $4\sin\omega t + 3\sin\omega t = 7\sin\omega t$, RMS $= 7/\sqrt2 = 4.95$, not $\sqrt{4^2/2 + 3^2/2} = 3.54$.
```

```example RMS of DC plus a sine
:::given
$\given{i = 3 + 4\sqrt2\sin\omega t}$ A flows in $\given{R = 2\ \Omega}$.
:::find
$\find{I}$ (RMS) and the power.
:::idea DC and sine heat independently of each other. So their squares add.
:::step DC part
$I_0 = 3$ A
:::step RMS of the sine part $= 4\sqrt2/\sqrt2$
$I_1 = 4$ A
:::step $I = \sqrt{I_0^2 + I_1^2}$
$\sqrt{9 + 16} = \sqrt{25} = 5$ A
:::step $P = I^2R$
$25\times2 = 50$ W
:::answer
$\ans{I = 5\text{ A},\ P = 50\text{ W}}$. Not $3 + 4 = 7$ A: the DC and the sine do not add directly.
:::more **East and north steps:** 3 and 4 give 5, not 7.

**Wrong turns**
- 3 + 4 = 7 A: 98 W.
- √(3² + 5.66²) = 6.4 A: peak left in.
- 3 + 5.66 = 8.66 A: the highest instant value: right for the insulation, not for heat.

**Why do they not mix?** In (3 + s)² the middle term 6s has the average zero ✓. The same for two sines of different frequency.

**When does it fail?** Two sines of the **same** frequency: add as phasors first, then square.

**Meters:** moving coil: 3 A (mean); moving iron or thermal: 5 A; rectifier type through a capacitor: 4 A. Three meters in series in one wire, three readings: a favourite GATE question.

**Power split:** dc 18 W, ac 32 W ✓ 50.

**Change one thing:** a further 5th harmonic of 2 A rms: √29 = 5.39 A.
:::remember **√(DC² + rms²).** Turn the peak into rms first.
```

```example Power when the current has a harmonic the voltage lacks
:::given
$\given{v = 10 + 20\sqrt2\sin\omega t}$ V and $\given{i = 2 + 4\sqrt2\sin(\omega t - 60^\circ) + 1.5\sin3\omega t}$ A.
:::find
$\find{P}$ (average power).
:::idea Only voltage and current of the **same** rhythm make power on average. A harmonic without a partner makes none.
:::step DC pair: $V_0I_0$
$10\times2 = 20$ W
:::step Fundamental pair: $V_1 = 20$ V, $I_1 = 4$ A, $\phi_1 = 0 - (-60^\circ)$
$\phi_1 = 60^\circ$
:::step $V_1I_1\cos\phi_1 = 20\times4\times\cos60^\circ$
$80\times0.5 = 40$ W
:::step Third harmonic: the voltage has none, so no matching pair
$0$ W
:::step Add
$20 + 40 + 0 = 60$ W
:::answer
$\ans{P = 60\text{ W}}$. The third-harmonic current adds heating in the wires (it raises the RMS current) but carries no average power from this source.
:::more **Dance partners:** only those of the same rhythm can dance together.

**Wrong turns**
- V_rms · I_rms: √500 · √(4 + 16 + 1.125) = 22.4 · 4.6 = 103 VA: that is S.
- 2 + 4√2 taken with peaks: 80 W for the ac part (needs ½).
- Third harmonic: 20 × 1.06.

**Power factor here:** 60/103 = 0.58, although cos 60° = 0.5 and dc is "1": with harmonics pf is always P/S, not a cosine.

**Why zero for different frequencies?** sin ωt · sin 3ωt is as often positive as negative over a period: area 0 ✓.

**Rectifier link:** clean mains voltage, dirty current: only the first harmonic of the current brings power: P = V · I₁ · cos φ₁: the most used line of the power electronics chapter.

**If the voltage had** a third harmonic of 2 V rms in phase: + 2 · 1.06 = 2.1 W more.
:::remember **Pair them: DC with DC, 1st with 1st.**
```

## Instantaneous power: what happens at every moment

Now let the load be anything: a motor, a lamp, a coil. Its voltage and current are both sine waves of the same frequency, but the current may be shifted in time:
$$v = V_m\cos(\omega t + \theta_v), \qquad i = I_m\cos(\omega t + \theta_i)$$
Here $\theta_v$ and $\theta_i$ are the phase angles of the voltage and the current. Define
$$\phi = \theta_v - \theta_i$$
the angle by which the voltage **leads** the current. For a coil-like (inductive) load $\phi$ is positive, for a capacitive load negative. It equals the angle of the load impedance $Z = R + jX$, so $\tan\phi = X/R$.

The power going into the load at each instant is $p = vi$. Use the product rule $\cos A\cos B = \tfrac12[\cos(A - B) + \cos(A + B)]$ with $A = \omega t + \theta_v$ and $B = \omega t + \theta_i$:
- $A - B = \theta_v - \theta_i = \phi$ (the $\omega t$ cancels),
- $A + B = 2\omega t + \theta_v + \theta_i$.

So
$$p(t) = \frac{V_mI_m}{2}\cos\phi + \frac{V_mI_m}{2}\cos(2\omega t + \theta_v + \theta_i)$$

Since $V_mI_m/2 = (\sqrt2V)(\sqrt2I)/2 = VI$, this is simply
$$p(t) = VI\cos\phi + VI\cos(2\omega t + \theta_v + \theta_i)$$

Two parts, each with a plain meaning:
1. **A constant**, $VI\cos\phi$. This does not change with time.
2. **A ripple** of size $VI$ that swings at **twice** the supply frequency. Why twice? In one cycle of $v$, both $v$ and $i$ flip sign. When both flip, their product does not, so $p$ repeats itself every half cycle. On 50 Hz mains the power throbs 100 times a second, which is why a filament lamp flickers (very slightly) at 100 Hz.

![Instantaneous power p = vi for a lagging load: a constant P with a ripple at double frequency](fig:ec8-inst-power)

Look at the purple curve. Most of the time $p$ is positive: energy flows from the source into the load (green). For short spells $p$ is **negative** (red): the load is pushing energy **back** to the source. The ripple has average zero, so over a full cycle only the constant part remains.

```formula
**Instantaneous power:** $\;p(t) = VI\cos\phi + VI\cos(2\omega t + \theta_v + \theta_i)$
**Average (real, active) power:**
$$P = VI\cos\phi = \frac{V_mI_m}{2}\cos\phi \qquad (\text{W}),\qquad \phi = \theta_v - \theta_i$$
$p$ swings between $P - VI$ and $P + VI$.
```

### Three simple loads

![Instantaneous power in a pure resistor, a pure inductor and a pure capacitor](fig:ec8-rlc-power)

- **Pure resistor:** $\phi = 0$, so $\cos\phi = 1$ and $p = VI(1 + \cos2\omega t)$. It dips to zero but **never** goes negative: energy only goes in. $P = VI = I^2R = V^2/R$.
- **Pure inductor:** the current lags by 90°, so $\phi = 90^\circ$ and $\cos\phi = 0$. Only the ripple is left: $P = 0$. The coil takes energy for a quarter cycle and gives all of it back in the next quarter.
- **Pure capacitor:** the current leads by 90°, $\phi = -90^\circ$, again $P = 0$. Same story, with the capacitor's electric field doing the storing.

```remember
- Only resistance takes **average** power. Ideal inductors and capacitors take **zero** average power.
- So in any load $Z = R + jX$: $\;P = I^2R$ (use the R part only, never $|Z|$).
- $P = VI\cos\phi$ uses RMS values; $P = \frac12V_mI_m\cos\phi$ uses peaks. The ½ is the most forgotten factor in this chapter.
```

```example Average power from time functions (AEGCL 2023)
:::given
$\given{v = 120\sin(314t + 45^\circ)}$ V, $\given{i = 10\sin(314t - 10^\circ)}$ A.
:::find
$\find{P}$, and the largest and smallest values of $p$.
:::idea The angle between them is all that matters. Power swings about its mean with the size ½VI(peak).
:::step Both are sines of the same frequency, so the angle between them is simply
$\phi = 45^\circ - (-10^\circ) = 55^\circ$
:::step $\fx{P = \tfrac12V_mI_m\cos\phi}$: first $\tfrac12V_mI_m$
$\tfrac12\times120\times10 = 600$
:::step $\cos55^\circ = 0.5736$
$P = 600\times0.5736 = 344$ W
:::step Ripple size $VI = \tfrac12V_mI_m$
$600$ W
:::step Largest $p = P + VI$
$344 + 600 = 944$ W
:::step Smallest $p = P - VI$
$344 - 600 = -256$ W
:::answer
$\ans{P = 344\text{ W}}$. For part of each cycle $p$ is negative (down to −256 W): the load sends energy back.
Sense check: forgetting the ½ gives 688 W, one of the wrong options.
:::more **A tide with a net flow:** in and out, but on the whole more in.

**Wrong turns**
- 35° (45 − 10): the minus sign lost: 491 W.
- 688 W: no ½.
- One a sine, one a cosine: convert first. Not here.

**Who lags?** Current −10°, voltage 45°: current is 55° behind: inductive.

**Q:** 600 · sin 55° = 491 VAR. (The wrong 35° gives just this number for P: a planted option.)

**How long is p negative?** For 55° of each 180°: 31% of the time.

**The rhythm of p:** 100 Hz, twice the mains: therefore a single-phase motor hums and shakes. In three phases the three ripples cancel: constant power: the reason for three-phase machines.

**The impedance:** 12 Ω at 55° = 6.88 + j9.83 Ω: P = ½ · 100 · 6.88 = 344 ✓ second way.
:::remember **φ = difference of the two angles.**
```

```example Power into an impedance (GATE 2012)
:::given
Current $\given{5\cos(100\pi t + 100)}$ A through $\given{Z = 4 - j3\ \Omega}$.
:::find
$\find{P}$.
:::idea Only the 4 Ω keeps energy. The −j3 borrows and gives back.
:::step RMS current $= 5/\sqrt2$, so $I^2$
$I^2 = 25/2 = 12.5$
:::step Only $R = 4\ \Omega$ takes average power: $\fx{P = I^2R}$
$12.5\times4 = 50$ W
:::step Second way: $|Z| = \sqrt{4^2 + 3^2}$
$5\ \Omega$
:::step Peak voltage $V_m = I_m|Z|$
$5\times5 = 25$ V
:::step $\cos\phi = R/|Z|$
$4/5 = 0.8$
:::step $P = \tfrac12\times25\times5\times0.8$
$62.5\times0.8 = 50$ W
:::answer
$\ans{P = 50\text{ W}}$. The phase "100" of the current does not matter.
Traps: $I^2|Z| = 62.5$ W uses the whole $Z$; $I_m^2R = 100$ W uses the peak.
:::more **The spring and the brake:** only the brake gets warm.

**Wrong turns**
- 62.5 W: |Z|.
- 100 W: peak².
- 12.5 W: ½ · 25 · (4 − 3).
- cos of 100: a decoy; it is even in radians, without a unit.

**Q:** −½ · 25 · 3 = −37.5 VAR (capacitive); S = 62.5 ✓ 3-4-5 triangle.

**From the voltage:** V_m = 25: P = ½ · 25² · 4/25 = 50 ✓: with V²: P = V²R/|Z|², not V²/R. This is the most common slip when voltage is given instead of current.

**What is −j3 at ω = 314?** C = 1061 µF.

**Change one thing:** −j3 replaced by +j3 or taken away while the current stays the same: P stays 50 W. If the **voltage** stays the same: 50 → 78 W when X is removed.

**Rule:** series circuit → use I²R; parallel circuit → V²/R.
:::remember **P = ½I_m²R.** The phase of the current does not matter.
```

## Reactive power: the energy that goes back and forth

The ripple in $p$ mixes two different things. Let us separate them. Take the current as the reference ($\theta_i = 0$), so $\theta_v = \phi$:
$$p = VI\cos\phi + VI\cos(2\omega t + \phi)$$
Open the second cosine with $\cos(a + b) = \cos a\cos b - \sin a\sin b$:
$$VI\cos(2\omega t + \phi) = VI\cos\phi\cos2\omega t - VI\sin\phi\sin2\omega t$$
Group the $\cos\phi$ terms together:

$$p(t) = \underbrace{VI\cos\phi\,(1 + \cos2\omega t)}_{\text{part 1}} \;-\; \underbrace{VI\sin\phi\,\sin2\omega t}_{\text{part 2}}$$

- **Part 1** is never negative (because $1 + \cos2\omega t \ge 0$). It is energy flowing **one way**, into the resistance, where it becomes heat or work. Its average is $VI\cos\phi = P$.
- **Part 2** is a pure swing with average zero. It is energy flowing **into** the coil (or capacitor) and **back out** again. It does no work, but it really flows in the wires. Its peak value is $VI\sin\phi$, and we give this peak a name: the **reactive power** $Q$.

**The water-tank picture.** A pump on the ground feeds a water wheel that grinds flour, and also a tank on the roof. The water sent to the wheel is used up doing work: that is $P$. The water sent up to the tank is not used: it fills the tank, then runs back down through the same pipe, then is pumped up again, over and over. The pump and the pipe are kept busy by this sloshing, yet no extra flour is ground. That sloshing water is $Q$. A coil is the tank: it stores energy in its magnetic field ($\tfrac12Li^2$) while the current rises and returns it while the current falls.

![Energy stored in a coil and the power going into it: the coil fills and empties twice per cycle](fig:ec8-slosh)

```definition
- **Real (active) power** $P = VI\cos\phi$, unit **watt (W)**: the average power, used up as heat or work.
- **Reactive power** $Q = VI\sin\phi$, unit **volt-ampere reactive (VAR)**: the peak of the energy swing into and out of the fields of L and C. Its average is zero.
- **Apparent power** $S = VI$, unit **volt-ampere (VA)**: just RMS voltage times RMS current.
Different units (W, VAR, VA) are used only to remind us which is which; all three are volts times amperes.
```

### Q of a coil and of a capacitor

- **Coil** ($X_L = \omega L$): the current lags by 90°, $\sin\phi = \sin90^\circ = 1$, so $Q = VI$. With $V = IX_L$: $\;Q_L = I^2X_L = V^2/X_L$, **positive**.
- **Capacitor** ($X_C = 1/\omega C$): the current leads, $\phi = -90^\circ$, $\sin\phi = -1$, so $Q_C = -I^2X_C = -V^2/X_C = -\omega CV^2$, **negative**.

Why opposite signs? Look at the dashed orange curve in the figure: when a coil and a capacitor share the same voltage, the capacitor gives energy out at exactly the moments the coil takes it in. So a coil and a capacitor side by side **swap energy with each other**, and the source only has to supply the difference. We say an inductor **absorbs** VARs and a capacitor **supplies** (generates) them. This one fact is the key to power factor correction, later in this lesson.

**How big is Q compared with the stored energy?** The average energy stored in a coil is $W_m = \overline{\tfrac12Li^2} = \tfrac12L\,\overline{i^2} = \tfrac12LI^2$ (RMS current). Then $Q_L = \omega LI^2 = 2\omega\cdot\tfrac12LI^2 = 2\omega W_m$. In the same way $Q_C = -2\omega W_e$, with $W_e = \tfrac12CV^2$ the average electric energy. For a whole circuit, add them up:

```formula
$$Q_L = I^2X_L = \frac{V^2}{X_L}\ (+),\qquad Q_C = -I^2X_C = -\frac{V^2}{X_C} = -\omega CV^2\ (-)$$
$$Q = 2\omega(W_m - W_e)\qquad(W_m, W_e = \text{average magnetic and electric stored energy})$$
```

```example Reactive power of a coil
:::given
A coil of reactance $\given{X_L = 10\ \Omega}$ (no resistance) on $\given{230}$ V, 50 Hz.
:::find
$\find{I}$, $\find{P}$, $\find{Q}$, and check $Q = 2\omega W_m$.
:::idea The coil takes energy for a quarter cycle and returns it in the next. Nothing is used, but the wires must carry the current.
:::step $I = V/X_L$
$230/10 = 23$ A
:::step No resistance
$P = 0$
:::step $Q = I^2X_L$
$23^2\times10 = 529\times10 = 5290$ VAR
:::step $L = X_L/\omega$
$10/314.16 = 0.03183$ H
:::step $W_m = \tfrac12LI^2$
$0.5\times0.03183\times529 = 8.42$ J
:::step $2\omega W_m$
$2\times314.16\times8.42 = 5290$ VAR ✓
:::answer
$\ans{I = 23\text{ A},\ P = 0,\ Q = 5290\text{ VAR}}$. 23 A flows in the wires and heats them, yet the coil uses no energy at all.
:::more **Lending a book each week and getting it back:** nothing is used up, but the postman walks.

**Wrong turns**
- P = 5290 W.
- Q = V · I · cos φ.
- Energy ½LI² with the rms current: 8.42 J is the **average** stored; the peak is 16.8 J.

**Three ways to Q:** VI = 5290, I²X = 5290, V²/X = 5290 ✓.

**The bill:** a home meter counts only P: zero. A factory pays also for kVA or poor pf.

**In the cable** with 0.2 Ω: 529 × 0.2 = 106 W lost for nothing.

**A real coil** of 1 Ω: P = 529 W, pf 0.1.

**With a capacitor of −j10 Ω in parallel:** both 23 A, line current 0: the lending goes on between the two neighbours, the postman stays at home ✓ parallel resonance.

**Frequency 60 Hz:** X = 12 Ω, Q = 4408 VAR: falls.
:::remember **Q = I²X. pf 0.**
```

### Apparent power and the power triangle

$S = VI$ is what the wires, the transformer and the generator "feel". The heating of a cable depends on the current $I$; the insulation depends on the voltage $V$. Neither cares about $\phi$. That is why transformers and generators are rated in **kVA**, not kW.

Now put the three together. $P = S\cos\phi$ and $Q = S\sin\phi$ are exactly the two sides of a right triangle with hypotenuse $S$ and angle $\phi$. So by Pythagoras:

![The power triangle: S is the hypotenuse, P the base, Q the height](fig:ec8-power)

```formula
$$P = S\cos\phi,\qquad Q = S\sin\phi,\qquad S^2 = P^2 + Q^2,\qquad \tan\phi = \frac QP$$
```

**The beer-glass picture.** Think of a glass of beer. The liquid is the real power $P$: it is what you drink. The foam is the reactive power $Q$: it fills the glass but you cannot drink it. The whole glass is the apparent power $S$: what you have to carry. The power triangle is the same picture drawn with a right angle.

```example From P and Q to power factor (APDCL 2023)
:::given
A circuit takes $\given{P = 30}$ W and $\given{Q = 30}$ VAR (lagging) at 230 V, 50 Hz.
:::find
$\find{\text{power factor}}$.
:::idea P and Q equal: a triangle with two equal sides, so 45°.
:::step $S = \sqrt{P^2 + Q^2}$
$\sqrt{900 + 900} = \sqrt{1800} = 42.43$ VA
:::step $\cos\phi = P/S$
$30/42.43 = 0.707$
:::answer
$\ans{0.707\text{ lagging}}$ (VAR lagging means an inductive load). The 230 V and 50 Hz are not needed.
Sense check: $P = Q$ means a 45° triangle, and $\cos45^\circ = 0.707$ ✓.
:::more **A square cut along its diagonal.**

**Wrong turns**
- pf = 30/60 = 0.5: P and Q added as plain numbers.
- 1: "they are equal".
- 0.707 leading.
- Trying to use 230 V: gives the current 0.184 A, not needed.

**Second way:** tan φ = Q/P = 1: 45° ✓ quickest.

**Ladder of Q/P**

| Q/P | φ | pf |
|---|---|---|
| 0 | 0° | 1 |
| 0.33 | 18° | 0.95 |
| 0.48 | 26° | 0.9 |
| 0.75 | 37° | 0.8 |
| 1 | 45° | 0.707 |
| 1.33 | 53° | 0.6 |

Two of these (0.75 and 1.33) come in almost every paper: 3-4-5 triangle.

**What is such a load?** A tube light with its old choke: about 40 W at 0.5 to 0.6.

**Capacitor for unity:** 30 VAR: 1.8 µF.
:::remember **P = Q: pf 0.707.**
```

```example Current from P and Q
:::given
A $\given{200}$ V supply gives $\given{600}$ W and $\given{800}$ VAR.
:::find
$\find{I}$ and the power factor.
:::idea First the long side of the triangle, S. The supply must deliver this.
:::step $S = \sqrt{600^2 + 800^2}$
$\sqrt{360000 + 640000} = \sqrt{1000000} = 1000$ VA
:::step $I = S/V$
$1000/200 = 5$ A
:::step $\cos\phi = P/S$
$600/1000 = 0.6$
:::answer
$\ans{I = 5\text{ A at pf } 0.6\text{ lagging}}$ (Q is positive).
:::more **The froth on the beer:** the glass (S) must hold both.

**Wrong turns**
- 1400/200 = 7 A.
- 600/200 = 3 A: only the useful part of the current.
- pf 0.75.

**Parts of the current:** 3 A in phase, 4 A across: 5 A ✓ the same triangle divided by 200.

**The load:** Z = 200/5 = 40 Ω at 53.1°: 24 + j32 Ω: 25 · 24 = 600 ✓.

**After a capacitor of 800 VAR:** 3 A: the wire loss falls to 9/25 = 36%.

**Rating:** transformers, cables, alternators are bought in kVA, since the current makes the heat: a 1000 VA transformer is full here with only 600 W.

**Known triples:** 3-4-5, 6-8-10, 5-12-13, 8-15-17: when two numbers fit, write the third without the calculator.
:::remember **6-8-10 triangle.**
```

## Complex power: S = V I*

### Why the conjugate?

$P$ and $Q$ are the two sides of a triangle, so it is natural to pack them into **one** complex number $P + jQ$:
$$P + jQ = VI\cos\phi + jVI\sin\phi = VI\angle\phi = VI\angle(\theta_v - \theta_i)$$

So we want a complex number with length $VI$ and angle $\theta_v - \theta_i$. How do we get it from the phasors $\mathbf V = V\angle\theta_v$ and $\mathbf I = I\angle\theta_i$?

- **First try: $\mathbf V\mathbf I$.** Multiplying phasors multiplies lengths and **adds** angles: $VI\angle(\theta_v + \theta_i)$. The length is right, the angle is wrong.
- **Fix: flip the angle of $\mathbf I$ first.** The **conjugate** $\mathbf I^* = I\angle-\theta_i$ is $\mathbf I$ reflected in the real axis (for $\mathbf I = a + jb$, $\mathbf I^* = a - jb$). Now $\mathbf V\mathbf I^* = VI\angle(\theta_v - \theta_i)$. Exactly right.

![Why the conjugate: V·I adds the angles, V I* subtracts them and gives the angle φ](fig:ec8-conjugate)

There is a deeper reason why the sum of angles can never be right. The choice of the reference (where we put 0°) is ours. Turn the reference by 20° and both $\theta_v$ and $\theta_i$ change by 20°. The real power in the load cannot depend on this choice. The difference $\theta_v - \theta_i$ stays the same; the sum $\theta_v + \theta_i$ changes by 40°. So only the difference can carry the power.

```formula
**Complex power** (RMS phasors):
$$\mathbf S = \mathbf V\mathbf I^* = P + jQ,\qquad |\mathbf S| = S = VI,\qquad \angle\mathbf S = \phi$$
With **peak** phasors: $\mathbf S = \tfrac12\mathbf V_m\mathbf I_m^*$.
- $Q > 0$: the load is **inductive**, current **lags**, the load **absorbs** VARs.
- $Q < 0$: the load is **capacitive**, current **leads**, the load **supplies** VARs.
```

### Two more forms

Put $\mathbf V = \mathbf I Z$ (Ohm's law for phasors) into $\mathbf S = \mathbf V\mathbf I^*$:
$$\mathbf S = \mathbf I Z\,\mathbf I^* = Z\,(\mathbf I\mathbf I^*) = I^2Z = I^2R + jI^2X$$
(a number times its own conjugate is its length squared: $\mathbf I\mathbf I^* = I^2$). This shows again: $P = I^2R$, $Q = I^2X$.

Or put $\mathbf I = \mathbf V/Z$, so $\mathbf I^* = \mathbf V^*/Z^*$:
$$\mathbf S = \mathbf V\cdot\frac{\mathbf V^*}{Z^*} = \frac{V^2}{Z^*}$$

```formula
$$\mathbf S = I^2Z = \frac{V^2}{Z^*}\qquad(\text{note the conjugate in } V^2/Z^*)$$
Power factor of a load $Z = R + jX$: $\;\cos\phi = \dfrac{R}{|Z|}$.
```

```example Complex power three ways
:::given
$\given{\mathbf V = 100\angle0^\circ}$ V across $\given{Z = 6 + j8\ \Omega}$.
:::find
$\find{\mathbf S}$ by $\mathbf V\mathbf I^*$, by $I^2Z$ and by $V^2/Z^*$.
:::idea Complex power packs P and Q into one number. The star (turning the sign of the current's angle) makes sure that only the difference of the angles counts.
:::step $|Z| = \sqrt{36 + 64}$, angle $\tan^{-1}(8/6)$
$10\angle53.13^\circ\ \Omega$
:::step $\mathbf I = \mathbf V/Z$
$10\angle-53.13^\circ = 6 - j8$ A
:::step Way 1: $\mathbf I^* = 6 + j8$, so $\mathbf V\mathbf I^* = 100(6 + j8)$
$600 + j800$ VA
:::step Way 2: $I^2Z = 100\times(6 + j8)$
$600 + j800$ VA
:::step Way 3: $Z^* = 6 - j8$; multiply top and bottom by $6 + j8$
$\dfrac{10000(6 + j8)}{36 + 64} = 100(6 + j8) = 600 + j800$ VA
:::answer
$\ans{\mathbf S = 600 + j800\text{ VA}}$: 600 W, 800 VAR absorbed (inductive), 1000 VA, pf 0.6 lagging.
Trap: $V^2/Z = 10000/(6 + j8) = 600 - j800$, which gets the sign of $Q$ wrong.
:::more **Three roads to the same village.**

**Wrong turns**
- V · I without the star: 600 − j800: Q with the wrong sign: load would look capacitive.
- V²/Z: same mistake.
- I² taken as the square of the complex number: (6 − j8)² = −28 − j96: I² means |I|² = 100.

**Which road when?**
- Current known: I²Z.
- Voltage across the part known: V²/Z*.
- Both as phasors: VI*.

**Why the star?** With V at angle 50° and I at 20° the product has 70°, but the load only knows the **difference** 30°. The star turns the plus into a minus ✓.

**Some old books** use V*I: then Q is negative for coils. GATE follows VI*.

**Test on a pure coil:** Z = j8: S = I² · j8: + j: absorbs ✓.

**Units:** W, VAR, VA: same thing physically, three names to keep the meaning.
:::remember **S = V·I\*. +Q: inductive.**
```

### Who absorbs and who delivers?

```remember
**Passive sign convention:** if the current $\mathbf I$ is taken **entering** the + terminal of an element, then $\mathbf S = \mathbf V\mathbf I^*$ is the power the element **absorbs**.
- $P > 0$: absorbs real power; $P < 0$: delivers real power.
- $Q > 0$: absorbs reactive power; $Q < 0$: delivers reactive power.
If the current is given **leaving** the element, reverse it first: multiply by −1, which is the same as adding 180° to its angle.
```

```example Absorbing or delivering? (GATE 2013)
:::given
Load voltage $\given{100\angle60^\circ}$ V. The current flowing **from the load to the source** is $\given{10\angle-150^\circ}$ A.
:::find
Does the load absorb or deliver $P$ and $Q$?
:::idea The rule holds for current going **into** the load. Here it is given coming out, so turn it round by 180° first.
:::step We need the current **into** the load: add 180° to the angle
$-150^\circ + 180^\circ = 30^\circ$, so $\mathbf I = 10\angle30^\circ$
:::step Conjugate
$\mathbf I^* = 10\angle-30^\circ$
:::step $\mathbf S = 100\angle60^\circ\times10\angle-30^\circ$: multiply lengths, add angles
$1000\angle30^\circ$
:::step Split into parts: $1000\cos30^\circ$ and $1000\sin30^\circ$
$866 + j500$
:::answer
$\ans{\text{The load absorbs both: } 866\text{ W and } 500\text{ VAR}}$ (an inductive load).
Trap: using $10\angle-150^\circ$ as it is gives $1000\angle210^\circ = -866 - j500$, "delivers both", which is wrong.
:::more **Money written in the wrong column of the bank book.**

**Wrong turns**
- "Delivers both": current not turned round.
- Star forgotten after turning: 1000∠90°: only Q.
- 60 − 150 = −90°.

**A second look without calculation:** current into the load at 30°, voltage at 60°: current lags by 30°: a normal inductive consumer ✓.

**Table of the four fields**

| angle of S | P | Q | who |
|---|---|---|---|
| 0 to 90° | + | + | motor, coil load |
| −90 to 0° | + | − | capacitor with R |
| 90 to 180° | − | + | delivers P, takes Q: induction generator (wind) |
| 180 to 270° | − | − | generator, over-excited |

**The source:** gives 866 W and 500 VAR: what one takes the other gives ✓.

**For exam figures:** first draw the arrow into the box at its + mark; only then write S.
:::remember **P > 0 and Q > 0: load takes both.**
```

### Conservation of complex power

Energy cannot appear from nowhere, so the real power from the source must equal the sum of the real powers of all the resistors. Surprisingly, the same is true of $Q$, and so of the complex $\mathbf S$. Let us see why, for the two ways elements can be joined.

**Elements in series** carry the same current $\mathbf I$, and their voltages add: $\mathbf V = \mathbf V_1 + \mathbf V_2$. Then
$$\mathbf S = \mathbf V\mathbf I^* = (\mathbf V_1 + \mathbf V_2)\mathbf I^* = \mathbf V_1\mathbf I^* + \mathbf V_2\mathbf I^* = \mathbf S_1 + \mathbf S_2$$

**Elements in parallel** share the same voltage $\mathbf V$, and their currents add: $\mathbf I = \mathbf I_1 + \mathbf I_2$. The conjugate of a sum is the sum of the conjugates, so
$$\mathbf S = \mathbf V(\mathbf I_1 + \mathbf I_2)^* = \mathbf V\mathbf I_1^* + \mathbf V\mathbf I_2^* = \mathbf S_1 + \mathbf S_2$$

Any series-parallel circuit is built by repeating these two steps, so the complex power from the source equals the sum of the complex powers of all the elements. It also holds for circuits that are not series-parallel (bridges and the like); there the proof uses only KCL and KVL and is called **Tellegen's theorem**. That proof is beyond GATE level, but the result is the same.

```formula
**Conservation:** $\;\mathbf S_{\text{source}} = \sum_{\text{all elements}}\mathbf S_k$, so
$$P_{\text{source}} = \sum P_k,\qquad Q_{\text{source}} = \sum Q_k$$
But the apparent powers do **not** add: $S \ne S_1 + S_2$ (in general).
```

![Conservation of complex power: what the source delivers equals the sum over the elements](fig:ec8-conservation)

```example Check conservation in a two-branch circuit
:::given
$\given{100\angle0^\circ}$ V feeds two parallel branches: $\given{6 + j8\ \Omega}$ and $\given{-j20\ \Omega}$ (a capacitor).
:::find
Power in each element, and the source's $\find{\mathbf S}$.
:::idea P's add, Q's add with sign, for each element, and must equal what the source gives. Apparent powers do not add.
:::step Branch 1 current (from the last example)
$\mathbf I_1 = 6 - j8$ A, $I_1 = 10$ A
:::step 6 Ω: $I_1^2R$
$100\times6 = 600$ W
:::step j8 Ω: $I_1^2X_L$
$100\times8 = +800$ VAR
:::step Capacitor: $\mathbf I_2 = \dfrac{100}{-j20}$; multiply top and bottom by $j$ (and $-j\times j = 1$)
$\dfrac{100j}{20} = j5$ A, $I_2 = 5$ A
:::step Capacitor: $-I_2^2X_C$
$-25\times20 = -500$ VAR
:::step Sum over elements
$600 + j(800 - 500) = 600 + j300$ VA
:::step Source current $\mathbf I = \mathbf I_1 + \mathbf I_2$
$6 - j8 + j5 = 6 - j3$ A
:::step Source: $\mathbf V\mathbf I^* = 100\times(6 + j3)$
$600 + j300$ VA ✓
:::answer
$\ans{\mathbf S = 600 + j300\text{ VA}}$ both ways. Apparent powers: branch 1 has 1000 VA and branch 2 has 500 VA, but the source gives only $\sqrt{600^2 + 300^2} = 671$ VA, not 1500 VA. The capacitor supplied 500 of the coil's 800 VAR locally.
:::more **Neighbours who lend each other sugar:** the shop sees only the rest.

**Wrong turns**
- 1000 + 500 = 1500 VA.
- 600 + j1300.
- 10 + 5 = 15 A: the source gives |6 − j3| = 6.71 A.

**Tellegen's theorem** stands behind: energy cannot vanish, so P balances; that Q balances too is less obvious but true for the same reason (it holds for phasors V and I*).

**Pf:** from 0.6 (without the capacitor) to 600/671 = 0.894 ✓ correction.

**Exact unity** would need 800 VAR: X_C = 12.5 Ω.

**Use as a check:** after each network calculation: ΣI²R = P of the source. If not: a slip somewhere. Takes 20 seconds.

**Two sources:** one may absorb: then its P counts negative.

**Harmonics:** Q balance fails for "distortion VA": then only P is sure.
:::remember **Never add VA.**
```

```example Two loads in parallel (AEGCL 2023)
:::given
A 230 V source feeds two parallel loads. Load 1: $\given{10}$ kW at $\given{0.8}$ leading. Load 2: $\given{10}$ kVA at $\given{0.8}$ lagging.
:::find
The total complex power $\find{\mathbf S}$.
:::idea Mind the units: kW is P, kVA is S. Find P and Q of each load, then add P with P and Q with Q.
:::step pf 0.8 gives $\phi = 36.87^\circ$ (the 3-4-5 triangle)
$\sin\phi = 0.6$, $\tan\phi = 0.75$
:::step Load 1: 10 kW is $P$ already; $Q_1 = -P\tan\phi$ (leading, so negative)
$Q_1 = -10\times0.75 = -7.5$ kVAR, so $\mathbf S_1 = 10 - j7.5$
:::step Load 2: 10 kVA is $S$, so $P_2 = S\cos\phi$
$P_2 = 10\times0.8 = 8$ kW
:::step Load 2: $Q_2 = S\sin\phi$
$Q_2 = 10\times0.6 = 6$ kVAR, so $\mathbf S_2 = 8 + j6$
:::step Add P's and Q's separately
$(10 + 8) + j(-7.5 + 6) = 18 - j1.5$ kVA
:::answer
$\ans{\mathbf S = 18 - j1.5\text{ kVA}}$: slightly leading overall, pf $= 18/\sqrt{18^2 + 1.5^2} = 18/18.06 = 0.997$.
Trap: one load is given in kW and the other in kVA; treating both as kW gives $20 \pm j1.5$.
:::more **Two farmers, one gives his harvest in weight, the other in sacks.**

**Wrong turns**
- P = 20: both as kW.
- +7.5: leading taken as lagging: 18 + j13.5: pf 0.8 lagging.
- Pf averaged: "0.8 leading and 0.8 lagging give 1".

**Order that never fails:** table with columns P and Q; for each load one row; then sum.

| load | P | Q |
|---|---|---|
| 1 | 10 | −7.5 |
| 2 | 8 | +6 |
| sum | 18 | −1.5 |

**Current:** 18,060/230 = 78.5 A; separately 54.3 A and 43.5 A: sum 97.8 A: lower together, since they help each other.

**What kind of load is leading?** An over-excited synchronous motor: this is how a factory corrects its induction motors.

**If load 1 were 10 kVA:** exactly 16 + j0: unity.

**Horse power given?** Divide by efficiency first: motor input counts.
:::remember **Leading: Q negative.**
```

## Power factor

```definition
**Power factor** $= \dfrac{P}{S} = \cos\phi$, a number from 0 to 1, always with a word saying which way the current is shifted:
- **lagging:** current behind the voltage, inductive load, $Q > 0$ (motors, fans, transformers);
- **leading:** current ahead of the voltage, capacitive load, $Q < 0$ (capacitor banks, lightly loaded cables);
- **unity:** $\phi = 0$, purely resistive (heaters, filament lamps).
For a load $Z = R + jX$: $\cos\phi = R/|Z|$.
```

A memory aid: **ELI the ICE man**. In an inductor (L), the voltage E comes before the current I; in a capacitor (C), the current I comes before E.

### Why a low power factor costs money

A load needs a certain real power $P$ to do its job. From $P = VI\cos\phi$, the current it draws is
$$I = \frac{P}{V\cos\phi}$$
At a fixed $P$ and $V$, a lower $\cos\phi$ means a **larger current**. That extra current does nothing useful (it is the sloshing water), but:
- **Losses grow as $1/\cos^2\phi$.** The wires heat by $I^2R$, and $I^2 = \dfrac{P^2}{V^2\cos^2\phi}$. At pf 0.5 the loss is 4 times that at unity.
- **Bigger equipment.** Generators, transformers and cables must carry $I$, so they are sized for $S = P/\cos\phi$ kVA. At pf 0.5, twice the kVA for the same kW.
- **More voltage drop** in the lines, so the voltage at the far end sags.

The supply company pays for all of this, so it charges industrial customers extra for a low power factor (often below 0.9).

```formula
$$I = \frac{P}{V\cos\phi},\qquad \text{line loss} = I^2R_{\text{line}} = \frac{P^2R_{\text{line}}}{V^2\cos^2\phi},\qquad S = \frac{P}{\cos\phi}$$
```

```example The cost of pf 0.6
:::given
A $\given{10}$ kW load on $\given{230}$ V, fed by a cable of total resistance $\given{0.2\ \Omega}$ (go and return).
:::find
Current and cable loss at pf 1 and at pf 0.6.
:::idea The same useful power at a poor power factor needs more current, and the cable's heat goes with its square.
:::step pf 1: $I = 10000/(230\times1)$
$43.5$ A
:::step pf 1: loss $= 0.2\times43.5^2$
$0.2\times1890 = 378$ W
:::step pf 0.6: $I = 10000/(230\times0.6) = 10000/138$
$72.5$ A
:::step pf 0.6: loss $= 0.2\times72.5^2$
$0.2\times5250 = 1050$ W
:::step Ratio of losses
$1050/378 = 2.78$, and $1/0.6^2 = 1/0.36 = 2.78$ ✓
:::answer
$\ans{43.5\text{ A and } 378\text{ W at pf 1};\ 72.5\text{ A and } 1050\text{ W at pf 0.6}}$. The same useful 10 kW costs almost three times the cable loss.
:::more **Carrying water in a leaking bucket:** more trips for the same water.

**Wrong turns**
- Loss up by 1/0.6 = 1.67: current only.
- 0.4 Ω taken: it is already go and return.
- pf 0.6 thought to change the 10 kW.

**In money:** 672 W more, 10 hours a day, 300 days: 2016 units; at ₹7 about ₹14,000 a year for one small load. The capacitor pays back in months.

**Voltage drop:** 72.5 · 0.2 · 0.6 = 8.7 V: the same as 43.5 · 0.2 · 1 for a purely resistive cable; with reactance the poor pf is far worse.

**Who suffers?** Generator, transformer and line all must be larger by 1.67: therefore the penalty in the tariff (below 0.9 or 0.85).

**For a source of fixed kVA:** a 100 kVA transformer feeds 100 kW at 1, but 60 kW at 0.6: other side of the same coin.
:::remember **pf 0.6: loss 1/0.6² = 2.8 times.**
```

### Correcting the power factor with a parallel capacitor

The fix follows from the water-tank picture. The coil's energy keeps sloshing between the load and the far-away generator through the long line. Put a **capacitor right next to the load**. When the coil gives energy back, the capacitor takes it; when the coil wants energy, the capacitor gives it. The swapping now happens locally, over a few metres, and the line carries only the useful power. In the water picture: build a second roof tank next to the first and connect the two; the water sloshes between them, and the long pipe from the pump is free.

**Why in parallel, not in series?** The load must keep exactly its rated voltage to work as before. A capacitor in parallel sees the same voltage and leaves the load's own current and power untouched. A capacitor in series would change the load's voltage.

![Power factor correction: a parallel capacitor removes QC from the top of the triangle; P does not change](fig:ec8-pf-correction)

Now find the size of the capacitor, step by step.
1. **Before.** The load takes real power $P$ at angle $\phi_1$. From the triangle, $Q_1 = P\tan\phi_1$.
2. **The capacitor takes no real power** (an ideal capacitor has no resistance). So $P$ stays the same.
3. **After.** We want the angle $\phi_2$ (the target pf is $\cos\phi_2$). The triangle has the same base $P$, so $Q_2 = P\tan\phi_2$.
4. **The capacitor must supply the difference** (conservation of $Q$): $Q_C = Q_1 - Q_2 = P(\tan\phi_1 - \tan\phi_2)$.
5. **Turn VARs into farads.** A capacitor across RMS voltage $V$ supplies $Q_C = V^2/X_C = V^2\omega C$. So $C = Q_C/(\omega V^2)$.

```formula
**Power factor correction** from $\cos\phi_1$ to $\cos\phi_2$:
$$Q_C = P(\tan\phi_1 - \tan\phi_2)\ \text{(VAR)},\qquad C = \frac{Q_C}{\omega V^2} = \frac{Q_C}{2\pi fV^2}\ \text{(F)}$$
$V$ is the RMS voltage across the capacitor. $P$ is unchanged; the line current falls from $\dfrac{P}{V\cos\phi_1}$ to $\dfrac{P}{V\cos\phi_2}$.
```

```example Capacitor for unity power factor
:::given
Load $\given{10}$ kW at $\given{0.6}$ lagging on $\given{230}$ V, 50 Hz.
:::find
$\find{C}$ to correct to unity pf.
:::idea The capacitor gives on the spot all the kVAR the motor asks for. Then the line brings only kW.
:::step $\cos\phi_1 = 0.6$ gives $\sin\phi_1 = 0.8$, so $\tan\phi_1 = 0.8/0.6$
$1.333$
:::step $Q_1 = P\tan\phi_1$
$10\times1.333 = 13.33$ kVAR
:::step Unity pf: $\tan\phi_2 = 0$, so the capacitor supplies all of $Q_1$
$Q_C = 13.33$ kVAR $= 13330$ VAR
:::step $V^2 = 230^2$
$52900$
:::step $\omega V^2 = 314.16\times52900$
$16.62\times10^6$
:::step $C = 13330/(16.62\times10^6)$
$802\times10^{-6}$ F
:::answer
$\ans{C \approx 802\ \mu\text{F}}$. The line current falls from 72.5 A to 43.5 A.
:::more **Buying a cow instead of fetching milk from the town.**

**Wrong turns**
- Q_C = S · sin φ with S = 10: 8 kVAR: 10 is kW, S = 16.7.
- kVAR not turned into VAR: 0.8 µF.
- In **series**: would change the motor's voltage; correction is always in parallel.
- 50 instead of 314.

**Check:** X_C = 230²/13,330 = 3.97 Ω; I_C = 58 A = 72.5 · 0.8 ✓.

**What does not change:** the motor itself: still 72.5 A at 0.6 in its own wires. Only the part of the line before the capacitor is relieved. So put it near the motor.

**Three-phase:** the same kVAR in delta needs a third of the C of star, since V² is three times larger: capacitors are mostly connected in delta.

**Why not always unity?** At light load it would be over-corrected; and the last part costs most: next example.

**Rating:** peak 325 V, plus harmonics: 440 V types are used.
:::remember **Unity: Q_C = P tan φ₁.**
```

```example Correct only to 0.9 lagging
:::given
The same load ($\given{10}$ kW, 0.6 lagging, 230 V, 50 Hz), corrected to $\given{0.9}$ lagging.
:::find
$\find{C}$ and the new line current.
:::idea The first kVAR help most. Going to 0.9 needs only two thirds of the capacitor.
:::step $\cos\phi_2 = 0.9$ gives $\phi_2 = 25.84^\circ$
$\tan\phi_2 = 0.4843$
:::step $Q_2 = P\tan\phi_2$
$10\times0.4843 = 4.84$ kVAR
:::step $Q_C = Q_1 - Q_2$
$13.33 - 4.84 = 8.49$ kVAR
:::step $C = 8490/(16.62\times10^6)$
$511\ \mu$F
:::step New line current $= 10000/(230\times0.9) = 10000/207$
$48.3$ A
:::answer
$\ans{C \approx 511\ \mu\text{F},\ I = 48.3\text{ A}}$.
Compare: 511 µF (64% of the full capacitor) already cuts the current from 72.5 A to 48.3 A. The remaining 291 µF only takes it from 48.3 A to 43.5 A. This is why industry usually corrects to about 0.9 to 0.95, not to unity.
:::more **The last steps to the summit are the dearest.**

**Wrong turns**
- (0.9 − 0.6) × something: pf's are not subtracted, tangents are.
- Q_C = 10(1.333 + 0.484): plus only if the end is **leading**.
- S subtracted: 16.7 − 11.1 = 5.6.

**Per 100 µF:** to 0.9: current falls 4.7 A per 100 µF; from there on 1.6 A.

**Tangents to know:** 0.6: 1.333; 0.7: 1.02; 0.8: 0.75; 0.9: 0.484; 0.95: 0.329; 1: 0.

**Loss in the 0.2 Ω cable:** 1050 → 467 W → 378 W at unity: 87% of all saving is reached.

**The best pf in theory:** cos φ₂ = √(1 − (b/a)²), b = yearly cost per kVAR, a = per kVA: e.g. 10/60: 0.986. The power system chapter has this formula; it comes from exactly this picture.

**GATE form:** "kVAR per phase in delta at 400 V": divide by 3, then C = Q/(ωV²).
:::remember **Q_C = P(tan φ₁ − tan φ₂).**
```

```example Adding a given capacitor, and over-correcting
:::given
A load takes $\given{4}$ kW at $\given{0.8}$ lagging. A capacitor bank of (a) $\given{2}$ kVAR, (b) $\given{5}$ kVAR is added in parallel.
:::find
The new power factor in each case.
:::idea The kW stay, only Q changes. If the capacitor is larger than needed, Q turns over and the pf falls again.
:::step Load: $Q = P\tan\phi = 4\times0.75$
$3$ kVAR
:::step (a) New $Q = 3 - 2$
$1$ kVAR
:::step (a) $S = \sqrt{4^2 + 1^2} = \sqrt{17}$
$4.12$ kVA
:::step (a) pf $= 4/4.12$
$0.970$ lagging
:::step (b) New $Q = 3 - 5$
$-2$ kVAR (negative: now capacitive)
:::step (b) $S = \sqrt{4^2 + 2^2} = \sqrt{20}$
$4.47$ kVA
:::step (b) pf $= 4/4.47$
$0.894$ **leading**
:::answer
$\ans{\text{(a) } 0.970\text{ lagging};\ \text{(b) } 0.894\text{ leading}}$. Too much capacitor overshoots: the pf gets worse again, now on the leading side.
:::more **Too much sugar in the tea to cure too little.**

**Wrong turns**
- pf + something.
- (b) 0.894 lagging: sign of Q not looked at.
- S₁ − 2 = 5 − 2 = 3 kVA: S's never subtract.

**The currents at 230 V:** before 21.7 A; (a) 17.9; (b) 19.4: more than with the smaller bank.

**The best bank:** 3 kVAR: 17.4 A.

**What is bad about leading?** The voltage rises (Ferranti, also at night with switched-on banks), generators run under-excited, near their stability limit. An induction motor with too large a capacitor on it may excite itself when switched off: over-voltage. Rule: bank below 90% of the no-load kVAR of the motor.

**Therefore:** banks in steps with a relay: 2, 2 and 5 kVAR, switched as the load changes.

**Equal pf twice:** Q = +2 and −2 give both 0.894: one lagging, one leading ✓ typical trick question: "two capacitors give the same pf": 1 and 5 kVAR.
:::remember **Too much capacitor: leading, and worse again.**
```

```watchout
- Use $\tan\phi$, not $\cos\phi$ or $\sin\phi$, in $Q_C = P(\tan\phi_1 - \tan\phi_2)$: it comes from $Q = P\tan\phi$ with $P$ fixed.
- $C = Q_C/(\omega V^2)$ needs the voltage **across the capacitor** (in three-phase: line voltage for a delta bank, phase voltage for a star bank; see Chapter 11) and $\omega = 2\pi f$, not $f$.
- Correction changes the **line** current and the source's pf. The load's own current, power and pf are unchanged.
```

## Maximum power transfer in AC

Chapter 4 showed that a DC source with internal resistance $R_{th}$ gives the most power to a load $R_L = R_{th}$. With AC the source is a Thevenin voltage $\mathbf V_{th}$ (RMS) behind an impedance $Z_{th} = R_{th} + jX_{th}$, and the load is $Z_L = R_L + jX_L$. What load takes the most power?

![A Thevenin source and its load (left); power versus RL for the two cases (right)](fig:ec8-mpt)

**Step 1: the power in the load.** The current is $\mathbf I = \dfrac{\mathbf V_{th}}{Z_{th} + Z_L}$, so its size is
$$I = \frac{V_{th}}{\sqrt{(R_{th} + R_L)^2 + (X_{th} + X_L)^2}}$$
Only $R_L$ takes average power, so
$$P = I^2R_L = \frac{V_{th}^2\,R_L}{(R_{th} + R_L)^2 + (X_{th} + X_L)^2}$$

**Step 2: choose $X_L$.** $X_L$ appears only in the denominator, inside a square that can never be negative. The smallest that square can be is zero, which happens when $X_L = -X_{th}$. The load's reactance cancels the source's, like a resonance: an inductive source gets a capacitive load.

**Step 3: choose $R_L$.** With the reactances cancelled, $P = \dfrac{V_{th}^2R_L}{(R_{th} + R_L)^2}$, which is exactly the DC problem. Set $dP/dR_L = 0$. By the quotient rule the top of the derivative is $(R_{th} + R_L)^2 - R_L\cdot2(R_{th} + R_L)$. Divide by $(R_{th} + R_L)$: $\;R_{th} + R_L - 2R_L = 0$, so $R_L = R_{th}$.

**Step 4: the maximum power.** Put $R_L = R_{th}$ with the reactances cancelled: $P = \dfrac{V_{th}^2R_{th}}{(2R_{th})^2} = \dfrac{V_{th}^2}{4R_{th}}$.

Steps 2 and 3 together say $Z_L = R_{th} - jX_{th}$, which is the **conjugate** of $Z_{th}$. That is why it is called the **conjugate match**.

**When the load must be a pure resistance** ($X_L = 0$, we can choose only $R_L$):
$$P = \frac{V_{th}^2R_L}{(R_{th} + R_L)^2 + X_{th}^2}$$
Set $dP/dR_L = 0$. The top of the derivative must vanish:
$$(R_{th} + R_L)^2 + X_{th}^2 - 2R_L(R_{th} + R_L) = 0$$
Open the brackets: $R_{th}^2 + 2R_{th}R_L + R_L^2 + X_{th}^2 - 2R_LR_{th} - 2R_L^2 = 0$. The $2R_{th}R_L$ terms cancel, leaving $R_{th}^2 + X_{th}^2 - R_L^2 = 0$, so
$$R_L = \sqrt{R_{th}^2 + X_{th}^2} = |Z_{th}|$$
Put $X_{th} = 0$ in this and it becomes $R_L = R_{th}$, the DC answer: a good check. And if the load has some fixed reactance $X_L$ that we cannot change, the same algebra with $X_{th}$ replaced by $(X_{th} + X_L)$ gives $R_L = \sqrt{R_{th}^2 + (X_{th} + X_L)^2}$.

```formula
**Maximum power transfer (AC):**
- Load free to choose: $\;Z_L = Z_{th}^*$ (conjugate match), $\;P_{max} = \dfrac{V_{th}^2}{4R_{th}}$ with $V_{th}$ RMS (use $\dfrac{V_{th,m}^2}{8R_{th}}$ with a peak value).
- Load must be a pure resistance: $\;R_L = |Z_{th}| = \sqrt{R_{th}^2 + X_{th}^2}$ (gives less power than the conjugate match).
- Load with a fixed reactance $X_L$: $\;R_L = \sqrt{R_{th}^2 + (X_{th} + X_L)^2}$.
- At the conjugate match $R_{th}$ wastes as much as the load gets: efficiency 50%.
```

```example Conjugate match versus a resistive load
:::given
$\given{\mathbf V_{th} = 20}$ V (RMS), $\given{Z_{th} = 4 + j3\ \Omega}$.
:::find
(a) $Z_L$ for maximum power and $\find{P_{max}}$; (b) the best pure resistance and its power.
:::idea The best load cancels j3 by −j3. If it may only be a resistor, take the size of the impedance.
:::step (a) Conjugate: $Z_L = Z_{th}^*$
$4 - j3\ \Omega$
:::step (a) Total impedance $= (4 + j3) + (4 - j3)$
$8\ \Omega$ (the j parts cancel)
:::step (a) $I = 20/8$
$2.5$ A
:::step (a) $P = I^2R_L = 2.5^2\times4$
$6.25\times4 = 25$ W
:::step (a) Check with $V_{th}^2/(4R_{th})$
$400/16 = 25$ W ✓
:::step (b) $R_L = |Z_{th}| = \sqrt{16 + 9}$
$5\ \Omega$
:::step (b) Total impedance $= 9 + j3$, size $\sqrt{81 + 9}$
$\sqrt{90} = 9.49\ \Omega$
:::step (b) $I = 20/9.49$
$2.108$ A, so $I^2 = 4.44$
:::step (b) $P = 4.44\times5$
$22.2$ W
:::answer
$\ans{\text{(a) } Z_L = 4 - j3\ \Omega,\ 25\text{ W};\ \text{(b) } R_L = 5\ \Omega,\ 22.2\text{ W}}$.
Sense check: the resistive load cannot cancel the $j3$, so it must get less than 25 W ✓. If the 20 V were a peak value, (a) would give $20^2/(8\times4) = 12.5$ W.
:::more **A tailored suit and one off the rack.**

**Wrong turns**
- Z_L = 4 + j3: not turned: total 8 + j6: 16 W.
- (b) R_L = 4 Ω: I = 20/|8 + j3| = 2.34: 21.9 W: close, but less than 22.2 ✓.
- (b) 7 Ω: added.
- Power in R_th counted: 50 W.

**Efficiency** at (a): 50%: for signals fine, for power lines a scandal: a grid never works at maximum power.

**Third case, R_L fixed, X_L free:** X_L = −3 always; then P = V²R_L/(4 + R_L)².

**Fourth case, Z_L with a fixed angle:** again |Z_L| = 5.

**All in one rule:** what you may choose, choose to cancel X; if only the size is free, sizes equal.

**With peak values given:** V_m²/(8R): 12.5 W: read the text for "peak" or "cos".

**A transformer as tailor:** a = √(R_L/|Z_th|): matches a 4 Ω speaker to a high-resistance amplifier: (b) again.
:::remember **3-4-5: |4 + j3| = 5.**
```

## How the exam asks it

The questions on this chapter come in a few fixed shapes:
- **Average power from $v(t)$ and $i(t)$:** find $\phi = \theta_v - \theta_i$ (both as sines or both as cosines), then $P = \tfrac12V_mI_m\cos\phi$. The trap is the missing ½.
- **Power in an impedance:** $P = I^2R$ with the RMS current and only the R part.
- **P and Q given, find pf or S:** the power triangle.
- **Absorbing or delivering:** reverse a current given in the wrong direction, then $\mathbf S = \mathbf V\mathbf I^*$.
- **Several loads:** add P's and Q's separately (leading Q negative).
- **RMS of a given wave**, the capacitor for pf correction, and maximum power transfer.

```remember
- RMS = square, mean, root. Sine $V_m/\sqrt2$; square $V_m$; triangle and sawtooth $V_m/\sqrt3$; half-wave rectified $V_m/2$; pulse $V_m\sqrt D$.
- Form factor = RMS/average (sine 1.11); peak factor = peak/RMS (sine 1.414).
- Mixed wave: $V = \sqrt{V_0^2 + V_1^2 + V_2^2 + \cdots}$; power only from same-frequency pairs.
- $p(t)$ = constant $VI\cos\phi$ + ripple of size $VI$ at $2\omega$. $P = VI\cos\phi = \tfrac12V_mI_m\cos\phi$.
- Only R takes P. $Q_L = I^2X_L > 0$, $Q_C = -I^2X_C < 0$. $Q = 2\omega(W_m - W_e)$.
- $\mathbf S = \mathbf V\mathbf I^* = I^2Z = V^2/Z^* = P + jQ$; $S^2 = P^2 + Q^2$. $Q > 0$ inductive (lagging); $Q < 0$ capacitive (leading).
- Conservation: P's add, Q's add; VA's do not add.
- pf $= \cos\phi = P/S = R/|Z|$. Line current goes as $1/\cos\phi$, line loss as $1/\cos^2\phi$.
- Capacitor to correct pf from $\phi_1$ to $\phi_2$: $Q_C = P(\tan\phi_1 - \tan\phi_2)$, $C = Q_C/(\omega V^2)$.
- Max power: $Z_L = Z_{th}^*$, $P_{max} = V_{th}^2/(4R_{th})$ (RMS); pure R load: $R_L = |Z_{th}|$.
```

```watchout
- Before reading $\phi$ from $v(t)$ and $i(t)$, make sure both are sines or both are cosines ($\cos x = \sin(x + 90^\circ)$).
- RMS of the sum of two same-frequency sines: add them as phasors first; Pythagoras is only for different frequencies.
- $\mathbf S = \mathbf V\mathbf I^*$, not $\mathbf V\mathbf I$; and $V^2/Z^*$, not $V^2/Z$.
- A current given leaving the element must be reversed (add 180°) before using $\mathbf S = \mathbf V\mathbf I^*$.
- kW and kVA are different: a load "10 kVA at 0.8" has $P = 8$ kW.
- In maximum power transfer, $V_{th}^2/(4R_{th})$ needs the RMS value; with a peak value use $8R_{th}$.
```

**Typical GATE-style question:** A load takes 3 kW and 4 kVAR. Its apparent power and power factor are (A) 7 kVA, 0.43 (B) 5 kVA, 0.6 (C) 5 kVA, 0.8 (D) 1 kVA, 0.75. Answer: (B), since $S = \sqrt{3^2 + 4^2} = 5$ kVA and $\cos\phi = 3/5 = 0.6$ (lagging, as $Q > 0$).
