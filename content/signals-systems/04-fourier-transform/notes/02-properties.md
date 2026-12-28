## Why we need properties

In topic 1 we worked out about ten pairs by doing the integral each time. But exam signals are rarely that plain. They come delayed, squeezed, multiplied by a cosine, differentiated or convolved. Doing the full integral every time is slow and easy to get wrong.

The **properties** are rules that say: "if you do *this* to the signal, *that* happens to its spectrum". With ten pairs and a dozen rules, you can build hundreds of transforms in a line or two, like making many shapes from a few Lego bricks.

There is no need to memorise them blindly. Every property comes straight out of the definition in two or three lines, and each one has a plain physical meaning. We derive all of them below, one by one. Only at the end are they collected in a table for revision.

```definition
Throughout this lesson: $x(t) \leftrightarrow X(\omega)$, $x_1(t) \leftrightarrow X_1(\omega)$, $x_2(t) \leftrightarrow X_2(\omega)$, with
$$X(\omega) = \int_{-\infty}^{\infty}x(t)e^{-j\omega t}dt, \qquad x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}X(\omega)e^{j\omega t}d\omega$$
New letters are named where they first appear: $t_0$ a time delay (s), $\omega_0$ a fixed frequency (rad/s), $a$ a plain number (scale factor).
```

## 1. Linearity

The integral of a sum is the sum of the integrals, and a constant comes out of an integral:

$$\int[a\,x_1(t) + b\,x_2(t)]e^{-j\omega t}dt = a\int x_1e^{-j\omega t}dt + b\int x_2e^{-j\omega t}dt = aX_1(\omega) + bX_2(\omega)$$

```formula
**Linearity:** $\;a\,x_1(t) + b\,x_2(t) \leftrightarrow a\,X_1(\omega) + b\,X_2(\omega)$
```

We already used this for $3 + 2\cos5t$ in topic 1.

## 2. Time shift: a delay changes only the phase

Shout across a valley and the echo comes back a second later. It is the **same** sound: same pitches, same loudness of each pitch. Only its timing has changed. So we expect a delay to leave the magnitude spectrum alone. Let us check.

Find the transform of $x(t - t_0)$, the signal delayed by $t_0$ seconds. Substitute $u = t - t_0$, so $t = u + t_0$ and $dt = du$:

$$\int x(t - t_0)e^{-j\omega t}dt = \int x(u)e^{-j\omega(u + t_0)}du = e^{-j\omega t_0}\int x(u)e^{-j\omega u}du = e^{-j\omega t_0}X(\omega)$$

The factor $e^{-j\omega t_0}$ has size 1 at every frequency. So the **magnitude is unchanged**. Its angle is $-\omega t_0$, a straight line through the origin with slope $-t_0$. Why a straight line? A delay of $t_0$ seconds is a small part of a cycle for a slow sine and a large part of a cycle for a fast one. In angle, one cycle is $2\pi$, so a sine of frequency $\omega$ loses $\omega t_0$ radians: proportional to $\omega$.

```formula
**Time shift:** $\;x(t - t_0) \leftrightarrow e^{-j\omega t_0}X(\omega)$
$|X|$ unchanged; the phase gets an extra $-\omega t_0$ (a straight line of slope $-t_0$).
```

![A delay leaves the magnitude spectrum unchanged and adds a straight-line phase −ωt0](fig:ss4-time-shift)

```example A pulse that starts at zero
:::given
$x(t) = 1$ for $0 < t < 2$, 0 otherwise.
:::find
$X(\omega)$ using the shift rule.
:::idea Moving in time changes only the angles.
:::step It is the centred pulse of width 2 (topic 1: $\dfrac{2\sin\omega}{\omega}$) moved right by
$t_0 = 1$
:::step Multiply by $e^{-j\omega t_0}$
$\ans{X(\omega) = e^{-j\omega}\dfrac{2\sin\omega}{\omega}}$
:::answer
Same magnitude $\left|\dfrac{2\sin\omega}{\omega}\right|$ as the centred pulse, extra phase $-\omega$. Check: $X(0) = 2$ = area ✓.
:::remember **e^(−jωt₀); the size stays.**
```

## 3. Time reversal and conjugation

**Reversal.** Play a tape backwards: $x(-t)$. Substitute $u = -t$, so $dt = -du$, and the limits swap ($t = -\infty$ gives $u = +\infty$). The minus sign of $du$ swaps them back:

$$\int x(-t)e^{-j\omega t}dt = \int_{-\infty}^{\infty}x(u)e^{+j\omega u}du = \int x(u)e^{-j(-\omega)u}du = X(-\omega)$$

**Conjugation.** Take the complex conjugate (change every $j$ into $-j$) of the signal, $x^*(t)$. The conjugate can be pulled outside the integral if we also flip the $j$ in the exponent:

$$\int x^*(t)e^{-j\omega t}dt = \left[\int x(t)e^{+j\omega t}dt\right]^* = [X(-\omega)]^*$$

```formula
**Time reversal:** $\;x(-t) \leftrightarrow X(-\omega)$ $\qquad$ **Conjugation:** $\;x^*(t) \leftrightarrow X^*(-\omega)$
```

## 4. Symmetry of the spectrum

Real signals (a voltage, a current) are what we measure. The conjugation rule tells us something special about their spectra.

**A real signal.** If $x(t)$ is real, then $x^*(t) = x(t)$. So their transforms are equal too: $X^*(-\omega) = X(\omega)$, or (taking the conjugate of both sides) $X(-\omega) = X^*(\omega)$. In words: the spectrum at $-\omega$ is the **mirror (conjugate)** of the spectrum at $+\omega$. So

- $|X(-\omega)| = |X(\omega)|$: the **magnitude is even**;
- $\angle X(-\omega) = -\angle X(\omega)$: the **phase is odd**;
- equally, the real part of $X$ is even and the imaginary part is odd.

Check with $e^{-at}u(t)$: $X(\omega) = \dfrac{1}{a + j\omega}$ and $X(-\omega) = \dfrac{1}{a - j\omega}$, which is indeed the conjugate ✓. This is why for real signals we often draw only $\omega \ge 0$: the negative side is just the mirror.

**A real and even signal.** Break $e^{-j\omega t} = \cos\omega t - j\sin\omega t$:

$$X(\omega) = \int x(t)\cos\omega t\,dt - j\int x(t)\sin\omega t\,dt$$

If $x$ is even, then $x(t)\sin\omega t$ is **odd** (even × odd). An odd function has equal and opposite areas on the two sides of $t = 0$, so its total area is 0. The second integral vanishes:

$$X(\omega) = \int x(t)\cos\omega t\,dt = 2\int_0^\infty x(t)\cos\omega t\,dt$$

This is **real** (everything in it is real) and **even** in $\omega$ (because $\cos(-\omega t) = \cos\omega t$).

**A real and odd signal.** Now $x(t)\cos\omega t$ is odd, so the **first** integral vanishes:

$$X(\omega) = -j\int x(t)\sin\omega t\,dt = -2j\int_0^\infty x(t)\sin\omega t\,dt$$

This is **purely imaginary**, and **odd** in $\omega$ (because $\sin(-\omega t) = -\sin\omega t$).

Any real signal is an even part plus an odd part. So the even part makes the real part of $X$, and the odd part makes the imaginary part of $X$.

![A real even signal has a real even spectrum; a real odd signal has an imaginary odd spectrum](fig:ss4-symmetry)

```formula
| $x(t)$ | $X(\omega)$ |
|---|---|
| real | $X(-\omega) = X^*(\omega)$: $\vert X\vert $ even, phase odd |
| real and **even** | **real and even** |
| real and **odd** | **imaginary and odd** |
```

```example Odd real pulse pair (GATE 2014)
:::given
$f(t) = +\tfrac12$ for $0 < t < T/2$, $-\tfrac12$ for $-T/2 < t < 0$, 0 elsewhere.
:::find
The nature of $F(\omega)$, and $F(\omega)$ itself.
:::idea Real and odd in time: only sines, so purely imaginary.
:::step Real, and $f(-t) = -f(t)$
real and odd, so $F$ is imaginary and odd
:::step Check: $F = -2j\displaystyle\int_0^{T/2}\tfrac12\sin\omega t\,dt = -j\left[\dfrac{-\cos\omega t}{\omega}\right]_0^{T/2}$
$-j\,\dfrac{1 - \cos(\omega T/2)}{\omega}$
:::answer
$F(\omega) = -j\,\dfrac{1 - \cos(\omega T/2)}{\omega}$: **imaginary and odd** (change $\omega$ to $-\omega$ and it changes sign) ✓.
:::remember **Odd ↔ imaginary, odd.**
```

```example Mirror-image spectra (GATE 2016)
:::given
$X_1(\omega)$ is real-valued but **not** mirror-symmetric about $\omega = 0$, and $X_2(\omega) = X_1(-\omega)$ (the mirror image of $X_1$).
:::find
Are $x_1$, $x_2$ real? Is $x_1(t)x_2(t)$ real?
:::idea If the picture is not a mirror image, the signal cannot be real.
:::step A real signal needs $X(-\omega) = X^*(\omega)$; for a real-valued plot that means a mirror-symmetric plot. $X_1$ is not
$x_1(t)$ is **complex**; likewise $x_2(t)$
:::step Conjugation rule: $x_1^*(t) \leftrightarrow X_1^*(-\omega)$; $X_1$ is real-valued, so this is
$X_1(-\omega) = X_2(\omega)$
:::step So
$x_2(t) = x_1^*(t)$
:::step Product
$x_1x_2 = x_1x_1^* = |x_1(t)|^2$
:::answer
$x_1$ and $x_2$ are complex, but their product $|x_1|^2$ is **real** (and never negative).
:::remember **x₂ = x₁*, and x·x* = |x|² is real.**
```

```example x(t) + x(−t)
:::given
$x(t) = 1$ for $0 < t < 1$, 0 otherwise.
:::find
The transform of $y(t) = x(t) + x(-t)$.
:::idea Turn round in time, turn round in frequency.
:::step $X(\omega) = \displaystyle\int_0^1e^{-j\omega t}dt$
$\dfrac{1 - e^{-j\omega}}{j\omega}$
:::step Reversal: $X(-\omega)$, put $-\omega$ for $\omega$
$\dfrac{1 - e^{j\omega}}{-j\omega} = \dfrac{e^{j\omega} - 1}{j\omega}$
:::step Add
$\dfrac{e^{j\omega} - e^{-j\omega}}{j\omega} = \dfrac{2j\sin\omega}{j\omega}$
:::answer
$Y(\omega) = \dfrac{2\sin\omega}{\omega}$. Sense check: $x(t) + x(-t)$ is just the centred pulse $|t| < 1$, whose transform we found in topic 1 ✓. It is real because $y$ is even.
:::remember **x(−t) ↔ X(−ω).**
```

## 5. Time scaling: squeeze in time, stretch in frequency

Play a tape at double speed. The song finishes in half the time, and every voice goes up in pitch (the "chipmunk" effect): every frequency is doubled. Squeezing in time stretches in frequency. Let us see exactly how.

Find the transform of $x(at)$. First take $a > 0$. Substitute $u = at$, so $t = u/a$ and $dt = du/a$:

$$\int x(at)e^{-j\omega t}dt = \frac{1}{a}\int x(u)e^{-j(\omega/a)u}du = \frac{1}{a}X\!\left(\frac{\omega}{a}\right)$$

If $a < 0$, the substitution also swaps the limits (as in reversal), which brings in an extra minus sign: $-\dfrac1a X(\omega/a)$. Since $a$ is negative, $-\dfrac1a = \dfrac{1}{|a|}$. Both cases together:

```formula
**Time scaling:** $\;x(at) \leftrightarrow \dfrac{1}{|a|}X\!\left(\dfrac{\omega}{a}\right)$
$|a| > 1$: the signal is squeezed, the spectrum is **stretched** (wider) and **lowered**. $|a| < 1$: the opposite.
```

**Why the $\dfrac{1}{|a|}$?** Squeezing $x(t)$ does not change its value at $t = 0$. Recall $x(0) = \dfrac{1}{2\pi}\times$(area under the spectrum). When the spectrum is stretched sideways by $a$, its area grows $a$ times, so its height must shrink by $\dfrac1a$ to keep the area, and $x(0)$, the same. This is also the general proof of "narrow in time, wide in frequency" from topic 1: whatever the shape, duration × bandwidth stays the same.

![Halving the pulse width doubles the width of its spectrum and halves its height](fig:ss4-scaling)

```example Scaling a known pair
:::given
$e^{-|t|} \leftrightarrow \dfrac{2}{1 + \omega^2}$ (topic 1, $a = 1$).
:::find
The transform of $e^{-3|t|}$ by scaling, and check it against Pair 3.
:::idea Faster in time, wider and lower in frequency.
:::step $e^{-3|t|} = x(3t)$, so $a = 3$: $\dfrac13X\!\left(\dfrac{\omega}{3}\right)$
$\dfrac13\cdot\dfrac{2}{1 + \omega^2/9}$
:::step Multiply top and bottom by 9
$\dfrac13\cdot\dfrac{18}{9 + \omega^2}$
:::step Simplify
$\ans{\dfrac{6}{9 + \omega^2}}$
:::answer
$\dfrac{6}{9 + \omega^2}$, the same as Pair 3 with $a = 3$: $\dfrac{2a}{a^2 + \omega^2}$ ✓.
:::remember **x(at) ↔ (1/|a|)X(ω/a).**
```

## 6. Frequency shift

Multiply the signal by a spinning phasor $e^{j\omega_0t}$. In the integral the two exponents simply combine:

$$\int e^{j\omega_0t}x(t)e^{-j\omega t}dt = \int x(t)e^{-j(\omega - \omega_0)t}dt = X(\omega - \omega_0)$$

The whole spectrum slides to the right by $\omega_0$. Compare with the time shift: a shift in one domain is a multiplication by a phasor in the other. (This is duality at work.)

```formula
**Frequency shift:** $\;e^{j\omega_0t}x(t) \leftrightarrow X(\omega - \omega_0)$
```

```example A burst of a complex tone
:::given
$x(t) = e^{j10t}$ for $|t| < 1$, 0 otherwise.
:::find
$X(\omega)$.
:::idea A tone lifts the whole spectrum up to its place.
:::step It is $e^{j10t}$ times the pulse $|t| < 1$, whose transform is
$\dfrac{2\sin\omega}{\omega}$
:::step Shift right by $\omega_0 = 10$: put $\omega - 10$ for $\omega$
$\ans{X(\omega) = \dfrac{2\sin(\omega - 10)}{\omega - 10}}$
:::answer
A sinc centred at $\omega = 10$ instead of 0, with peak 2 there. Sense check: the burst "contains" mostly the frequency 10 rad/s ✓.
:::remember **e^(jω₀t)x ↔ X(ω − ω₀).**
```

## 7. Modulation: moving a spectrum up the band

A radio station cannot send your voice (0 to 5 kHz) through the air directly, and if every station did so, all the voices would sit on top of each other. Instead each station **multiplies** the voice by its own cosine, the **carrier**, and the voice's spectrum moves up next to the carrier frequency. Different stations use different carriers, so their spectra sit side by side without overlapping.

The rule comes from Euler and the frequency shift. Since $\cos\omega_0t = \tfrac12e^{j\omega_0t} + \tfrac12e^{-j\omega_0t}$, each half shifts a copy of the spectrum, one up and one down:

$$x(t)\cos\omega_0t \leftrightarrow \tfrac12X(\omega - \omega_0) + \tfrac12X(\omega + \omega_0)$$

```formula
**Modulation:** $\;x(t)\cos\omega_0t \leftrightarrow \tfrac12[X(\omega - \omega_0) + X(\omega + \omega_0)]$
$\qquad\qquad\;\; x(t)\sin\omega_0t \leftrightarrow \tfrac{1}{2j}[X(\omega - \omega_0) - X(\omega + \omega_0)]$
Two copies of the spectrum, at $+\omega_0$ and $-\omega_0$, each at **half** height.
```

![Multiplying by cos ω0t places two half-height copies of the spectrum at ±ω0](fig:ss4-modulation)

```example Highest frequency after modulation (GATE 2016)
:::given
A signal band-limited to 5 kHz is multiplied by $\cos(2000\pi t)$.
:::find
The maximum frequency in the product.
:::idea The spectrum is copied to both sides of the carrier.
:::step $\cos(2000\pi t) = \cos(2\pi\times1000\,t)$
carrier $f_0 = 1$ kHz
:::step The spectrum $-5$ to $+5$ kHz is copied, centred at $\pm1$ kHz; the right copy spans
$1 - 5 = -4$ to $1 + 5 = 6$ kHz
:::answer
**6 kHz**. Sense check: the highest frequency after modulation is the carrier plus the highest frequency of the signal.
:::remember **Highest = carrier + band.**
```

## 8. Differentiation in time

Differentiate the synthesis formula with respect to $t$. Only $e^{j\omega t}$ depends on $t$, and its derivative is $j\omega\,e^{j\omega t}$:

$$\frac{dx}{dt} = \frac{1}{2\pi}\int[j\omega X(\omega)]e^{j\omega t}d\omega$$

This has exactly the form of an inverse transform, with $j\omega X(\omega)$ in place of $X(\omega)$. So:

```formula
**Differentiation:** $\;\dfrac{dx}{dt} \leftrightarrow j\omega X(\omega), \qquad \dfrac{d^nx}{dt^n} \leftrightarrow (j\omega)^nX(\omega)$
```

**Meaning.** The factor $|j\omega| = \omega$ grows with frequency. So differentiating **boosts high frequencies** and kills DC ($\omega = 0$ gives 0). That is why a differentiator makes sharp edges sharper and makes noise worse.

```example Differentiate a pulse: check by impulses
:::given
$x(t) = 1$ for $|t| < 1$, so $X = \dfrac{2\sin\omega}{\omega}$.
:::find
The transform of $dx/dt$ two ways.
:::idea Each derivative multiplies by jω. Fast things are lifted.
:::step By the rule: $j\omega\cdot\dfrac{2\sin\omega}{\omega}$
$2j\sin\omega$
:::step Directly: $dx/dt$ is a jump up at $t = -1$ and down at $t = +1$
$\delta(t + 1) - \delta(t - 1)$
:::step Transform each impulse (time shift)
$e^{j\omega} - e^{-j\omega}$
:::step Euler
$2j\sin\omega$
:::answer
Both ways give $2j\sin\omega$ ✓. (The same check on the step: $j\omega\left[\pi\delta(\omega) + \dfrac{1}{j\omega}\right] = 0 + 1 = 1$, the transform of $\delta(t) = du/dt$ ✓, because $\omega\delta(\omega) = 0$.)
:::remember **Jumps become impulses.**
```

```example Even signal and its derivative (GATE 2014)
:::given
$x(t)$ is real and even; $y(t) = dx/dt$.
:::find
The nature of $X(\omega)$ and $Y(\omega)$.
:::idea j times real is imaginary.
:::step Real and even
$X(\omega)$ real and even
:::step $Y = j\omega X$: $j$ × (real)
$Y(\omega)$ imaginary
:::answer
$X$ is real, $Y$ is imaginary (and odd). It agrees with symmetry: the derivative of an even signal is odd.
:::remember **Derivative turns even into odd.**
```

## 9. Multiplication by $t$ (differentiation in frequency)

Now differentiate the **analysis** formula with respect to $\omega$. Only $e^{-j\omega t}$ depends on $\omega$, and its derivative is $-jt\,e^{-j\omega t}$:

$$\frac{dX}{d\omega} = \int x(t)(-jt)e^{-j\omega t}dt = -j\int[t\,x(t)]e^{-j\omega t}dt$$

So the transform of $t\,x(t)$ is $\dfrac{1}{-j}\dfrac{dX}{d\omega} = j\dfrac{dX}{d\omega}$.

```formula
**Multiplication by $t$:** $\;t\,x(t) \leftrightarrow j\dfrac{dX}{d\omega}$
**Slope at zero:** $\;\dfrac{dX}{d\omega}\Big|_{\omega=0} = -j\displaystyle\int t\,x(t)\,dt$. For an **even** $x(t)$ this is **zero**.
```

The slope rule is the first line with $\omega = 0$ put in. For an even $x$, $t\,x(t)$ is odd, so its area is 0.

```example t times an exponential
:::given
$e^{-at}u(t) \leftrightarrow \dfrac{1}{a + j\omega}$.
:::find
The transform of $t\,e^{-at}u(t)$.
:::idea A factor t is a derivative in frequency.
:::step Write $\dfrac{1}{a + j\omega} = (a + j\omega)^{-1}$; differentiate (chain rule, inner derivative $j$)
$\dfrac{dX}{d\omega} = -j(a + j\omega)^{-2}$
:::step Multiply by $j$
$j\cdot(-j)(a + j\omega)^{-2}$
:::step $j\times(-j) = -j^2 = 1$
$\ans{\dfrac{1}{(a + j\omega)^2}}$
:::answer
$t\,e^{-at}u(t) \leftrightarrow \dfrac{1}{(a + j\omega)^2}$. Check: $X(0) = 1/a^2$, and the area $\int_0^\infty te^{-at}dt = 1/a^2$ ✓.
:::remember **te^(−at)u ↔ 1/(a + jω)².**
```

```example Reading x(t) back (GATE 2017 type)
:::given
$X(\omega) = \dfrac{1}{(10 + j\omega)^2}$.
:::find
$\ln x(t)$ at $t = 1$.
:::idea See the square and think of the t.
:::step From the pair above with $a = 10$
$x(t) = t\,e^{-10t}u(t)$
:::step At $t = 1$
$x(1) = 1\times e^{-10}$
:::step Natural log
$\ln e^{-10} = -10$
:::answer
$\ln x(1) = -10$.
:::remember **ln(te^(−10t)) at 1 = −10.**
```

```example Slope at ω = 0 (GATE 2024)
:::given
$x(t) = e^{-t^4}\cos t$ for all $t$.
:::find
$\dfrac{dX}{d\omega}$ at $\omega = 0$.
:::idea An even signal has a flat top at ω = 0.
:::step $e^{-t^4}$ is even, $\cos t$ is even; even × even
$x(t)$ is even
:::step Slope rule: $-j\displaystyle\int t\,x(t)\,dt$; $t\,x(t)$ is odd
the integral is 0
:::answer
**0.0**. No need to find $X(\omega)$ (it has no simple form): symmetry settles it.
:::remember **Even x → slope 0.**
```

```example Even signal with dF/dω = −ωF (GATE 2019)
:::given
$f(t)$ is even, $F(0) = 1$, and $\dfrac{dF}{d\omega} = -\omega F(\omega)$.
:::find
$f(0)$.
:::idea The bell curve is its own transform.
:::step Try $F = e^{-\omega^2/2}$: its derivative is $-\omega e^{-\omega^2/2}$, and $F(0) = 1$
$F(\omega) = e^{-\omega^2/2}$ (a bell curve)
:::step $f(0) = \dfrac{1}{2\pi}\displaystyle\int F\,d\omega$; the bell-curve area is a standard result
$\displaystyle\int_{-\infty}^{\infty}e^{-\omega^2/2}d\omega = \sqrt{2\pi} = 2.507$
:::step $f(0) = 2.507/(2\times3.1416)$
$2.507/6.283 = 0.399$
:::answer
$f(0) = \dfrac{1}{\sqrt{2\pi}} \approx 0.4$, which is **less than 1**.
:::remember **f(0) = area of F/2π.**
```

## 10. Convolution becomes multiplication

This is the most useful property of all, because the output of an LTI system is the convolution $y = x * h$ (chapter 2), and convolution is a hard integral of "flip and slide". Let us see what the transform does to it. Write $y(t) = \displaystyle\int x_1(\tau)x_2(t - \tau)d\tau$ and transform:

$$Y(\omega) = \int\left[\int x_1(\tau)x_2(t - \tau)d\tau\right]e^{-j\omega t}dt$$

Swap the order of the two integrals (do $t$ first):

$$Y(\omega) = \int x_1(\tau)\left[\int x_2(t - \tau)e^{-j\omega t}dt\right]d\tau$$

The inner integral is the transform of $x_2$ delayed by $\tau$. By the time-shift rule it is $e^{-j\omega\tau}X_2(\omega)$. $X_2(\omega)$ does not depend on $\tau$, so it comes out:

$$Y(\omega) = X_2(\omega)\int x_1(\tau)e^{-j\omega\tau}d\tau = X_1(\omega)X_2(\omega)$$

```formula
**Convolution:** $\;x_1(t) * x_2(t) \leftrightarrow X_1(\omega)\,X_2(\omega)$
For a system: $\;y = x * h \;\Rightarrow\; Y(\omega) = X(\omega)H(\omega)$.
```

The messy flip-and-slide in time becomes a simple product in frequency. This is the main reason engineers study systems in the frequency domain (topic 3).

```example Triangle from two rectangles
:::given
$x(t) = 1$ for $|t| < 1$. Convolving $x$ with itself gives a triangle of height 2 at $t = 0$ falling to 0 at $t = \pm2$ (the overlap of two width-2 boxes is $2 - |t|$).
:::find
The transform of the triangle.
:::idea A triangle is box times box, slid.
:::step $X(\omega) = \dfrac{2\sin\omega}{\omega}$; convolution → product
$X(\omega)\cdot X(\omega)$
:::step Square
$\ans{\dfrac{4\sin^2\omega}{\omega^2}}$
:::answer
Triangle ↔ $\dfrac{4\sin^2\omega}{\omega^2}$. Check: at $\omega = 0$ it is 4, and the triangle's area is $\tfrac12\times4\times2 = 4$ ✓. It is never negative: a sinc squared.
:::remember **Convolution in time = product in frequency.**
```

```example Scaled pulses convolved (GATE 2014)
:::given
$x(t) = 1$ for $|t| < 1$, $X(\omega) = \dfrac{2\sin\omega}{\omega}$; $y(t) = x(2t) * x(t/2)$.
:::find
$Y(\omega)$.
:::idea Scale each one first, then multiply.
:::step $x(2t)$: $a = 2$, so $\dfrac12X(\omega/2) = \dfrac12\cdot\dfrac{2\sin(\omega/2)}{\omega/2}$
$\dfrac{2\sin(\omega/2)}{\omega}$
:::step $x(t/2)$: $a = \tfrac12$, so $2X(2\omega) = 2\cdot\dfrac{2\sin2\omega}{2\omega}$
$\dfrac{2\sin2\omega}{\omega}$
:::step Convolution → product: $\dfrac{2\sin(\omega/2)}{\omega}\times\dfrac{2\sin2\omega}{\omega}$
$\ans{\dfrac{4}{\omega^2}\sin\dfrac\omega2\sin2\omega}$
:::answer
$Y(\omega) = \dfrac{4}{\omega^2}\sin\left(\dfrac\omega2\right)\sin(2\omega)$. Check: $x(2t)$ has area 1 and $x(t/2)$ has area 4, so $Y(0)$ should be $1\times4 = 4$; and $\dfrac{4}{\omega^2}\cdot\dfrac{\omega}{2}\cdot2\omega = 4$ ✓.
:::remember **Check at ω = 0: areas multiply.**
```

**Integration, as a bonus.** The running integral $\displaystyle\int_{-\infty}^{t}x(\tau)d\tau$ is the convolution $x * u$, because $u(t - \tau)$ is 1 exactly for $\tau < t$. So its transform is $X(\omega)\left[\pi\delta(\omega) + \dfrac{1}{j\omega}\right] = \dfrac{X(\omega)}{j\omega} + \pi X(0)\delta(\omega)$ (an impulse only picks the value at $\omega = 0$). Integration is the opposite of differentiation: it divides by $j\omega$ and so **weakens** high frequencies.

## 11. Multiplication becomes convolution

The mirror image of property 10. Transform a product $x_1(t)x_2(t)$, and write $x_1$ by its synthesis formula (with $u$ as the frequency variable):

$$\int x_1x_2e^{-j\omega t}dt = \int\left[\frac{1}{2\pi}\int X_1(u)e^{jut}du\right]x_2(t)e^{-j\omega t}dt$$

Swap the order:

$$= \frac{1}{2\pi}\int X_1(u)\left[\int x_2(t)e^{-j(\omega - u)t}dt\right]du = \frac{1}{2\pi}\int X_1(u)X_2(\omega - u)du$$

The last integral is the convolution of the two spectra.

```formula
**Multiplication:** $\;x_1(t)\,x_2(t) \leftrightarrow \dfrac{1}{2\pi}X_1(\omega) * X_2(\omega)$
```

Modulation is a special case. With $x_2 = \cos\omega_0t$, $X_2 = \pi[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)]$. Convolving with an impulse just shifts a copy, so the result is $\dfrac{1}{2\pi}\cdot\pi[X_1(\omega - \omega_0) + X_1(\omega + \omega_0)]$, exactly the modulation rule ✓.

**A useful fact.** If $x(t)$ has no frequencies above $W$, then $x^2(t)$ has spectrum $\dfrac{1}{2\pi}X * X$. Two spectra each of half-width $W$ convolve into one of half-width $2W$. So **squaring a signal doubles its highest frequency**. (This matters for the sampling rate in chapter 6.)

## 12. Duality (from topic 1)

We derived it in topic 1 by swapping the names $t$ and $\omega$ in the inverse formula: if $x(t) \leftrightarrow X(\omega)$ then $X(t) \leftrightarrow 2\pi x(-\omega)$. It is a property too: every pair gives a second pair for free.

```example A pair from duality
:::given
$e^{-|t|} \leftrightarrow \dfrac{2}{1 + \omega^2}$.
:::find
The transform of $\dfrac{2}{1 + t^2}$.
:::idea Time and frequency change their roles.
:::step Here $X(t) = \dfrac{2}{1 + t^2}$, so its transform is $2\pi x(-\omega)$ with $x(t) = e^{-|t|}$
$2\pi e^{-|-\omega|}$
:::step $|-\omega| = |\omega|$
$\ans{2\pi e^{-|\omega|}}$
:::answer
$\dfrac{2}{1 + t^2} \leftrightarrow 2\pi e^{-|\omega|}$. Check: area under $\dfrac{2}{1 + t^2}$ is $2\pi$ (using $\int\dfrac{dt}{1 + t^2} = \pi$), and the spectrum at $\omega = 0$ is $2\pi$ ✓.
:::remember **X(t) ↔ 2πx(−ω).**
```

## 13. The two area rules

Put $\omega = 0$ in the analysis formula, and $t = 0$ in the synthesis formula:

```formula
$$X(0) = \int_{-\infty}^{\infty}x(t)\,dt, \qquad x(0) = \frac{1}{2\pi}\int_{-\infty}^{\infty}X(\omega)\,d\omega$$
(If $x$ jumps at $t = 0$, the inverse gives the **average** of the values on the two sides.)
```

These two lines answer many questions without doing any transform at all.

```example Area under the spectrum
:::given
$x(t) = 1$ for $-3 < t < 1$, 0 elsewhere.
:::find
$\displaystyle\int_{-\infty}^{\infty}X(\omega)\,d\omega$.
:::idea The area of the spectrum is only the value at t = 0.
:::step Area rule: $\int X\,d\omega = 2\pi x(0)$; $t = 0$ lies inside the pulse
$x(0) = 1$
:::step Multiply
$2\pi\times1 = 2\pi$
:::answer
$2\pi \approx 6.28$. No need to find $X(\omega)$ at all.
:::remember **∫X dω = 2πx(0).**
```

```example h(0) from a product of trig terms (GATE type)
:::given
$H(\omega) = \dfrac{2\cos\omega\,\sin2\omega}{\omega}$.
:::find
$h(0)$.
:::idea Break up the product, and two boxes come out.
:::step Product to sum: $2\sin A\cos B = \sin(A + B) + \sin(A - B)$, $A = 2\omega$, $B = \omega$
$2\sin2\omega\cos\omega = \sin3\omega + \sin\omega$
:::step So
$H = \dfrac{\sin3\omega}{\omega} + \dfrac{\sin\omega}{\omega}$
:::step Pulse rule (topic 1): height $A$ on $|t| < c$ ↔ $\dfrac{2A\sin c\omega}{\omega}$; here $2A = 1$
$A = \tfrac12$, on $|t| < 3$ and on $|t| < 1$
:::step $h(t)$ is the sum of the two pulses; at $t = 0$ both are on
$h(0) = \tfrac12 + \tfrac12$
:::answer
$h(0) = 1$. Second way: each term has area $\pi$ (a standard integral, $\int\frac{\sin c\omega}{\omega}d\omega = \pi$), so $h(0) = \dfrac{\pi + \pi}{2\pi} = 1$ ✓.
:::remember **At t = 0 add the heights.**
```

**Largest value of $|X(\omega)|$.** If $x(t) \ge 0$ everywhere, then $|X(\omega)| = \left|\int x\,e^{-j\omega t}dt\right| \le \int x\,|e^{-j\omega t}|dt = \int x\,dt = X(0)$, because a sum of arrows pointing different ways is never longer than all of them laid end to end. So for a signal that is never negative, **the maximum of $|X|$ is at $\omega = 0$ and equals the area**. Example: $x(t) = 1 - t$ for $0 \le t \le 1$ (a ramp down) has area $\tfrac12$, so $|X|_{max} = 0.5$.

## 14. Parseval's (Rayleigh's) energy theorem

The **energy** of a signal is $E = \displaystyle\int|x(t)|^2dt$ (in joules if $x$ is a voltage across 1 Ω). Can we count the same energy from the spectrum? Write $|x|^2 = x\,x^*$, and write $x^*$ using the conjugate of the synthesis formula, $x^*(t) = \dfrac{1}{2\pi}\displaystyle\int X^*(\omega)e^{-j\omega t}d\omega$:

$$E = \int x(t)\left[\frac{1}{2\pi}\int X^*(\omega)e^{-j\omega t}d\omega\right]dt$$

Swap the order. The inner $t$-integral is then just $X(\omega)$:

$$E = \frac{1}{2\pi}\int X^*(\omega)\left[\int x(t)e^{-j\omega t}dt\right]d\omega = \frac{1}{2\pi}\int X^*(\omega)X(\omega)\,d\omega = \frac{1}{2\pi}\int|X(\omega)|^2d\omega$$

```formula
**Parseval / Rayleigh energy theorem:**
$$E = \int_{-\infty}^{\infty}|x(t)|^2dt = \frac{1}{2\pi}\int_{-\infty}^{\infty}|X(\omega)|^2d\omega = \int_{-\infty}^{\infty}|X(f)|^2df$$
$|X(\omega)|^2/2\pi$ is the **energy spectral density**: the energy per unit of frequency.
```

It is like counting the money in a bank by adding up each customer's balance, or by adding up each branch's total: same money, two ways. (For periodic signals the same idea, with power and the series coefficients, was Parseval's theorem in chapter 3.)

![The same energy counted in time and in frequency; the band |ω| < a holds half of it](fig:ss4-parseval)

```example Energy of e^(−at)u(t), both ways
:::given
$x(t) = e^{-at}u(t)$, $X = \dfrac{1}{a + j\omega}$.
:::find
$E$ in time and in frequency; and the share of energy below $\omega = a$.
:::idea Energy is the same, counted in time or in frequency.
:::step Time: $\displaystyle\int_0^\infty e^{-2at}dt$
$\dfrac{1}{2a}$
:::step Frequency: $|X|^2 = \dfrac{1}{a^2 + \omega^2}$ and $\displaystyle\int_{-\infty}^{\infty}\frac{d\omega}{a^2 + \omega^2} = \frac1a\left[\tan^{-1}\frac\omega a\right]_{-\infty}^{\infty}$
$\dfrac1a\left(\dfrac\pi2 + \dfrac\pi2\right) = \dfrac{\pi}{a}$
:::step Divide by $2\pi$
$E = \dfrac{\pi}{a}\cdot\dfrac{1}{2\pi} = \dfrac{1}{2a}$ ✓
:::step Band $|\omega| < a$: $\dfrac1a[\tan^{-1}(1) - \tan^{-1}(-1)]$
$\dfrac1a\cdot\dfrac{\pi}{2}$
:::step Divide by $2\pi$
$\dfrac{1}{4a}$
:::answer
$E = \dfrac{1}{2a}$ both ways, and the band below $\omega = a$ holds $\dfrac{1}{4a}$, which is **half** the energy.
:::remember **∫|x|²dt = (1/2π)∫|X|²dω.**
```

```example Energy that is easy only in frequency
:::given
$x(t) = \dfrac{\sin Wt}{\pi t}$ with $W = 100\pi$ rad/s.
:::find
Its energy.
:::idea Take the side where it is a box.
:::step Spectrum: a box of height 1 for $|\omega| < W$, so $|X|^2$ is the same box; its area
$2W = 200\pi$
:::step Divide by $2\pi$
$E = \dfrac{200\pi}{2\pi} = 100$
:::answer
$E = W/\pi = 100$. The time integral of $\dfrac{\sin^2Wt}{\pi^2t^2}$ is hard; in frequency it is one multiplication.
:::remember **E = W/π.**
```

## All the properties together, for revision

Every row was derived above.

```formula
| Property | $x(t)$ | $X(\omega)$ |
|---|---|---|
| Linearity | $ax_1 + bx_2$ | $aX_1 + bX_2$ |
| Time shift | $x(t - t_0)$ | $e^{-j\omega t_0}X(\omega)$ (only the phase changes) |
| Frequency shift | $e^{j\omega_0t}x(t)$ | $X(\omega - \omega_0)$ |
| **Modulation** | $x(t)\cos\omega_0t$ | $\tfrac12[X(\omega - \omega_0) + X(\omega + \omega_0)]$ |
| **Time scaling** | $x(at)$ | $\dfrac{1}{\vert a\vert }X\left(\dfrac\omega a\right)$ |
| Time reversal | $x(-t)$ | $X(-\omega)$ |
| Conjugation | $x^*(t)$ | $X^*(-\omega)$ |
| Differentiation | $\dfrac{dx}{dt}$ | $j\omega X(\omega)$ |
| Integration | $\int_{-\infty}^{t}x\,d\tau$ | $\dfrac{X(\omega)}{j\omega} + \pi X(0)\delta(\omega)$ |
| Multiply by $t$ | $t\,x(t)$ | $j\dfrac{dX}{d\omega}$ |
| **Convolution** | $x_1 * x_2$ | $X_1X_2$ |
| Multiplication | $x_1x_2$ | $\dfrac{1}{2\pi}X_1 * X_2$ |
| Duality | $X(t)$ | $2\pi x(-\omega)$ |
| Areas | $X(0) = \int x\,dt$ | $x(0) = \dfrac{1}{2\pi}\int X\,d\omega$ |
| Parseval (Rayleigh) | $\int\vert x\vert ^2dt$ | $\dfrac{1}{2\pi}\int\vert X\vert ^2d\omega$ |
```

## How the exam asks it

GATE likes three kinds of question here: a property applied in one line (delay, scaling, modulation), a symmetry question (real/imaginary, even/odd), and an "area" or "slope at zero" question that needs no transform at all.

```remember
- Delay → phase factor $e^{-j\omega t_0}$; magnitude unchanged.
- $x(at) \leftrightarrow \frac1{|a|}X(\omega/a)$: compress in time → expand in frequency (and lower it).
- Modulation by $\cos\omega_0t$ → half-height copies at $\pm\omega_0$; highest frequency becomes $\omega_0$ + the signal's highest.
- Real signal: $|X|$ even, phase odd. Real even ↔ real even; real odd ↔ imaginary odd.
- Convolution ↔ product; product ↔ convolution ÷ $2\pi$. Squaring doubles the bandwidth.
- $d/dt \leftrightarrow j\omega$; $t\,x(t) \leftrightarrow j\,dX/d\omega$; slope of $X$ at $\omega = 0$ is zero for an even $x$.
- $X(0)$ = area of $x$; $x(0)$ = area of $X$ ÷ $2\pi$. For $x \ge 0$, $|X|$ is largest at $\omega = 0$.
- Energy: $\int|x|^2dt = \frac{1}{2\pi}\int|X|^2d\omega$.
```

```watchout
- Don't forget $\frac{1}{|a|}$ in scaling, and use $|a|$, not $a$, when $a$ is negative.
- Delay changes the **phase only**; it never changes $|X|$.
- The modulated copies are at **half** height, and there are **two** of them.
- In the multiplication property the $\frac{1}{2\pi}$ is needed (ω form); in the convolution property it is not.
- "Odd in time" gives **imaginary and odd**, not "real and odd".
```

**Typical GATE-style question:** If x(t) has Fourier transform X(f), then x(t − t₀) has transform (A) X(f − t₀) (B) X(f)e^{−j2πft₀} (C) X(f)e^{j2πft₀} (D) X(f)/t₀. Answer: (B)
