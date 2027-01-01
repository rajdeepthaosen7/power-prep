## Describing a step response with numbers

"The response is quick and does not swing much" is not good enough for an engineer. A customer wants numbers: how long until it gets there? How far past the target does it go? When does it stop wobbling? These numbers are the **time-domain specifications**. They are read off the **unit step response**, usually of an underdamped system (topic 3), because most real control systems are designed slightly underdamped: a little overshoot buys a much faster rise.

```definition
- **Delay time** $t_d$: time to reach 50 % of the final value.
- **Rise time** $t_r$: time to rise from 0 to 100 % (underdamped systems) or 10 % to 90 % (overdamped and first-order systems, which never reach 100 %).
- **Peak time** $t_p$: time to reach the first (highest) peak.
- **Peak overshoot** $M_p$: how far the first peak goes above the final value, as a fraction or % of the final value: $M_p = \dfrac{c(t_p) - c(\infty)}{c(\infty)}$.
- **Settling time** $t_s$: time after which the response stays within a band (2 % or 5 %) of the final value.
```

![Delay time (50 %) and rise time (first time at 100 %) on an underdamped step response](fig:ct2-tr-td)

![Peak time, peak overshoot and settling time on one step response](fig:ct2-second)

All five come from the underdamped response derived in topic 3. We use the same names: $\sigma = \zeta\omega_n$ (decay rate), $\omega_d = \omega_n\sqrt{1-\zeta^2}$ (damped frequency), $\cos\theta = \zeta$:

$$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \theta)$$

## Rise time: when does $c(t)$ first reach 1?

$c(t) = 1$ when the subtracted term is zero. The exponential is never zero, so we need $\sin(\omega_dt + \theta) = 0$, i.e. $\omega_dt + \theta = 0, \pi, 2\pi, \dots$ At $t = 0$ the angle is already $\theta$ (between 0 and $\pi/2$), so the **first** time it reaches a multiple of $\pi$ is when $\omega_dt + \theta = \pi$:

```formula
$$t_r = \frac{\pi - \theta}{\omega_d}, \qquad \theta = \cos^{-1}\zeta \ \text{(in radians)}$$
```

More damping makes $\theta$ smaller ($\zeta \to 1$ means $\theta \to 0$) and $\omega_d$ smaller, so $t_r$ grows: **more damping, slower rise.**

## Peak time: where the slope is zero

A peak is where the curve stops rising and starts falling, so its slope is zero: $\dfrac{dc}{dt} = 0$. Let us find the slope.

Differentiate the subtracted term with the product rule:
$$\frac{d}{dt}\left[e^{-\sigma t}\sin(\omega_dt + \theta)\right] = e^{-\sigma t}\left[-\sigma\sin(\omega_dt + \theta) + \omega_d\cos(\omega_dt + \theta)\right]$$

Now use the triangle of topic 3: $\sigma = \omega_n\cos\theta$ and $\omega_d = \omega_n\sin\theta$. The bracket becomes
$$\omega_n\left[\sin\theta\cos(\omega_dt + \theta) - \cos\theta\sin(\omega_dt + \theta)\right] = \omega_n\sin\big(\theta - (\omega_dt + \theta)\big) = -\omega_n\sin\omega_dt$$
using $\sin(a - b) = \sin a\cos b - \cos a\sin b$. The $\theta$ cancels out. Put back the minus sign and the $1/\sqrt{1-\zeta^2}$ in front of the subtracted term:

```formula
$$\frac{dc}{dt} = \frac{\omega_n}{\sqrt{1-\zeta^2}}\,e^{-\zeta\omega_nt}\sin\omega_dt$$
```

(Second way to see it: $\dfrac{dc}{dt}$ is the impulse response, $\mathcal L^{-1}\{T(s)\}$. With $T(s) = \dfrac{\omega_n^2}{(s + \sigma)^2 + \omega_d^2} = \dfrac{\omega_n^2}{\omega_d}\cdot\dfrac{\omega_d}{(s+\sigma)^2 + \omega_d^2}$, the table gives $\dfrac{\omega_n^2}{\omega_d}e^{-\sigma t}\sin\omega_dt$, and $\dfrac{\omega_n^2}{\omega_d} = \dfrac{\omega_n}{\sqrt{1-\zeta^2}}$. Same answer ✓.)

**When is it zero?** The factor in front is never zero, and $e^{-\zeta\omega_nt}$ is never zero. So $\dfrac{dc}{dt} = 0$ only when $\sin\omega_dt = 0$:
$$\omega_dt = \pi, 2\pi, 3\pi, \dots$$
Between $t = 0$ and $\omega_dt = \pi$, $\sin\omega_dt$ is positive, so the output is rising; just after $\pi$ it turns negative, so the output starts to fall. So $\omega_dt = \pi$ is the **first peak**. At $2\pi$ the slope turns positive again: a dip (undershoot). At $3\pi$, the second peak, and so on.

![The slope dc/dt (bottom) is zero exactly where sin ωd t = 0, and those are the peaks and dips of c(t) (top)](fig:ct2-peak-derive)

```formula
$$t_p = \frac{\pi}{\omega_d} = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}}$$
Peaks and dips come every half period of the ringing: at $t = n\pi/\omega_d$.
```

## Peak overshoot: put $t_p$ back in

At $t_p = \pi/\omega_d$, the exponent is $\zeta\omega_nt_p = \dfrac{\zeta\omega_n\pi}{\omega_n\sqrt{1-\zeta^2}} = \dfrac{\pi\zeta}{\sqrt{1-\zeta^2}}$, and the sine is $\sin(\pi + \theta) = -\sin\theta = -\sqrt{1-\zeta^2}$. So
$$c(t_p) = 1 - \frac{e^{-\pi\zeta/\sqrt{1-\zeta^2}}}{\sqrt{1-\zeta^2}}\times\left(-\sqrt{1-\zeta^2}\right) = 1 + e^{-\pi\zeta/\sqrt{1-\zeta^2}}$$
The $\sqrt{1-\zeta^2}$ cancels. The final value is 1, so the overshoot is everything above 1:

```formula
$$M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}} \qquad (\times100 \text{ for } \%)$$
Same thing in pole language: $\dfrac{\zeta}{\sqrt{1-\zeta^2}} = \dfrac{\zeta\omega_n}{\omega_d} = \dfrac{\sigma}{\omega_d}$, so $M_p = e^{-\pi\sigma/\omega_d}$.
```

**The other peaks.** At $t = n\pi/\omega_d$, $\sin(n\pi + \theta) = (-1)^n\sin\theta$, so $c = 1 - (-1)^n M_p^{\,n}$. The first peak is $1 + M_p$, the first dip is $1 - M_p^2$, the second peak $1 + M_p^3$. So each peak is $M_p^2$ times the previous one above the final value (with $M_p = 0.2$: 20 %, then 0.8 %).

**Overshoot depends on $\zeta$ alone.** No $\omega_n$ in the formula. Make the system twice as fast (double $\omega_n$) and the overshoot stays exactly the same; only the time axis shrinks. In the $s$-plane: same $\zeta$ = same ray from the origin = same overshoot.

![Peak overshoot against damping ratio: it falls from 100 % at ζ = 0 to zero at ζ = 1](fig:ct2-overshoot-zeta)

```formula
| $\zeta$ | 0.1 | 0.2 | 0.3 | **0.4** | **0.5** | **0.6** | 0.7 | **0.707** | **0.8** | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $M_p$ (%) | 72.9 | 52.7 | 37.2 | **25.4** | **16.3** | **9.5** | 4.6 | **4.3** | **1.5** | 0.15 | 0 |
```

**Going backwards: $\zeta$ from a measured overshoot.** Let $x = \ln(1/M_p)$. Then $x = \dfrac{\pi\zeta}{\sqrt{1-\zeta^2}}$. Square: $x^2(1 - \zeta^2) = \pi^2\zeta^2$, so $x^2 = \zeta^2(\pi^2 + x^2)$:

```formula
$$\zeta = \frac{\ln(1/M_p)}{\sqrt{\pi^2 + \ln^2(1/M_p)}}$$
```

## Settling time: watch the envelope

The ringing part of $c(t)$ is $\dfrac{e^{-\zeta\omega_nt}}{\sqrt{1-\zeta^2}}\sin(\omega_dt + \theta)$. A sine is never bigger than 1, so the response always stays between two curves, the **envelopes**:
$$1 \pm \frac{e^{-\zeta\omega_nt}}{\sqrt{1-\zeta^2}}$$
Once the envelopes are inside the 2 % band, the response must be too.

![The response stays inside its two envelopes; it has settled once the envelopes enter the 2 % band](fig:ct2-envelope)

So set the envelope's distance from 1 equal to 0.02:
$$\frac{e^{-\zeta\omega_nt_s}}{\sqrt{1-\zeta^2}} = 0.02 \ \Rightarrow\ \zeta\omega_nt_s = \ln\frac{1}{0.02} + \ln\frac{1}{\sqrt{1-\zeta^2}} = 3.91 + (\text{small})$$
For $\zeta = 0.5$ the small part is $\ln(1/0.866) = 0.14$; for usual $\zeta$ it is ignored. That leaves $\zeta\omega_nt_s \approx 3.9 \approx 4$. For a 5 % band, $\ln(1/0.05) = 3.0$.

```formula
$$t_s \approx \frac{4}{\zeta\omega_n} \ \ (2\ \%), \qquad t_s \approx \frac{3}{\zeta\omega_n} \ \ (5\ \%)$$
```

This is a safe (slightly long) estimate: the envelope is the worst case, and the actual wave may slip into the band a little earlier. It is the same "$4\tau$" rule as for first order (topic 2), with $\tau = 1/(\zeta\omega_n)$, the time constant of the envelope.

## Delay time: an approximation

For delay time we must solve $c(t_d) = 0.5$, that is $\dfrac{e^{-\zeta\omega_nt}}{\sqrt{1-\zeta^2}}\sin(\omega_dt + \theta) = 0.5$. Here $t$ sits both inside an exponential and inside a sine, and no algebra can pull it out. So it is solved numerically for many values of $\zeta$, and a straight line is fitted to the results. That fit is the formula. It is an approximation, not a derivation:

```formula
$$t_d \approx \frac{1 + 0.7\zeta}{\omega_n} \qquad (0 < \zeta < 1)$$
```

How good is it? With $\omega_n = 1$: exact $t_d$ is 1.13 s at $\zeta = 0.2$ (formula 1.14), 1.29 s at $\zeta = 0.5$ (formula 1.35), 1.51 s at $\zeta = 0.8$ (formula 1.56). Within about 5 %, good enough for an estimate.

## All the formulas together

```formula
| Quantity | Formula | Depends on |
|---|---|---|
| Damped frequency | $\omega_d = \omega_n\sqrt{1-\zeta^2}$ | imaginary part of the poles |
| Rise time (0–100 %) | $t_r = \dfrac{\pi - \theta}{\omega_d}$, $\theta = \cos^{-1}\zeta$ (rad) | $\zeta$ and $\omega_d$ |
| Peak time | $t_p = \dfrac{\pi}{\omega_d}$ | imaginary part only |
| Peak overshoot | $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ | $\zeta$ only (pole angle) |
| Settling time, 2 % | $t_s = \dfrac{4}{\zeta\omega_n}$ | real part only |
| Settling time, 5 % | $t_s = \dfrac{3}{\zeta\omega_n}$ | real part only |
| Delay time (approx.) | $t_d \approx \dfrac{1 + 0.7\zeta}{\omega_n}$ | $\zeta$ and $\omega_n$ |
```

```remember
- **Overshoot depends only on $\zeta$.** Values to remember: $\zeta = 0.4$ → 25.4 %; 0.5 → 16.3 %; 0.6 → 9.5 %; 0.707 → 4.3 %; 0.8 → 1.5 %.
- **Settling time depends only on $\zeta\omega_n$** (the real part of the poles).
- **Peak time depends only on $\omega_d$** (the imaginary part of the poles).
- More damping → less overshoot but a slower rise. $\zeta \approx 0.4$–0.8 is the usual design range; $\zeta = 0.707$ is a common choice (only 4.3 % overshoot, still a quick rise).
```

```example All specs for one system
:::given $\given{\dfrac{121}{s^2 + 13.2s + 121}}$: $\omega_n = 11$, $\zeta = 0.6$ (topic 3)
:::find $\omega_d$, $t_r$, $t_p$, $M_p$, $t_s$ (2 %), $t_d$
:::idea Find σ and ω_d, then all times come from these two.
:::step $\sqrt{1 - 0.6^2} = \sqrt{1 - 0.36} = \sqrt{0.64}$
$0.8$
:::step $\omega_d = 11\times0.8$
$8.8$ rad/s
:::step $\theta = \cos^{-1}0.6$
$53.1^\circ = 0.927$ rad
:::step $t_r = (\pi - \theta)/\omega_d = (3.142 - 0.927)/8.8$
$2.215/8.8 = 0.252$ s
:::step $t_p = \pi/8.8$
$0.357$ s
:::step Overshoot exponent: $\pi\times0.6/0.8 = 3.142\times0.75$
$2.356$
:::step $M_p = e^{-2.356}$
$0.095$ (9.5 %)
:::step $\zeta\omega_n = 0.6\times11 = 6.6$; $t_s = 4/6.6$
$0.61$ s
:::step $t_d \approx (1 + 0.7\times0.6)/11 = 1.42/11$
$0.129$ s
:::answer $\ans{\omega_d = 8.8\ \text{rad/s},\ t_r = 0.25\ \text{s},\ t_p = 0.36\ \text{s},\ M_p = 9.5\ \%,\ t_s \approx 0.6\ \text{s},\ t_d \approx 0.13\ \text{s}}$. Order check: $t_d < t_r < t_p < t_s$ ✓, as on the picture.
:::more **Two gears drive all the clocks:** σ = 6.6 (dying) and ω_d = 8.8 (swinging).

**Wrong turns**
- $t_p = \dfrac{\pi}{\omega_n}$ = 0.286.
- θ in degrees in $t_r$.
- 0.6 in per cent of overshoot: 60%.
- $t_s = 4\zeta\omega_n$.

**Overshoot depends only on ζ,** all times on both. So making ω_n double: all times half, the same overshoot: the same curve on a compressed time axis.

**Further peaks:** undershoot at 2t_p = 0.71 s: 0.095² = 0.9% below; so practically one peak only.

**Number of swings until calm:** $\dfrac{t_s}{2\pi/\omega_d} = 0.85$.

**5% band:** 3/6.6 = 0.45 s.

**Head arithmetic for ζ = 0.6:** exponent π · ¾ = 2.36; e⁻²·³⁰ = 0.1: a bit less ✓. For ζ = 0.5: 1.81: 16%; ζ = 0.707: π: 4.3%.

**A 6-in-1 example:** if you can do this one without looking, all GATE time-response questions are yours.
:::remember **t_p = π/ω_d, t_s = 4/σ, t_r = (π − θ)/ω_d.**
```

## Using the pole angle

From topic 3: a pole at angle $\theta$ from the negative real axis has $\zeta = \cos\theta$ and real part $\zeta\omega_n = \omega_n\cos\theta$.

<!-- paper: 2024 -->
```example Compare settling times
:::given System 1: $\given{\omega_n = 3\ \text{rad/s},\ \theta = 60^\circ}$. System 2: $\given{\omega_n = 1\ \text{rad/s},\ \theta = 70^\circ}$
:::find Which settles slower?
:::idea How soon it is calm depends only on how far left the pole stands.
:::step Real part, system 1: $3\cos60^\circ$
$3\times0.5 = 1.5$
:::step Real part, system 2: $1\times\cos70^\circ$
$1\times0.342 = 0.34$
:::step $t_s = 4/(\zeta\omega_n)$
$t_{s1} = 4/1.5 = 2.7$ s; $t_{s2} = 4/0.34 = 11.7$ s
:::answer $\ans{\text{System 2 has the longer settling time}}$: its poles are closer to the $j\omega$ axis. (System 2 also overshoots more: $70^\circ$ is a larger angle, so a smaller $\zeta = 0.34$.)
:::more **Who stops first: the one with the better brake, not the one with the better manners.**

**Wrong turns**
- "Larger angle: more swinging, so system 1 with larger ω_n settles slower".
- ω_n alone, or ζ alone: only the **product** counts.
- θ measured from the vertical axis.

**In a picture:** draw both poles: the one nearer to the imaginary axis is the slow one: no formula.

**What if a system had ω_n = 4 and θ = 82°?** 0.56: slower than system 1, though the largest ω_n.

**Peak times:** 1: $\dfrac{\pi}{3\sin60°} = 1.21$ s; 2: $\dfrac{\pi}{\sin70°} = 3.34$ s: here also system 2 slower; but that need not go together.

**For ties:** the same real part → the same settling time, whatever the swinging: poles −2 ± j1 and −2 ± j20: both 2 s.

**Remember:** real part ↔ $t_s$, imaginary part ↔ $t_p$.
:::remember **t_s = 4/(ω_n cos θ).**
```

## Designing from a specification

```example ζ and ωn from overshoot and settling time
:::given A design needs overshoot about $\given{16\ \%}$ and 2 % settling time $\given{2\ \text{s}}$
:::find $\find{\zeta}$ and $\find{\omega_n}$
:::idea Overshoot gives ζ, settling time gives ζω_n.
:::step 16.3 % is a value from the table
$\zeta = 0.5$
:::step $t_s = 4/(\zeta\omega_n) = 2$
$\zeta\omega_n = 4/2 = 2$
:::step $\omega_n = 2/0.5$
$4$ rad/s
:::answer $\ans{\zeta = 0.5,\ \omega_n = 4\ \text{rad/s}}$ → $T(s) = \dfrac{16}{s^2 + 4s + 16}$ ($2\zeta\omega_n = 4$, $\omega_n^2 = 16$).
:::more **The customer says how much and how long; the engineer turns it into two numbers.**

**Wrong turns**
- $\omega_n = 4/0.5 = 8$: 2 s forgotten.
- 5% rule: 3 instead of 4.
- ζ = 0.16.

**Which open loop?** $G = \dfrac{T}{1 - T} = \dfrac{16}{s(s + 4)}$: so: motor with pole −4 and gain 16. Ramp error: 4/16 = 0.25.

**What if both are limits ("at most")?** ζ ≥ 0.5 and σ ≥ 2: any pole left of −2 inside the 60° wedge will do: −2 ± j3.46 is just the corner.

**Peak time** follows: π/3.46 = 0.91 s: a third wish (say 0.5 s) could not be chosen freely: with two parameters only two wishes can be met.

**Table by heart:** 0.4 → 25%, 0.5 → 16.3%, 0.6 → 9.5%, 0.7 → 4.6%, 0.8 → 1.5%. With it nobody needs the logarithm in the exam.
:::remember **M_p: 0.5 → 16 %, 0.6 → 9.5 %, 0.7 → 4.6 %.**
```

```example From a measured response back to the system
:::given A unit step test shows overshoot $\given{M_p = 10\ \%}$ at peak time $\given{t_p = 1\ \text{s}}$
:::find $\find{\zeta}$, $\find{\omega_n}$
:::idea The same backward, with a logarithm.
:::step $\ln(1/M_p) = \ln(1/0.1) = \ln10$
$2.303$
:::step $\ln^2 = 2.303\times2.303$
$5.30$
:::step $\pi^2 + 5.30 = 9.87 + 5.30$
$15.17$, square root $3.895$
:::step $\zeta = 2.303/3.895$
$0.591$
:::step $\omega_d = \pi/t_p = \pi/1$
$3.142$ rad/s
:::step $\sqrt{1 - 0.591^2} = \sqrt{1 - 0.349} = \sqrt{0.651}$
$0.807$
:::step $\omega_n = \omega_d/0.807 = 3.142/0.807$
$3.89$ rad/s
:::answer $\ans{\zeta \approx 0.59,\ \omega_n \approx 3.9\ \text{rad/s}}$. Sense check: 10 % sits between 9.5 % ($\zeta = 0.6$) and 16.3 % ($\zeta = 0.5$), close to 0.6 ✓.
:::more **From the photo of the first swing one knows the whole pendulum.**

**Wrong turns**
- log₁₀: 1 instead of 2.303: ζ = 0.30.
- $\omega_n = \pi$.
- 10 put in instead of 0.1.

**Where does the formula come from?** $\ln\dfrac1{M_p} = \dfrac{\pi\zeta}{\sqrt{1 - \zeta^2}}$: square and solve ✓: if forgotten, derive it: one minute.

**The transfer function:** σ = 2.30, ω_d = 3.14: $(s + 2.3)^2 + 3.14^2 = s^2 + 4.6s + 15.2$. Shortcut: $\sigma = \dfrac{\ln(1/M_p)}{t_p} = 2.303$ ✓ directly: then no ζ is needed for the poles!

**If the step was 5 V and the curve goes to 8 V with peak 9.2:** overshoot = 1.2/8 = 15%, gain 8/5 = 1.6: always relative to the **end value**.

**From two later peaks** (logarithmic decrement): ratio of peaks one period apart: $\delta = \dfrac{2\pi\zeta}{\sqrt{1 - \zeta^2}}$: used for machines and bridges.
:::remember **ζ = L/√(π² + L²), L = ln(1/M_p). ω_n from t_p.**
```

## Dominant poles: when a big system acts like second order

Real systems often have three, four or more poles. Must we derive a new formula each time? No. Remember from topic 1: **each pole adds its own term $e^{pt}$**, and a pole's real part says how fast its term dies. A pole far to the left gives a term that dies very quickly; the poles nearest the $j\omega$ axis give terms that last. For most of the response, only the slow terms are left. So the slowest poles, usually one complex pair, **dominate**, and we can use the second-order formulas of this topic for the whole system.

```definition
**Dominant poles**: the closed-loop poles nearest the $j\omega$ axis (smallest real part). Their terms die slowest, so they set the shape and timing of the response.
```

**Why "5 to 10 times farther" is the rule.** Let the dominant pair have real part $-\sigma$ and an extra real pole sit at $-5\sigma$. The pair's envelope is $e^{-\sigma t}$; the extra term is $e^{-5\sigma t}$. Take $t = 1/\sigma$, one time constant of the envelope, which is early in the response (it settles at about $4/\sigma$). By then the pair's envelope is still at $e^{-1} = 37\ \%$, but the extra term is at $e^{-5} = 0.7\ \%$: practically gone. With a factor of 10 it would be at $e^{-10} = 0.005\ \%$. So:
- factor **5 or more**: the extra term is gone before the main response has taken shape; the approximation is fair;
- factor **10**: the error is tiny;
- factor **2 or 3**: both terms are alive together, and the approximation is poor.

Also, a far pole's term starts small, because its partial-fraction coefficient is small. The same rule applies to a far zero.

```remember
- Drop poles (and zeros) about **5–10 times** farther from the $j\omega$ axis than the dominant pair.
- **Keep the DC gain**: replace each dropped factor by its value at $s = 0$ (as in topic 2).
- Dominant poles near the axis → slow; the design aim is to place the dominant pair, and keep the others far left.
```

![A dominant pair at −1 ± j2 with a third pole far away (at −10) and close by (at −2): the far pole changes almost nothing](fig:ct2-dominant)

```example When is the dominant-pole approximation fair?
:::given $\given{T(s) = \dfrac{5p}{(s^2 + 2s + 5)(s + p)}}$, unit step, with the third pole at $p = 10$ or $p = 2$
:::find The second-order approximation, its specs, and how good it is for each $p$
:::idea The nearest pair leads, if the others are far enough away.
:::step Dominant pair: $s^2 + 2s + 5$; $\omega_n = \sqrt5 = 2.236$, $\zeta\omega_n = 1$
$\zeta = 1/2.236 = 0.447$; poles $-1 \pm j2$
:::step Drop $(s + p)$ but keep the DC gain: its value at $s = 0$ is $p$, and $\dfrac{5p}{p} = 5$
$T(s) \approx \dfrac{5}{s^2 + 2s + 5}$
:::step Approximate specs: $M_p = e^{-\pi\sigma/\omega_d} = e^{-\pi\times1/2}$
$e^{-1.571} = 0.208$ (20.8 %)
:::step $t_p = \pi/\omega_d = \pi/2$; $t_s = 4/\sigma = 4/1$
$t_p = 1.57$ s; $t_s = 4$ s
:::step Ratio of real parts: $p = 10$ gives $10/1 = 10$; $p = 2$ gives $2/1 = 2$
first case passes the 5–10 rule; second fails
:::answer With $p = 10$ the exact response has $M_p = 20.2\ \%$ and $t_p = 1.68$ s: very close to $\ans{20.8\ \%,\ 1.57\ \text{s}}$. With $p = 2$ the exact values are 9.3 % and 2.18 s: the approximation is badly wrong. (With $p = 5$, exact 18.4 %, 1.80 s: fair.)
:::more **A slow third man behind two dancers:** if he is ten steps away, no one sees him; at two steps he spoils the figure.

**Wrong turns**
- $\dfrac{5p}{s^2 + 2s + 5}$: end value p.
- Distance measured from the origin with imaginary parts: only **real parts** are compared.

**Which way does the third pole change things?** It damps: less overshoot, slower. An additional **zero** does the opposite: more overshoot, faster start. So the approximation without the pole is on the "worse" side for overshoot: safe for design.

**Why does p = 2 matter so much?** Its part $e^{-2t}$ has at the peak (1.57 s) still 4%, and its share is large; with p = 10: $e^{-15.7}$: nothing.

**Quick estimate:** the extra pole delays by about 1/p: 0.1 s: 1.57 + 0.1 = 1.67 ✓ (exact 1.68).

**In GATE:** "find the second-order approximation of $\dfrac{1000}{(s^2 + 2s + 5)(s + 100)}$": $\dfrac{10}{s^2 + 2s + 5}$.
:::remember **Third pole at least 5 times farther left.** Keep the DC gain.
```

## Adding a zero or a pole: what changes and why

Designers often add a zero or a pole on purpose (compensators, Chapter 6), so you must know how each one changes the step response.

### Adding a zero to $T(s)$

Take any $T(s)$ and multiply it by $(1 + s/a)$, a zero at $s = -a$. (Written this way, the DC gain stays the same.) The new step response is
$$C_{new}(s) = \left(1 + \frac sa\right)\frac{T(s)}{s} = C(s) + \frac1a\,sC(s)$$
Since the system starts at rest, $sC(s)$ is the transform of $\dfrac{dc}{dt}$. So:

```formula
$$c_{new}(t) = c(t) + \frac1a\,\frac{dc}{dt}$$
A zero adds a little of the response's own **slope** to it.
```

At the start the slope is large and positive, so the new response **rises faster** and **overshoots more**. The closer the zero is to the origin (smaller $a$), the bigger $1/a$, and the bigger the effect. A far zero ($a$ large) changes almost nothing, which is why far zeros can be dropped too.

![Adding a zero at −a to a second-order system (ζ = 0.5): the closer the zero, the faster the rise and the larger the overshoot](fig:ct2-add-zero)

A zero in the **right** half is $(1 - s/a)$: now the slope is **subtracted**, so the response first dips the wrong way. This is the non-minimum-phase behaviour of topic 1.

### Adding a pole to $T(s)$

Multiply $T(s)$ by $\dfrac{1}{1 + s/b}$, a pole at $s = -b$ (DC gain unchanged). This is the same as passing the old output through an extra first-order lag with time constant $1/b$ (topic 2). A first-order lag cannot follow quick changes; it smooths them. So the new response **rises more slowly** and its **overshoot is smaller**. The closer the pole is to the origin (smaller $b$), the stronger the smoothing: with $b = 0.5$ below, the overshoot disappears completely.

![Adding a pole at −b to the same system: the closer the pole, the slower and smoother the response](fig:ct2-add-pole)

### Adding them to the open loop $G(s)$ instead

Careful: adding a pole to the **open-loop** $G(s)$ has a different effect, because the feedback acts on it. Take $G(s) = \dfrac{K}{s(s+1)}$. The closed loop has $s^2 + s + K = 0$: positive coefficients, so it is stable for every $K$. Now add a pole: $G(s) = \dfrac{K}{s(s+1)(s+2)}$. The closed loop is $s^3 + 3s^2 + 2s + K = 0$. Try $K = 6$ and $s = j\sqrt2$: $(j\sqrt2)^3 + 3(j\sqrt2)^2 + 2j\sqrt2 + 6 = -2\sqrt2j - 6 + 2\sqrt2j + 6 = 0$. So at $K = 6$ there are poles on the $j\omega$ axis (it oscillates for ever), and above $K = 6$ it is unstable. **The extra open-loop pole made the closed loop less stable.** An extra open-loop zero does the opposite: it adds damping (topic 5 shows this with derivative control; Chapter 4 shows it on the root locus).

```formula
| Added to | A pole | A zero |
|---|---|---|
| Closed loop $T(s)$ | slower rise, less overshoot | faster rise, more overshoot |
| Open loop $G(s)$ | closed loop less stable, more overshoot | closed loop more damped, more stable |
```

## How the exam asks it

```remember
- $t_r = (\pi - \theta)/\omega_d$; $t_p = \pi/\omega_d$; $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$; $t_s = 4/(\zeta\omega_n)$ (2 %), $3/(\zeta\omega_n)$ (5 %); $t_d \approx (1 + 0.7\zeta)/\omega_n$.
- Peaks where $\sin\omega_dt = 0$; each peak is $M_p^2$ times the previous one.
- Overshoot ↔ $\zeta$ (pole angle); settling ↔ real part; peak time ↔ imaginary part.
- $\zeta = 0.5$ → 16.3 %, 0.6 → 9.5 %, 0.707 → 4.3 %; $\zeta = \ln(1/M_p)/\sqrt{\pi^2 + \ln^2(1/M_p)}$.
- Dominant poles: nearest the $j\omega$ axis; drop poles 5–10 times farther out; keep the DC gain.
- Zero in $T(s)$: faster, more overshoot ($c + \frac1a\dot c$). Pole in $T(s)$: slower, less overshoot. Pole in $G(s)$: less stable.
```

```watchout
- Use $\omega_d$ (not $\omega_n$) in $t_r$ and $t_p$.
- In $t_s$ use $\zeta\omega_n$, the real part, not $\omega_n$ alone.
- $\theta$ in $t_r$ must be in **radians**.
- All these formulas are for the standard second-order form with no zero. With an extra zero or pole nearby, they are only estimates.
```

**Typical GATE-style question:** A unit-step response has 16.3 % peak overshoot. The damping ratio is about (A) 0.3 (B) 0.5 (C) 0.6 (D) 0.707. Answer: (B). Overshoot depends on $\zeta$ alone, and $e^{-\pi\times0.5/0.866} = e^{-1.81} = 0.163$.
