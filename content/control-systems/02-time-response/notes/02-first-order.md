## The simplest dynamic system

A **first-order system** has one pole. Examples: an RC circuit charging, a tank filling, a motor's speed rising against friction, a thermometer warming up. Its standard form is

```formula
$$T(s) = \frac{C(s)}{R(s)} = \frac{K}{\tau s + 1} \quad\text{or}\quad \frac{K/\tau}{s + 1/\tau}$$
- $K$ = **DC gain** (the final output for a unit step).
- $\tau$ = **time constant** (seconds). The pole is at $s = -1/\tau$.
```

So to read $\tau$ from any first-order transfer function, find the pole and take 1 ÷ its distance from the origin: $\dfrac{a}{s + a}$ has $\tau = 1/a$.

## Unit step response

```example Derive the step response
:::given
$T(s) = \dfrac{1}{\tau s + 1}$, unit step $R(s) = 1/s$.
:::find
$c(t)$.
:::step Output
$C(s) = \dfrac{1}{s(\tau s + 1)}$
:::step Partial fractions
$C(s) = \dfrac1s - \dfrac{\tau}{\tau s + 1} = \dfrac1s - \dfrac{1}{s + 1/\tau}$
:::step Inverse transform
$c(t) = 1 - e^{-t/\tau}$
:::answer
$c(t) = 1 - e^{-t/\tau}$ (with gain $K$: $c(t) = K(1 - e^{-t/\tau})$). It starts at 0 with slope $1/\tau$ and rises smoothly to 1, never overshooting.
```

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

```definition
- **Time constant $\tau$**: time to reach 63.2 % of the final value. Also: if the output kept its starting slope, it would reach the final value in exactly $\tau$.
- **Settling time** $t_s$: time to come and stay within a band of the final value. 2 % band → $t_s = 4\tau$; 5 % band → $t_s = 3\tau$.
- **Rise time** $t_r$ (10 % to 90 %): $t_r = 2.2\tau$.
```

Why $2.2\tau$: 10 % is reached at $t_1 = \tau\ln(1/0.9) = 0.105\tau$; 90 % at $t_2 = \tau\ln(1/0.1) = 2.303\tau$; the difference is $2.2\tau$.

```remember
The gain $K$ changes **how high** the output goes, not **how fast**. Speed depends only on the pole (on $\tau$).
```

```example 98 % time
:::given
$T(s) = \dfrac{2}{s+1}$.
:::find
Approximate time to reach 98 % of the final value.
:::step Pole at $-1$
$\tau = 1$ s
:::step 98 % needs
$4\tau$
:::answer
4 s. (The 2 in the numerator only makes the final value 2.)
```

```example Rise and settling time
:::given
$Y(s) = \dfrac{100}{s(s+100)}$ is a step response.
:::find
Rise time (10–90 %) and 2 % settling time.
:::step The system part is $\dfrac{100}{s+100}$, pole at $-100$
$\tau = 1/100 = 0.01$ s
:::step Rise time $2.2\tau$
$2.2\times0.01 = 0.022$ s
:::step Settling time $4\tau$
$4\times0.01 = 0.04$ s
:::answer
$t_r = 0.022$ s, $t_s = 0.04$ s.
```

![First-order step response: 63.2 % at one time constant, settled by 4τ](fig:ct2-first)

## Finding τ from measured data

```example Fit a time constant
:::given
Step response data: 0.6 s → 0.78; 1.6 s → 1.65; 2.6 s → 2.18; final value 3.
:::find
$\tau$.
:::step 63.2 % of the final value
$0.632\times3 = 1.90$
:::step The output passes 1.90 between 1.6 s (1.65) and 2.6 s (2.18), close to 2 s
guess $\tau = 2$ s
:::step Test at 1.6 s: $e^{-1.6/2} = e^{-0.8}$
$0.449$
:::step Predicted output $3(1 - 0.449)$
$3\times0.551 = 1.65$ ✓
:::answer
$\tau = 2$ s, so $T(s) = \dfrac{3}{2s + 1}$.
```

## Ramp response of a first-order system

For a unit ramp input, $c(t) = t - \tau + \tau e^{-t/\tau}$. After the transient, the output follows the ramp but **lags behind by $\tau$**: the steady-state error is $\tau$ (a constant).

## Dominant pole approximation

A system with more than one pole often behaves almost like a first-order system. The reason: the term of a pole far to the left ($e^{-20t}$, say) dies very quickly, while the pole nearest the $j\omega$ axis ($e^{-t}$) lasts much longer. The slowest pole **dominates**.

```remember
- A pole (or zero) about **5 times or more** farther from the $j\omega$ axis than the dominant pole can be dropped.
- When you drop it, **keep the DC gain the same**: replace the fast factor $\dfrac{s+a}{s+b}$ by its value at $s = 0$, i.e. $a/b$.
```

```example Drop the fast part
:::given
$\dfrac{1}{s+1}\cdot\dfrac{s+40}{s+20}$.
:::find
First-order approximation.
:::step Slow pole at −1; the pair −20, −40 is far left
drop $\dfrac{s+40}{s+20}$
:::step Its DC value
$40/20 = 2$
:::answer
$\dfrac{2}{s+1}$. Check: DC gain of the original $= 1\times\dfrac{40}{20} = 2$ ✓.
```

## How the exam asks it

```remember
- $T = K/(\tau s + 1)$; $\tau = 1/|\text{pole}|$.
- Step: $c = K(1 - e^{-t/\tau})$; 63.2 % at $\tau$, 95 % at $3\tau$, 98 % at $4\tau$; $t_r = 2.2\tau$.
- No overshoot ever.
- Ramp: lags by $\tau$.
- Dominant pole: drop fast poles, keep DC gain.
```

```watchout
- 98 % is $4\tau$, not $2\tau$; 2 % settling is $4\tau$, 5 % is $3\tau$.
- Do not let the numerator gain change your $\tau$.
```

**Typical GATE-style question:** A thermometer behaves as $1/(\tau s+1)$ and reads 63.2 % of a step change after 6 s. The time to read within 2 % is about (A) 6 s (B) 12 s (C) 24 s (D) 36 s. Answer: (C), $4\tau = 24$ s.
