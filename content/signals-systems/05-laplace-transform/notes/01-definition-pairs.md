## Why another transform?

In the last chapter the **Fourier transform** worked like a prism. A prism splits white light into its colours; the Fourier transform splits a signal into pure sine waves of every frequency $\omega$ (in rad/s), and tells us how much of each is present:

$$X(j\omega) = \int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt$$

This works beautifully for signals that **die out**, like a pulse or a decaying exponential. But in electrical engineering many important signals do not die out:

- a **step**: a switch is closed at $t = 0$ and the voltage stays on for ever;
- a **ramp**: a voltage that keeps rising steadily;
- a **growing exponential** $e^{t}$: the current in an unstable circuit.

Try the Fourier integral on $x(t) = e^{t}u(t)$. Here $u(t)$ is the **unit step**: it is 0 for $t < 0$ and 1 for $t \ge 0$, so $e^{t}u(t)$ means "zero before $t = 0$, then $e^{t}$". At $t = 1$ s it is 2.7, at $t = 3$ s it is 20, at $t = 10$ s it is 22 000. The area under it is infinite, so the integral never settles to a number. **The Fourier transform of a growing signal does not exist.** Even the step only gets a Fourier transform with the help of impulses, and Fourier has no natural place for what was stored in a circuit **before** the switch was closed (the initial conditions).

## The fix: put a brake on the signal first

Here is the idea, in one picture. Before we take the Fourier transform, we multiply the signal by a **damping factor** $e^{-\sigma t}$. Here $\sigma$ (the Greek letter sigma) is a real number that **we** choose, in units of 1/second. If $\sigma$ is big enough, the damping factor falls faster than the signal grows, and the product dies out.

![Left: e^t u(t) grows without limit. Middle: the damping factor e^(-2t) falls fast. Right: their product e^(-t) dies out and has a finite area](fig:ss5-damping)

With $\sigma = 2$: $\;e^{t}\cdot e^{-2t} = e^{-t}$, which dies out. Its area is finite (it is 1), so the integral now works.

It is like comparing money in a bank. Your savings grow at 5 % a year (the signal grows). If prices grow at 7 % a year (the damping factor), then measured in "what your money can buy", your savings **shrink**. We are measuring the signal in a "currency" that falls faster than the signal rises.

Now take the Fourier transform of the tamed signal $x(t)e^{-\sigma t}$:

$$\int_{-\infty}^{\infty} \big[x(t)\,e^{-\sigma t}\big]\,e^{-j\omega t}\,dt = \int_{-\infty}^{\infty} x(t)\,e^{-(\sigma + j\omega)t}\,dt$$

The two exponentials joined into one, because $e^{-\sigma t}\cdot e^{-j\omega t} = e^{-(\sigma + j\omega)t}$. The number $\sigma + j\omega$ keeps appearing together, so we give it one name: $s$.

The damping factor is not the only gift. In lesson 2 we will prove two facts that make this transform the main tool for circuits and systems:

- **differentiation in time becomes multiplication by $s$**, so a differential equation becomes an ordinary algebra equation;
- **convolution in time becomes ordinary multiplication**, so the output of a system is just (input) × (system).

Calculus becomes algebra. We solve the algebra in $s$, then come back to time (lesson 3).

## The complex frequency $s$ and the s-plane

```definition
**Complex frequency:** $s = \sigma + j\omega$
- $\sigma$ (real part, unit 1/s, sometimes called neper/s) = how fast the signal grows ($\sigma > 0$) or decays ($\sigma < 0$).
- $\omega$ (imaginary part, unit rad/s) = how fast it oscillates.
- $j = \sqrt{-1}$.
Example: $s = -2 + j3$ stands for the signal $e^{st} = e^{-2t}e^{j3t}$, a wave at 3 rad/s that dies away like $e^{-2t}$.
```

Why does each $s$ "stand for" a signal? Because $e^{st} = e^{\sigma t}\cdot e^{j\omega t}$, and by Euler's formula $e^{j\omega t} = \cos\omega t + j\sin\omega t$. So $e^{st}$ is a wave at $\omega$ rad/s whose size changes like $e^{\sigma t}$. Fourier builds signals from steady waves $e^{j\omega t}$; Laplace builds them from **growing or dying waves** $e^{st}$.

We draw $s$ as a point on a flat sheet: $\sigma$ along the horizontal axis, $\omega$ along the vertical axis. This sheet is the **s-plane**.

![The s-plane: left half (sigma < 0) holds decaying signals, right half growing ones, and the j-omega axis steady sine waves](fig:ss5-splane)

Read the picture from left to right:
- **Left half** ($\sigma < 0$): signals that die out.
- **The vertical $j\omega$ axis** ($\sigma = 0$): pure sine waves that neither grow nor die. This is exactly where Fourier lives.
- **Right half** ($\sigma > 0$): signals that grow.
- Points on the horizontal axis ($\omega = 0$) do not oscillate at all; points higher up oscillate faster.

So the Laplace transform is a Fourier transform that has been **widened** from one line (the $j\omega$ axis) to the whole plane. Put $\sigma = 0$, that is $s = j\omega$, and you get the Fourier transform back.

```formula
$$X(j\omega) = X(s)\Big|_{s = j\omega} \qquad \text{(valid when the } j\omega \text{ axis lies inside the ROC, defined below)}$$
```

## The definition

Putting $s$ into the integral gives the **bilateral** (two-sided) Laplace transform. For systems switched on at $t = 0$ we use the **unilateral** (one-sided) form, which starts the integral just before $t = 0$.

```definition
**Bilateral Laplace transform:** $\;X(s) = \displaystyle\int_{-\infty}^{\infty} x(t)\,e^{-st}\,dt$

**Unilateral Laplace transform:** $\;X(s) = \mathcal L\{x(t)\} = \displaystyle\int_{0^-}^{\infty} x(t)\,e^{-st}\,dt$

- $0^-$ means "an instant just before $t = 0$". Starting there keeps anything that happens exactly at $t = 0$ (an impulse, a sudden jump).
- For a signal that is zero before $t = 0$, both forms give the same answer.
- $\mathcal L$ is read "Laplace transform of"; we write $x(t) \leftrightarrow X(s)$ for a transform pair.
```

In this chapter "Laplace transform" means the unilateral one, unless we are talking about left-sided signals and the ROC, where we need the bilateral one.

### What $X(s)$ means for a real $s$

Take a real value, say $s = 2$. Then $X(2) = \int x(t)e^{-2t}dt$ is simply the **area under $x(t)e^{-2t}$**. For the step, the area under $e^{-st}$ is $1/s$ (worked out below): 1 for $s = 1$, 0.5 for $s = 2$. A bigger $s$ brakes harder, so less area is left.

![For a real s, F(s) is the area under f(t) times e^(-st); for the unit step the area is 1/s](fig:ss5-step-area)

## The region of convergence (ROC)

The damping only works if $\sigma$ is big enough. For $e^{t}u(t)$ we needed $\sigma > 1$; with $\sigma = 0.5$ the product $e^{0.5t}$ still grows. So every Laplace transform comes with a list of the $s$ values for which the integral is finite.

```definition
**Region of convergence (ROC):** the set of values of $s$ for which the Laplace integral gives a finite answer. It depends only on $\sigma = \text{Re}(s)$, so its edges are always **vertical lines** in the s-plane.
```

Let us find a transform and its ROC together.

```example Right-sided exponential
:::given
$x_1(t) = e^{-at}u(t)$, with $a$ a real constant (for example $a = 1$).
:::find
$X_1(s)$ and its ROC.
:::idea We multiply by e^(−st), a brake, and take the area. The brake must be stronger than the growth.
:::step Write the definition (the signal is zero for $t < 0$)
$\int_0^\infty e^{-at}e^{-st}\,dt$
:::step Join the exponents
$\int_0^\infty e^{-(s+a)t}\,dt$
:::step Integrate
$\left[\dfrac{e^{-(s+a)t}}{-(s+a)}\right]_0^\infty$
:::step The top limit: $e^{-(s+a)t} \to 0$ only if $\text{Re}(s + a) > 0$, that is $\sigma > -a$
$0$
:::step The bottom limit ($t = 0$, $e^0 = 1$)
$\dfrac{1}{-(s+a)}$
:::step Top minus bottom
$0 - \dfrac{1}{-(s+a)} = \dfrac{1}{s+a}$
:::answer
$X_1(s) = \dfrac{1}{s+a}$, ROC: $\sigma > -a$. For $a = 1$: $\dfrac{1}{s+1}$ with ROC $\sigma > -1$.
Sense check: at $s = -a$ the formula blows up (a **pole**), and the ROC stops exactly there.
:::more **A brake on a rolling car:** e^(−st) is the brake. If the brake is stronger than the slope, the car stops and the area is finite.

**Wrong turns**
- ROC σ > a: sign: for a = 1 the pole is at −1, so σ > −1.
- 1/(s − a).
- ROC left away: then two different signals have the same formula: next example.

**Test at one point:** a = 1, s = 1: ∫e^(−2t)dt = ½ = 1/(1 + 1) ✓.

**What a growing signal does:** a = −3: e^(3t): 1/(s − 3), ROC σ > 3: Laplace can treat it, Fourier not: this is the reason for the extra σ.

**When does the Fourier transform exist too?** If the axis σ = 0 lies inside the ROC: a > 0: put s = jω ✓.

**Picture for all right-sided signals:** ROC lies to the right of the rightmost pole.

**In circuits** a = 1/RC: pole at −1/τ: the further left, the quicker it dies.
:::remember **1/(s + a), right side: σ > −a.**
```

A **pole** is a value of $s$ that makes $X(s)$ infinite (the denominator becomes zero). Here the pole is at $s = -a$. A **zero** is a value of $s$ that makes $X(s)$ zero (the numerator becomes zero).

### Same formula, different signal

Now look at a signal that lives only **before** $t = 0$: $x_2(t) = -e^{-at}u(-t)$. Here $u(-t)$ is 1 for $t < 0$ and 0 after, so the signal is "switched off" at $t = 0$.

```example Left-sided exponential
:::given
$x_2(t) = -e^{-at}u(-t)$ (bilateral transform needed).
:::find
$X_2(s)$ and its ROC.
:::idea The same formula, but the signal lives on the left, so the region is on the other side.
:::step Definition: the signal is non-zero only for $t < 0$
$\int_{-\infty}^{0} -e^{-at}e^{-st}\,dt$
:::step Join the exponents
$-\int_{-\infty}^{0} e^{-(s+a)t}\,dt$
:::step Integrate
$-\left[\dfrac{e^{-(s+a)t}}{-(s+a)}\right]_{-\infty}^{0}$
:::step At $t = 0$
$\dfrac{1}{-(s+a)}$
:::step As $t \to -\infty$, $e^{-(s+a)t} = e^{(s+a)\lvert t\rvert} \to 0$ only if $\text{Re}(s+a) < 0$, that is $\sigma < -a$
$0$
:::step Top minus bottom, with the minus sign in front
$-\left[\dfrac{1}{-(s+a)} - 0\right] = \dfrac{1}{s+a}$
:::answer
$X_2(s) = \dfrac{1}{s+a}$, ROC: $\sigma < -a$. The **same formula** as before, but a different ROC.
:::more **A person seen from the front and from the back:** same clothes, other person.

**Wrong turns**
- −1/(s + a).
- ROC σ > −a.
- "The minus in front makes it negative": it is cancelled by the limits.

**Why the minus in the signal?** Only so that both formulas come out equal: textbooks love this pair to show that the ROC is part of the answer ✓.

**Test:** a = 1, s = −2: −∫_{−∞}^0 e^(t)dt = −1; formula 1/(−2 + 1) = −1 ✓.

**Table**

| signal | formula | ROC |
|---|---|---|
| e^(−at)u(t) | 1/(s + a) | right of −a |
| −e^(−at)u(−t) | 1/(s + a) | left of −a |

**When are you safe without ROC?** If the text says causal, or "unilateral", or t ≥ 0: always right-sided ✓ all circuit problems.

**GATE question form:** "How many signals have this X(s)?" With two poles: three ROCs → three signals.
:::remember **Without the ROC the signal is not known.**
```

![A right-sided and a left-sided signal with the same formula 1/(s+1): the ROC lies to the right of the pole for the first, to the left for the second](fig:ss5-roc-same)

This is the most important fact about the ROC: **a formula alone does not fix the signal; the formula plus the ROC does.** In the unilateral transform we always assume the signal is right-sided (it starts at $t = 0$), so we can drop the ROC from our answers. But exam questions on the two-sided transform test exactly this.

### The rules of the ROC

These rules follow from the two examples:

1. **No pole inside the ROC.** At a pole the transform is infinite, so the integral cannot converge there.
2. **Right-sided signal** (zero before some time): if the damping works for one $\sigma$, it works even better for any bigger $\sigma$. So the ROC is everything **to the right of the rightmost pole**.
3. **Left-sided signal** (zero after some time): by the mirror argument, the ROC is **to the left of the leftmost pole**.
4. **Two-sided signal**: it has a right part and a left part, and both must converge at once. The ROC is a **vertical strip** between two poles. If the two parts have no common $\sigma$, the signal has **no Laplace transform**.
5. **Finite-duration signal** (bounded, and zero outside a finite interval): the integral covers a finite time of a bounded function, so it is finite for every $s$. The ROC is the **whole s-plane**, so it can have **no poles at all**.

![The four kinds of ROC: right-sided, left-sided, two-sided strip and finite duration (whole plane)](fig:ss5-roc-types)

```example A two-sided signal and its strip
:::given
$x(t) = e^{-t}u(t) + e^{2t}u(-t)$.
:::find
$X(s)$ and its ROC.
:::idea One part asks for more than −1, the other for less than 2. Both are happy only between.
:::step Right part $e^{-t}u(t)$: from the right-sided example with $a = 1$
$\dfrac{1}{s+1}$, ROC $\sigma > -1$
:::step Left part $e^{2t}u(-t)$ is minus the left-sided signal $-e^{-at}u(-t)$ with $a = -2$, so it is minus that result
$-\dfrac{1}{s-2}$, ROC $\sigma < 2$
:::step Both must converge together: the overlap of $\sigma > -1$ and $\sigma < 2$
$-1 < \sigma < 2$
:::answer
$X(s) = \dfrac{1}{s+1} - \dfrac{1}{s-2}$, ROC: the strip $-1 < \sigma < 2$.
If instead the left part were $e^{-2t}u(-t)$ (ROC $\sigma < -2$), there would be no overlap with $\sigma > -1$, and the signal would have **no** Laplace transform.
:::more **A corridor between two walls:** the right part builds the left wall at −1, the left part the right wall at 2.

**Wrong turns**
- 1/(s + 1) + 1/(s − 2): sign of the left part.
- ROC σ > 2 or σ < −1.
- "No transform, since e^(2t) grows": it lives only for t < 0, where it dies ✓.

**One fraction:** ((s − 2) − (s + 1))/((s + 1)(s − 2)) = −3/((s + 1)(s − 2)).

**Test at s = 0:** ∫₀^∞e^(−t) + ∫_{−∞}^0 e^(2t) = 1 + ½ = 1.5; formula 1 + ½ ✓: s = 0 is the plain area.

**No strip:** e^(−t)u(t) + e^(−3t)u(−t): σ > −1 and σ < −3: nothing: no transform at all.

**Fourier?** The jω axis lies inside the strip: yes ✓.

**Even signal e^(−|t|):** strip −1 < σ < 1: 2/(1 − s²): with s = jω: 2/(1 + ω²) ✓ the known pair.
:::remember **Two-sided → a strip.**
```

## Working out the standard pairs

Now we build the table of pairs that every later lesson uses. Each pair comes straight from the definition. All the signals below start at $t = 0$, so their ROC is to the right of their rightmost pole.

### The impulse

The **unit impulse** $\delta(t)$ is a very tall, very thin pulse at $t = 0$ whose **area is 1** (a sudden kick, like a hammer tap). Its key property ("sifting"): when it multiplies a smooth function $g(t)$ and we integrate, it picks out the value $g(0)$, because it is zero everywhere except at $t = 0$.

$$\mathcal L\{\delta(t)\} = \int_{0^-}^{\infty}\delta(t)\,e^{-st}\,dt = e^{-s\cdot 0} = 1$$

The integral starts at $0^-$, so the impulse at $t = 0$ is fully inside. ROC: all $s$. The same reasoning for an impulse at $t = T$ picks out $e^{-sT}$: $\;\delta(t - T) \leftrightarrow e^{-sT}$.

### The step and the delayed step

```example Transform of the unit step
:::given
$f(t) = u(t)$ (1 for $t \ge 0$).
:::find
$F(s)$.
:::idea A step is an exponential that does not decay.
:::step Definition
$\int_0^\infty 1\cdot e^{-st}\,dt$
:::step Integrate
$\left[\dfrac{e^{-st}}{-s}\right]_0^\infty$
:::step At $\infty$ the term is 0 (for $\sigma > 0$); at 0 it is $\dfrac{1}{-s}$
$0 - \left(-\dfrac1s\right)$
:::answer
$\dfrac1s$, ROC: $\sigma > 0$. (The same as $e^{-at}u(t)$ with $a = 0$: a pole at the origin.)
:::more **A switch that stays on:** its signal never dies, so the pole sits exactly on the border: at 0.

**Wrong turns**
- s.
- 1/s + πδ: that is the Fourier version.
- ROC all s.

**In circuits:** a battery of 12 V switched on at t = 0: 12/s ✓ the first line of nearly each problem.

**u(−t):** −1/s with σ < 0.

**Constant 1 for all time:** no two-sided transform: σ > 0 and σ < 0.

**Division by s = integration** ✓: δ → 1; step → 1/s; ramp → 1/s²: a ladder: each rung one integration.

**Final value check:** s · 1/s = 1 ✓.

**A charged capacitor** is drawn as a source v₀/s in series: the same step.

**Units:** if f is in volts, F is in volt-seconds.
:::remember **1/s.**
```

```example Transform of a delayed step
:::given
$f(t) = u(t - \tau)$: 0 until $t = \tau$, then 1.
:::find
$F(s)$.
:::idea The same area, only starting later.
:::step The signal is zero before $\tau$, so the integral starts at $\tau$
$\int_\tau^\infty e^{-st}\,dt$
:::step Integrate
$\left[\dfrac{e^{-st}}{-s}\right]_\tau^\infty$
:::step Top limit 0, bottom limit $\dfrac{e^{-s\tau}}{-s}$
$0 - \dfrac{e^{-s\tau}}{-s}$
:::answer
$\dfrac{e^{-s\tau}}{s}$. The delay shows up as a factor $e^{-s\tau}$ (lesson 2 proves this for any signal).
Do not confuse it with $e^{-s\tau}$ alone, which is the delayed **impulse** $\delta(t - \tau)$.
:::more **The same train, one hour later:** all cars are the same, only a note "+τ" hangs on the engine.

**Wrong turns**
- 1/(s − τ).
- e^(+sτ)/s.
- e^(−sτ): impulse.
- (1/s) − τ.

**Test:** τ large → 0 ✓; τ = 0 → 1/s ✓.

**Real part check:** τ = 1, s = 1: ∫₁^∞e^(−t) = 0.368 = e^(−1)/1 ✓.

**Pulse from it:** u(t) − u(t − τ): (1 − e^(−sτ))/s ✓ next but some.

**In control:** e^(−sτ) is the "dead time": a pipe, a conveyor belt, the computing time of a drive: size 1, angle −ωτ: makes loops unstable.

**In Fourier:** e^(−jωτ) ✓ same.

**Staircase:** steps at 0, 1, 2 with height 1: (1 + e^(−s) + e^(−2s))/s ✓ brick building: see each jump, write e^(−s·time)/s × height.
:::remember **Delay τ → factor e^(−sτ).**
```

### The ramp and the powers of $t$

For $t\,u(t)$ we need **integration by parts**: $\int u\,dv = uv - \int v\,du$, which is the product rule of differentiation run backwards.

```example Transform of the ramp
:::given
$f(t) = t\,u(t)$.
:::find
$F(s)$.
:::idea A ramp is the step added up once more.
:::step Definition
$\int_0^\infty t\,e^{-st}\,dt$
:::step By parts: take "$u$" $= t$ and "$dv$" $= e^{-st}dt$, so $du = dt$ and $v = \dfrac{e^{-st}}{-s}$
$\left[t\cdot\dfrac{e^{-st}}{-s}\right]_0^\infty - \int_0^\infty \dfrac{e^{-st}}{-s}\,dt$
:::step First part: at $\infty$ the exponential beats $t$ (for $\sigma > 0$), giving 0; at 0, $t = 0$ gives 0
$0$
:::step Second part: take $-\dfrac{1}{-s} = \dfrac1s$ outside; what is left is the step integral $\dfrac1s$
$\dfrac1s\cdot\dfrac1s$
:::answer
$\dfrac{1}{s^2}$, ROC: $\sigma > 0$.
:::more **A queue that grows by one each minute.**

**Wrong turns**
- 1/s · t.
- 2/s².
- s².

**Second way:** ramp = integral of the step: (1/s)/s ✓ no integration by parts. Third way: −d/ds(1/s) = 1/s² ✓.

**Row:** t → 1/s²; t² → 2/s³; t³ → 6/s⁴; tⁿ → n!/s^(n+1).

**½ as well:** √t → √π/(2s^1.5) ✓ comes in GATE.

**Slope 5:** 5/s². **From 2 s on:** e^(−2s)/s².

**In control:** ramp input: "follow a moving target": type 1 needed.

**In circuits:** a coil at constant voltage: i = Vt/L: I = V/(Ls²) ✓ V/s divided by sL.

**Triangle and saw tooth** are built from ramps: up at 0, −2 at the top, + at the end ✓.

**Double pole at 0:** signal grows like t: one more pole at 0, one more power of t.
:::remember **1/s². In general n!/s^(n+1).**
```

The same two steps work for any power $t^n$ ($n = 1, 2, 3, \dots$): the boundary part is always 0, and the integral that is left is the one for $t^{n-1}$, multiplied by $n/s$:

$$\mathcal L\{t^n\} = \frac{n}{s}\,\mathcal L\{t^{n-1}\}$$

Start from $\mathcal L\{t^0\} = \mathcal L\{1\} = 1/s$ and climb: $\;t \to \dfrac{1}{s}\cdot\dfrac{1}{s} = \dfrac{1}{s^2}$, $\;t^2 \to \dfrac{2}{s}\cdot\dfrac{1}{s^2} = \dfrac{2}{s^3}$, $\;t^3 \to \dfrac{3}{s}\cdot\dfrac{2}{s^3} = \dfrac{6}{s^4}$. The pattern is

$$\mathcal L\{t^n\} = \frac{n!}{s^{n+1}}, \qquad n! = 1\cdot2\cdot3\cdots n$$

### The exponential times $t$

In every integral above, $e^{-at}$ only joins $e^{-st}$ to make $e^{-(s+a)t}$. So **anything we found for $f(t)$, we get for $e^{-at}f(t)$ by writing $s + a$ in place of $s$** (lesson 2 proves this in general). With $f = t$:

$$t\,e^{-at} \leftrightarrow \frac{1}{(s+a)^2}, \qquad t^n e^{-at} \leftrightarrow \frac{n!}{(s+a)^{n+1}}$$

### Cosine and sine, by Euler's formula

Euler's formula $e^{j\omega t} = \cos\omega t + j\sin\omega t$, used with $+\omega$ and $-\omega$ and then added or subtracted, gives

$$\cos\omega t = \frac{e^{j\omega t} + e^{-j\omega t}}{2}, \qquad \sin\omega t = \frac{e^{j\omega t} - e^{-j\omega t}}{2j}$$

Each piece is an exponential, and we already know $e^{-at} \leftrightarrow \dfrac{1}{s+a}$. For $e^{j\omega t}$ put $a = -j\omega$; for $e^{-j\omega t}$ put $a = j\omega$.

```example Transform of the cosine
:::given
$f(t) = \cos\omega t\;u(t)$.
:::find
$F(s)$.
:::idea A cosine is two turning arrows.
:::step Transform each exponential
$\dfrac12\left[\dfrac{1}{s - j\omega} + \dfrac{1}{s + j\omega}\right]$
:::step Common denominator: $(s - j\omega)(s + j\omega) = s^2 - j^2\omega^2$
$s^2 + \omega^2$ (because $j^2 = -1$)
:::step Numerator: $(s + j\omega) + (s - j\omega)$
$2s$
:::step Put together
$\dfrac12\cdot\dfrac{2s}{s^2 + \omega^2}$
:::answer
$\cos\omega t \leftrightarrow \dfrac{s}{s^2 + \omega^2}$, ROC $\sigma > 0$. Poles at $s = \pm j\omega$, on the $j\omega$ axis: a wave that neither grows nor dies, exactly as the s-plane picture said.
:::more **A wheel seen from the side:** two arrows, one turning left, one right; together they move only up and down.

**Wrong turns**
- ω/(s² + ω²): sine.
- s/(s² − ω²): that is cosh.
- s² + ω put with 50: ω = 314.

**Test by start value:** s · s/(s² + ω²) → 1 = cos 0 ✓. For the sine: sω/(s² + ω²) → 0 ✓. So one never needs to be unsure.

**With amplitude and angle:** cos(ωt + φ) = cos ωt cos φ − sin ωt sin φ: (s cos φ − ω sin φ)/(s² + ω²) ✓: cos(t + 60°): (0.5s − 0.866)/(s² + 1).

**cos²:** ½ + ½cos 2ωt: 1/(2s) + s/(2(s² + 4ω²)).

**At s = 0:** 0: mean value of a cosine ✓.

**With damping:** (s + a)/((s + a)² + ω²).

**An L-C circuit** with a charged capacitor gives just this voltage.
:::remember **s/(s² + ω²).** Starts at 1.
```

```example Transform of the sine
:::given
$f(t) = \sin\omega t\;u(t)$.
:::find
$F(s)$.
:::idea The same with a minus between.
:::step Transform each exponential
$\dfrac{1}{2j}\left[\dfrac{1}{s - j\omega} - \dfrac{1}{s + j\omega}\right]$
:::step Numerator over the common denominator: $(s + j\omega) - (s - j\omega)$
$2j\omega$
:::step Put together
$\dfrac{1}{2j}\cdot\dfrac{2j\omega}{s^2 + \omega^2}$
:::answer
$\sin\omega t \leftrightarrow \dfrac{\omega}{s^2 + \omega^2}$. Memory check: the sine starts at 0 and the cosine at 1; the cosine's transform has $s$ on top.
:::more **A swing pushed from its resting place:** starts at 0 with full speed.

**Wrong turns**
- s on top.
- 1/(s² + ω²): the ω forgotten: that is (1/ω) sin ωt ✓ often needed in inverse problems.
- ω².

**Start slope:** s²F → ω ✓ = derivative of sin ωt at 0.

**From cosine:** integral: ω · (1/s) · s/(s² + ω²) ✓.

**sin 2t with 3 in front:** 6/(s² + 4).

**Inverse training:** 5/(s² + 9) = (5/3) · 3/(s² + 9) → 1.667 sin 3t ✓ always first make ω on top.

**sinh:** ω/(s² − ω²): poles ±ω: grows.

**Half sine pulse** (0 to π/ω): sine + sine delayed by π/ω: ω(1 + e^(−πs/ω))/(s² + ω²) ✓: rectifier.

**The poles lie on the axis:** no final value ✓ lesson 4.
:::remember **ω/(s² + ω²).** Starts at 0.
```

### Damped cosine and sine

$e^{-at}\cos\omega t$ is the cosine with the extra factor $e^{-at}$, so (by the "$s + a$ in place of $s$" rule)

$$e^{-at}\cos\omega t \leftrightarrow \frac{s+a}{(s+a)^2 + \omega^2}, \qquad e^{-at}\sin\omega t \leftrightarrow \frac{\omega}{(s+a)^2 + \omega^2}$$

The poles are at $s = -a \pm j\omega$: real part $-a$ (the decay), imaginary part $\pm\omega$ (the wave). ROC: $\sigma > -a$.

### A finite pulse has no pole

```example A rectangular pulse
:::given
$p(t) = u(t) - u(t - T)$: height 1 from $t = 0$ to $t = T$, zero elsewhere.
:::find
$P(s)$, and whether it has a pole.
:::idea On, and later off.
:::step Transform each part (the transform of a difference is the difference of the transforms)
$\dfrac1s - \dfrac{e^{-sT}}{s}$
:::step Combine
$\dfrac{1 - e^{-sT}}{s}$
:::step Near $s = 0$: $e^{-sT} \approx 1 - sT$, so the numerator $\approx sT$
$\dfrac{sT}{s} = T$
:::answer
$P(s) = \dfrac{1 - e^{-sT}}{s}$, which is finite ($= T$, the area of the pulse) at $s = 0$. The $s$ underneath is cancelled by the zero of the top: **no pole**. ROC = the whole s-plane, as rule 5 said.
:::more **A light switched on and off again:** no trace is left.

**Wrong turns**
- Pole at 0 because of the s below.
- (1 + e^(−sT))/s.
- ROC σ > 0.

**As a series:** T − sT²/2 and so on: nothing explodes: T at s = 0 ✓. (l'Hôpital: Te^(−sT)/1 = T.)

**Zeros instead of poles:** 1 − e^(−sT) = 0 at s = j2πk/T, k ≠ 0: the zeros of the sinc ✓.

**With s = jω:** T e^(−jωT/2) · sin(ωT/2)/(ωT/2) ✓ Fourier pair: size and delay T/2.

**Height A:** × A. **From t₁ to t₂:** (e^(−st₁) − e^(−st₂))/s ✓ the general form.

**RC circuit with a pulse:** (1 − e^(−sT)) × step answer: calculate only the step, then subtract it delayed ✓: saves half of the work.

**In D/A converters:** the hold element has just this transform: "zero-order hold".
:::remember **(1 − e^(−sT))/s; at s = 0 only the area, no pole.**
```

### The table

```formula
| $f(t)$, for $t \ge 0$ | $F(s)$ | ROC | poles |
|---|---|---|---|
| $\delta(t)$ | $1$ | all $s$ | none |
| $\delta(t - T)$ | $e^{-sT}$ | all $s$ | none |
| $u(t)$ | $\dfrac1s$ | $\sigma > 0$ | 0 |
| $u(t - T)$ | $\dfrac{e^{-sT}}{s}$ | $\sigma > 0$ | 0 |
| $t\,u(t)$ (ramp) | $\dfrac{1}{s^2}$ | $\sigma > 0$ | 0 (double) |
| $t^n$ | $\dfrac{n!}{s^{n+1}}$ | $\sigma > 0$ | 0 |
| $e^{-at}$ | $\dfrac{1}{s+a}$ | $\sigma > -a$ | $-a$ |
| $t\,e^{-at}$ | $\dfrac{1}{(s+a)^2}$ | $\sigma > -a$ | $-a$ (double) |
| $\sin\omega t$ | $\dfrac{\omega}{s^2+\omega^2}$ | $\sigma > 0$ | $\pm j\omega$ |
| $\cos\omega t$ | $\dfrac{s}{s^2+\omega^2}$ | $\sigma > 0$ | $\pm j\omega$ |
| $e^{-at}\sin\omega t$ | $\dfrac{\omega}{(s+a)^2+\omega^2}$ | $\sigma > -a$ | $-a \pm j\omega$ |
| $e^{-at}\cos\omega t$ | $\dfrac{s+a}{(s+a)^2+\omega^2}$ | $\sigma > -a$ | $-a \pm j\omega$ |
| pulse $u(t) - u(t-T)$ | $\dfrac{1 - e^{-sT}}{s}$ | all $s$ | none |
```

## Reading the signal from its poles

Look down the last column of the table. The **position of the pole tells you the kind of signal**, exactly as the s-plane picture promised:

```remember
- Pole at $s = 0$ → a constant (step). Double pole at 0 → a ramp.
- Pole at $s = -a$ (left half) → $e^{-at}$, dies out. Pole at $s = +a$ (right half) → $e^{at}$, **grows**.
- Double pole at $-a$ → $t\,e^{-at}$.
- Poles at $\pm j\omega$ (on the axis) → steady sine or cosine.
- Poles at $-a \pm j\omega$ → decaying sinusoid; at $+a \pm j\omega$ → growing sinusoid.
- No poles at all → a finite-duration signal.
- A **delayed step** $u(t-1)$ is $\dfrac{e^{-s}}{s}$; $e^{-s}$ alone would be a delayed impulse $\delta(t-1)$.
```

```example Spot the signal from the pole
:::given
$F(s) = \dfrac{1}{s - 3}$, unilateral.
:::find
$f(t)$, and whether it grows.
:::idea The place of the pole tells how it grows or dies.
:::step Match with $\dfrac{1}{s+a}$
$a = -3$
:::step Table: $e^{-at}$
$e^{-(-3)t} = e^{3t}$
:::answer
$f(t) = e^{3t}u(t)$: the pole is at $s = +3$, in the right half, so the signal **grows** (at $t = 1$ s it is already 20). ROC $\sigma > 3$.
:::more **A bacteria culture:** each second twenty times more.

**Wrong turns**
- e^(−3t).
- "Has no transform since it grows": with σ > 3 it has.
- −e^(3t)u(−t): only if the ROC is σ < 3.

**Growth:** e³ = 20 at 1 s; doubles each 0.23 s.

**Poles and shapes**

| pole | signal |
|---|---|
| −3 | dies quickly |
| 0 | stays |
| +3 | grows |
| ±j3 | swings |
| −1 ± j3 | dying swing |
| 0 double | ramp |

**Real systems with such a pole:** inverted stick, magnetic levitation, fighter plane: need a controller all the time ✓.

**In circuits of R, L, C only:** never: energy cannot come from nothing; with amplifiers yes.

**DC value by H(0):** −⅓: without meaning ✓ stability first.
:::remember **Pole at +3 → e^(3t).**
```

```example Which statement about the two-sided transform is true?
:::given
Four claims: (A) every signal has a two-sided Laplace transform; (B) a bounded signal that is non-zero only for a finite time has no poles; (C) the numbers of finite poles and zeros must be equal; (D) a sum of shifted one-sided exponentials has no poles.
:::find
The true one.
:::idea Try each claim with one simple signal.
:::step (A): $e^{t}$ for all $t$ needs $\sigma > 1$ for its right part and $\sigma < 1$ for its left part: no overlap
false
:::step (B): ROC rule 5, the whole plane, and a pole can never be inside the ROC
true
:::step (C): $\dfrac{1}{s+1}$ has one pole and no finite zero
false
:::step (D): $e^{-at}u(t)$ alone gives $\dfrac{1}{s+a}$, a pole
false
:::answer
(B). This is GATE 2020 Q3 in other words.
:::more **A witness is shaken by one counterexample:** you need no proof, only a clever example.

**Wrong turns**
- (A) believed: "Laplace works for all".
- (C): counting poles at infinity one can make it true: but the text says finite.
- (D): "shifted" gives factors e^(−sT) that have no poles, but the exponentials do.

**Your four test signals:** e^(t) for all t; a pulse; e^(−t)u(t); δ(t) ✓: with them nearly all statements of this kind can be decided.

**(B) in detail:** |∫₀^T f e^(−st)dt| ≤ M · T · e^(|σ|T): always finite ✓.

**What of impulses?** δ(t − 2): e^(−2s): also finite everywhere, though not "bounded".

**Similar true statements**
- ROC never contains a pole.
- Right-sided: ROC a right half plane.
- ROC consists of stripes parallel to the jω axis.
- Stable ↔ ROC contains the jω axis ✓.
:::remember **Finite length and bounded → no poles, ROC everywhere.**
```

## How the exam asks it

```remember
- Laplace = Fourier of $x(t)e^{-\sigma t}$; $s = \sigma + j\omega$; on the $j\omega$ axis it **is** the Fourier transform.
- Unilateral: $F(s) = \int_{0^-}^{\infty} f(t)e^{-st}dt$.
- Step $1/s$, ramp $1/s^2$, $t^n \to n!/s^{n+1}$, $e^{-at} \to 1/(s+a)$, $te^{-at} \to 1/(s+a)^2$, $\sin \to \omega/(s^2+\omega^2)$, $\cos \to s/(s^2+\omega^2)$.
- $u(t - T) \to e^{-sT}/s$; $\delta(t - T) \to e^{-sT}$; $\delta(t) \to 1$.
- ROC: right-sided → right of the rightmost pole; left-sided → left of the leftmost pole; two-sided → strip; finite duration → whole plane (no poles).
- $e^{-at}u(t)$ and $-e^{-at}u(-t)$ have the **same** formula $1/(s+a)$; only the ROC differs.
- The two-sided transform does **not** exist for every signal (e.g. $e^{t}$ for all $t$, or $e^{t^2}$).
```

```watchout
- $e^{+at}$ has its pole at $s = +a$ (right half plane): a **growing** signal.
- $\sin$ has $\omega$ in the numerator; $\cos$ has $s$.
- $(1 - e^{-sT})/s$ only **looks** like it has a pole at 0; the top is also zero there, so it cancels.
- $e^{-sT}$ alone is a delayed impulse, not a delayed step.
```

**Typical GATE-style question:** The Laplace transform of e^{−at}u(t) is (A) 1/(s − a) (B) 1/(s + a) (C) a/(s + a) (D) s/(s + a). Answer: (B)
