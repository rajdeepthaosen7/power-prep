## Why second-order systems matter

A first-order system (topic 2) can only creep up to its final value. But many real systems **swing**: a car on its springs after a speed breaker, a door closer that slams past and comes back, a motor shaft that overshoots the wanted angle. To swing, a system needs **two energy stores** that can pass energy back and forth: a mass and a spring (motion ↔ stretch), an inductor and a capacitor (magnetic ↔ electric). Two stores give two poles: a **second-order system**.

Second order matters far beyond these examples. Most practical control systems, even big ones, behave like a second-order system through their two **dominant poles** (topic 4). So the formulas of topics 3 and 4 are used everywhere.

## Deriving the standard form from a real circuit

![A series RLC circuit with the output taken across the capacitor](fig:ct2-rlc)

A voltage $v_{in}$ drives a resistor $R$, an inductor $L$ (henry) and a capacitor $C$ in series. The output is the capacitor voltage $v_c$.

1. Kirchhoff's voltage law: $\;v_{in} = Ri + L\dfrac{di}{dt} + v_c$.
2. The current charges the capacitor: $\;i = C\dfrac{dv_c}{dt}$, so $\dfrac{di}{dt} = C\dfrac{d^2v_c}{dt^2}$.
3. Put these in: $\;v_{in} = RC\dfrac{dv_c}{dt} + LC\dfrac{d^2v_c}{dt^2} + v_c$.
4. Laplace transform, starting from rest ($d/dt \to s$, $d^2/dt^2 \to s^2$): $\;V_{in} = (LCs^2 + RCs + 1)\,V_c$.
5. So $\;\dfrac{V_c}{V_{in}} = \dfrac{1}{LCs^2 + RCs + 1}$. Divide top and bottom by $LC$ to make the $s^2$ term clean:

$$\frac{V_c(s)}{V_{in}(s)} = \frac{1/LC}{s^2 + \dfrac{R}{L}s + \dfrac{1}{LC}}$$

Every second-order system with no zero can be written in this shape. To make the numbers mean something, engineers name the two constants:

```formula
**Standard second-order form**
$$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$
- $\omega_n$ = **undamped natural frequency** (rad/s): how fast it would oscillate with no damping.
- $\zeta$ (zeta) = **damping ratio** (no unit): how strongly the oscillation is damped.
The numerator $\omega_n^2$ makes $T(0) = 1$: a unit step ends at exactly 1.
```

Compare the RLC result term by term:
- $\omega_n^2 = \dfrac{1}{LC}$, so $\omega_n = \dfrac{1}{\sqrt{LC}}$: the familiar LC resonance frequency. With $R = 0$ the circuit would ring at this frequency for ever, energy sloshing between L and C like a swing that nobody stops.
- $2\zeta\omega_n = \dfrac RL$, so $\zeta = \dfrac{R}{2L\omega_n} = \dfrac{R}{2}\sqrt{\dfrac CL}$. Damping comes only from $R$, the only part that turns energy into heat. No $R$, no damping.

Think of a car's suspension: $\omega_n$ is how fast it bounces (set by the spring and the car's mass); $\zeta$ is how good the shock absorbers are.

```example RLC circuit to ωn and ζ
:::given $\given{L = 1\ \text{H}},\ \given{C = 0.01\ \text{F}},\ \given{R = 10\ \Omega}$
:::find $\find{\omega_n}$, $\find{\zeta}$, and the $R$ that makes $\zeta = 1$
:::idea R brakes the swing between L and C.
:::step $LC = 1\times0.01$
$0.01$
:::step $\omega_n = 1/\sqrt{0.01}$
$1/0.1 = 10$ rad/s
:::step $C/L = 0.01/1 = 0.01$, so $\sqrt{C/L}$
$0.1$
:::step $\zeta = \dfrac R2\sqrt{\dfrac CL} = \dfrac{10}{2}\times0.1$
$5\times0.1 = 0.5$
:::step For $\zeta = 1$: $R = 2\sqrt{L/C} = 2\sqrt{100}$
$2\times10 = 20\ \Omega$
:::answer $\ans{\omega_n = 10\ \text{rad/s},\ \zeta = 0.5}$; $\ans{R = 20\ \Omega}$ for critical damping. So $\zeta$ = (actual $R$) ÷ (the $R$ needed for critical damping) $= 10/20$ ✓.
:::remember **ω_n = 1/√(LC), ζ = (R/2)√(C/L).**
```

That last line gives the best plain meaning of $\zeta$: **the damping you have, divided by the damping that would just stop the swinging.**

### The same form from a motor position loop

![A motor position control loop: amplifier, motor, and the integration from speed to angle](fig:ct2-servo-loop)

A motor must turn a load to a wanted angle $\theta_r$. A potentiometer measures the actual angle $\theta$; the error $\theta_r - \theta$ is amplified (gain $K$) into a motor torque.
- The load has inertia $J$ (kg·m²) and friction $B$ (N·m per rad/s). Newton's law for rotation: torque $= J\dfrac{d\omega}{dt} + B\omega$, so speed/torque $= \dfrac{1}{Js + B}$.
- The angle is the integral of the speed: angle/speed $= \dfrac1s$.
- Forward path: $G(s) = \dfrac{K}{s(Js + B)}$. Unity feedback: $T = \dfrac{G}{1 + G} = \dfrac{K}{Js^2 + Bs + K}$. Divide by $J$:

$$T(s) = \frac{K/J}{s^2 + \dfrac BJs + \dfrac KJ} \quad\Rightarrow\quad \omega_n = \sqrt{\frac KJ}, \qquad \zeta = \frac{B}{2J\omega_n} = \frac{B}{2\sqrt{KJ}}$$

Read this carefully, because it is the central trade-off of control design. **Raising the amplifier gain $K$ raises $\omega_n$ (faster) but lowers $\zeta$ (more swinging).** With $J = 1$, $B = 4$: at $K = 16$, $\omega_n = 4$ and $\zeta = 4/(2\times4) = 0.5$; at $K = 64$, $\omega_n = 8$ but $\zeta = 4/(2\times8) = 0.25$. Topic 5 shows how tacho feedback escapes this trade-off.

Notice also: the open loop of this system, written with $\omega_n$ and $\zeta$, is
$$G(s) = \frac{\omega_n^2}{s(s + 2\zeta\omega_n)}$$
(check: $\dfrac{G}{1+G} = \dfrac{\omega_n^2}{s^2 + 2\zeta\omega_ns + \omega_n^2}$ ✓). It is **type 1**. We will use this form in topic 5.

### Reading $\omega_n$ and $\zeta$ from a given denominator

Compare $s^2 + bs + c$ with $s^2 + 2\zeta\omega_n s + \omega_n^2$, term by term:

```formula
$$\omega_n = \sqrt{c}, \qquad 2\zeta\omega_n = b \ \Rightarrow\ \zeta = \frac{b}{2\sqrt c}$$
(First make the $s^2$ coefficient 1 by dividing through.)
```

```example Read ζ and ωn
:::given $\given{\dfrac{121}{s^2 + 13.2s + 121}}$
:::find $\find{\omega_n}$ and $\find{\zeta}$
:::idea Last term first, then the middle one.
:::step $\omega_n = \sqrt{121}$
$11$ rad/s
:::step $2\zeta\omega_n = 13.2$, so $\zeta\omega_n$
$13.2/2 = 6.6$
:::step $\zeta = 6.6/11$
$0.6$
:::answer $\ans{\omega_n = 11\ \text{rad/s},\ \zeta = 0.6}$.
:::remember **ω_n = √c, ζ = b/2ω_n.**
```

## Where the poles are: four kinds of second-order system

The poles are the roots of $s^2 + 2\zeta\omega_ns + \omega_n^2 = 0$. By the quadratic formula:

$$s = \frac{-2\zeta\omega_n \pm \sqrt{4\zeta^2\omega_n^2 - 4\omega_n^2}}{2} = \frac{-2\zeta\omega_n \pm 2\omega_n\sqrt{\zeta^2 - 1}}{2}$$

```formula
$$s = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$$
```

Everything depends on the square root $\sqrt{\zeta^2 - 1}$:
- $\zeta < 1$: the number under the root is negative, so the root is imaginary: $\sqrt{\zeta^2 - 1} = j\sqrt{1 - \zeta^2}$. **Complex poles** $\Rightarrow$ the response oscillates (topic 1).
- $\zeta = 1$: the root is zero. **Two equal real poles** at $-\omega_n$.
- $\zeta > 1$: the root is real. **Two different real poles**, both negative.

```formula
| $\zeta$ | Poles | Step response | Name |
|---|---|---|---|
| $\zeta = 0$ | $\pm j\omega_n$ (on the $j\omega$ axis) | oscillates for ever at $\omega_n$ | **undamped** |
| $0 < \zeta < 1$ | complex: $-\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$ | oscillates, overshoots, settles | **underdamped** |
| $\zeta = 1$ | two equal real: $-\omega_n, -\omega_n$ | fastest response **without** overshoot | **critically damped** |
| $\zeta > 1$ | two different real negative | slow, no overshoot (like two first-order lags) | **overdamped** |
| $\zeta < 0$ | right half plane | grows | unstable |
```

![The four damping cases: pole map (top) and unit step response (bottom); the dashed circle has radius ωn](fig:ct2-damping-cases)

**How the poles move as ζ grows** (with $\omega_n$ fixed). At $\zeta = 0$ they sit on the $j\omega$ axis at $\pm j\omega_n$. As $\zeta$ rises they slide around a circle of radius $\omega_n$ towards the real axis (we prove the "circle" below). At $\zeta = 1$ they meet at $-\omega_n$. For $\zeta > 1$ they split apart along the real axis: one goes left (fast, harmless), one goes right towards the origin (slow). That slow pole is why an overdamped system is sluggish, and why $\zeta = 1$ is the fastest without overshoot: below 1 it overshoots, above 1 one pole creeps towards the origin.

![As ζ rises from 0, the poles slide around the circle of radius ωn, meet at −ωn when ζ = 1, then split along the real axis](fig:ct2-zeta-path)

### A fast test without square roots

For a denominator $s^2 + bs + c$, the kind of roots depends on the **discriminant** $b^2 - 4c$ (the number under the root in the quadratic formula). With $b = 2\zeta\omega_n$ and $c = \omega_n^2$, it is $4\omega_n^2(\zeta^2 - 1)$: it has the same sign as $\zeta^2 - 1$. So:

```remember
- $b^2 < 4c$ → complex poles → **underdamped**
- $b^2 = 4c$ → equal poles → **critically damped**
- $b^2 > 4c$ → real unequal poles → **overdamped**
- $b = 0$ (no $s$ term) → **undamped**
```

```example Classify three systems
:::given P: $\given{s^2 + 5s + 15}$; Q: $\given{s^2 + 10s + 25}$; R: $\given{s^2 + 18s + 35}$
:::find Nature of each
:::idea Compare the middle term with the edge case.
:::step P: $b^2 = 5\times5 = 25$, $4c = 4\times15 = 60$
$25 < 60$ → underdamped
:::step Q: $b^2 = 10\times10 = 100$, $4c = 4\times25 = 100$
equal → critically damped
:::step R: $b^2 = 18\times18 = 324$, $4c = 4\times35 = 140$
$324 > 140$ → overdamped
:::answer $\ans{\text{P underdamped, Q critically damped, R overdamped}}$. Check Q: $s^2 + 10s + 25 = (s + 5)^2$, a double pole ✓.
:::remember **b² against 4c: less → swings, equal → critical, more → slow.**
```

```example Overshoot of an overdamped system
:::given Characteristic equation $\given{s^2 + 16s + 49 = 0}$, step input
:::find Nature of the response
:::idea Before any overshoot formula look at ζ.
:::step $\omega_n = \sqrt{49}$
$7$ rad/s
:::step $\zeta = \dfrac{16}{2\times7}$
$16/14 = 1.14$
:::answer $\ans{\zeta > 1}$: overdamped, **no overshoot**, no oscillation. Never use the overshoot formula (topic 4) before checking that $\zeta < 1$.
:::remember **ζ ≥ 1: no overshoot.**
```

![The same system with four values of the damping ratio ζ, drawn on one set of axes](fig:ct2-zeta)

## The underdamped step response, derived

This is the most important result of the chapter, so we derive it fully. Take $0 < \zeta < 1$ and a unit step.

First, two short names. Let
- $\sigma = \zeta\omega_n$ (the **decay rate**, 1/s): the real part of the poles, without the minus sign;
- $\omega_d = \omega_n\sqrt{1 - \zeta^2}$ (the **damped frequency**, rad/s): the imaginary part of the poles.

So the poles are $-\sigma \pm j\omega_d$. Since $\sigma^2 + \omega_d^2 = \zeta^2\omega_n^2 + \omega_n^2 - \zeta^2\omega_n^2 = \omega_n^2$, the denominator can be written as a perfect square plus a constant ("completing the square"):

$$s^2 + 2\sigma s + \omega_n^2 = (s^2 + 2\sigma s + \sigma^2) + (\omega_n^2 - \sigma^2) = (s + \sigma)^2 + \omega_d^2$$

**Step 1: partial fractions.** $C(s) = \dfrac{\omega_n^2}{s\,(s^2 + 2\sigma s + \omega_n^2)}$. A quadratic factor that will not split into real factors gets a numerator of the form $Bs + D$:
$$\frac{\omega_n^2}{s(s^2 + 2\sigma s + \omega_n^2)} = \frac{A}{s} + \frac{Bs + D}{s^2 + 2\sigma s + \omega_n^2}$$

**Step 2: find A, B, D.** Cover up $s$ and put $s = 0$: $A = \omega_n^2/\omega_n^2 = 1$. For $B$ and $D$, multiply both sides by $s(s^2 + 2\sigma s + \omega_n^2)$:
$$\omega_n^2 = 1\cdot(s^2 + 2\sigma s + \omega_n^2) + (Bs + D)s = (1 + B)s^2 + (2\sigma + D)s + \omega_n^2$$
The left side has no $s^2$ and no $s$, so: $1 + B = 0 \Rightarrow B = -1$, and $2\sigma + D = 0 \Rightarrow D = -2\sigma$. So
$$C(s) = \frac1s - \frac{s + 2\sigma}{(s + \sigma)^2 + \omega_d^2}$$

**Step 3: shape the numerator for the tables.** The standard pairs (frequency-shift property) are
$$e^{-\sigma t}\cos\omega_dt \leftrightarrow \frac{s + \sigma}{(s+\sigma)^2 + \omega_d^2}, \qquad e^{-\sigma t}\sin\omega_dt \leftrightarrow \frac{\omega_d}{(s+\sigma)^2 + \omega_d^2}$$
So split $s + 2\sigma = (s + \sigma) + \sigma$, and write $\sigma = \dfrac{\sigma}{\omega_d}\cdot\omega_d$:
$$C(s) = \frac1s - \frac{s + \sigma}{(s + \sigma)^2 + \omega_d^2} - \frac{\sigma}{\omega_d}\cdot\frac{\omega_d}{(s + \sigma)^2 + \omega_d^2}$$

**Step 4: back to time.**
$$c(t) = 1 - e^{-\sigma t}\left[\cos\omega_dt + \frac{\sigma}{\omega_d}\sin\omega_dt\right]$$

**Step 5: join the cosine and sine into one sine wave.** Here $\dfrac{\sigma}{\omega_d} = \dfrac{\zeta\omega_n}{\omega_n\sqrt{1-\zeta^2}} = \dfrac{\zeta}{\sqrt{1-\zeta^2}}$. Take $\dfrac{1}{\sqrt{1 - \zeta^2}}$ outside the bracket:
$$\cos\omega_dt + \frac{\zeta}{\sqrt{1-\zeta^2}}\sin\omega_dt = \frac{1}{\sqrt{1-\zeta^2}}\left[\sqrt{1-\zeta^2}\cos\omega_dt + \zeta\sin\omega_dt\right]$$
Now define an angle $\theta$ by $\cos\theta = \zeta$; then $\sin\theta = \sqrt{1 - \zeta^2}$. The bracket becomes $\sin\theta\cos\omega_dt + \cos\theta\sin\omega_dt$, which is exactly $\sin(\omega_dt + \theta)$ by the formula $\sin(a + b) = \sin a\cos b + \cos a\sin b$.

```formula
**Underdamped unit step response** ($0 < \zeta < 1$)
$$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \theta), \qquad \omega_d = \omega_n\sqrt{1-\zeta^2}, \quad \cos\theta = \zeta$$
- $\omega_d$ = **damped frequency**: the actual frequency of the ringing (always less than $\omega_n$).
- $e^{-\zeta\omega_nt}$ = the **envelope** that squeezes the oscillation; its "time constant" is $1/(\zeta\omega_n)$.
- Error: $e(t) = 1 - c(t) = \dfrac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \theta)$.
```

**Checks.** At $t = 0$: $c(0) = 1 - \dfrac{\sin\theta}{\sqrt{1-\zeta^2}} = 1 - 1 = 0$ ✓ (starts at rest). As $t \to \infty$ the envelope dies, so $c \to 1$ ✓. Its shape: a steady value 1, minus a sine wave whose size shrinks as $e^{-\zeta\omega_nt}$: the "ringing" you see in the pictures.

**The undamped case is inside it.** Put $\zeta = 0$: $\omega_d = \omega_n$, $\theta = 90^\circ$, and $\sin(\omega_nt + 90^\circ) = \cos\omega_nt$. So $c(t) = 1 - \cos\omega_nt$: it swings between 0 and 2 for ever.

```example Underdamped response of a real system
:::given $\given{T(s) = \dfrac{25}{s^2 + 6s + 25}}$, unit step
:::find $\find{c(t)}$
:::idea A dying swing around the end value.
:::step $\omega_n = \sqrt{25}$
$5$ rad/s
:::step $\zeta\omega_n = 6/2$
$3$, so $\zeta = 3/5 = 0.6$
:::step $\sqrt{1 - \zeta^2} = \sqrt{1 - 0.36} = \sqrt{0.64}$
$0.8$
:::step $\omega_d = 5\times0.8$
$4$ rad/s
:::step $\theta = \cos^{-1}0.6$
$53.1^\circ = 0.927$ rad
:::step Put into the formula; $1/0.8 = 1.25$
$c(t) = 1 - 1.25\,e^{-3t}\sin(4t + 53.1^\circ)$
:::answer $\ans{c(t) = 1 - 1.25e^{-3t}\sin(4t + 53.1^\circ)}$. Check at $t = 0$: $1 - 1.25\sin53.1^\circ = 1 - 1.25\times0.8 = 0$ ✓. The poles are $-3 \pm j4$: real part 3 = decay rate, imaginary part 4 = ringing frequency, just as topic 1 said.
:::remember **σ = ζω_n in the e-function, ω_d = ω_n√(1 − ζ²) in the sine.** 3-4-5.
```

## Critically damped and overdamped responses, derived

**Critically damped ($\zeta = 1$).** The denominator is $s^2 + 2\omega_ns + \omega_n^2 = (s + \omega_n)^2$, a double pole. For a repeated pole, partial fractions need one term for each power:
$$C(s) = \frac{\omega_n^2}{s(s + \omega_n)^2} = \frac{A}{s} + \frac{B}{s + \omega_n} + \frac{D}{(s + \omega_n)^2}$$
- $A$: cover up $s$, put $s = 0$: $\omega_n^2/\omega_n^2 = 1$.
- $D$: cover up $(s + \omega_n)^2$, put $s = -\omega_n$: $\omega_n^2/(-\omega_n) = -\omega_n$.
- $B$: multiply out, $\omega_n^2 = A(s + \omega_n)^2 + Bs(s + \omega_n) + Ds$. The $s^2$ terms: $0 = A + B$, so $B = -1$.

With the pair $t\,e^{-at} \leftrightarrow \dfrac{1}{(s + a)^2}$:

```formula
**Critically damped** ($\zeta = 1$): $\quad c(t) = 1 - e^{-\omega_nt}(1 + \omega_nt)$
```

**Overdamped ($\zeta > 1$).** Two real poles; call them $-p_1$ and $-p_2$, with $p_1 < p_2$ (so $p_1$ is the slow one). From the formula, $p_{1,2} = \omega_n(\zeta \mp \sqrt{\zeta^2 - 1})$, and since the denominator is $(s + p_1)(s + p_2)$, $p_1p_2 = \omega_n^2$.
$$C(s) = \frac{p_1p_2}{s(s + p_1)(s + p_2)}$$
- Coefficient at $s = 0$: $\dfrac{p_1p_2}{p_1p_2} = 1$.
- At $s = -p_1$: $\dfrac{p_1p_2}{(-p_1)(p_2 - p_1)} = -\dfrac{p_2}{p_2 - p_1}$.
- At $s = -p_2$: $\dfrac{p_1p_2}{(-p_2)(p_1 - p_2)} = +\dfrac{p_1}{p_2 - p_1}$.

```formula
**Overdamped** ($\zeta > 1$), poles $-p_1$ (slow) and $-p_2$ (fast):
$$c(t) = 1 - \frac{p_2}{p_2 - p_1}e^{-p_1t} + \frac{p_1}{p_2 - p_1}e^{-p_2t}$$
```

Check at $t = 0$: $1 - \dfrac{p_2 - p_1}{p_2 - p_1} = 0$ ✓. If $p_2$ is much bigger than $p_1$, the second term is small and dies fast, and the first coefficient is close to 1: $c(t) \approx 1 - e^{-p_1t}$. The system acts like a **first-order system with $\tau = 1/p_1$**: the slow pole dominates (topic 2).

```example An overdamped step response
:::given $\given{T(s) = \dfrac{2}{s^2 + 3s + 2}}$, unit step
:::find $\find{c(t)}$ and the kind of damping
:::idea Two e-functions, no swing.
:::step $\omega_n = \sqrt2 = 1.414$; $\zeta = \dfrac{3}{2\times1.414}$
$3/2.828 = 1.06$ → overdamped
:::step Factor: $s^2 + 3s + 2 = (s + 1)(s + 2)$
$p_1 = 1$, $p_2 = 2$, $p_2 - p_1 = 1$
:::step $\dfrac{p_2}{p_2 - p_1}$ and $\dfrac{p_1}{p_2 - p_1}$
$2$ and $1$
:::answer $\ans{c(t) = 1 - 2e^{-t} + e^{-2t}}$. Check: $c(0) = 1 - 2 + 1 = 0$ ✓; $c(\infty) = 1$ ✓.
:::remember **Two real poles: factor and cover up.**
```

## The pole picture on the $s$-plane

![s-plane geometry of an underdamped pole: radius ωn, angle θ with cos θ = ζ, real part ζωn, imaginary part ωd](fig:ct2-splane-geom)

Plot one complex pole, $-\zeta\omega_n + j\omega_d$, and look at the right-angled triangle it makes with the origin:
- **horizontal side** = the real part $\zeta\omega_n$ (the decay rate);
- **vertical side** = the imaginary part $\omega_d$ (the ringing frequency);
- **slanting side** (distance from the origin) $= \sqrt{(\zeta\omega_n)^2 + \omega_d^2} = \sqrt{\zeta^2\omega_n^2 + \omega_n^2 - \zeta^2\omega_n^2} = \omega_n$;
- **angle $\theta$** with the negative real axis: $\cos\theta = \dfrac{\text{adjacent}}{\text{hypotenuse}} = \dfrac{\zeta\omega_n}{\omega_n} = \zeta$. This is the same $\theta$ as in the step response formula.

So the distance from the origin is always $\omega_n$; that is why, with $\omega_n$ fixed, the poles move on a **circle** as $\zeta$ changes. Each of the four lines in the picture keeps one quantity fixed:

```remember
- Poles on a **circle** of radius $\omega_n$ have the same natural frequency.
- Poles on a **ray** from the origin (same angle $\theta$) have the same $\zeta = \cos\theta$, hence the same % overshoot.
- Poles on a **vertical line** (same real part $\zeta\omega_n$) have the same settling time.
- Poles on a **horizontal line** (same $\omega_d$) have the same peak time.
- $\theta = 0^\circ$ means $\zeta = 1$ (on the real axis); $\theta = 90^\circ$ means $\zeta = 0$ (on the $j\omega$ axis).
```

```example From a pole position to ζ and ωn
:::given Closed-loop poles at $\given{-3 \pm j4}$
:::find $\find{\omega_n}$, $\find{\zeta}$, $\find{\theta}$, and $T(s)$
:::idea The pole's place says all: distance is ω_n, the angle gives ζ.
:::step $\omega_n$ = distance from origin $= \sqrt{3^2 + 4^2} = \sqrt{9 + 16}$
$\sqrt{25} = 5$ rad/s
:::step $\zeta = \cos\theta = \dfrac{\text{real part}}{\omega_n}$
$3/5 = 0.6$
:::step $\theta = \cos^{-1}0.6$
$53.1^\circ$
:::step Denominator: $s^2 + 2\zeta\omega_ns + \omega_n^2$, with $2\times0.6\times5 = 6$ and $5^2 = 25$
$s^2 + 6s + 25$
:::answer $\ans{\omega_n = 5\ \text{rad/s},\ \zeta = 0.6,\ \theta = 53.1^\circ}$, $T(s) = \dfrac{25}{s^2 + 6s + 25}$: the same system as the earlier example ✓.
:::remember **ζ = cos θ = real part/distance.**
```

## How the exam asks it

```remember
- $T = \omega_n^2/(s^2 + 2\zeta\omega_ns + \omega_n^2)$; $\omega_n = \sqrt{c}$, $\zeta = b/(2\sqrt c)$.
- RLC: $\omega_n = 1/\sqrt{LC}$, $\zeta = \dfrac R2\sqrt{C/L}$. Motor loop: $\omega_n = \sqrt{K/J}$, $\zeta = B/(2\sqrt{KJ})$; more gain → less damping.
- Poles: $-\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$.
- $\zeta = 0$ undamped, $<1$ underdamped, $=1$ critical, $>1$ overdamped. Quick test: $b^2$ vs $4c$.
- Underdamped: $c = 1 - \dfrac{e^{-\zeta\omega_nt}}{\sqrt{1-\zeta^2}}\sin(\omega_dt + \theta)$, $\cos\theta = \zeta$.
- Critical: $c = 1 - e^{-\omega_nt}(1 + \omega_nt)$. Undamped: $c = 1 - \cos\omega_nt$.
- $\omega_d = \omega_n\sqrt{1-\zeta^2}$; real part $= \zeta\omega_n$; distance from origin $= \omega_n$.
```

```watchout
- $\zeta\omega_n$ is **half** the coefficient of $s$, not the whole of it.
- Make the $s^2$ coefficient 1 before reading $\omega_n$ and $\zeta$.
- Check $\zeta < 1$ before talking about overshoot or $\omega_d$.
- $\theta$ is measured from the **negative** real axis, and $\cos\theta = \zeta$ (not $\sin$).
```

**Typical GATE-style question:** For $C/R = 16/(s^2+4s+16)$, the damping ratio and natural frequency are (A) 0.5, 4 rad/s (B) 0.25, 4 rad/s (C) 0.5, 16 rad/s (D) 1, 4 rad/s. Answer: (A). $\omega_n = \sqrt{16} = 4$; $2\zeta\omega_n = 4$, so $\zeta = 4/8 = 0.5$.
