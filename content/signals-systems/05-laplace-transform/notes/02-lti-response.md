## Transfer function

For an LTI system that starts at rest, the **transfer function** is

```formula
$$H(s) = \frac{Y(s)}{X(s)} = \mathcal{L}\{h(t)\}$$
$h(t)$ = impulse response (output when the input is $\delta(t)$).
```

So: output $Y = H\cdot X$; input $X = Y/H$; impulse response $h = \mathcal{L}^{-1}\{H\}$.

## From a differential equation

Replace $\dfrac{d}{dt}$ by $s$ (zero initial conditions).

```example First-order system
:::given
$\dfrac{dy}{dt} + 3y = 2x$
:::find
Impulse response.
:::step Transform both sides
$sY + 3Y = 2X$
:::step Factor
$Y(s+3) = 2X$
:::step Transfer function
$H = \dfrac{2}{s+3}$
:::step Inverse
$h(t) = 2e^{-3t}u(t)$
:::answer
$2e^{-3t}u(t)$. Time constant $1/3$ s.
```

```example Response to an exponential input
:::given
$\dfrac{dy}{dt} + \dfrac{y}{6} = 3x$, input $x = 3e^{-t/3}u(t)$.
:::find
$y(t)$.
:::step Transfer function
$H = \dfrac{3}{s + 1/6}$
:::step Input transform
$X = \dfrac{3}{s + 1/3}$
:::step Output
$Y = \dfrac{9}{(s+1/6)(s+1/3)}$
:::step Partial fractions: the gap between poles
$\dfrac13 - \dfrac16 = \dfrac16$
:::step Coefficient
$9 \div \dfrac16 = 54$
:::step Split
$Y = 54\left(\dfrac{1}{s+1/6} - \dfrac{1}{s+1/3}\right)$
:::answer
$y = 54e^{-t/6} - 54e^{-t/3}$. Check: $y(0) = 0$ ✓ (system at rest, no impulse in the input).
```

## Finding the input from the output

```example Divide in s
:::given
$h = e^{-5t}u(t)$, output $y = e^{-3t} - e^{-5t}$ (for $t \ge 0$).
:::find
Input $x(t)$.
:::step Output transform
$Y = \dfrac{1}{s+3} - \dfrac{1}{s+5} = \dfrac{2}{(s+3)(s+5)}$
:::step System
$H = \dfrac{1}{s+5}$
:::step Divide
$X = Y/H = \dfrac{2}{s+3}$
:::answer
$x(t) = 2e^{-3t}u(t)$
```

## Step and impulse responses

```remember
- Step response = integral of impulse response; impulse response = **derivative** of step response.
- In $s$: $Y_{step} = H(s)/s$, so $H(s) = s\,Y_{step}(s)$.
- If the step response is $te^{-t}$ (it rises and falls back to 0), then $H(s) = s\cdot\dfrac{1}{(s+1)^2} = \dfrac{s}{(s+1)^2}$: a zero at the origin, DC gain 0.
- **Time invariance**: delaying the input delays the output by the same amount. Input through $e^{-s}$ (1 s delay) gives $c(t-1)u(t-1)$.
- A **moving average** over a window $T$ delays a sine by $T/2$ (linear phase): phase lag $= \omega T/2$.
```

```watchout
- $H(s)$ and the step response transform differ by a factor $s$: do not pick $Y(s)$ when the question asks for $H(s)$.
- Always check $y(0)$ and $y(\infty)$ against the options; it often removes three of the four.
```
