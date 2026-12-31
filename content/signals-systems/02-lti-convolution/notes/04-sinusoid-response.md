## A tone keeps its pitch

Play a single pure note, say the "sa" of a harmonium, in a big hall, through a phone line, or through a wall. What reaches the listener may be **softer** (the wall soaked up some of it) and a little **late** (it took time to travel), but it is **the same note**. No wall turns "sa" into "pa". A prism does the same with light: white light goes in, but a beam of pure red stays pure red; it only bends.

LTI systems treat certain signals in exactly this way: the signal goes through and comes out **with its shape unchanged**, only multiplied by a number. Such signals are called **eigen-signals** ("eigen" is German for "own": the system's own signals). This lesson finds them, explains why they are special, and uses them to find the response of any LTI system to sine waves, which is the most asked part of this topic.

## Eigen-signals and eigenvalues

```definition
A signal $x(t)$ is an **eigen-signal** (eigenfunction) of a system if the output is **the same signal times a constant**:
$$x(t)\ \to\ \lambda\,x(t)$$
The constant $\lambda$ ("lambda") is the **eigenvalue** for that signal. It may be a complex number, but it must **not depend on $t$**.
```

"Times a constant" is strict. Shifting the signal, squeezing it, adding another signal to it, or multiplying it by something that changes with time, all change its shape, and then it is not an eigen-signal.

Two tiny systems make the idea concrete.

**A pure delay**, $y(t) = x(t - 2)$:
- Input $e^{3t}$: output $e^{3(t - 2)} = e^{-6}\,e^{3t}$. That is $e^{3t}$ times the constant $e^{-6}$. **Eigen-signal**, eigenvalue $e^{-6}$.
- Input $t^2$: output $(t - 2)^2 = t^2 - 4t + 4$. No constant times $t^2$ gives this. **Not** an eigen-signal.

**A differentiator**, $y(t) = \dfrac{dx}{dt}$:
- Input $e^{st}$: output $s\,e^{st}$. **Eigen-signal**, eigenvalue $s$.
- Input $\sin t$: output $\cos t$. A sine has turned into a cosine: a quarter-cycle shift, not a constant multiple. **Not** an eigen-signal.

Notice the pattern: the exponential survives both systems. That is no accident, as we now show.

![Left: delay an exponential and you get the same curve times a number. Right: delay t² and the shape changes](fig:ss2-eigen-shape)

## Why $e^{st}$ passes through every LTI system unchanged in shape

Let the input be the exponential $x(t) = e^{st}$, where $s$ is a constant (it may be complex; unit 1/second). Let it run for **all** time, from $t = -\infty$, so that the system has long settled. Use the convolution integral in the form "weights times past inputs" (lesson 2):

$$y(t) = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau = \int_{-\infty}^{\infty} h(\tau)\,e^{s(t - \tau)}\,d\tau$$

Split the exponential: $e^{s(t - \tau)} = e^{st}\,e^{-s\tau}$. The factor $e^{st}$ does not depend on $\tau$, the variable of integration, so it comes out of the integral:

$$y(t) = e^{st}\int_{-\infty}^{\infty} h(\tau)\,e^{-s\tau}\,d\tau$$

The integral that is left contains no $t$ at all. Once $s$ is chosen, it is **just a number**. Call it $H(s)$:

```formula
$$e^{st}\ \longrightarrow\ H(s)\,e^{st}, \qquad H(s) = \int_{-\infty}^{\infty} h(\tau)\,e^{-s\tau}\,d\tau$$
$e^{st}$ is an eigen-signal of **every** LTI system; its eigenvalue is $H(s)$, the **transfer function** (system function) evaluated at that $s$.
For a causal system ($h = 0$ for $\tau < 0$) the integral runs from 0: it is the Laplace transform of $h$ (Chapter 5).
```

**The reason in words.** The output is a weighted sum of delayed copies of the input. A delayed copy of an exponential is the same exponential times a number ($e^{s(t-\tau)} = e^{-s\tau}e^{st}$). A sum of "number × $e^{st}$" is one number × $e^{st}$. No other common signal has this property: a delayed sine is a different-looking sine, a delayed $t^2$ is a different polynomial.

**One condition.** The integral must have a finite value. For a stable system and $s = j\omega$ it always does, since $|e^{-j\omega\tau}| = 1$ and $\int|h| < \infty$.

```example An exponential through a first-order system
:::given
$h(t) = e^{-2t}u(t)$ (the system $y' + 2y = x$). Input $x(t) = e^{t}$, running for all time.
:::find
The output.
:::idea An exponential goes through and only changes in size.
:::step $H(s) = \int_0^\infty e^{-2\tau}e^{-s\tau}\,d\tau$ with $s = 1$
$H(1) = \displaystyle\int_0^\infty e^{-3\tau}\,d\tau$
:::step Integrate
$\left[\dfrac{e^{-3\tau}}{-3}\right]_0^\infty = 0 - \dfrac{1}{-3} = \dfrac13$
:::step Output $= H(1)\,e^{t}$
$y(t) = \dfrac13 e^{t}$
:::answer
$\ans{y(t) = \tfrac13 e^{t}}$: the same exponential, one third as big.
Check in the equation: $y' + 2y = \tfrac13e^{t} + \tfrac23e^{t} = e^{t} = x$ ✓.
:::more **A coloured glass:** red light stays red, only weaker. Exponentials are the "pure colours" of LTI systems.

**In one line:** $H(s) = \dfrac{1}{s + 2}$, s = 1: ⅓ ✓.

**Wrong turns**
- A term with $e^{-2t}$ in the answer: that comes only if the input starts at t = 0: then $\frac13(e^t - e^{-2t})u(t)$.
- H(−1).

**When is it not allowed?** For $x = e^{-3t}$: H(−3) = −1, but the integral does not converge: the input was endlessly large in the past. The rule holds only for s in the region of convergence: here Re s > −2.

**For $e^{-2t}$:** H infinite: resonance: the input is the system's own movement: answer $te^{-2t}$ (if started at 0).

**Sum of exponentials:** each with its own H: $e^t + 5$: $\frac13e^t + 2.5$ (H(0) = ½).

**This is why** we decompose signals into $e^{j\omega t}$: Fourier.
:::remember **e^(st) → H(s)e^(st).**
```

The same holds in discrete time. For $x[n] = z^n$ ($z$ a constant, possibly complex), $y[n] = \sum_k h[k]\,z^{n - k} = z^n\sum_k h[k]\,z^{-k} = H(z)\,z^n$. So **$z^n$ is an eigen-signal of every discrete LTI system.**

## The frequency response $H(j\omega)$: gain and phase

The most useful choice is $s = j\omega$, where $\omega$ is the **angular frequency** in rad/s ($\omega = 2\pi f$, with $f$ in hertz; 50 Hz is $\omega = 314$ rad/s). By Euler's formula,

$$e^{j\omega t} = \cos\omega t + j\sin\omega t$$

On the complex plane this is an **arrow of length 1 that turns round and round** at $\omega$ radians per second. Its shadow on the real axis is $\cos\omega t$.

Put $s = j\omega$ in the eigen-signal rule:

$$e^{j\omega t}\ \longrightarrow\ H(j\omega)\,e^{j\omega t}$$

$H(j\omega)$ is one complex number for each frequency. Write it in polar form, size and angle: $H(j\omega) = |H(j\omega)|\,e^{j\angle H(j\omega)}$. Multiplying the turning arrow by it does two things:
- the **size** $|H(j\omega)|$ stretches or shrinks the arrow: this is the **gain**;
- the **angle** $\angle H(j\omega)$ turns the arrow forward or back by a fixed angle: this is the **phase shift**.

The arrow keeps turning at the **same speed** $\omega$. So the frequency never changes.

```definition
**Frequency response** $H(j\omega)$: the transfer function with $s = j\omega$,
$$H(j\omega) = \int_{-\infty}^{\infty} h(\tau)\,e^{-j\omega\tau}\,d\tau$$
- $|H(j\omega)|$ = **gain** at frequency $\omega$ (output size ÷ input size);
- $\angle H(j\omega)$ = **phase shift** at $\omega$ (negative means the output is late: a lag).
```

![The input arrow e^(jωt) (blue) and the output arrow (red): shorter by |H| and turned back by the angle of H, but spinning at the same speed](fig:ss2-phasor-rotate)

```example Frequency response of a first-order system
:::given
$h(t) = e^{-at}u(t)$ with $a > 0$.
:::find
$H(j\omega)$, and its gain and phase at $\omega = a$.
:::idea For a sine put s = jω.
:::step Definition with the causal limits
$H(j\omega) = \displaystyle\int_0^\infty e^{-a\tau}e^{-j\omega\tau}\,d\tau = \int_0^\infty e^{-(a + j\omega)\tau}\,d\tau$
:::step Integrate (the term at $\infty$ is 0 because $a > 0$)
$\left[\dfrac{e^{-(a + j\omega)\tau}}{-(a + j\omega)}\right]_0^\infty = \dfrac{1}{a + j\omega}$
:::step Gain: $1 \div |a + j\omega|$
$|H| = \dfrac{1}{\sqrt{a^2 + \omega^2}}$
:::step Phase: $0 - \angle(a + j\omega)$
$\angle H = -\tan^{-1}\dfrac{\omega}{a}$
:::step At $\omega = a$
$|H| = \dfrac{1}{\sqrt{2}\,a} = \dfrac{0.707}{a}$, $\angle H = -\tan^{-1}1 = -45^\circ$
:::answer
$\ans{H(j\omega) = \dfrac{1}{a + j\omega}}$. At $\omega = a$ the gain has fallen to 0.707 of its zero-frequency value $1/a$, and the output lags by $45^\circ$.
:::more **A swing pushed slowly follows; pushed quickly it hardly moves and is late.**

**Numbers to keep** (a = 1)

| ω | gain | phase |
|---|---|---|
| 0 | 1 | 0° |
| 0.1 | 0.995 | −5.7° |
| 1 | 0.707 | −45° |
| 10 | 0.0995 | −84.3° |

**Wrong turns**
- $\dfrac{1}{a + \omega}$: sizes added.
- +45°.
- "0.5 at ω = a": power is ½, amplitude 0.707.

**In dB:** 0.707 = −3 dB: corner frequency; beyond it −20 dB per decade.

**RC low-pass:** a = 1/RC, H = $\dfrac{a}{a + j\omega}$.

**Which h gives which picture?** Short h (large a) ↔ wide pass band; long h ↔ narrow: time and frequency are reciprocal.

**Phase is time:** −45° at ω = 1 rad/s: 0.785 s late.
:::remember **1/(a + jω): at ω = a 0.707 and −45°.**
```

![Gain (top) and phase (bottom) of H(jω) = 1/(1 + jω): slow signals pass at full size; fast ones are cut down and lag by up to 90°](fig:ss2-h-mag-phase)

## The response to a real sine wave

A real system (one with a **real** impulse response, like every circuit) is fed $\cos\omega_0 t$, a real signal. The rotating-arrow rule is for $e^{j\omega t}$, which is complex. The bridge is Euler's formula used backwards: a cosine is the **average of two arrows turning in opposite directions**,

$$\cos\omega_0 t = \tfrac12 e^{j\omega_0 t} + \tfrac12 e^{-j\omega_0 t}$$

**Step 1: send each arrow through on its own** (linearity):

$$\cos\omega_0 t\ \to\ \tfrac12 H(j\omega_0)\,e^{j\omega_0 t} + \tfrac12 H(-j\omega_0)\,e^{-j\omega_0 t}$$

**Step 2: for a real $h$, $H(-j\omega)$ is the mirror (conjugate) of $H(j\omega)$.** From the definition, $H(-j\omega_0) = \int h(\tau)\,e^{+j\omega_0\tau}\,d\tau$. Since $h(\tau)$ is real, this is the conjugate of $\int h(\tau)\,e^{-j\omega_0\tau}\,d\tau$. So if $H(j\omega_0) = Me^{j\phi}$, then $H(-j\omega_0) = Me^{-j\phi}$, where $M = |H(j\omega_0)|$ and $\phi = \angle H(j\omega_0)$.

**Step 3: put them back together.**

$$\tfrac12 Me^{j\phi}e^{j\omega_0 t} + \tfrac12 Me^{-j\phi}e^{-j\omega_0 t} = M\cdot\tfrac12\left(e^{j(\omega_0 t + \phi)} + e^{-j(\omega_0 t + \phi)}\right) = M\cos(\omega_0 t + \phi)$$

The same steps work for $\sin\omega_0 t$ and for any starting phase.

```formula
For a real, stable LTI system, in steady state:
$$A\cos(\omega_0 t + \theta)\ \longrightarrow\ A\,|H(j\omega_0)|\,\cos\big(\omega_0 t + \theta + \angle H(j\omega_0)\big)$$
$$A\sin(\omega_0 t + \theta)\ \longrightarrow\ A\,|H(j\omega_0)|\,\sin\big(\omega_0 t + \theta + \angle H(j\omega_0)\big)$$
Same frequency. Amplitude multiplied by $|H(j\omega_0)|$. Phase increased by $\angle H(j\omega_0)$.
```

![Input 2cos t (blue) and output 1.414cos(t − 45°) (red) for H = 1/(1 + jω): smaller, and 0.785 s late](fig:ss2-sine-in-out)

**A phase shift is a time delay.** A phase of $-\phi$ radians at frequency $\omega_0$ is a delay of $\phi/\omega_0$ seconds, because $\cos(\omega_0 t - \phi) = \cos\big(\omega_0(t - \phi/\omega_0)\big)$. At 1 rad/s, a lag of $45^\circ = 0.785$ rad is a delay of 0.785 s.

```example A sine through y' + y = x
:::given
$\dfrac{dy}{dt} + y = x(t)$ (so $H(j\omega) = \dfrac{1}{1 + j\omega}$). Input $x(t) = 2\cos t$.
:::find
The steady-state output.
:::idea Size times |H|, angle plus ∠H.
:::step $\omega_0 = 1$; $H(j1) = \dfrac{1}{1 + j}$. Size of $1 + j$: $\sqrt{1^2 + 1^2}$
$\sqrt2 = 1.414$
:::step Gain
$|H| = \dfrac{1}{1.414} = 0.707$
:::step Phase: $-\tan^{-1}\dfrac11$
$-45^\circ$
:::step Output amplitude $= 2\times0.707$
$1.414$
:::answer
$\ans{y(t) = 1.414\cos(t - 45^\circ)}$.
Check in the equation: $1.414\cos(t - 45^\circ) = 1.414(0.707\cos t + 0.707\sin t) = \cos t + \sin t$. Then $y' = -\sin t + \cos t$, and $y' + y = 2\cos t$ ✓.
:::more **Same tune, softer and a bit late.**

**Wrong turns**
- $2\cos t\times\dfrac{1}{1 + j}$ left as it is.
- cos(t + 45°).
- Angle in degrees added to t in radians in the calculator.

**Why steady state only?** If switched on at t = 0, a term $-e^{-t}$ is added at the beginning (y(0) must be 0: 1.414 cos 45° = 1): after 5 s it is gone.

**With sin instead of cos:** the same gain and shift: 1.414 sin(t − 45°).

**With phasors:** $\dfrac{2\angle0}{1.414\angle45°}$: just the ac calculation of an RL circuit: R = 1, L = 1: nothing new, only a new name.

**Power:** 2²/2 = 2 in; out 1: half: that is the "half-power frequency".

**If two frequencies come in:** each one separately: example 5.
:::remember **Same frequency always.**
```

### What "steady state" means here

The rule $e^{st} \to H(s)e^{st}$ assumes the input has been on **for ever**. A real input is switched on at some moment. Then the output has two parts: a **transient** made of the system's own terms (one per pole, like $e^{-t}$; lesson 3), and the **steady state** $H(s)e^{st}$. For a **stable** system the transient dies out, and only the eigen-signal answer is left. (The Control Systems chapter on frequency response works out both parts for $\sin t$ into $1/(1 + s)$ by partial fractions.) That is why exam questions say "**stable** LTI system" and "**steady-state** output".

### A damped sine keeps its decay and its frequency

The same logic covers $e^{-\alpha t}\sin\omega t$. It is made of the two exponentials $e^{st}$ with $s = -\alpha + j\omega$ and $s = -\alpha - j\omega$. Each comes out multiplied by a number ($H$ at that $s$), and for a real system those two numbers are conjugates, just as in Step 2. Putting them back together gives $K e^{-\alpha t}\sin(\omega t + \phi)$, with $K$ and $\phi$ set by $H(-\alpha + j\omega)$. The **decay rate $\alpha$ and the frequency $\omega$ do not change**.

```remember
- An LTI system **never creates a new frequency.** Sine in → sine of the **same** frequency out; only amplitude and phase change.
- $e^{-\alpha t}\sin\omega t \to K e^{-\alpha t}\sin(\omega t + \phi)$: same $\alpha$, same $\omega$.
- So the steady-state output of a stable LTI system to $a_1\sin(\omega_1 t + \phi_1)$ must be a sine or cosine with $\omega_2 = \omega_1$; the amplitude and phase usually change.
- A **non-linear** system can create new frequencies: $y = x^2$ turns $\cos\omega t$ into $\tfrac12 + \tfrac12\cos2\omega t$ (a constant and twice the frequency).
```

## Which signals are eigen-signals, and which are not

Now we can settle the exam's favourite question.

**$e^{j\omega t}$ is always an eigen-signal.** Shown above, for every LTI system.

**$\cos\omega_0 t$ is usually NOT an eigen-signal.** The output is $M\cos(\omega_0 t + \phi)$. Open the bracket:

$$M\cos(\omega_0 t + \phi) = M\cos\phi\,\cos\omega_0 t - M\sin\phi\,\sin\omega_0 t$$

This is a constant times $\cos\omega_0 t$ **only if the $\sin\omega_0 t$ part vanishes**, that is, $\sin\phi = 0$: the phase must be $0^\circ$ or $180^\circ$. In other words, **$H(j\omega_0)$ must be a real number**. For a general system it is not (the example above had $-45^\circ$, and $\cos(t - 45^\circ)$ has a sine part in it). In the arrow picture: the arrow $e^{j\omega t}$ is turned by $\angle H$ and still is "the same arrow, scaled"; but its **shadow** $\cos\omega t$ becomes the shadow of a turned arrow, which is a **shifted** cosine, not a scaled one.

**When is $H(j\omega)$ real? A real and even impulse response.** Write $e^{-j\omega\tau} = \cos\omega\tau - j\sin\omega\tau$:

$$H(j\omega) = \int h(\tau)\cos\omega\tau\,d\tau\ -\ j\int h(\tau)\sin\omega\tau\,d\tau$$

If $h$ is even ($h(-\tau) = h(\tau)$), then $h(\tau)\sin\omega\tau$ is odd (even × odd), and the area of an odd function over the whole line is zero. The imaginary part vanishes, so $H(j\omega)$ is **real** (zero phase, or $180^\circ$ where it is negative). Then

$$\cos\omega_0 t \to H(j\omega_0)\cos\omega_0 t, \qquad \sin\omega_0 t \to H(j\omega_0)\sin\omega_0 t$$

Both are eigen-signals, with the **same** eigenvalue $H(j\omega_0)$.

```example A real, even impulse response
:::given
$h(t) = e^{-|t|}$ (real and even). Inputs $\cos 2t$ and $\sin 2t$.
:::find
Are they eigen-signals? With what eigenvalue?
:::idea A symmetric h has a real H: it scales, but does not shift.
:::step Right half: $\int_0^\infty e^{-\tau}e^{-j\omega\tau}\,d\tau$ (the first-order result above, with $a = 1$)
$\dfrac{1}{1 + j\omega}$
:::step Left half: $\int_{-\infty}^0 e^{\tau}e^{-j\omega\tau}\,d\tau$, the mirror image
$\dfrac{1}{1 - j\omega}$
:::step Add over a common denominator: $\dfrac{(1 - j\omega) + (1 + j\omega)}{(1 + j\omega)(1 - j\omega)}$
$\dfrac{2}{1 + \omega^2}$, a real number
:::step At $\omega = 2$
$H(j2) = \dfrac{2}{1 + 4} = 0.4$
:::answer
$\cos 2t \to 0.4\cos2t$ and $\sin 2t \to 0.4\sin 2t$. $\ans{\text{Both are eigen-signals, with the same eigenvalue 0.4.}}$ (The system is non-causal, as an even $h$ must be, but it is LTI and stable, which is all the eigen-signal rule needs.)
:::more **A mirror-symmetric glass bends no light to the side:** it only dims.

**Wrong turns**
- A phase of −tan⁻¹ω by habit.
- $\dfrac{1}{1 + \omega^2}$: 2 on top: both halves.
- "sine becomes cosine".

**Check at ω = 0:** area of h: 2 ✓.

**And if h is real and odd?** H purely imaginary: sin becomes cos and back: ±90°: not eigen-signals (as a differentiator does).

**For an ordinary real h** cos ωt is **not** an eigen-signal, since it is shifted; only $e^{j\omega t}$ is. That is the point of this GATE question.

**Causal version:** delay it by many seconds: $h(t - T)$: then only a pure delay is added: linear phase: no distortion of the shape. That is how such filters are really built: FIR filters with symmetric coefficients: a big theme of digital signal processing.

**0.4:** weaker than 1/√5 = 0.447.
:::remember **h real and even → H real.** Both keep their form.
```

If instead $h$ is real and **odd**, the cosine integral vanishes and $H(j\omega)$ is purely imaginary: a phase of $\pm90^\circ$. Then $\cos\omega_0 t$ comes out as a multiple of $\sin\omega_0 t$, so neither is an eigen-signal.

```remember
| Signal | Eigen-signal of an LTI system? |
|---|---|
| $e^{st}$, $e^{j\omega t}$ (complex exponential) | **Always** (eigenvalue $H(s)$, $H(j\omega)$) |
| $z^n$, $e^{j\Omega n}$ (discrete) | **Always** (eigenvalue $H(z)$) |
| $\cos\omega_0 t$, $\sin\omega_0 t$ | **Only if $H(j\omega_0)$ is real** (zero or $180^\circ$ phase), e.g. $h$ real and even. Not in general |
| $e^{-\alpha t}\sin\omega t$ | Keeps $\alpha$ and $\omega$, but phase shifts: eigen only if $H(-\alpha + j\omega)$ is real |
| $u(t)$, $t\,u(t)$, a square wave, $t^2$ | Not in general (a switched or many-frequency signal changes shape) |
| Any signal, through a pure gain $y = kx$ | Yes, eigenvalue $k$ |
```

Why is a square wave not an eigen-signal? It is a sum of sines at $\omega_0, 3\omega_0, 5\omega_0, \dots$ (Chapter 3). The system scales and shifts each one **by a different amount**, so the sum no longer has the square shape. Only a single frequency is safe.

## Filtering a sum of sine waves

Most real signals are sums of sines: a voice, a power-line voltage with harmonics, a sensor signal with high-frequency noise. Linearity lets us treat each sine on its own and add the results.

```formula
$$x(t) = \sum_k A_k\cos(\omega_k t + \theta_k)\ \longrightarrow\ y(t) = \sum_k A_k\,|H(j\omega_k)|\,\cos\big(\omega_k t + \theta_k + \angle H(j\omega_k)\big)$$
Each frequency is multiplied by its **own** gain and shifted by its **own** phase. A constant (DC) term is the frequency $\omega = 0$: it is multiplied by $H(0)$.
```

This is what a **filter** is: a system whose gain is large at the frequencies we want and small (ideally zero) at those we do not.

```example A low-pass system cleans a signal
:::given
$H(j\omega) = \dfrac{1}{1 + j\omega}$. Input $x(t) = 1 + \cos t + \cos 10t$.
:::find
The steady-state output.
:::idea Each tone goes through on its own; the fast ones come out small.
:::step DC term ($\omega = 0$): $H(0) = 1$
$1\times1 = 1$
:::step $\omega = 1$: gain $\dfrac{1}{\sqrt2} = 0.707$, phase $-\tan^{-1}1$
$0.707\cos(t - 45^\circ)$
:::step $\omega = 10$: gain $\dfrac{1}{\sqrt{1 + 100}} = \dfrac{1}{10.05}$
$0.0995$
:::step $\omega = 10$: phase $-\tan^{-1}10$
$-84.3^\circ$
:::step Add the three parts
$y = 1 + 0.707\cos(t - 45^\circ) + 0.0995\cos(10t - 84.3^\circ)$
:::answer
$\ans{y(t) = 1 + 0.707\cos(t - 45^\circ) + 0.0995\cos(10t - 84.3^\circ)}$. The fast wiggle at 10 rad/s is cut to a tenth; the DC passes untouched. A low-pass system **smooths**.
:::more **A slow hand cannot follow quick shaking:** the drawing gets smooth.

**Wrong turns**
- One H for all: gain at ω = 1 used for 10 as well.
- Phase of one tone given to all.
- DC forgotten or with 0.707.

**How much cleaner?** Before: disturbance 1 against signal 1; after: 0.0995 against 0.707: 14%: seven times better. A second equal stage: 2%.

**The price:** the wanted tone is also weakened and delayed. Choice of the corner: between signal and noise.

**Where is this met?** Ripple after a rectifier: dc passes, 100 Hz is reduced. Speed measuring with a tacho. Anti-aliasing filter before sampling.

**A high-pass would do** $1 - H$: dc gone, slow tone 0.707∠+45°, fast tone 0.995.

**rms of the output:** $\sqrt{1 + 0.25 + 0.005} = 1.12$; of the input: $\sqrt{1 + 0.5 + 0.5} = 1.41$.
:::remember **DC: H(0). Then add.**
```

![Spectrum before (blue lines) and after (red lines) the low-pass gain curve: the line at ω = 10 is almost removed](fig:ss2-filter-sum)

```example An ideal band-pass filter picks one tone
:::given
An ideal band-pass filter passes $18$ Hz $< |f| < 22$ Hz with gain 0.5 and zero phase, and blocks every other frequency completely. Input: $x(t) = \cos(2\pi6t) + \cos(2\pi12t) + \cos(2\pi19t) + \cos(2\pi24t)$.
:::find
The output.
:::idea The filter is a gate: in or out.
:::step Frequencies present ($\omega = 2\pi f$, so read $f$ straight off)
6, 12, 19, 24 Hz
:::step Which lie inside 18 to 22 Hz?
only 19 Hz
:::step That one is multiplied by the gain 0.5; the rest by 0
$0.5\cos(2\pi19t)$
:::answer
$\ans{y(t) = 0.5\cos(2\pi\,19\,t)}$. (In Chapter 4 you will see that an impulse response of the form "sinc pulse × $\cos(2\pi f_c t)$" has exactly such a rectangular band-pass $H$, centred on $f_c$. Exam questions give $h(t)$ in that form; the work is to find the band and then keep only the tones inside it.)
:::more **A doorman with a list:** 18 to 22, all others stay outside.

**Wrong turns**
- Hz and rad/s: cos(19t) has only 3 Hz.
- 24 let in, as "near".
- Gain forgotten.

**Edges:** band from 18 to 22: centre 20, width 4 Hz: $h(t) = 0.5\times8\,\text{sinc}(4t)\cos(2\pi20t)$ (with sinc x = sin πx/πx): 2 × gain × width: compare such a form with the question.

**Products first into sums:** cos(2π·5t)·cos(2π·14t) contains 9 and 19 Hz: half each: then 19 passes with 0.25: GATE likes to hide tones so. The same with sin²: half and double frequency.

**Radio:** the tuner is just this: one station through, others stopped.

**An ideal filter is not causal** (sinc begins at −∞): real ones have slopes: 24 Hz would still leak through a little.
:::remember **Compare each f with the pass band.**
```

```example A frequency that is blocked
:::given
$H(s) = \dfrac{s^2 + 4}{(s + 1)(s + 2)}$. Input $x(t) = 3\sin2t$.
:::find
The steady-state output.
:::idea A zero exactly at jω blocks this tone.
:::step Poles at $-1$ and $-2$, both in the left half: stable, so a steady state exists
stable
:::step Put $s = j2$ in the numerator: $(j2)^2 + 4$
$-4 + 4 = 0$
:::step So $H(j2) = 0$
output $= 3\times0 = 0$
:::answer
$\ans{y_{ss}(t) = 0}$. A zero sitting on the $j\omega$ axis at $\pm j2$ **blocks** the frequency 2 rad/s completely: this is a **notch** filter.
:::more **A child on a swing pushed at just the moment when nothing moves:** the zero swallows this one frequency.

**Wrong turns**
- $s = 2$: 8: put s = **j**2.
- "Zero in the numerator means the output is always 0": only for 2 rad/s.
- Transient forgotten: at the beginning there is something: $e^{-t}$ and $e^{-2t}$ terms: they die out.

**Other frequencies:** ω = 0: H = 2: dc passes doubled. ω = 1: $\dfrac{3}{(1 + j)(2 + j)}$: size 3/3.16 = 0.95. ω → ∞: 1.

**Practical use:** remove the 50 Hz hum from an ECG: zeros at ±j314 with poles close beside, so that only a narrow notch is cut.

**In circuits:** a series LC to earth at resonance: a short circuit for this frequency: filter for the 5th harmonic.

**Turned round:** a **pole** at ±j2 would let this tone grow without end: resonance.
:::remember **s² + 4: 2 rad/s gone.**
```

### The same in discrete time

For a discrete LTI system, $e^{j\Omega n}$ (with $\Omega$ in radians per sample) is an eigen-signal with eigenvalue $H(e^{j\Omega}) = \sum_k h[k]\,e^{-j\Omega k}$, and a real sinusoid $\cos\Omega_0 n$ comes out as $|H|\cos(\Omega_0 n + \angle H)$, exactly as above.

```example A two-point average kills the fastest signal
:::given
$y[n] = \tfrac12(x[n] + x[n - 1])$, that is $h[0] = h[1] = \tfrac12$.
:::find
The output for (a) $x[n] = 1$, (b) $x[n] = (-1)^n$, (c) $x[n] = \cos(\pi n/2)$.
:::idea The mean of two neighbours keeps the slow and kills +1, −1, +1.
:::step Eigenvalue: put $x[n] = e^{j\Omega n}$; then $x[n-1] = e^{-j\Omega}e^{j\Omega n}$
$H(e^{j\Omega}) = \tfrac12 + \tfrac12e^{-j\Omega}$
:::step (a) $x = 1$ is $\Omega = 0$: $H = \tfrac12 + \tfrac12$
$1$, so $y = 1$
:::step (b) $(-1)^n = e^{j\pi n}$ is $\Omega = \pi$: $H = \tfrac12 + \tfrac12e^{-j\pi} = \tfrac12 - \tfrac12$
$0$, so $y = 0$
:::step (c) $\Omega = \pi/2$: $H = \tfrac12 + \tfrac12e^{-j\pi/2} = \tfrac12 - \tfrac12 j$; size $\sqrt{0.25 + 0.25}$
$0.707$
:::step its angle: $\tan^{-1}\dfrac{-0.5}{0.5}$
$-45^\circ$
:::answer
(a) $\ans{1}$; (b) $\ans{0}$; (c) $\ans{0.707\cos(\pi n/2 - 45^\circ)}$.
Check (b) directly: $\tfrac12\big((-1)^n + (-1)^{n-1}\big) = 0$, since neighbouring samples are equal and opposite ✓. Check (c) at $n = 0$: $\tfrac12(\cos0 + \cos(-\pi/2)) = \tfrac12(1 + 0) = 0.5$, and $0.707\cos(-45^\circ) = 0.5$ ✓.
:::more **Two people who always say the opposite:** their mean is silence.

**General formula:** $H = \cos\dfrac\Omega2\;e^{-j\Omega/2}$: gain cos(Ω/2): 1, 0.707, 0 ✓; delay always half a sample: linear phase ✓ (symmetric h, as in example 4).

**Wrong turns**
- Ω = π taken as slow: it is the fastest: +, −, +, −. Beyond π the frequencies come back: 1.5π looks like 0.5π.
- $\cos\pi n$ taken as a constant.

**The difference instead of the sum:** $\frac12(x[n] - x[n - 1])$: dc 0, fastest 1: high-pass. Sum and difference split a signal into two halves: the basic idea of picture compression (wavelets).

**In real frequency:** with 1000 samples per second Ω = π is 500 Hz: half the sampling rate.

**In statistics:** averaging two neighbours removes an error that changes its sign each time: reading a meter up and down the scale and taking the mean: backlash gone.
:::remember **Ω = π is the fastest discrete signal.**
```

```watchout
- $\cos\omega t$ is **not** an eigen-signal of a general real LTI system: it comes out **shifted**. Only $e^{j\omega t}$ (and $e^{st}$) always is.
- If $h$ is **real and even**, $H(j\omega)$ is real, and then $\cos$ and $\sin$ are both eigen-signals with the **same** eigenvalue.
- The sine rule gives the **steady state** of a **stable** system. With a pole in the right half there is no steady sine.
- Use **each** frequency's own $|H|$ and $\angle H$ when filtering a sum; do not use one gain for all.
- $\omega$ (rad/s) $= 2\pi f$ (Hz). Check which one a filter's band is given in.
```

## How the exam asks it

```remember
- Eigen-signal: output $=$ constant × input. Eigenvalue $=$ that constant (may be complex, no $t$ in it).
- $e^{st} \to H(s)e^{st}$ with $H(s) = \int h(\tau)e^{-s\tau}d\tau$; reason: $e^{s(t-\tau)} = e^{-s\tau}e^{st}$. Discrete: $z^n \to H(z)z^n$.
- $s = j\omega$: $H(j\omega)$ = gain $|H|$ and phase $\angle H$. For $h = e^{-at}u(t)$: $H = 1/(a + j\omega)$.
- Real system: $A\cos(\omega_0t + \theta) \to A|H(j\omega_0)|\cos(\omega_0 t + \theta + \angle H(j\omega_0))$. Same frequency always.
- $\cos$ is an eigen-signal only when $H(j\omega_0)$ is real (e.g. $h$ real and even: then $\cos$ and $\sin$ share one eigenvalue).
- Sum of sines: each one gets its own gain and phase. A zero of $H$ on the $j\omega$ axis blocks that frequency.
```

**Typical GATE-style question:** The impulse response of a continuous-time LTI system is real and even. Then (A) cos t is an eigen-signal but sin t is not (B) both are eigen-signals with different eigenvalues (C) sin t is an eigen-signal but cos t is not (D) both are eigen-signals with the same eigenvalue. Answer: (D)
