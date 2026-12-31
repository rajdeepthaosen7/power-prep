## The building blocks

A few simple signals are used again and again: the step, the ramp, the impulse, the exponential and the sinusoid. Every waveform in an exam (a pulse, a trapezoid, a sawtooth) can be built from them, and every system is tested with them.

Think of a toy brick set. There are only a few kinds of bricks, but you can build a house, a car or a bridge from them. The step, the ramp and the impulse are our bricks. Learn each brick well, and every "strange" waveform later is just a few bricks put together.

![The four basic signals: unit step u(t), unit ramp r(t), unit impulse δ(t) drawn as an arrow of area 1, and signum sgn(t)](fig:sg1-basic-signals)

## Unit step

Picture a 1 V battery, a switch and a voltmeter. Before the switch is closed the meter reads 0. The moment we close it, at $t = 0$, the meter jumps to 1 and stays there. That reading, as a function of time, is the unit step.

```definition
The **unit step** $u(t)$ is 0 before $t = 0$ and 1 after it:
$$u(t) = \begin{cases} 1, & t > 0 \\ 0, & t < 0 \end{cases}$$
It is a switch closed at $t = 0$ onto a 1 V battery. (The value exactly at $t = 0$ does not matter in this subject.)

**Shifted step:** $u(t - 3)$ switches on at $t = 3$ (because $t - 3 > 0$ means $t > 3$).

**Discrete step:** $u[n] = 1$ for $n \ge 0$ and $0$ for $n < 0$. Note $u[0] = 1$.
```

**Why $u(t - 3)$ switches on at 3, not at −3.** The step is 1 when **whatever is inside the bracket** is positive. Inside is $t - 3$. It becomes positive when $t > 3$. So the switch closes at $t = 3$. Always ask "when is the bracket positive?", never "what number do I see?".

![Uses of the step: u(t − 3) switches on at t = 3; u(t) − u(t − 2) is a pulse from 0 to 2 (a positive step at 0 and a negative step at 2); exp(−2t) u(t) is an exponential switched on at t = 0](fig:sg1-step-uses)

**Multiplying by a step "switches on" a signal:** $e^{-2t}u(t)$ is $e^{-2t}$ for $t > 0$ and zero before. The reason is plain multiplication: before $t = 0$ we multiply by 0, after it by 1.

## Unit ramp

Now let the switch feed a capacitor with a steady current instead. The voltage does not jump; it **climbs** steadily, at a constant slope. That climbing line is a ramp.

```definition
The **unit ramp** $r(t)$ is a straight line of slope 1 starting at $t = 0$:
$$r(t) = t\,u(t) = \begin{cases} t, & t \ge 0 \\ 0, & t < 0 \end{cases}$$
**Example:** $r(3) = 3$, $r(-2) = 0$. A shifted ramp $r(t - 2) = (t - 2)u(t - 2)$ starts rising at $t = 2$.
```

**How the ramp and the step are related.** Add up the area under the step from the far past up to some time $t > 0$. Before 0 the step is 0, so it adds nothing. From 0 to $t$ the step is a rectangle of height 1 and width $t$, so the area is $1 \times t = t$. For $t < 0$ the area is 0. "Area $t$ for $t > 0$, zero before" is exactly the ramp. So **the running area of the step is the ramp**. Going backwards, the slope of the ramp is 1 after $t = 0$ and 0 before, which is the step.

```remember
Step and ramp are linked by integration and differentiation:
$$r(t) = \int_{-\infty}^{t} u(\tau)\,d\tau \qquad \frac{dr(t)}{dt} = u(t)$$
(The area under a step from 0 to $t$ is a rectangle $1 \times t = t$.)
```

## Signum and rectangular pulse

```definition
**Signum** (sign) function: $\text{sgn}(t) = +1$ for $t > 0$ and $-1$ for $t < 0$. It is odd. In terms of the step: $\text{sgn}(t) = 2u(t) - 1$.

**Rectangular pulse** of height 1 from $t = 0$ to $t = T$: $u(t) - u(t - T)$. The first step switches it on at 0; the second (negative) step switches it off at $T$.
```

**Check $\text{sgn}(t) = 2u(t) - 1$ on both sides.** For $t > 0$: $2 \times 1 - 1 = +1$ ✓. For $t < 0$: $2 \times 0 - 1 = -1$ ✓. The "−1" pulls the whole step down by 1, and the "2" makes the jump 2 high, from −1 to +1.

**Check the pulse.** For $0 < t < T$ the first step is on and the second is not yet: $1 - 0 = 1$. For $t > T$ both are on: $1 - 1 = 0$. Before 0 both are off: $0 - 0 = 0$. A pulse of height $A$ from $t = a$ to $t = b$ is therefore $A[u(t - a) - u(t - b)]$. Example: height 4 from $t = 1$ to $t = 6$ is $4[u(t - 1) - u(t - 6)]$.

## Unit impulse (Dirac delta)

Some events are very short and very strong: a hammer blow, a lightning surge, a cricket bat hitting the ball. The force lasts a thousandth of a second, but what matters is its total effect (the force × time, the "push"). We want a signal that is **as short as we like** but still gives a **fixed total push**. Here is how to build it.

Take a rectangular pulse of width $\varepsilon$ (epsilon, a small time) and height $1/\varepsilon$, starting at $t = 0$. Its **area** is $\varepsilon \times 1/\varepsilon = 1$, whatever $\varepsilon$ is. Now make $\varepsilon$ smaller and smaller: the pulse gets narrower and taller, but the area stays 1. In the limit we get the **unit impulse** $\delta(t)$.

![Pulses of width 1, 0.5 and 0.25 with heights 1, 2 and 4: every one has area 1. As the width goes to zero they become an arrow of area 1, the impulse δ(t)](fig:sg1-impulse-limit)

```definition
The **unit impulse** $\delta(t)$ (Dirac delta) is zero everywhere except at $t = 0$, and its total area is 1:
$$\delta(t) = 0 \text{ for } t \ne 0, \qquad \int_{-\infty}^{\infty} \delta(t)\,dt = 1$$
It is drawn as an arrow at $t = 0$; the number written next to the arrow is its **area** (strength), not its height. $5\delta(t - 2)$ is an arrow at $t = 2$ with area 5.

It models a very short, very strong push: a hammer blow, a lightning surge, a short-circuit current spike.
```

The height of $\delta(t)$ is not a useful number (it "goes to infinity"). Only its **area** matters, and that is why we always talk about the area of an impulse.

### Where each property of the impulse comes from

**1. Running area is the step.** Add up the area of $\delta$ from the far past to a time $t$. If $t < 0$ we have not reached the arrow yet: area 0. If $t > 0$ we have passed it: area 1. "0 before, 1 after" is $u(t)$. So $\int_{-\infty}^{t}\delta(\tau)\,d\tau = u(t)$.

**2. The slope of the step is the impulse.** A real switch never jumps in exactly zero time. Let the step rise from 0 to 1 in a short time $\varepsilon$. Its slope during that rise is $1/\varepsilon$, and zero elsewhere. That slope is a pulse of height $1/\varepsilon$ and width $\varepsilon$: area 1. Let $\varepsilon \to 0$: the smooth step becomes $u(t)$ and its slope becomes $\delta(t)$.

![Left: a step that rises from 0 to 1 in a short time ε. Right: its slope, a pulse of height 1/ε and width ε, area 1. As ε shrinks, the left becomes u(t) and the right becomes δ(t)](fig:sg1-step-derivative)

So a **jump** in any signal gives an **impulse** in its derivative, with area equal to the size of the jump. A jump of 5 at $t = 1$, that is $5u(t - 1)$, has derivative $5\delta(t - 1)$.

**3. Product property.** Multiply any smooth signal $x(t)$ by $\delta(t - t_0)$. Everywhere except $t_0$ the impulse is 0, so the product is 0 there. At $t_0$ the impulse is multiplied by the single number $x(t_0)$. So the product is an impulse at $t_0$ with area $x(t_0)$:
$$x(t)\,\delta(t - t_0) = x(t_0)\,\delta(t - t_0)$$

![Left: a signal x(t) and an impulse at t₀. Right: their product is an impulse at t₀ whose area is x(t₀); all other values of x are multiplied by zero](fig:sg1-sifting)

**4. Sifting property.** Now take the area of that product. The area of $x(t_0)\delta(t - t_0)$ is $x(t_0) \times 1 = x(t_0)$. So the integral "sifts out" the single value of $x$ at the impulse, like a sieve that lets only one grain through. With the narrow-pulse picture: the integral is the **average of $x$ over a tiny window** at $t_0$ (height $1/\varepsilon$ × width $\varepsilon$), and as the window shrinks that average becomes $x(t_0)$.

**5. Scaling.** What is $\delta(2t)$? Take the narrow pulse $p(t)$ of width $\varepsilon$ and height $1/\varepsilon$. The squeezed pulse $p(2t)$ reaches each value when $t$ is **half** as big, so it has the **same height** but **half the width**. Its area is $\tfrac12$. So $\delta(2t) = \tfrac12\delta(t)$, and in general $\delta(at)$ has area $1/|a|$.

![Left: the narrow pulse p(t) of width ε, height 1/ε, area 1. Right: p(2t) has the same height and half the width, so its area is ½](fig:sg1-impulse-scaling)

With symbols (for $a > 0$): in $\int\delta(at)\,dt$ put $\tau = at$, so $dt = d\tau/a$, and the integral becomes $\tfrac1a\int\delta(\tau)\,d\tau = \tfrac1a$. For $a < 0$ the limits swap and a minus sign returns, giving $1/|a|$. (Area can never come out negative for an impulse that started with area 1.)

**6. Even.** Put $a = -1$ in the scaling rule: $\delta(-t) = \delta(t)/|-1| = \delta(t)$. Flipping a symmetric arrow at the origin changes nothing.

```remember
**Properties of the impulse** (asked again and again)
1. **Area:** $\int_{-\infty}^{\infty} \delta(t)\,dt = 1$.
2. **Step and impulse:** $\int_{-\infty}^{t} \delta(\tau)\,d\tau = u(t)$ and $\dfrac{du(t)}{dt} = \delta(t)$. (A step jumps by 1 in zero time; its slope there is an impulse of area 1.)
3. **Product (sampling) property:** $x(t)\,\delta(t - t_0) = x(t_0)\,\delta(t - t_0)$. Only the value of $x$ at $t_0$ survives.
4. **Sifting property:** $\fx{\int_{-\infty}^{\infty} x(t)\,\delta(t - t_0)\,dt = x(t_0)}$. The integral "picks out" the value of $x$ where the impulse sits.
5. **Scaling:** $\fx{\delta(at) = \dfrac{1}{|a|}\,\delta(t)}$. Squeezing time by $a$ squeezes the area by $|a|$.
6. **Even:** $\delta(-t) = \delta(t)$.
```

**Where is the impulse?** $\delta(t - t_0)$ "fires" when its bracket is zero: $t - t_0 = 0$, so at $t = t_0$. Thus $\delta(t - 2)$ is at $t = 2$, and $\delta(t + 3)$ is at $t = -3$. Same rule as for the step: look at the bracket.

```example Worked example 1: sifting
Find $\displaystyle\int_{-\infty}^{\infty} (t^2 + 3)\,\delta(t - 2)\,dt$.
:::given $x(t) = t^2 + 3$, impulse at $t_0 = \given{2}$
:::find the value of the integral
:::idea The impulse is a pinprick: it only picks the value where it stands.
:::step Sifting: the integral equals $x(t_0)$. $\fx{\int x(t)\delta(t - t_0)dt = x(t_0)}$
$x(2) = 2^2 + 3$
$= 4 + 3 = 7$
:::answer $\ans{7}$
:::more **What is an impulse?** A very short, very strong stroke with area 1. During the stroke $t^2 + 3$ has no time to change: it is 7. So 7 × area 1 = 7.

**Wrong turns**
- $x(0) = 3$: the impulse stands at 2, not at 0.
- Limits that do not contain the impulse: $\int_3^5$ gives **0**. Always look first whether it lies inside.
- Without the integral: $x(t)\delta(t - 2) = 7\delta(t - 2)$: still an impulse, not a number.

**The cousin δ′:** picks out minus the **slope**: $\int(t^2 + 3)\delta'(t - 2)dt = -4$.

**In use:** a hammer blow on a bell, lightning on a line, and mathematically: every signal is a sum of such impulses: that leads to convolution.
:::remember **∫x(t)δ(t − t₀)dt = x(t₀).**
```

```example Worked example 2: impulse with a scaled time
Find $\displaystyle\int_{-\infty}^{\infty} e^{-t}\,\delta(2t - 4)\,dt$.
:::given $\delta(2t - 4)$, $x(t) = e^{-t}$
:::find the value of the integral
:::idea Squeezed time makes the impulse's area smaller.
:::step Take the 2 out of the bracket.
$2t - 4 = 2(t - 2)$
so $\delta(2t - 4) = \delta(2(t - 2))$
:::step Scaling rule with $a = 2$. $\fx{\delta(at) = \tfrac{1}{|a|}\delta(t)}$
$\delta(2(t - 2)) = \tfrac12\,\delta(t - 2)$
:::step Sifting at $t = 2$.
integral $= \tfrac12 \times e^{-2}$
:::answer $\ans{\dfrac{1}{2e^{2}}}$
**Trap:** forgetting the $\tfrac12$ gives $e^{-2}$; putting the impulse at $t = 4$ instead of $t = 2$ gives $e^{-4}$.
:::more **Why ½?** Squeezing the time by 2 makes the stroke half as long at the same height: half the area.

**Wrong turns** are named above; they are the wrong options of most papers. A safe way: put $u = 2t - 4$, $du = 2dt$: $\frac12\int e^{-(u+4)/2}\delta(u)du = \frac12e^{-2}$ ✓: the substitution does all by itself.

**Minus sign:** δ(−2t + 4): the same as δ(2t − 4): the impulse is even: **|a|**, never a negative area.

**Compare with the step:** u(2t − 4) = u(t − 2): no factor: the step does not care for squeezing.

**Two impulses:** $\delta(t^2 - 4)$: zeros at ±2, each with $\dfrac{1}{|2t|} = \frac14$: $\frac14[\delta(t - 2) + \delta(t + 2)]$.
:::remember **δ(at) = δ(t)/|a|. First take out the factor.**
```

```watchout
- If the impulse lies **outside** the limits of the integral, the answer is 0. Example: $\int_{0}^{5} t\,\delta(t + 1)\,dt = 0$, because the impulse is at $t = -1$.
- If $x(t)$ itself is switched by steps, check that $t_0$ is inside the "on" window. For $x(t) = -t^2\{u(t + 4) - u(t - 4)\}$ (on from −4 to 4), $\int x(t)\delta(t + 3)\,dt = x(-3) = -9$.
```

Why is the first answer 0? The integral adds up area only between 0 and 5. The impulse sits at $t = -1$, outside that window, so between 0 and 5 the product $t\,\delta(t + 1)$ is zero everywhere. No arrow inside, no area.

```example An impulse with a negative shift and a scale of 3
Find $\displaystyle\int_{-\infty}^{\infty} (t^2 + 1)\,\delta(3t + 3)\,dt$.
:::given $\delta(3t + 3)$, $x(t) = t^2 + 1$
:::find the integral
:::idea Set the bracket to zero: there it stands.
:::step Where is the impulse? Set the bracket to zero.
$3t + 3 = 0$
$t = -1$
:::step Take out the 3. $\fx{\delta(at) = \tfrac{1}{|a|}\delta(t)}$
$\delta(3(t + 1)) = \tfrac13\,\delta(t + 1)$
:::step Sift at $t = -1$.
$x(-1) = (-1)^2 + 1 = 2$
integral $= \tfrac13 \times 2$
:::answer $\ans{2/3}$
Sense check: without the scaling the answer would be 2; squeezing time by 3 shrinks the impulse's area to one third ✓.
:::more **Three steps, always the same:** (1) where? bracket = 0. (2) how much? $\dfrac{1}{|a|}$. (3) value of the rest there.

**Wrong turns**
- t = −3: the 3 inside not divided.
- $x(-1) = 0$: $(-1)^2 = +1$.
- Factor 3 instead of ⅓.

**What if the limits were 0 to ∞?** Then −1 is outside: 0. Look at the limits before anything else: the examiner loves this.

**In discrete time there is no such factor:** δ[3n + 3] is simply 1 at n = −1, else 0: a discrete impulse has a height, not an area. So δ[2n] = δ[n].

**A unit:** the impulse δ(t) has the unit 1/s: that is why time scaling changes it.
:::remember **3t + 3 = 0 → t = −1, factor ⅓.**
```

## Discrete impulse and step

In discrete time there is no "narrow pulse in the limit"; there are only samples. So the impulse is simple.

```definition
The **unit sample** (discrete impulse) $\delta[n]$ is 1 at $n = 0$ and 0 at every other $n$:
$$\delta[n] = \begin{cases} 1, & n = 0 \\ 0, & n \ne 0 \end{cases}$$
Unlike $\delta(t)$, it is an ordinary finite number; no limits are needed.
```

![Discrete unit sample δ[n] (one dot at n = 0) and discrete unit step u[n] (dots of height 1 from n = 0 onwards)](fig:sg1-dt-impulse-step)

**Why $\delta[n] = u[n] - u[n - 1]$.** Make a small table. $u[n - 1]$ is the step one sample late: it starts at $n = 1$.

| $n$ | −1 | 0 | 1 | 2 |
|---|---|---|---|---|
| $u[n]$ | 0 | 1 | 1 | 1 |
| $u[n - 1]$ | 0 | 0 | 1 | 1 |
| difference | 0 | **1** | 0 | 0 |

Only $n = 0$ survives: that is $\delta[n]$. This is the discrete version of "the slope of the step is the impulse". Going the other way, adding up $\delta[k]$ from the far past to $n$ gives 0 before $n = 0$ and 1 from $n = 0$ on: the step. The product and sifting rules carry over with sums in place of integrals.

```remember
- $\delta[n] = u[n] - u[n - 1]$ (the step minus the step one sample late leaves only the sample at $n = 0$).
- $u[n] = \sum_{k=-\infty}^{n} \delta[k]$ (running sum of the impulse).
- $x[n]\,\delta[n - k] = x[k]\,\delta[n - k]$ and $\sum_n x[n]\,\delta[n - k] = x[k]$.
```

```example Worked example 3: a difference that gives an impulse
For $x[n] = a^n u[n]$, find $g[n] = x[n] - a\,x[n - 1]$.
:::given $x[n] = a^n u[n]$
:::find $g[n]$
:::idea Two steps, one a sample later: only the first sample is left.
:::step Write $a\,x[n - 1]$.
$x[n - 1] = a^{n - 1}u[n - 1]$
$a\,x[n - 1] = a \cdot a^{n - 1}u[n - 1] = a^{n}u[n - 1]$
:::step Subtract.
$g[n] = a^n u[n] - a^n u[n - 1] = a^n\{u[n] - u[n - 1]\}$
$u[n] - u[n - 1] = \delta[n]$
$g[n] = a^n\delta[n]$
:::step Product property: only $n = 0$ survives.
$a^n\delta[n] = a^0\delta[n] = \delta[n]$
:::answer $\ans{g[n] = \delta[n]}$
**Check by numbers** ($a = 2$): $x = 1, 2, 4, 8, \dots$; $g[0] = 1 - 0 = 1$, $g[1] = 2 - 2 \times 1 = 0$, $g[2] = 4 - 2 \times 2 = 0$. ✓
:::more **Every sample is twice the one before** (a = 2). Take away "twice the one before": nothing is left, except for the first, which has none before it.

**Wrong turns**
- $u[n] - u[n - 1] = 0$: at n = 0 the second one has not begun.
- Forgetting that $a^0 = 1$, also for a = 0.5.

**With z:** $X = \dfrac{1}{1 - az^{-1}}$; times $(1 - az^{-1})$: 1 → δ[n] ✓. This is the whole trick in one line: the system **undoes** the exponential: an inverse filter.

**In continuous time:** $\left(\dfrac{d}{dt} + a\right)e^{-at}u(t) = \delta(t)$ ✓ the same idea.

**Where used:** in hearing aids and telephones to remove echoes: if the echo is known, one takes it away.
:::remember **u[n] − u[n − 1] = δ[n].**
```

## Exponential and sinusoidal signals

```definition
**Real exponential:** $x(t) = Ae^{at}$.
- $a < 0$: decays (example $e^{-2t}$ halves roughly every 0.35 s).
- $a > 0$: grows without limit.
- $a = 0$: a constant.

**Sinusoid:** $x(t) = A\cos(\omega t + \phi)$, amplitude $A$, angular frequency $\omega$ (rad/s), phase $\phi$; period $2\pi/\omega$.

**Complex exponential:** $e^{j\omega t} = \cos\omega t + j\sin\omega t$ (Euler's formula). Its size is always 1 and it turns round a circle once every $2\pi/\omega$ seconds. Also $\cos\omega t = \dfrac{e^{j\omega t} + e^{-j\omega t}}{2}$.

**Damped sinusoid:** $e^{-at}\cos\omega t$ ($a > 0$): a sinusoid whose size dies away, like the ringing of an RLC circuit.
```

![Left: a decaying exponential (a < 0) and a growing one (a > 0). Middle: a damped sinusoid that rings inside a shrinking dashed envelope. Right: a plain sinusoid](fig:sg1-exponentials)

**Where "halves every 0.35 s" comes from.** $e^{-2t}$ falls to half when $e^{-2t} = 0.5$. Take the natural log of both sides: $-2t = \ln 0.5 = -0.693$, so $t = 0.693/2 = 0.35$ s. In general $e^{-at}$ halves every $0.693/a$ seconds, like money losing a fixed share of its value each year.

**The damped sinusoid.** In $e^{-2t}\cos(10t)u(t)$ the cosine swings between +1 and −1, so the product swings between $+e^{-2t}$ and $-e^{-2t}$: those are the dashed **envelope** curves in the picture. The $u(t)$ makes it start at $t = 0$. So it is a decaying ringing that starts at $t = 0$, exactly what a struck bell or an RLC circuit does.

**Euler's formula as a turning arrow.** Picture an arrow of length 1 that turns round a circle at $\omega$ radians per second. At time $t$ it has turned through the angle $\omega t$. Its shadow on the horizontal (real) axis is $\cos\omega t$, and its shadow on the vertical (imaginary) axis is $\sin\omega t$. That is all Euler's formula says: $e^{j\omega t}$ is this arrow, $\cos\omega t + j\sin\omega t$.

![An arrow of length 1 at angle ωt on a circle: its shadow on the real axis is cos ωt and on the imaginary axis sin ωt. exp(−jωt) is the same arrow turning the other way](fig:sg1-euler-circle)

**Getting the cosine back.** Write Euler's formula for the angle $+\omega t$ and for $-\omega t$, remembering $\cos(-\theta) = \cos\theta$ and $\sin(-\theta) = -\sin\theta$:
$$e^{j\omega t} = \cos\omega t + j\sin\omega t \qquad e^{-j\omega t} = \cos\omega t - j\sin\omega t$$
Add them: the $j\sin$ parts cancel and $e^{j\omega t} + e^{-j\omega t} = 2\cos\omega t$. Divide by 2:

```formula
$$\cos\omega t = \frac{e^{j\omega t} + e^{-j\omega t}}{2} \qquad \sin\omega t = \frac{e^{j\omega t} - e^{-j\omega t}}{2j}$$
(The sine comes from subtracting instead of adding, then dividing by $2j$.)
```

This "a cosine is two arrows turning opposite ways" idea is the seed of the Fourier series and the two-sided spectrum in later chapters.

## Building waveforms from steps and ramps

A waveform made of straight pieces can be written as a sum of shifted steps and ramps. Read it from left to right like a car journey: at every corner, either the **height jumps** or the **slope changes**, and each such event needs one brick.

- A **jump** in height of size $J$ at time $a$ is exactly what a step of size $J$ does, so add $J\,u(t - a)$. It changes nothing before $a$, and lifts everything after $a$ by $J$.
- A **change of slope** by $\Delta m$ at time $a$ is exactly what a ramp of slope $\Delta m$ does, so add $\Delta m\,r(t - a)$. It adds nothing before $a$, and after $a$ tilts everything by an extra $\Delta m$.

Because each brick does nothing before its own corner, the corners do not disturb one another. That is why we can simply add them up.

```remember
- a **jump** of size $J$ at $t = a$ adds $J\,u(t - a)$;
- a **change of slope** by $\Delta m$ at $t = a$ adds $\Delta m\,r(t - a) = \Delta m\,(t - a)u(t - a)$.

Then check the sum at one time in every piece.
```

```example Worked example 4: a trapezoid from ramps
Write the trapezoid that rises from 0 at $t = 1$ to 1 at $t = 2$, stays at 1 until $t = 3$, and falls back to 0 at $t = 4$, using ramps. Check the sum at $t = 2.5$ and $t = 3.5$.
:::given corners at $t = 1, 2, 3, 4$
:::find the sum of ramps
:::idea At each corner the slope changes; each change is one ramp.
:::step Slopes in each piece.
before 1: slope 0
1 to 2: slope $(1 - 0)/(2 - 1) = +1$
2 to 3: slope 0
3 to 4: slope $(0 - 1)/(4 - 3) = -1$
after 4: slope 0
:::step Change of slope at each corner. $\fx{\Delta m\,r(t - a)}$
at 1: $0 \to +1$, change $+1$: $+r(t - 1)$
at 2: $+1 \to 0$, change $-1$: $-r(t - 2)$
at 3: $0 \to -1$, change $-1$: $-r(t - 3)$
at 4: $-1 \to 0$, change $+1$: $+r(t - 4)$
:::step Check at $t = 2.5$.
$r(1.5) - r(0.5) - 0 + 0 = 1.5 - 0.5 = 1$ ✓
:::step Check at $t = 3.5$.
$r(2.5) - r(1.5) - r(0.5) + 0 = 2.5 - 1.5 - 0.5 = 0.5$ ✓ (half way down)
:::answer $\ans{x(t) = r(t - 1) - r(t - 2) - r(t - 3) + r(t - 4)}$
This is the signal of GATE 2018 Q39 ($(t - 1)u(t - 1) - (t - 2)u(t - 2) - \dots$).
:::more **Drive along the road:** at each bend note how the slope changes: up by 1, down by 1, down by 1, up by 1. These four numbers **are** the answer.

**Wrong turns**
- Writing the slope instead of its change: at 2 "0" instead of −1.
- Forgetting the last ramp: the signal would fall for ever below zero.

**Check at the end:** the sum of all coefficients must be 0 (flat end): $1 - 1 - 1 + 1$ ✓. And $\sum c\,a = 1 - 2 - 3 + 4 = 0$: height zero ✓. Two free tests.

**Differentiate:** u(t−1) − u(t−2) − u(t−3) + u(t−4): two pulses, one up, one down: slope picture ✓. Twice: four impulses. Transform then at once: $\dfrac{e^{-s} - e^{-2s} - e^{-3s} + e^{-4s}}{s^2}$.
:::remember **Coefficient = new slope − old slope.**
```

![A trapezoid built from four shifted ramps: +r(t−1), −r(t−2), −r(t−3), +r(t−4)](fig:sg1-trapezoid)

When a waveform has **both** jumps and slope changes, use both bricks. The waveform below is 1 from 0 to $T$, drops to 0 at $T$, climbs in a straight line back to 1 at $2T$, and stays there.

![Left: the pieces u(t), −u(t − T), +(t − T)/T · u(t − T) and −(t − 2T)/T · u(t − 2T). Right: their sum, which is 1 up to T, drops to 0, ramps back to 1 at 2T and stays at 1](fig:sg1-jump-ramp-build)

```example Steps and ramps together
Write the waveform in the picture above using steps and ramps, and check it at $t = 1.5T$.
:::given jump +1 at 0; jump −1 at $T$; slope 0 → $1/T$ at $T$; slope $1/T$ → 0 at $2T$
:::find the sum
:::idea A jump is a step, a bend is a ramp.
:::step Jumps. $\fx{J\,u(t - a)}$
$+u(t)$ and $-u(t - T)$
:::step Slope of the climb: rise 1 in time $T$.
$\Delta m = 1/T$
:::step Slope changes. $\fx{\Delta m\,(t - a)u(t - a)}$
at $T$: $+\dfrac{1}{T}(t - T)u(t - T)$
at $2T$: $-\dfrac{1}{T}(t - 2T)u(t - 2T)$
:::step Check at $t = 1.5T$ (half way up the climb, should be 0.5).
$1 - 1 + \dfrac{0.5T}{T} - 0 = 0.5$ ✓
:::answer $\ans{u(t) - u(t - T) + \dfrac{t - T}{T}u(t - T) - \dfrac{t - 2T}{T}u(t - 2T)}$
**Trap:** writing $\dfrac{t - T}{T}u(t)$ would start the ramp at $t = 0$ (below zero before $T$). The step that multiplies a ramp must switch on at the **same** time as the ramp's bracket.
:::more **A list in two columns:** jumps (where, how much), bends (where, by how much). Then write it down without thinking.

**Wrong turns** as named above; and forgetting that at T there are **both**: a jump down and a bend.

**Check at t = 3T:** $1 - 1 + 2 - 1 = 1$: the signal stays at 1 for ever ✓ (slope 0 after 2T at height 1).

**Transform with it:** $\dfrac1s - \dfrac{e^{-sT}}{s} + \dfrac{e^{-sT} - e^{-2sT}}{Ts^2}$: each term has one well-known partner.

**Why do we not write "for 0 < t < T: 1, for …"?** One may; but with steps and ramps the signal is one formula: easy to transform, shift and feed into a system by superposition: the answer to each brick is known (step response, ramp response).
:::remember **Jumps: u. Bends: r.**
```

```example Reading a ramp sum at one time
Find $x(1.5)$ for $x(t) = 2r(t) - 4r(t - 1) + 2r(t - 2)$.
:::given $x(t) = 2r(t) - 4r(t - 1) + 2r(t - 2)$
:::find $x(1.5)$
:::idea Only the ramps that have already begun count.
:::step Each ramp at $t = 1.5$. $\fx{r(t - a) = t - a \text{ if } t > a, \text{ else } 0}$
$r(1.5) = 1.5$
$r(0.5) = 0.5$
$r(-0.5) = 0$
:::step Add with the weights.
$2 \times 1.5 - 4 \times 0.5 + 2 \times 0$
$= 3 - 2 + 0 = 1$
:::answer $\ans{x(1.5) = 1}$
This is a triangle: slope +2 from 0 to 1 (up to height 2), then slope $2 - 4 = -2$ back to 0 at $t = 2$. At 1.5 it is half way down, at 1 ✓.
:::more **Cross out what is still asleep:** at 1.5 the ramp from 2 has not started. Two terms are left.

**Wrong turns**
- $r(-0.5) = -0.5$: a ramp never goes below zero: this would give 0.
- r(1.5) with the weight forgotten.

**Other times:** t = 1: 2; t = 2: $4 - 4 = 0$ ✓; t = 5: $10 - 16 + 6 = 0$ ✓: it stays zero.

**See the triangle from the numbers 2, −4, 2:** up with 2, then $2 - 4 = -2$, then 0. The pattern (1, −2, 1) always means a triangle.

**Energy:** two ramps of height 2 and length 1: $2\times\frac43 = \frac83$.

**The triangle is born** from two equal rectangles by convolution: a fact that you will use in Chapter 2.
:::remember **r(negative) = 0.**
```

## How the exam asks it

```remember
- $u(t)$: 0 then 1; $r(t) = t\,u(t)$; $\text{sgn}(t) = 2u(t) - 1$; pulse $= u(t) - u(t - T)$; height $A$ from $a$ to $b$: $A[u(t - a) - u(t - b)]$.
- $\delta(t)$: area 1 at $t = 0$; $\int\delta = u$, $u' = \delta$, $r' = u$; a jump $J$ gives $J\delta$ in the derivative.
- Sifting $\int x(t)\delta(t - t_0)dt = x(t_0)$ (0 if $t_0$ is outside the limits); $\delta(at) = \delta(t)/|a|$; find where $\delta(at + b)$ sits by setting the bracket to 0.
- $\delta[n] = 1$ only at $n = 0$; $\delta[n] = u[n] - u[n - 1]$.
- $\cos\omega t = (e^{j\omega t} + e^{-j\omega t})/2$; $e^{-at}\cos\omega t\,u(t)$ is a damped sinusoid starting at 0.
- Piecewise-straight waveforms = sum of steps (for jumps) and ramps (for changes of slope).
```

**Typical GATE-style question:** The value of ∫ from −∞ to ∞ of δ(t − 2)·(t² + 1) dt is (A) 1 (B) 2 (C) 5 (D) 0. Answer: (C)
