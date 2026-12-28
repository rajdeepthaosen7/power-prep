## What steady-state error is

A control system is built to make the output follow the input. Topics 2 to 4 were about the **journey**: how fast and how smoothly the output moves. This topic is about the **destination**: after the transient has died out, is the output exactly where we asked, or is a gap left? That gap is the **steady-state error**.

Everyday example: a cheap water heater set to 50 °C might settle at 48 °C and stay there. A cruise control set to 80 km/h might hold 79 km/h on a long climb. The 2 °C and the 1 km/h are steady-state errors.

![A unity feedback loop: the error E is what we asked for (R) minus what we got (C)](fig:ct2-sse-loop)

```definition
For a **unity feedback** system with forward (open-loop) transfer function $G(s)$:
- error $e(t) = r(t) - c(t)$ (same units as the output)
- steady-state error $e_{ss} = \lim_{t\to\infty} e(t)$
```

## The error formula

In the loop above, two facts hold:
1. The error is the difference at the summing point: $E(s) = R(s) - C(s)$.
2. The output is the error passed through $G$: $C(s) = G(s)E(s)$.

Put 2 into 1: $E = R - GE$, so $E(1 + G) = R$, and

```formula
$$E(s) = \frac{R(s)}{1 + G(s)}, \qquad e_{ss} = \lim_{s\to0} s\,E(s) = \lim_{s\to0}\frac{s\,R(s)}{1 + G(s)}$$
(final value theorem, topic 1: valid only if the **closed loop is stable**)
```

Two things decide the error: the **input** $R(s)$ and the **open-loop** $G(s)$ near $s = 0$, i.e. its behaviour at very low frequency, which is all that matters after a long time.

## Error constants: one input at a time

Now put in each standard input from topic 1.

**Unit step**, $R = 1/s$:
$$e_{ss} = \lim_{s\to0}\frac{s\cdot\frac1s}{1 + G(s)} = \frac{1}{1 + \lim_{s\to0}G(s)}$$
Call that limit $K_p$, the **position error constant**.

**Unit ramp**, $R = 1/s^2$:
$$e_{ss} = \lim_{s\to0}\frac{s\cdot\frac{1}{s^2}}{1 + G(s)} = \lim_{s\to0}\frac{1}{s + sG(s)} = \frac{1}{\lim_{s\to0}sG(s)}$$
(the lone $s$ in the denominator goes to 0). Call that limit $K_v$, the **velocity error constant**.

**Unit parabola**, $R = 1/s^3$: in the same way, $e_{ss} = \lim\dfrac{1}{s^2 + s^2G(s)} = \dfrac{1}{\lim_{s\to0}s^2G(s)}$. Call that limit $K_a$, the **acceleration error constant**.

```formula
| Constant | Definition | Input | $e_{ss}$ |
|---|---|---|---|
| Position $K_p$ | $\lim_{s\to0} G(s)$ | unit step | $\dfrac{1}{1 + K_p}$ |
| Velocity $K_v$ | $\lim_{s\to0} sG(s)$ | unit ramp | $\dfrac{1}{K_v}$ |
| Acceleration $K_a$ | $\lim_{s\to0} s^2G(s)$ | unit parabola | $\dfrac{1}{K_a}$ |
```

For an input of size $A$ (for example $A/s$), multiply the error by $A$: the system is linear. The names come from what each input represents: a step is a fixed **position**, a ramp a constant **velocity**, a parabola a constant **acceleration**.

## The role of type: why integrators remove error

Write $G(s)$ in the "time-constant" form, with every factor that is not at the origin written as $(1 + sT)$:
$$G(s) = \frac{K(1 + sT_a)(1 + sT_b)\cdots}{s^N(1 + sT_1)(1 + sT_2)\cdots}$$
Here $N$ is the **type** (number of integrators) and $K$ is the **Bode gain** (the gain once the $s^N$ is taken out). As $s \to 0$, every bracket $(1 + sT) \to 1$. So near $s = 0$, simply
$$G(s) \to \frac{K}{s^N}$$
Now each limit is easy:
- $K_p = \lim K/s^N$: for $N = 0$ it is $K$; for $N \ge 1$ it blows up to $\infty$.
- $K_v = \lim sK/s^N = \lim Ks^{1-N}$: for $N = 0$, $s^1 \to 0$; for $N = 1$, $s^0 = 1$ gives $K$; for $N = 2$, $s^{-1} \to \infty$.
- $K_a = \lim Ks^{2-N}$: 0 for $N = 0$ or 1; $K$ for $N = 2$; $\infty$ for $N \ge 3$.

```formula
| Type | $K_p$ | $K_v$ | $K_a$ | Step error | Ramp error | Parabola error |
|---|---|---|---|---|---|---|
| 0 | $K$ | 0 | 0 | $\dfrac{1}{1+K}$ | $\infty$ | $\infty$ |
| 1 | $\infty$ | $K$ | 0 | **0** | $\dfrac1K$ | $\infty$ |
| 2 | $\infty$ | $\infty$ | $K$ | 0 | **0** | $\dfrac1K$ |
($K$ = Bode gain: $s^NG(s) \to K$ as $s\to0$.)
```

![Step, ramp and parabola inputs (orange, dashed) and the outputs (blue) of type 0, 1 and 2 loops: the gap that stays](fig:ct2-track-grid)

Read the grid row by row. A type-0 loop cannot even hold a step exactly; a type-1 loop holds a step but trails a ramp by a fixed gap; a type-2 loop follows a ramp exactly but trails a parabola. Each extra integrator moves the "fixed gap" one row down.

**Why an integrator removes error: the physical reason.** An integrator's output is the running total of its input. Its output can stay **constant** only if its input is **zero**; any input, however small, keeps changing the total. Take the motor loop $G(s) = \dfrac{K}{s(s+a)}$, where the integrator turns motor speed into angle.
- **Step input.** In steady state the angle is constant, so the integrator's input, the motor speed, must be zero. The speed is the error amplified by the rest of the loop, which has a finite gain $K/a$ at steady state. Speed zero ⇒ error zero. So $e_{ss} = 0$.
- **Ramp input.** Now the angle must keep rising at slope 1, so the speed must be exactly 1. Speed $= \dfrac Ka\times e$, so $e = \dfrac aK = \dfrac{1}{K_v}$. A fixed, non-zero gap. (This is the same "a moving system needs a push, and the push is the gap" idea as the first-order ramp in topic 2.)

```remember
- Each integrator ($1/s$) in $G(s)$ wipes out the error for one more kind of input.
- Type $N$: zero error for inputs **up to** $t^{N-1}$, finite error for $t^N$, infinite for higher.
- "$K_v$ is finite and non-zero" ⇔ the system is exactly **type 1**.
- Higher gain $K$ → smaller finite errors (but less damping, topic 3).
```

```example Type 0 system with a step
:::given $\given{G(s) = \dfrac{1}{(s+1)(s+2)}}$, unity feedback, unit step
:::find $\find{e_{ss}}$
:::idea Without an integrator the loop needs an error, so that anything comes out at all.
:::step $K_p = G(0) = \dfrac{1}{1\times2}$
$0.5$
:::step $e_{ss} = \dfrac{1}{1 + 0.5}$
$\dfrac{1}{1.5} = 0.667$
:::answer $\ans{e_{ss} = 0.67}$. Check: $T(0) = \dfrac{0.5}{1.5} = \dfrac13$, so the output settles at $1/3$ and the error is $1 - 1/3 = 2/3$ ✓.
:::remember **Type 0, step: 1/(1 + K_p).**
```

```example Ramp into a type-1 system
:::given $\given{G(s) = \dfrac{20}{s(s+4)}}$, unity feedback, unit ramp
:::find $\find{e_{ss}}$
:::idea With one integrator it follows a ramp, but a little behind.
:::step Stability: closed loop $s^2 + 4s + 20 = 0$, all coefficients positive (second order)
stable, so the theorem may be used
:::step $sG(s) = \dfrac{20}{s+4}$; let $s \to 0$
$K_v = 20/4 = 5$
:::step $e_{ss} = 1/K_v$
$1/5 = 0.2$
:::answer $\ans{e_{ss} = 0.2}$. A ramp of slope 3 would give $3\times0.2 = 0.6$.
:::remember **Type 1, ramp: slope/K_v.** Check stability first.
```

```example Type 2 with a ramp
:::given A stable type-2 unity feedback system, unit ramp
:::find $\find{e_{ss}}$
:::idea Two integrators keep up with a steady speed.
:::step Type 2 has $K_v = \lim sG = \lim K/s$
$K_v = \infty$
:::step $e_{ss} = 1/K_v$
$1/\infty = 0$
:::answer $\ans{\text{zero}}$. Two integrators: one to hold position, one to hold speed.
:::remember **Error zero if the type is above the input's order.**
```

```example A mixed input
:::given $\given{G(s) = \dfrac{10}{s(s+2)}}$, unity feedback, $\given{r(t) = 2 + 3t}$
:::find $\find{e_{ss}}$
:::idea Each part of the input has its own error; add them.
:::step The system is linear: find the error for each part and add. Type 1, so the step part $2u(t)$ gives
$0$
:::step $K_v = \lim sG = 10/2$
$5$
:::step Ramp part of slope 3 gives $3/K_v$
$3/5 = 0.6$
:::step Add
$0 + 0.6 = 0.6$
:::answer $\ans{e_{ss} = 0.6}$. If the input had a $t^2$ part too, the error would be infinite (type 1 cannot follow a parabola).
:::remember **Step in type 1: 0. Ramp: slope/K_v.**
```

## When only the closed-loop transfer function is given

If you are given $T(s) = C(s)/R(s)$ instead of $G(s)$, go straight back to the definition of error:

```formula
$$E(s) = R(s) - C(s) = R(s)\,[1 - T(s)] \quad\Rightarrow\quad e_{ss} = \lim_{s\to0} s\,R(s)\,[1 - T(s)]$$
For a unit step: $e_{ss} = 1 - T(0)$.
```

```example Step error from T(s)
:::given $\given{T(s) = \dfrac{4}{s^2 + 0.4s + 4}}$, unity feedback, unit step
:::find $\find{e_{ss}}$
:::idea For unity feedback the end value says it all.
:::step DC gain $T(0) = 4/4$
$1$
:::step $e_{ss} = 1 - 1$
$0$
:::answer $\ans{\text{zero}}$. Its $G(s) = \dfrac{T}{1 - T} = \dfrac{4}{s^2 + 0.4s} = \dfrac{4}{s(s + 0.4)}$ is type 1 ✓.
:::remember **e = 1 − T(0).**
```

```example Ramp error with a zero in T(s)
:::given $\given{T(s) = \dfrac{Ks + b}{s^2 + as + b}}$ ($a, b, K > 0$), unity feedback, unit ramp
:::find $\find{e_{ss}}$
:::idea For a ramp look at 1 − T, divided by s, near zero.
:::step $1 - T$: subtract the numerators over the common denominator
$\dfrac{s^2 + as + b - Ks - b}{s^2 + as + b} = \dfrac{s(s + a - K)}{s^2 + as + b}$
:::step Multiply by $sR(s) = s\cdot\dfrac{1}{s^2} = \dfrac1s$
$\dfrac{s + a - K}{s^2 + as + b}$
:::step Let $s \to 0$
$\dfrac{a - K}{b}$
:::answer $\ans{e_{ss} = \dfrac{a - K}{b}}$. If $K = a$ it becomes zero: the zero in $T(s)$ makes the loop type 2.
:::remember **e = lim (1 − T)/s.** K = a: zero.
```

## Non-unity feedback

Often the sensor is not perfect: it has a gain or a lag, $H(s)$. Then the signal at the summing point is $E_a = R - HC$, the **actuating error**: the error as the loop sees it. But the **true error** is still $R - C$, what we asked for minus what we got. These two are equal only when $H = 1$.

![Top: a loop with a sensor H(s). Bottom: the same closed loop redrawn as unity feedback with an equivalent forward path](fig:ct2-nonunity)

**Actuating error.** In the same way as before, $E_a = \dfrac{R}{1 + G(s)H(s)}$, so the error constants use $GH$ in place of $G$.

**True error: make it unity feedback first.** The closed loop is $T = \dfrac{G}{1 + GH}$. Find a forward path $G_{eq}$ that gives the same $T$ with unity feedback: $T = \dfrac{G_{eq}}{1 + G_{eq}}$ means $G_{eq} = \dfrac{T}{1 - T}$. Now $1 - T = \dfrac{1 + GH - G}{1 + GH}$, so

```formula
$$G_{eq}(s) = \frac{G}{1 + GH - G}$$
Use the error constants of $G_{eq}$ for the true error $R - C$. Or simply use $e_{ss} = \lim sR\,[1 - T]$.
```

```example Sensor with gain 0.5
:::given $\given{G(s) = \dfrac{5}{s(s+2)}},\ \given{H = 0.5}$, unit step
:::find The actuating error and the true error in steady state
:::idea The sensor tells half the truth. The loop is content, but the output is wrong.
:::step $GH = \dfrac{2.5}{s(s+2)}$, type 1, so the actuating error for a step is
$0$
:::step $T = \dfrac{G}{1 + GH}$; multiply top and bottom by $s(s+2)$
$T = \dfrac{5}{s^2 + 2s + 2.5}$ (stable: all coefficients positive)
:::step $T(0) = 5/2.5$
$2$
:::step True error $1 - T(0)$
$1 - 2 = -1$
:::step Check with $G_{eq} = \dfrac{5}{s(s+2) + 2.5 - 5} = \dfrac{5}{s^2 + 2s - 2.5}$: $K_p = G_{eq}(0)$
$5/(-2.5) = -2$, so $e_{ss} = \dfrac{1}{1 + (-2)} = -1$ ✓
:::answer Actuating error $\ans{0}$, true error $\ans{-1}$ (the output settles at 2, not 1). The sensor reads only half the output, so the loop happily drives "what it sees" to 1, which makes the real output 2. The lesson: the sensor's DC gain must be 1 (or allowed for).
:::remember **Output = 1/H.** Actuating error ≠ true error.
```

## Steady-state error due to a disturbance

A **disturbance** $D(s)$ is an unwanted input that we do not control: a load torque on a motor, a gust of wind on an antenna, a door opened in a heated room. It usually enters between the controller $G_1$ and the plant $G_2$.

![A disturbance D enters between the controller G₁ and the plant G₂](fig:ct2-disturbance)

**Derivation.** Look at the effect of $D$ alone, so put $R = 0$. Then $E = -C$ and
$$C = G_2\,(G_1E + D) = G_2(-G_1C + D) \ \Rightarrow\ C(1 + G_1G_2) = G_2D \ \Rightarrow\ C = \frac{G_2}{1 + G_1G_2}D$$

```formula
$$e_{ss,D} = -\lim_{s\to0} s\,\frac{G_2(s)}{1 + G_1(s)G_2(s)}\,D(s)$$
For a unit step disturbance: $e_{ss,D} = -\lim_{s\to0}\dfrac{1}{\dfrac{1}{G_2} + G_1}$. It is zero only if $G_1$ (the part **before** the disturbance) $\to \infty$, i.e. has an integrator.
```

```example Where should the integrator be?
:::given Loop A: $\given{G_1 = 10},\ \given{G_2 = \dfrac{1}{s(s+2)}}$. Loop B: $\given{G_1 = \dfrac{10}{s}},\ \given{G_2 = \dfrac{1}{s+2}}$. Unit step disturbance
:::find $e_{ss}$ due to $D$ in each loop
:::idea The integrator must stand **before** the place where the disturbance comes in.
:::step Both loops have $G_1G_2 = \dfrac{10}{s(s+2)}$: same type 1, same response to $R$
step error from $R$ is 0 in both
:::step Loop A: $1/G_2 = s(s+2) \to 0$, $G_1 \to 10$
$e_{ss,D} = -\dfrac{1}{0 + 10} = -0.1$
:::step Loop B: $1/G_2 = s + 2 \to 2$, $G_1 = 10/s \to \infty$
$e_{ss,D} = -\dfrac{1}{2 + \infty} = 0$
:::answer Loop A: $\ans{-0.1}$; Loop B: $\ans{0}$. Physical reason: a constant load torque must be cancelled by a constant motor torque. In A that torque comes from $10\times e$, so the error cannot be zero. In B the integrator can hold a constant output with zero input, so it supplies the torque while the error is zero. **To reject a disturbance, the integrator must be before the point where it enters.**
:::remember **Then the disturbance is wiped out.**
```

## Derivative (rate) feedback: more damping, at a price

Recall the trade-off from topic 3. In the motor loop, a higher gain gives a smaller ramp error ($K_v$ up) but a lower $\zeta$ (more overshoot). With gain alone you cannot have both. **Rate feedback** breaks this deadlock.

**The idea.** Fix a **tachogenerator** to the motor shaft: a small generator whose output voltage is proportional to the shaft **speed**, $K_t\times$speed ($K_t$ in volts per rad/s). Feed this voltage back, with a minus sign, into the amplifier. Now the motor's drive falls whenever it moves fast. It is like a driver who eases off the accelerator when the car is already moving quickly towards the stop line: it arrives without overshooting. Speed is the derivative of position, so this is also called **derivative output feedback**.

![Rate (tacho) feedback: an inner loop feeds back Kt × speed; the outer loop feeds back position](fig:ct2-rate-fb)

**Derivation.** Use the motor loop of topic 3 in its $\omega_n$, $\zeta$ form: amplifier + motor $= \dfrac{\omega_n^2}{s + 2\zeta\omega_n}$ (input to speed), then $\dfrac1s$ (speed to position).

1. **Inner loop** (amplifier + motor with $K_t$ around it), by the feedback formula $\dfrac{A}{1 + AK_t}$:
$$\frac{\text{speed}}{\text{input}} = \frac{\dfrac{\omega_n^2}{s + 2\zeta\omega_n}}{1 + \dfrac{K_t\omega_n^2}{s + 2\zeta\omega_n}} = \frac{\omega_n^2}{s + 2\zeta\omega_n + K_t\omega_n^2}$$
2. **New forward path** (times $1/s$): $\;G'(s) = \dfrac{\omega_n^2}{s\,(s + 2\zeta\omega_n + K_t\omega_n^2)}$.
3. **Closed loop:** $\;T(s) = \dfrac{G'}{1 + G'} = \dfrac{\omega_n^2}{s^2 + (2\zeta\omega_n + K_t\omega_n^2)s + \omega_n^2}$.

Compare with the standard form. The constant term is still $\omega_n^2$, so **$\omega_n$ does not change**. The $s$ term is now $2\zeta'\omega_n = 2\zeta\omega_n + K_t\omega_n^2$, so the new damping ratio is

```formula
$$\zeta' = \zeta + \frac{K_t\omega_n}{2} \qquad (\omega_n \text{ unchanged})$$
```

**The price: the ramp error goes up.** The loop is still type 1 (one $s$ outside the bracket), so the step error is still zero. But
$$K_v' = \lim_{s\to0}sG'(s) = \frac{\omega_n^2}{2\zeta\omega_n + K_t\omega_n^2} = \frac{\omega_n}{2\zeta + K_t\omega_n}$$
is smaller than the old $K_v = \dfrac{\omega_n}{2\zeta}$, so

```formula
$$e_{ss,\,ramp} = \frac{1}{K_v'} = \frac{2\zeta + K_t\omega_n}{\omega_n} = \frac{2\zeta'}{\omega_n}$$
Rate feedback raises $\zeta$ but also raises the ramp error (it lowers $K_v$). Step error stays zero.
```

**Why, in plain words.** While following a ramp, the shaft turns at a steady speed. The tacho keeps subtracting $K_t\times$speed from the drive all the time, not only during the transient. To keep the motor running at the needed speed anyway, the error must grow by exactly that amount: $e = \dfrac{2\zeta}{\omega_n} + K_t$, the same as the formula.

```example Tacho feedback on a lightly damped servo
:::given $\given{G(s) = \dfrac{16}{s(s+2)}}$, unity feedback. Wanted: $\zeta = 0.5$
:::find Old and new $\zeta$, $M_p$, ramp error; the $K_t$ needed
:::idea The tacho brakes in proportion to speed: calmer, but it lags more on a ramp.
:::step Without tacho: $\omega_n^2 = 16$, $2\zeta\omega_n = 2$
$\omega_n = 4$, $\zeta = 2/8 = 0.25$
:::step $M_p = e^{-\pi\times0.25/\sqrt{1 - 0.0625}} = e^{-0.785/0.968}$
$e^{-0.811} = 0.444$ (44 %)
:::step $K_v = 16/2 = 8$, ramp error $1/8$
$0.125$
:::step Need $\zeta' = 0.5$: $K_t = \dfrac{2(\zeta' - \zeta)}{\omega_n} = \dfrac{2\times0.25}{4}$
$K_t = 0.125$
:::step New $s$ term: $2 + K_t\omega_n^2 = 2 + 0.125\times16$
$2 + 2 = 4$, so $\zeta' = 4/(2\times4) = 0.5$ ✓, $M_p = 16.3\ \%$
:::step New $K_v' = \dfrac{16}{4}$, ramp error $1/4$
$0.25$
:::answer Overshoot falls from $\ans{44\ \%}$ to $\ans{16.3\ \%}$ and settling time halves ($4/1 = 4$ s to $4/2 = 2$ s), but the ramp error doubles from $\ans{0.125}$ to $\ans{0.25}$.
:::remember **ζ up, K_v down.**
```

**Getting both: raise the gain as well.** With tacho, the damping no longer depends on the gain alone, so we can raise the amplifier gain $K$ to win back $K_v$ while $K_t$ keeps $\zeta$ in place. With gain $K$ the loop is $\dfrac{K}{s^2 + (2 + KK_t)s + K}$, so $\omega_n = \sqrt K$, $2\zeta\omega_n = 2 + KK_t$, $K_v = \dfrac{K}{2 + KK_t}$.

```example Meet both specifications
:::given Same motor, gain $K$ adjustable. Wanted: $\given{\zeta = 0.5}$ and ramp error $\given{0.125}$ ($K_v = 8$)
:::find $K$ and $K_t$
:::idea Two wishes, two knobs.
:::step $\zeta = 0.5$ means $2\zeta\omega_n = \omega_n = \sqrt K$, so $2 + KK_t = \sqrt K$
$K_v = \dfrac{K}{\sqrt K} = \sqrt K$
:::step $K_v = 8$
$\sqrt K = 8$, $K = 64$
:::step $2 + 64K_t = 8$
$64K_t = 6$, $K_t = 0.094$
:::answer $\ans{K = 64,\ K_t = 0.094}$: $\zeta = 0.5$ (16.3 % overshoot), ramp error 0.125, and faster too ($\omega_n = 8$, $t_s = 4/4 = 1$ s). Neither the gain alone nor the tacho alone could do this.
:::remember **K sets the ramp error, K_t the damping.**
```

![Left: unit step responses; right: ramp error e(t). Tacho alone cuts the overshoot but doubles the ramp error; tacho plus a higher gain gets both](fig:ct2-rate-fb-effect)

### Derivative error control (PD) compared

The other way to add derivative action is in the **forward path**: the controller sends $e + T_d\dfrac{de}{dt}$, i.e. $G_c(s) = 1 + T_ds$. Then
$$G(s) = \frac{\omega_n^2(1 + T_ds)}{s(s + 2\zeta\omega_n)}, \qquad T(s) = \frac{\omega_n^2(1 + T_ds)}{s^2 + (2\zeta\omega_n + T_d\omega_n^2)s + \omega_n^2}$$
The damping rises in exactly the same way, $\zeta' = \zeta + T_d\omega_n/2$. But now $K_v = \lim sG = \dfrac{\omega_n^2}{2\zeta\omega_n}$, **unchanged**: the derivative of a constant error is zero, so in steady state the PD controller acts like plain gain. It also adds a closed-loop **zero** at $-1/T_d$, which (topic 4) makes the rise faster and the overshoot a little more than $\zeta'$ alone predicts.

```formula
| | Rate (tacho) feedback | Derivative error (PD) control |
|---|---|---|
| Acts on | output speed, in the feedback path | error, in the forward path |
| New damping | $\zeta + K_t\omega_n/2$ | $\zeta + T_d\omega_n/2$ |
| $\omega_n$ | unchanged | unchanged |
| $K_v$ (ramp error) | falls (ramp error rises) | unchanged |
| Closed-loop zero | none | yes, at $-1/T_d$ |
| Type, step error | unchanged | unchanged |
```

## Integral action and a pulse input

**Integral action** means a controller with a $1/s$ in it (for example PI control, Chapter 6). It adds one integrator to the loop, so by the type table it removes the error for one more kind of input. But it is also an extra open-loop pole at the origin, and topic 4 showed that an added open-loop pole makes the closed loop less stable.

```remember
Adding **integral action** raises the type by one: the steady-state error goes down (step error becomes zero for a type-0 plant), but the extra pole at the origin makes the system **less stable** (more phase lag, more overshoot).
```

**A pulse input.** Steady state is about $t \to \infty$. A **pulse** (a step that switches off after a while) is zero for large $t$, so a **stable** system's output also returns to zero, and the steady-state error is **0**, whatever its step error was.

```remember
For a pulse (or any input that dies out) applied to a stable system, $e_{ss} = 0$, because both the input and the output end at zero.
```

## How the exam asks it

```remember
- $e_{ss} = \lim_{s\to0} sR/(1 + G)$; check closed-loop stability first.
- $K_p = G(0)$, $K_v = \lim sG$, $K_a = \lim s^2G$. Step: $1/(1+K_p)$; ramp: $1/K_v$; parabola: $1/K_a$.
- Type N: zero error for inputs up to order N−1, finite for order N, infinite above.
- From $T(s)$: $E = R(1 - T)$; step error $= 1 - T(0)$.
- Non-unity feedback: true error uses $G_{eq} = G/(1 + GH - G)$; actuating error uses $GH$.
- Disturbance: $e_{ss,D} = -\lim sG_2D/(1 + G_1G_2)$; integrator must be before the disturbance.
- Tacho: $\zeta' = \zeta + K_t\omega_n/2$, $\omega_n$ same, ramp error $2\zeta'/\omega_n$ (rises). PD: same damping, $K_v$ unchanged, adds a zero.
- Integral action: better accuracy, worse stability.
```

```watchout
- The error-constant formulas need the **open-loop** $G(s)$ of a **unity** feedback system.
- Check stability first; an unstable system has no steady state.
- Read $K$ as the **Bode gain**: $\dfrac{20}{s(s+4)}$ has $K_v = 20/4 = 5$, not 20.
- Rate feedback does **not** change the type or the step error; it only lowers $K_v$.
```

**Typical GATE-style question:** A unity-feedback system has $G(s) = 20/(s(s+4))$. The steady-state error for a unit ramp is (A) 0 (B) 0.2 (C) 5 (D) infinite. Answer: (B), $K_v = 20/4 = 5$ and $e_{ss} = 1/K_v = 0.2$.
