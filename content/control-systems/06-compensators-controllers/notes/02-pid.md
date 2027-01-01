## Three habits of a good driver

Think of driving to a stop line. **P** looks at how far you are from the line now and brakes in proportion. **I** remembers how long you have been short of it and keeps nudging until the gap is truly zero. **D** watches how fast the gap is closing and eases off early so you don't overshoot.

A PID controller is these three habits added together. In lesson 1 we shaped the loop with lead and lag networks. PID is the same idea in the form used in almost every factory: a controller with three knobs, each with a clear job. The drawing below shows what each one buys you.

![Same plant, three controllers: P leaves an error, PI removes it, D calms the overshoot](fig:ct6-pid)

## The controller and its three parts

The controller looks at the **error** $e(t) = r(t) - c(t)$: the wanted value $r$ (reference, set-point) minus the measured output $c$. It produces the **effort** $u(t)$, the signal that drives the plant (heater power, motor voltage, valve opening).

![A PID controller: the error goes through three parallel paths (now, past, future) that are added to make the effort u](fig:ct6-pid-block)

- **P (proportional):** $K_pe(t)$. Reacts to the error **now**. $K_p$ is a plain gain (units of $u$ per unit of $e$).
- **I (integral):** $K_i\int_0^t e\,dt$. Reacts to the **past**: the area under the error curve so far. $K_i$ has unit per second.
- **D (derivative):** $K_d\,\dfrac{de}{dt}$. Reacts to where the error is **heading**: its slope. $K_d$ has unit seconds.

With zero initial conditions, integration in time becomes division by $s$ and differentiation becomes multiplication by $s$ (Laplace transform). So:

```formula
$$u(t) = K_pe(t) + K_i\int e\,dt + K_d\frac{de}{dt}, \qquad G_c(s) = \frac{U(s)}{E(s)} = K_p + \frac{K_i}{s} + K_ds$$
Industrial form: $G_c(s) = K_p\left(1 + \dfrac{1}{T_is} + T_ds\right)$, with integral time $T_i = K_p/K_i$ and derivative time $T_d = K_d/K_p$ (both in seconds).
```

The picture below feeds one error curve into each part. Watch three things: P copies the error; I keeps growing as long as **any** error is left and then **holds its value** when the error is gone; D is zero whenever the error is constant, however big it is.

![One error curve and what each part makes of it: P copies it, I adds up its area and then holds, D gives its slope](fig:ct6-pid-actions)

## P: push harder when you are further off

**Everyday picture.** A driver on cruise: the more the speed falls below the target, the harder the accelerator is pressed.

**Why P alone always leaves an error.** Take a plant with a finite gain at DC, $G(0)$ (a type-0 plant: no pole at $s = 0$). In steady state, to hold the output at $c$, the plant needs a steady input $u = c/G(0)$, which is **not zero**. But with P alone, $u = K_pe$. A nonzero $u$ needs a nonzero $e$. So some error must remain; it is the error that "pays" for the effort.

**The size of that error.** With unity feedback, $E(s) = \dfrac{R(s)}{1 + G_c(s)G(s)}$. For a unit step $R(s) = 1/s$, the final value theorem gives
$$e_{ss} = \lim_{s\to0} s\cdot\frac{1/s}{1 + K_pG(s)} = \frac{1}{1 + K_pG(0)}$$

```formula
**P only, type-0 plant, unit step:**
$$e_{ss} = \frac{1}{1 + K_pG(0)}$$
Bigger $K_p$ → smaller error, but never zero, and usually more overshoot.
```

```example Cruise control with P only
:::given
Car speed model $G(s) = \dfrac{1}{s + 1}$ (so $G(0) = 1$). Target speed 1 (per unit). P controller.
:::find
Steady error for $K_p = 4$ and for $K_p = 9$.
:::idea P only acts if there is an error. So some error must stay.
:::step $K_p = 4$: $e_{ss} = 1/(1 + 4\times1)$
$1/5 = 0.2$
:::step Final speed
$1 - 0.2 = 0.8$
:::step $K_p = 9$: $e_{ss} = 1/(1 + 9\times1)$
$1/10 = 0.1$
:::answer
$\ans{0.2 \text{ and } 0.1}$. Sense check: with $K_p = 4$ the effort is $4\times0.2 = 0.8$, and the plant turns 0.8 of effort into $0.8\times G(0) = 0.8$ of speed ✓. More gain halves the error but cannot remove it.
:::more **A child who only pulls as long as something is wrong:** with no error there is no pull, and the car would slow down.

**Wrong turns**
- 1/4.
- "With more gain it will become zero."
- 0.8 as the error.

**Remedies:** I part; or feedforward: give the known effort 1 at once ✓; or a larger reference (1.25): only fits one plant.

**Uphill:** load disturbance d: error d/(1 + K_p) more ✓.

**Speed gain:** pole at −(1 + K_p) = −5: time constant 0.2 s instead of 1 ✓: P makes quick.

**Why not K_p = 1000?** The motor can't give it: it runs at its limit; and hidden delays make it swing ✓.

**In life:** a tank valve with float: level stands a bit lower when much water is taken: "droop" ✓; droop of generators: 4%: used on purpose for sharing: power systems.

**Type 0** loops all behave so.
:::remember **1/(1 + K_pG(0)).**
```

## I: remember the past until the error is gone

**Everyday picture.** On a long hill, the P-driver settles a little below the target speed. A patient driver notices "I have been slow for a while now" and keeps pressing a little more, and more, until the speed is exactly right. The pressing builds up over time: that is integration.

**Why I removes the step error (physical reason).** The integral part is $u_I = K_i\int e\,dt$, so its rate of change is $\dfrac{du_I}{dt} = K_ie$. If the loop settles to a steady state, every signal is constant, so $du_I/dt = 0$, which forces $e = 0$. The integral itself can still hold a **nonzero** value with zero input: it remembers. So the needed effort is supplied by the I part, and the error can be zero.

![Car speed with P only (stops at 0.8) and with PI (reaches 1). Right: the PI effort; its P part fades to zero while its I part climbs to the needed value and stays](fig:ct6-integral-why)

**The same result with error constants.** Write the PI controller over one denominator:
$$G_c(s) = K_p + \frac{K_i}{s} = \frac{K_ps + K_i}{s}$$
It has a **pole at the origin**. The system **type** is the number of poles at the origin in the open loop, so PI raises the type by one. The position error constant becomes
$$K_{pos} = \lim_{s\to0}G_c(s)G(s) = \lim_{s\to0}\frac{K_ps + K_i}{s}\,G(s) = \frac{K_i\,G(0)}{0} \to \infty$$
so the step error $1/(1 + K_{pos}) = 0$. For a ramp, the velocity constant is now finite:
$$K_v = \lim_{s\to0}s\cdot\frac{K_ps + K_i}{s}\,G(s) = K_i\,G(0)$$

```formula
**Integral action raises the type by one.** For a type-0 plant with PI control:
$$e_{ss}(\text{step}) = 0, \qquad K_v = K_iG(0), \qquad e_{ss}(\text{ramp}) = \frac{1}{K_iG(0)}$$
```

**The price.** The pole at the origin adds $-90^\circ$ of phase at low frequency, and the integral keeps pushing even after the output has reached the target (it only stops growing when the error is zero, so it overshoots first and then unwinds). The result: **more overshoot, slower settling, and possible instability** if $K_i$ is too big.

```example How much integral is too much?
:::given
Plant $G(s) = \dfrac{1}{(s + 1)(s + 2)}$, PI with $K_p = 10$, unity feedback.
:::find
The range of $K_i$ for stability.
:::idea Memory that is too strong runs over the goal.
:::step Characteristic equation $1 + \dfrac{10s + K_i}{s(s + 1)(s + 2)} = 0$
$s(s^2 + 3s + 2) + 10s + K_i = 0$
:::step Expand
$s^3 + 3s^2 + 12s + K_i = 0$
:::step Routh rows $s^3$: 1, 12; $s^2$: 3, $K_i$
$s^1$: $(3\times12 - 1\times K_i)/3 = (36 - K_i)/3$
:::step $s^0$ row
$K_i$
:::step First column positive
$36 - K_i > 0$ and $K_i > 0$
:::answer
$\ans{0 < K_i < 36}$. With $K_i = 8$ the loop is stable but overshoots 29% (P alone: 22%). Too much memory makes the loop "overdo" its corrections.
:::more **A grudge that grows with time:** useful in small doses.

**Wrong turns**
- 6: 3 · 2: K_p forgotten.
- 36 included.
- K_i < 12.

**At K_i = 36:** swing with ω = √12 = 3.46 ✓.

**General rule:** K_i < 3(2 + K_p): more P allows more I ✓: they belong together.

**Without P (pure I):** K_i < 6 ✓.

**In time constants:** T_i = K_p/K_i = 10/8 = 1.25 s: good start: T_i = largest time constant of the plant (1 s): cancels the pole ✓: K_i = 10: then the loop is 10/(s(s + 2)): ζ = 0.32.

**Closed poles at K_i = 8:** −0.78 and −1.11 ± j3.0 ✓: the slow one makes the last creeping.

**Wind-up:** motor at its limit, the integral goes on growing: big overshoot: anti-windup: stop adding ✓ practice knowledge that is asked.
:::remember **Routh: 3 × 12 > K_i.**
```

```example PI control of an unstable plant
:::given
Plant $G(s) = \dfrac{1}{s - 1}$, PI controller $3 + \dfrac1s$, unity feedback, unit step reference.
:::find
Final plant output and final controller output.
:::idea At rest the error is zero, and the integrator alone holds what the plant needs.
:::step Open loop $\dfrac{3s + 1}{s}\cdot\dfrac{1}{s - 1}$; characteristic equation $s(s - 1) + 3s + 1 = 0$
$s^2 + 2s + 1 = 0$ → stable (double pole at $-1$)
:::step The loop is stable and contains an integrator, so the step error is zero
$y(\infty) = 1$
:::step The plant at DC: $y = G(0)\,u = \dfrac{1}{0 - 1}u$
$y = -u$
:::step Put $y = 1$
$u(\infty) = -1$
:::answer
$\ans{\text{plant output } 1,\ \text{controller output } -1}$. Sense check: the error is zero, so the P part is zero; the whole $-1$ is held by the integrator's memory, exactly as in the car picture.
:::more **A broom balanced on a hand:** when it stands, the hand is still, yet it holds a place.

**Wrong turns**
- u = +1.
- u = 0: "no error, no effort": the integrator remembers ✓.
- "Unstable plant: no final value."

**Check in the plant:** ẏ = y + u = 1 − 1 = 0 ✓: rest.

**The integrator's content:** −1.

**Only P = 3:** closed pole −2: stable, but y = 3/(3 − 1) = 1.5 ✓: error −0.5: strange but true: G(0) is negative.

**Smallest K_p:** s² + (K_p − 1)s + K_i: K_p > 1, K_i > 0 ✓.

**Step answer has a zero** at −⅓: overshoot although ζ = 1 ✓: (3s + 1)/(s + 1)²: top 1.45 at t = 1.5.

**Examples:** magnetic levitation, a rocket on its jet, a reactor with heat.

**General rule:** u(∞) = r/G(0) for every loop with I ✓.
:::remember **u = y/G(0).**
```

```example Ramp error with PI
:::given
Plant $G(s) = \dfrac{1}{(s + 1)(s + 2)}$, PI with $K_i = 8$.
:::find
Steady error for a unit ramp.
:::idea The integrator makes it type 1.
:::step $G(0) = 1/(1\times2)$
$0.5$
:::step $K_v = K_iG(0) = 8\times0.5$
$4\ \text{s}^{-1}$
:::step $e_{ss} = 1/K_v$
$1/4 = 0.25$
:::answer
$\ans{0.25}$. Sense check: without the integrator ($K_i = 0$) the type would be 0 and the ramp error would grow without limit; PI makes it finite.
:::more **A dog on a moving leash:** steady distance.

**Wrong turns**
- 1/8: G(0) forgotten.
- 0: that is for a step ✓.
- K_p used.

**K_p does not matter at all** ✓: MCQ: "which gain must be changed to halve the ramp error?" Only K_i.

**Is it stable?** With K_p = 0: K_i < 6: 8 would be unstable! So K_p > ⅔ is needed ✓ (8 < 3(2 + K_p)): always check before using the formula.

**Table for PI on a type 0 plant**

| input | error |
|---|---|
| step | 0 |
| ramp | 1/(K_i G(0)) |
| parabola | ∞ |

✓.

**With a plant that has its own integrator:** type 2: ramp error 0.

**Disturbance step at the plant input:** 0 as well: the reason why industry loves PI ✓: 90% of all loops.

**Unit:** 0.25 s behind.
:::remember **K_v = K_i·G(0).**
```

## D: look ahead and brake early

**Everyday picture.** When the gap to the stop line is closing fast, a good driver eases off **before** reaching the line. A car's shock absorber works the same way: it pushes back in proportion to **speed**, not to position, and that is what stops the car bouncing.

**Why D adds damping (physical reason).** Take a motor with inertia $J$ and friction $B$ driving the output angle $c$: $J\ddot c + B\dot c = Ku$. Its transfer function is $\dfrac{K}{s(Js + B)}$. Use PD control $u = e + T_d\,\dot e$. For a constant set-point $r$, $\dot e = -\dot c$, so
$$u = (r - c) - T_d\dot c$$
Put it into the motor equation:
$$J\ddot c + B\dot c = K(r - c) - KT_d\dot c \quad\Rightarrow\quad J\ddot c + (B + KT_d)\dot c + Kc = Kr$$
The friction term has grown from $B$ to $B + KT_d$. **Derivative action adds "electronic friction"**: a force that opposes fast motion, like the shock absorber.

**The same in the s-domain.** Take $G(s) = \dfrac{K}{s(s + a)}$ with PD control $G_c(s) = 1 + T_ds$. The characteristic equation:
$$s(s + a) + K(1 + T_ds) = 0 \quad\Rightarrow\quad s^2 + (a + KT_d)s + K = 0$$
Compare with $s^2 + 2\zeta\omega_ns + \omega_n^2$:
- $\omega_n^2 = K$, so $\omega_n = \sqrt K$: **unchanged** by D.
- $2\zeta\omega_n = a + KT_d$, so $\zeta = \dfrac{a + KT_d}{2\sqrt K}$: **bigger** than the old $\dfrac{a}{2\sqrt K}$.

```formula
**PD on $\dfrac{K}{s(s + a)}$:**
$$\zeta_{\text{new}} = \frac{a + KT_d}{2\sqrt K} = \zeta_{\text{old}} + \frac{T_d\sqrt K}{2}, \qquad \omega_n = \sqrt K\ \text{(unchanged)}$$
More damping → less overshoot; bigger $\zeta\omega_n$ → shorter settling time ($t_s \approx 4/(\zeta\omega_n)$).
```

On the s-plane the closed-loop poles slide **along the circle of radius $\omega_n$** towards the real axis: same distance from the origin, more damping.

![PD on 4/(s(s + 1)): the poles slide along the circle of radius 2 from ζ = 0.25 to ζ = 0.75; overshoot falls from 44% to 8%](fig:ct6-pd-damping)

```example Effect of D on a second-order loop
:::given
$G(s) = \dfrac{4}{s(s + 1)}$ with unity feedback; then a PD controller $1 + 0.5s$ is added.
:::find
Damping ratio and settling time before and after.
:::idea D looks at how fast it comes and brakes in time.
:::step Before: $s^2 + s + 4 = 0$; $\omega_n = \sqrt4$
$\omega_n = 2$
:::step $2\zeta\omega_n = 1$, so $\zeta = 1/(2\times2)$
$\zeta = 0.25$
:::step After: $s(s + 1) + 4(1 + 0.5s) = s^2 + s + 4 + 2s$
$s^2 + 3s + 4 = 0$
:::step $\omega_n = 2$ again; $2\zeta\omega_n = 3$, so $\zeta = 3/4$
$\zeta = 0.75$
:::step Settling time before: $4/(\zeta\omega_n) = 4/(0.25\times2)$
$8$ s
:::step Settling time after: $4/(0.75\times2)$
$2.7$ s
:::answer
$\ans{\zeta: 0.25 \to 0.75}$ with $\omega_n$ unchanged; settling time falls from about 8 s to 2.7 s. Sense check with the formula: $0.25 + 0.5\times\sqrt4/2 = 0.25 + 0.5 = 0.75$ ✓. (The PD zero at $-2$ adds a little extra overshoot, 8% instead of the 3% a plain $\zeta = 0.75$ would give.)
:::more **A good driver brakes before the crossing,** not on it: D looks at the speed of approach.

**Wrong turns**
- ω_n changed.
- ζ = 0.25 + 0.5 = 0.75: right by chance: general: ζ + K_dω_n/2: 0.25 + 0.5 ✓ true rule!
- Zero forgotten.

**Overshoot by the formula:** 44% → 3%; with the zero at −2 in the forward path a bit more: about 8% ✓: if D acts only on the output (rate feedback), the 3% are true.

**Ramp error unchanged:** 1/4 ✓: K_v = 4 both times.

**Price:** noise: D of a 1 mV ripple with 1 kHz is 6.3 V/s: so a filter pole follows ✓: 1 + 0.5s/(1 + 0.05s).

**Rate feedback** (tacho): the same denominator, no zero, but K_v falls to 4/3 ✓: classical comparison question.

**Speed-up:** 8 → 2.7 s.
:::remember **D raises ζ, not ω_n.**
```

**D does not change the steady-state error.** At $s \to 0$, $K_p + K_ds \to K_p$. The error constants, and the type, are exactly as with P alone. D only acts while things are **changing**.

### Why D is never used alone

D reacts only to change. If the error sits at a constant value, even a large one, $de/dt = 0$ and D does nothing. It can never hold a steady effort.

In the maths: with $G_c = K_ds$ on a type-0 plant, $K_{pos} = \lim_{s\to0}K_ds\,G(s) = 0$, so the step error is $1/(1 + 0) = 1$: 100%. The output rises for a moment and then falls back to zero. (On a type-1 plant, the $s$ of the D cancels the plant's integrator and lowers the type.)

```example Derivative alone
:::given
Plant $\dfrac{1}{(s + 1)(s + 2)}$, controller $4s$ only, unity feedback, unit step.
:::find
Final output.
:::idea At the end nothing changes any more, so D has nothing to say.
:::step Closed loop $\dfrac{4s}{(s + 1)(s + 2) + 4s}$
$\dfrac{4s}{s^2 + 7s + 2}$ (stable)
:::step Final value $= \lim_{s\to0} s\cdot\dfrac1s\cdot\dfrac{4s}{s^2 + 7s + 2}$
$0/2 = 0$
:::answer
$\ans{0}$: the output rises to about 0.5 and dies away completely. A controller that only watches the slope forgets the target itself.
:::more **A guard who only wakes when something moves:** once all is quiet he sleeps, even if the thief is inside.

**Wrong turns**
- 4/(4 + 2).
- 1.
- 0.5: the peak.

**Where does it peak?** Poles −0.30 and −6.70: output 4(e^(−0.3t) − e^(−6.7t))/6.4: about 0.52 at 0.5 s ✓; then creeps to zero with 3.4 s.

**The zero at the origin** cuts dc: K_p = 0 for the error ✓.

**P + D:** 4s + 8: final 8/(8 + 2) = 0.8 ✓.

**Where is D alone right?** Damping only: car shock absorbers, power system stabilisers: "wash-out" filter: acts only during swings, silent at rest ✓: beautiful use of just this weakness.

**One-liner table:** P: present, I: past, D: future ✓.

**D cannot start from standstill:** constant error gives nothing.
:::remember **Never D alone.**
```

### Two practical troubles of D: noise and derivative kick

**Noise.** Every measurement carries a little fast ripple. Suppose the error contains $A\sin\omega t$. Its derivative is $A\omega\cos\omega t$: the ripple is **multiplied by its own frequency**. In frequency terms, the gain of $K_ds$ is $K_d\omega$, which keeps rising with frequency. Example: a ripple of 0.01 at 1000 rad/s in the error, with $K_d = 0.5$, gives a D output of $0.5\times0.01\times1000 = 5$, while the P part ($K_p = 10$) gives only $10\times0.01 = 0.1$. The actuator would shake.

The cure is to stop the D gain rising for ever: use $\dfrac{K_ds}{1 + \tau_fs}$ with a small filter time constant $\tau_f$ (often about $T_d/10$). Then the D gain levels off at high frequency. Notice that "PD with a filter pole" is exactly a **lead network**.

**Derivative kick.** If the set-point $r$ is changed in a sudden step, the error jumps instantly, and its derivative is a huge, very short spike. The D part hits the actuator with a hammer blow. The cure: take the derivative of the **measured output** only, $-K_d\,dc/dt$, instead of $de/dt$. For a constant set-point the two are the same ($de/dt = -dc/dt$), so the damping is unchanged; but a step of $r$ no longer causes a spike.

![Left: a step of the set-point makes a huge spike in the D part (derivative kick). Right: a tiny fast ripple in the error becomes a large ripple in the D part](fig:ct6-dkick-noise)

```watchout
- D **increases** damping and **decreases** settling time. It does not touch the steady-state error.
- D is never used alone (it ignores a constant error, and its step error is 100% on a type-0 plant).
- D amplifies high-frequency noise; practical D is filtered and often acts on the output only.
```

## All four on one plant

Now put the three parts to work on the same plant $\dfrac{1}{(s + 1)(s + 2)}$, with $K_p = 10$, $K_i = 8$, $K_d = 4$ where used. Every result in the picture follows from what we derived:

- **P:** $G(0) = 0.5$, so $e_{ss} = 1/(1 + 10\times0.5) = 1/6$. The output settles at $5/6 = 0.833$, with 22% overshoot.
- **PI:** the integrator removes the error (final value 1), but the overshoot grows to 29%.
- **PD:** same $K_p$ at DC, so the error is still $1/6$; but the damping is now so large (closed-loop poles at $-3$ and $-4$) that there is no overshoot.
- **PID:** error gone (from I) and well damped (from D): overshoot under 2%.

![Step responses of P, PI, PD and PID on 1/((s + 1)(s + 2)): P leaves 1/6 error, PI removes it but overshoots more, PD removes the overshoot but keeps the error, PID does both](fig:ct6-pid-four)

| Action | Adds | Effect |
|---|---|---|
| **P** | gain | faster, smaller error, but more overshoot; cannot remove error for type-0 step |
| **I** | pole at origin (type +1) | **removes steady-state error** for a step; slower and less stable (more overshoot) |
| **D** | zero | **more damping**, less overshoot, **shorter settling time**; anticipates error; no effect on steady-state error; amplifies noise |
| **PI** | pole at 0 + zero | like a lag compensator |
| **PD** | zero | like a lead compensator |
| **PID** | both | best of both (lag-lead) |

## PI is a lag, PD is a lead

Write each controller as poles and zeros and compare with lesson 1.

**PI:**
$$K_p + \frac{K_i}{s} = K_p\,\frac{s + K_i/K_p}{s}$$
A zero at $-K_i/K_p$ and a pole **at the origin**. A lag network $\dfrac{s + z}{s + p}$ has its pole near the origin; slide that pole all the way to the origin ($p \to 0$) and you get PI. The lag boosts the DC gain by the finite factor $z/p$, so it only **reduces** the step error; PI's boost is infinite, so it **removes** it. Its phase goes from $-90^\circ$ at low frequency to $0^\circ$ at high frequency: a lag shape. So PI is tuned like a lag: keep its zero $K_i/K_p$ well below the crossover.

**PD:**
$$K_p + K_ds = K_p(1 + T_ds)$$
A zero at $-1/T_d$ and no pole. A lead $\dfrac{1 + aTs}{1 + Ts}$ becomes $1 + T_ds$ if its pole slides far to the left ($T \to 0$) while $aT = T_d$ stays fixed. Its phase goes from $0^\circ$ to $+90^\circ$: a lead shape, but its gain never stops rising, which is the noise problem. A real lead network is a PD with that rise capped.

**PID:**
$$K_p + \frac{K_i}{s} + K_ds = \frac{K_ds^2 + K_ps + K_i}{s}$$
one pole at the origin and two zeros: the lag part and the lead part together, a **lag-lead**.

![Lag to PI: the pole slides to the origin. Lead to PD: the pole slides far to the left](fig:ct6-pi-pd-pz)

```remember
- PI $= K_p\dfrac{s + K_i/K_p}{s}$: an ideal **lag** (pole at the origin) → removes step error.
- PD $= K_p(1 + T_ds)$: an ideal **lead** (pole at $-\infty$) → adds damping, passes noise.
- PID ≈ **lag-lead**: one pole at the origin, two zeros.
```

## On-off control: the simplest controller of all
<!-- gate: skip -->

A home water heater, an electric iron, a fridge and a water-tank pump with a float switch do not have PID. Their controller has only two positions: **full on** or **off**. This is **on-off** (two-position) control. It is cheap, rugged and good enough when small swings do not matter.

The plain rule "on if the error is positive, off if negative" has a problem. Near the set-point the smallest noise flips the switch, so the relay would click on and off many times a second (**chatter**) and wear out. The cure is a **dead band** (hysteresis, also called the differential gap): the heater switches **on** only when the temperature falls to the lower limit, and **off** only when it rises to the upper limit. In between it keeps doing whatever it was doing.

![On-off control with hysteresis: ON below 21 °C, OFF above 23 °C, keep state in between. The room temperature saws up and down between the two limits](fig:ct6-onoff)

The result is a steady swing between the two limits, called a **limit cycle**. It never settles to one value. The band width is a trade: a **narrow band** gives closer temperature but **more switching**; a **wide band** gives fewer switchings but bigger swings.

```example How often does the thermostat switch?
:::given
Room heater, set 22 °C with a band of ±1 °C (on at 21, off at 23). Heater on: the room warms 0.5 °C/min. Heater off: it cools 0.25 °C/min.
:::find
ON time, OFF time and cycles per hour; then the same for a band of ±0.5 °C.
:::idea A narrow band keeps the temperature better but switches more often.
:::step Swing each way $= 23 - 21$
$2$ °C
:::step ON time $= 2/0.5$
$4$ min
:::step OFF time $= 2/0.25$
$8$ min
:::step One cycle $= 4 + 8$
$12$ min, so $60/12 = 5$ cycles per hour
:::step Band ±0.5 °C: swing 1 °C; ON $= 1/0.5$, OFF $= 1/0.25$
$2 + 4 = 6$ min, so 10 cycles per hour
:::answer
$\ans{\text{4 min on, 8 min off, 5 cycles/h; halving the band doubles it to 10 cycles/h}}$. Sense check: halving the band halves both times, so the switching rate doubles ✓.
:::more **Between two marks on the wall** the temperature wanders like a ball between two rackets.

**Wrong turns**
- Swing 1 °C.
- 2 · 0.5 = 1 min.
- Cooling during heating subtracted once more: "warms 0.5" is already net ✓.

**Duty:** 4/12 = 33% ✓: the same for the narrow band: average power decided by the weather, not by the band.

**Mean temperature** 22.

**With a dead time of 1 min** (radiator still hot): goes to 23.5 and 20.75 ✓: real swing larger than the band.

**What wears out?** The relay: 10 starts per hour: compressors allow 6 to 10 ✓: so the band is a compromise.

**Colder outside:** warms 0.25, cools 0.5: 8 on, 4 off ✓.

**Hysteresis** = Schmitt trigger ✓: without it: chatter.

**Next step:** PWM of the heater with P or PI: steady.
:::remember **Time = swing/rate. Half the band, twice as often.**
```

```remember
On-off (two-position) control: output is full on or off; simplest and cheapest (home thermostats, irons, fridges). A dead band (hysteresis) stops chatter; the output keeps swinging between the band limits (limit cycle). Narrower band → closer control, more frequent switching.
```

## How the exam asks it

```remember
- P: error $1/(1 + K_pG(0))$ for a step on a type-0 plant; never zero; more $K_p$ → more overshoot.
- I raises the type by 1 → removes step error ($K_v = K_iG(0)$); adds overshoot, can destabilise.
- D adds damping (a zero): $\zeta = (a + KT_d)/(2\sqrt K)$, $\omega_n$ unchanged; shorter settling time; no effect on steady-state error; amplifies noise; never used alone.
- PI ≈ lag; PD ≈ lead; PID ≈ lag-lead.
- On-off control is the simplest (home thermostats); hysteresis prevents chatter.
```

```watchout
- With a stable loop and an integrator, the **plant output** reaches the reference, but the **controller output** need not equal it: it is whatever the plant needs at DC (−1 for the plant $1/(s - 1)$).
- D does **not** remove steady-state error and does **not** change the type.
- "Derivative controller decreases damping" is wrong: it increases damping and decreases settling time.
```

**Typical GATE-style question:** Adding derivative action to a second-order loop mainly (A) removes steady-state error (B) increases damping (C) increases type (D) reduces bandwidth. Answer: (B).
