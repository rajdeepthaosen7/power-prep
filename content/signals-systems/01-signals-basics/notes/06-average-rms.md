## Two numbers for a periodic waveform

For a periodic waveform (a supply voltage, a rectifier output, an inverter output) we usually want two numbers:

- the **average** (DC) value: what a moving-coil meter reads, the part that charges a battery;
- the **RMS** (root mean square) value: the part that heats a resistor, what a true-RMS meter reads.

Both are worked out over **one period**.

```definition
For a periodic signal $x(t)$ with period $T$:

**Average value:** $\fx{X_{\text{avg}} = \dfrac{1}{T}\displaystyle\int_0^T x(t)\,dt}$ = (net area under one period) ÷ $T$.

**Mean square value:** $\dfrac{1}{T}\displaystyle\int_0^T x^2(t)\,dt$ = (area under $x^2$ over one period) ÷ $T$. This is the **power** of the signal in a 1 Ω load (Topic 5).

**RMS value:** $\fx{X_{\text{rms}} = \sqrt{\dfrac{1}{T}\displaystyle\int_0^T x^2(t)\,dt}}$, the square **root** of the **mean** of the **square**.

**Physical meaning of RMS:** a steady DC of $X_{\text{rms}}$ heats a resistor exactly as much as the waveform does.
```

**Small number check:** a square wave that is +5 for half the time and −5 for the other half has average $(5 \times \tfrac{T}{2} - 5 \times \tfrac{T}{2})/T = 0$, but its square is 25 all the time, so $X_{\text{rms}} = \sqrt{25} = 5$.

## The piece-by-piece method (no calculator needed)

Most exam waveforms are made of flat pieces and straight ramps. Then no integration is needed:

```remember
**Mean square = sum over the pieces of (mean square of the piece × fraction of the period it lasts).**

Mean square of one piece:
- a **flat** piece at height $A$: $A^2$;
- a **ramp** from height $a$ to height $b$: $\dfrac{a^2 + ab + b^2}{3}$. From 0 to $A$ this is $\dfrac{A^2}{3}$.

Then RMS = $\sqrt{\text{mean square}}$. The same idea gives the average: average of a flat piece = $A$; of a ramp = $\dfrac{a + b}{2}$.
```

```example Worked example 1: ramp and flat piece
In each period $T$, a current rises as a ramp from 0 to $\given{4}$ A during the first half and is $\given{-4}$ A (flat) during the second half. Find its average and RMS values.
:::given ramp 0 → 4 A for $T/2$; flat −4 A for $T/2$
:::find $I_{\text{avg}}$ and $I_{\text{rms}}$
:::step Average of each piece. $\fx{\text{ramp: } (a + b)/2}$
ramp: $(0 + 4)/2 = 2$ A; flat: $-4$ A
:::step Average of the waveform (each piece lasts half the period).
$I_{\text{avg}} = \tfrac12 \times 2 + \tfrac12 \times (-4) = 1 - 2 = -1$ A
:::step Mean square of each piece. $\fx{\text{ramp: } A^2/3}$
ramp: $4^2/3 = 16/3$; flat: $(-4)^2 = 16$
:::step Mean square of the waveform.
$\tfrac12 \times \tfrac{16}{3} + \tfrac12 \times 16 = \tfrac{8}{3} + 8 = \tfrac{32}{3}$
:::step Square root.
$I_{\text{rms}} = \sqrt{32/3} = 4\sqrt{2/3} \approx 4 \times 0.816 = 3.27$ A
:::answer $\ans{I_{\text{avg}} = -1\ \text{A},\ I_{\text{rms}} = 4\sqrt{2/3} \approx 3.27\ \text{A}}$
**Sense check:** the RMS lies between the RMS of the ramp alone ($4/\sqrt3 = 2.31$) and the flat part (4). ✓ (With height $A$ in place of 4 the RMS is $\sqrt{2/3}\,A$: GATE 1995 asked this.)
```

```example Worked example 2: a pulse train (duty cycle)
A voltage is $\given{10}$ V for $\given{25\%}$ of each period and 0 for the rest. Find its average and RMS values.
:::given height 10 V, on for $D = 0.25$ of the period
:::find $V_{\text{avg}}$, $V_{\text{rms}}$
:::step Average. $\fx{A \times D}$
$10 \times 0.25 = 2.5$ V
:::step Mean square. $\fx{A^2 \times D}$
$10^2 \times 0.25 = 100 \times 0.25 = 25$
:::step RMS.
$\sqrt{25} = 5$ V
:::answer $\ans{V_{\text{avg}} = 2.5\ \text{V},\ V_{\text{rms}} = 5\ \text{V}}$
**Rule:** pulse of height $A$, duty cycle $D$: average $AD$, RMS $A\sqrt{D}$. A "half-wave rectified square wave" of 2 A ($D = \tfrac12$) has RMS $2\sqrt{1/2} = \sqrt2$ A.
```

## Standard results to remember

```formula
| Waveform (peak $A$) | Average | RMS |
|---|---|---|
| Sinusoid $A\sin\omega t$ | 0 (over a full period) | $A/\sqrt2 \approx 0.707A$ |
| Full-wave rectified sine $\lvert A\sin\omega t\rvert$ | $2A/\pi \approx 0.637A$ | $A/\sqrt2$ |
| Half-wave rectified sine | $A/\pi \approx 0.318A$ | $A/2$ |
| Square wave $\pm A$ | 0 | $A$ |
| Pulse of height $A$, duty $D$ | $AD$ | $A\sqrt D$ |
| Sawtooth or triangle from 0 to $A$ | $A/2$ | $A/\sqrt3 \approx 0.577A$ |
| Triangle or sawtooth from $-A$ to $+A$ | 0 | $A/\sqrt3$ |

**Form factor** = RMS ÷ average (sine, using the average over a half cycle: $0.707/0.637 = 1.11$). **Peak (crest) factor** = peak ÷ RMS (sine: $\sqrt2 = 1.414$).
```

The full-wave rectified sine has the **same RMS** as the sine itself: squaring removes the sign, so $x^2$ is unchanged.

## DC plus sinusoids: add the mean squares

When a waveform is a sum of a DC part and sinusoids of **different** frequencies, the cross terms average to zero over a period, so the mean squares simply add:

```formula
$$x(t) = A_0 + A_1\cos(\omega_1 t + \phi_1) + A_2\cos(\omega_2 t + \phi_2) + \dots \quad (\omega\text{'s all different})$$
$$\fx{X_{\text{rms}}^2 = A_0^2 + \frac{A_1^2}{2} + \frac{A_2^2}{2} + \dots}$$
In words: (DC)² plus (RMS of each sinusoid)². Never add the RMS values themselves.
```

```example Worked example 3: DC plus AC in one wire
A wire carries $\given{6}$ A DC together with a sinusoidal current of peak $\given{8}$ A. Find the RMS current.
:::given $A_0 = 6$ A, sinusoid peak $A_1 = 8$ A
:::find $I_{\text{rms}}$
:::step Mean square of the DC part.
$6^2 = 36$
:::step Mean square of the sinusoid. $\fx{A_1^2/2}$
$8^2/2 = 64/2 = 32$
:::step Add and take the square root.
$I_{\text{rms}}^2 = 36 + 32 = 68$
$I_{\text{rms}} = \sqrt{68} \approx 8.25$ A
:::answer $\ans{I_{\text{rms}} = \sqrt{68} \approx 8.25\ \text{A}}$
**Trap:** $6 + 8/\sqrt2 = 11.66$ A is wrong (RMS values do not add). **Estimate without a calculator:** $\sqrt{64} = 8$ and $\sqrt{81} = 9$, so $\sqrt{68}$ is a little above 8.
```

```watchout
The rule needs **different** frequencies. Two sinusoids of the **same** frequency must first be added into one sinusoid. Example: $3\sin\omega t + 4\sin\omega t = 7\sin\omega t$, RMS $7/\sqrt2 \approx 4.95$; adding mean squares would wrongly give $\sqrt{9/2 + 16/2} \approx 3.54$.
```

## Effect of shifting and scaling

```remember
For $y(t) = k\,x(t - T)$:
- shifting in time ($T$) changes **nothing**: same average, same RMS;
- multiplying by $k$: average becomes $k \times X_{\text{avg}}$; RMS becomes $|k| \times X_{\text{rms}}$ (RMS is never negative).

So $y_{\text{avg}} = k\,x_{\text{avg}}$ always, but $y_{\text{rms}} = k\,x_{\text{rms}}$ only when $k \ge 0$.
```

## Waveforms made from a sine

For pieces of a sine wave use $\sin^2\theta = \dfrac{1 - \cos 2\theta}{2}$:

```example Worked example 4: RMS of a half-wave rectified sine
$v(\theta) = V_m\sin\theta$ for $0 < \theta < \pi$ and 0 for $\pi < \theta < 2\pi$. Find the RMS value.
:::given one period $2\pi$ (in angle $\theta = \omega t$)
:::find $V_{\text{rms}}$
:::step Area under $v^2$ in the "on" half. $\fx{\sin^2\theta = (1 - \cos2\theta)/2}$
$\int_0^{\pi} V_m^2\sin^2\theta\,d\theta = V_m^2 \int_0^{\pi} \dfrac{1 - \cos 2\theta}{2}\,d\theta$
$= V_m^2\left[\dfrac{\theta}{2} - \dfrac{\sin 2\theta}{4}\right]_0^{\pi} = V_m^2 \times \dfrac{\pi}{2}$
:::step Divide by the period $2\pi$.
mean square $= \dfrac{V_m^2\,\pi/2}{2\pi} = \dfrac{V_m^2}{4}$
:::step Square root.
$V_{\text{rms}} = V_m/2$
:::answer $\ans{V_{\text{rms}} = V_m/2}$
**Quick way:** the full sine has mean square $V_m^2/2$; keeping only half the time halves it to $V_m^2/4$.
```

## How the exam asks it

- Average = area ÷ period; RMS = √(area under $x^2$ ÷ period); mean square = power in 1 Ω.
- Piece by piece: flat $A$ → $A^2$; ramp $a \to b$ → $(a^2 + ab + b^2)/3$; weight by fraction of the period.
- Sine: RMS $A/\sqrt2$; half-wave: avg $A/\pi$, RMS $A/2$; full-wave: avg $2A/\pi$, RMS $A/\sqrt2$; sawtooth: RMS $A/\sqrt3$; pulse: avg $AD$, RMS $A\sqrt D$.
- DC + sinusoids of different frequencies: add the mean squares.
- Time shift changes nothing; scaling by $k$ scales the average by $k$ and the RMS by $|k|$.

**Typical GATE-style question:** The rms value of v(t) = 3 + 4 sin ωt is (A) 5 (B) 7 (C) √17 (D) √25. Answer: (C), because 9 + 16/2 = 17.
