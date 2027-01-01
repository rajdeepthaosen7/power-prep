## The idea

In 1807 the French engineer Joseph Fourier, while studying how heat spreads in a metal bar, made a bold claim: **any periodic signal (of practical interest) can be built by adding a constant, a sine and cosine at the fundamental frequency, and sines and cosines at the harmonics.** People did not believe him at first. How could smooth sine waves add up to a wave with sharp corners and sudden jumps? Yet they do.

Look at the picture. A square wave has flat tops and vertical jumps, nothing like a sine. Take just the fundamental (blue): a rough hump. Add the 3rd harmonic (green): the top gets flatter and the sides steeper. Keep adding odd harmonics up to the 15th (red): it is almost a square wave already.

![A square wave built up from its odd harmonics: the fundamental alone, then with the 3rd harmonic, then up to the 15th](fig:ss3-square)

So a periodic signal is like a recipe: so much DC, so much fundamental, so much 2nd harmonic, and so on. The **Fourier series** is the recipe, and the **Fourier coefficients** are the amounts. This lesson shows how to find the amounts, and **why** the formulas work.

## The trigonometric Fourier series

The symbols first.
- $T_0$ is the fundamental period (s), and $\omega_0 = 2\pi/T_0$ is the fundamental angular frequency (rad/s).
- $n = 1, 2, 3, \dots$ is the harmonic number.
- $a_0$ is the DC part, the constant (same unit as $x$, e.g. volts).
- $a_n$ is the amount of $\cos n\omega_0t$ and $b_n$ is the amount of $\sin n\omega_0t$ (same unit as $x$).

The claim is

$$x(t) = a_0 + \sum_{n=1}^{\infty}\left(a_n\cos n\omega_0t + b_n\sin n\omega_0t\right)$$

### Why both a cosine and a sine at each harmonic?

A harmonic in a real signal can start at any point of its cycle. It is $c_n\cos(n\omega_0t - \phi_n)$, with some size $c_n$ and some phase $\phi_n$. Open it with the identity $\cos(A - B) = \cos A\cos B + \sin A\sin B$:

$$c_n\cos(n\omega_0t - \phi_n) = (c_n\cos\phi_n)\cos n\omega_0t + (c_n\sin\phi_n)\sin n\omega_0t$$

So one shifted cosine is the same as a cosine plus a sine, with $a_n = c_n\cos\phi_n$ and $b_n = c_n\sin\phi_n$. The pair $(a_n, b_n)$ simply carries the **size and the phase** of the $n$th harmonic. To get them back, square and add, and divide:

$$a_n^2 + b_n^2 = c_n^2(\cos^2\phi_n + \sin^2\phi_n) = c_n^2, \qquad \frac{b_n}{a_n} = \tan\phi_n$$

```formula
**Amplitude-phase form:** $\;x(t) = a_0 + \displaystyle\sum_{n=1}^\infty c_n\cos(n\omega_0t - \phi_n)$
$$c_n = \sqrt{a_n^2 + b_n^2}\ \ (\text{amplitude of the } n\text{th harmonic}), \qquad \phi_n = \tan^{-1}\frac{b_n}{a_n}$$
```

```example Reading coefficients without any integral
:::given
(i) $x(t) = 3 + 4\cos100t - 2\sin100t + 5\sin300t$. (ii) $y(t) = 4\sin^2(50t)$.
:::find
The Fourier coefficients of each.
:::idea It is already a sum of sines, so just read it off.
:::step (i) HCF of 100 and 300
$\omega_0 = 100$ rad/s
:::step (i) Compare with the series term by term
$a_0 = 3,\ a_1 = 4,\ b_1 = -2,\ b_3 = 5$; all others 0
:::step (i) Amplitude of the fundamental
$c_1 = \sqrt{4^2 + (-2)^2} = \sqrt{20} = 4.47$
:::step (ii) $\sin^2\theta = \dfrac{1 - \cos2\theta}{2}$ with $\theta = 50t$
$y = 4\times\dfrac{1 - \cos100t}{2}$
:::step (ii) Multiply out
$y = 2 - 2\cos100t$
:::step (ii) Only one frequency, so $\omega_0 = 100$ rad/s
$a_0 = 2,\ a_1 = -2$; all others 0
:::answer
When a signal is already a sum of sinusoids, its Fourier series is the signal itself: just read the coefficients. In (ii) the "fundamental" is 100 rad/s, not 50: $\sin^2$ halves the period (lesson 1).
:::more **A recipe that is already written as a list of ingredients:** no analysis needed.

**Wrong turns**
- b₁ = +2.
- c₁ = 4 − 2 = 2.
- ω₀ = 50 in (ii) with a₂ = −2: a different numbering: allowed, but then it is not the fundamental.
- a₀ = 6: some books write a₀/2 as the mean: see which form the question uses: a₀/2 = 3 → a₀ = 6!

**Exponential form of (i):** C₀ = 3, C₁ = 2 + j1, C₋₁ = 2 − j1, C₃ = −j2.5, C₋₃ = +j2.5.

**Power of (i):** 9 + 8 + 2 + 12.5 = 31.5.

**Phase of the fundamental:** 4 cos − 2 sin = 4.47 cos(100t + 26.6°): test at t = 0: 4 ✓.

**More such hidden ones:** cos³, sin·cos, cos⁴: use identities: never integrate what can be read.
:::remember **Compare term by term; squares first into cos 2θ.**
```

For a square wave or a triangle wave we cannot read them off. We need a way to **pull out** one coefficient at a time. That way rests on one beautiful fact: orthogonality.

## Orthogonality: why one harmonic can be pulled out alone

Two arrows at right angles are called **orthogonal**. Walking along one moves you no distance along the other: their "overlap" is zero. Sines and cosines of different harmonics behave the same way. Their overlap, measured as **the integral of their product over one period**, is zero.

We prove this in four small steps. Throughout, $m$ and $n$ are positive whole numbers, and we integrate from $0$ to $T_0$. Keep one fact in hand: $\omega_0T_0 = 2\pi$, so $k\omega_0T_0 = 2\pi k$, a whole number of full turns.

**Step 1: a single sine or cosine has zero area over a period.** For a whole number $k \ne 0$:

$$\int_0^{T_0}\cos k\omega_0t\,dt = \left[\frac{\sin k\omega_0t}{k\omega_0}\right]_0^{T_0} = \frac{\sin 2\pi k - \sin0}{k\omega_0} = 0$$

$$\int_0^{T_0}\sin k\omega_0t\,dt = \left[\frac{-\cos k\omega_0t}{k\omega_0}\right]_0^{T_0} = \frac{-\cos2\pi k + \cos0}{k\omega_0} = \frac{-1 + 1}{k\omega_0} = 0$$

In a picture: $k$ whole cycles fit in $T_0$, and in each cycle the area above the axis equals the area below it.

**Step 2: cosine times cosine.** Use $\cos A\cos B = \tfrac12\left[\cos(A - B) + \cos(A + B)\right]$:

$$\int_0^{T_0}\cos m\omega_0t\cos n\omega_0t\,dt = \frac12\int_0^{T_0}\cos(m - n)\omega_0t\,dt + \frac12\int_0^{T_0}\cos(m + n)\omega_0t\,dt$$

The second integral is zero by step 1, since $m + n \ne 0$. The first is zero by step 1 if $m \ne n$. But if $m = n$, it is $\int_0^{T_0}\cos0\,dt = \int_0^{T_0}1\,dt = T_0$. So the whole thing is $0$ when $m \ne n$ and $T_0/2$ when $m = n$.

**Step 3: sine times sine.** Use $\sin A\sin B = \tfrac12\left[\cos(A - B) - \cos(A + B)\right]$. Exactly the same reasoning: $0$ when $m \ne n$, and $T_0/2$ when $m = n$.

**Step 4: sine times cosine.** Use $\sin A\cos B = \tfrac12\left[\sin(A + B) + \sin(A - B)\right]$. Both parts are sines. By step 1 both integrate to zero, and when $m = n$ the second part is $\sin0 = 0$ anyway. So the answer is **always** $0$, even for the same harmonic.

![The product cos(ω0t)·cos(2ω0t) has equal areas above and below the axis (total 0); cos²(ω0t) is never negative and averages ½ (total T0/2)](fig:ss3-orthogonality)

```formula
**Orthogonality over one period** ($m, n = 1, 2, 3, \dots$):
$$\int_{T_0}\cos m\omega_0t\,\cos n\omega_0t\,dt = \int_{T_0}\sin m\omega_0t\,\sin n\omega_0t\,dt = \begin{cases}0 & m \ne n\\ T_0/2 & m = n\end{cases}$$
$$\int_{T_0}\sin m\omega_0t\,\cos n\omega_0t\,dt = 0 \ \text{(always)}, \qquad \int_{T_0}\cos n\omega_0t\,dt = \int_{T_0}\sin n\omega_0t\,dt = 0$$
```

Why $T_0/2$ for a square? Because $\cos^2\theta = \tfrac12(1 + \cos2\theta)$: it swings between 0 and 1 and its **average is ½**. Over a time $T_0$ that gives $T_0/2$. This ½ is the reason the RMS value of a sine is peak$/\sqrt2$.

## Deriving $a_0$, $a_n$ and $b_n$

Now the coefficients come out in a few lines. The trick is like tuning a radio. Many stations are in the air at once. The radio multiplies the incoming signal by its own wave at the station's frequency; everything else averages away, and only the wanted station is left.

**$a_0$: integrate both sides over one period.**

$$\int_{T_0}x(t)\,dt = \int_{T_0}a_0\,dt + \sum_{n=1}^\infty\left(a_n\int_{T_0}\cos n\omega_0t\,dt + b_n\int_{T_0}\sin n\omega_0t\,dt\right)$$

By step 1 every integral in the sum is zero. Only $a_0T_0$ is left. So $a_0 = \dfrac{1}{T_0}\displaystyle\int_{T_0}x(t)\,dt$: the **average value** of the signal. That makes sense: every harmonic averages to zero, so the average of the whole signal is the DC part.

**$a_m$: multiply both sides by $\cos m\omega_0t$, then integrate.**

$$\int_{T_0}x(t)\cos m\omega_0t\,dt = a_0\!\int_{T_0}\!\cos m\omega_0t\,dt + \sum_{n}a_n\!\int_{T_0}\!\cos n\omega_0t\cos m\omega_0t\,dt + \sum_n b_n\!\int_{T_0}\!\sin n\omega_0t\cos m\omega_0t\,dt$$

- The $a_0$ term is zero (step 1).
- In the cosine sum, every term with $n \ne m$ is zero (step 2). Only $n = m$ survives, giving $a_m\cdot T_0/2$.
- The whole sine sum is zero (step 4).

So $\displaystyle\int_{T_0}x(t)\cos m\omega_0t\,dt = a_m\frac{T_0}{2}$, which gives $a_m = \dfrac{2}{T_0}\displaystyle\int_{T_0}x(t)\cos m\omega_0t\,dt$.

**$b_m$: multiply by $\sin m\omega_0t$ and integrate.** The same steps, with step 3 keeping only $b_m\cdot T_0/2$.

```formula
**Trigonometric Fourier series**
$$x(t) = a_0 + \sum_{n=1}^{\infty}\left(a_n\cos n\omega_0t + b_n\sin n\omega_0t\right)$$
$$a_0 = \frac{1}{T_0}\int_{T_0}x(t)\,dt \quad(\text{average value / DC})$$
$$a_n = \frac{2}{T_0}\int_{T_0}x(t)\cos n\omega_0t\,dt, \qquad b_n = \frac{2}{T_0}\int_{T_0}x(t)\sin n\omega_0t\,dt$$
The integral may run over **any** one period ($0$ to $T_0$, or $-T_0/2$ to $T_0/2$, …).
```

Notice $a_0$ has $\tfrac{1}{T_0}$ but $a_n$ and $b_n$ have $\tfrac{2}{T_0}$. The 2 is there to cancel the ½ that came from "the average of $\cos^2$ is ½". For $a_0$ there is no $\cos^2$, so no 2.

```example The square wave, step by step
:::given
$x(t) = +A$ for $0 < t < T_0/2$ and $-A$ for $T_0/2 < t < T_0$, repeating.
:::find
Its Fourier series.
:::idea Multiply with the sine you look for and average. The plus and minus halves work together.
:::step $a_0$: area of the first half
$A\times\dfrac{T_0}{2}$
:::step Area of the second half
$-A\times\dfrac{T_0}{2}$
:::step Add and divide by $T_0$
$a_0 = 0$
:::step A useful fact: $\omega_0T_0 = 2\pi$, so at $t = T_0/2$ the angle $n\omega_0t$ is
$n\pi$
:::step $a_n$, first half: $\int_0^{T_0/2}\cos n\omega_0t\,dt = \dfrac{\sin n\pi - \sin 0}{n\omega_0}$
$0$
:::step Second half: $\int_{T_0/2}^{T_0}\cos n\omega_0t\,dt = \dfrac{\sin 2n\pi - \sin n\pi}{n\omega_0}$
$0$
:::step So
$a_n = 0$ for every $n$
:::step $b_n$, first half: $\int_0^{T_0/2}\sin n\omega_0t\,dt = \dfrac{-\cos n\pi + \cos0}{n\omega_0}$
$\dfrac{1 - \cos n\pi}{n\omega_0}$
:::step Second half: $\int_{T_0/2}^{T_0}\sin n\omega_0t\,dt = \dfrac{-\cos2n\pi + \cos n\pi}{n\omega_0}$
$\dfrac{\cos n\pi - 1}{n\omega_0}$
:::step $b_n = \dfrac{2}{T_0}\left[A\times\text{first} - A\times\text{second}\right]$
$b_n = \dfrac{2A}{T_0}\cdot\dfrac{2(1 - \cos n\pi)}{n\omega_0}$
:::step Put $T_0\,\omega_0 = 2\pi$
$b_n = \dfrac{4A(1 - \cos n\pi)}{2\pi n} = \dfrac{2A}{n\pi}(1 - \cos n\pi)$
:::step Odd $n$: $\cos n\pi = -1$
$b_n = \dfrac{2A}{n\pi}\times2 = \ans{\dfrac{4A}{n\pi}}$
:::step Even $n$: $\cos n\pi = +1$
$b_n = 0$
:::answer
$x(t) = \dfrac{4A}{\pi}\left(\sin\omega_0t + \dfrac13\sin3\omega_0t + \dfrac15\sin5\omega_0t + \cdots\right)$.
Only odd harmonics; harmonic $n$ is $1/n$ of the fundamental. The fundamental, $4A/\pi = 1.27A$, is **taller** than the square wave itself; the higher harmonics pull the peaks back down to $A$.
:::more **A see-saw approximated by smooth swings:** the first one catches most, the others sharpen the edges.

**Wrong turns**
- b_n = 2A/nπ: from only one half.
- Even n not zero: 1 − cos nπ = 0 for even ✓.
- 4A/π taken as the amplitude of the square wave: it is **larger** than A (1.27 A): the sine sticks out above the flat top.

**Test at a point:** t = T/4: (4A/π)(1 − ⅓ + ⅕ − ⅐) → A ✓ Leibniz' series for π/4.

**At the jump** the series gives the middle: 0.

**Overshoot at the edge:** 9% of the jump, however many terms: Gibbs: never goes away, only gets narrower.

**In inverters:** the output voltage of a single-phase bridge with V_dc: fundamental rms 0.9V_dc ✓ = 4/(π√2): the most used result of this chapter in power electronics.

**Harmonics fall as 1/n** because of the jump.
:::remember **Square: 4A/nπ, odd n only.**
```

## The exponential (complex) Fourier series

Engineers prefer a neater form, using $e^{j\theta}$. Here $j = \sqrt{-1}$ (engineers use $j$ because $i$ is current). Euler's formula says

$$e^{j\theta} = \cos\theta + j\sin\theta$$

Picture $e^{j\theta}$ as an arrow (a phasor) of length 1 at angle $\theta$. If $\theta = \omega t$, the arrow spins **anticlockwise**. And $e^{-j\theta} = \cos\theta - j\sin\theta$ is an arrow spinning **clockwise**. Add the two: the up-down ($j$) parts cancel and the left-right parts add. Subtract them: the left-right parts cancel.

$$\cos\theta = \frac{e^{j\theta} + e^{-j\theta}}{2}, \qquad \sin\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j}$$

![Two equal arrows spinning in opposite directions: their sum always lies on the real axis and traces 2 cos θ](fig:ss3-phasors)

So a real cosine is two half-size arrows spinning opposite ways. The clockwise one is what we call a **negative frequency** $-n\omega_0$. It is not a new physical thing; it is the second half of the same cosine.

### Deriving $C_n$ from $a_n$ and $b_n$

Put Euler into one harmonic, with $\theta = n\omega_0t$:

$$a_n\cos\theta + b_n\sin\theta = a_n\frac{e^{j\theta} + e^{-j\theta}}{2} + b_n\frac{e^{j\theta} - e^{-j\theta}}{2j}$$

Use $\dfrac{1}{j} = -j$ (multiply top and bottom by $j$: $\dfrac{j}{j^2} = -j$). Then collect the $e^{j\theta}$ terms and the $e^{-j\theta}$ terms:

$$= \underbrace{\frac{a_n - jb_n}{2}}_{C_n}e^{jn\omega_0t} + \underbrace{\frac{a_n + jb_n}{2}}_{C_{-n}}e^{-jn\omega_0t}$$

Name the first number $C_n$ and the second $C_{-n}$, and name $C_0 = a_0$. Then the whole series becomes one sum over all whole numbers $n$, positive and negative.

Now find a direct formula for $C_n$. Put in the integrals for $a_n$ and $b_n$:

$$C_n = \frac{a_n - jb_n}{2} = \frac12\cdot\frac{2}{T_0}\int_{T_0}x(t)\left(\cos n\omega_0t - j\sin n\omega_0t\right)dt = \frac{1}{T_0}\int_{T_0}x(t)\,e^{-jn\omega_0t}\,dt$$

The same formula works for negative $n$ and for $n = 0$ (it gives the average). One formula for everything.

```formula
**Exponential Fourier series**
$$x(t) = \sum_{n=-\infty}^{\infty}C_n\,e^{jn\omega_0t}, \qquad C_n = \frac{1}{T_0}\int_{T_0}x(t)\,e^{-jn\omega_0t}\,dt$$
$$C_0 = a_0, \qquad C_n = \frac{a_n - jb_n}{2}, \qquad C_{-n} = \frac{a_n + jb_n}{2}, \qquad |C_n| = \frac{c_n}{2}$$
For a real signal $C_{-n} = C_n^*$ (the complex conjugate): equal sizes, opposite angles.
```

The size $|C_n| = \tfrac12\sqrt{a_n^2 + b_n^2} = c_n/2$: each harmonic's amplitude is **shared equally** between $+n$ and $-n$, just like the two half-size arrows. Going back is easy: $a_n = 2\,\text{Re}\,C_n$ and $b_n = -2\,\text{Im}\,C_n$.

```example Square wave in exponential form
:::given
The square wave above: $a_0 = 0$, $a_n = 0$, $b_n = \dfrac{4A}{n\pi}$ for odd $n$.
:::find
$C_n$, its size and its angle.
:::idea Two turning arrows make one sine; each has half the size.
:::step $C_n = \dfrac{a_n - jb_n}{2}$ for odd $n$
$C_n = \dfrac{0 - j\,\dfrac{4A}{n\pi}}{2}$
:::step Simplify
$C_n = -j\dfrac{2A}{n\pi}$
:::step Size
$|C_n| = \dfrac{2A}{n\pi}$, half of $c_n = \dfrac{4A}{n\pi}$ ✓
:::step Angle of $-j$
$-90^\circ$ for $n > 0$
:::step $C_{-n} = C_n^*$
$+j\dfrac{2A}{n\pi}$, angle $+90^\circ$
:::answer
$C_n = \dfrac{2A}{jn\pi}$ for odd $n$, zero for even $n$ (including $C_0$). Sizes $0.64A, 0.21A, 0.13A, \dots$ on each side.
:::more **A sine is two arrows turning against each other.**

**Wrong turns**
- C_n = 4A/jnπ.
- Angle −90° for all n: for negative n +90°.
- C₀ from the formula: 0/0: calculate the mean separately.

**Shift by T/4:** C_n·e^(jnπ/2): turns −j into 1 for n = 1: the wave becomes even: real coefficients: only phases change, sizes stay: rule: shifting never changes |C_n|.

**Real part zero** ↔ odd signal ✓; purely real ↔ even.

**Power:** 2(0.64² + 0.21² + 0.13²) = 0.94A² ✓ near 1.

**Spectrum drawn:** lines at ±1, ±3, ±5; even symmetrical sizes, odd phases: always for real signals.

**Why two-sided at all?** e^(jωt) passes an LTI system with one multiplication: H(jnω₀)·C_n: that is the reason for this form.

**From C_n back:** a_n = 2Re, b_n = −2Im ✓.
:::remember **C_n = (a_n − jb_n)/2.**
```

### The rectangular pulse train, directly from the integral

The exponential form shines when we integrate directly. Take a train of rectangular pulses: height $A$, width $\tau$ (s), one pulse centred at $t = 0$, repeating every $T_0$. The **duty cycle** $d = \tau/T_0$ is the fraction of time the pulse is on.

Over one period, $x(t) = A$ only for $-\tau/2 < t < \tau/2$ and zero elsewhere, so

$$C_n = \frac{1}{T_0}\int_{-\tau/2}^{\tau/2}A\,e^{-jn\omega_0t}\,dt = \frac{A}{T_0}\left[\frac{e^{-jn\omega_0t}}{-jn\omega_0}\right]_{-\tau/2}^{\tau/2} = \frac{A}{T_0}\cdot\frac{e^{-jn\omega_0\tau/2} - e^{jn\omega_0\tau/2}}{-jn\omega_0}$$

From Euler, $e^{-jx} - e^{jx} = -2j\sin x$. The $-j$ above and below cancel:

$$C_n = \frac{A}{T_0}\cdot\frac{2\sin(n\omega_0\tau/2)}{n\omega_0}$$

Multiply top and bottom by $\tau/2$, and use $n\omega_0\tau/2 = n\pi\tau/T_0 = n\pi d$:

```formula
**Pulse train** (height $A$, width $\tau$, centred at $t = 0$, duty $d = \tau/T_0$):
$$C_n = \frac{A\tau}{T_0}\cdot\frac{\sin(n\pi d)}{n\pi d} = A\,d\cdot\frac{\sin(n\pi d)}{n\pi d}, \qquad C_0 = A\,d$$
The coefficients follow a $\sin x/x$ ("sinc") shape. $C_n = 0$ whenever $n\,d$ is a whole number: $d = \tfrac12$ kills every even harmonic, $d = \tfrac14$ kills every 4th.
```

![Pulse train with duty 1/4: the lines C_n sit under a sin x/x envelope, and every 4th harmonic falls on a zero of the envelope](fig:ss3-pulse-spectrum)

```example Pulse train with 25 % duty
:::given
$A = 1$ V, $d = \tau/T_0 = 1/4$.
:::find
$C_0$ to $C_4$.
:::idea The shorter the pulse, the wider its spectrum.
:::step $C_0 = A\,d$
$C_0 = 1\times\dfrac14 = 0.25$ V
:::step $C_n = d\cdot\dfrac{\sin(n\pi/4)}{n\pi/4}$; the $d$ and the $1/4$ cancel
$C_n = \dfrac{\sin(n\pi/4)}{n\pi}$
:::step $n = 1$: $\sin45^\circ = 0.707$
$C_1 = 0.707/3.142 = 0.225$ V
:::step $n = 2$: $\sin90^\circ = 1$
$C_2 = 1/6.283 = 0.159$ V
:::step $n = 3$: $\sin135^\circ = 0.707$
$C_3 = 0.707/9.425 = 0.075$ V
:::step $n = 4$: $\sin180^\circ = 0$
$C_4 = \ans{0}$
:::answer
0.25, 0.225, 0.159, 0.075, 0 V. Sense check: $C_0 = 0.25$ V is the average of a 1 V pulse that is on a quarter of the time ✓. The pulse is even, so every $C_n$ is real (no sines).
:::more **A short tap contains more high notes than a long one.**

**Wrong turns**
- d = 4.
- C₄ as "¼".
- sin of 0.785 in degree mode.
- a_n instead of C_n: twice: 0.45 for the fundamental's amplitude.

**Zero lines at** n = 4, 8, 12: at multiples of 1/d: from the first zero line one can read the duty: "the 5th harmonic is missing: d = 1/5 (or 2/5, 3/5)": reverse question.

**Third harmonic removed:** d = ⅓ or ⅔: used in inverters: 120° pulses ✓.

**After the first zero** the signs change: C₅ = −0.045.

**Envelope:** d·sinc(nd): if T₀ grows with the same pulse width: lines become closer, envelope keeps its shape: step to the Fourier transform.

**Power in dc + first three pairs:** 0.0625 + 2(0.0506 + 0.0253 + 0.0056) = 0.226 of total 0.25: 90%: within the first zero: "bandwidth ≈ 1/τ".
:::remember **C_n = A sin(nπd)/(nπ); zero when nd is whole.**
```

## When does the series exist, and what does it converge to?

Not every periodic function has a Fourier series that behaves. The usual test is a set of three sufficient conditions.

```definition
**Dirichlet conditions** (sufficient for the series to exist and converge), over one period:
1. $x(t)$ is **absolutely integrable**: $\int_{T_0}|x(t)|\,dt$ is finite.
2. $x(t)$ has a **finite number of maxima and minima**.
3. $x(t)$ has a **finite number of discontinuities**, and each jump is of finite size.
```

What each one rules out:
1. If the area under $|x|$ is infinite, the coefficient integrals blow up. Example: $1/t$ near $t = 0$.
2. A wave that wiggles infinitely often in one period, like $\sin(1/t)$ near $t = 0$, cannot be followed by any finite set of harmonics.
3. A staircase with infinitely many steps in one period, or a jump to infinity, cannot be built either.

![Three periodic functions that fail the Dirichlet conditions: infinite area, infinite wiggles, infinitely many jumps](fig:ss3-dirichlet)

Every signal you meet in practice (square, triangle, sawtooth, rectified sine, pulse train) passes all three. The conditions are **sufficient, not necessary**: some signals fail them and still have a useful series. The full proof uses mathematics beyond GATE; remember the three conditions and what each one excludes.

### What happens at a jump

Where $x(t)$ is continuous, the series adds up exactly to $x(t)$. At a jump it cannot: every sine and cosine is smooth, and a sum of smooth waves cannot leap. The best it can do is pass through the **middle** of the jump.

Check this on the square wave at $t = 0$, where $x$ jumps from $-A$ to $+A$. Every term is $\sin(n\omega_0\cdot0) = 0$, so the series gives exactly $0$: the midpoint of $-A$ and $+A$.

```formula
At a jump the series converges to the **average of the left and right values**:
$$\frac{x(t^-) + x(t^+)}{2}$$
```

### The Gibbs phenomenon
<!-- gate: skip -->

Look closely at the partial sums near a jump. They do not just round off the corner: they **overshoot**, then ripple. As you add more harmonics, the ripples squeeze closer to the jump, but the **height of the first overshoot does not shrink**. It settles at about **9 % of the jump**. For a $\pm A$ square wave the jump is $2A$, so the peak reaches about $1.18A$ however many terms you take. This is the **Gibbs phenomenon**.

![Partial sums near a jump with harmonics up to 5, 21 and 81: the ripples get narrower but the first peak stays at about 1.18A](fig:ss3-gibbs)

So is the series wrong near the jump? No. The ripples get **thinner**, so the area (and the power) of the error goes to zero. The series converges "in power": the leftover error carries less and less power as more terms are added. It just never gets rid of the narrow spike right next to the jump.

```remember
- Dirichlet conditions: absolutely integrable, finite maxima and minima, finite number of finite jumps (all in one period). Sufficient, not necessary.
- Where $x(t)$ is continuous, the series converges to $x(t)$.
- At a **jump**, it converges to the **average** of the values on the two sides.
- Near a jump the partial sums overshoot by about 9 % of the jump, however many terms are taken: the **Gibbs phenomenon**.
- So for a square wave: the coefficients exist, and the reconstruction converges at **most** points (all except the jumps).
```

## Power: Parseval's theorem

How much power does each harmonic carry? Start from the average power (lesson 1), for a real signal:

$$P = \frac{1}{T_0}\int_{T_0}x^2(t)\,dt$$

Put in the series and think about what $x^2$ looks like. Squaring a sum gives every term squared, plus every pair of different terms multiplied together (twice). For example, with three terms, $(p + q + r)^2 = p^2 + q^2 + r^2 + 2pq + 2pr + 2qr$.

- **Cross terms** (two different harmonics, or a cosine with a sine, or DC with a harmonic) all integrate to **zero**: that is orthogonality again.
- **Squared terms** survive: $\int a_0^2\,dt = a_0^2T_0$, and $\int a_n^2\cos^2 n\omega_0t\,dt = a_n^2\,T_0/2$, and the same for $b_n$.

Divide by $T_0$:

$$P = a_0^2 + \sum_{n=1}^\infty\frac{a_n^2 + b_n^2}{2} = a_0^2 + \sum_{n=1}^\infty\frac{c_n^2}{2}$$

Each harmonic contributes $c_n^2/2$, which is (peak)$^2/2$, the square of its RMS value. In the exponential form, $|C_n|^2 + |C_{-n}|^2 = 2\cdot\dfrac{c_n^2}{4} = \dfrac{c_n^2}{2}$, so the same power is shared between the line at $+n$ and the line at $-n$.

```formula
**Parseval's power relation**
$$P = \frac{1}{T_0}\int_{T_0}|x(t)|^2dt = a_0^2 + \frac12\sum_{n=1}^\infty(a_n^2 + b_n^2) = \sum_{n=-\infty}^{\infty}|C_n|^2$$
In words: total power = DC power + the power of each harmonic ($\text{peak}^2/2$ each). And $X_{\text{rms}} = \sqrt{P}$.
```

Think of a bank account split into separate pockets. The total money is the sum of the pockets. Here the pockets are the harmonics, and because they are orthogonal, nothing is shared or double-counted between pockets.

```example RMS from harmonics
:::given
$x(t) = 3 + 4\sin\omega_0t$.
:::find
The RMS value.
:::idea Each tone heats on its own.
:::step DC power
$3^2 = 9$
:::step Fundamental power, peak$^2/2$
$4^2/2 = 16/2 = 8$
:::step Total power
$P = 9 + 8 = 17$
:::step RMS $= \sqrt{P}$
$\ans{\sqrt{17} = 4.12}$
:::answer
4.12. A common mistake is $\sqrt{3^2 + 4^2} = 5$, which forgets that a sine's power is peak$^2/2$, not peak$^2$.
:::more **Two heaters in one room:** heats add, not amperes.

**Wrong turns**
- 5; or 3 + 4/√2 = 5.83.
- Peak 7.

**Check in time:** x² = 9 + 24 sin + 16 sin²: mean 9 + 0 + 8 ✓: the mixed term has mean 0: that is the whole secret ("orthogonal").

**When does it not hold?** Two parts of the **same** frequency: 3 sin + 4 cos: first join to 5: 5/√2; or still 9/2 + 16/2 ✓ here they are at 90°: works; with 3 sin + 4 sin: 7/√2: not √(9 + 16)/√2.

**What does each meter show?** Moving coil: 3; moving iron: 4.12; ac-coupled digital: 2.83.

**Diode or transistor loss, cable heating with dc offset:** the same rule.

**Crest factor:** 7/4.12 = 1.7.
:::remember **DC squared, sines half of the peak squared.**
```

```example How much power is in the fundamental of a square wave?
:::given
A $\pm A$ square wave: $c_n = \dfrac{4A}{n\pi}$ for odd $n$.
:::find
The share of the total power in the fundamental, and in harmonics up to the 5th.
:::idea Most of the square wave's power is in its first sine.
:::step Total power: $x^2 = A^2$ all the time
$P = A^2$
:::step Fundamental: $c_1^2/2 = \dfrac{16A^2}{\pi^2}\cdot\dfrac12$
$\dfrac{8A^2}{\pi^2} = 0.811A^2$
:::step 3rd harmonic: $\dfrac{8A^2}{9\pi^2}$
$0.090A^2$
:::step 5th harmonic: $\dfrac{8A^2}{25\pi^2}$
$0.032A^2$
:::step Add up to the 5th
$0.811 + 0.090 + 0.032 = 0.933$
:::answer
The fundamental alone carries **81 %** of the power; up to the 5th harmonic, 93 %. Sense check: if all odd harmonics are added, Parseval needs $\dfrac{8A^2}{\pi^2}\left(1 + \dfrac19 + \dfrac1{25} + \cdots\right) = A^2$, which holds because $1 + \tfrac19 + \tfrac1{25} + \cdots = \tfrac{\pi^2}{8}$ ✓.
:::more **A choir in which one voice is as loud as all others four times over.**

**Wrong turns**
- 1 : ⅓ : ⅕ for power: that is amplitude: squares: 1 : 1/9 : 1/25.
- 40.5%: only one of the two lines ±1.

**THD:** √(1/0.811 − 1) = 48.3%: one line from the 81%: rule: THD² = (total − fundamental)/fundamental.

**In a bridge rectifier** with constant dc: line current square: pf = √0.811 = 0.9 ✓: same number, other chapter.

**In an inverter:** 19% of the heating power in a resistor comes from harmonics; in a motor they only heat.

**120° wave** (three-phase bridge current): no third: fundamental 0.955² = 91%; THD 31%.

**After a simple low-pass:** the third weakened to ⅓ or less: 1.2% of power: nearly a sine: why inverters with small filters suffice.

**The sum** 1 + 1/9 + 1/25 = π²/8: proven by engineers' Parseval.
:::remember **81 %, 9 %, 3 %.**
```

```example Parseval in the two-sided form
:::given
$x(t) = 2 + 6\cos\omega_0t$.
:::find
$P$ both ways.
:::idea The two-sided form has each tone twice, left and right.
:::step Trig form: $a_0^2 + a_1^2/2$
$4 + 36/2 = 22$
:::step Exponential: $C_0 = 2$, and $C_{\pm1} = a_1/2$
$C_{\pm1} = 3$
:::step $\sum|C_n|^2 = 2^2 + 3^2 + 3^2$
$4 + 9 + 9 = 22$
:::answer
$P = 22$ both ways ✓. Forgetting the line at $-1$ (giving 13) is the usual slip.
:::more **Count the same money in notes or in coins:** the sum agrees.

**Wrong turns**
- 13.
- 4 + 36 = 40.
- C₁ = 6.

**Why ¼ + ¼ = ½?** Each of the two lines carries (a/2)²: together a²/2 ✓.

**With phase:** C₁ = 3∠θ: only size counts: power has no memory of phases: from the power spectrum the waveform cannot be rebuilt.

**Signals with power √:** rms = 4.69.

**From C_n lists:** GATE: "C₀ = 1, C₁ = C₋₁ = ½, C₃ = C₋₃ = ¼: power?" 1 + ½ + 1/8 = 1.625 ✓ in the head.

**Missing C₋₁?** For real signals always there: conjugate; if a question gives C₁ only, add it yourself. For complex signals (e^(jω₀t)) alone: power |C₁|² = 1.

**Same with DFT:** (1/N)Σ|X[k]|² = Σ|x[n]|²: factor 1/N.
:::remember **P = Σ|C_n|² over all n, also the negative ones.**
```

## Line spectra: the picture of a periodic signal

Now we can draw the "prism output" from lesson 1. Draw a vertical line at each harmonic frequency $n\omega_0$, with its height equal to the size of that harmonic. Because a periodic signal has only harmonics, the picture is a set of separate lines: a **line spectrum** (or discrete spectrum).

- **One-sided amplitude spectrum:** $c_n$ against $n\omega_0$, for $n \ge 0$ (with $a_0$ at zero).
- **Two-sided amplitude spectrum:** $|C_n|$ against $n\omega_0$, for all $n$. It is **even** (mirror image) for a real signal, because $|C_{-n}| = |C_n|$. Each line is half as tall as in the one-sided picture.
- **Phase spectrum:** $\angle C_n$ against $n\omega_0$. It is **odd** for a real signal, because $\angle C_{-n} = -\angle C_n$.
- **Power spectrum:** $|C_n|^2$ against $n\omega_0$. By Parseval, the sum of all its lines is the total power.

![Line spectra of a ±1 square wave: one-sided amplitude, two-sided amplitude (even), phase (odd), and power (lines add up to the total power 1)](fig:ss3-line-spectrum)

```remember
- A periodic signal has a **line (discrete) spectrum**: lines only at $n\omega_0$, spaced $\omega_0$ apart.
- Real signal: $|C_n|$ is even, $\angle C_n$ is odd.
- Power spectrum $|C_n|^2$: its lines add up to the total power.
- Square wave: odd harmonics only, sizes falling as $1/n$; fundamental carries 81 % of the power.
```

## How the exam asks it

```remember
- $a_0$ = average; $a_n$, $b_n$ by multiplying with cos/sin and integrating. All because of orthogonality.
- $c_n = \sqrt{a_n^2 + b_n^2}$; $C_n = (a_n - jb_n)/2$; $|C_n| = c_n/2$; $C_{-n} = C_n^*$.
- Square wave: odd harmonics, $4A/n\pi$.
- Pulse train: $C_n = A\,d\,\dfrac{\sin n\pi d}{n\pi d}$; 50 % duty has no even harmonics.
- Dirichlet conditions; at a jump → midpoint; Gibbs overshoot ≈ 9 % of the jump.
- Parseval: power = $a_0^2 + \frac12\sum(a_n^2 + b_n^2) = \sum|C_n|^2$.
```

```watchout
- $a_0$ has $1/T_0$; $a_n$, $b_n$ have $2/T_0$; $C_n$ has $1/T_0$.
- Power of a harmonic is peak$^2/2$, not peak$^2$. The DC power is $a_0^2$ (no ½).
- In the two-sided form, count both $+n$ and $-n$ lines.
- Gibbs overshoot does **not** shrink with more terms; only its width does.
```

**Typical GATE-style question:** The Fourier series of a square wave with zero average contains (A) all harmonics (B) only even harmonics (C) only odd harmonics (D) only the dc term. Answer: (C)
