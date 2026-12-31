## How "big" is a signal?

A signal that lasts a short time (a pulse, a decaying transient) and a signal that goes on for ever (the mains voltage) need different measures of size. For the first we add up its **energy**; for the second we take its average **power**. The ideas come straight from circuits.

Think of two ways to pay for electricity. A one-time job (boiling one kettle) is best described by the **total energy** it took: 0.1 kWh, done. A heater that runs all winter is best described by its **rate**, its power: 2 kW. Asking for the "total energy" of the heater over all time is useless (it keeps growing), and asking for the "average power" of the one kettle over all of history is useless too (it is practically zero). Signals are the same.

## Where the formulas come from

Let $x(t)$ be a voltage across a $1\ \Omega$ resistor. The power in the resistor at time $t$ is $\dfrac{x^2(t)}{1} = x^2(t)$ watt. Adding up power over all time gives energy; dividing energy by time gives average power. A $1\ \Omega$ load is used so that the size measure depends only on the signal, not on the load. (For a current signal, $i^2 \times 1\ \Omega$ gives the same.)

Two steps, then, to get the energy:
1. **Square** the signal. This makes every value positive (a negative voltage heats a resistor just as well as a positive one) and gives the power at each instant.
2. **Take the area** under the squared signal. Area = (power) × (time) added up over all time = energy.

![Left: a pulse of height 3 and width 2; squared, it is height 9 and width 2, area 18. Right: exp(−2t) squared is exp(−4t), whose area is ¼](fig:sg1-energy-area)

For average power, we take the energy inside a time window from $-T$ to $T$ (length $2T$), divide by the length $2T$, and let the window grow without limit.

```definition
**Energy** of a signal (in joule for a 1 Ω load):
$$E = \int_{-\infty}^{\infty} |x(t)|^2\,dt \qquad\qquad E = \sum_{n=-\infty}^{\infty} |x[n]|^2 \ \text{(discrete)}$$

**Average power** (in watt for a 1 Ω load): the energy per second, averaged over a very long time:
$$P = \lim_{T \to \infty} \frac{1}{2T}\int_{-T}^{T} |x(t)|^2\,dt \qquad\qquad P = \lim_{N \to \infty} \frac{1}{2N + 1}\sum_{n=-N}^{N} |x[n]|^2$$

$|x|^2$ is the square of the size; for a real signal it is just $x^2$.
```

In the discrete formula, the window from $-N$ to $N$ holds $2N + 1$ samples (the $N$ negative ones, the $N$ positive ones and $n = 0$), so we divide by $2N + 1$. Each sample counts as "one unit of time".

### Energy signals, power signals, and neither

Now ask: what happens to $P$ if the energy $E$ is a finite number? The energy inside any window can never be more than $E$. So
$$P = \lim_{T\to\infty}\frac{\text{(energy in the window)}}{2T} \le \lim_{T\to\infty}\frac{E}{2T} = 0$$
A fixed amount spread over an endless time gives **zero per second**, like one kettle averaged over all of history.

And if $P$ is a finite number that is **not** zero? Then the energy in a window of length $2T$ is about $P \times 2T$, which grows without limit as the window grows. So $E = \infty$, like the heater's total energy over all time.

![Three kinds: a pulse (energy signal, E finite, P = 0); a cosine that goes on for ever (power signal, P finite, E infinite); a growing exponential (neither: both infinite)](fig:sg1-energy-power-classes)

```definition
- **Energy signal:** finite, non-zero energy, $0 < E < \infty$. Then its power is **zero** (finite energy spread over infinite time). Examples: a pulse, $e^{-2t}u(t)$, $e^{-|n|}$.
- **Power signal:** finite, non-zero power, $0 < P < \infty$. Then its energy is **infinite**. Examples: $\cos t$, $u(t)$, every periodic signal (except zero).
- **Neither:** some signals have infinite energy **and** infinite power: $e^{t}u(t)$ (grows without limit), the ramp $r(t)$, $n\,u[n]$.

A signal cannot be both an energy and a power signal.
```

The last line follows from the two arguments above: finite energy forces $P = 0$, and non-zero power forces $E = \infty$. So no signal can have both finite energy and non-zero finite power.

**Why "neither" happens.** For $r(t) = t\,u(t)$, the energy in the window $0$ to $T$ is $\int_0^T t^2\,dt = T^3/3$. Divide by $2T$: power $= T^2/6$, which still grows without limit as $T$ grows. A signal that keeps **growing** gives more energy per second the longer we wait, so even the power is infinite. The same holds for $e^{t}u(t)$ (its square $e^{2t}$ grows even faster) and for $n\,u[n]$.

### Power of a periodic signal

A periodic signal is the same in every period, so it is a power signal. And we do not need the endless limit to find its power. Take a window that holds exactly $N$ whole periods, each of length $T_0$. Every period holds the same energy, call it $E_0$. So the window holds $N E_0$ in a time $N T_0$:
$$P = \frac{N E_0}{N T_0} = \frac{E_0}{T_0}$$
The $N$ cancels. **The average over one period is the average over all time.** Like a salary paid every month: the yearly average per month is just one month's pay.

**Power of $A\cos(\omega t + \phi)$, by integrating.** Use $\cos^2\theta = \tfrac12 + \tfrac12\cos 2\theta$ (from $\cos 2\theta = 2\cos^2\theta - 1$). Over one period $T_0 = 2\pi/\omega$:
$$\int_0^{T_0} A^2\cos^2(\omega t + \phi)\,dt = A^2\int_0^{T_0}\tfrac12\,dt + A^2\int_0^{T_0}\tfrac12\cos(2\omega t + 2\phi)\,dt$$
The first part is $A^2 \times \tfrac12 \times T_0$. The second part is the area of a cosine over **two whole cycles** of itself (it runs at $2\omega$), and the area of a whole cosine cycle is zero (the part above the axis cancels the part below). So the energy per period is $A^2T_0/2$, and dividing by $T_0$:

$$P = \frac{A^2}{2}$$

![cos ωt (dashed) and cos²ωt (solid). cos² swings between 0 and 1 around the red line ½; the green humps above ½ exactly fill the orange dips below, so its average is ½](fig:sg1-cos-squared)

Notice that $\omega$ and $\phi$ vanished: a faster or shifted cosine has the same power. Only the amplitude matters.

- **DC** of value $A$: $x^2 = A^2$ all the time, so $P = A^2$.
- **Square wave** $\pm A$: $x^2 = A^2$ all the time (the sign is lost in squaring), so $P = A^2$.

```remember
**Power of a periodic signal:** average over one period is enough:
$$\fx{P = \frac{1}{T_0}\int_{T_0} x^2(t)\,dt}$$
- $A\cos(\omega t + \phi)$: $P = A^2/2$ (whatever $\omega$ and $\phi$ are).
- A constant $A$ (DC): $P = A^2$.
- Square wave $\pm A$: $P = A^2$.
```

```example Power of a cosine with a phase
Find the average power of $x(t) = \given{8}\cos(30t + 45°)$ in a 1 Ω resistor.
:::given $A = 8$; $\omega = 30$ rad/s and $\phi = 45°$ do not matter
:::find $P$
:::idea Squared, a sine is on average half as high.
:::step $\fx{P = A^2/2}$
$P = 8^2/2$
$= 64/2 = 32$
:::answer $\ans{P = 32\ \text{W}}$
Sense check: the peak power is $8^2 = 64$ W (at the crests) and the lowest is 0 (at the zero crossings); the average sits half way ✓.
:::more **Not needed:** 30 rad/s and 45°. The examiner gives them to see whether you know that.

**Wrong turns**
- 64: peak power.
- $\dfrac{8}{\sqrt2} = 5.66$: this is the rms; its square is 32 ✓.
- "Power = energy ÷ time, and the energy is infinite": right, but the time too: the quotient is finite: a **power signal**.

**In a resistor of 4 Ω** with 8 V peak: $32/4 = 8$ W.

**Complex exponential:** $8e^{j30t}$: size always 8: power 64: twice as much, for it consists of two parts (cos and j sin) with 32 each.

**Sum of two sines** of different frequency: add the powers. Same frequency: first add as phasors, then square.
:::remember **P = A²/2.** Frequency and phase do not matter.
```

For a DC plus a cosine, such as $3 + 4\cos 10t$, square it: $9 + 24\cos 10t + 16\cos^2 10t$. Over a period the middle term averages to zero (a whole cosine cycle), and the last averages to $16/2 = 8$. So $P = 9 + 8 = 17$ W. Topic 6 shows that this "add the powers of the parts" rule holds for any sinusoids of **different** frequencies.

## Worked examples on energy

**A useful pattern first.** For $x(t) = Ae^{-at}u(t)$ with $a > 0$, square it: $A^2e^{-2at}$ for $t > 0$. Its area from 0 to $\infty$:
$$E = A^2\int_0^{\infty}e^{-2at}\,dt = A^2\left[\frac{e^{-2at}}{-2a}\right]_0^{\infty} = A^2\left(0 - \frac{1}{-2a}\right) = \frac{A^2}{2a}$$
The decaying exponential has finite energy even though it never quite reaches zero, because it shrinks fast enough.

```example Worked example 1: energy of a decaying exponential
Find the energy of $x(t) = e^{-2t}u(t)$.
:::given $x(t) = e^{-2t}$ for $t > 0$, zero before
:::find $E$
:::idea A dying signal has finite energy.
:::step Square it. $\fx{E = \int x^2\,dt}$
$x^2(t) = (e^{-2t})^2 = e^{-4t}$ for $t > 0$
:::step Integrate from 0 to ∞.
$E = \int_0^{\infty} e^{-4t}\,dt = \left[\dfrac{e^{-4t}}{-4}\right]_0^{\infty}$
at ∞: $e^{-\infty} = 0$; at 0: $e^{0} = 1$
$E = 0 - \left(\dfrac{1}{-4}\right) = \dfrac14$
:::answer $\ans{E = \tfrac14\ \text{J}}$ (an energy signal, so $P = 0$)
**Remember the pattern:** $e^{-at}u(t)$ has $E = \dfrac{1}{2a}$ for $a > 0$. With $a = 2$: $1/4$. ✓
:::more **Why 2a below?** Squaring doubles the speed of dying: $e^{-2t}$ → $e^{-4t}$; the area of a dying exponential is 1 over its speed: ¼.

**Wrong turns**
- $\frac12$: forgot to square.
- $\left(\frac12\right)^2 = \frac14$: right by luck here (a = 2)! With a = 3: $\frac16$, not $\frac19$: so do not trust this way.

**How fast is it there?** After 1 s: $1 - e^{-4} = 98\%$ of the energy has come.

**With height A:** $\dfrac{A^2}{2a}$. Two-sided $e^{-a|t|}$: double: $\dfrac1a$.

**Without u(t)** ($e^{-2t}$ for all time): for negative times it grows without end: neither energy nor power signal: both infinite.

**As a circuit:** a capacitor that discharges through R: energy $\frac12CV^2$ ✓ the same integral.
:::remember **e^(−at)u(t): E = 1/2a.**
```

```example Worked example 2: energy of a rectangular pulse
A pulse has height $\given{3}$ V from $t = 0$ to $t = \given{2}$ s and is zero elsewhere. Find its energy.
:::given height 3, duration 2 s
:::find $E$
:::idea Height squared times length.
:::step Square of the height.
$x^2 = 3^2 = 9$
:::step Times the duration (area of a rectangle).
$E = 9 \times 2 = 18$
:::answer $\ans{E = 18\ \text{J}}$
**Rule:** a pulse of height $A$ and width $T$ has $E = A^2T$.
:::more **In units:** 3 V on 1 Ω: 9 W for 2 s: 18 J ✓: nothing else than power × time.

**Wrong turns**
- $3\times2 = 6$: that is the area.
- $\frac12$ in front: no capacitor here.

**Change one thing**
- twice as long: 36
- twice as high: 72
- moved, turned round, upside down: still 18

**Is its power zero?** Energy ÷ endless time = 0: an **energy signal**. A pulse that repeats every 5 s has the average power $18/5 = 3.6$ W: then it is a power signal.

**Spectrum:** the same 18 J (times 2π) are in the frequency domain: Parseval: often the only easy way to find $\int\text{sinc}^2$.
:::remember **E = A²T.**
```

**Energy of a ramp piece.** Take a straight piece rising from 0 to height $A$ over a time $T$: $x(t) = At/T$ for $0 < t < T$. Its square is $A^2t^2/T^2$, a curve that hugs the floor at first and rises steeply at the end.
$$E = \int_0^T \frac{A^2t^2}{T^2}\,dt = \frac{A^2}{T^2}\left[\frac{t^3}{3}\right]_0^T = \frac{A^2}{T^2}\cdot\frac{T^3}{3} = \frac{A^2T}{3}$$
That is exactly **one third** of the box $A^2 \times T$. A falling piece (from $A$ down to 0) is the mirror image, so it has the same energy.

![A ramp x = At/T from 0 to A over time T, and its square x² = A²t²/T². The area under the square is one third of the box A² × T](fig:sg1-ramp-energy)

```example Worked example 3: energy of a trapezoid
Find the energy of $x(t) = r(t - 1) - r(t - 2) - r(t - 3) + r(t - 4)$ (rises from 0 to 1 between $t = 1$ and 2, stays 1 until 3, falls to 0 at 4).
:::given ramp up 1 s, flat 1 s at height 1, ramp down 1 s
:::find $E$
:::idea Cut it into flat parts and ramps.
:::step Energy of the flat part (rectangle). $\fx{A^2T}$
$1^2 \times 1 = 1$
:::step Energy of the rising part: on it $x = \tau$ for $\tau$ from 0 to 1.
$\int_0^1 \tau^2\,d\tau = \left[\dfrac{\tau^3}{3}\right]_0^1 = \dfrac13$
:::step The falling part is a mirror image, so the same.
$\dfrac13$
:::step Add.
$E = 1 + \dfrac13 + \dfrac13 = \dfrac53$
:::answer $\ans{E = \tfrac53}$
**Useful fact:** a ramp from 0 to height $A$ over time $T$ has energy $A^2T/3$ (one third of the rectangle).
:::more **Three pieces, three small sums.** Each piece may be moved to 0 and turned round, as this does not change energy.

**Wrong turns**
- Ramp with ½: that is its area. Energy: ⅓.
- Putting the four ramps in one bracket, squaring and multiplying out: a page of work and many chances for mistakes.

**Compare:** full rectangle of 3 s: 3; trapezium $\frac53$: a little more than half ✓ plausible.

**General ramp from a to b:** $\dfrac{a^2 + ab + b^2}{3}T$. With a = 0: $\dfrac{b^2T}{3}$ ✓. This formula also gives the rms of all straight-line currents in converters: learn it once for both subjects.

**With height 2:** 4 times: $\frac{20}{3}$.
:::remember **Ramp: A²T/3.**
```

```example A triangular pulse
A triangle rises in a straight line from 0 to $\given{4}$ V in $\given{2}$ s and falls back to 0 in the next 2 s. Find its energy.
:::given two ramp pieces, each of height $A = 4$ and length $T = 2$ s
:::find $E$
:::idea Two ramps.
:::step One ramp piece. $\fx{A^2T/3}$
$4^2 \times 2/3 = 16 \times 2/3 = 32/3$
:::step Two pieces (rise and fall have equal energy).
$2 \times 32/3 = 64/3$
:::answer $\ans{E = 64/3 \approx 21.3\ \text{J}}$
Sense check: a full rectangle of height 4 and width 4 s would have $16 \times 4 = 64$ J; the triangle has one third of that ✓.
:::more **The third of the box:** a cone has a third of the volume of the cylinder: the same ∫x².

**Wrong turns**
- Area: $\frac12\times4\times4 = 8$; squared 64: no.
- Only one ramp: 32/3.

**Does the place of the top matter?** No: rise in 1 s and fall in 3 s: $\frac{16}{3}(1 + 3) = 21.3$ ✓ the same.

**As a voltage between −4 and +4** (going through zero): also a third of the peak square: so mean square is $\frac{16}{3}$ for every triangle that touches zero or is symmetric to it.

**Rms over the 4 s:** $\sqrt{21.3/4} = 2.31 = \dfrac{4}{\sqrt3}$ ✓.
:::remember **Triangle: a third of the rectangle.**
```

## How energy changes when the signal is shifted, scaled or reversed

Let $y(t) = A\,x(at + b)$, and let $x$ have energy $E_x$. Write the energy of $y$ and change the variable to the bracket, $\tau = at + b$ (take $a > 0$ first). Then $d\tau = a\,dt$, so $dt = d\tau/a$, and $\tau$ still runs over all time:
$$E_y = \int_{-\infty}^{\infty}A^2x^2(at + b)\,dt = A^2\int_{-\infty}^{\infty}x^2(\tau)\,\frac{d\tau}{a} = \frac{A^2}{a}E_x$$
For $a < 0$ the limits swap and bring a minus sign that turns $a$ into $|a|$. In plain words, each part does one job:

- the **shift** $b$ only moves the signal, so it vanished in the working;
- the **scale** $a$ changes how long the signal lasts: squeezed by $a$, it lasts $1/|a|$ as long, so it holds $1/|a|$ of the energy;
- the **height** $A$ squares into $A^2$.

![A unit pulse on 0 to 1 has energy 1. x(2t) lasts half as long: energy ½. 2x(2t − 1) is the same half-width pulse, twice as tall and moved: energy 4 × ½ = 2](fig:sg1-energy-scaling)

```remember
For $y(t) = A\,x(at + b)$ with energy $E_x$ for $x$:
$$\fx{E_y = \frac{A^2}{|a|}\,E_x}$$
- the shift $b$ and a reversal (negative $a$) change nothing;
- squeezing by $a$ shortens the signal, so the energy falls by $|a|$;
- multiplying the values by $A$ multiplies the energy by $A^2$.
```

```example Worked example 4: energy of 2x(2t − 1)
A signal $x(t)$ has energy $E$. Find the energy of $y(t) = 2x(2t - 1)$.
:::given $A = 2$, $a = 2$, $b = -1$
:::find $E_y$ in terms of $E$
:::idea Moving costs nothing, squeezing halves the energy, twice the height makes it four times.
:::step Shift by $b$: no change.
energy still $E$
:::step Compress by $a = 2$: divide by 2.
$E/2$
:::step Multiply values by $A = 2$: multiply by $2^2 = 4$.
$4 \times E/2 = 2E$
:::answer $\ans{E_y = 2E}$, so $c = 2.0$ (GATE 2024 Q53)
**Check with a pulse:** take $x$ = 1 on $(0, 1)$, $E = 1$. Then $2x(2t - 1)$ = 2 on $(0.5, 1)$: energy $2^2 \times 0.5 = 2$. ✓
:::more **Three questions, three factors:** moved? (1). Squeezed by a? (÷|a|). Higher by A? (×A²).

**Wrong turns**
- $2E\times2$: squeezing makes shorter: **less** energy.
- Height only × 2.
- Letting the −1 play a role.

**Test with a simple pulse,** as above: always possible, and safer than memory.

**When does the energy stay the same?** If $A^2 = |a|$: √2·x(2t): in wavelets one uses just this.

**For power signals** squeezing changes nothing: cos 2t has the same power as cos t: the average does not ask how fast. So first decide: energy or power?

**Turned round** (a = −2): the same: |a|.
:::remember **A²E/|a|.**
```

```example Stretching a signal
A signal $x(t)$ has energy $\given{6}$ J. Find the energy of $y(t) = 2x(t/4)$.
:::given $E_x = 6$ J, $A = 2$, $a = 1/4$
:::find $E_y$
:::idea Four times as long, twice as high.
:::step Stretch by 4: the signal lasts 4 times as long. $\fx{\div |a|}$
$6 \div \tfrac14 = 6 \times 4 = 24$
:::step Height doubled: $\times 2^2 = 4$.
$24 \times 4 = 96$
:::answer $\ans{E_y = 96\ \text{J}}$
Sense check with a pulse of height 1, width 6 ($E = 6$): $y$ is height 2, width 24, energy $4 \times 24 = 96$ ✓.
:::more **Careful with ¼:** a = ¼ means **longer**: dividing by a quarter is multiplying by 4.

**Wrong turns**
- $6\times4\div4 = 6$: treated as squeezed.
- $6\times2\times4 = 48$: height not squared.

**In a sentence:** "four times as long, twice as high: four times the time, four times the power: sixteen times the energy": $6\times16 = 96$ ✓: no formula.

**Turn it round:** which A keeps 6 J with x(t/4)? $A^2\times4 = 1$: A = ½.

**Practical meaning:** radar: a long weak pulse can carry as much energy as a short strong one: the transmitter need not be so powerful. What counts for the range is the energy.
:::remember **A²E/|a| with a = ¼.**
```

## Worked examples on power

```example Worked example 5: power of the unit step
Find the power of $u(t)$.
:::given $x(t) = 1$ for $t > 0$, $0$ for $t < 0$
:::find $P$
:::idea It is on for half of all time.
:::step Energy between $-T$ and $T$: only the part from 0 to $T$ counts.
$\int_{-T}^{T} u^2(t)\,dt = \int_0^{T} 1\,dt = T$
:::step Divide by the total time $2T$. $\fx{P = \lim \frac{1}{2T}\int_{-T}^{T}x^2}$
$P = \dfrac{T}{2T} = \dfrac12$
:::answer $\ans{P = \tfrac12\ \text{W}}$; $u(t)$ is a power signal (its energy is infinite).
The step is "on" for half of all time, so it has half the power of the constant 1.
:::more **Half of eternity:** the step was off for all the past, on for all the future.

**Wrong turns**
- P = 1: only the time from 0 on: the average must go over **all** time.
- E = ½.

**Compare**

| signal | power |
|---|---|
| constant 1 | 1 |
| u(t) | ½ |
| sin t | ½ |
| sin t · u(t) | ¼ |

**And r(t)?** Energy infinite, power infinite: neither nor. $e^{-t}u(t)$: energy ½.

**The three boxes:** ends or dies → energy signal. Goes on with limited size → power signal. Grows without limit → neither. With this sentence you can sort any signal in some seconds.
:::remember **P = ½; E infinite.**
```

![The window from −T to T has length 2T; the step fills only the right half, so the energy inside is T and the power is T/2T = ½ for any window](fig:sg1-power-window)

The same idea gives a quick rule for one-sided sinusoids: $\sin(\omega_0 n)u[n]$ is on for half of all time, so its power is half of $\tfrac12$, that is $\tfrac14$: a **power** signal. Likewise $e^{-|n|}$ falls fast on both sides, so its energy is finite: an **energy** signal. And $n\,u[n]$ grows without limit: **neither**.

## Discrete signals: adding up squares

For a discrete signal the "area" is a **sum**: square every sample and add.

```example Energy of a short list
Find the energy of $x[n] = \{2, -1, 3\}$ at $n = 0, 1, 2$ (zero elsewhere).
:::given three non-zero samples
:::find $E$
:::idea In discrete time energy is only: square and add.
:::step Square each sample. $\fx{E = \sum x^2[n]}$
$2^2 = 4$, $(-1)^2 = 1$, $3^2 = 9$
:::step Add.
$4 + 1 + 9 = 14$
:::answer $\ans{E = 14}$
The negative sample adds energy too; squaring removes its sign.
:::more **Like adding up small bills:** 4 + 1 + 9.

**Wrong turns**
- $(2 - 1 + 3)^2 = 16$: first square, then add.
- $-1$ as −1.

**Moving the list** or reading it backwards: still 14. Putting zeros between the samples: still 14 (while stretching a continuous signal changes its energy!).

**With the sum:** $X(0) = \sum x[n] = 4$ is the DC value of its spectrum; energy is something else.

**Parseval for the DFT:** $\dfrac13\sum|X[k]|^2 = 14$ ✓: $X[0] = 4$, $X[1] = 2 - e^{-j120°} + 3e^{-j240°} = 1 + j3.46$ (size² 13), $X[2]$ the same size: $\dfrac{16 + 13 + 13}{3} = 14$.
:::remember **E = Σx²[n].**
```

**An endless list: the geometric series.** For $x[n] = a^n u[n]$ with $|a| < 1$, the squares are $1, a^2, a^4, a^6, \dots$: each is the one before times $r = a^2$. Call the sum $S = 1 + r + r^2 + r^3 + \dots$. Multiply by $r$: $rS = r + r^2 + r^3 + \dots$, the same list without the first 1. Subtract: $S - rS = 1$, so

$$S = \frac{1}{1 - r} \qquad (|r| < 1)$$

So the energy of $a^n u[n]$ is $\dfrac{1}{1 - a^2}$.

```example Energy of a decaying sequence
Find the energy of $x[n] = (0.6)^n u[n]$.
:::given $a = 0.6$
:::find $E$
:::idea The squares also shrink by a fixed factor.
:::step Ratio of the squares. $\fx{r = a^2}$
$r = 0.6^2 = 0.36$
:::step Geometric series. $\fx{1/(1 - r)}$
$E = 1/(1 - 0.36) = 1/0.64$
:::step Divide.
$1/0.64 = 1.5625$
:::answer $\ans{E = 1.5625}$
Sense check: the first sample alone gives 1, the next $0.36$, then $0.13$; the total is a little more than $1 + 0.36 + 0.13 = 1.49$ ✓.
:::more **Each new sample brings 36% of the energy before:** 1 + 0.36 + 0.13 + 0.05 + … = 1.56.

**Wrong turns**
- $\dfrac{1}{1 - 0.6} = 2.5$: this is the **sum**, not the energy.
- $\dfrac{1}{2a}$: belongs to continuous time.

**When is it finite?** |a| < 1. For a = 1 it is the step: endless energy, power ½. For a = −0.6: also 1.5625: signs do not matter.

**How many samples have 99%?** $0.36^N = 0.01$: N ≈ 4.5: five samples: so a computer needs to keep only five numbers.

**Starting at n = 2:** $0.36^2\times1.5625 = 0.2025$: the tail alone: a small variation that is often asked.
:::remember **E = 1/(1 − a²).**
```

The two-sided $e^{-|n|}$ works the same way: $E = 1 + 2(e^{-2} + e^{-4} + \dots) = 1 + \dfrac{2e^{-2}}{1 - e^{-2}} \approx 1.31$, finite, so an energy signal.

```example Worked example 6: comparing two sampled signals
$x_1(t) = |t|$ and $x_2(t) = 1 - |t|$ for $-1 \le t \le 1$ (zero outside) are sampled every $T_s = 0.25$ s. Which sampled signal has more energy?
:::given samples at $t = -1, -0.75, \dots, 0.75, 1$ (nine samples)
:::find $E_1 = \sum x_1^2[n]$ and $E_2 = \sum x_2^2[n]$
:::idea The samples see only points, and they catch the high ends of |t|.
:::step Values of $x_1 = |t|$.
$1, 0.75, 0.5, 0.25, 0, 0.25, 0.5, 0.75, 1$
:::step Squares and sum. $\fx{E = \sum x^2[n]}$
$1 + 0.5625 + 0.25 + 0.0625 + 0 + 0.0625 + 0.25 + 0.5625 + 1$
$= 2 \times (1 + 0.5625 + 0.25 + 0.0625) = 2 \times 1.875 = 3.75$
:::step Values of $x_2 = 1 - |t|$.
$0, 0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25, 0$
:::step Squares and sum.
$1 + 2 \times (0.5625 + 0.25 + 0.0625) = 1 + 2 \times 0.875 = 2.75$
:::answer $\ans{E_1 = 3.75 > E_2 = 2.75}$
The continuous signals have equal energy ($2/3$ each), but the samples do not: $x_1$ has two samples at the full height 1, $x_2$ only one.
:::more **Where does the difference come from?** At the edges ±1 the first signal has full height, the second zero; in the middle just reversed. But the middle is **one** sample, the edges are two.

**Wrong turns**
- "The energies are equal, since the curves have equal energy."
- Counting 8 samples instead of 9: from −1 to 1 in steps of 0.25: $\dfrac{2}{0.25} + 1 = 9$: fence posts!

**With finer sampling** the difference gets smaller: energy × T: $3.75\times0.25 = 0.94$ and $2.75\times0.25 = 0.69$: both go to 0.667.

**As an integral:** $T\sum x^2\approx\int x^2dt$: the sample sum is a rough integral: with ends counted half it would be the trapezoidal rule: then both give 0.6875 ✓ the same.
:::remember **Samples need not have the energy ratio of the curves.**
```

![x₁ = |t| sampled every 0.25 s has two samples of height 1 (at both ends); x₂ = 1 − |t| has only one (in the middle)](fig:sg1-sampled-tri)

Why are the continuous energies equal? Each continuous signal is made of two ramp pieces of height 1 and length 1, so each has $2 \times 1^2 \times 1/3 = 2/3$. The sampling treats the end points differently, and that is the whole trick of the question.

## How the exam asks it

```remember
- $E = \int x^2\,dt$ (or $\sum x^2[n]$); $P$ = long-time average of $x^2$.
- Energy signal: $0 < E < \infty$, $P = 0$. Power signal: $0 < P < \infty$, $E = \infty$. Some are neither ($e^{t}u(t)$, $r(t)$, $n\,u[n]$).
- Periodic signals are power signals: $P = \frac{1}{T_0}\int_{T_0}x^2$; $A\cos(\cdot)$ gives $A^2/2$; DC $A$ gives $A^2$; $u(t)$ gives ½.
- $Ae^{-at}u(t)$: $E = A^2/2a$. Pulse: $A^2T$. Ramp to $A$ over $T$: $A^2T/3$. $a^nu[n]$: $1/(1 - a^2)$.
- Energy of $A\,x(at + b)$ is $A^2E/|a|$.
```

**Typical GATE-style question:** If x(t) has energy E, the energy of x(2t) is (A) 2E (B) E (C) E/2 (D) 4E. Answer: (C)
