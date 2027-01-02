## Two numbers for a periodic waveform

For a periodic waveform (a supply voltage, a rectifier output, an inverter output) we usually want two numbers:

- the **average** (DC) value: what a moving-coil meter reads, the part that charges a battery;
- the **RMS** (root mean square) value: the part that heats a resistor, what a true-RMS meter reads.

Both are worked out over **one period**. Why one period is enough was shown in Topic 5: every period is the same, so the average over one period is the average over all time.

Think of a water tank with a pipe that sometimes fills it and sometimes drains it. The **average** flow tells you whether the tank level rises or falls in the long run: flows in and out cancel. But the pump's **wear** does not care about the direction; pumping in and pumping out both wear it. The average is like the tank level; the RMS is like the wear.

```definition
For a periodic signal $x(t)$ with period $T$:

**Average value:** $\fx{X_{\text{avg}} = \dfrac{1}{T}\displaystyle\int_0^T x(t)\,dt}$ = (net area under one period) ÷ $T$.

**Mean square value:** $\dfrac{1}{T}\displaystyle\int_0^T x^2(t)\,dt$ = (area under $x^2$ over one period) ÷ $T$. This is the **power** of the signal in a 1 Ω load (Topic 5).

**RMS value:** $\fx{X_{\text{rms}} = \sqrt{\dfrac{1}{T}\displaystyle\int_0^T x^2(t)\,dt}}$, the square **root** of the **mean** of the **square**.

**Physical meaning of RMS:** a steady DC of $X_{\text{rms}}$ heats a resistor exactly as much as the waveform does.
```

### The average: levelling the area

The average is the height of a flat line that has the **same net area** as the waveform over one period. Area above the axis counts plus, area below counts minus. Imagine the waveform made of sand: level it out flat over the period, and the height of the flat sand is the average.

![One period of a current: a ramp from 0 to 4 A over T/2 (area +T, green) and a flat −4 A over T/2 (area −2T, red). The net area −T spread over T gives the average −1 A](fig:sg1-avg-balance)

### The RMS: why "root of mean of square" equals "same heating"

Pass the waveform $x(t)$ (a current) through a resistor $R$. At each instant the heating power is $x^2(t)R$, so the heat in one period is $R\int_0^T x^2(t)\,dt$. A steady DC current $X$ in the same resistor gives $X^2R$ watt, so $X^2RT$ joule in the same time. Make the two heats equal:
$$X^2RT = R\int_0^T x^2(t)\,dt \quad\Rightarrow\quad X^2 = \frac{1}{T}\int_0^T x^2(t)\,dt \quad\Rightarrow\quad X = \sqrt{\frac1T\int_0^T x^2\,dt}$$
The $R$ cancels, so the answer is a property of the waveform alone. Read the name backwards and you get the recipe: **square** it, take the **mean**, take the **root**.

![A square wave of ±5: its average is 0, but its square is 25 all the time, so the mean of the square is 25 and the RMS is √25 = 5](fig:sg1-rms-steps)

**Small number check:** a square wave that is +5 for half the time and −5 for the other half has average $(5 \times \tfrac{T}{2} - 5 \times \tfrac{T}{2})/T = 0$, but its square is 25 all the time, so $X_{\text{rms}} = \sqrt{25} = 5$.

## The piece-by-piece method (no calculator needed)

Most exam waveforms are made of flat pieces and straight ramps. Then no integration is needed, once we know two small results.

**Step 1: split the period into pieces.** The area over a period is the sum of the areas over its pieces. Dividing by $T$: each piece contributes its **own mean** times the **fraction of the period** it lasts. (A piece lasting $\tfrac14$ of the period with mean 8 adds $8 \times \tfrac14 = 2$.)

**Step 2: the mean square of one piece.**
- A **flat** piece at height $A$: $x^2 = A^2$ all along, so its mean square is $A^2$.
- A **ramp** from height $a$ to height $b$: let $s$ run from 0 to 1 across the piece (0 at the start, 1 at the end), so $x = a + (b - a)s$. The mean of $x^2$ over the piece is
$$\int_0^1 [a + (b - a)s]^2\,ds = a^2 + a(b - a) + \frac{(b - a)^2}{3}$$
Put everything over 3: $\dfrac{3a^2 + 3ab - 3a^2 + b^2 - 2ab + a^2}{3} = \dfrac{a^2 + ab + b^2}{3}$.

For a ramp from 0 to $A$ ($a = 0$, $b = A$) this gives $A^2/3$: the same "one third of the box" we saw for energy in Topic 5. The mean of the ramp itself is simply the middle height $(a + b)/2$, because a straight line is balanced about its midpoint.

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
:::idea Take each piece by itself: average and mean square. Then weigh with its time.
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
:::more **Average and rms answer different questions.** Average: how much charge gets through (−1 A: more backward than forward). Rms: how hot does the wire get (as with 3.27 A dc).

**Wrong turns**
- Adding rms values: $\dfrac{2.31 + 4}{2} = 3.15$: near, but wrong: add the **squares**.
- Taking the root of each piece.
- Mean square of the ramp $\dfrac{16}{2}$: ⅓, not ½.

**The recipe for every waveform:** cut → square of each piece → times its share → add → root.

**Order of size:** |average| ≤ rms ≤ peak: 1 < 3.27 < 4 ✓: a free test.

**AC part alone:** $\sqrt{10.67 - 1} = 3.1$ A: what an ac ammeter with a transformer would show.
:::remember **Ramp 0→A: average A/2, mean square A²/3.** Root at the very end.
```

```example A waveform of three flat levels
In each period of 4 ms a voltage is $\given{+6}$ V for 1 ms, $\given{-2}$ V for 2 ms and 0 for 1 ms. Find its average, mean square and RMS.
:::given levels 6, −2, 0 for fractions ¼, ½, ¼
:::find $V_{\text{avg}}$, mean square, $V_{\text{rms}}$
:::idea Each level counts as long as it lasts.
:::step Average. $\fx{\sum (\text{level} \times \text{fraction})}$
$6 \times \tfrac14 + (-2) \times \tfrac12 + 0 \times \tfrac14 = 1.5 - 1 + 0 = 0.5$ V
:::step Mean square. $\fx{\sum (\text{level}^2 \times \text{fraction})}$
$36 \times \tfrac14 + 4 \times \tfrac12 + 0 = 9 + 2 = 11$
:::step RMS.
$\sqrt{11} \approx 3.32$ V
:::answer $\ans{V_{\text{avg}} = 0.5\ \text{V},\ \text{mean square} = 11,\ V_{\text{rms}} \approx 3.32\ \text{V}}$
Notice the −2 V level **lowers** the average but **raises** the mean square: squaring removes the sign.
:::more **A table is safe:**

| level | share | × | ² × |
|---|---|---|---|
| 6 | ¼ | 1.5 | 9 |
| −2 | ½ | −1 | 2 |
| 0 | ¼ | 0 | 0 |
| | 1 | **0.5** | **11** |

The shares must add up to 1: the zero time counts too!

**Wrong turns**
- Dividing by 3 ms (the zero part forgotten).
- $(-2)^2 = -4$.

**Heat in 5 Ω:** 11/5 = 2.2 W.

**Form of question:** GATE often gives the picture and asks "what does a moving-iron meter show?" (rms: 3.32) and "a PMMC?" (average: 0.5). So the same two numbers with other names.
:::remember **Mean square = Σ level² × share of time.**
```

```example Worked example 2: a pulse train (duty cycle)
A voltage is $\given{10}$ V for $\given{25\%}$ of each period and 0 for the rest. Find its average and RMS values.
:::given height 10 V, on for $D = 0.25$ of the period
:::find $V_{\text{avg}}$, $V_{\text{rms}}$
:::idea On for a quarter: a quarter of the heat.
:::step Average. $\fx{A \times D}$
$10 \times 0.25 = 2.5$ V
:::step Mean square. $\fx{A^2 \times D}$
$10^2 \times 0.25 = 100 \times 0.25 = 25$
:::step RMS.
$\sqrt{25} = 5$ V
:::answer $\ans{V_{\text{avg}} = 2.5\ \text{V},\ V_{\text{rms}} = 5\ \text{V}}$
**Rule:** pulse of height $A$, duty cycle $D$: average $AD$, RMS $A\sqrt{D}$. A "half-wave rectified square wave" of 2 A ($D = \tfrac12$) has RMS $2\sqrt{1/2} = \sqrt2$ A.
:::more **Why the root of D?** The heat is a quarter: $25$ instead of 100; to make this heat, a steady voltage of 5 V is enough, as heat goes with the square.

**Wrong turns**
- rms = 2.5: only for the average.
- $\sqrt{10}\times0.25$.

**In converters:** switch current $I\sqrt D$, diode current $I\sqrt{1 - D}$, output voltage DV: these three lines answer half of all chopper questions.

**Example:** 20 A with D = 0.25: MOSFET rms 10 A, average 5 A: losses with $R_{on}$ use 10, losses with a fixed drop (diode, IGBT) use 5. That difference is asked again and again.

**Dimming an LED:** at D = 0.25 it gives a quarter of the light.
:::remember **avg = AD, rms = A√D.**
```

![A pulse train of height A that is on for a fraction D of each period (D = ¼ here). The average is AD and the RMS is A√D, which is higher](fig:sg1-duty-pulse)

**Why the RMS is above the average here.** With $D = \tfrac14$: average $= A/4$ but RMS $= A/2$. Squaring favours the tall parts: a short burst of 10 V heats a resistor much more than a long trickle of 2.5 V. The RMS is never below the size of the average; the two are equal only for a flat DC.

```example Unequal halves
A current is $\given{+6}$ A for one quarter of each period and $\given{-2}$ A for the other three quarters. Find the average and RMS.
:::given $+6$ A for $\tfrac14$; $-2$ A for $\tfrac34$
:::find $I_{\text{avg}}$, $I_{\text{rms}}$
:::idea Average zero still heats.
:::step Average.
$6 \times \tfrac14 + (-2) \times \tfrac34 = 1.5 - 1.5 = 0$
:::step Mean square.
$36 \times \tfrac14 + 4 \times \tfrac34 = 9 + 3 = 12$
:::step RMS.
$\sqrt{12} = 2\sqrt3 \approx 3.46$ A
:::answer $\ans{I_{\text{avg}} = 0,\ I_{\text{rms}} = 2\sqrt3 \approx 3.46\ \text{A}}$
A zero average does not mean zero heating ✓.
:::more **Why average zero?** Large and short on one side, small and long on the other: equal areas: $6\times1 = 2\times3$.

**Wrong turns**
- "Average 0, so no heating."
- $\sqrt{6^2 + 2^2}$ without shares.
- $\frac{6 + 2}{2} = 4$.

**Where does it occur?** In the capacitor of a chopper: its average current must be zero in steady state, but its rms heats it: electrolytic capacitors die of this **ripple current**. And in transformer windings: no dc allowed, but much rms.

**Shortcut for two levels with average zero:** rms = $\sqrt{a\,b}$ with the two sizes: $\sqrt{6\times2} = \sqrt{12}$ ✓: a pretty rule (try it with ±a: gives a ✓).
:::remember **Rms is never zero for a live signal.**
```

## Waveforms made from a sine

For pieces of a sine wave we need the area under $\sin^2$. From $\cos 2\theta = 1 - 2\sin^2\theta$ we get
$$\sin^2\theta = \frac{1 - \cos 2\theta}{2} \quad\Rightarrow\quad \int\sin^2\theta\,d\theta = \frac{\theta}{2} - \frac{\sin 2\theta}{4}$$
Over any whole half cycle (0 to $\pi$) the $\sin 2\theta$ term is zero at both ends, so the area is just $\pi/2$: half the width. That is the picture of Topic 5 again: $\sin^2$ and $\cos^2$ swing between 0 and 1 and average exactly $\tfrac12$.

![cos ωt (dashed) and cos²ωt (solid): the humps above ½ fill the dips below, so the average of the square is ½](fig:sg1-cos-squared)

**RMS of a sine.** Mean square of $A\sin\omega t$ $= A^2 \times \tfrac12$, so $X_{\text{rms}} = A/\sqrt2 \approx 0.707A$. For the 230 V mains, $230$ V is the RMS, and the peak is $230 \times \sqrt2 \approx 325$ V.

**Average of a sine.** Over a full period the positive half cancels the negative half: average 0. So for a sine we also quote the average over **one half cycle**. Area of one hump: $\int_0^{\pi}A\sin\theta\,d\theta = A[-\cos\theta]_0^{\pi} = A(1 + 1) = 2A$. Spread over the half cycle (width $\pi$): $2A/\pi \approx 0.637A$.

**Rectified sines.**
- **Full-wave** $|A\sin\omega t|$: every half cycle is a positive hump, period $\pi$, so the average is $2A/\pi$. Squaring removes the sign, so $x^2$ is **the same** as for the plain sine, and the RMS stays $A/\sqrt2$.
- **Half-wave**: one hump (area $2A$) in each period $2\pi$, the other half is zero. Average $= 2A/2\pi = A/\pi \approx 0.318A$. Its mean square is half that of the full sine (only half the time is "on"), $\tfrac12 \times A^2/2 = A^2/4$, so RMS $= A/2$.

![Left: half-wave rectified sine, one hump per period 2π, average Vm/π. Right: full-wave rectified sine, two humps per 2π, average 2Vm/π](fig:sg1-rectified)

```example Worked example 4: RMS of a half-wave rectified sine
$v(\theta) = V_m\sin\theta$ for $0 < \theta < \pi$ and 0 for $\pi < \theta < 2\pi$. Find the RMS value.
:::given one period $2\pi$ (in angle $\theta = \omega t$)
:::find $V_{\text{rms}}$
:::idea Half the time, half the heat, so the rms goes by √2.
:::step Area under $v^2$ in the "on" half. $\fx{\sin^2\theta = (1 - \cos2\theta)/2}$
$\int_0^{\pi} V_m^2\sin^2\theta\,d\theta = V_m^2 \int_0^{\pi} \dfrac{1 - \cos 2\theta}{2}\,d\theta$
$= V_m^2\left[\dfrac{\theta}{2} - \dfrac{\sin 2\theta}{4}\right]_0^{\pi} = V_m^2 \times \dfrac{\pi}{2}$
:::step Divide by the period $2\pi$.
mean square $= \dfrac{V_m^2\,\pi/2}{2\pi} = \dfrac{V_m^2}{4}$
:::step Square root.
$V_{\text{rms}} = V_m/2$
:::answer $\ans{V_{\text{rms}} = V_m/2}$
**Quick way:** the full sine has mean square $V_m^2/2$; keeping only half the time halves it to $V_m^2/4$.
:::more **Three relatives**

| | average | rms |
|---|---|---|
| sine | 0 | 0.707 Vm |
| half wave | Vm/π = 0.318 | **0.5** |
| full wave | 2Vm/π = 0.637 | 0.707 |

**Wrong turns**
- $\dfrac{0.707}{2} = 0.354$: half the time means half the **square**: divide by √2.

**Form factor:** $\dfrac{0.5}{0.318} = 1.57$: a cheap multimeter with one diode and a scale for sines uses the factor 2.22: so it shows wrong values for other waveforms.

**Diode heating:** its rms current decides the wire, its average the drop loss.

**A lamp behind a diode:** half the power: $230\times0.707 = 163$ V rms: glows weakly, lives very long.
:::remember **Half wave: V_m/2.**
```

```example A sine switched on half way through each hump
A controlled rectifier passes $v = V_m\sin\theta$ only from $\theta = \pi/2$ to $\pi$ in each period of $2\pi$, and gives 0 at all other times. Find its RMS value.
:::given "on" from $\pi/2$ to $\pi$; period $2\pi$
:::find $V_{\text{rms}}$
:::idea Half of each hump is half of its area under the square, by symmetry.
:::step Area under $\sin^2$ from $\pi/2$ to $\pi$. $\fx{\int\sin^2 = \tfrac{\theta}{2} - \tfrac{\sin 2\theta}{4}}$
at $\pi$: $\tfrac{\pi}{2} - \tfrac{\sin 2\pi}{4} = \tfrac{\pi}{2} - 0$
at $\pi/2$: $\tfrac{\pi}{4} - \tfrac{\sin\pi}{4} = \tfrac{\pi}{4} - 0$
difference: $\tfrac{\pi}{2} - \tfrac{\pi}{4} = \tfrac{\pi}{4}$
:::step Mean square: multiply by $V_m^2$ and divide by the period $2\pi$.
$V_m^2 \times \tfrac{\pi}{4} \div 2\pi = \tfrac{V_m^2}{8}$
:::step Square root.
$V_{\text{rms}} = \tfrac{V_m}{\sqrt8} = \tfrac{V_m}{2\sqrt2} \approx 0.354V_m$
:::answer $\ans{V_{\text{rms}} = V_m/(2\sqrt2) \approx 0.354V_m}$
Sense check: this is exactly half of each half-wave hump, so its mean square is half of $V_m^2/4$, that is $V_m^2/8$ ✓.
:::more **Symmetry instead of integrals:** the hump of sin² has equal halves left and right of 90°: so firing at 90° takes away exactly half: mean square ÷ 2.

**Wrong turns**
- Voltage half: $0.25V_m$.
- Average and rms mixed: average: $\dfrac{V_m}{2\pi}(1 + \cos90°) = 0.159V_m$: also half of the half-wave average ✓ (0.318).

**In general:** $V_{rms} = \dfrac{V_m}{2}\sqrt{1 - \dfrac\alpha\pi + \dfrac{\sin2\alpha}{2\pi}}$: α = 90°: $\sqrt{\frac12}$ ✓.

**A light dimmer** with a TRIAC does this in both half cycles: mean square $\dfrac{V_m^2}{4}$: rms 0.5 Vm: half the power of the lamp at 90°.

**Special angles:** 90° always gives the half: learn it.
:::remember **V_m/2 ÷ √2.**
```

## Sawtooth and triangle waves

A **sawtooth** rises in a straight line from 0 to $A$, drops back, and repeats. The whole period is one ramp piece from 0 to $A$: average $A/2$ (the middle height), mean square $A^2/3$, RMS $A/\sqrt3 \approx 0.577A$.

A **triangle** from $-A$ to $+A$ is made of ramp pieces each going from $-A$ to $A$ (or back). Use the ramp rule with $a = -A$, $b = A$: mean square $= \dfrac{A^2 + (-A)(A) + A^2}{3} = \dfrac{A^2}{3}$. So it has the **same** RMS, $A/\sqrt3$, with average 0. A triangle from 0 to $A$ (rising and falling) is also all ramps from 0 to $A$, so again RMS $A/\sqrt3$ and average $A/2$.

![Left: sawtooth from 0 to A, average A/2, RMS A/√3. Right: triangle from −A to A, average 0, RMS still A/√3 because every piece is a straight ramp of the same kind](fig:sg1-saw-tri)

```example A sawtooth and a triangle
(a) A sawtooth voltage rises from 0 to $\given{12}$ V in each period. (b) A triangular voltage swings between $\given{-9}$ V and $\given{+9}$ V. Find the RMS of each.
:::given (a) ramp 0 → 12; (b) ramps between −9 and 9
:::find $V_{\text{rms}}$ of each
:::idea Each straight line has a third of its peak square.
:::step (a) Mean square of a ramp from 0 to $A$. $\fx{A^2/3}$
$12^2/3 = 144/3 = 48$
:::step (a) Root.
$\sqrt{48} = 4\sqrt3 \approx 6.93$ V
:::step (b) Ramp from $-9$ to $9$. $\fx{(a^2 + ab + b^2)/3}$
$(81 - 81 + 81)/3 = 27$
:::step (b) Root.
$\sqrt{27} = 3\sqrt3 \approx 5.20$ V
:::answer $\ans{(a)\ 4\sqrt3 \approx 6.93\ \text{V};\ (b)\ 3\sqrt3 \approx 5.20\ \text{V}}$
Both are "peak ÷ √3" ✓.
:::more **Why always the same √3?** A straight line spends its time evenly over all heights. The mean of x² over 0 … 1 is ⅓. Whether it goes up, down, or through zero is all the same.

**Wrong turns**
- peak/√2: that is for sines.
- (b) with 18 V (peak to peak).

**Sizes in order for the same peak:** square 1, sine 0.707, triangle 0.577 ✓: the "fuller" the shape, the larger the rms.

**(a) AC part alone:** average 6 V, rms 6.93: $\sqrt{48 - 36} = 3.46 = \dfrac{12}{2\sqrt3}$ ✓: ripple of a sawtooth: **peak to peak ÷ 2√3**: this formula gives the ripple rms in converters: $\Delta I/\sqrt{12}$.
:::remember **Sawtooth and triangle: peak/√3.**
```

## Standard results to remember

Every row below has been worked out above.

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

**Form factor of a sine, exactly:** $\dfrac{A/\sqrt2}{2A/\pi} = \dfrac{\pi}{2\sqrt2} = \dfrac{3.1416}{2.8284} \approx 1.11$. **Crest factor:** $\dfrac{A}{A/\sqrt2} = \sqrt2 \approx 1.414$. For a square wave both are 1 (it is "flat" in size). A large crest factor warns that the peaks are tall compared with the heating value.

## DC plus sinusoids: add the mean squares

When a waveform is a sum of a DC part and sinusoids, square it and see what each term does. Take $x = A_0 + A_1\cos\omega_1 t + A_2\cos\omega_2 t$:

$$x^2 = A_0^2 + A_1^2\cos^2\omega_1 t + A_2^2\cos^2\omega_2 t + 2A_0A_1\cos\omega_1 t + 2A_0A_2\cos\omega_2 t + 2A_1A_2\cos\omega_1 t\cos\omega_2 t$$

Now take the mean over a common period, term by term:
- $A_0^2$ stays $A_0^2$.
- $A_k^2\cos^2$ averages to $A_k^2/2$ (as shown above).
- $2A_0A_k\cos\omega_k t$ is a plain cosine: mean 0.
- The **cross term** $\cos\omega_1 t\cos\omega_2 t = \tfrac12[\cos(\omega_1 - \omega_2)t + \cos(\omega_1 + \omega_2)t]$ is two cosines; when $\omega_1 \ne \omega_2$ both have non-zero frequency, so the mean is 0.

![Left: cos t and cos 2t. Right: their product; the areas above the axis (green) and below (red) cancel over a period, so the cross term adds nothing to the mean square](fig:sg1-cross-terms)

Only the squares survive, so the mean squares simply add:

```formula
$$x(t) = A_0 + A_1\cos(\omega_1 t + \phi_1) + A_2\cos(\omega_2 t + \phi_2) + \dots \quad (\omega\text{'s all different})$$
$$\fx{X_{\text{rms}}^2 = A_0^2 + \frac{A_1^2}{2} + \frac{A_2^2}{2} + \dots}$$
In words: (DC)² plus (RMS of each sinusoid)². Never add the RMS values themselves.
```

It is like Pythagoras: two sides at right angles add as squares, not as lengths. Signals of different frequencies are "at right angles" to each other in this sense (their cross term averages to zero).

```example Worked example 3: DC plus AC in one wire
A wire carries $\given{6}$ A DC together with a sinusoidal current of peak $\given{8}$ A. Find the RMS current.
:::given $A_0 = 6$ A, sinusoid peak $A_1 = 8$ A
:::find $I_{\text{rms}}$
:::idea DC and AC heat independently.
:::step Mean square of the DC part.
$6^2 = 36$
:::step Mean square of the sinusoid. $\fx{A_1^2/2}$
$8^2/2 = 64/2 = 32$
:::step Add and take the square root.
$I_{\text{rms}}^2 = 36 + 32 = 68$
$I_{\text{rms}} = \sqrt{68} \approx 8.25$ A
:::answer $\ans{I_{\text{rms}} = \sqrt{68} \approx 8.25\ \text{A}}$
**Trap:** $6 + 8/\sqrt2 = 11.66$ A is wrong (RMS values do not add). **Estimate without a calculator:** $\sqrt{64} = 8$ and $\sqrt{81} = 9$, so $\sqrt{68}$ is a little above 8.
:::more **At right angles:** 6 and 5.66 add like the sides of a right-angled triangle: $\sqrt{6^2 + 5.66^2} = 8.25$ ✓.

**Wrong turns**
- $\sqrt{36 + 64} = 10$: the peak of the sine squared without the half.
- 11.66.

**Which instrument shows what?** PMMC: 6 A. Moving iron, thermal: 8.25 A. With a clamp meter for ac only: 5.66 A.

**What is the peak current?** 14 A; the lowest: −2 A.

**When does the mixed term vanish?** $2\times6\times8\cos\omega t$ has the average zero. For two sines of the **same** frequency it does not vanish: then use phasors.

**In dc link capacitors and chokes** this sum is done every day.
:::remember **√(A₀² + A₁²/2). Never add the rms values.**
```

```example DC and two harmonics
Find the RMS value of $x(t) = 2 + 3\cos t + 4\sin 2t$.
:::given DC 2; sinusoid of peak 3 at $\omega = 1$; sinusoid of peak 4 at $\omega = 2$ (different frequencies)
:::find $X_{\text{rms}}$
:::idea The same with more parts.
:::step DC part. $\fx{A_0^2}$
$2^2 = 4$
:::step First sinusoid. $\fx{A^2/2}$
$3^2/2 = 9/2 = 4.5$
:::step Second sinusoid (a sine is a shifted cosine, same rule).
$4^2/2 = 16/2 = 8$
:::step Add and take the root.
$4 + 4.5 + 8 = 16.5$
$\sqrt{16.5} \approx 4.06$
:::answer $\ans{X_{\text{rms}} = \sqrt{16.5} \approx 4.06}$
The mean square 16.5 is also the **power** of this signal in 1 Ω (Topic 5).
:::more **A receipt:** DC: whole square. Each sine: half. Then add, root last.

**Wrong turns**
- $\sqrt{4 + 9 + 16} = 5.4$.
- 2² halved as well.
- Different phases (sine, cosine) taken into account: unimportant at different frequencies.

**Same frequency instead:** $2 + 3\cos t + 4\sin t$: first $\sqrt{9 + 16} = 5$: $4 + 12.5 = 16.5$: here by chance the same, because sine and cosine are at right angles. With $3\cos t + 4\cos t = 7\cos t$: $4 + 24.5$: different. So check the frequency **and** the phase.

**Harmonic distortion:** if 3 is the fundamental and 4 the second harmonic: THD = 133%. For the mains one wants less than 5%.
:::remember **DC full square, each sine half its square.** Different frequencies only.
```

```watchout
The rule needs **different** frequencies. Two sinusoids of the **same** frequency must first be added into one sinusoid. Example: $3\sin\omega t + 4\sin\omega t = 7\sin\omega t$, RMS $7/\sqrt2 \approx 4.95$; adding mean squares would wrongly give $\sqrt{9/2 + 16/2} \approx 3.54$.
```

Why does it fail at the same frequency? The cross term becomes $\sin^2\omega t$, whose mean is $\tfrac12$, not 0. The two waves rise and fall together and reinforce each other. With different frequencies (say $6\sin\omega t + 8\sin 3\omega t$) the rule holds: $\sqrt{36/2 + 64/2} = \sqrt{50} \approx 7.07$.

## Effect of shifting and scaling

Let $y(t) = k\,x(t - T)$, where $T$ is any fixed delay.
- **Shift.** Over one period, $x(t - T)$ passes through exactly the same values as $x(t)$, only starting at a different point of the cycle. So the area and the area of the square are unchanged: same average, same RMS.
- **Scale by $k$.** The area is multiplied by $k$, so the average becomes $k\,X_{\text{avg}}$ (it can turn negative). The square becomes $k^2x^2$, so the mean square is multiplied by $k^2$ and the RMS by $\sqrt{k^2} = |k|$.

```remember
For $y(t) = k\,x(t - T)$:
- shifting in time ($T$) changes **nothing**: same average, same RMS;
- multiplying by $k$: average becomes $k \times X_{\text{avg}}$; RMS becomes $|k| \times X_{\text{rms}}$ (RMS is never negative).

So $y_{\text{avg}} = k\,x_{\text{avg}}$ always, but $y_{\text{rms}} = k\,x_{\text{rms}}$ only when $k \ge 0$.
```

```example A shifted, inverted and amplified waveform
A periodic voltage $x(t)$ has average $\given{1.5}$ V and RMS $\given{4}$ V. Find the average and RMS of $y(t) = -3x(t + 1)$.
:::given $X_{\text{avg}} = 1.5$ V, $X_{\text{rms}} = 4$ V; $k = -3$, shift 1
:::find $Y_{\text{avg}}$, $Y_{\text{rms}}$
:::idea Shifting changes nothing, a factor scales both.
:::step Shift: no effect.
still 1.5 V and 4 V
:::step Average scales by $k$.
$-3 \times 1.5 = -4.5$ V
:::step RMS scales by $|k|$.
$|-3| \times 4 = 3 \times 4 = 12$ V
:::answer $\ans{Y_{\text{avg}} = -4.5\ \text{V},\ Y_{\text{rms}} = 12\ \text{V}}$
Sense check: turning a waveform upside down flips its average but not its heating ✓.
:::more **Heat has no sign, charge has.** Turning the plug round changes the direction of the average; the heater does not notice.

**Wrong turns**
- rms = −12: never negative.
- Shift counted in the average.

**With an added constant:** $y = -3x + 2$: average $-4.5 + 2 = -2.5$; the rms cannot simply be added: use the ac part: $x_{ac}^2 = 16 - 2.25 = 13.75$; $\times9 = 123.75$; $+(-2.5)^2 = 130$: rms 11.4. A good exercise: the ac part is what stays when you shift the height.

**Time scaling** x(2t): average and rms unchanged: only the period is halved.
:::remember **Average × k, rms × |k|.**
```

## How the exam asks it

```remember
- Average = area ÷ period; RMS = √(area under $x^2$ ÷ period); mean square = power in 1 Ω; RMS = the DC that gives the same heat.
- Piece by piece: flat $A$ → $A^2$; ramp $a \to b$ → $(a^2 + ab + b^2)/3$; weight by fraction of the period.
- Sine: RMS $A/\sqrt2$; half-wave: avg $A/\pi$, RMS $A/2$; full-wave: avg $2A/\pi$, RMS $A/\sqrt2$; sawtooth and triangle: RMS $A/\sqrt3$; pulse: avg $AD$, RMS $A\sqrt D$.
- Form factor of a sine 1.11; crest factor $\sqrt2$.
- DC + sinusoids of different frequencies: add the mean squares. Same frequency: combine first.
- Time shift changes nothing; scaling by $k$ scales the average by $k$ and the RMS by $|k|$.
```

**Typical GATE-style question:** The rms value of v(t) = 3 + 4 sin ωt is (A) 5 (B) 7 (C) √17 (D) 5.83. Answer: (C), because 9 + 16/2 = 17.
