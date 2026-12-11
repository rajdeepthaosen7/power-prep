## The transfer function

For an LTI system that starts **at rest** (zero initial conditions), the output is the convolution of the input with the impulse response, $y = x * h$. In the $s$ domain:

```definition
$$Y(s) = H(s)\,X(s), \qquad H(s) = \frac{Y(s)}{X(s)} = \mathcal L\{h(t)\}$$
$H(s)$ is the **transfer function**; $h(t)$, the output when the input is $\delta(t)$, is the **impulse response**.
```

Three kinds of questions, three operations:
- output from input: $Y = HX$;
- input from output: $X = Y/H$;
- system from input and output: $H = Y/X$.

## From a differential equation

With zero initial conditions, $\dfrac{d}{dt} \to s$:

```example Impulse response from a differential equation
:::given
$\dfrac{dy}{dt} + 3y = 2x$.
:::find
$h(t)$.
:::step Transform
$sY + 3Y = 2X$
:::step Factor
$(s + 3)Y = 2X$
:::step $H = Y/X$
$\dfrac{2}{s+3}$
:::step Inverse
$2e^{-3t}u(t)$
:::answer
$h(t) = 2e^{-3t}u(t)$.
```

## Output for a given input

```example Exponential input
:::given
$\dfrac{dy}{dt} + \dfrac16y = 3x$, input $x = 3e^{-t/3}u(t)$, system at rest.
:::find
$y(t)$.
:::step Transfer function
$H = \dfrac{3}{s + 1/6}$
:::step Input transform
$X = \dfrac{3}{s + 1/3}$
:::step Output
$Y = HX = \dfrac{9}{(s + 1/6)(s + 1/3)}$
:::step Cover-up at $s = -1/6$: $\dfrac{9}{-1/6 + 1/3} = \dfrac{9}{1/6}$
$54$
:::step Cover-up at $s = -1/3$: $\dfrac{9}{-1/3 + 1/6} = \dfrac{9}{-1/6}$
$-54$
:::answer
$y(t) = 54\left(e^{-t/6} - e^{-t/3}\right)u(t)$. Check: $y(0) = 0$ ✓.
```

## Input from output

```example Divide in s
:::given
$h = e^{-5t}u(t)$; output $y = (e^{-3t} - e^{-5t})u(t)$.
:::find
Input $x(t)$.
:::step $Y = \dfrac{1}{s+3} - \dfrac{1}{s+5}$
$\dfrac{2}{(s+3)(s+5)}$
:::step System
$H = \dfrac{1}{s+5}$
:::step $X = Y/H$
$\dfrac{2}{s+3}$
:::answer
$x(t) = 2e^{-3t}u(t)$.
```

```example Feeding a system its own impulse response
:::given
$h = e^{-2t}u(t)$; wanted output $te^{-2t}u(t)$.
:::find
Input.
:::step Transforms
$Y = \dfrac{1}{(s+2)^2}$, $H = \dfrac{1}{s+2}$
:::step $X = Y/H$
$\dfrac{1}{s+2}$
:::answer
$x = e^{-2t}u(t)$.
```

## Step response and impulse response

The unit step is the integral of the impulse, so:

```formula
$$y_{step}(t) = \int_0^t h(\tau)\,d\tau, \qquad h(t) = \frac{d}{dt}y_{step}(t), \qquad Y_{step}(s) = \frac{H(s)}{s}$$
```

```example Impulse response from a step response
:::given
The step response has transform $\dfrac{1}{s^2 + 4s}$.
:::find
Impulse response.
:::step $H = s\times Y_{step}$
$\dfrac{s}{s(s+4)}$
:::step Cancel $s$
$\dfrac{1}{s+4}$
:::answer
$h(t) = e^{-4t}u(t)$.
```

## Time invariance and delay

Passing the input through $e^{-sT}$ (a delay of $T$) gives an output $e^{-sT}Y(s)$: the same output, delayed by $T$.

## The moving average: a linear-phase filter

A moving average $y(t) = \dfrac1T\int_{t-T}^t u(\tau)\,d\tau$ has

$$H(s) = \frac{1 - e^{-sT}}{sT}$$

On the $j\omega$ axis its phase is $-\omega T/2$: it acts as a low-pass filter with a **pure delay of $T/2$**.

```example Phase lag of a moving average
:::given
Window $T$; sine input of frequency $\dfrac{1}{2T}$ Hz.
:::find
Phase lag.
:::step $\omega = 2\pi\times\dfrac{1}{2T}$
$\dfrac{\pi}{T}$
:::step Lag $= \omega T/2$
$\dfrac{\pi}{2}$
:::answer
90°.
```

## How the exam asks it

```remember
- $H = Y/X = \mathcal L\{h\}$ (zero initial conditions).
- Differential equation: $d/dt \to s$.
- $Y_{step} = H/s$; $h = dy_{step}/dt$.
- Delay $T$ → output delayed by $T$.
- Moving average over $T$: delay $T/2$, phase $-\omega T/2$.
```

```watchout
- Do not confuse $H(s)$ with $Y_{step}(s)$; they differ by a factor $s$.
- Initial conditions must be zero for $H = Y/X$.
```

**Typical GATE-style question:** A system has H(s) = 1/(s + 2). Its dc gain is (A) 1 (B) 0.5 (C) 2 (D) 0. Answer: (B)
