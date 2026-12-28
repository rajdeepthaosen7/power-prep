## The simplest dynamic system

A **first-order system** is a system with **one energy store**, and so one pole. Everyday examples: a capacitor charging through a resistor, a tank filling with water, a motor's speed rising against friction, a thermometer warming up when you put it in hot water. They all behave the same way: they move towards the new value quickly at first, then more and more slowly, and they never go past it.

Let us find out why, starting from a real circuit.

## Where the first-order equation comes from

![An RC circuit and a water tank: both give the same first-order equation](fig:ct2-rc-first)

**The RC circuit.** A voltage $v_{in}$ (volts) is applied to a resistor $R$ (ohms) in series with a capacitor $C$ (farads). The output is the capacitor voltage $v_c$.

1. Kirchhoff's voltage law around the loop: $v_{in} = iR + v_c$.
2. The capacitor current is $i = C\dfrac{dv_c}{dt}$ (current = rate at which charge piles up on it).
3. Put 2 into 1: $\;RC\dfrac{dv_c}{dt} + v_c = v_{in}$.
4. Laplace transform with zero initial charge (derivative → multiply by $s$): $\;RC\,s\,V_c(s) + V_c(s) = V_{in}(s)$.
5. Take $V_c$ out as a common factor and divide:

$$\frac{V_c(s)}{V_{in}(s)} = \frac{1}{RCs + 1}$$

The product $RC$ has the unit of seconds (ohm × farad = second). We call it the **time constant** $\tau$ (tau). With $R = 10$ kΩ and $C = 100$ µF, $\tau = 10^4\times10^{-4} = 1$ s.

**The water tank** gives the same form. Inflow $q_{in}$, water level $h$, tank area $A$, and an outlet valve that lets out $q_{out} = h/R_v$ (a higher level pushes more water out; $R_v$ is the valve's "resistance"). The level rises at the rate (inflow − outflow)/area: $A\,\dfrac{dh}{dt} = q_{in} - \dfrac{h}{R_v}$. Rearranged: $AR_v\dfrac{dh}{dt} + h = R_vq_{in}$. Same equation, with $\tau = AR_v$: a big tank or a tight valve gives a slow system.

## The standard form

Every first-order system can be written the same way:

```formula
$$T(s) = \frac{C(s)}{R(s)} = \frac{K}{\tau s + 1} \quad\text{or}\quad \frac{K/\tau}{s + 1/\tau}$$
- $K$ = **DC gain** (no unit, or output unit per input unit): the final output for a unit step, since $T(0) = K$.
- $\tau$ = **time constant** (seconds). The pole is at $s = -1/\tau$.
```

So to read $\tau$ from any first-order transfer function, find the pole and take 1 ÷ (its distance from the origin): $\dfrac{a}{s + a}$ has its pole at $-a$, so $\tau = 1/a$. For example, $\dfrac{2}{s+1}$ has $\tau = 1$ s and $K = 2$; $\dfrac{100}{s+100}$ has $\tau = 0.01$ s and $K = 1$.

**Watch the form.** $\dfrac{5}{s+2}$ is **not** "$K = 5$". Divide top and bottom by 2 to get the standard form: $\dfrac{2.5}{0.5s + 1}$, so $K = 2.5$ and $\tau = 0.5$ s.

## Unit step response: derived

```example Derive the step response
:::given $\given{T(s) = \dfrac{1}{\tau s + 1}}$, unit step $\given{R(s) = 1/s}$
:::find $\find{c(t)}$
:::idea It runs toward the goal, slower the nearer it is.
:::step Output transform
$C(s) = \dfrac{1}{s(\tau s + 1)}$
:::step Write $\tau s + 1 = \tau(s + 1/\tau)$ so each factor is "$s$ + number"
$C(s) = \dfrac{1/\tau}{s\,(s + 1/\tau)} = \dfrac{k_1}{s} + \dfrac{k_2}{s + 1/\tau}$
:::step $k_1$: cover up $s$, put $s = 0$ in the rest
$\dfrac{1/\tau}{0 + 1/\tau} = 1$
:::step $k_2$: cover up $(s + 1/\tau)$, put $s = -1/\tau$ in the rest
$\dfrac{1/\tau}{-1/\tau} = -1$
:::step So $C(s) = \dfrac1s - \dfrac{1}{s + 1/\tau}$; inverse transform term by term
$c(t) = 1 - e^{-t/\tau}$
:::answer $\ans{c(t) = 1 - e^{-t/\tau}}$; with gain $K$: $c(t) = K(1 - e^{-t/\tau})$. Checks: $c(0) = 1 - 1 = 0$ ✓; $c(\infty) = 1 = T(0)$ ✓.
:::remember **1 − e^(−t/τ): 63 % after one τ.**
```

The "1" is the steady state (from the step's pole at 0); the $-e^{-t/\tau}$ is the transient (from the system's pole at $-1/\tau$), exactly as in topic 1.

**Why it never overshoots.** $e^{-t/\tau}$ is always positive, so $c(t) = 1 - e^{-t/\tau}$ is always **below** 1. And its slope $\dfrac{dc}{dt} = \dfrac1\tau e^{-t/\tau}$ is always positive, so it only ever rises. A single real pole cannot make a wave; it takes a pair of complex poles to oscillate (topic 3).

## The time constant: two meanings

![First-order step response: 63.2 % at one time constant; the starting tangent reaches the final value at τ](fig:ct2-first)

**Meaning 1: 63.2 % at $t = \tau$.** Put $t = \tau$: $c = 1 - e^{-1} = 1 - 0.368 = 0.632$. Whatever the system (a capacitor, a tank, a thermometer), after one time constant it has covered 63.2 % of the way.

**Meaning 2: the starting slope finishes the job in $\tau$.** The slope at $t = 0$ is $\dfrac{1}{\tau}e^{0} = \dfrac1\tau$. A straight line starting at 0 with slope $1/\tau$ is $c = t/\tau$, and it reaches 1 at $t = \tau$. So: **if the output kept its starting speed, it would arrive in exactly $\tau$.** It slows down because the remaining gap shrinks, and the push is proportional to the gap (like a car that brakes harder the closer it is to a stop line, so it never quite reaches it).

In fact this holds from **any** point on the curve. At time $t_0$ the gap left is $e^{-t_0/\tau}$ and the slope is $\dfrac1\tau e^{-t_0/\tau}$; gap ÷ slope $= \tau$. So the tangent from any point always reaches the final value $\tau$ seconds later. This is a quick way to read $\tau$ off a plotted curve.

Now put $t = \tau, 2\tau, \dots$ into $1 - e^{-t/\tau}$:

```formula
| Time | $e^{-t/\tau}$ | Output (fraction of final value) |
|---|---|---|
| $\tau$ | 0.368 | **63.2 %** |
| $2\tau$ | 0.135 | 86.5 % |
| $3\tau$ | 0.050 | **95 %** |
| $4\tau$ | 0.018 | **98 %** |
| $5\tau$ | 0.007 | 99.3 % |
```

## Rise time, delay time and settling time: derived

![Rise time, delay time and the 2 % band on the first-order step response](fig:ct2-first-rise)

All three come from one idea: **to find when the output reaches a fraction $f$, solve $1 - e^{-t/\tau} = f$.** That gives $e^{-t/\tau} = 1 - f$, so

$$t = \tau\ln\frac{1}{1 - f}$$

**Settling time (2 % band).** "Settled" means the output has come within 2 % of the final value and stays there. Since it only rises, it stays once it gets there. Need $f = 0.98$: $t = \tau\ln\dfrac{1}{0.02} = \tau\ln 50 = 3.91\tau \approx 4\tau$. For a 5 % band, $f = 0.95$: $t = \tau\ln 20 = 3.0\tau$.

**Rise time (10 % to 90 %).** For an output that rises slowly at the start, the time from 10 % to 90 % is used.
- 10 % ($f = 0.1$): $t_1 = \tau\ln\dfrac{1}{0.9} = 0.105\tau$
- 90 % ($f = 0.9$): $t_2 = \tau\ln\dfrac{1}{0.1} = \tau\ln10 = 2.303\tau$
- Difference: $t_r = 2.303\tau - 0.105\tau = 2.198\tau \approx 2.2\tau$

**Delay time (50 %).** $f = 0.5$: $t_d = \tau\ln2 = 0.693\tau$.

```definition
- **Time constant $\tau$**: time to reach 63.2 % of the final value. Also: if the output kept its starting slope, it would reach the final value in exactly $\tau$.
- **Settling time** $t_s$: time to come and stay within a band of the final value. 2 % band → $t_s = 4\tau$ (exactly $3.91\tau$); 5 % band → $t_s = 3\tau$.
- **Rise time** $t_r$ (10 % to 90 %): $t_r = 2.2\tau$.
- **Delay time** $t_d$ (50 %): $t_d = 0.69\tau$.
```

## The pole decides the speed; the gain decides the height

![Three first-order systems: the farther left the pole, the smaller τ and the faster the response](fig:ct2-first-poles)

$\tau = 1/(\text{distance of the pole from the origin})$. Move the pole from $-0.5$ to $-2$ and $\tau$ drops from 2 s to 0.5 s: the system becomes 4 times faster. The numerator $K$ only stretches the curve up or down; it has no say in how fast.

```remember
The gain $K$ changes **how high** the output goes, not **how fast**. Speed depends only on the pole (on $\tau$). Every timing figure ($t_r$, $t_s$, $t_d$) is a multiple of $\tau$.
```

```example 98 % time
:::given $\given{T(s) = \dfrac{2}{s+1}}$
:::find Approximate time to reach 98 % of the final value
:::idea The gain only sets the height, the pole the time.
:::step Pole at $-1$
$\tau = 1/1 = 1$ s
:::step 98 % means the 2 % band
$t = 4\tau$
:::step Multiply
$4\times1 = 4$ s
:::answer $\ans{4\ \text{s}}$. The 2 in the numerator only makes the final value 2; it does not change the timing.
:::remember **2 % band: 4τ.**
```

```example Rise time, settling time and time constant
:::given The step response transform is $\given{Y(s) = \dfrac{100}{s(s+100)}}$
:::find Rise time (10–90 %), 2 % settling time, time constant
:::idea All times hang on τ.
:::step Remove the step's $1/s$: the system is $\dfrac{100}{s+100}$, pole at $-100$
$\tau = 1/100 = 0.01$ s
:::step Rise time $2.2\tau$
$2.2\times0.01 = 0.022$ s
:::step Settling time $4\tau$
$4\times0.01 = 0.04$ s
:::answer $\ans{t_r = 0.022\ \text{s},\ t_s = 0.04\ \text{s},\ \tau = 0.01\ \text{s}}$. Sense check: $t_s/t_r = 4/2.2 \approx 1.8$, true for every first-order system ✓.
:::remember **t_r = 2.2τ, t_s = 4τ.**
```

## Finding τ from measured data

In a laboratory you often have a few measured points and must find $\tau$.

```example Fit a time constant
:::given Step response: $\given{0.6\ \text{s} \to 0.78}$; $\given{1.6\ \text{s} \to 1.65}$; $\given{2.6\ \text{s} \to 2.18}$; $\given{10\ \text{s} \to 2.98}$; final value $\given{3}$
:::find $\find{\tau}$
:::idea Look where it reaches 63 % of the end. Then check with a second point.
:::step 63.2 % of the final value
$0.632\times3 = 1.90$
:::step The output passes 1.90 between 1.6 s (1.65) and 2.6 s (2.18), close to 2 s
try $\tau = 2$ s
:::step Test at 1.6 s: $e^{-1.6/2} = e^{-0.8}$
$0.449$
:::step Predicted output $3(1 - 0.449)$
$3\times0.551 = 1.65$ ✓ (measured 1.65)
:::step Test at 0.6 s: $e^{-0.3} = 0.741$; $3\times(1 - 0.741)$
$3\times0.259 = 0.78$ ✓ (measured 0.78)
:::answer $\ans{\tau = 2\ \text{s}}$, so $T(s) = \dfrac{3}{2s + 1}$. Two points agree, so the fit is right.
:::remember **τ = time to 63.2 %.**
```

## Feedback makes a first-order system faster

Put a first-order plant $G(s) = \dfrac{K}{s + a}$ in a unity feedback loop:

$$T(s) = \frac{G}{1 + G} = \frac{K/(s+a)}{1 + K/(s+a)} = \frac{K}{s + a + K}$$

(multiply top and bottom by $s + a$). The pole has moved from $-a$ to $-(a + K)$: farther left, so the closed loop is faster. Its time constant is $\dfrac{1}{a + K}$ instead of $\dfrac1a$.

```example Speeding up a plant with feedback
:::given Plant $\given{G(s) = \dfrac{10}{s+1}}$, unity feedback
:::find Time constant open loop and closed loop; final value for a unit step
:::idea The pole moves out, so it is quicker, but does not quite reach 1.
:::step Open loop: pole at $-1$
$\tau = 1$ s
:::step Closed loop: $T = \dfrac{10}{s + 1 + 10}$
$T(s) = \dfrac{10}{s + 11}$, pole at $-11$
:::step Closed-loop time constant
$\tau = 1/11 = 0.091$ s
:::step Final value $T(0)$
$10/11 = 0.909$
:::answer $\ans{\tau:\ 1\ \text{s} \to 0.091\ \text{s}}$, 11 times faster. The price: the output settles at 0.909, not 1, a steady-state error of 0.091 (topic 5 explains it).
:::remember **τ ÷ (1 + K).**
```

## Ramp response: always τ behind

Now feed a unit ramp $r(t) = t$, i.e. $R(s) = 1/s^2$.

```example Derive the ramp response
:::given $\given{T(s) = \dfrac{1}{\tau s + 1}}$, unit ramp $\given{R(s) = 1/s^2}$
:::find $\find{c(t)}$ and the error $\find{e(t) = r(t) - c(t)}$
:::idea It follows the ramp, always late by the same bit.
:::step Output transform, in the "$s$ + number" form
$C(s) = \dfrac{1/\tau}{s^2(s + 1/\tau)} = \dfrac{A}{s^2} + \dfrac{B}{s} + \dfrac{D}{s + 1/\tau}$
:::step $A$: cover up $s^2$, put $s = 0$ in the rest
$\dfrac{1/\tau}{1/\tau} = 1$
:::step $D$: cover up $(s + 1/\tau)$, put $s = -1/\tau$ in the rest
$\dfrac{1/\tau}{(-1/\tau)^2} = \dfrac{1/\tau}{1/\tau^2} = \tau$
:::step $B$: the cover-up trick fails for the repeated $s$. Multiply out: $\dfrac1\tau = A(s + \tfrac1\tau) + Bs(s + \tfrac1\tau) + Ds^2$; compare the $s^2$ terms
$0 = B + D$, so $B = -\tau$
:::step Inverse transform ($1/s^2 \to t$, $1/s \to 1$)
$c(t) = t - \tau + \tau e^{-t/\tau}$
:::step Error $= t - c(t)$
$e(t) = \tau - \tau e^{-t/\tau} = \tau(1 - e^{-t/\tau})$
:::answer $\ans{c(t) = t - \tau + \tau e^{-t/\tau}}$; the error grows from 0 to $\ans{e_{ss} = \tau}$ and stays there.
:::remember **e = τ.**
```

![Ramp response of a first-order system: after the start, the output runs parallel to the input, τ behind](fig:ct2-first-ramp)

**The same answer from the physics.** The system's equation is $\tau\dfrac{dc}{dt} + c = r$, i.e. $r - c = \tau\dfrac{dc}{dt}$. Once settled, the output climbs at the same speed as the input, $\dfrac{dc}{dt} = 1$. So the gap $r - c = \tau\times1 = \tau$. In words: **to keep moving, a first-order system needs a push, and the push is the gap.** A water tank needs the inflow to stay ahead of the level for the level to keep rising.

The gap is $\tau$ in two senses (for a unit ramp): the output is $\tau$ **below** the input at any moment, and it reaches each value $\tau$ **seconds later** than the input did.

## Impulse response

```example Derive the impulse response
:::given $\given{T(s) = \dfrac{1}{\tau s + 1}}$, unit impulse $\given{R(s) = 1}$
:::find $\find{g(t)}$
:::idea The impulse is the step's derivative, and so is the answer.
:::step $C(s) = T(s)\times1$, in the "$s$ + number" form
$C(s) = \dfrac{1/\tau}{s + 1/\tau}$
:::step Inverse transform
$g(t) = \dfrac1\tau e^{-t/\tau}$
:::step Check: derivative of the step response $1 - e^{-t/\tau}$
$\dfrac{d}{dt}(1 - e^{-t/\tau}) = \dfrac1\tau e^{-t/\tau}$ ✓
:::answer $\ans{g(t) = \dfrac{1}{\tau}e^{-t/\tau}}$: it jumps to $1/\tau$ at once and then decays with the same time constant.
:::remember **(1/τ)e^(−t/τ).**
```

![Impulse response of a first-order system: starts at 1/τ and decays; its area is 1](fig:ct2-first-impulse)

The kick charges the system instantly (a capacitor gets a sudden lump of charge), and then it discharges. The **area** under $g(t)$ is $\int_0^\infty \frac1\tau e^{-t/\tau}dt = 1$, which is the final value of the step response: integrating the impulse response gives the step response (topic 1).

```example From impulse response back to the system
:::given Impulse response $\given{g(t) = 5e^{-2t}}$
:::find $T(s)$, $K$, $\tau$, and the unit step response
:::idea The impulse shows the bare system; just transform it.
:::step Transform: $e^{-2t} \to \dfrac{1}{s+2}$
$T(s) = \dfrac{5}{s+2}$
:::step Standard form: divide top and bottom by 2
$T(s) = \dfrac{2.5}{0.5s + 1}$, so $K = 2.5$, $\tau = 0.5$ s
:::step Step response $K(1 - e^{-t/\tau})$
$c(t) = 2.5(1 - e^{-2t})$
:::answer $\ans{K = 2.5,\ \tau = 0.5\ \text{s},\ c(t) = 2.5(1 - e^{-2t})}$. Check: the step response's slope at 0 is $2.5\times2 = 5 = g(0)$ ✓.
:::remember **ke^(−at) → k/(s + a); K = k/a, τ = 1/a.**
```

## Dominant pole: when a bigger system acts like first order

A system with more than one pole often behaves almost like a first-order system. Each pole gives its own term (topic 1). Take poles at $-1$ and $-20$: their terms are $e^{-t}$ and $e^{-20t}$. After 0.2 s, $e^{-20t}$ has fallen to $e^{-4} = 0.018$ (it is gone), while $e^{-t}$ is still at $e^{-0.2} = 0.82$ (hardly started). So for almost the whole response, only the slow pole is visible. The pole **nearest the $j\omega$ axis dominates.** (Topic 4 gives the full rule, with complex poles too.)

```remember
- A pole (or zero) about **5 times or more** farther from the $j\omega$ axis than the dominant pole can be dropped.
- When you drop it, **keep the DC gain the same**: replace the fast factor $\dfrac{s+a}{s+b}$ by its value at $s = 0$, i.e. $a/b$. (Otherwise the final value would come out wrong.)
```

```example Drop the fast part
:::given $\given{\dfrac{1}{s+1}\cdot\dfrac{s+40}{s+20}}$
:::find A first-order, pole-only approximation with the same steady-state value
:::idea A pole far out is over before one looks. But keep its value at s = 0.
:::step Slow pole at $-1$; the pole $-20$ and zero $-40$ are 20 and 40 times farther out
drop $\dfrac{s+40}{s+20}$
:::step Its value at $s = 0$
$40/20 = 2$
:::step Keep that factor as a plain number
$\dfrac{1}{s+1}\times2$
:::answer $\ans{\dfrac{2}{s+1}}$. Check: DC gain of the original $= 1\times\dfrac{40}{20} = 2$ ✓. Simply deleting the factor would give $\dfrac{1}{s+1}$, with half the correct final value.
:::remember **Drop far poles (5 to 10 times), keep the DC gain.**
```

## How the exam asks it

```remember
- $T = K/(\tau s + 1)$; $\tau = 1/|\text{pole}|$; $\tau = RC$ for an RC circuit.
- Step: $c = K(1 - e^{-t/\tau})$; 63.2 % at $\tau$, 95 % at $3\tau$, 98 % at $4\tau$.
- $t_r = 2.2\tau$ (10–90 %), $t_d = 0.69\tau$, $t_s = 4\tau$ (2 %) or $3\tau$ (5 %).
- No overshoot ever (one real pole cannot oscillate).
- Ramp: output lags by $\tau$; $e_{ss} = \tau$ for a unit ramp.
- Impulse: $g(t) = (1/\tau)e^{-t/\tau}$ = derivative of the step response.
- Unity feedback around $K/(s + a)$ moves the pole to $-(a + K)$: faster.
- Dominant pole: drop fast poles, keep DC gain.
```

```watchout
- 98 % is $4\tau$, not $2\tau$; 2 % settling is $4\tau$, 5 % is $3\tau$.
- Do not let the numerator gain change your $\tau$; but do put the denominator in the form $\tau s + 1$ (or $s + 1/\tau$) before reading it.
- When you drop a fast pole, keep the DC gain.
```

**Typical GATE-style question:** A thermometer behaves as $1/(\tau s+1)$ and reads 63.2 % of a step change after 6 s. The time to read within 2 % is about (A) 6 s (B) 12 s (C) 24 s (D) 36 s. Answer: (C). 63.2 % at 6 s means $\tau = 6$ s, and $4\tau = 24$ s.
