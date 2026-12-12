## The building blocks

A few simple signals are used again and again: the step, the ramp, the impulse, the exponential and the sinusoid. Every waveform in an exam (a pulse, a trapezoid, a sawtooth) can be built from them, and every system is tested with them.

## Unit step

```definition
The **unit step** $u(t)$ is 0 before $t = 0$ and 1 after it:
$$u(t) = \begin{cases} 1, & t > 0 \\ 0, & t < 0 \end{cases}$$
It is a switch closed at $t = 0$ onto a 1 V battery. (The value exactly at $t = 0$ does not matter in this subject.)

**Shifted step:** $u(t - 3)$ switches on at $t = 3$ (because $t - 3 > 0$ means $t > 3$).

**Discrete step:** $u[n] = 1$ for $n \ge 0$ and $0$ for $n < 0$. Note $u[0] = 1$.
```

**Multiplying by a step "switches on" a signal:** $e^{-2t}u(t)$ is $e^{-2t}$ for $t > 0$ and zero before.

## Unit ramp

```definition
The **unit ramp** $r(t)$ is a straight line of slope 1 starting at $t = 0$:
$$r(t) = t\,u(t) = \begin{cases} t, & t \ge 0 \\ 0, & t < 0 \end{cases}$$
**Example:** $r(3) = 3$, $r(-2) = 0$. A shifted ramp $r(t - 2) = (t - 2)u(t - 2)$ starts rising at $t = 2$.
```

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

![The four basic signals: unit step u(t), unit ramp r(t), unit impulse δ(t) drawn as an arrow of area 1, and signum sgn(t)](fig:sg1-basic-signals)

## Unit impulse (Dirac delta)

Think of a rectangular pulse of width $\varepsilon$ and height $1/\varepsilon$, starting at $t = 0$. Its **area** is $\varepsilon \times 1/\varepsilon = 1$, whatever $\varepsilon$ is. Now make $\varepsilon$ smaller and smaller: the pulse gets narrower and taller, but the area stays 1. In the limit we get the **unit impulse** $\delta(t)$.

```definition
The **unit impulse** $\delta(t)$ (Dirac delta) is zero everywhere except at $t = 0$, and its total area is 1:
$$\delta(t) = 0 \text{ for } t \ne 0, \qquad \int_{-\infty}^{\infty} \delta(t)\,dt = 1$$
It is drawn as an arrow at $t = 0$; the number written next to the arrow is its **area** (strength), not its height. $5\delta(t - 2)$ is an arrow at $t = 2$ with area 5.

It models a very short, very strong push: a hammer blow, a lightning surge, a short-circuit current spike.
```

```remember
**Properties of the impulse** (asked again and again)
1. **Area:** $\int_{-\infty}^{\infty} \delta(t)\,dt = 1$.
2. **Step and impulse:** $\int_{-\infty}^{t} \delta(\tau)\,d\tau = u(t)$ and $\dfrac{du(t)}{dt} = \delta(t)$. (A step jumps by 1 in zero time; its slope there is an impulse of area 1.)
3. **Product (sampling) property:** $x(t)\,\delta(t - t_0) = x(t_0)\,\delta(t - t_0)$. Only the value of $x$ at $t_0$ survives.
4. **Sifting property:** $\fx{\int_{-\infty}^{\infty} x(t)\,\delta(t - t_0)\,dt = x(t_0)}$. The integral "picks out" the value of $x$ where the impulse sits.
5. **Scaling:** $\fx{\delta(at) = \dfrac{1}{|a|}\,\delta(t)}$. Squeezing time by $a$ squeezes the area by $|a|$.
6. **Even:** $\delta(-t) = \delta(t)$.
```

**Why the scaling rule:** $\delta(2t)$ is the narrow pulse squeezed to half its width (it reaches the same value when $t$ is half as big). Half the width and the same height means half the area, so $\delta(2t) = \tfrac12\delta(t)$.

```example Worked example 1: sifting
Find $\displaystyle\int_{-\infty}^{\infty} (t^2 + 3)\,\delta(t - 2)\,dt$.
:::given $x(t) = t^2 + 3$, impulse at $t_0 = \given{2}$
:::find the value of the integral
:::step Sifting: the integral equals $x(t_0)$. $\fx{\int x(t)\delta(t - t_0)dt = x(t_0)}$
$x(2) = 2^2 + 3$
$= 4 + 3 = 7$
:::answer $\ans{7}$
```

```example Worked example 2: impulse with a scaled time
Find $\displaystyle\int_{-\infty}^{\infty} e^{-t}\,\delta(2t - 4)\,dt$.
:::given $\delta(2t - 4)$, $x(t) = e^{-t}$
:::find the value of the integral
:::step Take the 2 out of the bracket.
$2t - 4 = 2(t - 2)$
so $\delta(2t - 4) = \delta(2(t - 2))$
:::step Scaling rule with $a = 2$. $\fx{\delta(at) = \tfrac{1}{|a|}\delta(t)}$
$\delta(2(t - 2)) = \tfrac12\,\delta(t - 2)$
:::step Sifting at $t = 2$.
integral $= \tfrac12 \times e^{-2}$
:::answer $\ans{\dfrac{1}{2e^{2}}}$
**Trap:** forgetting the $\tfrac12$ gives $e^{-2}$; putting the impulse at $t = 4$ instead of $t = 2$ gives $e^{-4}$.
```

```watchout
- If the impulse lies **outside** the limits of the integral, the answer is 0. Example: $\int_{0}^{5} t\,\delta(t + 1)\,dt = 0$, because the impulse is at $t = -1$.
- If $x(t)$ itself is switched by steps, check that $t_0$ is inside the "on" window. For $x(t) = -t^2\{u(t + 4) - u(t - 4)\}$ (on from −4 to 4), $\int x(t)\delta(t + 3)\,dt = x(-3) = -9$.
```

## Discrete impulse and step

```definition
The **unit sample** (discrete impulse) $\delta[n]$ is 1 at $n = 0$ and 0 at every other $n$:
$$\delta[n] = \begin{cases} 1, & n = 0 \\ 0, & n \ne 0 \end{cases}$$
Unlike $\delta(t)$, it is an ordinary finite number; no limits are needed.
```

```remember
- $\delta[n] = u[n] - u[n - 1]$ (the step minus the step one sample late leaves only the sample at $n = 0$).
- $u[n] = \sum_{k=-\infty}^{n} \delta[k]$ (running sum of the impulse).
- $x[n]\,\delta[n - k] = x[k]\,\delta[n - k]$ and $\sum_n x[n]\,\delta[n - k] = x[k]$.
```

![Discrete unit sample δ[n] (one dot at n = 0) and discrete unit step u[n] (dots of height 1 from n = 0 onwards)](fig:sg1-dt-impulse-step)

```example Worked example 3: a difference that gives an impulse
For $x[n] = a^n u[n]$, find $g[n] = x[n] - a\,x[n - 1]$.
:::given $x[n] = a^n u[n]$
:::find $g[n]$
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

## Building waveforms from steps and ramps

A waveform made of straight pieces can be written as a sum of shifted steps and ramps. Read it from left to right and, at every corner:

```remember
- a **jump** of size $J$ at $t = a$ adds $J\,u(t - a)$;
- a **change of slope** by $\Delta m$ at $t = a$ adds $\Delta m\,r(t - a) = \Delta m\,(t - a)u(t - a)$.

Then check the sum at one time in every piece.
```

```example Worked example 4: a trapezoid from ramps
Write the trapezoid that rises from 0 at $t = 1$ to 1 at $t = 2$, stays at 1 until $t = 3$, and falls back to 0 at $t = 4$, using ramps. Check the sum at $t = 2.5$ and $t = 3.5$.
:::given corners at $t = 1, 2, 3, 4$
:::find the sum of ramps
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
```

![A trapezoid built from four shifted ramps: +r(t−1), −r(t−2), −r(t−3), +r(t−4)](fig:sg1-trapezoid)

## How the exam asks it

- $u(t)$: 0 then 1; $r(t) = t\,u(t)$; $\text{sgn}(t) = 2u(t) - 1$; pulse $= u(t) - u(t - T)$.
- $\delta(t)$: area 1 at $t = 0$; $\int\delta = u$, $u' = \delta$; sifting $\int x(t)\delta(t - t_0)dt = x(t_0)$; $\delta(at) = \delta(t)/|a|$.
- $\delta[n] = 1$ only at $n = 0$; $\delta[n] = u[n] - u[n - 1]$.
- Piecewise-straight waveforms = sum of steps (for jumps) and ramps (for changes of slope).

**Typical GATE-style question:** The value of ∫ from −∞ to ∞ of δ(t − 2)·(t² + 1) dt is (A) 1 (B) 2 (C) 5 (D) 0. Answer: (C)
